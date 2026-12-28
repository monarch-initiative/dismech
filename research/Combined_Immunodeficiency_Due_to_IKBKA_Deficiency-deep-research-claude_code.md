---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:26:24.275254'
end_time: '2026-12-23T16:39:27.082591'
duration_seconds: 782.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Immunodeficiency Due to IKBKA Deficiency
  mondo_id: MONDO:0979315
  category: Mendelian
  causal_genes: CHUK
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
  - claude-opus-5-6
  web_search_requests: 4
  num_turns: 26
  total_cost_usd: 2.1796678800000002
  session_id: 3f374f08-8680-4c38-9981-ea1a706df759
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 297
  retrieval_calls: 294
  assistant_text_blocks: 7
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
citation_count: 41
reference_validation:
  total_references: 30
  verified: 30
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 12
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:39812688
  relevance_assessed: 30
  on_topic: 18
  off_topic: 1
  off_topic_references:
  - GEO:GSE55105
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 118
  verified: 110
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 88
  labels_matching: 88
  not_configured: 3
  not_configured_terms:
  - ORPHA:697403
  - MGI:99484
  - RGD:1306661
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Immunodeficiency Due to IKBKA Deficiency
- **MONDO ID:** MONDO:0979315 (if available)
- **Causal gene(s):** CHUK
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

Please provide a comprehensive research report on **Combined Immunodeficiency Due to IKBKA Deficiency** covering all of the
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

Direct `curl` calls need approval I can't get in this run, so I'm reading pages with the fetch tool instead.

Europe PMC's REST API is an openly provided route to the same open-access articles, so I'll use that.

## (b) Cadieux-Dion 2018, BMC Med Genet, PMID 29523099: read in full

Read at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845372/fullTextXML (PMCID PMC5845372, CC BY 4.0). The article body came back verbatim, so all clinical, immune and variant sections below are from the page text. The model-extracted summary covered only the reference list and supplementary captions. Quotes are kept under 125 characters.

**Title:** "Novel heterozygous pathogenic variants in CHUK in a patient with AEC-like phenotype, immune deficiencies and 1q21.1 microdeletion syndrome: a case report." The abstract's conclusion describes it as "the fourth family reported with CHUK-deficiency and the second patient with immune abnormalities."

**Patient:** Male, 30 months old at report (per Table 1). Born to non-consanguineous parents at 37+4 weeks by induced delivery for "intrauterine growth retardation and reduced fetal movements." Birth weight 2.375 kg. Transferred to NICU on day 1 for cleft lip and palate and ankyloblepharon filiforme adnatum.

**Exam:** Sparse eyelashes and eyebrows, dental hypoplasia, abnormal palmar creases, 5th finger clinodactyly, mild 2nd/3rd toe syndactyly, hypohidrosis. Figure 1 also notes eczema, recurrent onychomadesis and recurrent skin infections.

**Infections:** "The patient had recurrent bacterial and viral infections." These included recurrent otitis media despite bilateral tubes, Staphylococcus aureus impetigo, coxsackie hand-foot-mouth disease, RSV bronchiolitis, and multiple non-RSV viral bronchiolitis episodes.

**Immunology (only what the paper reports):**
- IgM 31 mg/dL, described as "low"
- IgG 355 mg/dL, described as "low normal"
- IgA 17 mg/dL, normal
- CD3 1860/mm3, normal
- CD4 1333/mm3 and CD8 372/mm3, described as "mildly low"
- No B, NK, Treg, Tfh, proliferation, vaccine-response or neutrophil data are reported.

**Imaging and other workup:** Head ultrasound, abdominal ultrasound, echocardiogram and bone survey were all unremarkable. Development was "appropriate." Nodes and liver/spleen were not described beyond "Soft without organomegaly" in Table 1.

**Genetics:**
- TP63, RIPK4 and IRF6 testing was negative.
- Microarray: 2 MB deletion, arr[hg19] 1q21.1q21.2 (145,885,645–147,929,115), 18 genes. The authors say it "is unlikely to account for all the clinical features" but "could contribute." Parental studies were "requested but not performed."
- Clinical exome sequencing, filtered to 1% MAF and prioritised by ACMG categorisation, found compound heterozygous CHUK variants (NM_001278.3, exon 13, in trans):
  - c.1365del (p.Arg457Aspfs*6), frameshift, maternally inherited by Sanger.
  - c.1388C>A (p.Thr463Lys), missense. "This indicates that the p.Thr463Lys variant arose de novo, but germline mosaicism in the father can't be excluded." Paternity was confirmed by STR.
- "These variants were absent from population databases." No gnomAD frequencies, CADD scores or formal ACMG class are given.
- Table 1 lists the inheritance as "AR (with de novo paternal variant)."

**Treatment and outcome:** No treatment is described. The authors write that "we cannot rule out progressive hypogammaglobulinemia needing Ig replacement at follow up."

**Comparison:** Abstract: "this patient demonstrates a less severe phenotype than previously described."

## (a) PMC11118628, Riller et al. (medRxiv preprint): NOT read

The fetch of https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11118628/fullTextXML failed twice with "No data for 30s. The site or this network isn't answering." That is a timeout, so I retried once within the rules, and the retry also timed out. Nothing from this article is verified. Its abstract, case, immunophenotype, imaging, and variant details are all unknown to me. A later retry may succeed, since this looks like a network timeout rather than a refusal.

## (c) Bainter 2021, Sci Immunol, PMID 34533979: NOT read

- PMCID found via search: PMC8930078 (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:34533979&format=json). The search record shows the title "Combined immunodeficiency with autoimmunity caused by a homozygous missense mutation in inhibitor of nuclear factor κB kinase alpha (IKKα)," inPMC = Y, isOpenAccess = N.
- The full-text fetch at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8930078/fullTextXML timed out twice ("No data for 30s"), so nothing from the article body is verified. Infections, autoimmunity, HSCT/liver transplant, outcome, immunology and the mouse knock-in data are all unknown to me.

I did not try other hosts or mirrors for (a) or (c).

The Europe PMC abstracts came through, but the full-text request for the G167R paper timed out. Next I'm trying NCBI's text-mining API for that paper, plus the 2025 review and term lookups.

## Sources and reliability

- **2025 review (PMC12829755, PMID 41608125):** I read the BioC JSON at offsets 0 and 39892. The CHUK/IKKα section and the NIK, RelB and NFKB2 sections are in the verbatim text. Later parts of the page came back only as a model summary, which I did not rely on except where noted. Per-patient data are in Table S1, which I could not access. The Europe PMC fullTextXML URL timed out once; I did not retry it because the BioC text covered the sections.
- **2024 IUIS update (PMID 41608114, PMCID PMC12829761, DOI 10.70962/jhi.20250003):** The Europe PMC search confirmed the PMID, PMCID and title. The CHUK row itself was not in the verbatim text I read. The row details below come only from a model summary, so treat them as unverified.

URLs read:
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC12829755/unicode (offsets 0 and 39892)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:41608114&format=json&resultType=core
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC12829761/unicode (first 39892 characters verbatim, rest summarized)

## CHUK / IKKα deficiency (Le Voyer et al., 2025, verbatim unless noted)

**Inheritance**
- Autosomal recessive only. The text describes "Human biallelic null variants of CHUK," and Table 2 lists "AR IKK-α deficiency." No AD form is described.
- Cocoon syndrome, an embryo-lethal encasement syndrome, is reported in two fetuses homozygous for p.Q422* (complete loss of IKKα protein).

**Number of patients**
- The text says "seven patients from five unrelated kindreds." Its breakdown is n=3 homozygous plus n=2 compound heterozygous, which adds up to five, not seven. The same section later says "All six patients evaluated." The counts are internally inconsistent, and Table S1 would settle them.
- Origins: Belgium, Canada, Italy, Saudi Arabia, Turkey.

**Variants (all CHUK variants stated in the text)**

| Variant | Genotype | Syndrome or phenotype | Function (overexpression) |
|---|---|---|---|
| p.Q422* | Homozygous, two fetuses | Cocoon syndrome | Complete loss of IKKα protein |
| p.G167R | Homozygous (n=3 group) | Ectodermal dysplasia / immunodeficiency | Kinase-dead; impaired NIK and p100 binding |
| p.Y580C | Homozygous (n=3 group) | Immunodeficiency | Kinase active and binds p100, but "lost its ability to bind NIK" |
| c.934-2A>G (splice) | Homozygous | Bartsocas–Papas, described as a milder form of Cocoon | Not described |
| p.H142R / p.P190L | Compound het. | Hay–Wells / AEC-like | Kinase-dead; impaired NIK and p100 binding |
| p.R457Dfs*6 / p.T463K | Compound het. | Hay–Wells / AEC-like | Not described |

