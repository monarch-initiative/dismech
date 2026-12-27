---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:55.745289'
end_time: '2026-12-22T04:29:27.332383'
duration_seconds: 571.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ectodermal Dysplasia-Short Stature Syndrome
  mondo_id: MONDO:0014460
  category: Mendelian
  causal_genes: GRHL2
  omim_id: OMIM:616029
  synonyms: short stature-nail dysplasia-marginal palmoplantar keratoderma-oral hyperpigmentation
    syndrome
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
  - claude-opus-5-6
  web_search_requests: 11
  num_turns: 32
  total_cost_usd: 1.8296102999999992
  session_id: e3c9e5c6-b0e9-498f-8b62-a51fa2d9878c
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 189
  retrieval_calls: 185
  assistant_text_blocks: 8
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 21
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 18
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39932703
  - DOI:10.1093/hmg/ddaf013
  relevance_assessed: 36
  on_topic: 23
  off_topic: 1
  off_topic_references:
  - PMID:22733914
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 99
  verified: 87
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 55
  labels_matching: 55
  not_configured: 1
  not_configured_terms:
  - OMIM:616029
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ectodermal Dysplasia-Short Stature Syndrome
- **MONDO ID:** MONDO:0014460 (if available)
- **Causal gene(s):** GRHL2
- **OMIM:** OMIM:616029
- **Synonyms:** short stature-nail dysplasia-marginal palmoplantar keratoderma-oral hyperpigmentation syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ectodermal Dysplasia-Short Stature Syndrome** covering all of the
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

The shell check rejected the variables, so I'll use plain literal commands.

Direct `curl` needs an approval nobody can give in this run. I'll use web search instead, plus the page-fetch tool in the foreground to read the sources.

The PubMed listing went to the background, so I'll read the other key leads directly while it runs.

All four PubMed list pages loaded (HTTP 200), so I did not need the Europe PMC or eutils fallbacks. Searches 2 and 3 were truncated, so I flag which rows came from the verbatim page text and which came from a model-written summary of the cut-off part. Titles are quoted verbatim from the pages and are all under the 125-character limit.

**Human case reports (other than PMID 25152456): abstracts could not be retrieved.** The three PubMed article pages (27612988, 33810548, 29110737) returned HTTP 203 with a browser-check interstitial, so I have no abstract text to quote. I did not retry them. Search-page snippets are all I have:
- **27612988** (Walne AJ, Haematologica 2016): "Marked overlap of four genetic syndromes with dyskeratosis congenita confounds clinical diagnosis." Snippet: "homozygous missense variants in GRHL2 (2 families) and identical compound heterozygous variants in LIG4 (2 families)." This is a dyskeratosis congenita overlap series, not an ectodermal dysplasia report. It is the only candidate I found that looks like biallelic GRHL2 disease.
- **33810548** (Trebusak Podkrajsek K, Genes (Basel) 2021): "Novel GRHL2 Gene Variant Associated with Hearing Loss: A Case Report and Review of the Literature." Snippet: "We aimed to evaluate the genetic etiology of hearing loss in a family with moderate late-onset hearing loss." Zygosity is not stated in what I have; likely heterozygous.
- **29110737** (Abu-Amero KK, BMC Res Notes 2017): "A microdeletion in the GRHL2 Gene in two unrelated patients with congenital fibrosis of the extra ocular muscles." Zygosity unknown from what I have.

No other candidate looked like a biallelic ectodermal dysplasia case. Search 1 returned only 25152456 for that phenotype.

---

**Search 1: GRHL2 ectodermal dysplasia** (5 results, complete, verbatim)
https://pubmed.ncbi.nlm.nih.gov/?term=GRHL2+ectodermal+dysplasia&size=50

| PMID | First author | Journal | Year | Title |
|---|---|---|---|---|
| 25152456 | Petrof G | Am J Hum Genet | 2014 | "Mutations in GRHL2 result in an autosomal-recessive ectodermal Dysplasia syndrome." |
| 41172132 | Curtis SW | Hum Mol Genet | 2025 | "Haploinsufficiency of GRHL2 is associated with orofacial clefting in humans." |
| 36843855 | Collier AE | iScience | 2023 | "GRHL2 and AP2a coordinate early surface ectoderm lineage commitment during development." |
| 31683705 | Mathiyalagan N | Genes (Basel) | 2019 | "Meta-Analysis of Grainyhead-Like Dependent Transcriptional Networks: A Roadmap for Identifying Novel Conserved Genetic Pathways." |
| 27612988 | Walne AJ | Haematologica | 2016 | "Marked overlap of four genetic syndromes with dyskeratosis congenita confounds clinical diagnosis." |

---

**Search 2: GRHL2 AND (hearing loss OR corneal OR keratoderma OR nail OR short stature)**
https://pubmed.ncbi.nlm.nih.gov/?term=GRHL2+AND+(hearing+loss+OR+corneal+OR+keratoderma+OR+nail+OR+short+stature)&size=100

The page header says 42 results. The verbatim text covers items 1-38. Items 39-42 come from a model summary and are unverified.

