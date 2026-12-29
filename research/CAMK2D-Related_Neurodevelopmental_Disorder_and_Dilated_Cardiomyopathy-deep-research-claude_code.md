---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T23:59:06.124265'
end_time: '2026-12-24T00:08:57.943423'
duration_seconds: 591.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CAMK2D-Related Neurodevelopmental Disorder and Dilated Cardiomyopathy
  mondo_id: MONDO:1040008
  category: Mendelian
  causal_genes: CAMK2D
  omim_id: not recorded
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
  web_search_requests: 7
  num_turns: 24
  total_cost_usd: 1.8595169949999997
  session_id: 3d5a47fd-ca32-49e0-a67b-fd57236aaf52
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 63
  retrieval_calls: 58
  assistant_text_blocks: 12
citation_count: 6
reference_validation:
  total_references: 10
  verified: 8
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.2
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37372357
  relevance_assessed: 8
  on_topic: 4
  unresolved_references:
  - DOI:10.1016/j.ajhg.2025.08.001
  - DOI:10.1016/j.ajhg.2023.12.016
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 19
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CAMK2D-Related Neurodevelopmental Disorder and Dilated Cardiomyopathy
- **MONDO ID:** MONDO:1040008 (if available)
- **Causal gene(s):** CAMK2D
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CAMK2D-Related Neurodevelopmental Disorder and Dilated Cardiomyopathy** covering all of the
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

I'll research this disease thoroughly, starting with the primary literature and key databases. Let me load the search tool and run initial queries.

Let me retrieve the full text of the two key primary papers in parallel.

PMC is returning a bot-check. Let me check the proxy README and try alternative sources like Europe PMC.

Let me use the web-fetch agent on Europe PMC, which serves open-access full text.

Got the case report. Now I need the cohort paper (PMC10870144). Let me find its journal and an accessible copy, plus the correction notice.

I have the citation now (Rigter et al., Am J Hum Genet 2024;111(2), PMID 38272033). Let me retrieve the cohort paper's full content via another route.

Let me try the abstract via NCBI eutils, the Europe PMC search API, and the correction notice (which the EBI REST served successfully for the other paper).

I have the citation and abstract. The cohort paper's full text isn't available as XML (Elsevier). Let me try the Europe PMC HTML page and gather gene-level and model-organism data in parallel.

I have the variant list and good material. Let me make a final attempt on the cohort paper full text and get the HGNC gene identifier.

Several publisher/HGNC hosts are proxy-blocked, but NCBI eutils and EBI work. Let me get the gene identifiers and confirm the MONDO/ontology terms.

Excellent — I have strong material. Let me get a final batch of ontology IDs (GO, CL, UBERON) and the mouse ortholog to complete the annotations.

I now have enough well-sourced material to write the report. A few publisher and HGNC hosts were blocked by the proxy, so some cohort-paper details come from database/abstract records and search snippets rather than the full text; I flag those limits in the relevant sections. Writing the report now.

---

# Research Report: CAMK2D-Related Neurodevelopmental Disorder and Dilated Cardiomyopathy

**Interpretation note (read first):** This report covers the disease `MONDO:1040008 (CAMK2D-related neurodevelopmental disorder and dilated cardiomyopathy)`, caused by heterozygous variants in **CAMK2D** (calcium/calmodulin-dependent protein kinase II delta; `HGNC:1462`, NCBI Gene 817, OMIM gene 607708). This is a very recently delineated, rare condition: the defining clinical cohort was published only in 2024 (Rigter et al., *Am J Hum Genet*, PMID 38272033), with a single supporting case report (Tolmacheva et al., 2023, PMID 37372357) and a 2025 author correction that materially qualifies the neurodevelopmental evidence. There is **no dedicated OMIM phenotype MIM number** as of this research, and formal gene–disease curation remains "moderate." Readers should treat the gene–disease relationship as **plausible/emerging rather than firmly established**, especially for the neurodevelopmental component. Many template sections (cancer staging, infectious agents, immunization, etc.) are **not applicable** to this Mendelian disorder and are marked as such.

**Evidence-retrieval caveat:** The full text of the key cohort paper (Rigter et al.) is published by Elsevier/Cell Press and was not retrievable in this session (publisher and PubMed Central hosts were blocked by the environment proxy). Details attributed to that paper below come from its indexed abstract (NCBI/Europe PMC), the MONDO definition, the 2025 correction summary, and web-search snippets of its tables — not from the primary full text. These are flagged. The case report (Tolmacheva et al., open-access in *Genes*) **was** retrieved in full via Europe PMC and is quoted directly. Mouse-model claims come from search snippets of the cardiology literature, not full-text reads.

---

## 1. Disease Information