**Per-patient phenotype:** The text gives no per-patient table. It points to Table S1 for individual data.

**Clinical phenotype**
- Ectodermal dysplasia and/or immunodeficiency. "Three patients had syndromic clefting," with alopecia totalis or areata, absent or sparse eyebrows and eyelashes, hypohidrosis, or abnormal dental enamel.
- "All six patients evaluated developed CID within their second year of life," with hypogammaglobulinemia and recurrent otitis and respiratory infections.
- Infections: viral (n=7; rotavirus, coxsackievirus, RSV, SARS-CoV-2, adenovirus, bocavirus, rhinovirus, CMV, epidermodysplasia verruciformis), CMC (n=3), *Salmonella enterica* (n=2). No mycobacterial or cryptococcal disease is reported.
- Other features: absent tonsils or palpable lymph nodes (n=5/5, lymphoscintigraphy); chronic hepatitis with periportal lymphocytic infiltration and fibrosis (n=5), leading to liver transplantation (n=2); autoimmune enteropathy (n=2); DLBCL (n=1).
- Deaths: "Three patients died (two after transplantation and one after chemotherapy for DLBCL)."

**Immunological phenotype**
- B cells: hypogammaglobulinemia (n=5/5), progressive B-cell lymphopenia, low IgM+CD27+ marginal-zone and memory B cells, high transitional B cells, restricted IgM repertoire, low SHM.
- T cells: low memory CD4+ and CD8+ T cells, low clonotype diversity. "Blood counts of Tregs and Tfh were low to normal."
- In vitro: patient IKKα-deficient B cells show impaired proliferation, impaired class switching to IgG, IgA or IgE, and weaker ICOSL upregulation after CD40 plus IL-4.
- Fibroblasts (p.H142R/p.P190L, p.G167R, p.Y580C): severely impaired p100 processing; RelB nuclear translocation defective for some variants; TNF-induced p50/RelA/RelB nuclear translocation partly impaired.

**Anti-type I IFN autoantibodies**
- "AAN-I-IFNs were detected in all patients evaluated (n = 4 from 2 kindreds)."
- Table 2 marks anti-IFN autoantibodies as "Positive" for IKKα.

**AIRE / thymus (mTEC)**
- No human CHUK thymus or AIRE data are reported in the text I read.
- Mouse data only: "These phenotypes resemble those observed in Ikka-deficient mice and mTEC-specific Ikka-KO mice, which display disorganized SLOs and T cell infiltration."
- Ikka knockout mice die shortly after birth with skeletal and epidermal defects, a phenotype not seen in Nik-KO mice.

**HSCT**
- The CHUK section says "HSCT was not performed," but also reports two deaths "after transplantation." The text is contradictory.
- NIK section (verbatim): four NIK patients had HSCT, with two survivors achieving full cellular and humoral reconstitution.

**Treatment recommendations**
- None specific to CHUK in the text I read.
- For NIK, "Such deficiencies are treated by IgG supplementation and antibiotic prophylaxis."
- Summary only (unverified): the Discussion reportedly says HSCT can cure the hematopoietic defect in AR IKKα, NIK or RelB deficiency, and proposes thymus implantation or iPSC-derived mTECs as alternatives.

**Comparison with NIK, RelB and NFKB2 (verbatim sections unless noted)**

| Feature | CHUK/IKKα (AR) | MAP3K14/NIK (AR) | RELB (AR) | NFKB2 (AD) |
|---|---|---|---|---|
| Patients | 7 per text, 6 evaluated, 5 genotype groups (inconsistent) | 8 patients (Iran, Saudi Arabia, South Africa, Turkey) | 9 patients from 5 kindreds | Over 130 cases in more than 27 countries; 38 variants |
| Inheritance | AR | AR | AR | AD (three allelic forms) |
| Main phenotype | CID with ectodermal dysplasia | CID | CID with T-cell infiltration in 2 siblings | PAD (C-terminal form), PAD with autoimmunity (haploinsufficiency), CID/PAD (GOF) |
| Bacterial | Recurrent otitis and respiratory infections; Salmonella (n=2) | Sinopulmonary (n=7); disseminated BCG (n=3) | Otitis, respiratory infections, Salmonella | Hypogammaglobulinemia |
| Viral | Viral infections (n=7) | CMV (n=2), norovirus (n=2) | HSV-1, VZV, adenovirus, EV, JC | Severe COVID-19, influenza, VZV in C-terminal form (66%) |
| CMC | n=3 | n=6 | Yes | Not in table |
| Mycobacterial / parasitic | None reported | BCG; Cryptosporidium (n=2) | None reported | Not reported |
| Ectodermal dysplasia | Yes, prominent | Not described | Not described | 30% of C-terminal form |
| Pituitary | Not described | Not described | Not described | 38% of C-terminal form |
| Anti-IFN autoantibodies | All tested positive (n=4) | Present | 7 of 8 tested; persisted 11 years after HSCT | Over 80% of C-terminal form; none in haploinsufficiency or p52GOF |
| Thymus / AIRE | Mouse data only | "abnormal thymic architecture, with few AIRE-expressing mTEC" | "absence of AIRE-expressing mTECs" | Not described |
| Organ autoimmunity | Hepatitis, enteropathy | None organ-specific | Hepatitis, dermatitis, gastritis, sclerosing cholangitis | Autoimmune disease in 50% of haploinsufficiency cases |
| Tregs / Tfh | Low to normal | Low Tfh | Normal or high | Low in C-terminal form |
| HSCT | Not performed per text (see contradiction) | 4 patients; 2 survivors with full reconstitution | Mentioned | Very high post-transplant mortality in p52LOF/IκBδGOF (summary) |

Distinguishing points, verbatim: "such diseases have not been reported in patients with AR RelB deficiency or IKK-α deficiency" (mycobacterial and cryptosporidiosis/microsporidiosis, relative to NIK).

NFKB2 details (verbatim): the C-terminal processing-resistant form includes "28 C-terminal variants" and about one-third carry p.R853*. The p52/p100 haploinsufficiency form has eight reported individuals, with CVID or IgG2 deficiency and autoimmunity in 50%. The p52GOF form has 15 patients from 7 kindreds, with no pituitary defects, no ectodermal dysplasia, and negative anti-IFN tests.

## 2024 IUIS update (PMID 41608114, PMC12829761), CHUK entry

Only a model summary was available for this entry. I could not verify it against verbatim text.
- Table placement: the summary says Table 1, but the document's own structure puts syndromic CID in Table 2. Likely Table 2; unverified.
- Inheritance: AR.
- OMIM: "NA" (summary). The search metadata did not list an OMIM number for this article.
- Features (summary): T cells "Normal"; B cells "Reduced"; Ig "Low"; "Recurrent bacterial, viral, fungal infections, absent secondary lymphoid tissues; skeletal abnormalities, FTT."
- The 2025 review's table gives IKKα T cells as "↑ CD4+ naïve T, ↓ cTFh, and ↓ Treg," which differs from the summary's "Normal."
- References for the entry: none shown in the content I read.

## References cited

The CHUK section cites only Table S1, Table S2 and Fig. 1B. No numbered or author-year citations appear in the text I read.

The model summary listed these reference titles from the 2025 review's reference list (not verified against the list itself):
- "Mutant CHUK and severe fetal encasement malformation" (NEJM 2010)
- "Defective kinase activity of IKKα leads to combined immunodeficiency" (Nat Commun 2024)
- "Mutations disrupting the kinase domain of IKKα lead to immunodeficiency" (J Exp Med 2025)
- "Combined immunodeficiency with autoimmunity caused by a homozygous missense mutation" (Sci Immunol 2021)
- "Identification of a de novo variant in CHUK in a patient with an EEC/AEC syndrome-like phenotype" (Am J Med Genet A 2017)
- "Novel heterozygous pathogenic variants in CHUK in a patient with AEC-like phenotype" (BMC Med Genet 2018)

## Gaps

