---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:08.429698'
end_time: '2026-12-22T04:29:15.274034'
duration_seconds: 606.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LAMB1-Related Adult-Onset Leukoencephalopathy
  mondo_id: MONDO:0980752
  category: Mendelian
  causal_genes: LAMB1
  omim_id: OMIM:621424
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
  web_search_requests: 10
  num_turns: 37
  total_cost_usd: 1.94833693
  session_id: 4f734c2b-844c-4c41-a970-47c436042a02
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 259
  retrieval_calls: 256
  assistant_text_blocks: 2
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
citation_count: 34
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 26
  on_topic: 12
  off_topic: 1
  off_topic_references:
  - PMID:42304470
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 51
  not_configured: 4
  not_configured_terms:
  - DOID:0070722
  - OMIA:002479
  - MGI:96743
  - RGD:1306311
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LAMB1-Related Adult-Onset Leukoencephalopathy
- **MONDO ID:** MONDO:0980752 (if available)
- **Causal gene(s):** LAMB1
- **OMIM:** OMIM:621424
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LAMB1-Related Adult-Onset Leukoencephalopathy** covering all of the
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

**Source handling:** All four sources came back flagged as non-preapproved, so quotes are kept under 125 characters and the rest is paraphrased. That means I can give short exact excerpts, not full verbatim passages. Where something came only from the model-written summary in the fetch output, I label it SUMMARY. Those words belong to the summary, not the article.

## (1) PMC11964016 (Cho BPH et al., J Am Heart Assoc 2024;13:e035771; PMID 39082428)

**Coverage:** Verbatim for the first 39,913 of 122,957 characters (front matter through about row 20 of Table 1). The rest is a summary. Re-fetching returns the same split, so I did not retry. The summary's page-status note is wrong that the article opening is missing; the verbatim text includes it.

**Verbatim, in the text I read:**
- The abstract and keywords do not mention LAMB1. The abstract names LAMC1 among matrisomal genes.
- Introduction: LAMB1 appears in a list of "rarer causes" of monogenic cSVD, citing reference 8.
- Methods, "Selection of Candidate Genes": LAMB1 is one of six recently implicated genes added to the 14 PanelApp genes.
- Results: "Additionally, a recently reported pathogenic variant in LAMB1 was identified." This is the only LAMB1 sentence in the visible Results text.
- Table 1, index 11: "LAMB1: p.Leu1730Ter", exon 33, domain blank, population cohort "Absent". The caption reads "List of Patients With cSVD With a Known Mutation (n=23)". So "patient 11" in your query is Table 1 index 11.
- Relevant counts: 257 suspected cSVD cases in the abstract (252 analysed), 13,086 nonstroke controls in the abstract, and known-gene variants in 8.9% of cases.

**SUMMARY only (not checked against page text):**
- Carrier: female, labelled "01-007" in the text, heterozygous p.Leu1730Ter. The summary calls it a frameshift, but "Ter" is stop-codon notation, so check this against the full text.
- Symptoms at recruitment: memory deficit and migraine with aura.
- Ages: TIA at 57, stroke at 61, brain MRI at 64, death at 67. PanelApp's review repeats these (see 3).
- MRI at 64: extensive confluent white matter hyperintensities with lacunar infarcts, prominent external capsule involvement, anterior temporal poles spared, no cerebral microbleeds. Figure 2 caption: temporal-lobe lesions.
- Family history: father and two maternal aunts with stroke.
- Segregation and function: the same variant in an unrelated French cSVD patient; the truncated protein escapes nonsense-mediated decay; classed as likely pathogenic. This conflicts with the same summary's later statement that "Both of the LAMB1 variants identified were interpreted as a variant of uncertain significance." Unresolved.
- Table 3 LAMB1 row: 3 cases (2.4%) vs 254 controls (2.4%), OR 0.97, P=0.60; excluding known-mutation cases, 2 cases (1.9%), OR 0.77, P=0.74.
- Discussion: the summary quotes "a recently reported pathogenic variant in LAMB1 was identified", nearly the same as the verbatim Results sentence. The Discussion was not read, so this may be misplaced. The summary also reports a LAMB1–LAMC1 laminin statement and that LAMB1 is in the Conclusion among four known genes.
- Reference 8 (per summary): Aloui C et al., Ann Neurol 2021, "End-truncated LAMB1 causes a hippocampal memory defect and a leukoencephalopathy." This matches PanelApp's PMID 34606115.

## (2) PMC13388773 (Guyler SK et al., J Neurol 2026;273:478; PMID 42481886; doi 10.1007/s00415-026-14018-2)

**Coverage:** Verbatim for the first 39,913 of 168,079 characters (abstract, methods, results through Table 1 and part of Table 2). About 128k characters are summary. The final ~28k characters (reference list from about ref 49) were not read. The fetch output gives offset 139913 for reading on; I did not fetch it, since it would cover only references.

**Cohort (verbatim):**
- 117 patients suspected of monogenic cSVD, referred to the Genomics Research Centre (QUT, Brisbane). Of 1,281 referrals (1997–2024), 117 were selected.
- Inclusion (paraphrased): clinical suspicion of CADASIL or other monogenic cSVD; no vascular risk factors including hypertension or hyperlipidaemia; negative for a targeted panel of NOTCH3, HTRA1, COL4A1, COL4A2, TREX1, FOXC1 and GLA. The summary said the Methods were not visible, but they are.
- Controls: 1,035 UK Biobank WGS-derived individuals, mean age 53 (SD 7.3), 518 male and 517 female, with no neurological or cerebrovascular disease.
- Ancestry: 6 non-European cases excluded, leaving 111 for burden analysis.