| # | PMID | First author | Journal | Year | Title |
|---|---|---|---|---|---|
| 1 | 20301607 | Shearer AE | GeneReviews | 1999 (upd. 2026) | "Genetic Hearing Loss Overview." |
| 2 | 40055553 | Cornejo-Sanchez DM | Eur J Hum Genet | 2025 | "Mendelian non-syndromic and syndromic hearing loss genes contribute to presbycusis." |
| 3 | 37396925 | Wang L | Front Cell Neurosci | 2023 | "Polymorphisms and NIHL: a systematic review and meta-analyses." |
| 4 | 33810548 | Trebusak Podkrajsek K | Genes (Basel) | 2021 | "Novel GRHL2 Gene Variant Associated with Hearing Loss: A Case Report and Review of the Literature." |
| 5 | 41172132 | Curtis SW | Hum Mol Genet | 2025 | "Haploinsufficiency of GRHL2 is associated with orofacial clefting in humans." |
| 6 | 30853467 | Li X | Braz J Otorhinolaryngol | 2020 | "Polymorphism in GRHL2 gene may contribute to noise-induced hearing loss susceptibility: a meta-analysis." |
| 7 | 27083884 | Frejo L | J Neurol | 2016 | "Genetics of vestibular disorders: pathophysiological insights." |
| 8 | 27271650 | Xu X | Int J Environ Res Public Health | 2016 | "Genetic Variation in POU4F3 and GRHL2 Associated with Noise-Induced Hearing Loss in Chinese Population: A Case-Control Study." |
| 9 | 32194886 | He J | Am J Transl Res | 2020 | "Grainyhead-like 2 as a double-edged sword in development and cancer." |
| 10 | 25813183 | Dereure O | Ann Dermatol Venereol | 2015 | "[Palmoplantar keratoderma syndromes: new findings]." |
| 11 | 41368739 | Ma Y | Acta Otolaryngol | 2026 | "A novel GRHL2 nonsense variant impairs auditory function via a gain-of-function mechanism in autosomal dominant hearing loss." |
| 12 | 39932703 | Oziębło D | Hum Mol Genet | 2025 | "Characterization of a novel GRHL2 mutation reveals molecular mechanisms underlying autosomal dominant hearing loss (DFNA28): insights from structural and functional studies." |
| 13 | 31683705 | Mathiyalagan N | Genes (Basel) | 2019 | "Meta-Analysis of Grainyhead-Like Dependent Transcriptional Networks: A Roadmap for Identifying Novel Conserved Genetic Pathways." |
| 14 | 42379497 | Bonnet C | Eur J Med Genet | 2026 | "New insights into the complex genetic architecture of age-related hearing loss." |
| 15 | 25781927 | Kim YR | PLoS One | 2015 | "Evaluation of the contribution of the EYA4 and GRHL2 genes in Korean patients with autosomal dominant non-syndromic hearing loss." |
| 16 | 31696427 | Miao L | Environ Sci Pollut Res Int | 2019 | "An overview of research trends and genetic polymorphisms for noise-induced hearing loss from 2009 to 2018." |
| 17 | 31201376 | Davidson AE | Eur J Hum Genet | 2020 | "CUGC for posterior polymorphous corneal dystrophy (PPCD)." |
| 18 | 21610158 | Han Y | Hum Mol Genet | 2011 | "Grhl2 deficiency impairs otic development and hearing ability in a zebrafish model of the progressive dominant hearing loss DFNA28." |
| 19 | 38233755 | Peng W | BMC Genomics | 2024 | "Whole-genome resequencing of major populations revealed domestication-related genes in yaks." |
| 20 | 41230783 | Li SWR | Acta Ophthalmol | 2026 | "Advances in the genetics of refractive errors: Contributions from the CREAM consortium." |
| 21 | 29455378 | Matyas P | Pathol Oncol Res | 2019 | "Age-Related Hearing Impairment Associated NAT2, GRM7, GRHL2 Susceptibility Gene Polymorphisms and Haplotypes in Roma and Hungarian Populations." |
| 22 | 31232964 | Han B | Medicine (Baltimore) | 2019 | "Association of polymorphisms in grainyhead-like-2 gene with the susceptibility to age-related hearing loss: A systematic review and meta-analysis." |
| 23 | 27318899 | Yang QY | Beijing Da Xue Xue Bao Yi Xue Ban | 2016 | "[Association between grainyhead-like 2 gene polymorphisms and noise-induced hearing loss]." |
| 24 | 32048449 | Wu D | Mol Genet Genomic Med | 2020 | "Clinical and genetic study of 12 Chinese Han families with nonsyndromic deafness." |
| 25 | 26847018 | Lin X | Mol Med Rep | 2016 | "GRHL2 genetic polymorphisms may confer a protective effect against sudden sensorineural hearing loss." |
| 26 | 31233731 | Chung DD | Exp Eye Res | 2019 | "Alterations in GRHL2-OVOL2-ZEB1 axis and aberrant activation of Wnt signaling lead to altered gene transcription in posterior polymorphous corneal dystrophy." |
| 27 | 26400775 | Zhang X | Environ Health | 2015 | "Associations of genetic variations in EYA4, GRHL2 and DFNA5 with noise-induced hearing loss in Chinese population: a case-control study." |
| 28 | 41255877 | Lu Y | Front Aging Neurosci | 2025 | "From genomic discovery to application in age-related hearing loss: a global bibliometric and cross-ethnic analysis." |
| 29 | 24131873 | Li X | Ind Health | 2013 | "Association between genetic variations in GRHL2 and noise-induced hearing loss in Chinese high intensity noise exposed workers: a case-control analysis." |
| 30 | 25152456 | Petrof G | Am J Hum Genet | 2014 | "Mutations in GRHL2 result in an autosomal-recessive ectodermal Dysplasia syndrome." |
| 31 | 26455667 | Sinajon P | Eur J Med Genet | 2015 | "Microdeletion 8q22.2-q22.3 in a 40-year-old male." |
| 32 | 27612988 | Walne AJ | Haematologica | 2016 | "Marked overlap of four genetic syndromes with dyskeratosis congenita confounds clinical diagnosis." |
| 33 | 23813623 | Vona B | Am J Med Genet A | 2013 | "Confirmation of GRHL2 as the gene for the DFNA28 locus." |
| 34 | 29499165 | Liskova P | Am J Hum Genet | 2018 | "Ectopic GRHL2 Expression Due to Non-coding Mutations Promotes Cell State Transition and Causes Posterior Polymorphous Corneal Dystrophy 4." |
| 35 | 30682115 | Liu WH | PLoS One | 2019 | "Mutation screening in non-syndromic hearing loss patients with cochlear implantation by massive parallel sequencing in Taiwan." |
| 36 | 37745294 | Forrester-Gauntlett B | Front Cell Dev Biol | 2023 | "Grainyhead-like 2 is required for morphological integrity of mouse embryonic stem cells and orderly formation of inner ear-like organoids." |
| 37 | 32271766 | Pontikos N | PLoS One | 2020 | "Phenogenon: Gene to phenotype associations for rare genetic diseases." |
| 38 | 21557239 | Lin YH | Laryngoscope | 2011 | "The grainyhead-like 2 gene (GRHL2) single nucleotide polymorphism is not associated with age-related hearing impairment in Han Chinese." |
| 39* | 35174971 | Liskova P | Acta Ophthalmol | 2022 | "Posterior corneal vesicles are not associated with the genetic variants that cause posterior polymorphous corneal dystrophy." |
| 40* | 42842691 | Verma A | Cornea | 2027 (Epub 2026 Aug 31) | "A Novel GRHL2 Intronic Variant in Familial Posterior Polymorphous Corneal Dystrophy: Clinical, Histopathological, and Genetic Insights Across Generations." |
| 41* | 26915689 | Hosoya M | Sci Rep | 2016 | "Distinct Expression Patterns Of Causative Genes Responsible For Hereditary Progressive Hearing Loss In Non-Human Primate Cochlea." |
| 42* | 17921507 | Van Laer L | Hum Mol Genet | 2008 | "The grainyhead like 2 gene (GRHL2), alias TFCP2L3, is associated with age-related hearing impairment." |

\* Items 39-42 come from the model summary, not verbatim text, and are unverified. The summary's claim of "5 results" conflicts with the page header (42).

---

**Search 3: GRHL2 AND (neural tube OR knockout OR keratinocyte OR barrier OR asthma)** (69 results)
https://pubmed.ncbi.nlm.nih.gov/?term=GRHL2+AND+(neural+tube+OR+knockout+OR+keratinocyte+OR+barrier+OR+asthma)&size=100

Items 1-39 are verbatim. Items 40-69 come from a model summary and are unverified. No asthma-specific hit appeared in the verbatim portion.