- Table S1 (per-patient phenotypes) and Table S2 were not accessible from the text I read.
- The 2024 IUIS CHUK row was not read verbatim.
- The fullTextXML URL timed out once and was not retried.
- The rupress DOI page was not fetched.

I read the middle of the BioC JSON. The 139892 offset is only the reference list, and roughly the last 74k characters of the file (Methods after about offset 79,784, data availability, author contributions) were not read verbatim. Quotes are short, and I marked model-summary-only items.

**Pages read this round**
- BioC JSON, offset 39892 (verbatim through about character 79,784 of 154,254, then a model summary).
- BioC JSON, offset 139892 (verbatim reference list only, through the end of the file).

**HSCT and transplant outcomes**
- Discussion: "Inborn errors of immunity associated with defects in secondary lymphoid organ development cannot be cured with hematopoietic stem cell transplantation (HSCT)."
- Same paragraph: "thymus transplantation after HSCT could be a viable approach to be tested in patients with IKKα variants."
- No HSCT was performed in the patients that the verbatim text reports.
- P1: "passed away 5 months after a successful liver transplant" (Results, verbatim earlier).
- Discussion: "P1 subsequently developed autoimmune liver disease, which ultimately led to her death."

**IVIG**
- "delayed administration of intravenous immunoglobulin (IVIG) therapy (started age 4) compared to P2 and P3 (started age 1)."
- "early IVIG therapy is crucial in managing disease symptoms."
- "anti-IFNα autoantibodies might be stronger if not diluted by IVIG treatment in patients."

**NK, Treg, Tfh (and MAIT)**
- NK: "significantly lower proportions of NK cell populations in patients" (Fig. 6B, p = 0.0002). NK cells from P1 were "impaired in IFN-γ secretion" upon PMA/ionomycin.
- MAIT: "all IKKαG167R patients have significantly decreased levels of circulating MAIT cells" (p = 0.0266).
- Treg: "a decrease of circulating CD3+CD4+CD25+Foxp3+ Tregs" (Fig. 6F, p = 0.0050). Treg suppression defective: "defective capacity of IKKαG167R Tregs to suppress T cell responses in vitro".
- Tfh: decreased as a share of CD4+ T cells (Fig. 6H, p = 0.0028). Within memory CD4+ cells they were "slightly higher in patients, although not statistically significant."
- Comparison: "Similar NK cell abnormalities were also reported in patients with NIK variants or NFKB2 variants."

**Autoantibodies, including anti-IFN**
- "levels of autoreactive serum IgM and IgG specific for IFNa2a were significantly increased in P1 and P3 compared to healthy donors" (P2 serum not available).
- "Although we were not able to test the neutralizing characteristics of these anti-IFNα autoantibodies."
- Negative in P1: ANA, ASMA, anti-endomysial, anti-gliadin, anti-tTG, AMA-M2, anti-LKM-1, anti-LC1 and anti-SLA/LP "were all found to be negative in P1."

**TCR and BCR diversity**
- BCR IgM: "the overall BCR IgM repertoires were restricted." d50 not significant, trend p = 0.08.
- BCR IgG: "significantly lower diversity in patients" (p = 0.0057).
- Somatic hypermutation: "significantly lower in patients" (IgM p < 0.0001; IgG p = 0.0084).
- TCRβ: "a significantly limited diversity of TCRβ, as determined by the d50 diversity index" (p = 0.0179).
- Hydrophobic residues at CDR3 positions 6 and 7 increased (p = 0.0034 and 0.0032). "the presence of potentially autoreactive T cells in the TCR repertoire was evident in all patients."
- IGHV4-34 in IgM "was significantly higher in the older patient P1."

**Autoimmune hepatitis**
- "P1 developed autoimmune hepatitis, which eventually resulted in the need for a liver transplantation."
- Liver biopsy: "liver inflammation and fibrosis in the patient" (H&E and Gomori trichrome). The cholestasis wording in the summary is unverified.

**Sex and ages**
- P1 is female: "which ultimately led to her death" (verbatim).
- P1 is the older sibling of P2. P1 growth at age 7: weight and height at the "0.12th and 0.04th percentiles".
- IVIG start: age 4 (P1) and age 1 (P2 and P3).
- Current or age-at-presentation values for P2 and P3 were not found in any read section.

**Skeletal and skin findings**
- Introduction: "patients with the IKKαG167R variant do not exhibit severe skeletal or skin abnormalities."
- Discussion: "skin abnormalities observed in IKKαY580C patient were not observed in our patients."
- Exam: "the absence of tonsils and palpable lymph nodes" (verbatim, Results).
- The "severe" qualifier means mild findings are not excluded. No positive skeletal or skin findings are reported in the read text.

**H142R/P190L comparison**
- Not found in any section I read, verbatim or summary. The IKKα variants tested are G167R, D165A, K44A and Y580C.

**Mouse data**
- Bainter et al.: "diminished IL-2 and IL−17A, but not IFN-γ, IL-4, or IL-13 levels" from splenic T cells of IKKαY580C/Y580C mice.
- "Age-dependent exacerbation of disease symptoms ... has also been observed ... in IKKαY580C/Y580C mice as well as IKKαK44A/K44A mice."
- Context: "IKKβ-deficient mice die during embryonic development due to liver apoptosis."

**Thymus discussion**
- "thymus transplantation after HSCT could be a viable approach to be tested in patients with IKKα variants." (verbatim, Discussion)

**Limitations (verbatim)**
- "Although the d50 diversity index did not reach statistical significance, possibly due to the sample size"
- MAIT IFN-γ "did not reach statistical significance due to sample size."
- "it was not possible to validate these findings at the single-cell level."
- "we cannot rule out a contribution from memory T cells to the cytokines detected."
- Neutralizing capacity of the anti-IFN antibodies was not tested. P2 serum was not available for several tests.

**Data availability and accessions**
- Verbatim (Methods): "Raw RNA-seq datasets were deposited to NCBI (GSE256535)."
- Public ChIP-seq used: GSE55105 (verbatim).
- SRA PRJNA1180092 for WES and immune repertoire data comes only from the model summary. Verify it against the Data availability section.
- Ethics: consent "in accordance with the local Ethics Committee of Hacettepe University (GO 20/407)."

**Still not read verbatim**
- Methods after about character 79,784, the Data availability section, and author contributions, all summarized only.

# Combined Immunodeficiency Due to IKBKA Deficiency (MONDO:0979315): Research Report

## Scope and evidence limits

**Gene and entity.** This report covers the immunodeficiency caused by germline variants in **CHUK**, HGNC:1974 (CHUK). CHUK encodes IκB kinase alpha (IKKα, also called IKBKA or IKK1).

**Evidence base.** I found six patients with a documented immune phenotype, described in five primary reports. All percentages are therefore fragile.

**How sources were read**
- I read the Y580C paper (PMID 34533979) and the T463K/R457fs paper (PMID 29523099) largely in full.
- I read the main text of the G167R paper (PMID 39550372), the H142R/P190L paper (PMID 39812688) and the 2025 review (PMID 41608125) in part. Their supplements, which hold the per-patient tables, were not accessible.
- For the mouse, zebrafish and older human papers, I read abstracts only.
- OMIM, gnomAD, NCBI Gene and the Orphanet web page could not be read. OMIM numbers below come from UniProt, HGNC or PanelApp.

**Main points**
- The disease is a syndromic combined immunodeficiency. Hypogammaglobulinemia and absent or poorly developed lymph nodes and tonsils are central.
- The core defect is failed non-canonical NF-κB signalling (NIK → IKKα → p100/p52 → RelB).
- Published cases support **autosomal recessive** inheritance. Orphanet's data record says autosomal dominant, which conflicts with the literature (see section 9).
- Three of the six patients have died: two after liver transplantation and one during lymphoma chemotherapy.
- There is no curative or gene-specific treatment. No hematopoietic stem cell transplant has been reported for this disease.

---

## 1. Disease Information