**Overview.** CAMK2D-related neurodevelopmental disorder and dilated cardiomyopathy is a rare autosomal dominant Mendelian condition caused by heterozygous (mostly *de novo*) variants in *CAMK2D*. The MONDO definition retrieved via EBI OLS4 describes it as: a neurodevelopmental disorder caused by variation in CAMK2D, characterised by **intellectual disability, speech and motor delay, behavioural problems and dilated cardiomyopathy**, with brain structural anomalies and hypotonia often present and seizures less often (`MONDO:1040008`, EBI OLS4). The defining paper's abstract states the authors "identified eight individuals harboring heterozygous variants in CAMK2D" who "display symptoms of intellectual disability, delayed speech, behavioral problems, and dilated cardiomyopathy" (Rigter et al., PMID 38272033, abstract via NCBI/Europe PMC).

**Key identifiers.**
- **Mondo:** `MONDO:1040008 (CAMK2D-related neurodevelopmental disorder and dilated cardiomyopathy)` (confirmed via EBI OLS4).
- **OMIM:** No phenotype MIM number found (not recorded). Gene MIM: **607708** (NCBI Gene esummary for CAMK2D, gene ID 817). The 2023 case report explicitly notes the variant was "not currently associated with any specific inborn disease" in OMIM (Tolmacheva et al., PMID 37372357).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No dedicated entries identified in this session (not recorded / likely none yet given recency).
- **Gene2Phenotype:** Associated with the relevant phenotype at a **"moderate"** rating on the DD panel; **not yet in OMIM** (per Genomics England PanelApp CAMK2D entry).

**Synonyms / alternative names.** "Role of CAMK2D in neurodevelopment" (paper title usage); informally "CAMK2D-related syndromic neurodevelopmental disorder." The gene/protein is also written CaMKIIδ, CaM kinase II delta, CAMKD. No formal clinical synonym set is recorded.

**Source type.** Information is derived from **aggregated small-cohort and case-level literature** (8 individuals from 7 families in the primary study plus 1 independent case report) and gene-level resources (NCBI Gene, MONDO, PanelApp). It is not drawn from large EHR or registry datasets.

---

## 2. Etiology

**Causal factors.** The disorder is **monogenic/genetic**: heterozygous variants in *CAMK2D*. The cohort paper reports eight individuals with heterozygous CAMK2D variants (PMID 38272033, abstract). Reported variants are predominantly **missense** with at least one **canonical splice-site** variant. Per web-search snippets of the paper's variant table, the set includes **p.Ser79Asn, p.Pro139Leu (c.416C>T), p.Gly210Arg, p.Gln274Pro, p.Arg275His (c.824G>A), and p.Leu291Phe**, plus a splice variant **c.275+1G>T** (6 missense + 1 splice across the cohort; *full-text table not directly retrieved — treat the exact list as provisional*). Most arose *de novo*.

**Genetic risk factors.** The causal variants themselves are the risk determinant. *CAMK2D* is **constrained against missense variation** — the case report cites a gnomAD missense Z-score of **3.11** and observed/expected (o/e) ratio **0.46**, i.e., depleted for missense variants (Tolmacheva et al., PMID 37372357). The recurrent **p.Arg275His** was **absent from gnomAD** ("not registered in the gnomAD control database"; PMID 37372357).

