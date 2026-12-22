---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:18:42.619923'
end_time: '2026-12-22T04:25:44.168266'
duration_seconds: 421.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Catifa Syndrome
  mondo_id: MONDO:0032901
  category: Mendelian
  causal_genes: RIC1
  omim_id: OMIM:618761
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
  num_turns: 24
  total_cost_usd: 1.8452396050000002
  session_id: 1c58f3b8-c6c8-4acf-9737-be4fc48046f2
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  tool_calls: 169
  retrieval_calls: 163
  assistant_text_blocks: 3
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
citation_count: 27
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:31932796
  relevance_assessed: 11
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  not_configured: 1
  not_configured_terms:
  - MGI:1924893
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Catifa Syndrome
- **MONDO ID:** MONDO:0032901 (if available)
- **Causal gene(s):** RIC1
- **OMIM:** OMIM:618761
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Catifa Syndrome** covering all of the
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

Splitting into simple literal commands.

Shell network access isn't approved, so I'll read pages through the web-fetch stand-in, running in the foreground.

# CATIFA syndrome (MONDO:0032901; OMIM 618761): disease characteristics report

**Scope.** This report covers the autosomal recessive syndrome caused by biallelic variants in **RIC1** (formerly KIAA1432; HGNC:17686 (RIC1)) at 9p24.1. "CATIFA" is an acronym for the clinical features, not a gene name.

**Evidence base**
- Nearly all human data come from two overlapping papers: Patel et al. 2017 (PMID:27878435) and Unlu et al. 2020 (PMID:31932796).
- Both describe the same homozygous founder variant in the same two consanguineous families. I found no later published patient series.
- Frequencies below rest on 8 children and should be read as provisional.

**Access limits**
- Unlu 2020 was read as the accepted author manuscript ([eScholarship PDF](https://escholarship.org/content/qt7125t3zg/qt7125t3zg.pdf?v=lg)). Its Supplementary Table 5, the full clinical table, was not available. Quotes marked "manuscript" may differ slightly from the PubMed version.
- OMIM, Orphanet, MalaCards and ZFIN blocked direct retrieval. OMIM content comes only from search excerpts and OMIM's ClinVar submission.
- gnomAD was not queried directly.

---

## 1. Disease information

**Overview.** CATIFA syndrome is a congenital, multisystem neurodevelopmental and craniofacial disorder. RIC1 is one half of the RIC1–RGP1 complex, which activates the small GTPase RAB6A. Its loss blocks procollagen export from the trans-Golgi network (PMID:31932796). The authors wrote: "We named this novel Mendelian syndrome CATIFA (Cleft lip, cAtaract, Tooth abnormality, Intellectual disability, Facial dysmorphism, ADHD)" (PMID:31932796, manuscript abstract).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0032901 (Catifa syndrome); parent MONDO:0003847 (hereditary disease) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032901) |
| OMIM | 618761 (phenotype); 610354 (gene) | [HGNC](https://rest.genenames.org/fetch/symbol/RIC1) |
| MedGen / UMLS | 1684686 / C5231492 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1684686) |
| Orphanet | Not retrieved (site blocked); Monarch lists no Orphanet cross-reference | – |
| ICD-10 / ICD-11 / MeSH | No specific code found; Monarch lists none | – |

**Synonyms**
- CATIFA
- "Cleft lip, cataract, tooth abnormality, impaired intellectual development, facial dysmorphism, and attention-deficit hyperactivity disorder" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1684686))
- Monarch records only "CATIFA", as a related synonym.

**Source of information.** The clinical data come from individually examined research families. Biobank data (electronic health records in BioVU, plus UK Biobank) were used to guide re-examination of the patients (PMID:31932796). Database entries are aggregated from these papers.

---

## 2. Etiology

**Cause.** Germline biallelic RIC1 variants. The reported variant "fully segregated with the phenotype in each of the two families in a strictly autosomal recessive fashion" (PMID:31932796, manuscript).

**Genetic risk factors**
- Homozygosity for RIC1 p.Arg1265Pro is the only well-supported cause.
- Parental consanguinity is the main family-level risk factor. Both families were consanguineous (PMID:31932796).
- No modifier genes have been reported.