**Overview.** IKKα deficiency was first described as a primary immunodeficiency in 2021. The authors wrote that their work "identifies IKKα deficiency as a previously undescribed cause of primary immunodeficiency" ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)). Patients have recurrent infections, hypogammaglobulinemia and missing secondary lymphoid tissue. Autoimmune or inflammatory liver and gut disease is common, and some patients have ectodermal or skeletal anomalies ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0979315 (combined immunodeficiency-hypogammaglobulinemia-skeletal anomalies syndrome due to IKBKA deficiency) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0979315) |
| Orphanet | ORPHA:697403 | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697403) |
| MedGen / UMLS | 1897231 / C6012283 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1897231) |
| ICD-10 | D81.8 (broader code) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697403) |
| ICD-11 | 4A01.1Y (broader code) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697403) |
| OMIM phenotype | None found for this entity | Not in the Mondo, Orphanet or MedGen records retrieved |
| OMIM gene | 600664 | [HGNC](https://rest.genenames.org/fetch/symbol/CHUK) |
| MeSH | None found | — |

**Synonyms.** Orphanet lists "CID-hypogammaglobulinemia-skeletal anomalies syndrome due to IKBKA deficiency" and "Combined immunodeficiency-hypogammaglobulinemia-skeletal anomalies syndrome due to IkappaB kinase alpha deficiency" ([ORDO](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http://www.orpha.net/ORDO/Orphanet_697403)). The 2025 review calls it "AR IKK-α deficiency" ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)).

**Other CHUK disorders (allelic, not the same entity)**
- MONDO:0013334 (cocoon syndrome), MIM 613630: lethal fetal encasement ([UniProt O15111](https://rest.uniprot.org/uniprotkb/O15111.txt)).
- MONDO:0859154 (Bartsocas-Papas syndrome 2), MIM 619339: severe popliteal pterygium syndrome ([UniProt O15111](https://rest.uniprot.org/uniprotkb/O15111.txt)).

**Data type.** The clinical information comes from individual case reports and small family studies. The Mondo, Orphanet and MedGen records are aggregated disease-level resources.

---

## 2. Etiology

**Cause.** The disease is monogenic, caused by biallelic hypomorphic or kinase-inactivating CHUK variants. Two molecular mechanisms are established:
- **Lost NIK binding.** Y580C "preserves IKKα kinase activity but abolishes the interaction of IKKα with its activator" NIK ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
- **Lost kinase activity.** "IKKαG167R abolishes the kinase activity of IKKα, leading to impaired activation of the non-canonical NF-κB pathway" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). H142R and P190L are also loss-of-function ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

**Genetic risk factors.** Parental consanguinity was present in the Y580C family and both G167R families ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/); [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). No modifier genes are established.

**Environmental risk factors.** None are known to cause the disease. Infections shape its course.

**Protective factors.** None are established. Heterozygous carriers of G167R and Y580C were healthy, which suggests one working allele is enough ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/); [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).

**Gene–environment interaction (inferred)**
- The Y580C authors suggested that mice kept in pathogen-free housing differed from the patient because the patient met natural flora ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
- The H142R/P190L authors raised enteric virus-associated hepatitis as a possibility only ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

---

## 3. Phenotypes

### 3a. Reported immunodeficiency patients

| Patient(s) | Genotype | Key features | Outcome | Source |
|---|---|---|---|---|
| Female, consanguineous Italian parents | Y580C homozygous | Pneumonias and failure to thrive at 2 years, no palpable nodes or Waldeyer's ring, bronchiectasis, candidiasis, enteropathy, liver failure, sternal and sacral defects | Liver transplant at 22; died 11 months later | [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) |
| Three children, two Turkish families (P1 and P2 are siblings; P1 female) | G167R homozygous | Airway infections, chronic diarrhea, hypogammaglobulinemia, absent tonsils and nodes; autoimmune hepatitis in P1 | P1 died 5 months after liver transplant; no deaths of P2 or P3 found in the text read | [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) |
| Female, non-consanguineous parents | H142R / P190L | AEC/Hay-Wells-like syndrome, hypogammaglobulinemia, bronchiectasis, villous atrophy, lymphoma | Died at 15 | [PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/) |
| Male, 30 months, non-consanguineous parents | R457Dfs*6 / T463K | AEC-like phenotype, recurrent infections, low IgM; also a 1q21.1 deletion | Alive at report | [PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/) |

### 3b. Phenotype table

Counts come from the [2025 review](https://pubmed.ncbi.nlm.nih.gov/41608125/) unless another source is given. The review totals seven CHUK patients but describes "all six patients evaluated" for immunodeficiency. The seventh probably has the Bartsocas-Papas splice variant (my inference).

| Phenotype | HPO term | Type | Frequency | Onset, severity and course |
|---|---|---|---|---|
| Combined immunodeficiency | HP:0005387 (Combined immunodeficiency) | Clinical/laboratory | 6/6 evaluated | By the second year of life; lifelong |
| Hypogammaglobulinemia | HP:0004313 (Decreased circulating immunoglobulin concentration) | Laboratory | 5/5 | Infancy; can be profound |
| Absent tonsils | HP:0030813 (Absent tonsils) | Sign | Absent tonsils or palpable nodes in 5/5 | Developmental, permanent |
| Small or absent lymph nodes | HP:0002732 (Lymph node hypoplasia) | Sign | As above | One patient had a few small axillary nodes on imaging ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)) |
| Lower respiratory infections | HP:0002783 (Recurrent lower respiratory tract infections) | Symptom | Common | From infancy; recurrent |
| Otitis media | HP:0000403 (Recurrent otitis media) | Symptom | Common; no count | Recurrent despite ear tubes in one child ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)) |
| Bronchiectasis | HP:0002110 (Bronchiectasis) | Sign | At least 2 (Y580C, H142R/P190L) | Progressive complication |
| Viral infections | HP:0004429 (Recurrent viral infections) | Clinical | Reported as n=7 | Variable; CMV can be fatal |
| Candidiasis | HP:0002728 (Recurrent mucocutaneous candidiasis) | Clinical | n=3 | Chronic |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | Symptom | Y580C; also reported in the G167R kindreds | From age 13 in Y580C |
| Hepatitis | HP:0012115 (Hepatitis) | Clinical/laboratory | n=5 | Progressive; liver transplant in 2 |
| Raised liver enzymes | HP:0002910 (Elevated circulating hepatic transaminase concentration) | Laboratory | Several | After age 12 in Y580C |
| Liver failure | HP:0001399 (Hepatic failure) | Clinical | 2 | Severe |
| Villous atrophy | HP:0011473 (Villous atrophy) | Histology | H142R/P190L | Not reversed by gluten-free diet |
| Autoimmunity | HP:0002960 (Autoimmunity) | Clinical | Enteropathy n=2; hepatitis as above | Later childhood |
| Growth failure | HP:0001510 (Growth delay); HP:0001508 (Failure to thrive) | Sign | At least 3 | P1 (G167R) at the 0.12th weight and 0.04th height percentiles at age 7 |
| Ectodermal dysplasia | HP:0000968 (Ectodermal dysplasia) | Sign | At least 2; allele-dependent | Congenital |
| Ankyloblepharon | HP:0009755 (Ankyloblepharon) | Sign | 2 | Congenital |
| Cleft palate | HP:0000175 (Cleft palate) | Sign | Syndromic clefting n=3 | Congenital |
| Ectrodactyly | HP:0100257 (Ectrodactyly) | Sign | 1 | Congenital |
| Syndactyly | HP:0001159 (Syndactyly) | Sign | Mild, toes 2–3, in T463K patient | Congenital |
| Conical teeth | HP:0000698 (Conical tooth) | Sign | 1 | Childhood |
| Sparse hair | HP:0008070 (Sparse hair) | Sign | At least 1; sparse lashes and brows in another | Congenital |
| Reduced sweating | HP:0000966 (Hypohidrosis) | Sign | At least 1 | Congenital |
| Oral adhesions | HP:0010285 (Oral synechia) | Sign | 1 | Congenital |
| Small external genitalia | HP:0003241 (External genital hypoplasia) | Sign | 1 | Congenital |
| Sternal ossification defect | HP:0011863 (Abnormal sternal ossification) | Imaging | 1 (Y580C) | Found on imaging |
| Lymphoma | HP:0002665 (Lymphoma) | Neoplasm | 1 | Age 15; fatal |

**Immune-cell abnormalities**

| Finding | HPO term | Evidence |
|---|---|---|
| Low memory B cells | HP:0030374 (Decreased memory B cell proportion) | All immunophenotyped cohorts |
| Low switched memory B cells | HP:0030388 (Decreased class-switched memory B cell proportion) | G167R: 0.87%, 0.4% and 1% of B cells (reference lower limits 12.9–15.4%) ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)); Y580C: 0% ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)) |
| Falling B-cell count | HP:0010976 (Decreased total B cell count) | Y580C: CD19+ 229 → 12 cells/µl from age 2 to 16 ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)) |
| Falling T-cell count | HP:0005403 (Decreased total T cell count) | Y580C: CD3+ 4985 → 400 cells/µl from age 2 to 16 (same source) |
| Excess naive T cells | HP:0031398 (Increased naive T cell proportion) | H142R/P190L; naive CD4+ 78–95% of CD4+ in G167R ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/); [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |
| Low Tregs | HP:0020113 (Decreased regulatory T cell proportion) | G167R (p = 0.0050), with defective suppression in vitro ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |
| Poor T-cell proliferation | HP:0031381 (Decreased mitogen-induced T-cell proliferation) | H142R/P190L, where the reported stimulus was TCR/anti-CD3; proliferation was normal in Y580C at age 2 |
| Autoantibodies | HP:0030057 (Autoimmune antibody positivity) | Anti-type I IFN in all 4 patients tested ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)) |