| # | PMID | First author | Journal | Year | Title |
|---|---|---|---|---|---|
| 1 | 28196803 | Nikolopoulou E | Development | 2017 | "Neural tube closure: cellular, molecular and biomechanical mechanisms." |
| 2 | 36691073 | Wang Z | Cell Commun Signal | 2023 | "GRHL2-controlled gene expression networks in luminal breast cancer." |
| 3 | 42528827 | Wang Y | Front Immunol | 2026 | "GRHL2 contributes to the maintenance of intestinal epithelial barrier integrity during LPS-induced injury." |
| 4 | 31340691 | Chen W | J Dent Res | 2019 | "Porphyromonas gingivalis Impairs Oral Epithelial Barrier through Targeting GRHL2." |
| 5 | 39402063 | Chen T | Cell Death Dis | 2024 | "GRHL2 regulates keratinocyte EMT-MET dynamics and scar formation during cutaneous wound healing." |
| 6 | 28459369 | Ma L | Tumour Biol | 2017 | "Grainyhead-like 2 in development and cancer." |
| 7 | 28636799 | Boivin FJ | Ann N Y Acad Sci | 2017 | "Transcriptional mechanisms coordinating tight junction assembly during epithelial differentiation." |
| 8 | 38770264 | Zhao F | Immunotargets Ther | 2024 | "Targeted siRNA Therapy for Psoriasis: Translating Preclinical Potential into Clinical Treatments." |
| 9 | 38300806 | de Vries ME | Development | 2024 | "Grainyhead-like 2 interacts with noggin to regulate tissue fusion in mouse." |
| 10 | 32194886 | He J | Am J Transl Res | 2020 | "Grainyhead-like 2 as a double-edged sword in development and cancer." |
| 11 | 31171776 | Nikolopoulou E | Nat Commun | 2019 | "Spinal neural tube closure depends on regulation of surface ectoderm identity and biomechanics by Grhl2." |
| 12 | 37364051 | Crane-Smith Z | Hum Mol Genet | 2023 | "A non-coding insertional mutation of Grhl2 causes gene over-expression and multiple structural anomalies including cleft palate, spina bifida and encephalocele." |
| 13 | 38656794 | Yurtdas ZY | J Am Soc Nephrol | 2024 | "Grainyhead-like 2 Deficiency and Kidney Cyst Growth in a Mouse Model." |
| 14 | 39484404 | Elmas A | bioRxiv [Preprint] | 2024 | "Expression-Driven Genetic Dependency Reveals Targets for Precision Medicine." |
| 15 | 30311575 | Kang MK | Crit Rev Oncog | 2018 | "Regulation of Epithelial Cell Proliferation, Differentiation, and Plasticity by Grainyhead-Like 2 During Oral Carcinogenesis." |
| 16 | 35212419 | Liu C | J Periodontal Res | 2022 | "Soy isoflavones alleviate periodontal destruction in ovariectomized rats." |
| 17 | 39897079 | Ito F | Front Cell Dev Biol | 2025 | "GRHL2-HER3 and E-cadherin mediate EGFR-bypass drug resistance in lung cancer cells." |
| 18 | 23254293 | Chen W | Cell Death Dis | 2012 | "Grainyhead-like 2 (GRHL2) inhibits keratinocyte differentiation through epigenetic mechanism." |
| 19 | 31683705 | Mathiyalagan N | Genes (Basel) | 2019 | "Meta-Analysis of Grainyhead-Like Dependent Transcriptional Networks: A Roadmap for Identifying Novel Conserved Genetic Pathways." |
| 20 | 26826389 | Zhu H | Biochem Biophys Res Commun | 2016 | "MiR-217 is down-regulated in psoriasis and promotes keratinocyte differentiation via targeting GRHL2." |
| 21 | 29237740 | Hinze C | J Am Soc Nephrol | 2018 | "GRHL2 Is Required for Collecting Duct Epithelial Barrier Function and Renal Osmoregulation." |
| 22 | 33638290 | de Vries M | Dev Dyn | 2021 | "Delineating the roles of Grhl2 in craniofacial development through tissue-specific conditional deletion and epistasis approaches in mouse." |
| 23 | 25813183 | Dereure O | Ann Dermatol Venereol | 2015 | "[Palmoplantar keratoderma syndromes: new findings]." |
| 24 | 29735981 | Chen W | Oncogenesis | 2018 | "Grainyhead-like 2 (GRHL2) knockout abolishes oral cancer development through reciprocal regulation of the MAP kinase and TGF-beta signaling pathways." |
| 25 | 32974388 | Sundararajan V | Front Mol Biosci | 2020 | "Spotlight on the Granules (Grainyhead-Like Proteins) - From an Evolutionary Conserved Controller of Epithelial Trait to Pioneering the Chromatin Landscape." |
| 26 | 30189017 | De Castro SCP | Hum Mol Genet | 2018 | "Overexpression of Grainyhead-like 3 causes spina bifida and interacts genetically with mutant alleles of Grhl2 and Vangl2 in mice." |
| 27 | 32005677 | Carpinelli MR | Dis Model Mech | 2020 | "Inactivation of Zeb1 in GRHL2-deficient mouse embryos rescues mid-gestation viability and secondary palate closure." |
| 28 | 38833344 | Elfeky M | Microsc Microanal | 2024 | "Expression Patterns of Grainyhead-Like 2 and Ovo-Like 2 in Mouse Mammary Gland Development During Pregnancy, Lactation, and Weaning." |
| 29 | 41609417 | Elmas A | Gigascience | 2026 | "Expression-driven genetic dependency reveals targets for precision oncology." |
| 30 | 36283337 | Deng Z | Biochem Biophys Res Commun | 2022 | "Inhibition of retinoic acid signaling impairs cranial and spinal neural tube closure in mice lacking the Grainyhead-like 3 transcription factor." |
| 31 | 26778584 | Walentin K | Bioessays | 2016 | "The basal chorionic trophoblast cell layer: An emerging coordinator of placenta development." |
| 32 | 29443638 | Chen W | J Dent Res | 2018 | "Human Papillomavirus 16 E6 Induces FoxM1B in Oral Keratinocytes through GRHL2." |
| 33 | 40905249 | Tamilkumar VN | Biol Open | 2025 | "Epithelial fusion is mediated by a partial epithelial-mesenchymal transition." |
| 34 | 26527742 | Gao X | J Cell Biol | 2015 | "GRHL2 coordinates regeneration of a polarized mucociliary epithelium from basal stem cells." |
| 35 | 21377456 | Pyrgaki C | Dev Biol | 2011 | "Grainyhead-like 2 regulates neural tube closure and adhesion molecule expression during neural fold fusion." |
| 36 | 32324317 | Wang Y | J Cell Mol Med | 2020 | "GRHL2 induces liver fibrosis and intestinal mucosal barrier dysfunction in non-alcoholic fatty liver disease via microRNA-200 and the MAPK pathway." |
| 37 | 20654612 | Rifat Y | Dev Biol | 2010 | "Regional neural tube closure defined by the Grainy head-like transcription factors." |
| 38 | 22379025 | Cieply B | Cancer Res | 2012 | "Suppression of the epithelial-mesenchymal transition by Grainyhead-like-2." |
| 39 | 28040329 | Yu X | Pathol Res Pract | 2017 | "MicroRNA-194 regulates keratinocyte proliferation and differentiation by targeting Grainyhead-like 2 in psoriasis." |
| 40* | 26903501 | Ray HJ | Development | 2016 | "Grainyhead-like 2 downstream targets act to suppress epithelial-to-mesenchymal transition during neural tube closure." |
| 41* | 21693562 | Marean A | Hum Mol Genet | 2011 | "Folic acid supplementation can adversely affect murine neural tube closure and embryonic survival." |
| 42* | 28278050 | Faddaoui A | Cell Cycle | 2017 | "Suppression of the grainyhead transcription factor 2 gene (GRHL2) inhibits the proliferation, migration..." |
| 43* | 25152456 | Petrof G | Am J Hum Genet | 2014 | "Mutations in GRHL2 result in an autosomal-recessive ectodermal Dysplasia syndrome." |
| 44* | 33181142 | Bojanowski K | J Invest Dermatol | 2021 | "Isosorbide Di-(Linoleate/Oleate) Stimulates Prodifferentiation Gene Expression to Restore the Epidermal Barrier..." |
| 45* | 25788534 | Aue A | J Am Soc Nephrol | 2015 | "A Grainyhead-Like 2/Ovo-Like 2 Pathway Regulates Renal Epithelial Barrier Function and Lumen Expansion." |
| 46* | 33239393 | Hinze C | J Am Soc Nephrol | 2021 | "Kidney Single-cell Transcriptomes Predict Spatial Corticomedullary Gene Expression and Tissue Osmolality Gradients." |
| 47* | 20938050 | Chen W | J Biol Chem | 2010 | "Grainyhead-like 2 enhances the human telomerase reverse transcriptase gene expression by inhibiting DNA..." |
| 48* | 42600283 | Wang S | Immunobiology | 2026 | "Exploring the mechanism underlying negative pressure wound therapy in promoting the healing of diabetic..." |
| 49* | 37745294 | Forrester-Gauntlett B | Front Cell Dev Biol | 2023 | "Grainyhead-like 2 is required for morphological integrity of mouse embryonic stem cells and orderly..." |
| 50* | 27564454 | Edwards W | Dev Dyn | 2016 | "Identification of a novel progenitor cell marker, grainyhead-like 2 in the developing pituitary." |
| 51* | 21262862 | Brouns MR | Hum Mol Genet | 2011 | "Over-expression of Grhl2 causes spina bifida in the Axial defects mutant mouse." |
| 52* | 31782997 | de Vries M | Dev Biol | 2020 | "Interrogating the Grainyhead-like 2 (Grhl2) genomic locus identifies an enhancer element that..." |
| 53* | 39767750 | Wang S | Biomedicines | 2024 | "Enhanced Wound Healing and Autogenesis Through Lentiviral Transfection of Adipose-Derived Stem Cells..." |
| 54* | 20978075 | Werth M | Development | 2010 | "The transcription factor grainyhead-like 2 regulates the molecular composition of the epithelial apical..." |
| 55* | 26989192 | Fong KS | Dis Model Mech | 2016 | "A mutation in the tuft mouse disrupts TET1 activity and alters the expression of genes that are crucial..." |
| 56* | 34111109 | Hass MR | PLoS Genet | 2021 | "Runx1 shapes the chromatin landscape via a cascade of direct and indirect targets." |
| 57* | 29309642 | Ming Q | Nucleic Acids Res | 2018 | "Structural basis of gene regulation by the Grainyhead/CP2 transcription factor family." |
| 58* | 29499165 | Liskova P | Am J Hum Genet | 2018 | "Ectopic GRHL2 Expression Due to Non-coding Mutations Promotes Cell State Transition and Causes..." |
| 59* | 42708304 | Li C | Comb Chem High Throughput Screen | 2026 | "EDAR-Mediated Cell Fate Determination via the PGTM Network: A Potential Landscape Analysis." |
| 60* | 26085095 | Mehrazarin S | J Biol Chem | 2015 | "The p63 Gene Is Regulated by Grainyhead-like 2 (GRHL2) through Reciprocal Feedback and Determines the..." |
| 61* | 16831572 | Auden A | Gene Expr Patterns | 2006 | "Spatial and temporal expression of the Grainyhead-like transcription factor family during murine development." |
| 62* | 23690579 | Gao X | Proc Natl Acad Sci U S A | 2013 | "Evidence for multiple roles for grainyhead-like 2 in the establishment and maintenance of human..." |
| 63* | 31255469 | Kurita M | J Dermatol Sci | 2019 | "Development of de novo epithelialization method for treatment of cutaneous ulcers." |
| 64* | 21081122 | Boglev Y | Dev Biol | 2011 | "The unique and cooperative roles of the Grainy head-like transcription factors in epidermal development..." |
| 65* | 30017589 | Chen AF | Cell Stem Cell | 2018 | "GRHL2-Dependent Enhancer Switching Maintains a Pluripotent Stem Cell Transcriptional Subnetwork..." |
| 66* | 24665375 | Tanimizu N | Tissue Barriers | 2013 | "Role of grainyhead-like 2 in the formation of functional tight junctions." |
| 67* | 24046446 | Tanimizu N | J Cell Sci | 2013 | "Hepatic biliary epithelial cells acquire epithelial integrity but lose plasticity to differentiate into..." |
| 68* | 43200035 | Deng Z | Mol Cancer | 2026 | "KIF11 inhibition remodels lineage state and sensitizes castration-resistant prostate cancer to..." |
| 69* | 42478343 | Sheen K | Oral Dis | 2026 | "Transcriptome Analysis Reveals Distinct Molecular Signatures Between Erosive and Non-Erosive Oral Lichen Planus." |

\* Items 40-69 come from the model summary and are unverified. The summary's first entry duplicates item 39 (28040329).

---

**Search 4: Cited in PMID 25152456** (36 results, complete, verbatim)
https://pubmed.ncbi.nlm.nih.gov/?linkname=pubmed_pubmed_citedin&from_uid=25152456&size=100

