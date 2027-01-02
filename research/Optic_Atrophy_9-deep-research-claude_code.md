---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T17:13:10.633404'
end_time: '2026-12-24T17:18:57.180986'
duration_seconds: 346.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Optic Atrophy 9
  mondo_id: MONDO:0014571
  category: Mendelian
  causal_genes: ACO2
  omim_id: OMIM:616289
  synonyms: ACO2 autosomal recessive isolated optic atrophy; autosomal recessive isolated
    optic atrophy caused by mutation in ACO2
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
  web_search_requests: 22
  num_turns: 30
  total_cost_usd: 1.795215085
  session_id: 9722e97b-749c-4d02-a3e9-32488c93ce38
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 41
  retrieval_calls: 40
  assistant_text_blocks: 11
citation_count: 34
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 13
  on_topic: 11
  unresolved_references:
  - DOI:10.3389/fncel.2024.1492048
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 16
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 10
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - OMIM:616289
  - OMIM:614559
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Optic Atrophy 9
- **MONDO ID:** MONDO:0014571 (if available)
- **Causal gene(s):** ACO2
- **OMIM:** OMIM:616289
- **Synonyms:** ACO2 autosomal recessive isolated optic atrophy; autosomal recessive isolated optic atrophy caused by mutation in ACO2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Optic Atrophy 9** covering all of the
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

I'll research Optic Atrophy 9 (ACO2-related). Let me start by loading my search tools and gathering sources.

Let me run several searches in parallel to gather foundational sources.

Let me fetch the key primary papers and run additional targeted searches in parallel.

PMC blocks the fetcher. Let me check the proxy README for the fix and try alternative hosts.