**Genotype–phenotype pattern.** "Patients with the IKKαG167R variant do not exhibit severe skeletal or skin abnormalities" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). In contrast, both compound heterozygous patients had AEC-like features. The "skeletal anomalies" in the disease name are therefore not universal.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. Reported burdens include tube feeding then gastrostomy, repeated reconstructive surgery and lifelong immunoglobulin replacement ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

---

## 4. Genetic/Molecular Information

**Causal gene.** CHUK lies at 10q24.31. Cross-references are NCBI Gene 1147, OMIM 600664 and MANE transcript NM_001278.5 ([HGNC](https://rest.genenames.org/fetch/symbol/CHUK)). The protein has 745 amino acids, with a kinase domain at residues 15–302 and a NEMO-binding region at 738–743 ([UniProt O15111](https://rest.uniprot.org/uniprotkb/O15111.txt)).

**Reported variants**

| Variant | Type and domain | Zygosity | Population data | Functional effect | Source |
|---|---|---|---|---|---|
| c.1739A>G, p.Y580C | Missense, helix-loop-helix | Homozygous | Absent from 1000 Genomes, ExAC, ESP; CADD 26.3 | Kinase intact; NIK binding lost | [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) |
| c.499G>A, p.G167R | Missense, kinase | Homozygous | Absent from gnomAD v4 and TOPMed | Kinase dead; p100 binding severely impaired | [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) |
| c.425A>G, p.H142R | Missense, kinase | Compound heterozygous | Absent from gnomAD v4; CADD 25.1 | Loss of function | [PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/) |
| c.569C>T, p.P190L | Missense, kinase | Compound heterozygous | Absent from gnomAD v4; CADD 30 | Loss of function | [PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/) |
| c.1365del, p.R457Dfs*6 | Frameshift | Compound heterozygous, maternal | Absent from population databases | Not tested | [PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/) |
| c.1388C>A, p.T463K | Missense | Compound heterozygous, apparently de novo on paternal allele | Absent from population databases | Not tested | [PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/) |

**Allelic variants causing the developmental disorders.** p.Q422* (homozygous) causes cocoon syndrome. The splice variant c.934-2A>G (homozygous) causes a Bartsocas-Papas phenotype ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)).

**An important reclassification.** H142R was first reported in 2017 as a de novo heterozygous variant with a proposed dominant-negative effect ([PMID 28513979](https://pubmed.ncbi.nlm.nih.gov/28513979/)). Later cDNA sequencing found P190L on the other allele. Parental DNA was unavailable for the later study ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

**Classification**
- I found no formal ACMG classes in the case reports.
- ClinVar lists likely pathogenic CHUK variants including c.169C>T (p.Arg57Ter) and c.475-2A>C. Neither is linked to this immunodeficiency by name ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=CHUK%5Bgene%5D)). I read only part of the ClinVar results.
- ClinGen's SCID-CID panel rates CHUK as **Moderate**, autosomal recessive, curated under Bartsocas-Papas syndrome 2 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:1974)).
- Genomics England PanelApp rates CHUK **Amber**, biallelic, for primary immunodeficiency ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/CHUK/)).

**Constraint.** ClinGen displays pLI 0.39 and LOEUF 0.61 from gnomAD v4.0 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:1974)). This is consistent with tolerated heterozygous loss (my inference).

**Origin.** All disease variants are germline. G167R was not found in COSMIC or cBioPortal ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).

**Modifiers, epigenetics and chromosomal abnormalities**
- No modifier genes or epigenetic signature have been reported.
- The T463K patient also carried a 2 Mb 1q21.1q21.2 deletion. The authors considered it unlikely to explain all features but possibly contributory ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)).

---

## 5. Environmental Information

**Environmental and lifestyle factors.** No toxic, occupational or lifestyle contributor was found. This is a Mendelian disease.

**Infectious agents.** These are complications, not causes.

| Class | Organisms reported | Source |
|---|---|---|
| Viruses | NCBITaxon:10359 (Human betaherpesvirus 5), i.e. CMV; NCBITaxon:10912 (Rotavirus); NCBITaxon:2697049 (Severe acute respiratory syndrome coronavirus 2); adenovirus, bocavirus, rhinovirus | [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) |
| Viruses | RSV, coxsackievirus | [PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/) |
| Viruses | HPV (epidermodysplasia verruciformis) | [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) |
| Bacteria | NCBITaxon:28901 (Salmonella enterica); NCBITaxon:727 (Haemophilus influenzae) | [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) |
| Bacteria | NCBITaxon:1280 (Staphylococcus aureus) | [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) |
| Fungi | NCBITaxon:5476 (Candida albicans) | [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) |
| Parasites | NCBITaxon:5741 (Giardia duodenalis), reported as *G. lamblia* | [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) |

Mycobacterial disease and cryptosporidiosis have not been reported in IKKα deficiency, unlike NIK deficiency ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)).

---

## 6. Mechanism / Pathophysiology

### 6a. Ordered causal chain

1. **Biallelic CHUK variants** lead to IKKα that either cannot bind NIK (Y580C) or lacks kinase activity (G167R, H142R, P190L). *Demonstrated in vitro* ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/); [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/); [PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).
2. **Defective IKKα** results in failed p100 (NFKB2) phosphorylation and processing to p52. *Demonstrated.* In patient cells "the cleavage of p100 to p52 was nearly abolished" ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).
3. **Failed p100 processing** results in little RelB entering the nucleus and reduced target genes such as VCAM1. *Demonstrated in patient fibroblasts* (same source).
4. **Loss of this signal** then branches by tissue:
   - **Branch A, lymphoid stroma.** Impaired lymphotoxin-β receptor signalling leads to absent lymph nodes and tonsils. *Signalling defect shown in patient fibroblasts; organ loss shown in knock-in mice* ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
   - **Branch B, B cells.** Impaired CD40 and BAFF responses lead to poor survival, class switching and memory formation, which results in hypogammaglobulinemia. *CD40 defect shown in patient cells; BAFF defect shown in mice* ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/); [PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
   - **Branch C, thymus.** Loss of medullary thymic epithelium leads to escape of autoreactive T cells and fewer Tregs. *Shown in mice; inferred in humans* ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
   - **Branch D, T and NK cells.** Reduced memory T, MAIT and NK compartments lead to weaker antiviral and mucosal defence. *Cell defects shown; clinical link inferred* ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
   - **Branch E, skin, face and limb.** Loss of a developmental IKKα function leads to ectodermal and skeletal defects. *Shown in mice; allele-specific mechanism in humans unresolved* ([PMID 11287960](https://pubmed.ncbi.nlm.nih.gov/11287960/)).
5. **Branches A, B and D** lead to recurrent infection, which results in bronchiectasis. *Final step inferred.*
6. **Branch C** leads to autoimmune hepatitis and enteropathy, and to anti-type I interferon autoantibodies. *Inferred in humans.* The autoantibodies may further weaken antiviral immunity (inferred).
7. **Immune dysregulation or poor immune surveillance** may lead to lymphoma. *Unproven, one patient* ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

### 6b. Molecular pathways

- **Non-canonical pathway: the main defect.** GO:0038061 (non-canonical NF-kappaB signal transduction). The foundational mouse study showed "IKKalpha is required for B cell maturation, formation of secondary lymphoid organs" and that it "preferentially phosphorylates NF-kappaB2" ([PMID 11520989](https://pubmed.ncbi.nlm.nih.gov/11520989/)).
- **Canonical pathway: allele-dependent.** GO:0007249 (canonical NF-kappaB signal transduction). In H142R/P190L cells it "was unexpectedly partially impaired". IκBα degradation was normal, but p65 and p50 nuclear entry was reduced ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)). The Y580C defect was selective for the non-canonical pathway ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
- **Rescue evidence.** "Reintroducing wt CHUK restored non-canonical NF-κB activation" ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)). This directly supports causality.

Pathway partners: HGNC:6853 (MAP3K14), HGNC:7795 (NFKB2), HGNC:9956 (RELB), HGNC:6718 (LTBR).

### 6c. Protein dysfunction

- G167R reduced p100 binding but kept NIK binding, the opposite of Y580C. In knockout cells, G167R "could not rescue" p100 phosphorylation, while Y580C was "not as severe" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
- H142R and P190L showed less NIK interaction. The authors cautioned this "could also reflect the instability of kinase-dead variants" ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).
- IKKα protein was normal in G167R patient blood cells and Y580C fibroblasts, but lower in H142R/P190L fibroblasts (same three sources).

