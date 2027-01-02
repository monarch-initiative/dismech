---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:26:03.832760'
end_time: '2026-12-23T16:34:42.599442'
duration_seconds: 518.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Li-Campeau Syndrome
  mondo_id: MONDO:0030963
  category: Mendelian
  causal_genes: UBR7
  omim_id: OMIM:619189
  synonyms: LICAS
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
  web_search_requests: 8
  num_turns: 27
  total_cost_usd: 1.743575255
  session_id: e7a79830-0526-4e79-8aed-5d2d1c7ffbb8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 258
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
citation_count: 53
reference_validation:
  total_references: 26
  verified: 25
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.038
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 25
  on_topic: 11
  unresolved_references:
  - DOI:10.1002/ajmg.a.70342
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 82
  labels_matching: 82
  not_configured: 2
  not_configured_terms:
  - OMIM:619189
  - MGI:1913872
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Li-Campeau Syndrome
- **MONDO ID:** MONDO:0030963 (if available)
- **Causal gene(s):** UBR7
- **OMIM:** OMIM:619189
- **Synonyms:** LICAS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Li-Campeau Syndrome** covering all of the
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

Shell access to the network needs an approval that nobody can give in this run, so I'll use web search and the page-fetch tool instead.

Source retrieval is finished, and I'm now writing the report from what I found.

# Li-Campeau Syndrome (LICAS): Disease Characteristics Report

**Causal gene:** *UBR7*, HGNC:20344 (UBR7). **MONDO:0030963 (Li-Campeau syndrome)**. **OMIM:** 619189.