**Every LAMB1 mention in the visible text:**
1. Results, the 18-variant paragraph: LAMB1 is one of nine genes listed as carrying rare, likely disease-causing variants: "ABCC6, LAMB1, APP, COLGALT1 LAMC1, EFEMP1, FBN2, SH3PXD2A, and VCAN".
2. Table 1, three LAMB1 variants (hg38, gnomAD v4.1.0 non-Finnish European MAF; transcript NM_002291.3):

| Variant | Patient | MAF | ClinVar | CADD | PolyPhen | SIFT | REVEL |
|---|---|---|---|---|---|---|---|
| c.1380C>A p.Cys460Ter (chr7:107,975,088) | DGR24 | 0.000001707 | N/A | 39 | N/A | N/A | – |
| c.680 T>C p.Leu227Ser (chr7:107,980,808) | DGR330 | 0.001144 | VUS/Likely Benign | 24.2 | 0.702 | 0.001 | 0.682 |
| c.2620G>T p.Asp874Tyr (chr7:107,959,319) | DGR556 | N/A | N/A | 23.7 | 0.982 | 0.01 | 0.407 |

3. Table 2, LAMB1 row (Fisher's exact test, FDR-adjusted):
   - Rare variants: 5 (4.4%) cases vs 25 (2.4%) controls; P=0.20 (adjusted 0.74); OR 1.90.
   - Likely-damaging variants ("Del" columns): 3 (2.7%) cases vs 5 (0.5%) controls; P=0.03 (adjusted 0.3); OR 5.71.
   - Neither is significant after correction.

No LAMB1 mention appears in the verbatim Abstract. The SUMMARY says LAMB1 is discussed in the Discussion (protein-truncating LAMB1 variants reported in monogenic cSVD, citing Aloui) and is absent from the Conclusion; neither was read.

**Results (verbatim unless marked):**
- 75 rare variants across 19 of 28 assessed genes.
- 18 rare, likely disease-causing variants across nine genes: 2 previously pathogenic, 10 VUS, 6 not in ClinVar. The 18 are variants, not cases. The summary's "18 of 117 cases (15.4%)" conflates the two.
- ABCC6 burden significant (adjusted P 9.42×10⁻⁶ for rare variants; 0.011 for likely-damaging). FBN2 enriched in controls (adjusted P 0.041, OR 0.30).
- Abstract: MYH11 and NOTCH1 each adjusted P=0.01. Novel associations for COL7A1, HMCN1, LAMA1, MMP9, TENM4, TNC and TTN. LAMB1 is not named as significant.
- SUMMARY only: PanelApp analysis (35 of 111 with rare likely-damaging variants; four pathogenic in SQSTM1 and ANGPTL6) and gene-set enrichment counts.

## (3) PanelApp panel 474, gene LAMB1 (read in full, 39,228 characters, not truncated)

The gene is Green list (high evidence). The header gives MOI as "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted". The Details block still shows "BIALLELIC", and the history shows BIALLELIC set in January 2023. The current review (9 Oct 2026) proposes the monoallelic MOI.

**Reviewer comments on Aloui 2021 (PMID 34606115):**
- **Ida Ertmanska (Genomics England curator), 9 Oct 2026, panel v9.25.** The "MONOALLELIC ADULT CASES" paragraph reports:
  - "exome data of 258 cerebral small vessel disease patients".
  - "4 patients had het frameshift variants in LAMB1 residues 1721-1750", predicted to escape NMD. Patient 5 had a heterozygous splice variant with "not much detail provided".
  - "Age at first symptom was 20-67 yrs for patients 1-4."
  - "Common phenotype was hippocampal memory defect and leukoencephalopathy."
  - Not given for Aloui patients: c./p. notation for each variant, gnomAD counts, individual ages, individual first symptoms, or MRI.
- **Eleanor Williams (curator, on behalf of David Lynch, James Polke, Henry Houlden and Lucy Jenkins), 22 Dec 2022, panel v3.4.** The evidence line reads: "A significant over-representation of truncating (non-NMD) LAMB1 variants in CSVD pateints vs. controls." It also says "Four familes with 3 different frameshifts variants that escape NMD presented." Both quotes keep the original typos. MOI is recorded as AD. No variant notation, ages or MRI.
- Not about Aloui and not detailed here: Arina Puzriakova (2023, promotion to Green) and Achchuthan Shanmugasundram (2023, lissencephaly phenotype).

**Cross-references in the same reviews (not Aloui):**
- Cho 2024 (PMID 39082428), as "P11": "P11 had a het LAMB1 variant p.Leu1730Ter." The review also gives TIA at 57, stroke at 61, death at 67, and MRI at 64 showing "extensive confluent white matter hyperintensities", with lacunar infarcts. Memory deficit and migraine with aura are also listed. This matches "patient 11" and corroborates the ages in (1).
- Yasuda 2020 (PMID 32548278), biallelic missense: c.1378T>C p.Cys460Arg, homozygous, age 37. The review states "There is only 1 het individual reported in gnomAD v4.1.2 with this variant." This gnomAD count is for the Yasuda variant, not for Aloui's.
- Morel 2023 (PMID 37063705): six patients from two families with end-truncating variants escaping NMD, aged 30–80. The four patients over 50 had an amnestic hippocampal-type syndrome.

## (4) Europe PMC search (query as given; hitCount 54)

https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=LAMB1%20AND%20(leukoencephalopathy%20OR%20%22small%20vessel%20disease%22)%20AND%20(biobank%20OR%20prevalence%20OR%20penetrance)&format=json&pageSize=50&resultType=lite

I read the first page of 50 results. Four were not read; a next-page URL exists. The results are verbatim from the JSON, but the search is loose and many hits are unrelated (IBD, Lyme disease, hydrocephalus, conference abstract books). **No title on this page is primarily a LAMB1 population-frequency, biobank, prevalence or penetrance study.** The closest are:
- PMID 39082428 (Cho 2024): "Rare Sequence Variation Underlying Suspected Familial Cerebral Small-Vessel Disease." Its abstract (verbatim) reports 257 cases and 13,086 controls, but does not name LAMB1. LAMB1 counts come only from the summary (see 1).
- PMID 42481886 (Guyler 2026, J Neurol): "Whole-exome sequencing identifies matrisomal gene associations in monogenic cerebral small vessel disease." LAMB1 burden was not significant (see 2).
- PMID 42661427 (Guyler 2026, Clin Genet): "Identification of Copy Number Variants as a Suspected Cause of Cerebral Small Vessel Disease." Not about LAMB1 frequency; abstract not read.
- PMID 42304470 (Zhang 2026): "Roles and therapeutic prospects of the laminin family in disorders of the nervous system." A review; not a frequency study.

# LAMB1-Related Adult-Onset Leukoencephalopathy: Disease Characteristics Report

## Scope and evidence limits

**The disease.** This report covers MONDO:0980752 (leukoencephalopathy without lacunae, adult-onset), OMIM 621424. It is an autosomal dominant disorder caused by heterozygous, late (3′-end) truncating variants in **LAMB1**, HGNC:6486 (LAMB1), which encodes laminin subunit beta-1.

**Not to be confused with:** the recessive LAMB1 disorder (OMIM 615191), which involves brain malformation and usually starts prenatally or in childhood. It is discussed only for contrast.

**What I could and could not read:**

| Source | Access |
|---|---|
| Morel 2023, Yasuda 2020, Yasuda 2025, Liu 2015 (mouse) | Most or all of the text |
| Cho 2024, Guyler 2026 | Partly direct, partly automated summary (marked † below) |
| Aloui 2021 (founding paper), Palacino 2026, Zamora 2025 | Abstract only |
| OMIM entries | Search excerpts only; the pages refused access |
| European Academy of Neurology (EAN) 2020 guideline | Abstract and search excerpts only |

- Details of Aloui 2021 beyond its abstract come from curator notes in Genomics England PanelApp.
- About 13 clinically described patients were found. All frequencies below are therefore fragile.

---

## 1. Disease information

**Overview.** The disease is a familial cerebral small vessel disease (cSVD). It combines a hippocampal-type episodic memory defect with a diffuse vascular leukoencephalopathy. The founding paper describes "a hippocampal type episodic memory defect and a diffuse vascular leukoencephalopathy" ([Aloui 2021, PMID 34606115](https://pubmed.ncbi.nlm.nih.gov/34606115/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0980752 (leukoencephalopathy without lacunae, adult-onset) | [OLS](https://www.ebi.ac.uk/ols4/api/terms?iri=http://purl.obolibrary.org/obo/MONDO_0980752) |
| OMIM | 621424 | OLS cross-reference |
| UMLS / MedGen | C6065932 / 1896161 | OLS cross-references |
| Disease Ontology | DOID:0070722 | [MGI](https://www.informatics.jax.org/disease/DOID:0070722) |
| KEGG | H03113 | [KEGG](https://www.kegg.jp/entry/H03113) |
| ICD-11 | 8B22.Y | KEGG |
| Orphanet, MeSH, ICD-10 | None found in the sources read | – |

**Synonyms**
- Leukoencephalopathy without lacunae, adult-onset
- LUCAO
- Adult-onset leukoencephalopathy without lacunae
- LAMB1-related adult-onset leukoencephalopathy

**A caution on the name.** "Without lacunae" is not absolute. Lacunes have been reported in two carriers (Section 3).

**Source type.** The evidence comes from individual case reports, small families and one exome case-control analysis. It does not come from electronic health records or a registry.

---

## 2. Etiology

**Primary cause.** The cause is genetic: heterozygous germline truncating variants near the 3′ end of LAMB1 that escape nonsense-mediated decay (NMD).
- The discovery study applied "a gene-based collapsing test of rare protein-truncating variants identified in exome data of 258 unrelated CSVD patients".
- It found that "LAMB1 truncating variants escaping nonsense-mediated messenger RNA decay are strongly overrepresented in CSVD patients" (p < 5 × 10⁻⁸) ([PMID 34606115](https://pubmed.ncbi.nlm.nih.gov/34606115/)).

**Genetic risk factors**
- The established risk is the variant class above.
- LAMB1 variation in general is not an established risk factor:
  - A 257-case UK study found similar LAMB1 variant frequencies in cases and controls (OR 0.97, P = 0.60)† ([Cho 2024, PMID 39082428](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11964016/fullTextXML)).
  - An Australian study found likely damaging LAMB1 variants in 2.7% of cases versus 0.5% of controls. This was not significant after correction (P = 0.03, adjusted 0.3) ([Guyler 2026, PMID 42481886](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13388773/fullTextXML)).

**Family history and age.** Family history is relevant because inheritance is dominant. Memory impairment and extensive white matter disease cluster after age 50 ([Morel 2023, PMID 37063705](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML)).

**Not found:** environmental risk factors, protective factors (genetic or environmental), modifier genes, and gene-environment interactions specific to this disease.

---

## 3. Phenotypes

Unless stated otherwise, frequencies are from the 6 patients in 2 families described by [Morel 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML). This is the only series read in detail.

### Clinical features

| Phenotype | HPO term | Frequency and characteristics |
|---|---|---|
| Hippocampal-type episodic memory defect | HP:0002354 (Memory impairment) | 4/4 patients over 50; slight worsening in the 2 with several years of follow-up |
| Early cognitive complaints | HP:0100543 (Cognitive impairment) | Both patients under 50 had attention, word-finding or memory complaints with normal or near-normal testing |
| Mild executive dysfunction | HP:0033051 (Impaired executive functioning) | Very mild in 1 patient in their 40s; mild in 1 patient in their 50s |
| Transient sensory or motor episodes | HP:0003401 (Paresthesia) | 4 patients had numbness, tremor or tingling; one had attacks lasting several weeks |
| Faintness without loss of consciousness | HP:0031972 (Presyncope) | At least 2/6 |
| Paraphasia attacks | No term found | 1/6 |
| Intention tremor | HP:0002080 (Intention tremor) | 1/6, mild, left hand |
| Depression | HP:0000716 (Depression) | 1/6, with psychotic features, HP:0000709 (Psychosis), in their 70s |
| Apathy | HP:0000741 (Apathy) | 1/6, severe |
| Migraine | HP:0002076 (Migraine) | Seen in the 2026 case ([PMID 41989639](https://pubmed.ncbi.nlm.nih.gov/41989639/)) |
| Migraine with aura | HP:0002077 (Migraine with aura) | Seen in the Cho 2024 carrier ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/474/gene/LAMB1/)) |
| Transient ischemic attack | HP:0002326 (Transient ischemic attack) | Cho carrier, age 57 (PanelApp) |
| Stroke | HP:0001297 (Stroke) | Cho carrier, age 61 (PanelApp) |

### Imaging features

| Finding | HPO term | Frequency |
|---|---|---|
| Leukoencephalopathy | HP:0002352 (Leukoencephalopathy) | 6/6; confluent and extensive in the 4 oldest |
| White matter T2 hyperintensity | HP:0030890 (Hyperintensity of cerebral white matter on MRI) | 6/6; limited to the centrum semiovale in the 2 youngest |
| Pontine T2 hyperintensity | HP:0012748 (Focal T2 hyperintense brainstem lesion) | Most patients, including young ones |
| Lacunes | HP:0032325 (Lacunar stroke), nearest term | 1/6 (right thalamus), plus the Cho carrier |
| Microbleeds or hemorrhage | No microbleed term found | 0/6 |
| Grey or white matter atrophy | – | 0/6, so hippocampal atrophy is not a reported feature |

The Morel paper is internally inconsistent on the lacune. The results text reports it in patient F2-1, while a figure legend says no lacunar infarcts were seen.

### Onset, severity and quality of life
- **Onset:** age at first symptom was 20–67 years in four Aloui patients ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/474/gene/LAMB1/)). Another curator gives 20–63 years ([PanelApp panel 579](https://panelapp.genomicsengland.co.uk/panels/579/gene/LAMB1/)). HP:0003581 (Adult onset) applies.
- **Severity:** usually mild to moderate. HP:0003677 (Slowly progressive) fits the available follow-up.
- **Daily function:** all six Morel patients remained fully independent, which the authors considered mild cognitive impairment without dementia.
- **Quality of life:** no EQ-5D, SF-36 or similar data were found.

---

## 4. Genetic and molecular information

**Gene.** HGNC:6486 (LAMB1), laminin subunit beta 1; 7q31.1; NCBI Gene 3912; OMIM 150240; UniProt P07942; MANE transcript NM_002291.3 ([HGNC](https://rest.genenames.org/fetch/symbol/LAMB1)).

### Reported adult-onset, late-truncating variants

| Variant (NM_002291.3) | Classification or evidence | Source |
|---|---|---|
| c.5123_5124delinsT, p.(Lys1708IlefsTer23) | Pathogenic in ClinVar (UID 4531163) | [Morel 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML) |
| c.5161dup, p.(Met1721fs) | Pathogenic in ClinVar (UID 4531164) | ClinVar |
| c.5250_5253del, p.(Asn1750LysfsTer4) | Pathogenic in ClinVar (UID 4531161) | [Morel 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML) |
| p.Leu1730Ter | Absent from the study's population comparison | [Cho 2024](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11964016/fullTextXML) |
| c.5188_5189del, p.(Leu1730fs) | Conflicting classifications in ClinVar (UID 1366041) | ClinVar |
| Heterozygous splice variant | One Aloui patient, little detail given | [PanelApp](https://panelapp.genomicsengland.co.uk/panels/474/gene/LAMB1/) |

- The p.Leu1730Ter and p.(Leu1730fs) entries may be the same DNA change described differently. That is my inference and needs checking.
- The 2026 case carries a "heterozygous frameshift LAMB1 deletion" classed as likely pathogenic. The abstract does not give its notation ([PMID 41989639](https://pubmed.ncbi.nlm.nih.gov/41989639/)).

### Genotype-phenotype pattern

| Variant class | Inheritance | Phenotype |
|---|---|---|
| Late truncation, NMD-escaping (boundary about c.5166/p.1722 per Morel) | Dominant | Adult-onset leukoencephalopathy with memory defect |
| Early truncation, NMD-prone | Recessive | Cobblestone malformation and related disease |
| Missense | Recessive | Variable, sometimes milder |

- The recessive form was defined by "homozygous deleterious mutations in LAMB1, encoding laminin subunit beta-1, in two families" ([Radmanesh 2013, PMID 23472759](https://pubmed.ncbi.nlm.nih.gov/23472759/)).
- p.Lys1708 lies just upstream of the stated boundary, but its frameshift stop falls downstream of it. The authors predict NMD escape.

**Atypical adult-onset recessive case.** A 37-year-old Japanese woman with consanguineous parents was homozygous for c.1378T>C, p.Cys460Arg.
- She had migraine at 22, a white matter lesion at 30, gait disturbance at 31, and memory and executive problems from 35 ([Yasuda 2020, PMID 32548278](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7251513/fullTextXML)).
- Whether she belongs under OMIM 621424 or 615191 is unsettled. I recommend not merging her features into the dominant phenotype.

**Origin and functional consequence.** Reported variants are germline. A gain-of-function or dominant-negative effect is proposed but not proven (Section 6).

**Not found:** modifier genes, epigenetic changes, causal chromosomal abnormalities, and gnomAD constraint values (the page did not load).

---

## 5. Environmental information

No environmental, lifestyle or infectious contributors have been reported in the sources retrieved. Infectious agents are not applicable to this Mendelian disorder. Whether vascular risk factors such as hypertension or smoking worsen the disease has not been studied in LAMB1 carriers, as far as I could find.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **A heterozygous late truncating LAMB1 variant** creates a premature stop codon near the 3′ end. *Demonstrated.*
2. This position **allows the mRNA to escape NMD**, GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay). *Predicted from position; supported by step 3.*
3. Escape **results in a stable, C-terminally truncated laminin β1 protein**. *Demonstrated:* truncated forms were found in patient fibroblasts ([PMID 34606115](https://pubmed.ncbi.nlm.nih.gov/34606115/)).
4. Truncation **removes the end of the coiled-coil region** used for joining α and γ chains. *Inferred:* UniProt places coiled-coil at residues 1442–1781 of 1786 ([UniProt P07942](https://rest.uniprot.org/uniprotkb/P07942.txt)).
5. Abnormal protein handling follows, with two reported observations:
   - **5a. Intracellular retention.** Truncated forms are "trapped in the cytosol" of patient fibroblasts. *Demonstrated in patient cells.*
   - **5b. Abnormal secretion.** Late-truncated LAMB1 is "uniquely detected as a monomer in the culture medium" ([Yasuda 2025, PMID 40237576](https://pubmed.ncbi.nlm.nih.gov/40237576/)). *Demonstrated in transfected HEK293T cells.*
6. Either route **is proposed to disrupt laminin function in the vascular basement membrane**, GO:0005604 (basement membrane). *Inferred, not shown in human brain.*
7. Basement membrane disruption **is proposed to impair the blood-brain barrier or oligodendrocytes**. *Speculative.* Morel suggests hyperintensities "may be secondary to water leakage through the blood-brain barrier or oligodendrocyte alterations".
8. The chain then branches to the clinical picture:
   - **8a. White matter damage** leads to the diffuse leukoencephalopathy. *The finding is demonstrated; the link is inferred.*
   - **8b. Hippocampal dysfunction** leads to the episodic memory defect. *The cause is unknown.* It could follow white matter disconnection or a direct effect of altered laminin on hippocampal neurons.

Steps 5a and 5b are not fully reconciled. They come from different cell systems and may both occur.

### Protein dysfunction: gain or loss of function?
- Yasuda 2025 found "a lower molecular band (~220 kDa) only in cells transfected with late frameshift variants". Early truncations showed reduced protein in cell lysates.
- The authors propose "antimorphic (dominant negative), hypermorphic, or neomorphic GoF mechanisms" and state that further experiments are needed ([full text](https://academic.oup.com/hmg/article-lookup/doi/10.1093/hmg/ddaf050)).
- Simple haploinsufficiency looks unlikely. Early truncations cause recessive disease, and heterozygous Lamb1 knockout mice had no phenotype ([Liu 2015, PMID 26705335](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4749547/fullTextXML)).

### Evidence linking laminin β1 to memory (model organisms)
- **Rat, over-expression:** "Transfection of LB1 WT plasmid to hippocampal CA1 neurons impaired water maze performance in rats" ([Yang 2011, PMID 21849984](https://www.nature.com/articles/npp2011148)).
- **Animal pain model, loss of expression:** "Silencing of hippocampal LAMB1 exacerbates pain sensitivity and induces cognitive dysfunction" (2025, PMID 40397355, PMC12698907).
- Together these suggest that both too much and too little laminin β1 can affect hippocampal function. Neither study modeled the human truncating variants.

### Suggested ontology terms

| Type | Terms |
|---|---|
| Biological process | GO:0071711 (basement membrane organization); GO:0035633 (maintenance of blood-brain barrier); GO:0009306 (protein secretion); GO:0065003 (protein-containing complex assembly); GO:0007613 (memory) |
| Molecular function | GO:0005201 (extracellular matrix structural constituent); GO:0005178 (integrin binding) |
| Cell types, candidate | CL:2000044 (brain microvascular endothelial cell); CL:2000043 (brain pericyte); CL:0000127 (astrocyte); CL:0000128 (oligodendrocyte); CL:1001571 (hippocampal pyramidal neuron) |
| Cell type with direct patient evidence | CL:0002620 (skin fibroblast); the abstract says only "fibroblasts", so skin origin is assumed |

**Expression.** LAMB1 has low single-cell specificity and falls in a mesenchymal extracellular matrix cluster ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000091136-LAMB1/single+cell))†.

**Not found:** disease-specific transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or CRISPR-screen data, or evidence of metabolic or immune involvement.

---

## 7. Anatomical structures affected

| Level | Structure | Evidence |
|---|---|---|
| Organ | UBERON:0000955 (brain) | Primary organ |
| Tissue | UBERON:0002437 (cerebral hemisphere white matter) | All imaged Morel patients |
| Site | UBERON:0008967 (centrum semiovale) | Earliest site; involved in the youngest patients |
| Site | UBERON:0004545 (external capsule of telencephalon) | Affected in all but the youngest patient |
| Site | UBERON:0000988 (pons) | Most patients |
| Site | UBERON:0002421 (hippocampal formation) | Implicated by memory profile, not by visible atrophy |
| Vessel | UBERON:0003499 (brain blood vessel) | Presumed, based on small vessel disease classification |

- **Spared areas:** juxtacortical white matter was spared and gyral white matter only partly affected ([Morel 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML)). In the Cho carrier the anterior temporal poles were spared†.
- **Subcellular:** GO:0005829 (cytosol), where truncated protein accumulates, and GO:0005604 (basement membrane), the normal location.
- **Lateralization:** the leukoencephalopathy is described as diffuse. No unilateral pattern was reported.
- **Other organs:** visual and cardiovascular investigations and spinal cord MRI were normal in the Morel series. No secondary organ involvement was found.

---

## 8. Temporal development

- **Onset:** adult, usually insidious, with first symptoms from 20 to 67 years. MGI describes "onset in the sixth to seventh decade" ([MGI](https://www.informatics.jax.org/disease/DOID:0070722)). This probably reflects recognized memory impairment rather than the first symptom.
- **Long preclinical phase:** "Early cognitive complaints and imaging abnormalities might exist decades before" ([PMID 37063705](https://pubmed.ncbi.nlm.nih.gov/37063705/)).
- **Course:** chronic and slowly progressive, sometimes with transient episodes that resolve.

No formal staging system exists. The following outline is my synthesis of the published cases:

| Phase | Typical features |
|---|---|
| Early (under 50) | Subtle complaints, transient episodes, hyperintensities limited to the centrum semiovale |
| Established (over 50) | Hippocampal-type amnesia, confluent leukoencephalopathy |
| Complicated (minority) | Transient ischemic attack, stroke or lacunes |

No remission pattern or critical treatment window has been defined.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance), supported by [UniProt](https://rest.uniprot.org/uniprotkb/P07942.txt) and the current PanelApp review. PanelApp's detail fields still show older biallelic settings on some pages.
- **Penetrance:** unknown. Human Disease Genes states that prevalence and penetrance "are currently unknown" ([source, search excerpt](https://humandiseasegenes.nl/lamb1-dominant/clinical-characteristics)).
- **Expressivity:** variable. One family included members with near-normal testing and others with clear amnesia.
- **Prevalence and incidence:** no estimates found.

**Diagnostic yield in cSVD cohorts**

| Cohort | Pathogenic late-truncating LAMB1 carriers |
|---|---|
| Aloui 2021, 258 unrelated cSVD patients (France) | 5 patients per PanelApp; one curator counts 5 families, while an OMIM excerpt says 4 |
| Cho 2024, 257 suspected familial cSVD cases (UK) | 1 |
| Guyler 2026, 117 suspected monogenic cSVD cases (Australia) | None listed; one heterozygous early truncation, p.Cys460Ter, of uncertain meaning |

**Sex.** The Morel series had 3 men and 3 women. No reliable sex ratio can be given.

**Not found:** founder effects, anticipation, germline mosaicism, ethnic enrichment or carrier frequency. Consanguinity matters for the recessive disorder, not this one.

---

## 10. Diagnostics

### When to suspect it
The authors recommend that this combination in adults over 50 "should lead to LAMB1 screening to avoid unnecessary invasive investigations" ([PMID 37063705](https://pubmed.ncbi.nlm.nih.gov/37063705/)):
- episodic memory loss of the hippocampal type, and
- extensive leukoencephalopathy.

No formal diagnostic criteria exist.

### Tests

| Test | Expected result | NCIT term |
|---|---|---|
| Brain MRI | Confluent T2 hyperintensities, external capsule and often pontine involvement, no gadolinium enhancement, no microbleeds | NCIT:C16809 (Magnetic Resonance Imaging) |
| Neuropsychological testing | Hippocampal-type amnestic syndrome with or without mild executive deficits | None matched |
| Lumbar puncture | Normal, including amyloid and tau markers | NCIT:C15327 (Lumbar Puncture) |
| Genetic testing | Heterozygous late truncating LAMB1 variant | NCIT:C15709 (Genetic Testing) |

The imaging and cerebrospinal fluid results are from [Morel 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10096279/fullTextXML). No validated blood biomarker, electrophysiological signature, brain biopsy or autopsy finding was found.

### Genetic testing approach
- **Gene panel first**, NCIT:C198412 (Multi-gene Panel Sequencing). Morel used an 8-gene cSVD panel: NOTCH3, COL4A1, COL4A2, HTRA1, APP, GLA, TREX1 and LAMB1. LAMB1 is rated Green on PanelApp's adult leukodystrophy panel. Older panels may omit it.
- **Exome sequencing**, NCIT:C101295 (Whole Exome Sequencing), made the 2026 diagnosis "after extensive metabolic and genetic workup".
- **Interpretation:** laboratories should not dismiss last-exon or near-last-exon truncations as benign because they escape NMD. Escape is the disease-associated feature.
- **Usually not helpful:** karyotype, FISH, microarray, mitochondrial and repeat-expansion testing have no reported role in detecting this disorder.

### Differential diagnosis

| Condition | Distinguishing point |
|---|---|
| CADASIL, MONDO:0000914 (cerebral arteriopathy, autosomal dominant, with subcortical infarcts and leukoencephalopathy, type 1) | NOTCH3 variant; lacunes and microbleeds were mostly absent in LAMB1 disease |
| COL4A1/COL4A2 angiopathy | Collagen IV gene variant |
| LAMA2 leukodystrophy | Not associated with memory defects, per Morel |
| MONDO:0004975 (Alzheimer disease) | Similar amnestic profile; amyloid and tau markers were normal in LAMB1 patients |
| MONDO:0018868 (metachromatic leukodystrophy) | Enzyme assay |

**Asymptomatic relatives.** Targeted testing for the known family variant is technically possible. No LAMB1-specific guidance exists, and unknown penetrance limits prediction.

---

## 11. Outcome and prognosis

- **Survival:** no survival, life expectancy or mortality data exist. One carrier died at 67, after a transient ischemic attack at 57 and stroke at 61 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/474/gene/LAMB1/)). The cause of death was not available to me.
- **Function:** all six Morel patients stayed independent, at ages 38 to 74. The authors call the course "favorable" and suggest this may reassure patients.
- **Range of severity:** these two reports show that outcome may vary, from mild amnesia to stroke.
- **Complications:** stroke, depression with psychosis, and severe apathy have each been reported in single patients.
- **Prognostic factors:** none validated. Age is the only consistent correlate of white matter extent and memory impairment.

---

## 12. Treatment

**No disease-modifying treatment was found**, and no treatment outcomes have been reported in LAMB1 patients in the sources read. A ClinicalTrials.gov search for "LAMB1" returned only an unrelated liver cancer study ([search](https://clinicaltrials.gov/api/v2/studies?query.term=LAMB1&fields=NCTId,BriefTitle,OverallStatus&pageSize=50)).

**Guidance from related diseases (indirect evidence)**
- The EAN consensus set out "General principles applying to the management of all cSVDs" for monogenic forms. The abstract does not list LAMB1 disease ([Mancuso 2020, PMID 32196841](https://pubmed.ncbi.nlm.nih.gov/32196841/)). Its search excerpts mention stopping smoking.
- A conference summary of that work advises specialist follow-up and annual risk factor assessment, without necessarily an annual MRI ([ESO report](https://eso-stroke.org/eso-wso-2020-session-report-small-vessel-disease-svd/)).
- The American Heart Association statement on inherited small vessel disease notes "the lack of proven disease-modifying treatments" ([Meschia 2023, PMID 37602377](https://pubmed.ncbi.nlm.nih.gov/37602377/)).
- EAN advice against thrombolysis for small-vessel stroke is specific to CADASIL. It should not be assumed to apply to LAMB1 disease.

**Reasonable supportive options.** These are general clinical inference, not LAMB1 evidence:

| Intervention | NCIT term |
|---|---|
| Supportive care | NCIT:C15747 (Supportive Care) |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) |
| Physical therapy, if gait is affected | NCIT:C15302 (Physical Therapy) |
| Speech and language therapy | NCIT:C159273 (Speech Language Therapy) |
| Antidepressants, for depression | NCIT:C265 (Antidepressant Agent) |
| Blood pressure treatment, if hypertensive | NCIT:C270 (Antihypertensive Agent) |
| Antiplatelet therapy after ischemic stroke | NCIT:C1327 (Antiplatelet Agent) |

**Gene, cell and RNA therapies.** None found. If the gain-of-function hypothesis holds, lowering the mutant allele would be a more logical strategy than adding a normal gene copy. This is theoretical.

---

## 13. Prevention

- **Primary prevention:** none for the disease itself. Reproductive options depend on identifying the family variant. No LAMB1-specific guidance was found.
- **Secondary prevention:** early genetic diagnosis mainly avoids unnecessary and invasive tests, as both the 2021 and 2023 papers stress.
- **Tertiary prevention:** managing vascular risk factors is sensible by extension from other small vessel diseases, but unproven here.
- **Genetic counseling:** each child of a heterozygous carrier has a 50% chance of inheriting the variant, as expected for autosomal dominant inheritance. Counseling should state clearly that penetrance and severity cannot currently be predicted.
- **Not applicable:** immunization, newborn or population screening, public health measures, and preventive medication.

---

## 14. Other species and natural disease

- **Cattle, NCBITaxon:9913 (Bos taurus):** a Romagnola calf with hemifacial microsomia had "a private homozygous missense variant in LAMB1 affecting a conserved residue (p.Arg668Cys)".
  - Carrier prevalence was under 2% among 221 bulls ([Jacinto 2022, PMID 34796979](https://pubmed.ncbi.nlm.nih.gov/34796979/); OMIA:002479-9913).
  - This is a recessive craniofacial condition, not a counterpart of the human leukoencephalopathy.
- **Naturally occurring equivalent disease:** none found.
- **Orthologs:** mouse Lamb1 (MGI:96743), rat Lamb1 (RGD:1306311) and fly LanB1.
- **Transmission:** not applicable, as the disease is not infectious.

---

## 15. Model organisms

| Model | Design | Key findings | Relevance |
|---|---|---|---|
| Mouse *lamb1t*, NCBITaxon:10090 (Mus musculus) | Spontaneous p.Leu1730stop; removes the last 57 residues | Dominant, about 100% penetrant dystonia-like movements; homozygous embryonic lethal | Closest genetic match |
| Mouse Lamb1 knockout | Gene-trap null | Homozygotes lack basement membranes and die by about embryonic day 5.5 ([Miner 2004, PMID 15102706](https://gowiki.tamu.edu/wiki/index.php/PMID:15102706)); heterozygotes have no phenotype | Argues against haploinsufficiency |
| Fly LanB1, NCBITaxon:7227 (Drosophila melanogaster) | Knockdown and variant rescue | "knockdown of LanB1 in the BBB resulted in short life span and locomotor defects" | Suggests a glial role |
| HEK293T cells | Transfected human LAMB1 variants | Monomer in medium with late truncations only | Supports an altered-secretion mechanism |
| Patient fibroblasts | Endogenous expression | Truncated protein trapped in cytosol | Direct human evidence |

**The *lamb1t* mouse deserves attention.** Its stop codon has the same residue number as the human p.Leu1730Ter variant, and the authors argue it escapes NMD ([Liu 2015](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4749547/fullTextXML)). I drew this link by comparing the papers. I found no study that examined these mice for leukoencephalopathy or memory loss.

**Limitations**
- The mouse shows early-onset dystonia, which is not a reported human feature. Vascular, white matter and memory outcomes were not found in the text read.
- In flies, early and late truncations could not be told apart, and human LAMB1 did not rescue the mutants.
- Fly knockdown did not significantly change blood-brain barrier permeability, which weakens direct support for the leakage hypothesis.
- No knock-in mouse designed for this disease, patient-derived stem cell model or organoid was found.

---

## Key knowledge gaps

1. Penetrance, prevalence and natural history are unknown.
2. No neuropathology has been found that confirms a vascular origin.
3. The dominant mechanism is unproven, and the retained and secreted forms of the protein need reconciling.
4. The cause of the memory defect is unknown, given the absence of visible atrophy.
5. No treatment evidence exists.

**Curation priorities.** The full text of Aloui 2021 should be checked for individual variants, family counts and imaging. The review table in Palacino 2026 may offer better pooled phenotype frequencies than those given here.

---

## Principal references

| Citation | PMID | Evidence type |
|---|---|---|
| Aloui C et al. Ann Neurol 2021;90:962-975 | [34606115](https://pubmed.ncbi.nlm.nih.gov/34606115/) | Human genetic, patient cells |
| Morel H et al. Neurol Genet 2023;9:e200069 | [37063705](https://pubmed.ncbi.nlm.nih.gov/37063705/) | Human clinical |
| Cho BPH et al. J Am Heart Assoc 2024;13:e035771 | [39082428](https://pubmed.ncbi.nlm.nih.gov/39082428/) | Human genetic |
| Yasuda R et al. Hum Mol Genet 2025;34:990-999 | [40237576](https://pubmed.ncbi.nlm.nih.gov/40237576/) | Fly and in vitro |
| Zamora J, Faundes V. Neurogenetics 2025;26:87 | [41364132](https://pubmed.ncbi.nlm.nih.gov/41364132/) | Human case, review (recessive and dominant forms) |
| Palacino F et al. Neurol Sci 2026;47:425 | [41989639](https://pubmed.ncbi.nlm.nih.gov/41989639/) | Human case, review |
| Guyler SK et al. J Neurol 2026;273:478 | [42481886](https://pubmed.ncbi.nlm.nih.gov/42481886/) | Human genetic |
| Yasuda R et al. Neurol Genet 2020;6:e442 | [32548278](https://pubmed.ncbi.nlm.nih.gov/32548278/) | Human case (recessive) |
| Radmanesh F et al. Am J Hum Genet 2013;92:468-474 | [23472759](https://pubmed.ncbi.nlm.nih.gov/23472759/) | Human genetic (recessive) |
| Liu YB et al. eLife 2015;4:e11102 | [26705335](https://pubmed.ncbi.nlm.nih.gov/26705335/) | Mouse |
| Yang YC et al. Neuropsychopharmacology 2011;36:2571-2586 | [21849984](https://pubmed.ncbi.nlm.nih.gov/21849984/) | Rat |
| Mancuso M et al. Eur J Neurol 2020;27:909-927 | [32196841](https://pubmed.ncbi.nlm.nih.gov/32196841/) | Consensus guideline |
| Meschia JF et al. Stroke 2023;54:e452-e464 | [37602377](https://pubmed.ncbi.nlm.nih.gov/37602377/) | Scientific statement |

† Taken from an automated summary of the source rather than text read directly. Verify before curation.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 12 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42304470` (1 mention) - Roles and therapeutic prospects of the laminin family in disorders of the nervous system.
  - shared terms: disease

Weighed against this report's own most characteristic terms: `lamb1`, `patient`, `variant`, `found`, `disease`, `memory`, `morel`, `leukoencephalopathy`, `gene`, `cho`, `panelapp`, `matter`, `read`, `aloui`, `carrier`, `dominant`, `heterozygous`, `white`, `hippocampal`, `defect`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 51 |
| Terms named correctly | 51 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070722` (4 mentions), reported as "Disease Ontology"
- `OMIA:002479` (1 mention)
- `MGI:96743` (1 mention), reported as "Orthologs:** mouse Lamb1"
- `RGD:1306311` (1 mention)

63 of 68 terms resolved to a current term; the rest could not be looked up either way.