### 6d. Immune involvement

- **B cells.** IgG repertoire diversity was lower in G167R patients (p = 0.0057). Somatic hypermutation was reduced for IgM (p < 0.0001) and IgG (p = 0.0084) ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
- **T cells.** TCRβ diversity was limited (p = 0.0179), with more hydrophobic CDR3 residues, a feature of potentially self-reactive receptors (same source).
- **NK and MAIT cells.** NK cells (p = 0.0002) and MAIT cells (p = 0.0266) were reduced in G167R patients (same source).
- **Interferon autoantibodies.** Serum from the H142R/P190L patient neutralized IFN-α2 and IFN-ω "but did not neutralize IFN-β" ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)). In G167R patients, binding antibodies were found but neutralization was not tested ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).

### 6e. Tissue damage

- **Liver.** Biopsies showed periportal lymphocytes and bile duct proliferation in Y580C ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)). G167R patient P1 had inflammation and fibrosis ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
- **Gut.** Y580C showed duodenal T-cell infiltration and apoptotic colonic crypt cells, "suggestive of autoimmune enteropathy" ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
- **Skin.** Y580C skin showed epidermal thickening, hyperkeratosis and increased Ki67 (same source).

### 6f. Molecular profiling

- **G167R blood cells, bulk RNA-seq (P1 and P3).** There were 709 differentially expressed genes (505 up, 204 down). The top gene set was "interferon alpha response" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). Accession: GSE256535.
- **H142R/P190L fibroblasts, bulk RNA-seq.** TNF-induced genes were blunted. TP63, the Hay-Wells gene, was "found downregulated in patient fibroblasts upon TNFα stimulation" ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)). Accession: [GSE267600](https://www.omicsdi.org/dataset/geo/GSE267600).
- **Mass cytometry.** This was done for the H142R/P190L patient and resolved 35 clusters (same source).
- **Not found:** proteomic, metabolomic, lipidomic, spatial, single-cell RNA or CRISPR-screen data specific to this disease. The G167R authors said single-cell validation "was not possible". No primary metabolic defect has been described.

### 6g. Ontology suggestions

- **Biological processes:** GO:0048535 (lymph node development); GO:0048541 (Peyer's patch development); GO:0002467 (germinal center formation); GO:0030183 (B cell differentiation); GO:0045190 (isotype switching); GO:0016446 (somatic hypermutation of immunoglobulin genes); GO:0045060 (negative thymic T cell selection); GO:0002508 (central tolerance induction); GO:0030216 (keratinocyte differentiation); GO:0035108 (limb morphogenesis); GO:0016485 (protein processing).
- **Molecular function:** GO:0008384 (IkappaB kinase activity).
- **Chemical entity:** CHEBI:15422 (ATP), the kinase co-substrate.

---

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Primary organs | UBERON:0000029 (lymph node); UBERON:0002372 (tonsil) | Human ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |
| Primary organs | UBERON:0001211 (Peyer's patch); UBERON:0002106 (spleen), with disrupted architecture; UBERON:0002370 (thymus), especially UBERON:0002124 (medulla of thymus) | Knock-in mouse ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)) |
| Secondary organs | UBERON:0002048 (lung); UBERON:0002107 (liver); UBERON:0002108 (small intestine) | Human, multiple reports |
| Developmental sites | UBERON:0001003 (skin epidermis); UBERON:0001716 (secondary palate); UBERON:0002101 (limb) | Human, allele-dependent |

**Cell types**
- Lymphocytes: CL:0000787 (memory B cell); CL:0000788 (naive B cell); CL:0000980 (plasmablast); CL:0002038 (T follicular helper cell); CL:0000815 (regulatory T cell); CL:0000899 (T-helper 17 cell); CL:0000623 (natural killer cell); CL:0000940 (mucosal-associated invariant T cell).
- Stromal and epithelial cells: CL:0002365 (medullary thymic epithelial cell); CL:0000442 (follicular dendritic cell); CL:0000057 (fibroblast); CL:0000312 (keratinocyte).

**Subcellular sites.** GO:0005829 (cytosol), GO:0005634 (nucleus) and GO:0008385 (IkappaB kinase complex) ([UniProt O15111](https://rest.uniprot.org/uniprotkb/O15111.txt)).

**Lateralization.** This is not a lateralized disease. One patient had right-lung bronchiectasis and atelectasis ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

---

## 8. Temporal Development

**Onset.** Orphanet lists neonatal and infantile onset ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/697403)). Structural anomalies are congenital. Immunodeficiency appeared by the second year in all six evaluated patients ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)). The earliest documented infections began at 5 months ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

**Typical sequence.** No formal staging exists. This outline is my synthesis of the case reports.

| Stage | Features |
|---|---|
| Birth | Clefting, ankyloblepharon, limb or skin defects (some alleles) |
| Infancy to age 2 | Recurrent respiratory infection, hypogammaglobulinemia, poor growth |
| Later childhood | Lymphopenia, bronchiectasis, hepatitis, enteropathy |
| Adolescence to adulthood | Liver failure, lymphoma, resistant CMV |

**Course.** The disease is chronic, lifelong and progressive in the best-followed cases. No spontaneous remission was found.

**Critical period.** The G167R authors linked P1's worse course to immunoglobulin starting at age 4, compared with age 1 in P2 and P3 ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). This is an observation in three children. P1 was also the older sibling of P2, so age may confound it.

---

## 9. Inheritance and Population

**Prevalence.** Orphanet gives "<1 / 1 000 000" and records nine cases or families ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/697403)). Incidence is unknown. Orphanet's nine exceeds the six immunodeficiency patients I could identify, and I could not trace the difference.

**Inheritance: a source conflict**
- Orphanet's natural-history record states autosomal **dominant** ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/697403)).
- The 2025 review, ClinGen and PanelApp all state autosomal **recessive** or biallelic.
- Heterozygous relatives in the Y580C and G167R families were healthy.
- **Recommendation:** record as autosomal recessive. The Orphanet label may reflect the early heterozygous reading of H142R (my inference).

**Penetrance and expressivity.** All reported biallelic immunodeficiency patients were affected, so penetrance looks complete, though ascertainment bias is likely. Expressivity is variable, especially for skin and skeletal features.

**Other genetic points**

| Item | Finding |
|---|---|
| Anticipation | Not reported |
| Germline mosaicism | Could not be excluded in the father of the T463K patient ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)) |
| Founder effect | Possible for G167R; both families come from the same region of Turkey ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |
| Carrier frequency | Not determined |

**Demographics.** CHUK patients in the 2025 review came from Belgium, Canada, Italy, Saudi Arabia and Turkey ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)). No sex bias can be assessed. Ages at last report range from 30 months to about 23 years.

---

## 10. Diagnostics

**Laboratory tests**