PubMed's "cited in" list includes off-topic items, such as the boar seminal plasma and retinoblastoma papers.

| PMID | First author | Journal | Year | Title |
|---|---|---|---|---|
| 25152456 | Petrof G | Am J Hum Genet | 2014 | "Mutations in GRHL2 result in an autosomal-recessive ectodermal Dysplasia syndrome." |
| 42793043 | Hu J | Genes (Basel) | 2026 | "Comorbid Auditory and Visual Dysfunction: From Pathogenic Genes to Gene Therapy." |
| 41890106 | Boileau RM | bioRxiv [Preprint] | 2026 | "KMT2C and KMT2D amplify GRHL2-driven enhancer activation." |
| 41266629 | Sun G | Nat Aging | 2026 | "Reprogramming the GRHL2-CDK19 axis by gene therapy alleviates prostate aging." |
| 41172132 | Curtis SW | Hum Mol Genet | 2025 | "Haploinsufficiency of GRHL2 is associated with orofacial clefting in humans." |
| 40086444 | Liu J | Stem Cell Reports | 2025 | "FOXO4-SP6 axis controls surface epithelium commitment by mediating epigenomic remodeling." |
| 39725818 | Huang H | Cell Mol Life Sci | 2024 | "Retinoic acid drives surface epithelium fate determination through the TCF7-MSX2 axis." |
| 37928735 | Feng Y | Front Neurosci | 2023 | "Recent advances in genetic etiology of non-syndromic deafness in children." |
| 37745294 | Forrester-Gauntlett B | Front Cell Dev Biol | 2023 | "Grainyhead-like 2 is required for morphological integrity of mouse embryonic stem cells and orderly formation of inner ear-like organoids." |
| 37364051 | Crane-Smith Z | Hum Mol Genet | 2023 | "A non-coding insertional mutation of Grhl2 causes gene over-expression and multiple structural anomalies including cleft palate, spina bifida and encephalocele." |
| 36843855 | Collier AE | iScience | 2023 | "GRHL2 and AP2a coordinate early surface ectoderm lineage commitment during development." |
| 35620002 | Gómez-Romero L | R Soc Open Sci | 2022 | "The regulatory landscape of retinoblastoma: a pathway analysis perspective." |
| 35269877 | Gasperoni JG | Int J Mol Sci | 2022 | "Grainyhead-like (Grhl) Target Genes in Development and Cancer." |
| 34338889 | Al Mutery A | Hum Genet | 2022 | "Genetic etiology of hereditary hearing loss in the Gulf Cooperation Council countries." |
| 33810548 | Trebusak Podkrajsek K | Genes (Basel) | 2021 | "Novel GRHL2 Gene Variant Associated with Hearing Loss: A Case Report and Review of the Literature." |
| 33029213 | Parrilla I | Anim Reprod | 2020 | "Boar seminal plasma: current insights on its potential role for assisted reproductive technologies in swine." |
| 32974388 | Sundararajan V | Front Mol Biosci | 2020 | "Spotlight on the Granules (Grainyhead-Like Proteins) - From an Evolutionary Conserved Controller of Epithelial Trait to Pioneering the Chromatin Landscape." |
| 32271766 | Pontikos N | PLoS One | 2020 | "Phenogenon: Gene to phenotype associations for rare genetic diseases." |
| 31921921 | Martinez CA | Front Vet Sci | 2019 | "Seminal Plasma Modifies the Transcriptional Pattern of the Endometrium and Advances Embryo Development in Pigs." |
| 31782997 | de Vries M | Dev Biol | 2020 | "Interrogating the Grainyhead-like 2 (Grhl2) genomic locus identifies an enhancer element that regulates palatogenesis in mouse." |
| 31683705 | Mathiyalagan N | Genes (Basel) | 2019 | "Meta-Analysis of Grainyhead-Like Dependent Transcriptional Networks: A Roadmap for Identifying Novel Conserved Genetic Pathways." |
| 30853467 | Li X | Braz J Otorhinolaryngol | 2020 | "Polymorphism in GRHL2 gene may contribute to noise-induced hearing loss susceptibility: a meta-analysis." |
| 30733655 | Poot M | Mol Syndromol | 2019 | "The Right Gene, Expressed at the Wrong Time, or at the Wrong Place." |
| 30202019 | Inman GJ | Nat Commun | 2018 | "The genomic landscape of cutaneous SCC reveals drivers and a novel azathioprine associated mutational signature." |
| 29772684 | Williams MA | Genes (Basel) | 2018 | "The Changing Landscape in the Genetic Etiology of Human Tooth Agenesis." |
| 29499165 | Liskova P | Am J Hum Genet | 2018 | "Ectopic GRHL2 Expression Due to Non-coding Mutations Promotes Cell State Transition and Causes Posterior Polymorphous Corneal Dystrophy 4." |
| 29309642 | Ming Q | Nucleic Acids Res | 2018 | "Structural basis of gene regulation by the Grainyhead/CP2 transcription factor family." |
| 29110737 | Abu-Amero KK | BMC Res Notes | 2017 | "A microdeletion in the GRHL2 Gene in two unrelated patients with congenital fibrosis of the extra ocular muscles." |
| 28448023 | Ware KE | J Vis Exp | 2017 | "Induction of Mesenchymal-Epithelial Transitions in Sarcoma Cells." |
| 27612988 | Walne AJ | Haematologica | 2016 | "Marked overlap of four genetic syndromes with dyskeratosis congenita confounds clinical diagnosis." |
| 27271650 | Xu X | Int J Environ Res Public Health | 2016 | "Genetic Variation in POU4F3 and GRHL2 Associated with Noise-Induced Hearing Loss in Chinese Population: A Case-Control Study." |
| 26915689 | Hosoya M | Sci Rep | 2016 | "Distinct Expression Patterns Of Causative Genes Responsible For Hereditary Progressive Hearing Loss In Non-Human Primate Cochlea." |
| 26527742 | Gao X | J Cell Biol | 2015 | "GRHL2 coordinates regeneration of a polarized mucociliary epithelium from basal stem cells." |
| 26177923 | Menke C | Genesis | 2015 | "Grhl2 is required in nonneural tissues for neural progenitor survival and forebrain development." |
| 26115030 | Habib R | PLoS One | 2015 | "A Novel Locus for Ectodermal Dysplasia of Hair, Nail and Skin Pigmentation Anomalies Maps to Chromosome 18p11.32-p11.31." |
| 26069269 | Mlacki M | Exp Biol Med (Maywood) | 2015 | "Recent discoveries concerning the involvement of transcription factors from the Grainyhead-like family in cancer." |

Note that 26115030 is an ectodermal dysplasia paper, but its locus is on 18p, not GRHL2.