**Scope and limits**
- The disease was researched by its MONDO and OMIM identifiers and its causal gene.
- The evidence base is very small: one seven-patient series, single-case reports and a few ClinVar submissions.
- For the index paper (Li et al. 2021, PMID 33340455), I read the abstract and part of the article text, on a [ResearchGate copy](https://www.researchgate.net/publication/347734472). Its Table 1 and supplement (seizure types, drugs, EEG, MRI, thyroid subtype) were not readable.
- For the later case reports (PMID 36757286, 37478672, 42897110), I had the abstracts, plus search-result excerpts for the last.
- The OMIM, Orphanet and gnomAD pages could not be read directly. OMIM text is cited through ClinVar or search excerpts.
- Pages were read through a fetch tool that returned extracts, so check quotations against the source before curating them.

---

## 1. Disease Information

**Overview.** LICAS is an ultrarare autosomal recessive neurodevelopmental disorder caused by biallelic *UBR7* variants.
- The index report described seven individuals with intellectual disability, epilepsy, ptosis, hypothyroidism and genital anomalies (PMID 33340455, [PubMed](https://pubmed.ncbi.nlm.nih.gov/33340455/), 2021).
- Cardiac anomalies, hypotonia, short stature and dysmorphic features also occur ([MedlinePlus](https://medlineplus.gov/genetics/condition/li-campeau-syndrome/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0030963 (Li-Campeau syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030963) |
| OMIM phenotype / gene | 619189 / 613816 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/UBR7) |
| GARD | 0027933 | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0030963) |
| MedGen / UMLS | 1788485 / C5543068 | Monarch |
| Orphanet | None found; the Orphadata query by OMIM number returned 404, and Mondo lists no Orphanet cross-reference | |
| ICD-10, ICD-11, MeSH | No disease-specific code found; none is cross-referenced in Mondo | |

**Synonym:** LICAS.

**Data origin.** The information comes from individual published patients and ClinVar submissions, aggregated by OMIM, HPO and Monarch. It does not come from EHR cohorts. All HPO annotations for the disease derive from one paper, PMID 33340455 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:619189)).

---

## 2. Etiology

**Causal factor.** The cause is genetic: germline biallelic *UBR7* variants, mostly predicted or shown to cause loss of function (PMID 33340455).

**Risk factors**
- **Genetic:** two pathogenic *UBR7* alleles.
- **Consanguinity:** several index families were consanguineous (ClinVar [997419](https://www.ncbi.nlm.nih.gov/clinvar/variation/997419/), [997420](https://www.ncbi.nlm.nih.gov/clinvar/variation/997420/)). So was the exon 7 deletion family ([4879178](https://www.ncbi.nlm.nih.gov/clinvar/variation/4879178/)).
- **Environmental:** none reported.

**Protective factors and gene–environment interactions.** None have been reported.

---

## 3. Phenotypes

Frequencies come from the seven-patient index series (PMID 33340455), using the [HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:619189) unless noted.

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 7/7 | Absent early in one later patient (PMID 42897110) |
| Intellectual disability | HP:0001249 (Intellectual disability) | 7/7 | Mild in one ClinVar-reported family ([1294425](https://www.ncbi.nlm.nih.gov/clinvar/variation/1294425/)) |
| Seizures | HP:0001250 (Seizure) | 6/7 | One death from SUDEP |
| Hypotonia | HP:0001252 (Hypotonia) | 6/7 | |
| Ptosis | HP:0000508 (Ptosis) | 5/7 in HPO; 6/7 in article text | **Unresolved conflict** |
| Short stature | HP:0004322 (Short stature) | 5/7 | Height below the 3rd centile |
| Hypothyroidism | HP:0000821 (Hypothyroidism) | 4/7 | Congenital in one later patient (PMID 42897110) |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 5/6 males | |
| Micropenis | HP:0000054 (Micropenis) | 1/6 males | Article wording is "small penis" |
| Hypertelorism | HP:0000316 (Hypertelorism) | 4/7 | |
| Prominent forehead | HP:0011220 (Prominent forehead) | 3/7 | |
| Downslanted palpebral fissures | HP:0000494 (Downslanted palpebral fissures) | 3/7 | |
| Low-set ears | HP:0000369 (Low-set ears) | 3/7 | |
| Long philtrum | HP:0000343 (Long philtrum) | 2/7 | |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 2/7 | Congenital |
| Patent ductus arteriosus | HP:0001643 (Patent ductus arteriosus) | 2/7 | One needed surgery; one closed spontaneously |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 1/7 | |
| Patent foramen ovale | HP:0001655 (Patent foramen ovale) | 1/7 | Closed spontaneously |
| Telecanthus | HP:0000506 (Telecanthus) | 1/7 | |
| Epicanthus | HP:0000286 (Epicanthus) | 1/7 | Article text only |
| Thick eyebrow | HP:0000574 (Thick eyebrow) | 1/7 | |
| Hypertrichosis | HP:0000998 (Hypertrichosis) | 1/7 | |
| Single transverse palmar crease | HP:0000954 (Single transverse palmar crease) | 1/7 | Unilateral |
| Patellar hypoplasia | HP:0003065 (Patellar hypoplasia) | 1/7 | |
| Gastrointestinal dysmotility | HP:0002579 (Gastrointestinal dysmotility) | 1/7 | |
| Sudden unexpected death in epilepsy | HP:0033258 (Sudden unexpected death in epilepsy) | 1/7 | At 2 years |

**Features from later reports (single patients)**
- **18-year-old woman (PMID 42897110, 2026):**
  - HP:0000733 (Motor stereotypy), HP:0007018 (Attention deficit hyperactivity disorder), HP:0001433 (Hepatosplenomegaly), HP:0001800 (Hypoplastic toenails) and HP:0000851 (Congenital hypothyroidism).
  - She "achieved age-appropriate early motor and language milestones."
  - A search excerpt of the [article](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.70342) says she had no clinical seizures or cardiac involvement.
- **ClinVar patient with p.Gln56Ter ([1339353](https://www.ncbi.nlm.nih.gov/clinvar/variation/1339353/)):**
  - Neurological: HP:0000252 (Microcephaly), HP:0010819 (Atonic seizure), HP:0002353 (EEG abnormality), HP:0001272 (Cerebellar atrophy), HP:0002350 (Cerebellar cyst) and HP:0002119 (Ventriculomegaly).
  - Other: HP:0001508 (Failure to thrive), HP:0000490 (Deeply set eye), HP:0000348 (High forehead) and HP:0001028 (Hemangioma).
  - This patient's zygosity was not stated.
- **Index individual 3, per a separate ClinVar submission ([997417](https://www.ncbi.nlm.nih.gov/clinvar/variation/997417/)):** HP:0000486 (Strabismus) and HP:0002033 (Poor suck).

**Brain imaging.** Search excerpts of [OMIM 619189](https://omim.org/entry/619189) say brain anomalies such as cortical atrophy may occur, HP:0002120 (Cerebral cortical atrophy). I could not obtain a frequency.

**Onset, severity and progression**
- HPO lists HP:0003577 (Congenital onset).
- Severity varies. PMID 42897110 describes its patient as having the mildest early developmental course so far.
- No systematic data on progression were found.

**Quality of life.** No EQ-5D, SF-36 or similar study was found. Intellectual disability and epilepsy are likely the main burdens, but this is inference.

---

## 4. Genetic/Molecular Information

**Gene.** *UBR7* is at 14q32.12 and was formerly *C14orf130*. NCBI Gene is 55148 and the MANE transcript is NM_175748.4 ([HGNC](https://rest.genenames.org/fetch/symbol/UBR7)). The protein has 425 residues, with a UBR-type zinc finger (44–116) and an atypical PHD finger (132–188) ([UniProt Q8N806](https://rest.uniprot.org/uniprotkb/Q8N806.json)).

**Reported variants (all germline)**

| Variant (NM_175748.4) | Type | Context | ClinVar class | Source |
|---|---|---|---|---|
| c.37G>T (p.Glu13*) | Nonsense | P1, compound heterozygous; protein lost in lymphoblastoid cells | Pathogenic | [997415](https://www.ncbi.nlm.nih.gov/clinvar/variation/997415/) |
| c.564_565dup (p.Cys189Phefs*14) | Frameshift | P1, second allele | Pathogenic | [997416](https://www.ncbi.nlm.nih.gov/clinvar/variation/997416/) |
| c.914G>C (p.Trp305Ser) | Missense | P2, homozygous | Not in the ClinVar set retrieved; UniProt: uncertain significance | PMID 33340455; UniProt |
| c.496-2A>G | Splice acceptor | P3; exon 6 skipping; protein lost in fibroblasts | Pathogenic | [997417](https://www.ncbi.nlm.nih.gov/clinvar/variation/997417/) |
| Exon 1–10 deletion (also covers *GON7*) | Structural | P3, second allele | Pathogenic | [997418](https://www.ncbi.nlm.nih.gov/clinvar/variation/997418/) |
| c.618del (p.Glu207Argfs*12) | Frameshift | P4 and P5, homozygous; protein absent in P5 fibroblasts | Conflicting | [997419](https://www.ncbi.nlm.nih.gov/clinvar/variation/997419/) |
| c.1186-1G>C | Splice acceptor | P6 and P7 (siblings), homozygous; no functional study | Pathogenic | [997420](https://www.ncbi.nlm.nih.gov/clinvar/variation/997420/) |
| c.1185+1G>C | Splice donor | Turkish boy, homozygous | Reported as pathogenic by authors | PMID 36757286 |
| c.35_54dup (p.Ser19Argfs*42) | Frameshift | Compound heterozygous with p.Leu288Pro | Pathogenic | PMID 37478672; [1294425](https://www.ncbi.nlm.nih.gov/clinvar/variation/1294425/) |
| c.863T>C (p.Leu288Pro) | Missense | As above | Not in the ClinVar set retrieved | PMID 37478672 |
| Exon 7 deletion | Structural | Turkish woman, homozygous | Pathogenic | PMID 42897110; [4879178](https://www.ncbi.nlm.nih.gov/clinvar/variation/4879178/) |
| c.166C>T (p.Gln56*) | Nonsense | One patient | Likely pathogenic | [1339353](https://www.ncbi.nlm.nih.gov/clinvar/variation/1339353/) |
| c.227T>G (p.Leu76*) and c.1207C>T (p.Gln403*) | Nonsense | Chinese girl, compound heterozygous | Likely pathogenic (both) | [3066045](https://www.ncbi.nlm.nih.gov/clinvar/variation/3066045/), [3066044](https://www.ncbi.nlm.nih.gov/clinvar/variation/3066044/) |

**Curation cautions**
- The ResearchGate copy garbles both splice variants. The nomenclature above follows ClinVar.
- The p.Gln403* submitter comment ends by calling the variant a VUS, which contradicts its listed classification.
- The exon 7 deletion in ClinVar (Turkish female, age 10–19, homozygous) and in PMID 42897110 are probably the same patient. This match is my inference.
- The c.35_54dup ClinVar entry covers two patients in one Chinese family. It may overlap with the iPSC donor in PMID 37478672.

**ClinVar totals.** Eleven records are linked to LICAS: 6 pathogenic, 3 likely pathogenic, 1 uncertain and 1 conflicting ([ClinVar search](https://www.ncbi.nlm.nih.gov/clinvar/?term=%22Li-Campeau+syndrome%22%5Bdis%5D)).

**Population frequency.** Loss-of-function *UBR7* variants are very rare in gnomAD and were never seen homozygous (PMID 33340455). The p.Cys189 frameshift was found in 1 of 209,572 alleles (ClinVar 997415). Constraint scores were not retrieved.

**Functional consequence.** The main mechanism is loss of function. For cell lines from P1, P3 and P5, the authors report nonsense-mediated decay and no detectable protein (PMID 33340455). Neither missense variant has confirmed functional data in the material I read.

**Modifier genes.** None are established. P3's deletion also removes one copy of *GON7*; any contribution from that is unknown.

**Epigenetic information.** No patient methylation or histone profiling was found. UBR7's chromatin roles are covered in section 6.

**Chromosomal abnormalities.** There is no recurrent large rearrangement. Exon-level and multi-exon *UBR7* deletions do occur.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause has been reported. LICAS is a Mendelian disorder, so these categories are not applicable on current evidence.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic *UBR7* variants** lead to nonsense-mediated decay, exon skipping or exon loss. *Decay, exon 6 skipping and protein loss were demonstrated in patient cells* (PMID 33340455).
2. **Transcript loss** results in absent UBR7 protein. *Demonstrated in P1, P3 and P5; inferred for the other truncating variants.*
3. **UBR7 loss** then branches into candidate pathways. *Each was shown in non-patient systems; none is proven to cause LICAS.*
   - **3a. Notch branch:** loss alters Notch-receptor signaling output. *Shown genetically in* C. elegans (PMID 33340455).
   - **3b. H2B branch:** loss reduces H2BK120 monoubiquitination, which leads to altered gene expression. *Shown in human breast epithelial cells* (PMID 30923315).
   - **3c. H3 branch:** loss leads to accumulation of NASP-bound post-nucleosomal H3 and reduced chromatin H3K4me3. *Shown in cells* (PMID 34786730).
   - **3d. Proteostasis branch:** loss changes the turnover of specific substrates. *Shown in reporter and cancer systems.*
4. **Altered signaling and chromatin regulation** lead to disturbed development of brain, thyroid, heart, eyelid and genital tissues. *Inferred.*
5. **Disturbed organ development** results in intellectual disability, seizures, hypothyroidism, ptosis, cardiac defects and cryptorchidism. *The gene–phenotype association is demonstrated; the intermediate steps are not.*
6. **Epilepsy** can lead to SUDEP. *Observed in one patient.*

### Notch signaling

GO:0007219 (Notch signaling pathway); GO:0045746 (negative regulation of Notch signaling pathway)

- Worm *ubr-7* encodes a nuclear protein. It is expressed in neurons and in the distal tip cell, CL:0000661 (distal tip cell (sensu Nematoda)), which signals through Notch (PMID 33340455).
- *ubr-5* and *ubr-7* mutants "revealed genetic interactions with the Notch receptor gene glp-1 that influenced development and embryo formation" (PMID 33340455).
- Extracted article text suggests losing both genes partly improved the *glp-1* defect. I could not confirm this against a clean copy.
- That direction fits earlier work: "loss of ubr-5 function suppresses defects caused by reduced signaling via GLP-1 or LIN-12" (PMID 27185398). On this reading, UBR proteins normally restrain Notch.
- In human T-cell leukemia, *UBR7* is itself a NOTCH1 target gene (PMID 33571115).

### Chromatin regulation

GO:0006325 (chromatin organization); GO:0141054 (histone H2B ubiquitin ligase activity); GO:0140713 (histone chaperone activity)

- The PHD finger acts as an H2BK120 ubiquitin ligase (PMID 30923315).
- It dimerizes and "is essential for its association with E2 UbcH6" (PMID 34739193).
- UBR7 also acts as a chaperone for post-nucleosomal H3: "In the absence of UBR7, the pool of NASP-bound post-nucleosomal histones accumulate" (PMID 34786730).
- UBR7 loss reduces H3K27me3 and activates extracellular matrix genes in breast cancer cells (PMID 38923455).
- The index authors suggest histone regulation deserves study because of clinical overlap with KAT6B disorders (PMID 33340455). This is a hypothesis.

### Ubiquitin ligase and N-degron role

GO:0061630 (ubiquitin protein ligase activity); GO:0016567 (protein ubiquitination); GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process)

- **The evidence conflicts with common summaries.** UniProt and MedlinePlus place UBR7 in the N-end rule pathway, and UniProt's evidence is by homology. Direct binding assays found that "UBR3, UBR6, and UBR7 do not" bind N-degrons (PMID 19008229).
- In HEK293T cells, UBR7 appeared to *negatively* regulate degradation of an N-end rule reporter. Knockdown did not change endogenous RGS4 (PMID 33340455).
- Describing LICAS simply as failed N-degron degradation is therefore not well supported.

### Other pathways (mostly cancer models; relevance to LICAS unknown)

| Finding | System | PMID |
|---|---|---|
| UBR7 loss activates Wnt/β-catenin signaling, GO:0016055 (Wnt signaling pathway) | Breast cells ([full text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6438984/)) | 30923315 |
| UBR7 promotes Wnt1 ubiquitination and neuronal apoptosis after injury | Rat spinal cord, neuronal cells | 38382692 |
| "Loss of UBR7 leads to nucleotide biosynthesis defects" | T-cell leukemia | 33571115 |
| UBR7 loss raises glycolysis through Keap1/Nrf2/Bach1/HK2 | Liver cancer | 36419136 |
| UBR7 depletion stabilizes PRMT5 and increases glycolysis | Pancreatic cancer | 39424627 |
| UBR7 silencing increases interferon-β signaling | Hepatitis B–infected liver cancer cells | 38938101 |

**Immune involvement.** No immunodeficiency or autoimmunity has been described in patients.

**Molecular profiling.** No patient transcriptomic, proteomic, metabolomic, single-cell or spatial data were found. DepMap-derived data list *UBR7* as non-essential (0 of 1,208 cell lines dependent; [Affinage](https://affinage.wi.mit.edu/api/gene/UBR7)).

**Likely cell types (inferred from phenotype).** CL:0000540 (neuron), CL:0011020 (neural progenitor cell) and CL:0002258 (thyroid follicular cell).

---

## 7. Anatomical Structures Affected

| Level | Structure | Basis |
|---|---|---|
| Nervous system (primary) | UBERON:0000955 (brain); possibly UBERON:0000956 (cerebral cortex) and UBERON:0002037 (cerebellum) | Delay, seizures; imaging in few patients |
| Endocrine | UBERON:0002046 (thyroid gland) | Hypothyroidism |
| Eye | UBERON:0001712 (upper eyelid) | Ptosis |
| Heart | UBERON:0000948 (heart), UBERON:0002094 (interventricular septum), UBERON:0002085 (interatrial septum), UBERON:0005440 (ductus arteriosus) | Septal and ductal defects |
| Genital | UBERON:0000473 (testis), UBERON:0000989 (penis) | Cryptorchidism, small penis |
| Skeletal (rare) | UBERON:0002446 (patella) | One patient |

- **Subcellular:** GO:0005654 (nucleoplasm) is the main location ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000012963-UBR7)). In sperm, UBR7 is found in the acrosome, GO:0001669 (acrosomal vesicle) (PMID 24664117).
- **Expression:** RNA has low tissue specificity, with single-cell enrichment in spermatocytes and spermatids (Human Protein Atlas).
- **Lateralization:** bilateral cryptorchidism was coded in one ClinVar patient (1339353). The laterality of ptosis was not available.

---

## 8. Temporal Development

- **Onset:** congenital, with developmental delay becoming evident in early childhood. Congenital hypothyroidism is documented in one patient (PMID 42897110). Seizure onset ages were not retrievable.
- **Course:** chronic and lifelong. No staging system, regression pattern or remission has been described.
- **Age range:** the index patients were 2–10 years old (PMID 33340455). The oldest patient found was 18 (PMID 42897110), so adult natural history is essentially unknown.
- **Critical period:** newborn and infant thyroid replacement is time-sensitive. This comes from general congenital hypothyroidism guidance (PMID 33272083), not LICAS data.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** unknown. A 2026 abstract states that "only nine patients from eight unrelated families have been reported" with detailed phenotypes, before adding its own patient (PMID 42897110). ClinVar appears to hold a few additional unpublished patients.
- **Carrier frequency:** no estimate was found.
- **Penetrance:** no unaffected biallelic individual was found, but numbers are too small to claim complete penetrance.
- **Expressivity:** variable, including in development, seizures and cardiac involvement.
- **Anticipation and germline mosaicism:** none reported.
- **Founder effect:** not established. c.618del was homozygous in two unrelated Saudi boys (ClinVar 997419), which raises the possibility of a shared ancestral allele. This is my inference.
- **Populations:** reported families include Saudi, Turkish and Chinese patients (ClinVar 997419, 4879178, 3066044; PMID 36757286). This likely reflects ascertainment.
- **Sex ratio:** six of seven index patients were male. Females are also affected, and an autosomal recessive disorder is not expected to show sex bias.

---

## 10. Diagnostics

**Genetic testing (definitive)**
- **Exome or genome sequencing** is the most suitable first approach. NCIT:C101295 (Whole Exome Sequencing); NCIT:C101294 (Whole Genome Sequencing).
  - ACMG guidance: "We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID" (PMID 34211152, 2021).
- **Copy-number analysis is important.** Two families had exon-level or multi-exon deletions. The exon 7 deletion was found by exome read depth and confirmed by PCR (ClinVar 4879178). Consider this especially when only one variant is found.
- **Panels:** *UBR7* is rated Green, as biallelic, on four [Genomics England panels](https://nhsgms-panelapp.genomicsengland.co.uk/entities/UBR7): intellectual disability, early onset or syndromic epilepsy, fetal anomalies and DDG2P.
- **RNA or protein studies** can help classify splice and missense variants. Patient cells have been used this way (PMID 33340455).
- **Karyotype, FISH, mitochondrial and repeat-expansion testing** have no specific role. Microarray may miss single-exon deletions.

**Clinical evaluation (my suggestion, based on reported features)**
- Thyroid function tests
- EEG and brain MRI
- Echocardiography
- Eye and eyelid assessment
- Genital examination
- Growth and developmental assessment

**Biomarkers and formal criteria.** No blood biomarker, omics signature or consensus diagnostic criteria exist.

**Differential diagnosis**

| Condition | Gene | Distinguishing points |
|---|---|---|
| MONDO:0009479 (Johanson-Blizzard syndrome) | *UBR1* | Exocrine pancreatic insufficiency and nasal alar hypoplasia, both lacking in LICAS; epilepsy favors LICAS (PMID 33340455, 16311597) |
| MONDO:0011640 (genitopatellar syndrome) | *KAT6B* | Overlapping patellar and genital findings; P1 was first suspected of a KAT6B disorder but tested negative (PMID 33340455, 23236640) |
| MONDO:0011365 (blepharophimosis - intellectual disability syndrome, SBBYS type) | *KAT6B* | Another KAT6B disorder that overlaps clinically (PMID 23236640, 33340455) |
| *UBR5*-related disorder | *UBR5* | De novo heterozygous loss of function, with autism and intellectual disability (PMID 41318701) |

**Screening.** There is no newborn screening for LICAS itself. Newborn thyroid screening could detect the hypothyroidism but not the syndrome. Testing at-risk siblings is possible once the family variants are known.

---

## 11. Outcome/Prognosis

- **Mortality:** one of seven index patients died, at 2 years, from SUDEP (PMID 33340455). No survival rate or life expectancy can be derived from this.
- **Context:** general pediatric SUDEP risk is 0.22 per 1,000 patient-years, and generalized tonic-clonic seizures are the major risk factor (PMID 28438841, 2017). Whether LICAS carries higher risk is unknown.
- **Disability:** intellectual disability is a consistent finding. Its extent varies.
- **Complications:** seizures, untreated hypothyroidism, cardiac defects needing repair and possible feeding problems.
- **Recovery:** some cardiac lesions closed spontaneously (PMID 33340455). No recovery of the neurodevelopmental disorder has been reported.
- **Prognostic factors:** none validated. There are too few patients for genotype–phenotype correlation; the mildest early course occurred with a homozygous exon 7 deletion (PMID 42897110).
- **Quality of life measures:** not available.

---

## 12. Treatment

**There is no disease-modifying treatment and no LICAS-specific guideline.** Most rows below extrapolate from general care of each feature.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Levothyroxine, CHEBI:18332 (L-thyroxine), for hypothyroidism | NCIT:C62080 (Levothyroxine); NCIT:C15599 (Hormone Replacement Therapy) | General guideline recommends "the immediate start of correctly dosed levothyroxine treatment" (PMID 33272083, 2021) |
| Antiseizure medication | NCIT:C264 (Anticonvulsant Agent) | Standard care; no LICAS drug-response data retrieved. Seizure freedom is associated with lower SUDEP risk (PMID 28438841) |
| Cardiac surgery when indicated | NCIT:C15329 (Surgical Procedure) | One patient had ductus arteriosus surgery (PMID 33340455) |
| Orchiopexy for cryptorchidism | NCIT:C111066 (Orchiopexy) | Suggested; no LICAS outcome data |
| Ptosis assessment, surgery if vision is affected | NCIT:C15329 (Surgical Procedure) | Suggested; no LICAS outcome data |
| Physical, occupational and speech therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) | Supportive; no LICAS trials |
| Educational support | NCIT:C159269 (Special Education) | Supportive |
| General supportive care | NCIT:C15747 (Supportive Care) | Supportive |

- **Experimental therapy:** ClinicalTrials.gov returned no studies for "Li-Campeau" or "UBR7" ([search](https://clinicaltrials.gov/search?cond=Li-Campeau)).
- **Gene, cell and RNA therapies:** none found.
- **Pharmacogenomics:** none reported.
- **Compounds acting on UBR7:** manumycin polyketides bind UBR7 at C374 in breast cancer cells (PMID 32572277). They are research tools and not a treatment for UBR7 deficiency.

---

## 13. Prevention

- **Primary:** no lifestyle, vaccine or environmental prevention applies.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Carrier parents have a 25% recurrence risk per pregnancy, as in any autosomal recessive disorder.
- **Reproductive options:** carrier testing of relatives, prenatal testing and preimplantation testing are feasible in principle once both variants are known. No published LICAS experience was found.
- **Secondary:** early diagnosis allows prompt thyroid, cardiac and epilepsy assessment.
- **Tertiary:** seizure control, SUDEP counseling and thyroid monitoring.

---

## 14. Other Species / Natural Disease

No naturally occurring animal equivalent was found. OMIA was not searched directly. LICAS is not transmissible, so zoonotic questions do not apply.

**Orthologs** ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/?term=UBR7%5Bgene%5D))

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | *UBR7* | 55148 |
| NCBITaxon:10090 (Mus musculus) | *Ubr7* | 66622 |
| NCBITaxon:10116 (Rattus norvegicus) | *Ubr7* | 314399 |
| NCBITaxon:7955 (Danio rerio) | *ubr7* | 322815 |
| NCBITaxon:7227 (Drosophila melanogaster) | *CG15141* | 35044 |
| NCBITaxon:6239 (Caenorhabditis elegans) | *ubr-7* | ID not retrieved |

**Conservation.** H2B ubiquitination by UBR7 extends to plants. Rice OsUBR7 modifies H2B at K148, and its knockout causes a semi-dwarf phenotype (PMID 35836378).

---

## 15. Model Organisms

| Model | Findings | Match to LICAS |
|---|---|---|
| **Mouse**, *Ubr7*<em1(IMPC)Tcp>, homozygous, C57BL/6NCrl | Increased startle reflex, increased heart rate, short tibia, abnormal retina morphology and vasculature, decreased hemoglobin content and albumin, altered leukocyte count, improved glucose tolerance ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1913872)) | Partial at most. The short tibia may parallel short stature. IMPC did not flag the nervous system, craniofacial, growth or mortality categories |
| ***C. elegans*** *ubr-7(gk3772)*, with *ubr-5(om2)* and *glp-1(ar202)* | Interaction with Notch in development and embryogenesis; no obvious cilia, chemotaxis or osmotic-avoidance defects (PMID 33340455) | Informative for mechanism only |
| **Patient iPSC line SIPDi001-A**, p.Ser19Argfs*42 / p.Leu288Pro, from a 7-year-old boy | Pluripotent, normal karyotype, trilineage potential (PMID 37478672) | Human genotype; no neuronal phenotype reported in the abstract |
| **Patient fibroblasts and lymphoblastoid cells** | UBR7 protein loss (PMID 33340455) | Confirms loss of function |

**Limitations**
- No published *Ubr7* mouse was found that tests seizures, cognition or thyroid function in the context of LICAS.
- The IMPC mice survived to phenotyping as homozygotes, so UBR7 is not strictly required for viability on that background.

**Resources:** MGI ([MGI:1913872](https://www.informatics.jax.org/marker/MGI:1913872)) and IMPC.

---

## Key gaps and conflicts for curators

1. **Ptosis frequency** differs: 5/7 in HPO and 6/7 in the article text.
2. **Case counts** differ between sources because reports with and without detailed phenotypes are counted differently.
3. **N-degron function** is annotated in databases but not supported by direct binding data (PMID 19008229).
4. **The link from UBR7 loss to organ phenotypes** is unproven. Notch and histone mechanisms remain hypotheses.
5. **p.Trp305Ser and p.Leu288Pro** need functional evidence.
6. **Index paper Table 1 and supplement** should be checked for seizure, EEG, MRI and thyroid details before curating those fields.

---

## Main references

| PMID | Citation | Evidence type |
|---|---|---|
| [33340455](https://pubmed.ncbi.nlm.nih.gov/33340455/) | Li C et al., *Am J Hum Genet* 2021;108:134–147 | Human clinical, patient cells, *C. elegans* |
| [36757286](https://pubmed.ncbi.nlm.nih.gov/36757286/) | Edizadeh M et al., *Am J Med Genet A* 2023;191:1465–1469 | Human case |
| [37478672](https://pubmed.ncbi.nlm.nih.gov/37478672/) | Li B et al., *Stem Cell Res* 2023;71:103165 | Patient iPSC line |
| [42897110](https://pubmed.ncbi.nlm.nih.gov/42897110/) | Duzenli T et al., *Am J Med Genet A*, online October 2026 | Human case |
| [30923315](https://pubmed.ncbi.nlm.nih.gov/30923315/) | Adhikary S et al., *Nat Commun* 2019;10:1398 | Cells, mouse tumor models |
| [34739193](https://pubmed.ncbi.nlm.nih.gov/34739193/) | Dasgupta A et al., *FEBS J* 2022;289:1842–1857 | In vitro |
| [34786730](https://pubmed.ncbi.nlm.nih.gov/34786730/) | Hogan AK et al., *EMBO J* 2021;40:e108307 | Cells |
| [38923455](https://pubmed.ncbi.nlm.nih.gov/38923455/) | Adhikari S et al., *Cell Rep* 2024;43:114394 | Cells, mouse |
| [33571115](https://pubmed.ncbi.nlm.nih.gov/33571115/) | Srivastava S et al., *Sci Adv* 2021;7:eabc9781 | Leukemia models |
| [36419136](https://pubmed.ncbi.nlm.nih.gov/36419136/) | Zhao L et al., *J Exp Clin Cancer Res* 2022;41:330 | Cells, mouse |
| [38938101](https://pubmed.ncbi.nlm.nih.gov/38938101/) | Singh V et al., *ACS Infect Dis* 2024;10:3775–3796 | Cells, patient samples |
| [39424627](https://pubmed.ncbi.nlm.nih.gov/39424627/) | Feng M et al., *Cell Death Dis* 2024;15:758 | Cells, patient-derived xenograft |
| [38382692](https://pubmed.ncbi.nlm.nih.gov/38382692/) | Liu S et al., *Neuroscience* 2024;543:13–27 | Rat, cells |
| [32572277](https://pubmed.ncbi.nlm.nih.gov/32572277/) | Isobe Y et al., *Nat Chem Biol* 2020;16:1189–1198 | Cells |
| [19008229](https://pubmed.ncbi.nlm.nih.gov/19008229/) | Tasaki T et al., *J Biol Chem* 2009;284:1884–1895 | In vitro |
| [24664117](https://pubmed.ncbi.nlm.nih.gov/24664117/) | Zimmerman SW et al., *Cell Tissue Res* 2014;356:261–278 | Mammalian sperm |
| [27185398](https://pubmed.ncbi.nlm.nih.gov/27185398/) | UBR-5 and Notch-type signaling, *G3* 2016;6:2125–2134 | *C. elegans* |
| [35836378](https://pubmed.ncbi.nlm.nih.gov/35836378/) | Zheng Y et al., *Plant Commun* 2022;3:100412 | Rice |
| [41318701](https://pubmed.ncbi.nlm.nih.gov/41318701/) | Reuter MS et al., *npj Genom Med* 2025;11:1 | Human case series (*UBR5*) |
| [16311597](https://pubmed.ncbi.nlm.nih.gov/16311597/) | Zenker M et al., *Nat Genet* 2005;37:1345–1350 | Human genetics (*UBR1*) |
| [23236640](https://pubmed.ncbi.nlm.nih.gov/23236640/) | Lemire G et al., KAT6B Disorders, *GeneReviews* | Review |
| [34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/) | ACMG exome/genome guideline, *Genet Med* 2021;23:2029–2037 | Guideline |
| [33272083](https://pubmed.ncbi.nlm.nih.gov/33272083/) | Congenital hypothyroidism consensus, *Thyroid* 2021;31:387–419 | Guideline |
| [28438841](https://pubmed.ncbi.nlm.nih.gov/28438841/) | SUDEP practice guideline, *Neurology* 2017;88:1674–1680 | Guideline |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.70342` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 82 |
| Terms named correctly | 82 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619189` (3 mentions)
- `MGI:1913872` (5 mentions)

97 of 100 terms resolved to a current term; the rest could not be looked up either way.