| Test | Expected finding |
|---|---|
| IgG, IgA, IgM | Usually low. Y580C at age 2: IgG 89 mg/dl, IgA <5, IgM 17 ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)). Can be mild early: T463K patient had IgG 355 mg/dL and IgM 31 mg/dL ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)) |
| B-cell subsets | Very low switched memory; naive predominance |
| T-cell subsets | Total counts may be **normal early**, so normal T-cell numbers do not exclude the disease |
| NK and Treg | Low in G167R |
| Liver enzymes | Often raised |
| Anti-type I IFN antibodies | Positive in all 4 tested |
| Routine autoimmune serology | May be negative. ANA, ASMA, anti-LKM-1 and others were negative in P1 despite autoimmune hepatitis ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |

**Imaging**
- Lymphoscintigraphy in P1 showed "the absence of lymphatic flow" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
- Chest CT can show bronchiectasis and missing mediastinal nodes ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).
- Skeletal radiographs can show sternal and sacral defects ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).

**Functional confirmation.** Reduced p100-to-p52 processing after lymphotoxin-β receptor stimulation of fibroblasts, or CD40L plus IL-4 stimulation of blood cells, is the most direct test. It is a research assay.

**Biopsy.** Liver biopsy shows lymphocytic inflammation with or without fibrosis. Gut biopsy shows T-cell infiltration or villous atrophy. Electrophysiology has no established role.

**Genetic testing**
- **Exome sequencing** is the best-supported approach, NCIT:C101295 (Whole Exome Sequencing). It found Y580C after a 264-gene immunodeficiency panel was negative ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)).
- **Panels** are useful only if they include CHUK.
- **If only one variant is found,** look for a second and confirm phase. The H142R case shows why; cDNA sequencing found the missed allele ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).
- **Microarray** is reasonable in syndromic cases. It found the 1q21.1 deletion in one child ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)).
- **Genome sequencing** could detect non-coding or structural variants, but no CHUK immunodeficiency case found this way was retrieved.
- Karyotyping, FISH, mitochondrial and repeat-expansion testing have no specific role that I found.

**Clinical criteria.** No disease-specific criteria were found.

**Differential diagnosis**

| Condition | Gene | Distinguishing features |
|---|---|---|
| NIK deficiency | MAP3K14 | No ectodermal dysplasia described; disseminated BCG and *Cryptosporidium* reported ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)) |
| RelB deficiency | RELB | Autoimmune skin, gut and liver disease; no ectodermal dysplasia described (same source) |
| NFKB2 disease, MONDO:0014260 (immunodeficiency, common variable, 10) | NFKB2 | Autosomal dominant; pituitary defects in 38% and ectodermal dysplasia in 30% of the C-terminal form (same source) |
| MONDO:0007124 (ankyloblepharon-ectodermal defects-cleft lip/palate syndrome) | TP63 | Strong overlap in appearance; test TP63. It was negative in both AEC-like CHUK patients |
| MONDO:0009901 (Bartsocas-Papas syndrome 1) | RIPK4 | Severe popliteal webbing ([PMID 25691407](https://pubmed.ncbi.nlm.nih.gov/25691407/)) |

**Practical clue.** An AEC-like child with TP63-negative testing and recurrent infections should have immunoglobulins checked and CHUK analysed (my inference from the two cases).

**Screening.** I found no newborn screening evidence. Early total T-cell counts were normal in Y580C, so TREC screening might miss cases (inferred). Cascade testing of relatives is appropriate once the family variants are known.

---

## 11. Outcome/Prognosis

**Survival.** "Three patients died (two after transplantation and one after chemotherapy for DLBCL)" ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)). That is 3 of the 6 immunodeficiency patients. No 5-year or 10-year survival estimates exist.

| Patient | Death | Cause |
|---|---|---|
| Y580C | 11 months after liver transplant at 22 | Persistent CMV viremia "resistant to ganciclovir, valganciclovir, and letermovir" ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)) |
| G167R P1 | 5 months after liver transplant | Cholangitis, sepsis, multiple organ failure ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) |
| H142R/P190L | Age 15 | Pulmonary hemorrhage days after second chemotherapy infusion ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)) |

**Complications.** These include bronchiectasis, growth failure, HP:0001395 (Hepatic fibrosis), liver failure, enteropathy and MONDO:0018905 (diffuse large B-cell lymphoma). The one lymphoma was the non-germinal-center type and negative for EBV RNA ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)).

**Prognostic factors (weak evidence).** Liver disease preceded two of the three deaths. Late immunoglobulin replacement was linked to worse outcome by the G167R authors. No validated biomarker exists.

**Recovery.** Missing lymphoid organs are not expected to recover (inferred).

---

## 12. Treatment

There are no trials or guidelines specific to this disease. A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=CHUK+OR+%22IKK+alpha%22&pageSize=20&fields=NCTId,BriefTitle,Condition) query for CHUK or "IKK alpha" returned no relevant study on its first page of 20.

| Treatment | NCIT term | Evidence in IKKα deficiency |
|---|---|---|
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Used in all three functionally studied kindred groups. Authors state "early IVIG therapy is crucial in managing disease symptoms" ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)). Observational |
| Antibiotic prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis) | Described for NIK deficiency ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)); extrapolated here |
| Anti-CMV drugs | NCIT:C517 (Ganciclovir) | Incomplete control in two patients. Agents: CHEBI:465284 (ganciclovir), CHEBI:63635 (valganciclovir), CHEBI:749693 (letermovir) |
| Liver transplant | NCIT:C15271 (Liver Transplantation) | Two patients; both died within a year |
| Lymphoma chemotherapy | NCIT:C15632 (Chemotherapy) | One patient; died early in treatment |
| Feeding support | NCIT:C52006 (Gastrostomy) | One patient ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)) |
| Reconstructive surgery | — | Ankyloblepharon, ectrodactyly and cleft palate repair (same source) |