Answers below are from the text I already read (https://pmc.ncbi.nlm.nih.gov/articles/PMC4157147/). No new fetch was made. Each quote is under 125 characters.

**1. Short stature.** "The clinical features were noted in early infancy and comprised short stature (≤25th percentile), nail dystrophy and/or loss". It is listed among the features of the affected individuals as a group. No per-person value is given, and there are no height SDS or GH data.

**2. Dysphagia.** "Two affected sisters (ED-02 VI-3 and VI-5) had dysphagia with evident esophageal strictures." This is 2 of 6 affected.

**3. Anaemia and transfusion.** "One individual (ED-01 IV-4) had severe iron-deficiency anemia requiring blood transfusion." The only cause given is "iron-deficiency". No source of iron loss or workup is described.

**4. Heterozygous carriers and deafness.** "none of the heterozygous carriers of either missense mutation in GRHL2 had any deafness." The paper also says "the lack of deafness in the heterozygotes (and some homozygotes) in our pedigrees", so some homozygotes were also not deaf. The number of carriers is not stated.

**5. Subcellular location of mutant GRHL2.** The text and abstract do not agree.
- Abstract: "cytoplasmic translocation of GRHL2".
- Results text: "the signal was not at the periphery and instead showed a fragmented punctate nuclear localization".
- Figure 3B legend: "a lack of any cell membrane labeling".
- Control, for comparison: "GRHL2 staining in control keratinocytes was seen both at cell-cell contact areas and within the nucleus".

The text describes nuclear localization, not cytoplasmic. The abstract's wording is not supported by the results text.

**6. Adhesion and trypsin detachment.**
- "No differences were noted for cell adhesion between mutant and control cells" (Figure 3C, three experiments).
- "mutant cells detached from fibronectin much faster than normal human keratinocyte controls after exposure to trypsin". Figure 3D shows the same. No numbers are given.

The abstract's "adhesion defects" corresponds to the faster de-adhesion, not to adhesion itself.

**7. Direction of change.**
- CLDN3, CLDN4, RAB25: increased. "we noted increases in CLDN3 (MIM 602910), CLDN4 (MIM 602909), and RAB25" (in whole skin by transcriptome and qPCR, and in cultured keratinocytes by qPCR). Claudin 4 immunolabelling was also increased in two individuals' skin.
- CDH1 (E-cadherin): reduced. "immunostaining with E-cadherin showed reduced expression and qPCR showed downregulation of this transcript". The text does not name CDH1 in that sentence.
- TERT: reduced. "We also noted reduced expression of TERT in the affected individuals' skin and keratinocytes".
- GRHL1 and GRHL3: increased. "a contrasting increase in GRHL1 (MIM 609786) and GRHL3" (qPCR in skin from three individuals, plus keratinocytes and fibroblasts from one).
- AQP7: increased. "the latter of which was expressed 50×–100× more in affected skin than in control skin". AQP5 is also increased.

**8. S100A8 and S100A9.** Reduced. "Two-fold or greater reduction in gene expression was noted for S100A8 and S100A9, known targets for GRHL1." The text does not name the platform for this sentence. It appears to come from the Table S11 selection.

**9. Asthma GO term.** "the top enriched GO disease among the downregulated transcripts in our microarray data was asthma" (Table S10).

**10. Telomere length, dyskeratosis congenita, treatment.**
- Telomere length: not measured or reported. Absent.
- Dyskeratosis congenita: not mentioned. Absent.
- Telomerase: discussed only as background. "Overexpression of GRHL2 in normal keratinocytes increases telomerase activity and increases replicative life span". Telomerase activity was not measured in these patients.
- Treatment: no treatment is described except the transfusion for anaemia (item 3).

**11. Sexes in pedigrees and deaths.**
- The text gives sex only for the two pictured individuals in the Figure 1 legend: "an affected 8-year-old male (from pedigree ED-01) and an affected 12-year-old female (from pedigree ED-02)". The legend does not give their individual IDs.
- "two affected sisters (ED-02 VI-3 and VI-5)" makes those two female.
- The pedigree diagrams (Figure 1A and 1B) were not readable in the text I received, so sexes for the other individuals are unknown to me.
- Deaths: no death of an affected child is mentioned. This is not stated.

**12. Which pedigree carries p.Tyr398His.** The paper never states this directly. The results list "c.1192T>C (p.Tyr398His) in exon 9 and c.1445T>A (p.Ile482Lys)" in order, and mention "ten in family ED-01 and six in family ED-02", without linking each variant to a family.

Two other statements point the other way. The abstract says the immortalized keratinocytes and transcriptome were for "p.Ile482Lys", and the results say that work used ED-02 subjects. So ED-02 carries p.Ile482Lys. By elimination, ED-01 carries p.Tyr398His. This is my inference, not an explicit statement.

**13. Hair and sweating.**
- "No individual showed any wound-healing defect, blistering tendency, hair or sweating abnormalities, or other developmental anomalies." This applies to the affected individuals.
- "None of the parents had any skin, hair, teeth, nail, or hearing abnormalities."
- Mouse only: "Grhl1−/− mice show hair loss and palmoplantar keratoderma" (background citation, not a finding of this study).
- The abstract does not mention hair or sweating. No other human hair or sweating findings are reported.

The Uludağ repository copy looks like the Walne PDF, which may contain the clinical tables I'm missing.

The clinical table is readable here. One last check: the earlier Family 10 case report (ref. 25) and a few HPO IDs.

# Ectodermal Dysplasia-Short Stature Syndrome (GRHL2; OMIM 616029; MONDO:0014460): Research Report

**Scope and evidence base**
- The disease is identified here by MONDO:0014460, OMIM 616029 and the causal gene *GRHL2*. It is distinct from the dominant *GRHL2* disorders, which are deafness DFNA28 and corneal dystrophy PPCD4.
- I found only two primary reports of patients with biallelic *GRHL2* variants: Petrof 2014 (PMID 25152456) and Walne 2016 (PMID 27612988). Together they describe 4 families and 9 affected people.
- An extended web search and PubMed listings found no further biallelic families from 2017–2026.
- Frequencies are therefore very imprecise. Statements about prognosis and treatment are mostly inferred from other conditions, and are marked as such.
- I read Petrof's main text but not its supplements. For Walne I read the main PDF, including Table 2. The OMIM and Orphanet pages blocked automated access, so I did not read them directly.

---

## 1. Disease Information

**Overview.** This is a very rare autosomal recessive ectodermal dysplasia caused by homozygous missense variants in *GRHL2*, HGNC:2799 (grainyhead like transcription factor 2). The gene encodes an epithelial transcription factor.
- Core features are nail dystrophy or loss, marginal palmoplantar keratoderma, hypodontia, enamel hypoplasia, oral hyperpigmentation and short stature.
- Some patients also have dysphagia, sensorineural deafness or asthma (PMID 25152456, [PMC4157147](https://pmc.ncbi.nlm.nih.gov/articles/PMC4157147/), 2014).
- Hair and sweating were normal in the original families, unlike in many ectodermal dysplasias: "No individual showed any wound-healing defect, blistering tendency, hair or sweating abnormalities" (PMC4157147).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0014460 (nail and teeth abnormalities-marginal palmoplantar keratoderma-oral hyperpigmentation syndrome) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014460) |
| OMIM (disease / gene) | 616029 / 608576 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/GRHL2) |
| Orphanet | 423454 | OLS4 cross-reference |
| UMLS / MedGen | C4014987 / 863424 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/863424) |
| GARD | 0017703 | OLS4 cross-reference |
| SNOMED CT | 764995008 | MedGen |
| ICD-11 | LD27.0Y (as mapped by KEGG) | [KEGG H03029](https://www.kegg.jp/entry/H03029) |
| ICD-10, MeSH | No specific code retrieved | – |

**Synonyms** (OLS4): ectodermal dysplasia/short stature syndrome; ectodermal dysplasia-short stature syndrome; short stature-nail dysplasia-marginal palmoplantar keratoderma-oral hyperpigmentation syndrome; ECTDS.

**Parent classes** ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0014460)): MONDO:0019287 (ectodermal dysplasia syndrome), MONDO:0017672 (focal palmoplantar keratoderma) and MONDO:0019289 (hyperpigmentation of the skin).