Let me try alternative hosts for these papers (Europe PMC and publisher sites don't have the captcha).

WebFetch is blocked by the proxy for most biomedical hosts, but WebSearch returns good extracts. Let me try the non-blocked mirror hosts and run more targeted searches in parallel.

Good progress via search. Let me gather the remaining pieces: OMIM content, mechanism/multi-omics papers, and key ontology IDs.

Let me confirm a few ontology IDs and grab the recent mechanism paper, then I'll write the report.

One more batch to confirm anatomy/cell/subcellular and chemical ontology IDs before writing.

Let me confirm the key HPO phenotype term IDs and species taxon IDs, then write the report.

I have enough well-sourced material to write the report. A note on retrieval: PubMed Central, OMIM, Nature, OUP, and Europe PMC full texts were all blocked by this session's fetch proxy (reCAPTCHA / refused connections), so I worked from web-search extracts (which quote those sources) plus directly confirmed ontology-browser lookups. Where I could not retrieve a primary full text, I cite it by DOI/PMC accession and flag what remains unverified.

---

# Comprehensive Research Report: Optic Atrophy 9 (OPA9, ACO2-related)

**Scope note / interpretation:** This report covers the disease defined by **MONDO:0014571 (optic atrophy 9)** / **OMIM:616289**, caused by variants in **ACO2 (HGNC:118, aconitase 2)**. The OMIM/MONDO entry defines OPA9 strictly as *autosomal recessive* isolated optic atrophy, but the modern literature (Charif et al. 2021) shows ACO2 also causes a more common *autosomal dominant* isolated optic atrophy and that ACO2 disease is a phenotypic continuum spanning isolated optic atrophy through infantile cerebellar-retinal degeneration (ICRD, OMIM:614559). I treat OPA9 as the ACO2 optic-atrophy disorder and cover both allelic forms, flagging which is which, because the knowledge base entry will otherwise miss the dominant form that now dominates the clinical picture.

---

## 1. Disease Information

**Overview.** Optic atrophy 9 is an inherited optic neuropathy caused by variants in **ACO2**, the gene encoding mitochondrial aconitase 2, a tricarboxylic acid (TCA / Krebs) cycle enzyme. It is characterized by early-childhood onset of decreased visual acuity and pallor of the optic discs, with severe visual loss and color-vision deficits by the third decade. The Disease Ontology/MONDO entry describes it as "an optic atrophy characterized by early childhood onset of decreased visual acuity and pallor of the optic discs," caused by homozygous or compound heterozygous ACO2 mutations on chromosome 22q13.2 ([Disease Ontology, via search](https://disorders.eyes.arizona.edu/category/genes/aco2); [MONDO:0014571 on PomBase](https://www.pombase.org/term/MONDO:0014571)).

**Key identifiers** (all verified this session except where noted):
- **MONDO:** MONDO:0014571 (optic atrophy 9) — confirmed ([PomBase](https://www.pombase.org/term/MONDO:0014571))
- **OMIM:** 616289 (OPTIC ATROPHY 9; OPA9) ([OMIM entry page](https://omim.org/entry/616289))
- **MedGen/UMLS:** C4225384 ([MedGen](https://view.ncbi.nlm.nih.gov/medgen/C4225384))
- **Causal gene:** ACO2 — **HGNC:118**, NCBI Gene ID **50**, Ensembl **ENSG00000100412**, UniProt **Q99798** ([NCBI Gene 50](https://www.ncbi.nlm.nih.gov/gene/50); [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000100412-ACO2/summary/gene))
- **LOVD disease:** #04344 (OPA9) ([LOVD](https://databases.lovd.nl/shared/diseases/04344))
- Related allelic disorder: ICRD, OMIM:614559
- **Orphanet / ICD-10/11 / MeSH:** A dedicated Orphanet prevalence class, an ICD-10/11 code, and a MeSH descriptor for OPA9 specifically were **not retrievable** in this session; I flag these as gaps rather than guess.

**Synonyms / alternative names:** OPA9; optic atrophy, type 9; ACO2 autosomal recessive isolated optic atrophy; ACO2-related optic atrophy with or without extraocular features. Gene-level aliases: ACONM, HEL-S-284, ICRD, OCA8 ([NCBI GTR, via search](https://https.ncbi.nlm.nih.gov/gtr/conditions/C4225384)).

**Source of information.** Evidence is from **aggregated disease-level resources** (OMIM, MedGen, MONDO, Disease Ontology) and **small clinical case series / cohort studies**, not from individual-patient EHR data. The largest source is a ~1,000-patient multicenter research cohort (Charif et al. 2021).

---

## 2. Etiology

**Causal factors.** OPA9 is a **monogenic (Mendelian) disorder** caused by pathogenic variants in **ACO2**. No environmental or infectious cause is implicated as primary. ACO2 encodes mitochondrial aconitase, "a component of the Krebs cycle"; the original disease description identified a Ser112Arg ACO2 mutation with severely reduced aconitase activity in patient lymphoblasts ([Spiegel et al. 2012, PMID 22405087, via search](https://pubmed.ncbi.nlm.nih.gov/22405087/)).

**Genetic risk factors.**
- **Biallelic (recessive) ACO2 variants** cause the recessive OPA9 defined by OMIM, and at the severe end cause ICRD. The most common recessive allele is the **founder mutation c.336C>G** (reported recurrently; ten of sixteen ICRD patients in one cohort were homozygous for it) ([search extract, Spiegel/ICRD literature](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Monoallelic (dominant) ACO2 variants** cause the more common dominant isolated optic atrophy; Charif et al. identified 50 probands with dominant ACO2 mutations versus 11 with biallelic variants among ~1,000 optic-atrophy patients, ranking ACO2 as **the third most frequently mutated autosomal gene in inherited optic neuropathies, after OPA1 and WFS1** ([Charif et al. 2021, Brain Communications, DOI 10.1093/braincomms/fcab063, PMC8152918](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- **Consanguinity** is a relevant risk factor for the recessive/ICRD form (founder mutation in a consanguineous population, per the original 2012 description).

**Environmental / lifestyle risk factors.** None established as causal. Because the ACO2 Fe–S cluster is vulnerable to oxidative stress, oxidative-stress–promoting exposures are mechanistically plausible aggravators but were **not demonstrated** in the retrieved literature.

**Protective factors.** No genetic or environmental protective factors (protective alleles, diet, etc.) were identified in retrievable sources. This is a genuine data gap.

**Gene–environment interactions.** Not characterized in retrievable literature beyond the general mechanistic inference that oxidative stress interacts with the labile Fe–S cluster ([Scientific Reports 2020, s41598-020-73557-4, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).

---

## 3. Phenotypes

Phenotypes below are drawn from OMIM/MedGen and the clinical cohorts. Frequencies are approximate.

**Core ocular phenotypes (isolated OPA9):**

| Phenotype | Type | Onset | Course | Frequency | Suggested ontology term |
|---|---|---|---|---|---|
| Optic atrophy / optic disc pallor | Clinical sign | First decade | Progressive | Defining (~all) | **HP:0000648 (Optic atrophy)** (verified, [Monarch](http://monarchinitiative.org/HP:0000648)); optic disc pallor term not verified |
| Decreased/reduced visual acuity | Symptom | First decade | Progressive, severe by 3rd decade | Defining | HP term for reduced visual acuity not verified this session |
| Color vision deficit (red-green dyschromatopsia) | Clinical sign | Later (3rd decade) | Progressive | Common | not verified |
| Central/paracentral scotoma | Clinical sign | Variable | — | Common | not verified |
| Temporal (or diffuse) optic disc pallor | Clinical sign | — | — | In dominant cases, pallor often temporal | not verified |

MedGen lists the clinical features as including **optic atrophy, red-green dyschromatopsia, and optic disc pallor** ([MedGen C4225384](https://view.ncbi.nlm.nih.gov/medgen/C4225384)). OMIM's course: "onset of decreased visual acuity and optic disc pallor in the first decade of life, with severely reduced visual acuity and color vision deficits observed in the third decade" (per secondary extracts of [OMIM:616289](https://omim.org/entry/616289)).

**Variant-level ophthalmic detail:** For the recurrent dominant missense p.Arg671Gln, Charif et al. reported 4 unrelated probands "all showed central scotoma with optic nerve atrophy, which was diffuse in 2 patients and temporal in 2" ([ClinVar VCV001400671](https://www.ncbi.nlm.nih.gov/clinvar/variation/1400671/)).

**Extra-ocular / syndromic phenotypes (recessive end and ICRD):** truncal **hypotonia**, truncal **ataxia**, **seizures**, evolving **microcephaly**, **retinal dystrophy/degeneration** (ERG responses "critically reduced over the first two years of life"), **global brain atrophy predominantly cerebellar**, and reported **spastic paraplegia** with optic atrophy ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087); [spastic paraplegia report, PMID 30689204](https://pubmed.ncbi.nlm.nih.gov/30689204/)). In Charif's cohort, **27% of recessive cases and 11% of dominant cases** had extra-ocular features in addition to optic atrophy ([Charif 2021 extract](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).

**Isolated vs syndromic.** The dedicated ACO2 dataset paper concluded that "ACO2 patients should not be classified separately between isolated and syndromic cases" — the phenotype is a continuum, and some syndromic patients lack optic neuropathy entirely ([Neuville/Charif et al. 2021, Scientific Data, DOI 10.1038/s41597-021-00984-x](https://link.springer.com/10.1038/s41597-021-00984-x)).

**Severity / quality of life.** Recessive cases are more severely affected: ">60% of eyes from the recessive group had a visual acuity lower than 20/200, while most dominant-group eyes stayed above 20/200" ([Charif 2021 extract](https://academic.oup.com/braincomms/article/3/2/fcab063/6214529)). Formal QoL instrument data (EQ-5D/SF-36) specific to OPA9 were **not found**; impact is inferred from degree of bilateral central visual loss (legal blindness in severe cases).

---

## 4. Genetic / Molecular Information

**Causal gene.** ACO2 — HGNC:118; locus **22q13.2**; 18 exons; protein mitochondrial aconitase (UniProt Q99798) ([NCBI Gene 50](https://www.ncbi.nlm.nih.gov/gene/50)).

**Pathogenic variants.**
- **Recessive/ICRD:** recurrent founder missense **c.336C>G** and **p.Ser112Arg**; compound heterozygotes carry numerous private missense variants (e.g., c.854A>G p.Asn285Ser reported in a 2024 case) ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087); [Frontiers Cell Neurosci 2024](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2024.1492048/pdf)).
- **Dominant isolated optic atrophy:** heterozygous missense variants (e.g., recurrent **p.Arg671Gln**) and an in-frame **51-bp deletion** ([ClinVar 1400671](https://www.ncbi.nlm.nih.gov/clinvar/variation/1400671/); [Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
- **Variant types:** predominantly **missense**; also in-frame deletions and other loss-of-function alleles.
- **Classification:** ACO2 variants in ClinVar span pathogenic / likely pathogenic / VUS (ACMG/AMP); ACO2 is a GenCC-curated gene–disease relationship ([GenCC SGC-107294.2](https://thegencc.org/submissions/SGC-107294.2)).
- **Origin:** **germline**. No somatic/cancer role established.
- **Functional consequence:** **loss of function / haploinsufficiency**. The 2020 fibroblast study concluded "a monoallelic mutation in ACO2 is sufficient to promote mitochondrial dysfunction and increased vulnerability to oxidative stress as main drivers of cell death related to optic nerve atrophy" ([Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).

**Modifier genes / epigenetics / chromosomal abnormalities:** No disease modifier genes, epigenetic mechanisms, or large chromosomal rearrangements specific to OPA9 were found in retrievable sources (data gaps). A multi-omic study noted ACO2 variants also reduce **cytoplasmic ACO1 mRNA** expression, suggesting cross-regulation ([Scientific Reports 2026, s41598-026-65565-7; GEO GSE332997](https://www.omicsdi.org/dataset/geo/GSE332997)).

**Suggested ontology terms:** HGNC:118 (ACO2). Allele frequencies of specific variants in gnomAD were not retrieved this session.

---

## 5. Environmental Information

No environmental toxins, radiation, lifestyle factors, or infectious agents are established causes of OPA9; it is a Mendelian mitochondrial-enzyme disorder. The only environmental dimension with mechanistic support is **oxidative stress**, to which the enzyme's labile iron–sulfur cluster is intrinsically sensitive ("This sensitivity might explain the observed accumulation of ACO2 during oxidative stress, subsequently causing mitochondrial oxidative damage") ([Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)). This is a disease-biology inference, not an identified external exposure. **Infectious agents: not applicable.**

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **pathogenic ACO2 variant** (biallelic in recessive disease; monoallelic in dominant disease) **leads to** reduced ACO2 protein level and/or reduced aconitase enzymatic activity. (Demonstrated in patient fibroblasts: "a significant decrease of ACO2 protein in all patient fibroblasts," and reduced aconitase activity in recessive/ICRD cells; in the dominant 51-bp-deletion line protein fell while residual enzyme activity was preserved — consistent with haploinsufficiency) ([Charif 2021, PMC8152918](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918); [Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
2. Reduced aconitase activity **results in** impaired conversion of **citrate → cis-aconitate → isocitrate** in the TCA cycle, **leading to citrate accumulation** — identified as "a crucial determinant in ACO2 physiopathology" ([Scientific Reports 2026, GSE332997](https://www.omicsdi.org/dataset/geo/GSE332997)).
3. TCA-cycle impairment **leads to** reduced respiration using citrate and **decreased mitochondrial OXPHOS** (reduced basal/maximal respiration and spare respiratory capacity in patient fibroblasts) ([Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
4. In parallel, ACO2 dysfunction **results in** reduced **mtDNA copy number** and reduced mtDNA transcription (ACO2 helps maintain mtDNA integrity) — a branch that further compromises the respiratory chain ([Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918); [Scientific Reports 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
5. Energy deficit plus a destabilized **Fe–S cluster** **leads to** increased vulnerability to **oxidative stress** and mitochondrial oxidative damage (inferred as a driver, partly demonstrated) ([Scientific Reports 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
6. These bioenergetic failures **result in** death of **retinal ganglion cells (RGCs)** — a neuronal type exceptionally dependent on mitochondrial function, with very high mitochondrial density at the optic nerve head ([review, PMC8306483](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8306483/)).
7. RGC axonal loss **manifests as** optic nerve atrophy, optic disc pallor, reduced visual acuity, and dyschromatopsia. (In the severe/ICRD branch, additional cerebellar and retinal neurodegeneration produces ataxia, hypotonia, seizures, microcephaly, and retinal dystrophy.)

**Molecular pathway / cellular process / metabolic category coverage:**
- **Molecular function:** aconitate hydratase activity — **GO:0003994** (verified; "catalysis of the reaction citrate = isocitrate"; EC 4.2.1.3; child of **GO:0016836, hydro-lyase activity**) ([AmiGO GO:0003994](https://amigo.geneontology.org/amigo/term/GO:0003994)).
- **Biological process:** tricarboxylic acid cycle (ACO2 annotated to TCA cycle; GO:0006099 term name confirmed but ID not independently verified this session).
- **Metabolic change:** citrate accumulation; impaired TCA flux; reduced OXPHOS.
- **Protein dysfunction:** loss of function / reduced abundance / Fe–S cluster lability.
- **Cellular process:** apoptotic RGC death driven by energy failure and oxidative stress.
- **Immune involvement:** none established (not an autoimmune/inflammatory optic neuropathy).
- **Subcellular compartment:** **mitochondrial matrix (GO:0005759)** within the **mitochondrion (GO:0005739)** (both verified, [AmiGO](https://amigo.geneontology.org/amigo/term/GO:0005739)).

**Molecular profiling.** Multi-omic fibroblast work (transcriptomics + proteomics + metabolomics; GEO **GSE332997**) shows reduced ACO2 protein, reduced ACO2 and ACO1 mRNA, reduced mtDNA, and citrate accumulation ([Scientific Reports 2026](https://www.omicsdi.org/dataset/geo/GSE332997)). RGC mitochondrial-proteome compartmentalization has been mapped as relevant to optic-neuropathy mechanisms ([bioRxiv/Duke 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8306483/)). No OPA9-specific single-cell/spatial or CRISPR-screen data were retrieved.

**Suggested terms:** GO:0003994 (aconitate hydratase activity); GO:0016836 (hydro-lyase activity); GO:0005759 (mitochondrial matrix); GO:0005739 (mitochondrion); CL:0000740 (retinal ganglion cell); CHEBI:16947 (citrate(3−)).

---

## 7. Anatomical Structures Affected

- **Primary organ/structure:** the **eye and optic nerve** — specifically retinal ganglion cells and the optic nerve (optic atrophy). Suggested terms: **CL:0000740 (retinal ganglion cell)** (verified; "axons … make up the optic nerve," soma in retina, [EBI OLS](https://ebi.ac.uk/ols4/ontologies/cl/classes/http:/purl.obolibrary.org/obo/CL_0000740)); **UBERON:0001792 (ganglionic layer of retina)** (verified; "composed primarily of retinal ganglion cell," [EBI OLS](https://ebi.ac.uk/ols4/ontologies/uberon/classes/http:/purl.obolibrary.org/obo/UBERON_0001792)). An optic-nerve UBERON ID was not independently verified this session.
- **Secondary / syndromic involvement (recessive–ICRD end):** **cerebellum** (progressive atrophy), **retina** (dystrophy), **brain** (global atrophy, microcephaly), and reported **mitral valve** dysfunction in ICRD ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Body systems:** nervous/visual system primary; central nervous (cerebellar) and cardiac in the severe form.
- **Tissue/cell level:** nervous tissue; RGCs (CL:0000740); photoreceptor/retinal neurons in ICRD.
- **Subcellular:** mitochondrion / mitochondrial matrix (GO:0005739 / GO:0005759).
- **Lateralization:** optic atrophy is characteristically **bilateral** (central scotomas reported bilaterally) ([ClinVar 1400671](https://www.ncbi.nlm.nih.gov/clinvar/variation/1400671/)).

---

## 8. Temporal Development

- **Onset:** **first decade of life** for isolated OPA9 (decreased acuity + disc pallor); **infancy (first months)** for ICRD ([OMIM:616289](https://omim.org/entry/616289); [Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Onset pattern:** insidious/chronic for isolated optic atrophy; subacute neurodegenerative in ICRD.
- **Progression:** **progressive** — isolated form worsens to "severely reduced visual acuity and color vision deficits … in the third decade"; in ICRD, ERG responses "became critically reduced over the first two years of life" and brain MRI, initially normal, develops progressive cerebellar-predominant atrophy ([OMIM extract](https://omim.org/entry/616289); [Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Severity split:** recessive cases more severe than dominant, "while not significantly earlier" in onset ([Charif 2021](https://academic.oup.com/braincomms/article/3/2/fcab063/6214529)).
- **Course/duration:** chronic, lifelong; **no spontaneous remission** reported. Optic nerve damage is generally permanent.
- **Critical windows:** none specifically validated for OPA9; by analogy to other mitochondrial optic neuropathies, early intervention windows are hypothesized but unproven here.

---

## 9. Inheritance and Population

- **Inheritance patterns:** **Autosomal recessive** (OMIM-defined OPA9; biallelic ACO2) and **autosomal dominant** (monoallelic ACO2 — the more frequent cause of isolated optic atrophy per Charif 2021) ([LOVD #04344](https://databases.lovd.nl/shared/diseases/04344); [Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- **Penetrance:** **incomplete** in dominant families (noted by OMIM) ([OMIM:616289](https://omim.org/entry/616289)).
- **Expressivity:** variable (phenotypic continuum from isolated optic atrophy to multisystem ICRD) ([Scientific Data 2021](https://link.springer.com/10.1038/s41597-021-00984-x)).
- **Consanguinity / founder effect:** relevant to the recessive form; recurrent founder allele **c.336C>G** ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Anticipation / germline mosaicism / carrier frequency:** no OPA9-specific data retrieved (gaps).
- **Epidemiology:** No population prevalence/incidence figure for OPA9 was retrievable; it is a **rare disease**. The best available denominator is relative: among ~1,000 molecularly undiagnosed optic-atrophy patients, 61 carried ACO2 variants, making ACO2 the **third most common autosomal optic-neuropathy gene after OPA1 and WFS1** ([Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- **Demographics:** cohorts are predominantly European; the recessive founder allele was described in a consanguineous population. Sex ratio and detailed age distribution not quantified in retrieved sources.

---

## 10. Diagnostics

- **Clinical/ophthalmic tests:** fundoscopy (optic disc pallor), **visual acuity**, **color vision** testing (red-green dyschromatopsia), **visual fields** (central/paracentral/cecocentral scotoma), **OCT** (RNFL thinning), and **ERG** (critically reduced in ICRD with retinal dystrophy) ([MedGen C4225384](https://view.ncbi.nlm.nih.gov/medgen/C4225384); [Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Imaging:** brain MRI in syndromic/ICRD cases (cerebellar-predominant atrophy, initially normal in first months) ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)).
- **Biochemical:** reduced **aconitase enzyme activity** in patient lymphoblasts/fibroblasts can support the diagnosis ([Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087); [Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- **Genetic testing (definitive):** OPA9 is diagnosed molecularly. Approaches: **gene panels** for inherited optic neuropathies (which should include ACO2), **whole-exome/whole-genome sequencing** (how most ACO2 cases, including ICRD, were originally identified via homozygosity mapping + WES), and single-gene/variant confirmation in ClinVar ([NCBI GTR C4225384](https://https.ncbi.nlm.nih.gov/gtr/conditions/C4225384); [Spiegel 2012](https://pmc.ncbi.nlm.nih.gov/articles/pmid/22405087)). ACO2 is a nuclear gene, so **mitochondrial DNA testing is not the relevant test** despite the mitochondrial phenotype — an important differential point versus LHON.
- **Omics-based diagnostics:** research-stage multi-omic fibroblast signatures (reduced ACO2 protein/mRNA, reduced mtDNA, citrate accumulation) may support variant interpretation ([Scientific Reports 2026, GSE332997](https://www.omicsdi.org/dataset/geo/GSE332997)).
- **Differential diagnosis:** other inherited optic neuropathies — **OPA1 (dominant optic atrophy)**, **WFS1 (Wolfram)**, **LHON (mitochondrial)**, and **SSBP1-related** optic atrophy; distinguished by gene, inheritance, and associated features ([Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918); [SSBP1 paper, PMC8455542](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8455542/)).
- **Screening:** cascade/carrier testing in families with known variants; no population newborn screening program exists for OPA9.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Isolated OPA9 is **not life-limiting**; it is a cause of chronic visual disability. The severe ICRD end of the spectrum is a serious infantile neurodegenerative disorder with high morbidity and can be life-threatening; precise survival statistics were not retrieved.
- **Visual outcome / morbidity:** progressive, often severe bilateral central vision loss. In recessive cases ">60% of eyes … visual acuity lower than 20/200" (i.e., meeting legal-blindness thresholds), versus better preservation in dominant cases ([Charif 2021](https://academic.oup.com/braincomms/article/3/2/fcab063/6214529)).
- **Recovery:** optic nerve damage is generally **permanent**; no established recovery.
- **Prognostic factors:** **zygosity/inheritance mode** (recessive = more severe) is the clearest prognostic factor; presence of extra-ocular/syndromic features indicates the more severe end ([Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- **QoL instruments:** no OPA9-specific EQ-5D/SF-36/PROMIS data retrieved.

---

## 12. Treatment

- **Disease-specific therapy:** **None.** Multiple sources state no treatment is available ("No treatment has been described"; the 2026 study motivates its work by "no treatment is available for ACO2-related disorders") ([Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/print/2898); [Scientific Reports 2026](https://www.omicsdi.org/dataset/geo/GSE332997)). Management is **supportive** — low-vision aids, visual/occupational rehabilitation, and genetic counseling.
- **Idebenone (NCIT term not verified this session):** Approved as **Raxone** in Europe for **LHON** (a *different* mitochondrial optic neuropathy), and used off-label with some benefit in **OPA1** dominant optic atrophy ([EMA Raxone EPAR](https://www.ema.europa.eu/it/medicines/human/EPAR/raxone); [OPA1 idebenone cohort, PMC7187718](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7187718/)). **No evidence** supports idebenone specifically for ACO2/OPA9; benefit should not be assumed to transfer. This is a plausible but unproven candidate.
- **Advanced therapeutics (gene/cell/RNA therapy):** none approved or in trials for OPA9 that were retrievable; ACO2 is a candidate for gene-replacement strategies by analogy to other mitochondrial optic neuropathies, but this is speculative.
- **Pharmacogenomics / targeted / immunotherapy / surgery:** not applicable.
- **Experimental:** no OPA9-specific registered clinical trials (NCT) were retrieved.

Suggested NCIT terms (e.g., for idebenone) could not be verified this session and are omitted to avoid guessing.

---

## 13. Prevention

- **Primary prevention:** none possible for a germline Mendelian disorder beyond **reproductive genetic counseling**. For families with a known ACO2 variant, options include **carrier/cascade testing**, **prenatal testing**, and **preimplantation genetic diagnosis** (standard offerings for Mendelian disease; no OPA9-specific program retrieved).
- **Secondary prevention:** early ophthalmologic evaluation and molecular diagnosis in affected families; monitoring of at-risk relatives.
- **Tertiary prevention:** low-vision rehabilitation to limit disability; neurologic/developmental support in syndromic/ICRD cases.
- **Immunization / public-health / environmental interventions:** not applicable.
- **Genetic counseling:** central to care given both AR and AD inheritance and incomplete penetrance in dominant families ([Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918); [OMIM:616289](https://omim.org/entry/616289)).

---

## 14. Other Species / Natural Disease

- **Taxonomy of relevant species (NCBITaxon, verified):** *Homo sapiens* **9606**; *Drosophila melanogaster* **7227**; *Danio rerio* **7955** ([NCBI Taxonomy](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=7227)).
- **Orthologous genes:** *Drosophila* ortholog **mAcon1** (mitochondrial aconitase 1; DIOPT 14/16, ~71% amino-acid identity to human ACO2); zebrafish ortholog **aco2** (aconitase 2), which ZFIN links to the OPA9 (MONDO:0014571) entry ([FlyBase FBrf0263061](https://flybase.org/reports/FBrf0263061.html); [ZFIN aco2](https://watson.zfin.org/ZDB-GENE-030131-1390)).
- **Natural/veterinary disease:** No naturally occurring companion-animal or wildlife ACO2 optic-atrophy disorder (e.g., in OMIA) was retrieved — a genuine gap/likely absence.
- **Comparative biology / conservation:** aconitase and the TCA cycle are deeply evolutionarily conserved; *Drosophila* mAcon1 null mutants are **embryonic-lethal**, underscoring the enzyme's essential conserved role ([FlyBase](https://flybase.org/reports/FBrf0263061.html)).
- **Zoonotic potential:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Drosophila melanogaster (NCBITaxon:7227):** The principal published disease model. Buhl et al. (*Clinical Genetics*, 2025) paired an ICRD patient carrying novel ACO2 variants with a fly model: RNAi knockdown or overexpression of **mAcon1** pan-neuronally "negatively affected longevity, locomotion, activity, whilst disrupting sleep and circadian rhythms," and **eye-specific mis-expression led to impaired visual synaptic transmission and neurodegeneration** — recapitulating the neurodegenerative and visual phenotype ([PMC12319146](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12319146/)). Limitation: homozygous mAcon1-null flies are embryonic-lethal, and the **human ACO2 gene has not been humanized into flies** ([FlyBase FBrf0263061](https://flybase.org/reports/FBrf0263061.html)).
- **Zebrafish (NCBITaxon:7955):** An **aco2** ortholog exists and is cross-referenced to OPA9 in ZFIN; expression data are catalogued, but **no published aco2-knockout optic-atrophy phenotype** was retrieved ([ZFIN](https://watson.zfin.org/ZDB-GENE-030131-1390)).
- **Mouse:** No dedicated **ACO2 optic-atrophy knockout** mouse was found in retrievable sources (gap). A related **Opa1+/-** dominant optic atrophy mouse shows reduced aconitase activity, linking aconitase to RGC/optic-nerve pathology but as a secondary readout, not an ACO2 model ([Acta Neuropathol Commun 2016, PMC4891995](https://pmc.ncbi.nlm.nih.gov/articles/PMC4891995/figure/acn3305-fig-0001)).
- **In vitro:** **Patient-derived skin fibroblasts** are the main cellular model, used to demonstrate reduced ACO2 protein/activity, reduced OXPHOS, reduced mtDNA, and citrate accumulation ([Scientific Reports 2020, PMC7541502](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/); [Charif 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918); [Scientific Reports 2026, GSE332997](https://www.omicsdi.org/dataset/geo/GSE332997)). No OPA9 iPSC-RGC or organoid model was retrieved.

---

## Key references (as retrieved this session)

- Spiegel R, et al. **ACO2 mutations cause infantile cerebellar-retinal degeneration** (original description; Ser112Arg / c.336C>G founder; reduced lymphoblast aconitase). Am J Hum Genet, 2012. **PMID 22405087** ([link](https://pubmed.ncbi.nlm.nih.gov/22405087/)).
- Charif M, et al. **Dominant ACO2 mutations are a frequent cause of isolated optic atrophy** (61 ACO2 cases; 50 dominant, 11 biallelic; 3rd after OPA1/WFS1; fibroblast functional data). *Brain Communications* 3(2):fcab063, 2021. DOI 10.1093/braincomms/fcab063; **PMC8152918** ([link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152918)).
- Neuville/Charif et al. **ACO2 clinicobiological dataset with extensive phenotype ontology annotation** (continuum; not strictly isolated vs syndromic). *Scientific Data*, 2021. DOI 10.1038/s41597-021-00984-x ([link](https://link.springer.com/10.1038/s41597-021-00984-x)).
- **Haploinsufficiency due to a novel ACO2 deletion causes mitochondrial dysfunction in fibroblasts from a patient with dominant optic nerve atrophy.** *Scientific Reports*, 2020. DOI 10.1038/s41598-020-73557-4; **PMC7541502** ([link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7541502/)).
- **Pathophysiological insights into ACO2-related inherited disorders … multi-omic analyses of patient-derived fibroblasts** (citrate accumulation; reduced ACO2/ACO1 mRNA, mtDNA). *Scientific Reports* (2026), s41598-026-65565-7; GEO **GSE332997** ([link](https://www.omicsdi.org/dataset/geo/GSE332997)).
- Buhl et al. **Infantile Cerebellar-Retinal Degeneration Associated With Novel ACO2 Variants: … Drosophila Model.** *Clinical Genetics*, 2025. **PMC12319146** ([link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12319146/)).
- ACO2 optic-atrophy + spastic paraplegia expanded phenotype. **PMID 30689204** ([link](https://pubmed.ncbi.nlm.nih.gov/30689204/)).
- OMIM:616289 ([link](https://omim.org/entry/616289)); MedGen C4225384 ([link](https://view.ncbi.nlm.nih.gov/medgen/C4225384)); NCBI Gene 50 ([link](https://www.ncbi.nlm.nih.gov/gene/50)); MONDO:0014571 ([link](https://www.pombase.org/term/MONDO:0014571)).

**Verified ontology CURIEs used:** MONDO:0014571 (optic atrophy 9); HGNC:118 (ACO2); GO:0003994 (aconitate hydratase activity); GO:0016836 (hydro-lyase activity); GO:0005759 (mitochondrial matrix); GO:0005739 (mitochondrion); CL:0000740 (retinal ganglion cell); UBERON:0001792 (ganglionic layer of retina); CHEBI:16947 (citrate(3−)); HP:0000648 (optic atrophy); NCBITaxon:9606 (Homo sapiens), NCBITaxon:7227 (Drosophila melanogaster), NCBITaxon:7955 (Danio rerio).

**Principal data gaps (not retrievable this session):** Orphanet ORPHA code/prevalence class, ICD-10/11 and MeSH codes for OPA9; population prevalence/incidence; gnomAD allele frequencies for specific ACO2 variants; sex ratio; formal QoL data; modifier genes and disease-specific epigenetics; registered OPA9 clinical trials; verified HP IDs for optic disc pallor / dyschromatopsia / reduced visual acuity; verified GO:0006099 (TCA cycle) ID; and verified NCIT/CHEBI IDs for idebenone. Full primary-text verification (OMIM, PMC, Nature, OUP, Europe PMC) was blocked by the session's fetch proxy, so quoted figures rely on search-engine extracts of those sources.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fncel.2024.1492048` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 16 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 12 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006099` (2 mentions) - the report calls it "TCA cycle"; GO calls it **tricarboxylic acid cycle**, and lists "TCA cycle" among its other names
- `GO:0005759` (4 mentions) - the report calls it "Subcellular compartment:** **mitochondrial matrix", "mitochondrial matrix"; GO calls it **mitochondrial matrix**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005759` - called "Subcellular compartment:** **mitochondrial matrix", "mitochondrial matrix"
- `NCBITaxon:7955` - called "Zebrafish", "Danio rerio"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616289` (6 mentions)
- `OMIM:614559` (2 mentions)

13 of 16 terms resolved to a current term; the rest could not be looked up either way.