**Stem cell transplantation: uncertain and untested here.** NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation)
- The review states it "was not performed" in CHUK patients ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)).
- The G167R authors argue that defects of lymphoid organ development "cannot be cured" this way, because the stroma is also affected. They suggest thymus transplantation afterwards as something to test ([PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)).
- Evidence from related NIK deficiency is mixed. The review counts four transplanted patients, with two survivors who achieved full reconstitution ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)). A 2025 report on two patients, both of whom died of infection-related complications, concluded "HSCT alone is insufficient to fully correct the immune disorder in MAP3K14 deficiency" ([PMID 41280889](https://pubmed.ncbi.nlm.nih.gov/41280889/)).
- In RelB deficiency, interferon autoantibodies persisted after transplantation ([PMID 39231201](https://pubmed.ncbi.nlm.nih.gov/39231201/)).

**Gene, RNA and targeted therapy.** None were found. Lentiviral wild-type CHUK corrected patient fibroblasts in the laboratory only ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/)). No pharmacogenomic data were found.

**Practical approach (my synthesis, not a guideline)**
1. Start immunoglobulin replacement early.
2. Consider antimicrobial prophylaxis.
3. Monitor CMV, liver enzymes, lung structure and growth.
4. Watch for lymphoma.
5. Discuss transplantation at an expert centre, before organ damage if it is considered.

---

## 13. Prevention

**Primary prevention.** The genetic disease cannot be prevented by lifestyle or environmental change. Reproductive options depend on knowing both family variants.

**Genetic counselling.** NCIT:C15240 (Genetic Counseling)
- For two carrier parents, the recessive recurrence risk is 25% per pregnancy (standard Mendelian calculation).
- A de novo second allele lowers this risk, but parental mosaicism may remain possible, as in the T463K family ([PMID 29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/)).
- Prenatal and preimplantation testing are technically possible once variants are known. No published use was found.

**Secondary prevention.** Test siblings early. Starting immunoglobulin before infections accumulate is supported only by the three-patient G167R observation.

**Tertiary prevention.** Immunoglobulin, prompt infection treatment and organ surveillance are reasonable.

**Immunization.** I found no CHUK-specific vaccine guidance or patient vaccine-response data. Live vaccines, including BCG, warrant specialist caution. BCG disease occurred in three NIK-deficient patients ([PMID 41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/)), and the extension to CHUK is my inference.

**Population screening and public health measures.** None were found.

---

## 14. Other Species / Natural Disease

**Natural disease.** I retrieved no report of naturally occurring CHUK immunodeficiency in animals, but I did not search OMIA directly. No breed association or zoonotic relevance was identified; this is a non-transmissible genetic disease.

**Orthologs and conservation**

| Species | Gene | Evidence |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | CHUK, NCBI Gene 1147 | [HGNC](https://rest.genenames.org/fetch/symbol/CHUK) |
| NCBITaxon:10090 (Mus musculus) | Chuk, MGI:99484 | [Alliance](https://www.alliancegenome.org/api/gene/MGI:99484) |
| Rat | RGD:1306661 | [HGNC](https://rest.genenames.org/fetch/symbol/CHUK) |
| NCBITaxon:7955 (Danio rerio) | poky/chuk/ikk1 | [PMID 20692251](https://pubmed.ncbi.nlm.nih.gov/20692251/) |

The epidermal role is conserved in zebrafish, but the details differ. Zebrafish need Ikk1 kinase activity and not the helix-loop-helix domain, unlike mice ([PMID 20692251](https://pubmed.ncbi.nlm.nih.gov/20692251/)).

---

## 15. Model Organisms

| Model | Main findings | Fit to human disease |
|---|---|---|
| **Y580C knock-in mouse** (CRISPR) | No inguinal or mesenteric nodes or Peyer's patches, no germinal centers, low IgG and IgA, few mTECs, reduced AIRE, organ infiltrates, rib fusion, poor *S. aureus* clearance; death at 20–40 weeks ([PMID 34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/)) | **Best model.** Mutant mice "phenocopy the patient findings" |
| **Chuk knockout mouse** | "Perinatally lethal", with taut skin and encased limbs ([PMID 10346820](https://pubmed.ncbi.nlm.nih.gov/10346820/)); limb and skin defects ([PMID 10195895](https://pubmed.ncbi.nlm.nih.gov/10195895/)); IKK activation intact ([PMID 10195896](https://pubmed.ncbi.nlm.nih.gov/10195896/)) | Models cocoon syndrome, not the immunodeficiency |
| **Kinase-dead knock-in mouse** | "Kinase-dead Ikkα knockin mice develop APECED-like phenotypes", with autoreactive T cells and chronic fungal infection ([PMID 28407484](https://pubmed.ncbi.nlm.nih.gov/28407484/)) | Relevant to autoimmunity and candidiasis |
| **Activation-loop (AA) knock-in mouse** | Healthy and fertile with a severe lactation defect ([PMID 11747812](https://pubmed.ncbi.nlm.nih.gov/11747812/)) | Pathway tool; lactation effect not studied in patients |
| **Thymus graft model** | Knockout embryonic thymus caused autoimmunity in athymic mice ([PMID 16547234](https://pubmed.ncbi.nlm.nih.gov/16547234/)) | Supports the central tolerance branch |
| **K5-IKKα transgene on knockout** | Restored thymic medulla and central tolerance ([PMID 17202344](https://pubmed.ncbi.nlm.nih.gov/17202344/)) | Shows the defect lies in thymic epithelium |
| **Zebrafish poky/ikk1 mutant** | Failed embryonic epidermal differentiation ([PMID 20692251](https://pubmed.ncbi.nlm.nih.gov/20692251/)) | Skin development only |
| **Patient cells and engineered lines** | Patient fibroblasts and T cells; IKKα-knockout HEK293T and 3T3 cells ([PMID 39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/); [PMID 39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/)) | Useful for variant testing |

**Kinase-independent skin function.** IKKα's role in the epidermis does not depend on its kinase activity or NF-κB in mice ([PMID 11287960](https://pubmed.ncbi.nlm.nih.gov/11287960/)). This may explain why kinase-dead G167R patients lack severe skin disease. It does not explain the ectodermal features in the kinase-dead H142R/P190L patient. This remains unresolved.

**Model limitations**
- Y580C mice had normal serum IgM, whereas the patient's IgM was low at age 2.
- The mice were raised pathogen-free.
- I found no G167R, H142R/P190L or T463K animal models.

**Applications.** The Y580C mouse suits studies of lymphoid organ development, thymic tolerance and transplant strategy.

---

## Key gaps and curation cautions

1. **Inheritance conflict:** Orphanet's dominant label should not be copied without comment.
2. **Patient counts vary:** Orphanet lists nine; the 2025 review lists seven CHUK patients, six with evaluated immunodeficiency.
3. **T463K/R457fs has no functional proof,** and the patient has a second genetic diagnosis.
4. **Human thymus data are missing.** Thymic failure is inferred from mice.
5. **No OMIM phenotype entry** was found for this disease. Do not substitute 613630 or 619339, which are the allelic developmental disorders.
6. **Unread material:** the supplements with per-patient tables for G167R, H142R/P190L and the 2025 review should be checked before entering exact frequencies.

---

## Principal references

| PMID | Citation | Evidence type |
|---|---|---|
| [34533979](https://pubmed.ncbi.nlm.nih.gov/34533979/) | Bainter et al., *Sci Immunol*, 17 Sep 2021 | Human, mouse, in vitro |
| [39550372](https://pubmed.ncbi.nlm.nih.gov/39550372/) | Cildir et al., *Nat Commun*, 16 Nov 2024 | Human, in vitro |
| [39812688](https://pubmed.ncbi.nlm.nih.gov/39812688/) | Riller et al., *J Exp Med*, 15 Jan 2025 | Human, in vitro |
| [29523099](https://pubmed.ncbi.nlm.nih.gov/29523099/) | Cadieux-Dion et al., *BMC Med Genet*, 9 Mar 2018 | Human |
| [28513979](https://pubmed.ncbi.nlm.nih.gov/28513979/) | Khandelwal et al., *Am J Med Genet A*, 2017 | Human (abstract read) |
| [41608125](https://pubmed.ncbi.nlm.nih.gov/41608125/) | Le Voyer, Casanova, Puel, *J Hum Immun*, 21 Nov 2025 | Review |
| [20961246](https://pubmed.ncbi.nlm.nih.gov/20961246/) | Lahtela et al., *N Engl J Med*, 2010 | Human, cocoon syndrome (abstract read) |
| [25691407](https://pubmed.ncbi.nlm.nih.gov/25691407/) | Leslie et al., *Am J Med Genet A*, 2015 | Human, pterygium disorders (abstract read) |
| [41280889](https://pubmed.ncbi.nlm.nih.gov/41280889/) | Köstel Bal et al., *Front Immunol*, 2025 | Human, NIK deficiency (abstract read) |
| [39231201](https://pubmed.ncbi.nlm.nih.gov/39231201/) | Le Voyer et al., *PNAS*, 2024 | Human, RelB deficiency (abstract read) |
| [11520989](https://pubmed.ncbi.nlm.nih.gov/11520989/) | Senftleben et al., *Science*, 2001 | Mouse (abstract read) |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 30 |
| On topic | 18 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39812688` *(abstract only)*: "the cleavage of p100 to p52 was nearly abolished"
  - Text part not found as substring: 'the cleavage of p100 to p52 was nearly abolished' (note: only abstract available for PMID:39812688, full text may contain this excerpt)
- `PMID:39812688` *(abstract only)*: "could also reflect the instability of kinase-dead variants"
  - closest text in source: "Here, we describe compound heterozygous variants in the kinase domain of IKKα in a female patient with hypogammaglobulinemia, recurrent lung infections, and Hay-Wells syndrome-like features"
- `PMID:39812688` *(abstract only)*: "but did not neutralize IFN-β"
  - closest text in source: "The patient had neutralizing autoantibodies against type I IFN, akin to non-canonical NF-κB pathway deficiencies"
- `PMID:39812688` *(abstract only)*: "found downregulated in patient fibroblasts upon TNFα stimulation"
  - closest text in source: "The absence of IKKα causes fetal encasement syndrome in humans, fatal in utero, while an impaired IKKα-NIK interaction was reported in a single patient and causes combined immunodeficiency"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `GEO:GSE55105` (1 mention) - The NF-kB genomic landscape in lymphoblastoid B-cells
  - shared terms: found

Weighed against this report's own most characteristic terms: `patient`, `g167r`, `chuk`, `disease`, `cell`, `found`, `h142r`, `ikk`, `immunodeficiency`, `y580c`, `variant`, `p190l`, `liver`, `infection`, `read`, `nik`, `defect`, `phenotype`, `kinase`, `gene`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 118 |
| Resolved | 110 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 88 |
| Terms named correctly | 88 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:697403` (1 mention), reported as "Orphanet"
- `MGI:99484` (3 mentions)
- `RGD:1306661` (1 mention), reported as "Rat"

110 of 118 terms resolved to a current term; the rest could not be looked up either way.