**Source of information.** The data come from published family reports. Database entries are derived from them: every HPO annotation for OMIM:616029 cites PMID 25152456 ([HPO/JAX](https://ontology.jax.org/api/network/annotation/OMIM:616029)).

---

## 2. Etiology

- **Cause.** The cause is genetic: homozygous germline missense variants in the GRHL2 DNA-binding domain (PMID 25152456; PMID 27612988).
- **Genetic risk factors.** Having two heterozygous carrier parents is the risk setting. All four reported families were consanguineous (PMID 25152456; PMID 27612988, Table 2). No modifier genes or susceptibility loci have been reported.
- **Environmental risk factors.** None have been reported.
- **Protective factors.** None have been reported, genetic or environmental.
- **Gene-environment interactions.** None have been shown in this disease. Two related findings are hypothesis-generating only:
  - *Porphyromonas gingivalis* reduces GRHL2 and junction proteins and impairs the oral epithelial barrier. "Grhl2 KO impaired the expression of the junction proteins at the junctional epithelium" (PMID 31340691, 2019; mouse and cell data).
  - Common *GRHL2* variants have been studied in noise-induced hearing loss, including by meta-analysis (PMID 30853467, 2020; title-level review only).

---

## 3. Phenotypes

Onset is early: features "were noted in early infancy" (PMC4157147). Petrof counts are from HPO/JAX and the paper text. Walne data are reported per family (Table 2).

| Phenotype | HPO term | Petrof 2014 (n=6) | Walne Family 9 (2 siblings, Kuwait) | Walne Family 10 (1 patient, Turkey) |
|---|---|---|---|---|
| Nail dystrophy | HP:0008404 (Nail dystrophy) | 6/6 | Yes | Yes |
| Nail loss or absence | HP:0001798 (Anonychia) | Present, not counted | – | – |
| Small nails | HP:0001804 (Hypoplastic fingernail); HP:0001800 (Hypoplastic toenails) | In pictured patients | – | – |
| Marginal palmoplantar keratoderma | HP:0000982 (Palmoplantar keratoderma) | 6/6 | – | – |
| Focal hyperkeratosis of dorsal hands and feet | HP:0000962 (Hyperkeratosis) | Present, not counted | – | – |
| Knuckle pads | HP:0032541 (Knuckle pad) | In pictured patients | – | – |
| Oral mucosal pigmentation | HP:0010284 (Intra-oral hyperpigmentation) | Present, not counted | "Abnormal skin pigmentation": yes | "Abnormal skin pigmentation": yes |
| Tongue pigmentation | HP:6001529 (Tongue hyperpigmentation) | In pictured patients | – | – |
| Hypodontia | HP:0000668 (Hypodontia) | 6/6 | Abnormal dentition | Abnormal dentition |
| Delayed tooth eruption | HP:0000684 (Delayed eruption of teeth) | 6/6 | – | – |
| Enamel hypoplasia | HP:0006297 (Enamel hypoplasia) | 6/6 | – | – |
| Short stature / growth restriction | HP:0004322 (Short stature) | 6/6 (see caution) | Yes | Yes |
| Sensorineural deafness | HP:0000407 (Sensorineural hearing impairment) | 3/6 | Not listed | Not listed |
| Asthma | HP:0002099 (Asthma) | 3/6 | – | – |
| Dysphagia with stricture | HP:0002015 (Dysphagia); HP:0002043 (Esophageal stricture) | 2/6 (sisters) | Not listed | Not listed |
| Severe iron-deficiency anemia | HP:0001891 (Iron deficiency anemia) | 1/6, transfused | Normal blood counts | See bone marrow row |
| Leukoplakia | HP:0002745 (Oral leukoplakia) | Not described in the text I read* | Yes | Yes |
| Bone marrow failure | HP:0005528 (Bone marrow hypocellularity); HP:0001980 (Megaloblastic bone marrow) | Not reported | No | Yes: Hb 89 g/L, reduced cellularity, megaloblastic changes |
| Renal | HP:0000104 (Renal agenesis) | Not reported | "Recurrent infections" (listed under kidney) | Renal agenesis |
| Gonadal abnormality | – | Not reported | – | Yes, type not specified |
| Epidermal acanthosis (biopsy) | HP:0025092 (Epidermal acanthosis) | 3/3 | – | – |

*Walne's Table 2 marks leukoplakia as present in ECTDS generally. A dash means the feature was not listed, which does not prove it was absent.

**Cautions for curation**
- **Short stature is loosely defined.** Petrof used "short stature (≤25th percentile)". That is far milder than usual clinical definitions, and no height scores or growth hormone data were given.
- **Walne's growth term is broad.** "Growth restriction" there also covers intrauterine growth restriction and low birth weight. HP:0001510 (Growth delay) may fit those families better.
- **Family 10 may be atypical.** Renal agenesis, gonadal abnormality and marrow failure come from one patient in a consanguineous family. A second recessive disorder cannot be excluded (my inference).

**Severity and progression.** No longitudinal data exist. Severity varies outside the core skin, nail and dental features. Deafness appeared in early infancy, unlike the later-onset DFNA28 (PMC4157147).

**Quality of life.** No EQ-5D, SF-36 or similar data exist. Likely burdens are painful or thickened soles, poor chewing and dental appearance, hearing-related communication difficulty and impaired swallowing (inferred).

---

## 4. Genetic / Molecular Information

**Gene.** *GRHL2* (HGNC:2799) is at 8q22.3. Identifiers are NCBI Gene 79977, Ensembl ENSG00000083307 and UniProt Q6ISB3. Previous symbols are *DFNA28* and *TFCP2L3* (HGNC).

**Pathogenic variants** (all germline, homozygous, missense, in the DNA-binding domain)

| Variant (NM_024915) | rsID / GRCh38 chr8 position | Families | ClinVar | In silico |
|---|---|---|---|---|
| c.1192T>C, p.Tyr398His (exon 9) | rs587777737 / 101619632 | Petrof ED-01 (assignment by elimination) | VCV000156216, likely pathogenic, single submitter | PolyPhen-2 0.984; SIFT deleterious |
| c.1445T>A, p.Ile482Lys (exon 11) | rs587777738 / 101632325 | Petrof ED-02; Walne Family 9 | VCV000156217, pathogenic, no assertion criteria | PolyPhen-2 0.994 (Petrof), 0.917 (Walne); SIFT deleterious |
| c.1213C>A, p.Pro405Thr | None returned / 101619653 | Walne Family 10 | Not among the records I retrieved | PolyPhen-2 0.995; SIFT deleterious |

Sources: PMC4157147; PMID 27612988; [Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000646743:c.1192T%3EC?content-type=application/json); [ClinVar summaries](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=4528931,156216,156217).

**Population frequency**
- Petrof's variants were absent from 1000 Genomes, about 1,200 in-house exomes and 260 ethnically matched control chromosomes (PMC4157147).
- Walne's variants were absent from ExAC (PMID 27612988).
- VEP returned no allele frequencies. I did not query gnomAD directly.

**Functional consequence: reduced function is likely, but the exact class is unsettled**
- GRHL2 mRNA was reduced, and protein was "markedly reduced or undetectable" in p.Ile482Lys patient keratinocytes (PMC4157147).
- In a reporter assay, however, p.Ile482Lys "had a similar effect on the promoter as the wild type GRHL2" ([PMID 39932703](https://doi.org/10.1093/hmg/ddaf013), 2025; HEK293T cells). The transactivation defect seen with the DFNA28 variants tested therefore does not apply to it.
- The best fit is a hypomorphic allele that acts mainly by lowering GRHL2 abundance (my synthesis). p.Tyr398His and p.Pro405Thr have no functional data that I could find.

**Other *GRHL2* disorders**

| Disorder | Mechanism | Evidence |
|---|---|---|
| MONDO:0012083 (autosomal dominant nonsyndromic hearing loss 28) | "both GRHL2 haploinsufficiency and gain-of-function contribute to HL" | PMID 39932703 |
| Same, p.Tyr216Ter | "support a gain-of-function mechanism in DFNA28" | PMID 41368739 (2026) |
| MONDO:0054832 (corneal dystrophy, posterior polymorphous, 4) | Intronic variants causing ectopic expression in corneal endothelium | PMID 29499165 (2018) |
| Orofacial clefting | De novo and loss-of-function variants, "strongly supporting GRHL2 as a risk locus for OFCs" | PMID 41172132 (2025) |

**Modifier genes.** None have been established. GRHL1 and GRHL3 were increased in patient tissue (PMC4157147). That could be partial compensation, but this is untested.

**Epigenetics.** No methylation or chromatin study of patients was found. Normal GRHL2 functions relevant here are covered in Section 6.

**Chromosomal abnormalities.** None have been reported for this syndrome.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none reported as contributors. This is a Mendelian disorder.
- **Infectious agents:** not applicable as a cause. The *P. gingivalis* finding (PMID 31340691) gives a theoretical reason for careful periodontal care only.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Homozygous missense variants in the GRHL2 DNA-binding domain** lead to markedly reduced GRHL2 mRNA and protein. *Demonstrated for p.Ile482Lys only (PMC4157147).*
2. **Low and mislocalized GRHL2** results in loss of its normal signal at cell contacts, leaving "a fragmented punctate nuclear localization". *Demonstrated in one immortalized patient line.* The abstract instead says "cytoplasmic translocation of GRHL2", so the paper is internally inconsistent.
3. **Reduced GRHL2 activity** leads to altered expression of epithelial target genes, including lower E-cadherin. *Expression change demonstrated in patients. Direct regulation demonstrated in mouse and cell models (PMID 20978075).*
4. **Altered junction composition** results in elongated keratinocytes that "failed to form intact cell junctions", with reduced membrane E-cadherin and ZO-2. *Demonstrated in vitro (PMC4157147).* The chain then branches:
   - **4a. Epidermis.** Abnormal proliferation and terminal differentiation (raised Ki-67) lead to acanthosis, hyperkeratosis and keratoderma. *Histology demonstrated, causal link inferred.*
   - **4b. Nail and tooth epithelium.** Faulty epithelial morphogenesis leads to nail dystrophy, hypodontia and enamel hypoplasia. *Inferred. I found no direct GRHL2 study of ameloblasts or nail matrix.*
   - **4c. Esophagus.** Fragile or poorly differentiated epithelium leads to stricture and dysphagia. *Inferred.*
   - **4d. Airway.** Disturbed bronchial epithelial programs lead to asthma. *Inferred from GRHL2 function in airway cells (PMID 23690579).*
   - **4e. Inner ear.** Defective otic epithelium leads to sensorineural deafness. *Inferred from zebrafish (PMID 21610158).*
   - **4f. Telomerase.** Reduced GRHL2 leads to lower TERT expression. *Demonstrated.* This is proposed to explain the overlap with dyskeratosis congenita. *Speculative, because telomeres were normal (PMID 27612988).*
   - **4g. Growth.** The cause of short stature is unknown. GRHL2 "expression is highest in the embryonic and early postnatal pituitary" in mice (PMID 27564454), but no pituitary or growth hormone defect has been shown in patients.
   - **4h. Kidney.** Impaired renal epithelial morphogenesis may lead to renal agenesis. *Proposed by the authors for one patient (PMID 27612988).*

### Molecular pathways

- **Junctional program.** "Grhl2 specifically associates with cis-regulatory elements localized at the Cldn4 core promoter" and with an E-cadherin intronic element (PMID 20978075, 2010; mouse).
- **OVOL2 axis.** GRHL2 transactivates *Ovol2*, E-cadherin, *Cldn4* and *Rab25* in renal epithelium. "Ovol2 induction alone was sufficient to bypass the requirement of Grhl2 for E-cadherin, Cldn4, and Rab25 expression." (PMID 25788534, 2015).
- **ZEB1 / miR-200 axis.** In *Grhl2*-null embryos, loss of Ovol1/2 and miR-200 raises Zeb1 (PMID 32005677, 2020). GRHL2 also controls EMT-to-MET reversion in healing keratinocytes (PMID 39402063, 2024).
- **p63 loop.** "ChIP revealed direct GRHL2 binding to the p63 promoter." The two genes regulate each other in human keratinocytes (PMID 26085095, 2015).

### Unexplained finding

*CLDN3*, *CLDN4* and *RAB25* were **increased** in patient tissue (PMC4157147). Loss of a direct activator would predict a decrease. Compensation by GRHL1 or GRHL3 is one possible explanation, but it is unproven. A simple "loss of claudin-4" model should not be entered as fact for this disease.

### Protein dysfunction

- Crystal structures of the GRHL1 and GRHL2 DNA-binding domains exist (PMID 29309642, 2018; GRHL2 is [PDB 5MR7](https://www.rcsb.org/structure/5MR7)).
- The fold is related to that of p53 ([PMC5829564](https://pmc.ncbi.nlm.nih.gov/articles/PMC5829564)).
- I found no structural analysis of the three disease variants.

### Cell behavior

- "No differences were noted for cell adhesion between mutant and control cells". However, mutant cells detached from fibronectin faster after trypsin exposure (PMC4157147).
- The "adhesion defects" in the abstract therefore appear to mean easier detachment, not failed attachment.

### Transcriptomics (whole skin, two p.Ile482Lys patients; PMC4157147)

- 359 transcripts were up and 344 were down in both patients (fold change ≥2).
- Downregulated networks included immune-response signaling, cell-cell and cell-matrix adhesion, and migration.
- "the top enriched GO disease among the downregulated transcripts in our microarray data was asthma".
- *AQP7* was 50–100 times higher, *AQP5* was also up, and *S100A8* and *S100A9* were at least two-fold lower.
- Upregulated terms included transcriptional control of lipid biosynthesis. No direct metabolic study was done.

### Epigenetic roles of GRHL2 (normal keratinocytes)

- GRHL2 represses epidermal differentiation complex genes: "GRHL2 impairs epidermal differentiation by inhibiting EDC gene expression through epigenetic mechanisms" (PMID 23254293, 2012).
- It keeps the *TERT* promoter hypomethylated: "GRHL2 knockdown notably repressed telomerase activity and cell proliferation." (PMID 20938050, 2010).

### Immune involvement

No immunodeficiency was shown. Immunoglobulins were normal in the Petrof patients. Asthma was present in 3 of 6.

### Proteomics, metabolomics, single-cell and spatial data

I found none for this disease.

### Suggested ontology terms

- **GO processes:** GO:0070830 (bicellular tight junction assembly); GO:0007043 (cell-cell junction assembly); GO:0034332 (adherens junction organization); GO:0007160 (cell-matrix adhesion); GO:0030216 (keratinocyte differentiation); GO:0008544 (epidermis development); GO:0061436 (establishment of skin barrier); GO:0001837 (epithelial to mesenchymal transition); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0032210 (regulation of telomere maintenance via telomerase); GO:0042472 (inner ear morphogenesis)
- **GO function:** GO:0001228 (DNA-binding transcription activator activity, RNA polymerase II-specific)
- **Cell types:** CL:0000312 (keratinocyte); CL:0002187 (basal cell of epidermis); CL:0002328 (bronchial epithelial cell); CL:0002252 (epithelial cell of esophagus); CL:0000059 (ameloblast), the last by inference
- **Genes:** HGNC:1748 (CDH1); HGNC:2046 (CLDN4); HGNC:18238 (RAB25); HGNC:11828 (TJP2); HGNC:15804 (OVOL2); HGNC:11642 (ZEB1); HGNC:11730 (TERT); HGNC:17923 (GRHL1); HGNC:25839 (GRHL3); HGNC:640 (AQP7)

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0001003 (skin epidermis); UBERON:0013777 (skin of palm of manus); UBERON:0013778 (skin of sole of pes); UBERON:0001705 (nail); UBERON:0001091 (calcareous tooth); UBERON:0001752 (enamel); UBERON:0003729 (mouth mucosa); UBERON:0001723 (tongue) |
| Variable | UBERON:0001846 (internal ear); UBERON:0001844 (cochlea); UBERON:0002185 (bronchus); UBERON:0001043 (esophagus) |
| Single family or patient | UBERON:0002371 (bone marrow); UBERON:0002113 (kidney) |
| Subcellular | GO:0005634 (nucleus); GO:0005911 (cell-cell junction); GO:0005923 (bicellular tight junction) |

- **Tissue type:** mainly epithelial.
- **Skin distribution:** keratoderma favors the margins of the palms and soles. The authors state it is "unclear why the most prominent skin scaling was found around the margins of the soles" (PMC4157147).
- **Laterality:** not formally reported.

---

## 8. Temporal Development

- **Onset:** early infancy, HP:0003593 (Infantile onset), 6/6 (HPO/JAX). The onset pattern is insidious (inferred).
- **Course:** described as lifelong. No staging system, progression rate or remission data exist.
- **Age at report:** examples are 8 and 12 years (Petrof), and 5, 10 and 27 years (Walne, Table 2).
- **Critical periods:** none defined. Early childhood is a practical window for hearing and dental care (inferred).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Segregation was confirmed in both studies.
- **Prevalence, incidence and carrier frequency:** unknown. Only 4 families have been published.
- **Penetrance:** appears complete for core features in reported homozygotes, but ascertainment bias is likely.
- **Expressivity:** variable for deafness, asthma, esophageal and blood findings.
- **Carriers:** "none of the heterozygous carriers of either missense mutation in GRHL2 had any deafness" (PMC4157147). This matters because other heterozygous *GRHL2* variants cause DFNA28.
- **Consanguinity:** 4 of 4 families.
- **Geography:** three Kuwaiti families and one Turkish family.
- **Possible founder effect:** p.Ile482Lys was found in two reports of Kuwaiti families. This could reflect a founder allele, related kindreds or overlapping ascertainment. No haplotype analysis was found.
- **Sex ratio:** both sexes are affected. Numbers are too small for a ratio.
- **Anticipation and germline mosaicism:** not reported. Anticipation is not expected with missense variants.

---

## 10. Diagnostics

**Clinical and laboratory findings**
- Blood counts, biochemistry, immunoglobulins and thyroid function were normal in the Petrof patients, apart from one with iron-deficiency anemia.
- Family 10 had anemia with a hypocellular, megaloblastic marrow (PMID 27612988).
- No disease-specific biomarker exists.

**Biopsy (nonspecific)**
- Light microscopy shows "mild acanthosis and hyperkeratosis".
- Electron microscopy was unremarkable, including hemidesmosomes and desmosomes.
- Ki-67 was increased. Findings were "not diagnostic for any known inherited skin disease" (PMC4157147).

**Telomere length**
- It was normal in the *GRHL2* patients tested (n=2), which helps separate this syndrome from classical dyskeratosis congenita. "All patients had multiple somatic features of dyskeratosis congenita but not the characteristic short telomeres." (PMID 27612988).

**Genetic testing**
- **Exome sequencing**, NCIT:C101295 (Whole Exome Sequencing), identified the gene in both studies and is the best-supported approach.
- **Gene panels:** *GRHL2* is rated Green (high evidence, biallelic) on the Genomics England ectodermal dysplasia panel, upgraded from Amber in January 2023 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/553/gene/GRHL2/)). Walne and colleagues recommend adding *GRHL2* to testing in patients diagnosed clinically with dyskeratosis congenita.
- **Targeted testing** suits relatives once the family variant is known.
- **Genome sequencing**, NCIT:C101294 (Whole Genome Sequencing), is reasonable if the exome is negative (inferred).
- **Karyotype, FISH, mitochondrial and repeat-expansion tests** have no specific role.
- MedGen lists 9 GTR tests.

**Suggested baseline assessment** (inferred from reported features): audiology, dental review with imaging, growth measurement, full blood count with iron studies, asthma assessment, swallowing history with contrast study or endoscopy if symptomatic, and renal ultrasound.

**Diagnostic criteria:** no formal criteria exist.

**Differential diagnosis**

| Condition | Distinguishing points |
|---|---|
| MONDO:0015780 (dyskeratosis congenita) | Short telomeres (typically below the 1st centile); telomere-gene variants |
| MONDO:0011405 (poikiloderma with neutropenia) | *USB1* variants; neutropenia |
| MONDO:0011686 (DNA ligase IV deficiency) | *LIG4* variants; microcephaly, immune deficiency |
| Other ectodermal dysplasias | Hair or sweating defects, absent in the Petrof families |
| DFNA28 | Dominant, usually isolated hearing loss |

The first three rows draw on PMID 27612988.

**Screening:** no newborn screening program was identified. Cascade testing of relatives is appropriate once variants are known.

---

## 11. Outcome / Prognosis

- **Survival and life expectancy:** no data. No deaths were mentioned in the text I read. The oldest reported patient with a stated age was 27.
- **Morbidity:** expected from keratoderma, dental disease, hearing loss, asthma and dysphagia.
- **Complications reported:** esophageal stricture (2), transfusion-requiring iron-deficiency anemia (1) and marrow failure (1).
- **Cancer risk:** unknown. Walne and colleagues saw no apparent increase, but "this may be due to the small numbers of patients". Leukoplakia supports periodic oral examination (inferred).
- **Recovery:** the underlying disorder is lifelong.
- **Prognostic factors:** none established. Both Petrof patients in ED-01 who were deaf also had asthma, and strictures occurred only in ED-02. Six patients cannot establish a genotype-phenotype link.

---

## 12. Treatment

**No disease-specific treatment exists**, and no treatment outcomes have been published beyond one blood transfusion. A search for *GRHL2* returned 0 studies on [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=GRHL2&pageSize=20). The options below are extrapolated from other conditions.

| Problem | Option and NCIT term | Evidence (indirect unless noted) |
|---|---|---|
| Keratoderma | Emollients; urea, CHEBI:16199 (urea); salicylic acid, NCIT:C61934 (Salicylic Acid), CHEBI:16914 (salicylic acid) | Described as usual first-line keratolytics in [PPK reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC9128927) |
| Severe keratoderma | Oral retinoids, NCIT:C68299 (Retinoid) | Oral retinoids "appear to be the most efficient treatment", but not in all PPK forms and with variable tolerance (PMID 32307694, 2021). No data in *GRHL2* disease |
| Esophageal stricture | NCIT:C70908 (Esophageal Dilation) | In dystrophic epidermolysis bullosa: technical success 87/90 procedures (96.7%), dysphagia score fell from 2.50 to 0.72 (PMID 22733914, 2012). Another series had one perforation in 56 dilatations (PMID 27133813) |
| Hypodontia, enamel defects | NCIT:C60718 (Dental Restoration); NCIT:C63718 (Dental Implant) | Implant survival 88.5–97.6% in ectodermal dysplasia, but patients under 18 "have a higher risk of failure" (PMID 19548409, 2009) |
| Hearing loss | NCIT:C183182 (Hearing Aid); NCIT:C157820 (Cochlear Implant) | No syndrome-specific outcomes found |
| Asthma | NCIT:C29712 (Anti-asthmatic Agent) | Standard care; no syndrome-specific data |
| Anemia | NCIT:C210688 (Iron Supplement); NCIT:C15192 (Blood Transfusion) | Transfusion used in one patient (direct evidence, PMC4157147) |

- **Cautions.** Retinoids carry important pregnancy and skeletal safety concerns. That is general clinical knowledge, not something retrieved here, and should be checked against current drug labels before use in children.
- **Growth hormone.** No evidence supports or excludes benefit.
- **Pharmacogenomics, gene, cell and RNA therapies.** None were found. In principle, correction would need care, because both too little and too much Grhl2 are harmful in mouse development (PMID 31171776).
- **Care model.** Multidisciplinary care is sensible: dermatology, dentistry, audiology, gastroenterology, respiratory medicine, hematology and genetics (inferred).

---

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling). Carrier couples have a 25% risk per pregnancy under standard recessive inheritance. Prenatal or preimplantation testing is technically possible once the family variants are known, but I found no reported use.
- **Carrier counseling:** the known missense carriers had no deafness. This should not be extended to truncating *GRHL2* variants, which are associated with dominant hearing loss (PMID 33810548).
- **Secondary prevention:** early hearing, dental, growth and blood count checks in affected children and siblings (inferred).
- **Tertiary prevention:** foot care, dental hygiene, asthma control and prompt assessment of dysphagia (inferred).
- **Immunization, public health measures and drug prophylaxis:** no disease-specific measures. Routine vaccination has no known contraindication based on the sources reviewed.

---

## 14. Other Species / Natural Disease

- **Natural disease:** OMIA has no *GRHL2* entry ("No phene records found", [OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=GRHL2)). No breed associations or veterinary relevance were identified.
- **Transmission:** not applicable, as this is a genetic disorder.

| Species | Gene (NCBI Gene ID) |
|---|---|
| NCBITaxon:10090 (Mus musculus) | *Grhl2* (252973) |
| Rat | *Grhl2* (299979) |
| Dog | *GRHL2* (481985) |
| NCBITaxon:7955 (Danio rerio) | *grhl2a* (555744); *grhl2b* (100034503) |
| NCBITaxon:7227 (Drosophila melanogaster) | *grh* (37038) |

**Conservation.** Grhl2 is "an epithelium-specific mammalian homolog of Drosophila Grainyhead" (PMID 20978075). Its role in epithelial junctions is seen in fish, mice and human cells.

---

## 15. Model Organisms

I found no knock-in model of the human variants, and no model reproduces the full syndrome.

| Model | Key findings | Relevance and limits |
|---|---|---|
| Mouse *Grhl2* null or ENU mutants | Failed closure of neural tube, body wall and face, with reduced E-cadherin (PMID 21377456). Combined *Grhl2*/*Grhl3* loss "induces severe rostral and caudal neural tube defects" (PMID 20654612) | Supports the junction mechanism. Embryonic lethal and much more severe than human disease |
| *Grhl2*-/-;*Zeb1*-/- mouse | "with rescue of both palatal and facial fusion" (PMID 32005677) | Shows Zeb1 acts downstream |
| Grhl2 overexpression mouse | Spina bifida, cleft palate and encephalocele (PMID 37364051, 2023) | Shows dosage sensitivity |
| Epithelial conditional knockout (K14-CreER) | Reduced basal cell proliferation without gross defects ([PMC5938237](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5938237/)); knockout prevented carcinogen-induced tongue tumors (PMID 29735981) | Does not reproduce keratoderma |
| Oral epithelial conditional knockout | Loss of oral barrier with bacteremia (PMID 31340691) | Relevant to oral disease |
| Collecting-duct knockout | Reduced transepithelial resistance; "Grhl2-deficient mice had diabetes insipidus, produced dilute urine" (PMID 29237740) | Barrier role in kidney; not renal agenesis |
| Zebrafish *grhl2b* mutant | Inner-ear, hearing and balance defects. "Grhl2b directly binds to the enhancers and promotes the expression of cldnb and epcam." (PMID 21610158) | Best model for the hearing component |
| *Grhl1*-/- mouse | "hair loss and palmoplantar keratoderma" (cited in PMC4157147) | Paralog resembling the skin finding |
| Patient keratinocytes (p.Ile482Lys) | Abnormal shape and junctions (PMC4157147) | Only direct human disease model; one immortalized line |
| Human bronchial epithelial cells | 7,687 potential primary GRHL2 targets by ChIP-seq (PMID 23690579) | Relevant to asthma |

**Human developmental models.** Work on surface ectoderm differentiation established "GRHL2 as a key mediator of early SE commitment" (PMID 36843855, 2023), a stage relevant to ectodermal derivatives.

---

## Key Uncertainties for Curation

1. **Very small evidence base.** There are 9 published patients, and possible overlap between the Kuwaiti p.Ile482Lys families is unresolved.
2. **Variant mechanism is unsettled.** Protein is reduced in patient cells, yet p.Ile482Lys activates a reporter normally.
3. **Localization conflict.** Petrof's abstract says cytoplasmic; the results text says punctate nuclear.
4. **"Short stature" was defined as ≤25th percentile.** It is not clearly pathological.
5. **Broader features need replication.** Marrow failure, renal agenesis and gonadal abnormality rest on one patient.
6. **No natural history, prevalence or treatment studies exist.**

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 36 |
| On topic | 23 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39932703` *(abstract only)*: "had a similar effect on the promoter as the wild type GRHL2"
  - closest text in source: "Functional assays demonstrated that the p.(Ala354Val) mutation and other DFNA28-related mutations in the DBD lead to loss of GRHL2 transcriptional transactivation activity, while the p.(Arg537Profs*11) mutation in the dimerization domain results in a gain-of-function effect"
- `DOI:10.1093/hmg/ddaf013` *(abstract only)*: "had a similar effect on the promoter as the wild type GRHL2"
  - closest text in source: "Functional assays demonstrated that the p.(Ala354Val) mutation and other DFNA28-related mutations in the DBD lead to loss of GRHL2 transcriptional transactivation activity, while the p.(Arg537Profs*11) mutation in the dimerization domain results in a gain-of-function effect"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:22733914` (1 mention) - Fluoroscopically guided dilation of esophageal strictures in patients with dystrophic epidermolysis bullosa: long-term results.
  - shared terms: patient

Weighed against this report's own most characteristic terms: `grhl2`, `patient`, `loss`, `gene`, `cell`, `variant`, `disease`, `pmc4157147`, `hearing`, `asthma`, `found`, `petrof`, `familie`, `epithelial`, `family`, `skin`, `genetic`, `inferred`, `keratoderma`, `expression`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 99 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 55 |
| Terms named correctly | 55 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:2799` - called "grainyhead like transcription factor 2", "GRHL2"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616029` (3 mentions)

87 of 99 terms resolved to a current term; the rest could not be looked up either way.