**Related common-variant and copy-number findings (not CATIFA itself)**
- *Predicted expression.* Genetically predicted reduced RIC1 expression was tested in about 10,000 BioVU participants of European ancestry. It was nominally associated with skeletal, dental, respiratory, eye and ADHD traits (PMID:31932796).
- *Asthma.* The asthma association was significant in UK Biobank after correction (p = 7×10⁻⁹) (PMID:31932796).
- *Clefting.* A copy-number study of 869 Philippine and 233 European-ancestry cleft cases stated "we identify COBLL1, RIC1, and ARHGEF38 as clefting genes" (PMID:36493769).

**Environmental risk, protective factors and gene–environment interaction.** None found in the retrieved literature.

---

## 3. Phenotypes

**Cohort.** Eight affected children in two extended consanguineous families (PMID:31932796). OMIM gives their ages as 4 to 15 years ([OMIM 618761](https://www.omim.org/entry/618761), search excerpt). My reading of the small Figure 2g heat map is six males and two females. That should be checked against Supplementary Table 5.

**Reading the table.** "HPO count" is the curated annotation retrieved from [Monarch](https://api.monarchinitiative.org/v3/api/association/all?subject=MONDO:0032901&limit=100). "Paper" is the text or figures of PMID:31932796. Conflicts are shown, not resolved.

| Phenotype | HPO count | Paper | Notes |
|---|---|---|---|
| HP:0001249 (Intellectual disability) | 8/8 | 8/8 in figure | Mild to severe |
| HP:0001263 (Global developmental delay) | 10/10 | Reported for the cohort | 10/10 probably double-counts patients (see below) |
| HP:0001288 (Gait disturbance) | 8/8 | "clumsy, hypotonic gait (8/8)" | Neuromotor sign |
| HP:0007018 (Attention deficit hyperactivity disorder) | 7/8 | All males, mild to severe | Behavioral |
| HP:0000519 (Developmental cataract) | 7/8 | 7/8 | Congenital onset recorded for the 2017 cases (2/2) |
| HP:0000276 (Long face) | 6/8 | "All" share an elongated face | Conflict |
| HP:0410030 (Cleft lip) | 5/8 | Cleft lip/palate 5/8 | Congenital |
| HP:0000175 (Cleft palate) | 3/8 | Included in the 5/8 above | Congenital |
| HP:0000463 (Anteverted nares) | 5/8 | "All" | Conflict |
| HP:0000486 (Strabismus) | 5/8 | Reported, no count | [PhenomeGene](https://phenomegene.org/ric1/print) states 8/8 |
| HP:0002099 (Asthma) | 5/8 | 5/8 | |
| HP:0008551 (Microtia) | 5/8 | "small ears (5/8)" | |
| HP:0040196 (Mild microcephaly) | 4/8 | Shown in figure | |
| HP:0000286 (Epicanthus) | 4/8 | – | |
| HP:0000692 (Tooth malposition) | 4/8 | Eruption and/or alignment deficits in all | |
| HP:0000684 (Delayed eruption of teeth) | 3/8 | As above | |
| HP:0002360 (Sleep disturbance) | 3/8 | 5/8 | Conflict |
| HP:0000343 (Long philtrum) | 3/8 | "All" | Conflict |
| HP:0000646 (Amblyopia) | 3/8 | – | |
| HP:0011094 (Increased overbite) | 2/8 | – | |
| HP:0000023 (Inguinal hernia) | 2/8 | – | |
| HP:0012385 (Camptodactyly) | 1/8 | – | |

**Additional features without an HP term looked up here**
- Extensive dental caries, reported with the tooth defects seen in all eight (PMID:31932796).
- Brain atrophy in the 2017 report (PMID:27878435).

**Patient overlap.** The 2017 cases should not be added to the 2020 cohort.
- Patel 2017 lists patients 07DG-0035/10DG1320 and 15DG2427 ([PMC5783298](https://pmc.ncbi.nlm.nih.gov/articles/PMC5783298/)).
- Unlu 2020 pictures 10DG1320 within its large family. It describes the second family's pedigree as "modified from Patel et al., 2017".
- The likely total is therefore 8 published patients, not 10. This is my inference from the matching identifiers.

**Onset, severity and progression**
- Clefting and cataract are congenital. Developmental, behavioral and dental features appear in childhood.
- Severity varies: motor, speech and cognitive deficits ranged "from mild to severe" (PMID:31932796, manuscript).
- No longitudinal data were found, so progression is unknown.

**Quality of life.** No EQ-5D, SF-36 or similar data were found. Likely burdens, inferred from the phenotype, are visual impairment, feeding and speech problems from clefting, dental disease, impaired mobility, learning support needs and disturbed sleep.

---

## 4. Genetic and molecular information

**Gene.** HGNC:17686 (RIC1), "RIC1 partner of RAB6A GEF complex". NCBI Gene 57589, ENSG00000107036, UniProt Q4ADV7 (1,423 amino acids), MANE transcript NM_020829.4 ([HGNC](https://rest.genenames.org/fetch/symbol/RIC1); [UniProt](https://rest.uniprot.org/uniprotkb/Q4ADV7.json)).

### Variants

| Variant | Type | ClinVar classification | Evidence |
|---|---|---|---|
| NM_020829.4:c.3794G>C (p.Arg1265Pro); chr9:5772741 (GRCh38); rs763515150; [VCV000810663](https://www.ncbi.nlm.nih.gov/clinvar/variation/810663/) | Missense, with partial intron 24 retention | **Conflicting** | Homozygous in all published patients |
| NM_020829.4:c.2333C>T (p.Pro778Leu); chr9:5763360; [VCV001708158](https://www.ncbi.nlm.nih.gov/clinvar/variation/1708158/) | Missense | Likely pathogenic, single submitter (2022) | Criteria PM2, PP3, PP4; zygosity not stated; no publication found |

**Points for curation**
- **Conflicting classification of p.Arg1265Pro.** Two criteria-based submitters call it pathogenic: Baylor Genetics (2020) and the Daryl Scott Lab (2024; PS3, PS4, PM2, PP1, PP3). King Faisal Specialist Hospital, where the original families were studied, submitted "uncertain significance" in March 2024 without comment. OMIM lists it as pathogenic without assertion criteria.
- **Nomenclature error.** The Unlu 2020 text prints "c.3794C>G", but its Figure 2, Patel 2017 and ClinVar all give c.3794**G>C**. Use G>C.
- **Third-party submission.** The Daryl Scott Lab record lists one homozygote with biparental inheritance. I could not tell whether this is a new patient.
- **Other variants.** Of 15 ClinVar records matching RIC1 and CATIFA, 9 are uncertain, 4 benign, 1 conflicting and 1 likely pathogenic.

**Gene–disease validity.** [GenCC](https://thegencc.org/genes/HGNC:17686) entries:
- *CATIFA syndrome, autosomal recessive:* **Moderate** (PanelApp Australia, 2025) and **Limited** (Ambry Genetics, 2024).
- *MONDO:0016044 (cleft lip/palate), autosomal dominant:* **Strong** (PanelApp Australia).

**Allele frequency.** Patel 2017 lists the variant as novel and not reported in ExAC. The aggregator [MyVariant.info](https://myvariant.info/v1/query?q=rs763515150) returned no gnomAD frequency for the G>C allele. The frequencies it shows under this rsID belong to a different change (G>A).

**Origin.** Germline. No somatic role in this syndrome was found.

**Functional consequence: loss of function**
- Patient fibroblasts produce two transcripts. One is correctly spliced and carries the missense change. The other retains intron 24, creating a stop codon at position 1266, and "likely undergoes nonsense-mediated decay" (PMID:31932796, manuscript).
- RIC1 transcript was below 50% of control.
- Wild-type human RIC1 rescued mutant zebrafish. The R1265P form did not rescue jaw shape and only partly restored collagen secretion (PMID:31932796).

**Modifier genes and epigenetics.** No information found.

**Chromosomal abnormalities.** None cause CATIFA in published cases. RIC1 lies at 9p24.1 and appears in recent 9p deletion literature (for example PMID:41137173), but I found no evidence that losing one copy causes CATIFA. A deletion paired with a pathogenic variant on the other allele is a theoretical cause.

---

## 5. Environmental information

Not applicable on current evidence. No environmental, lifestyle or infectious contributor was found.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Homozygous RIC1 c.3794G>C** changes arginine 1265 to proline in the RAB6A-binding region, and also **leads to** intron 24 retention in some transcripts. *(Demonstrated: patient fibroblasts)*
2. This **results in** reduced RIC1 transcript and a poorly functional protein. *(Demonstrated: patient cells and zebrafish rescue assays)*
3. Loss of RIC1 function **impairs** the RIC1–RGP1 complex, which **leads to** too little active, GTP-bound RAB6A. *(Exchange activity demonstrated in vitro. The specific effect of R1265P on exchange activity was not measured in the sources I read, so this step is inferred.)*
4. Insufficient active RAB6A **blocks** procollagen export at the trans-Golgi network. *(Demonstrated: patient fibroblasts and zebrafish)*
5. The block **causes** procollagen to accumulate in distended vesicles and **results in** a sparse, poorly cross-linked extracellular matrix. *(Demonstrated: vesicles in both systems; matrix defect in zebrafish)*
6. The matrix defect then branches:
   - **6a. Cartilage and bone.** Small, misshapen chondrocytes **lead to** malformed craniofacial cartilage. *(Demonstrated in zebrafish.)* This **results in** cleft lip/palate and facial dysmorphism. *(Inferred in humans.)*
   - **6b. Teeth.** Defective mineralized tissue **leads to** absent pharyngeal teeth. *(Demonstrated in zebrafish.)* This parallels delayed eruption and malalignment. *(Inferred in humans.)*
   - **6c. Tendon and muscle.** Collagen I retention in tendon cells **leads to** poor muscle attachment and slow movement. *(Demonstrated in zebrafish.)* This **contributes to** the clumsy, hypotonic gait. *(Inferred in humans.)*
   - **6d. Brain.** Thinner neural matrix accompanies a smaller forebrain and cerebellum and altered axon projections. *(Observed in zebrafish.)* This **may lead to** intellectual disability and ADHD. *(The authors' hypothesis.)*
   - **6e. Lens.** The route to cataract is **unknown**: no lens defect was seen in mutant zebrafish, although 7/8 patients had cataract.

### Supporting detail

**Protein function**
- *Human cells.* RIC1 and RGP1 bind RAB6A, preferentially in its GDP-bound form. Both are needed for nucleotide exchange. "This study thus identifies a GEF for Rab6A in human cells" (PMID:23091056; in vitro and cell culture).
- *Yeast.* The complex "stimulates guanine nucleotide exchange on Ypt6p in vitro" (PMID:10990452). Ypt6p is the yeast RAB6 homolog.
- *Structure.* A 2024 cryo-EM study showed that "Ric1-Rgp1 interacts with the nucleotide-binding domain of Rab6 using an uncharacterized helical domain". An arrestin fold in the complex binds the flexible Rab6 tail (PMID:39632878; [PDB 9AYR](https://rcsb.org/structure/9AYR)).

**Zebrafish evidence that RAB6A activation is the key step (PMID:31932796)**
- Constitutively active Rab6a (Q72L) cleared collagen from *ric1*-mutant cells. Extra wild-type Rab6a did not.
- Intracellular collagen filled under 5% of the cytosolic area in normal chondrocytes and about 10 times more in mutants.
- The defect was cell-autonomous.
- It was also cargo-selective: matrilin, fibronectin and β-catenin were handled normally.

**Location of the block.** In patient fibroblasts, collagen I partly co-localized with trans-Golgi markers p230 and Golgin-97. The authors concluded that "procollagen transport is blocked at the TGN" (PMID:31932796, manuscript).

**Newer pathway data (2023–2024)**
- Zebrafish lacking Rgp1 also secrete collagen II poorly. The authors propose that "an Rgp1-regulated Rab6a-Rab8a pathway directs secretion of ECM cargoes such as collagen II". Mutant chondrocytes activate an Arf4b-mediated stress response (PMID:36843607).
- A genome-wide screen found that "GARP/RIC1-RGP1 loss increased STING signaling by delaying STING Golgi exit" (PMID:39657680; cell-based). This raises the question of altered innate immune signaling. No immune phenotype has been reported in patients.

**A possible second neuronal route.** In *Drosophila*, "Rich activates Rab6 to regulate N-Cadherin trafficking" at photoreceptor synapses (PMID:21835342). Neurological features may therefore not be due to collagen alone. This is an inference.

**Metabolic change.** None reported.

**Molecular profiling.** RNA-seq of sorted zebrafish chondrocytes showed very low *ric1* expression (RPKM about 0.67–1.35) (PMID:31932796). No patient proteomic, metabolomic, lipidomic, single-cell or spatial datasets were found.

### Ontology terms

- **Molecular function:** GO:0005085 (guanyl-nucleotide exchange factor activity); GO:0031267 (small GTPase binding)
- **Biological process:** GO:0043547 (positive regulation of GTPase activity); GO:0003330 (regulation of extracellular matrix constituent secretion); GO:1904888 (cranial skeletal system development); GO:0006886 (intracellular protein transport); GO:0042147 (retrograde transport, endosome to Golgi); GO:0007411 (axon guidance); GO:0030198 (extracellular matrix organization); GO:0030199 (collagen fibril organization); GO:0051216 (cartilage development)
- **Cell types:** CL:0000138 (chondrocyte); CL:0000057 (fibroblast); CL:0000388 (tendon cell); CL:0000540 (neuron)
- **Interacting genes:** HGNC:21965 (RGP1); HGNC:9786 (RAB6A)

---

## 7. Anatomical structures affected

| Level | Structures | Evidence |
|---|---|---|
| Craniofacial | UBERON:0001834 (upper lip); UBERON:0001716 (secondary palate); UBERON:0011156 (facial skeleton) | Human; zebrafish |
| Dental | UBERON:0001091 (calcareous tooth) | Human; zebrafish |
| Eye | UBERON:0000965 (lens of camera-type eye) | Human only |
| Nervous system | UBERON:0000955 (brain) | Human (brain atrophy, PMID:27878435); zebrafish |
| Musculoskeletal | UBERON:0001434 (skeletal system); UBERON:0002418 (cartilage tissue); UBERON:0000043 (tendon); UBERON:0001134 (skeletal muscle tissue) | Mainly zebrafish; gait signs in humans |
| Secondary | Airways (asthma); UBERON:0008337 (inguinal part of abdomen), site of hernia | Human |

- **Subcellular.** The main site is the trans-Golgi network: GO:0005802 (trans-Golgi network) and GO:0032588 (trans-Golgi network membrane). The complex itself is GO:0034066 (Ric1-Rgp1 guanyl-nucleotide exchange factor complex). RIC1 is also annotated to GO:0005829 (cytosol).
- **Lateralization.** Not reported in the text I could read for either clefts or cataracts.

---

## 8. Temporal development

- **Onset.** Congenital, with neurodevelopmental, behavioral and dental features emerging through childhood.
- **Course.** Presumed lifelong and non-remitting. No natural history study exists, and no adult patients have been described.
- **Stages.** None defined.
- **Later complications.** The authors suggest biobank associations may preview later-onset problems, and note that diverticulosis is age-related (PMID:31932796). This is a hypothesis.
- **Critical periods.** Inferred: embryonic facial development for clefting, and early infancy for cataract treatment, because untreated visual deprivation risks amblyopia (present in 3/8).

---

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Linkage analysis gave a LOD score of 3.44 on chromosome 9 (PMID:31932796).
- **Prevalence, incidence and carrier frequency.** Unknown. [PhenomeGene](https://phenomegene.org/ric1/print) calls prevalence "largely unknown due to limited data" and counts 8 known cases.
- **Penetrance.** Appears complete in the two families, where genotype and phenotype fully co-segregated. The sample is too small for a firm estimate.
- **Expressivity.** Variable, even among children with the same genotype.
- **Founder effect.** Supported. The two index patients "shared one autozygous interval thus confirming the founder nature of this mutation" ([PMC5783298](https://pmc.ncbi.nlm.nih.gov/articles/PMC5783298/)).
- **Geography.** The clinical teams were based in Riyadh, Saudi Arabia (PMID:31932796). The text I read does not state the families' ethnicity.
- **Consanguinity.** Present in both families.
- **Sex ratio.** Not established. The male excess in my reading of the figure is uninterpretable at this sample size.
- **Anticipation and germline mosaicism.** Not reported.

---

## 10. Diagnostics

**Clinical criteria.** No formal criteria exist. Suspicion is reasonable in a child with cataract, developmental delay and dysmorphism, with or without cleft or dental anomalies, especially with parental consanguinity. This is my synthesis.

**Genetic testing**
- *Exome sequencing* (NCIT:C101295 (Whole Exome Sequencing)) made the original discovery (PMID:27878435) and is the most practical first test.
- *Genome sequencing* could add deep intronic, splice and copy-number detection. No CATIFA-specific yield data exist.
- *Single-gene testing.* MedGen lists one clinical test in the Genetic Testing Registry, covering the entire coding region ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1684686)).
- *Panels.* PanelApp Australia has evaluated RIC1 for both CATIFA and clefting (GenCC). I did not verify which panels include it.
- *Chromosomal microarray* is useful for excluding 9p deletion, MONDO:0008013 (chromosome 9p deletion syndrome).
- *Karyotype, FISH, mitochondrial and repeat-expansion testing* have no specific role.

**Laboratory and functional tests**
- No blood or urine biomarker is known.
- Research assays on skin fibroblasts showed reduced RIC1 transcript, intracellular collagen I accumulation and distended vesicles (PMID:31932796). RNA analysis is relevant because the known variant affects splicing.

**Clinical evaluation.** Reasonable baseline assessments, inferred from the phenotype:
- slit-lamp and vision examination
- dental and palate assessment
- developmental and ADHD assessment
- brain MRI
- respiratory and sleep review

Brain atrophy is the only neuroimaging-type finding reported. No characteristic EEG, EMG or ECG findings were found.

**Procedural caution.** The authors suggest "preferential use of non-invasive diagnostic methods due to predicted fragility" of basement membranes (PMID:31932796, manuscript, paraphrased in part). This is a prediction; no patient complications were reported.

**Differential diagnosis**

| Condition | Basis for considering it | Distinguishing point |
|---|---|---|
| Cranio-lenticulo-sutural dysplasia (SEC23A) | Another procollagen-export disorder with craniofacial and skeletal defects, discussed in PMID:31932796 | ER-to-Golgi defect; different gene |
| MONDO:0008013 (chromosome 9p deletion syndrome) | Region can include RIC1 | Microarray |
| Nonsyndromic MONDO:0016044 (cleft lip/palate) | RIC1 also implicated (PMID:36493769) | No cataract or developmental delay |
| Other syndromic pediatric cataracts | Patel 2017 identified several genes | Exome sequencing |

**Screening.** I found no newborn screening program. Cascade carrier testing is possible once the familial variant is known.

---

## 11. Outcome and prognosis

- **Survival, life expectancy and mortality.** No data. The oldest reported patient was about 15 years old.
- **Morbidity.** Driven by intellectual disability (8/8), gait disturbance (8/8), ADHD (7/8), cataract (7/8) and dental disease.
- **Recovery.** Structural problems such as cleft and cataract can be treated. Recovery of neurodevelopmental deficits has not been studied.
- **Prognostic factors or biomarkers.** None identified. Genotype–phenotype correlation is impossible with a single published genotype.

---

## 12. Treatment

**Status.** No disease-specific treatment exists. [PhenomeGene](https://phenomegene.org/ric1/management/) states: "Currently, there is no known cure." No guideline or treatment outcome data for CATIFA were found. The site recommends treating manifestations through a multidisciplinary team that includes pediatrics, genetics, dentistry, orthodontics, therapy services, sleep and pulmonology.

| Need | Intervention | Support |
|---|---|---|
| Overall | NCIT:C15747 (Supportive Care) | PhenomeGene |
| Motor delay and gait | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) | PhenomeGene |
| Speech | Speech therapy (no exact NCIT term found) | PhenomeGene |
| Teeth | NCIT:C64248 (Orthodontic Treatment); caries care | PhenomeGene |
| Cataract | NCIT:C157809 (Cataract Surgery) | Inferred from standard indication |
| Cleft palate | NCIT:C168380 (Palatorrhaphy); cleft lip repair | Inferred |
| ADHD | Behavioral therapy; stimulants such as CHEBI:6887 (methylphenidate) / NCIT:C62045 (Methylphenidate) | Behavioral therapy: PhenomeGene; drug: inferred, no CATIFA data |
| Learning | NCIT:C159269 (Special Education) | Inferred |
| Asthma and sleep | Specialist referral | PhenomeGene |

- **Pharmacogenomics.** No information.
- **Gene, cell or RNA therapy.** None in development that I could find.
- **Research leads.** RIC1 replacement and active Rab6a both corrected collagen retention in zebrafish cells (PMID:31932796). This is proof of mechanism, not a therapy.
- **Clinical trials.** A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=RIC1+OR+CATIFA&countTotal=true) search returned four studies. All were unrelated uses of the acronym "RIC".

---

## 13. Prevention

- **Primary.** NCIT:C15240 (Genetic Counseling) for affected families. Carrier parents have a 25% recurrence risk per pregnancy, as for any autosomal recessive condition.
- **Reproductive options.** Prenatal or preimplantation testing is feasible in principle when the familial variant is known. The authors note new possibilities for "molecular diagnosis in pre- and postnatal care" (PMID:31932796, manuscript). Confirm the variant's classification first, given the conflicting ClinVar status.
- **Secondary.** Early eye, dental, hearing and developmental assessment of affected siblings (inferred).
- **Tertiary.** Vision surveillance, caries prevention and asthma control (inferred).
- **Immunization, prophylaxis, lifestyle and public health measures.** None are disease-specific.

---

## 14. Other species and natural disease

- **Naturally occurring disease.** None found. The OMIA query returned only a search form, so its coverage of RIC1 is unverified.
- **Orthologs**

| Species | Gene | Identifier |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Ric1* | NCBI Gene 226089; [MGI:1924893](https://www.informatics.jax.org/marker/MGI:1924893) |
| NCBITaxon:7955 (Danio rerio) | *ric1* (*round*) | ENSDARG00000063362 (PMID:31932796) |
| NCBITaxon:7227 (Drosophila melanogaster) | *Rich* | PMID:21835342 |
| NCBITaxon:4932 (Saccharomyces cerevisiae) | *RIC1* | PMID:10990452 |

- **Conservation.** Human and zebrafish proteins share 71% identity and 81% similarity (PMID:31932796). RAB6-activating function is conserved from yeast to humans.
- **Transmission or zoonotic potential.** Not applicable.

---

## 15. Model organisms

### Zebrafish *ric1* (*round*): the principal model (PMID:31932796)

The PubMed abstract states: "Using a zebrafish genetic screen, we identified the ric1 gene as being essential for skeletal biology."

- **Alleles:** m641 (R882C, missense), m713 (Q64X, nonsense) and m715 (splice donor loss, frameshift). Phenotypes were indistinguishable.

| Human feature | Zebrafish finding | Match |
|---|---|---|
| Facial dysmorphism | Short, malformed jaw cartilage | Good |
| Microcephaly | Reduced head size index | Good |
| Tooth abnormality | No pharyngeal teeth at 7 days | Good |
| Clumsy, hypotonic gait | Mean velocity 0.87 vs 4.33 mm/s; retracted muscle fibers | Partial |
| Intellectual disability, ADHD | Smaller forebrain and cerebellum | Indirect |
| Cataract | No lens defect at stages analyzed | **Not reproduced** |

### Other models

- **Zebrafish *rgp1*.** Mosaic (PMID:31932796) and *rgp1*-/- (PMID:36843607) mutants reproduce the cartilage and collagen defects.
- ***Xenopus* and zebrafish CRISPR mutants.** Knockout of the study's clefting genes produced craniofacial dysmorphologies (PMID:36493769).
- **Mouse *Ric1*<tm1a(EUCOMM)Hmgu>.** Homozygotes phenotyped by [IMPC](https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Ric1&rows=100&wt=json) showed:
  - abnormal bone structure (males)
  - raised alkaline phosphatase
  - abnormal open-field behavior (males)
  - increased grip strength
  - red-cell changes with low hemoglobin
  - low leukocytes, and low B cells in males
  - increased heart weight

  No cleft, tooth or lens phenotype appears in the significant results. The blood and immune findings have no reported human counterpart, and increased grip strength runs opposite to the patients' hypotonia.
- **Fly.** Loss of *Rich* disrupts photoreceptor synapses through Rab6 and N-cadherin (PMID:21835342).
- **Yeast.** Used for the biochemical and structural studies.
- **Patient fibroblasts.** One line (15DG2428) links the human variant directly to collagen retention (PMID:31932796).

**Limitations.** No published model carries the human R1265P change at the native locus, as far as I could find. Zebrafish data are limited to larvae, and no model explains the cataract. The patient-cell evidence comes from one patient compared with one unrelated commercial control line.

---

## Key uncertainties for curators

1. **Small evidence base.** One published variant, two families and probably 8 patients in total.
2. **Variant status.** p.Arg1265Pro is "conflicting" in ClinVar, and gene–disease validity is rated only limited to moderate.
3. **Frequency conflicts.** Paper text and HPO annotations disagree on long face, anteverted nares, long philtrum and sleep disturbance. Supplementary Table 5 should settle these.
4. **Possible double counting.** The 10/10 figure for developmental delay should probably be 8/8.
5. **Unproven mechanism steps.** The links from collagen retention to cognition, behavior and cataract are not demonstrated.
6. **Second disease association.** Dominant clefting linked to RIC1 should be curated separately from recessive CATIFA.

---

## Principal references

| PMID | Citation | Evidence type |
|---|---|---|
| [31932796](https://pubmed.ncbi.nlm.nih.gov/31932796/) | Unlu et al., *Nat Med* 2020;26(1):98–109 | Human clinical, zebrafish, patient cells, biobank |
| [27878435](https://pubmed.ncbi.nlm.nih.gov/27878435/) | Patel et al., *Hum Genet* 2017;136(2):205–225 | Human clinical |
| [36493769](https://pubmed.ncbi.nlm.nih.gov/36493769/) | Lansdon et al., *Am J Hum Genet* 2023 | Human copy-number study; *Xenopus*, zebrafish |
| [36843607](https://pubmed.ncbi.nlm.nih.gov/36843607/) | Ritter et al., *Front Endocrinol* 2023 | Zebrafish |
| [39632878](https://pubmed.ncbi.nlm.nih.gov/39632878/) | Feathers et al., *Nat Commun* 2024 | Structural, in vitro |
| [39657680](https://pubmed.ncbi.nlm.nih.gov/39657680/) | Gentili et al., *Cell Syst* 2024 | Cell-based genetic screen |
| [23091056](https://pubmed.ncbi.nlm.nih.gov/23091056/) | Pusapati et al., *J Biol Chem* 2012;287(50):42129–37 | In vitro, human cells |
| [21835342](https://pubmed.ncbi.nlm.nih.gov/21835342/) | Tong et al., *Neuron* 2011 | *Drosophila* |
| [10990452](https://pubmed.ncbi.nlm.nih.gov/10990452/) | Siniossoglou et al., *EMBO J* 2000 | Yeast, in vitro |

Except for Unlu 2020 (author manuscript) and Patel 2017 (partial full text), these papers were read as abstracts only.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 11 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:31932796`: "We named this novel Mendelian syndrome CATIFA (Cleft lip, cAtaract, Tooth abnormality, Intellectual disability, Facial dysmorphism, ADHD)"
  - closest text in source: "We named this new Mendelian syndrome CATIFA (cleft lip, cataract, tooth abnormality, intellectual disability, facial dysmorphism, attention-deficit hyperactivity disorder) and revealed further disease mechanisms"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1924893` (3 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0043547` (1 mention)
- `NCIT:C15747` (1 mention)

72 of 76 terms resolved to a current term; the rest could not be looked up either way.