**Modifier / confounding genetic factors.** The 2025 correction to the cohort paper discloses that **two individuals (#6 and #7) carrying p.Arg275His also carried a 16p11.2 microdeletion**, "an established risk factor for neurodevelopmental disorders," so the neurodevelopmental features in those individuals may be due to the deletion or a combined effect (Rigter et al. correction, *Am J Hum Genet* 2025, DOI 10.1016/j.ajhg.2025.08.001). This makes 16p11.2 copy-number status a potential genetic modifier/confounder.

**Environmental / infectious / lifestyle factors.** None established as causal. The case-report infant had significant perinatal instability (critical deterioration ~2 h after birth, requiring high-frequency oscillatory ventilation, levosimendan, inhaled nitric oxide) and later fatal COVID-19 infection (PMID 37372357), but these are consequences/comorbidities, not causes. No toxic, occupational, or dietary etiology is implicated.

**Gene–environment interactions.** Not characterized. The only interaction-type observation is the possible additive effect of the 16p11.2 deletion with CAMK2D p.Arg275His (correction, 2025).

---

## 3. Phenotypes

Frequencies below for the neurodevelopmental features come from the cohort abstract/MONDO definition (specific N/8 breakdowns are in tables not directly retrieved); the cardiac fraction (6/8 with dilated cardiomyopathy) comes from web-search reporting of the paper. Individual-level detail is from the retrieved case report.

| Phenotype | Type | HPO suggestion | Notes / frequency | Source |
|---|---|---|---|---|
| Intellectual disability | cognitive/behavioral | `HP:0001249 (Intellectual disability)` | Core feature; present across cohort | PMID 38272033 (abstract) |
| Global developmental delay / motor delay | developmental | `HP:0001263 (Global developmental delay)` | Core; motor + psychomotor delay | MONDO:1040008 def; PMID 37372357 |
| Delayed speech and language development | developmental | `HP:0000750 (Delayed speech and language development)` | Core feature | PMID 38272033 (abstract) |
| Behavioral problems | behavioral | (no specific term looked up) | Core feature; hyperkinetic behavior in case | PMID 38272033; PMID 37372357 |
| Dilated cardiomyopathy | clinical sign / structural | `HP:0001644 (Dilated cardiomyopathy)` | ~6 of 8 individuals; congenital/early-onset in case | web snippet of PMID 38272033; PMID 37372357 |
| Hypotonia | clinical sign | `HP:0001252 (Hypotonia)` | "often present" per MONDO def; from birth in case | MONDO:1040008; PMID 37372357 |
| Seizures | clinical sign | `HP:0001250 (Seizure)` | Less frequent ("seizures less often") | MONDO:1040008 def |
| Brain structural anomalies | imaging/structural | (no specific term looked up) | "often present" | MONDO:1040008 def |
| Dysmorphic features | physical | (no specific term looked up) | Frontal bossing, ear anomalies, single transverse palmar crease (case) | PMID 37372357 |
| Left ventricular noncompaction | structural | (no specific term looked up) | Diagnosed in case report individual | PMID 37372357 |

**Per-individual characteristics (from the retrieved case report, PMID 37372357; a single p.Arg275His patient):**
- **Age of onset:** Congenital/neonatal. Fetal left-ventricular dilatation first detected at **31 weeks' gestation**; hypotonia and reduced motor activity from birth.
- **Cardiac severity/course:** "moderate dilatation of the left ventricle along with decreased contractility"; minimum post-natal **ejection fraction 31–33%**, improving to 35–37% by month 7, 45% at age 2, and 47.79% at age 3 — i.e., severe neonatal dysfunction with partial recovery.
- **Neurodevelopmental severity:** At age 2, development corresponded to **12–15 months**, with "symptoms of manual and general dyspraxia" and speech limited to "single simple words"; psychomotor skills lagged **3–4 months** during the first year.

**Quality-of-life impact.** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for this disorder. Functional impact is inferred: combined cognitive/speech/motor disability plus heart failure risk implies high care needs; in the case report the child required neonatal intensive care, surgery for pyloric stenosis, and ICU care for RSV bronchiolitis, and died of COVID-19 at ~age 3 (PMID 37372357).

---

## 4. Genetic / Molecular Information

**Causal gene.** *CAMK2D* — "calcium/calmodulin dependent protein kinase II delta," NCBI Gene **817**, located at **chromosome 4q26** (`HGNC:1462`; NCBI Gene esummary; OMIM gene 607708). It encodes the delta chain (δ isozyme) of the multimeric Ca²⁺/calmodulin-dependent protein kinase II; the enzyme family has α, β, γ, and δ chains, and *CAMK2D* undergoes **extensive alternative splicing yielding multiple isoforms with different tissue expression** (NCBI Gene RefSeq summary).

**Pathogenic variants.**
- **Affected gene / IDs:** CAMK2D, `HGNC:1462`, Entrez 817; protein UniProt (not independently retrieved this session).
- **Reported variants (provisional list):** p.Ser79Asn, p.Pro139Leu (c.416C>T), p.Gly210Arg, p.Gln274Pro, **p.Arg275His (c.824G>A)**, p.Leu291Phe, and splice **c.275+1G>T** (web snippets of PMID 38272033 Table 4). Reference transcript for p.Arg275His in the case report: **NM_001321571**, genomic GRCh38 chr4:g.113513909C>T (note LOVD/other sources use NM_001321579.2 and GRCh37 g.114435065C>T) (PMID 37372357; LOVD/ClinVar Miner).
- **Variant classification:** ClinVar lists p.Pro139Leu among variants reported **pathogenic** for neurodevelopmental disorder (ClinVar Miner). The case report did not state an explicit ACMG tier in the retrieved text but reported *in silico* support (SIFT 0.02, CADD 24.6; PolyPhen-2 benign at 0.017) and absence from gnomAD (PMID 37372357).
- **Variant type/class:** Predominantly **missense**; ≥1 **canonical splice-site** (c.275+1G>T). Several cluster in/near the **catalytic (kinase) domain**.
- **Allele frequency:** p.Arg275His **absent from gnomAD**; gene is missense-constrained (Z=3.11, o/e=0.46) (PMID 37372357).
- **Origin:** **Germline**, mostly ***de novo***; at least one apparently inherited/dominant transmission (a sibling in the correction carried p.Arg275His and received a heart transplant). No somatic role.
- **Functional consequence:** The paper concludes **the majority of tested variants are gain-of-function (GoF)**, while **loss-of-function (LoF) variants appear to cause only neurological symptoms** (PMID 38272033 abstract, verbatim fragments: "The majority of the variants tested lead to a gain of function (GoF)" … "loss-of-function (LoF) variants appear to induce only neurological symptoms"). For p.Arg275His specifically, the functional table reportedly showed **increased protein stability and phosphotransferase activity** with neuronal migration similar to wild type — consistent with GoF (web snippet of PMID 38272033; correction summary). The case report rationalized p.Arg275His as disrupting "the interaction with Gln118," "thus destabilizing the autoinhibited state," and increasing "the sensitivity of CaMKIIδ to Ca²⁺/calmodulin" (PMID 37372357).

**Modifier genes.** 16p11.2 microdeletion as a possible neurodevelopmental modifier/confounder (correction, 2025). No other modifiers characterized.

**Epigenetic information.** None specific to this disorder identified (not available).

**Chromosomal abnormalities.** Not intrinsic to the disorder, but the 16p11.2 microdeletion co-occurring in two individuals is relevant (correction, 2025).

---

## 5. Environmental Information

- **Environmental factors:** None established (not applicable to a monogenic disorder).
- **Lifestyle factors:** None established.
- **Infectious agents:** Not causal. Intercurrent infections (RSV bronchiolitis, fatal COVID-19) were clinically important comorbidities in the single case report (PMID 37372357) but are not disease triggers.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A heterozygous *CAMK2D* variant (most often *de novo* missense, e.g., **p.Arg275His**) arises in the germline. *(demonstrated — genetics)* (PMID 38272033; PMID 37372357)
2. For GoF missense variants, the amino-acid change **destabilizes the kinase's autoinhibited state** (e.g., p.Arg275His disrupting the Arg275–Gln118 interaction), **leading to** increased sensitivity to Ca²⁺/calmodulin and/or constitutive (Ca²⁺-independent) kinase activity. *(partly inferred from structural reasoning; partly demonstrated in assays)* (PMID 37372357; functional table of PMID 38272033 per snippet)
3. Elevated/autonomous CaMKIIδ phosphotransferase activity **results in** excess substrate phosphorylation. CaMKIIδ's activity depends on **Thr287 autophosphorylation** (`GO:0046777 (protein autophosphorylation)`), which normally confers Ca²⁺-independent "autonomous" activity after transient Ca²⁺ spikes; GoF variants are inferred to shift the kinase toward this autonomous state. *(inferred for patient variants; mechanism established for CaMKII generally)*
4. **Branch A — Brain:** Dysregulated CaMKIIδ activity in neurons **leads to** impaired neurodevelopment. The paper's title claim is that "CAMK2D plays an important role in neurodevelopment not only in mice but also in humans" (PMID 38272033). Both GoF and LoF variants produce **neurological phenotypes** (intellectual disability, speech/motor delay, behavioral problems), **resulting in** the neurodevelopmental disorder. *(demonstrated clinically; mechanism partly inferred from CAMK2A/CAMK2B paralog biology, PMID 29560374)*
5. **Branch B — Heart:** In cardiomyocytes, GoF CaMKIIδ activity **leads to** dysregulated Ca²⁺ handling and maladaptive signaling, **resulting in dilated cardiomyopathy / contractile dysfunction**. The abstract concludes an "important role for the CAMK2D isozyme in both heart and brain function" (PMID 38272033). Only **GoF** variants are associated with the cardiac phenotype; **LoF variants cause only neurological symptoms** (PMID 38272033). *(demonstrated clinically; cardiomyocyte mechanism supported by mouse cardiology literature, below)*
6. The combined output **is** the dual-system syndrome: neurodevelopmental impairment ± brain anomalies/hypotonia/seizures plus dilated cardiomyopathy.

**Molecular pathways / function.** CaMKIIδ is a serine/threonine kinase with `GO:0004683 (calcium/calmodulin-dependent protein kinase activity)`, acting in Ca²⁺ signaling (`GO:0070588 (calcium ion transmembrane transport)` context) and, in heart, `GO:0055117 (regulation of cardiac muscle contraction)`. Ca²⁺/calmodulin binding relieves autoinhibition; Thr287 autophosphorylation sustains activity. In the brain, CaMKII signaling is central to glutamatergic synaptic plasticity (NCBI Gene RefSeq summary: calcium signaling through this kinase "is important for plasticity at glutamatergic synapses"). Its paralogs *CAMK2A* and *CAMK2B* cause established neurodevelopmental disorders via comparable GoF/LoF mechanisms (Küry/Stephenson et al., PMID 29560374), providing mechanistic analogy.

**Cellular processes / cell types.** Neurons (`CL:0000540 (neuron)`) — synaptic plasticity, and (from paralog/mouse work) neuronal migration/maturation; cardiomyocytes (`CL:0000746 (cardiac muscle cell)`) — excitation–contraction coupling and Ca²⁺ cycling.

**Protein dysfunction.** GoF = increased stability + phosphotransferase activity / lowered activation threshold; LoF = reduced kinase function (neurological only). Dominant mechanism is consistent with heterozygous, often *de novo* variants and a holoenzyme that multimerizes (so variants may also act in a dominant fashion within mixed holoenzymes — inferred).

**Molecular profiling / omics.** Disease-specific transcriptomic/proteomic/metabolomic/single-cell/spatial datasets for this disorder were **not identified** (not available). General data: CaMKIIδ mRNA and protein are "significantly increased in the hearts of patients with dilated cardiomyopathy" (contextual statement, PMID 37372357).

Suggested ontology terms: `GO:0004683`, `GO:0046777`, `GO:0055117`, `GO:0070588`; cell types `CL:0000540 (neuron)`, `CL:0000746 (cardiac muscle cell)`.

---

## 7. Anatomical Structures Affected

- **Primary organs:** **Brain** (`UBERON:0000955 (brain)`), including cerebral cortex (`UBERON:0000956 (cerebral cortex)`) — neurodevelopmental features and structural anomalies; and **heart** (`UBERON:0000948 (heart)`), particularly the **left ventricle myocardium** (`UBERON:0006566 (left ventricle myocardium)`) — dilated cardiomyopathy with reduced ejection fraction and left ventricular noncompaction (PMID 37372357).
- **Body systems:** Central nervous system and cardiovascular system (dual-system disorder).
- **Secondary involvement:** Consequences of heart failure (circulatory instability, neonatal decompensation); gastrointestinal (pyloric stenosis reported in the case — association uncertain) (PMID 37372357).
- **Tissue/cell level:** Neural tissue (neurons, `CL:0000540`) and cardiac muscle tissue (cardiomyocytes, `CL:0000746`).
- **Subcellular level:** Cytoplasmic/dendritic and sarcoplasmic signaling compartments where CaMKIIδ holoenzymes act; Ca²⁺-handling microdomains (inferred; no disorder-specific subcellular localization study retrieved).
- **Lateralization:** Cardiac disease centers on the **left ventricle** (PMID 37372357); brain involvement is not described as lateralized.

---

## 8. Temporal Development

- **Onset:** **Congenital/neonatal to early childhood.** Fetal cardiac dilatation at 31 weeks and neonatal hypotonia in the case report (PMID 37372357); developmental features manifest in infancy/early childhood across the cohort.
- **Onset pattern:** Cardiac component can be **acute/critical in the neonatal period** (severe decompensation hours after birth); neurodevelopmental component is **chronic/insidious**.
- **Progression:** Neurodevelopmental impairment appears **static-to-slowly evolving** (delay apparent and persistent). Cardiac course is variable — in the case report, severe neonatal systolic dysfunction (EF 31–33%) **partially recovered** over 3 years (EF ~45–48%) (PMID 37372357); however, a sibling in the correction progressed to **heart transplant** (correction, 2025), indicating the cardiac phenotype can be severe/progressive in others.
- **Disease duration:** Chronic/lifelong; the single reported case died at ~age 3 from COVID-19 (a comorbid infection, not disease-intrinsic) (PMID 37372357).
- **Remission / critical periods:** No defined remission pattern. Neonatal period is the critical window for cardiac stabilization (intensive support needed).

---

## 9. Inheritance and Population

- **Epidemiology:** No prevalence or incidence estimates exist; the disorder is **ultra-rare**, defined by 8 individuals from 7 families plus 1 independent case (PMID 38272033; PMID 37372357). Prevalence/incidence = **not available**.
- **Inheritance pattern:** **Autosomal dominant**, predominantly ***de novo*** (consistent with heterozygous variants in a missense-constrained gene). At least one familial transmission is implied (affected sibling with the same variant in the correction).
- **Penetrance / expressivity:** Appears **variable**. GoF variants → neurodevelopmental + cardiac; LoF → neurological only (PMID 38272033). Within one family carrying p.Arg275His, one sibling had severe cardiac disease (transplant) **without a history of developmental delay** (correction, 2025) — evidence of variable expressivity. Formal penetrance figures = not available.
- **Genetic anticipation / repeat expansion:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** Not reported / not applicable; gene is missense-constrained and recurrent p.Arg275His absent from gnomAD (PMID 37372357).
- **Population demographics:** No ethnic predilection, geographic clustering, or sex-ratio data established (cohort too small). Age distribution: pediatric-onset.

---

## 10. Diagnostics

- **Genetic testing (primary diagnostic modality):** Diagnosis rests on identifying a heterozygous pathogenic *CAMK2D* variant, typically by **trio whole-exome sequencing** (as in the case report: trio WES on NovaSeq 6000 with xGen Exome Research Panel v2) or whole-genome sequencing; **Sanger confirmation** of *de novo* status (PMID 37372357). **Chromosomal microarray (CMA)** is important **both** to detect the causal gene context and to identify co-occurring CNVs such as the **16p11.2 microdeletion** (the case had a normal CMA; two cohort individuals had the 16p11.2 deletion) (PMID 37372357; correction 2025). *CAMK2D* is included on at least one **Genomics England paediatric/syndromic cardiomyopathy gene panel** (PanelApp; rated Amber/moderate, formerly Green).
- **Variant interpretation aids:** gnomAD constraint (missense Z 3.11, o/e 0.46), absence of the variant in controls, *in silico* predictors (SIFT, CADD, PolyPhen-2), and structural modeling of the autoinhibitory interface (PMID 37372357).
- **Cardiac diagnostics:** **Echocardiography** (defining: LV dilatation, reduced ejection fraction, possible LV noncompaction), fetal echo (dilatation detectable prenatally at ~31 weeks) (PMID 37372357). ECG/functional cardiac testing per cardiomyopathy workup (general practice).
- **Neurodevelopmental assessment:** Developmental/cognitive evaluation; brain MRI (structural anomalies "often present," per MONDO definition).
- **Biomarkers / omics diagnostics:** No validated disease-specific biomarker or omics test (not available).
- **Differential diagnosis:** Other genetic syndromic neurodevelopmental-disorder-with-cardiomyopathy conditions; *CAMK2A*/*CAMK2B*-related neurodevelopmental disorders (paralogs; PMID 29560374); 16p11.2 deletion syndrome; other genetic dilated/noncompaction cardiomyopathies. Distinguishing feature: *CAMK2D* variant with the combined brain+heart (GoF) phenotype.
- **Screening:** No population or newborn screening program. **Cascade genetic testing** of relatives and genetic counseling are appropriate once a variant is identified.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No cohort survival statistics. The single detailed case survived to ~3 years with partial cardiac recovery before dying of COVID-19 (PMID 37372357). A related individual required **cardiac transplantation** (correction, 2025). Prognosis is therefore **heterogeneous**, ranging from partial cardiac recovery to transplant-level heart failure.
- **Morbidity/function:** Expected lifelong intellectual disability, speech and motor impairment, and behavioral problems; cardiac morbidity from dilated cardiomyopathy/heart failure. No standardized disability or QoL measures reported.
- **Complications:** Heart failure, arrhythmia risk (inherent to cardiomyopathy — inferred), need for intensive neonatal support; vulnerability to intercurrent infection (RSV, COVID-19 in the case) (PMID 37372357).
- **Prognostic factors:** Variant mechanism appears prognostically relevant — **GoF variants carry cardiac risk**; **LoF variants are associated with neurological features only** (PMID 38272033). Co-occurring 16p11.2 deletion may worsen the neurodevelopmental outcome (correction, 2025). Severity of neonatal cardiac dysfunction and need for transplant are clinical prognostic markers (PMID 37372357; correction 2025).

---

## 12. Treatment

There is **no disease-specific or targeted therapy**; management is **symptomatic and supportive**, following standard protocols for the two affected systems. No pharmacogenomic, gene, cell, RNA, or targeted therapy for this disorder was identified (not available). No clinical trials specific to this disorder were found on searching.

- **Cardiac management (supportive):** Standard heart-failure/dilated-cardiomyopathy care. In the case report the neonate received **levosimendan** (an inotrope/calcium sensitizer), **inhaled nitric oxide**, and **high-frequency oscillatory ventilation** for acute decompensation; advanced disease in a relative required **heart transplantation** (PMID 37372357; correction 2025). Suggested intervention term: `NCIT (heart transplantation)` — exact NCIT code not looked up this session.
- **Neurodevelopmental management (supportive/rehabilitative):** Early intervention, physical/occupational/speech therapy, behavioral support (standard of care; inferred from phenotype).
- **Surgical:** Non-cardiac surgery as needed for comorbidities (the case had **pyloric stenosis repair**; association with the disorder uncertain) (PMID 37372357).
- **Mechanistic therapeutic note:** Because most pathogenic variants are **gain-of-function**, CaMKII activity modulation is a conceptual (unproven, not clinically available) target; CaMKIIδ inhibition is an active research area in cardiology generally but has **no approved application** here.
- **Treatment outcomes / adverse events:** Not systematically reported for this disorder.

NCIT clinical-intervention term lookups were not performed in this session; specific NCIT codes are therefore not provided (omitted rather than guessed).

---

## 13. Prevention

- **Primary prevention:** Not applicable for *de novo* genetic disease. **Genetic counseling** is the principal preventive tool once a proband is identified — recurrence risk counseling, and for familial variants, **prenatal diagnosis or preimplantation genetic testing** (standard autosomal-dominant counseling; inferred).
- **Secondary prevention:** **Cascade testing** of at-risk relatives; **cardiac surveillance** (serial echocardiography) in variant carriers given the dilated-cardiomyopathy risk, and developmental surveillance/early intervention (inferred from the dual phenotype). Note the 2025 correction's unresolved sibling who carried the variant but was not tested for the 16p11.2 deletion — illustrating the value of complete genetic workup.
- **Tertiary prevention:** Heart-failure management to prevent progression; infection prophylaxis/vaccination against respiratory pathogens given demonstrated vulnerability (the case died of COVID-19) — reasonable but not formally studied.
- **Immunization / public health / environmental interventions:** Not applicable beyond general pediatric care.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human *CAMK2D* (`NCBITaxon:9606 (Homo sapiens)`, Gene 817) has a mouse ortholog **Camk2d** (`NCBITaxon:10090 (Mus musculus)`; NCBI gene search returned multiple candidate IDs and did not unambiguously resolve a single ID in this session — specific mouse Gene ID not confirmed). CaMKIIδ is **highly evolutionarily conserved** among vertebrates.
- **Natural disease in other species:** No naturally occurring CAMK2D-equivalent syndrome in companion animals or wildlife was identified (OMIA not retrieved; likely none recorded). Not applicable / not available.
- **Comparative biology:** CaMKIIδ is the principal cardiac CaMKII isoform across mammals; its role in cardiac hypertrophy/failure is conserved and heavily studied in mice (see §15). The disease abstract itself notes conservation of CAMK2D's neurodevelopmental role "not only in mice but also in humans" (PMID 38272033).
- **Transmission / zoonosis:** Not applicable (genetic disorder).

---

## 15. Model Organisms

*(Claims here come from web-search snippets of the cardiology literature, not full-text reads; PMIDs are provided for the primary cardiac-knockout studies but their details should be confirmed against full text.)*

- **Mouse (`NCBITaxon:10090`, gene *Camk2d*):** The principal model. The disease paper explicitly leverages mouse data for the **neurodevelopmental** role (PMID 38272033). For the **cardiac** role, germline/cardiomyocyte *CaMKIIδ* knockout mice have been characterized:
  - CaMKIIδ-null mice have **normal baseline heart structure/function** but show **attenuated pathological hypertrophy and remodeling after pressure overload**, with reduced progression to failure and less chamber dilation/dysfunction — linking CaMKIIδ to maladaptive cardiac remodeling (e.g., Backs et al., PNAS 2009, PMID 19179290; Ling et al., *J Clin Invest* 2009, PMID 19381018, per search snippets).
  - A later study found CaMKIIδ KO **cannot suppress severe pressure-overload heart failure** and can reduce β-adrenergic cardiac reserve and worsen diastolic function (Cheng et al., per search snippet) — i.e., context/severity-dependent effects.
  - Combined **CaMKIIδ + CaMKIIγ** cardiomyocyte knockout protected against cardiac dysfunction and interstitial fibrosis under stress (search snippet).
- **Model types available:** Germline knockout, cardiomyocyte-specific conditional knockout, and double (δ/γ) knockouts (cardiac literature). Humanized/knock-in models of the specific patient GoF variants were **not identified** as published for this disorder; the Rigter et al. study reportedly used **in vitro kinase/stability assays and neuronal assays** (including neuronal migration readouts for variants such as p.Arg275His) rather than patient-variant mouse models (web snippet of PMID 38272033).
- **Phenotype recapitulation / limitations:** Existing mouse models illuminate CaMKIIδ's cardiac-remodeling function but were developed for **acquired heart failure**, not the human *de novo* GoF neurodevelopmental syndrome; they do not model the combined brain+heart GoF phenotype. A dedicated variant knock-in model capturing both systems appears to be a gap.
- **Other models:** Paralog work in *CAMK2A/CAMK2B* (neurons, mouse) informs the neurodevelopmental mechanism by analogy (PMID 29560374).
- **Resources:** MGI (Camk2d), IMPC/IMSR for mouse alleles (not directly queried this session).

---

## Key References (retrieved this session)

1. **Rigter PMF, de Konink C, Proietti Onori M, et al.** "Role of CAMK2D in neurodevelopment and associated conditions." *American Journal of Human Genetics.* 2024 Feb 1;111(2):364–382. **PMID 38272033**; DOI 10.1016/j.ajhg.2023.12.016; PMCID PMC10870144. *(Defining cohort of 8 individuals/7 families; GoF vs LoF mechanism. Full text not directly retrievable this session; cited from abstract + database records + search snippets.)* — https://pubmed.ncbi.nlm.nih.gov/38272033/
2. **Rigter PMF, et al. (Correction).** *American Journal of Human Genetics.* 2025; DOI 10.1016/j.ajhg.2025.08.001 (indexed as Am J Hum Genet 2025;112(9):2247). *(Discloses 16p11.2 microdeletion in individuals #6/#7; sibling with heart transplant; states further evidence needed for the neurodevelopmental contribution.)* — https://pmc.ncbi.nlm.nih.gov/articles/PMC12460999/
3. **Tolmacheva ER, Shubina J, Kochetkova TO, et al.** "CAMK2D De Novo Missense Variant in Patient with Syndromic Neurodevelopmental Disorder: A Case Report." *Genes (Basel).* 2023 May 28;14(6):1177. **PMID 37372357**; DOI 10.3390/genes14061177. *(Full text retrieved; p.Arg275His / c.824G>A de novo; detailed cardiac + neurodevelopmental phenotype.)* — https://pubmed.ncbi.nlm.nih.gov/37372357/
4. **Küry S, van Woerden GM, Besnard T, et al.** "De novo variants in CAMK2A and CAMK2B cause neurodevelopmental disorders." *Ann Neurol / Am J Hum Genet* 2017. **PMID 29560374.** *(Paralog disorders — mechanistic analogy.)* — https://pubmed.ncbi.nlm.nih.gov/29560374/
5. Cardiac CaMKIIδ knockout mouse studies: **PMID 19179290** (Backs et al., PNAS 2009) and **PMID 19381018** (Ling et al., J Clin Invest 2009) — https://pubmed.ncbi.nlm.nih.gov/19179290/ , https://pubmed.ncbi.nlm.nih.gov/19381018/
6. Identifiers: NCBI Gene 817 (CAMK2D); OMIM gene 607708; `HGNC:1462`; `MONDO:1040008` (EBI OLS4); HPO/GO/CL/UBERON terms as cited inline (EBI OLS4).

---

## Ontology Term Summary (looked up this session)

- Disease: `MONDO:1040008 (CAMK2D-related neurodevelopmental disorder and dilated cardiomyopathy)`
- Gene: `HGNC:1462` (CAMK2D); NCBI Gene 817; OMIM gene 607708
- Phenotypes (HP): `HP:0001249 (Intellectual disability)`, `HP:0001263 (Global developmental delay)`, `HP:0000750 (Delayed speech and language development)`, `HP:0001644 (Dilated cardiomyopathy)`, `HP:0001252 (Hypotonia)`, `HP:0001250 (Seizure)`
- Molecular function / process (GO): `GO:0004683 (calcium/calmodulin-dependent protein kinase activity)`, `GO:0046777 (protein autophosphorylation)`, `GO:0055117 (regulation of cardiac muscle contraction)`, `GO:0070588 (calcium ion transmembrane transport)`
- Cell types (CL): `CL:0000540 (neuron)`, `CL:0000746 (cardiac muscle cell)`
- Anatomy (UBERON): `UBERON:0000955 (brain)`, `UBERON:0000956 (cerebral cortex)`, `UBERON:0000948 (heart)`, `UBERON:0006566 (left ventricle myocardium)`
- Taxa (NCBITaxon): `NCBITaxon:9606 (Homo sapiens)`, `NCBITaxon:10090 (Mus musculus)`

*CHEBI and NCIT terms were not individually looked up this session and are therefore omitted rather than guessed. Several additional HP terms (behavioral abnormality, dysmorphism, left ventricular noncompaction) and the exact mouse Camk2d Gene ID were not resolved and are left unannotated.*

---

**Overall evidence appraisal:** The CAMK2D–heart/brain link is biologically coherent (CaMKIIδ is a major cardiac CaMKII isoform and a conserved neuronal kinase, and its paralogs cause established neurodevelopmental disorders), but the human disease rests on a **single small cohort (8 individuals) plus one case report**, with a published correction that weakens the neurodevelopmental evidence for the recurrent p.Arg275His variant (co-occurring 16p11.2 deletion). Gene–disease validity is curated as **"moderate."** Claims about frequencies, prognosis, and treatment are therefore preliminary, and the exact cohort variant table and per-individual phenotype counts could not be verified against the primary full text in this session.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2025.08.001` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2023.12.016` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37372357`: "the sensitivity of CaMKIIδ to Ca²⁺/calmodulin"
  - closest text in source: "Furthermore, some experimental data suggest that the Arg275His variant can increase the sensitivity of CaMKIIδ to Ca2+/calmodulin [ 19 ]"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 19 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 0 |

19 of 20 terms resolved to a current term; the rest could not be looked up either way.