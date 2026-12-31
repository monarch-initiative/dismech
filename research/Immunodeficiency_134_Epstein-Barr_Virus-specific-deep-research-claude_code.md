---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-11T21:03:03.250919'
end_time: '2026-12-11T21:08:30.356640'
duration_seconds: 327.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 134 Epstein-Barr Virus-specific
  mondo_id: MONDO:0980729
  category: Mendelian
  causal_genes: IL27RA
  omim_id: OMIM:621405
  synonyms: IMD134; IL-27RA deficiency; IL27RA deficiency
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
  web_search_requests: 12
  num_turns: 23
  total_cost_usd: 1.1622565500000002
  session_id: f3f38be5-091c-4088-be31-a4a169b46807
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 4
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderBillingError
  status_code: 402
  remedy: the account is out of credits
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 20
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 134 Epstein-Barr Virus-specific
- **MONDO ID:** MONDO:0980729 (if available)
- **Causal gene(s):** IL27RA
- **OMIM:** OMIM:621405
- **Synonyms:** IMD134; IL-27RA deficiency; IL27RA deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 134 Epstein-Barr Virus-specific** covering all of the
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

Still gathering sources: the Nature paper itself was paywalled, so I'm now pulling the open-access HAL copy of Martin et al. 2024.

I could not get the detailed fields from any source. Four of the five pages failed, and the one that loaded is only a citation stub.

**C mirrors**
- **springerlink.bibliotecabuap.elogim.com/10.1038/s41586-024-07213-6:** HTTP 302 redirect to a login page at http://bibliotecabuap.elogim.com/auth-meta/login.php?url=... (the redirect target is server-supplied and unverified). I did not follow it, because it is a login gate and not the article. No article content was read.
- **bedwards.github.io/hex-index/article/b5b7f291-1797-4cb2-a3a6-b1d5b14768fd/index.html:** HTTP 404 Not Found. This is permanent, so retrying will fail the same way.

**FinnGen** (https://www.finngen.fi/en/node/3121, HTTP 200)
The page is a FinnGen website entry that only repeats the citation: Martin E et al., Nature 2024 Apr;628(8008):620-629, doi 10.1038/s41586-024-07213-6, with a link to the Nature article. It has no IL27RA variant, association, p-value, allele frequency, or homozygote data. The FinnGen association results and Finnish homozygote counts therefore remain unknown to me.

**KEGG** (https://www.kegg.jp/entry/hsa_var:9466v1): HTTP 403 Forbidden. Permanent for this request, so I did not retry.

**PanelApp Australia** (https://panelapp-aus.org/panels/237/gene/IL27RA/): HTTP 403 Forbidden. Permanent for this request, so I did not retry.

**Still missing from B:** HGVS variant notation, zygosity, family origin and consanguinity, patient ages and clinical features, treatment and outcome, penetrance and gnomAD statements, functional findings beyond the abstract, autoantibody frequencies, and mouse data. I have no content for any of these. The only verified source for them is the abstract from Europe PMC (task A), which I already reported.

Options that could recover the data: fetch the Nature article directly at https://www.nature.com/articles/s41586-024-07213-6 (not yet tried; it may be paywalled), or use an authenticated institutional route to the paper. Tell me which to try.

I have the variant details from OMIM. Now I'm checking PMIDs for the mouse knockout papers and the ontology IDs.

**Scope:** This report covers Immunodeficiency 134 (Epstein-Barr virus-specific), MONDO:0980729 (immunodeficiency 134 (Epstein-Barr virus-specific)), OMIM #621405. Its causal gene is **IL27RA** (HGNC:17290, OMIM *605350), which encodes the α-chain of the interleukin-27 receptor. It is not one of the other numbered "immunodeficiency" entries.

**Retrieval limits:**
- The primary paper, Martin et al., *Nature* 2024 (PMID 38509369), was paywalled. Its open-access HAL copy was behind a bot challenge.
- The OMIM, MalaCards, KEGG and PanelApp pages returned HTTP 403.
- Facts below therefore come from the Europe PMC abstract record, search-engine excerpts of OMIM, MalaCards, PanelApp and the HAL PDF, an open-access review by the same authors (*Médecine/Sciences* 2024, PMID 39705573), and press releases from Institut Imagine and FinnGen.
- Patient-level details from the paper's clinical tables could not be retrieved: exact ages, sex, laboratory values and treatments.

---

## 1. Disease information

**Overview.** IMD134 is an autosomal recessive inborn error of immunity. Biallelic loss-of-function variants in IL27RA cause a selective susceptibility to Epstein-Barr virus (EBV). The result is an acute, severe primary EBV infection (severe infectious mononucleosis) that usually ends well.

- **Abstract (Europe PMC record of PMID 38509369):** "biallelic loss-of-function variants in IL27RA that underlie an acute and severe primary EBV infection". The search-engine summary of the abstract adds that the course was favourable and needed minimal treatment.
- **MalaCards (OMIM-derived text, from a search excerpt):** IMD134 is "an autosomal recessive immunologic disorder marked by severe EBV-related illness beginning in early childhood or in the second decade of life" ([MalaCards](https://malacards.org/card/immunodeficiency_134)).
- **IUIS 2024 classification:** IL-27RA deficiency is listed as AR, with "acute and severe primary EBV infection" and a favourable outcome ([IUIS 2024 update, J Hum Immunity](https://rupress.org/jhi/article/1/1/e20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)).
- **IUIS category:** PanelApp Australia places it among diseases of immune dysregulation, subcategory "Susceptibility to EBV and lymphoproliferative conditions" ([PanelApp AUS](https://panelapp-aus.org/panels/237/gene/IL27RA/)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | #621405, IMMUNODEFICIENCY 134 (EPSTEIN-BARR VIRUS-SPECIFIC); IMD134 ([OMIM](https://www.omim.org/entry/621405)) |
| OMIM (gene) | *605350, IL27RA ([OMIM](https://omim.org/entry/605350)) |
| MONDO | MONDO:0980729 (immunodeficiency 134 (Epstein-Barr virus-specific)), verified in EBI OLS4 |
| HGNC | HGNC:17290 ([Monarch](https://monarchinitiative.org/HGNC:17290)) |
| NCBI Gene | 9466 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/9466)) |
| Orphanet, ICD-10, ICD-11, MeSH | No disease-specific code found. ICD-10 D84.8 ("other specified immunodeficiencies") would be the generic home, but this is my inference, not a retrieved mapping. |

- **Synonyms:** IMD134; IL-27RA deficiency; IL27RA deficiency; autosomal recessive IL-27RA deficiency.
- **Data source type:** Aggregated from a small number of individual patients in one primary study (three children, two families). This is supplemented by population biobank data (FinnGen).

---

## 2. Etiology

**Causal factors**
- **Genetic (necessary):** biallelic LOF variants in IL27RA.
- **Infectious (trigger):** primary infection with EBV, NCBITaxon:10376 (human gammaherpesvirus 4).
- The phenotype appears only on EBV exposure. The disease is "restrictive susceptibility to EBV", per a search-engine excerpt of the HAL copy of the paper ([HAL PDF](https://hal.science/hal-04790731v1/file/Martin_et_al_Nature_2024.pdf)).

**Genetic risk factors**
- **Family 1:** homozygous nonsense variant p.Gln96* (Q96X; OMIM 605350.0001).
- **Family 2:** compound heterozygous for p.Arg446Gly (R446G, rs201107107) and c.1142-2A>C. The splice variant causes an in-frame deletion, p.Gln381_Ala395del (OMIM 605350.0003), per [OMIM *605350](https://omim.org/entry/605350) search excerpts.
- **Population evidence:** the rs201107107 allele is enriched in Finland, with MAF 0.0068 (Europe PMC abstract record). Homozygotes carry a "high risk of severe infectious mononucleosis".

**Phenocopy (acquired risk factor).** Neutralizing anti-IL-27 autoantibodies were found "in most individuals who developed sporadic infectious mononucleosis" and in chronic EBV infection (abstract, PMID 38509369). From the *Médecine/Sciences* review (PMID 39705573):
- High titres were found in "la majorité des échantillons de sang de patients atteints de mononucléose infectieuse, sévère dans la plupart des cas" ("the majority of blood samples from patients with infectious mononucleosis, severe in most cases").
- There were few or none in uninfected controls.
- Titres fell after IM onset but stayed stable in chronic active EBV.
- The authors caution that the link with severity does not prove causation.

**Protective factors**
- No protective genetic variants are reported.
- Paradoxically, IL-27RA loss itself appears to protect against EBV-driven B-cell lymphoproliferation, because EBV-transformed B cells depend on an IL-27/IL-27RA autocrine loop (see §6).
- FinnGen states that the defect appeared to "protect against uncontrolled general inflammation and life-threatening lymphatic tissue growth" ([FinnGen](https://finngen.fi/en/new-gene-defect-discovery-helps-unlock-mystery-severe-infectious-mononucleosis)).
- No environmental protective factors are known.

**Gene–environment interaction.** This is a classic genotype × pathogen interaction: the IL27RA genotype is clinically silent until EBV infection. Penetrance in homozygotes appears partial. In FinnGen, 2 of 15 R446G homozygotes had hospital-diagnosed infectious mononucleosis, roughly 50-fold enrichment over non-carriers ([GWAS Stories, 22 Jun 2024](https://www.gwasstories.com/p/epstein-barr-virus-and-il27-signaling)). Possible explanations for the partial penetrance, all speculative: age at EBV infection, viral load, and other host factors. No data were retrieved on these.

---

## 3. Phenotypes

Reported in three patients (P1.1, P1.2, P2). Institut Imagine describes "a severe mononucleosis syndrome associated with significant symptoms (persistent fever, hepatitis and splenomegaly), which led to hospitalisation and persisted for several months" ([Imagine, 30 Jul 2025](https://institutimagine.org/en/identification-new-key-player-immune-control-epstein-barr-virus-infection-1655)). The *Médecine/Sciences* review adds that the syndrome was inflammatory, that two of the three patients were hospitalised, and that T and B cell subset counts were abnormal.

| Phenotype | Type | HPO | Frequency | Onset / course |
|---|---|---|---|---|
| Severe primary EBV infection / severe infectious mononucleosis | Sign | HP:0031693 (Severe Epstein Barr virus infection) | 3/3 | Childhood; acute, lasted several months, resolved |
| Persistent fever | Symptom | HP:0001945 (Fever) | Reported (cohort-level) | Acute, prolonged |
| Hepatitis | Sign / lab | HP:0012115 (Hepatitis); likely HP:0002910 (Elevated circulating hepatic transaminase concentration), but no values retrieved | Reported (cohort-level) | Acute |
| Splenomegaly | Sign | HP:0001744 (Splenomegaly) | Reported (cohort-level) | Acute |
| Inflammatory syndrome | Lab | HP:0011227 (Elevated circulating C-reactive protein concentration) is a suggested proxy; the specific marker was not retrieved | Reported | Acute |
| Lymphadenopathy | Sign | HP:0002716 (Lymphadenopathy) | Listed in MalaCards (OMIM-derived); frequency unknown | — |
| Recurrent upper respiratory infections | Sign | HP:0002788 (Recurrent upper respiratory tract infections) | Listed in MalaCards; frequency unknown | — |
| Transient anemia / cytopenia | Lab | HP:0001903 (Anemia) | Listed in MalaCards; frequency unknown | Transient |
| Abnormal T/B lymphocyte subsets | Lab | No term verified | Reported (review) | — |
| Inheritance | — | HP:0000007 (Autosomal recessive inheritance) | — | — |

**Notably absent so far**
- No patient has developed EBV+ B-cell lymphoproliferation or lymphoma. Follow-up was 6, 17 and 3 years after IM for P1.1, P1.2 and P2 respectively (HAL PDF excerpt).
- HLH (HP:0012156, Hemophagocytosis) is not reported in the sources retrieved.

**Quality of life.** No validated QoL data (EQ-5D, SF-36) exist. Morbidity is that of a prolonged, hospitalised IM episode, lasting several months.

---

## 4. Genetic / molecular information

- **Gene:** IL27RA (HGNC:17290; also known as WSX-1 or TCCR), on chromosome 19p13. It encodes the IL-27-specific receptor chain, which pairs with gp130 (IL6ST).

**Variants**

| Variant | Type | Zygosity / family | Consequence | Classification |
|---|---|---|---|---|
| p.Gln96* (Q96X), OMIM .0001 | Nonsense | Homozygous, family 1 (P1.1, P1.2) | No IL27RA protein on Western blot of T cells (OMIM excerpt) | Pathogenic (author/OMIM assertion); ClinVar status not retrieved |
| p.Arg446Gly (R446G), rs201107107 | Missense | Compound heterozygous, family 2 (P2) | Reduced expression in P2 cells | Hypomorphic/LOF per authors |
| c.1142-2A>C, OMIM .0003 | Splice acceptor (exon 9) | Compound heterozygous, family 2 (P2) | In-frame deletion p.Gln381_Ala395del | Pathogenic per OMIM |

- **Transcript.** Not retrieved, so the transcript is not specified.
- **.0002 entry.** That OMIM .0002 is R446G is inferred, not confirmed. MARRVEL lists ARG446GLY among OMIM alleles ([MARRVEL](https://marrvel.org/human/gene/9466)).
- **ClinVar (gene-wide).** MARRVEL reports 14 pathogenic and 1 likely pathogenic IL27RA alleles. This may include other submissions.

**Allele frequency of rs201107107**
- Finnish MAF 0.0068 (Nature abstract). OMIM cites 0.0059.
- gnomAD v2.1.1: 147 of 165 alleles were in Finns (OMIM excerpt).
- FinnGen: 15 homozygotes among more than 400,000 individuals (OMIM / GWAS Stories).
- The nonsense and splice variants are reportedly absent in the homozygous state from public databases.

**Other features**
- **Origin:** germline, autosomal recessive.
- **Functional consequence:** loss of function. IL-27RA surface expression was "absent or very weak" on activated patient T cells (HAL excerpt), and IL-27-induced pSTAT1/pSTAT3 was abolished.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

- **Infectious agent:** EBV, NCBITaxon:10376 (human gammaherpesvirus 4). It is required for disease expression.
- **Background exposure:** FinnGen notes that about 95% of Finns are EBV-infected ([FinnGen](https://finngen.fi/en/new-gene-defect-discovery-helps-unlock-mystery-severe-infectious-mononucleosis)).
- **Toxins and lifestyle factors:** none known or applicable.

---

## 6. Mechanism / pathophysiology

**Causal chain**
1. Biallelic IL27RA LOF variants (nonsense, splice, hypomorphic missense) **lead to** absent or markedly reduced surface IL-27RA on T and B cells (demonstrated in patient cells).
2. Loss of IL-27RA **results in** abolished IL-27-induced JAK–STAT1/STAT3 phosphorylation in T cells (demonstrated; abstract, PMID 38509369).
3. Absent IL-27 signalling **leads to** loss of IL-27's co-stimulatory boost to TCR-driven proliferation of naive and CD8+ T cells (demonstrated in vitro; IL-27 "synergises with TCR" signalling).
4. Impaired co-stimulation **results in** poor expansion and differentiation of EBV-specific CD8+ effector T cells. These cells also show accelerated exhaustion and reduced cytotoxicity. Restoring IL27RA expression corrects the defect (demonstrated in vitro; PMID 39705573).
5. Defective cytotoxic T-cell control during primary infection **leads to** uncontrolled early expansion of EBV-infected B cells. Clinically this is severe, prolonged infectious mononucleosis with fever, hepatitis, splenomegaly and an inflammatory syndrome. The link from the in-vitro T-cell defect to the clinical severity is inferred.
6. **Branch (protective):** EBV-infected B cells produce IL-27, which is a p28/EBI3 heterodimer (EBI3 was first found in EBV-transformed B cells, PMID 8551575). They depend on an IL-27/IL-27RA autocrine survival loop.
   - Anti-IL-27 antibodies reduce growth of EBV-transformed B-cell lines, and CRISPR knockout of IL27 causes rapid cell death (demonstrated in vitro; PMID 39705573).
   - In IL27RA-deficient patients, infected B cells therefore lack this survival signal. This is proposed to explain why the infection resolves and why there is no lymphoma or chronic lymphoproliferation (inferred).
7. **Phenocopy branch:** neutralizing anti-IL-27 autoantibodies block pSTAT1/3 and T-cell proliferation in vitro. They are associated with sporadic severe IM and chronic EBV infection (association only; causality not proven).

**Checklist of mechanism categories**
- **Pathway:** IL-27 → IL-27RA/gp130 → JAK1/JAK2/TYK2 → STAT1/STAT3.
  - GO:0045509 (interleukin-27 receptor activity)
  - GO:0097696 (cell surface receptor signaling pathway via STAT)
  - The GO term for "interleukin-27-mediated signaling pathway" could not be verified, so it is given no ID.
- **Cellular processes:**
  - GO:0042098 (T cell proliferation)
  - GO:0035740 (CD8-positive, alpha-beta T cell proliferation)
  - GO:0001913 (T cell mediated cytotoxicity)
  - GO:0042100 (B cell proliferation): IL27RA-deficient B cells show reduced proliferation
- **Cell types:**
  - CL:0000625 (CD8-positive, alpha-beta T cell)
  - CL:0000898 (naive T cell)
  - CL:0000236 (B cell)
  - CL:0000624 (CD4-positive, alpha-beta T cell): subset abnormalities
- **Immune involvement:** a narrow immunodeficiency confined to anti-EBV T-cell immunity. This is the same theme as other EBV-specific inborn errors of immunity reviewed in Tangye & Latour, *Blood* 2020 (PMID 31942615).
- **Metabolic changes, transcriptomics, proteomics, metabolomics, single-cell data, CRISPR screens:** no patient-level data retrieved. The only CRISPR work retrieved is the IL27 knockout in EBV-B cell lines.

---

## 7. Anatomical structures affected

- **Organs:**
  - UBERON:0002107 (liver): hepatitis
  - UBERON:0002106 (spleen): splenomegaly
  - UBERON:0000029 (lymph node)
  - UBERON:0000178 (blood): cytopenia and lymphocyte subsets
  - UBERON:0002372 (tonsil): the usual site of EBV entry. Involvement in these patients was not specifically documented.
- **Body systems:** immune and haematopoietic, hepatic.
- **Cells:** see §6.
- **Subcellular:** GO:0005886 (plasma membrane), where the IL-27RA receptor sits.
- **Lateralization:** not applicable (systemic disease).

---

## 8. Temporal development

- **Onset:** at primary EBV infection, in early childhood or the second decade of life (MalaCards / OMIM). The onset pattern is acute.
- **Course:**
  - A single severe episode lasting "several months", with spontaneous or minimally treated resolution (Imagine; abstract).
  - Patients have stayed lymphoma-free for up to 17 years.
  - Chronic active EBV has not been reported in genetic cases.
- **Critical period:** the window around primary EBV infection.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive.
- **Penetrance:** incomplete. Penetrance appeared partial in Martin et al. ([Nature](https://www.nature.com/articles/s41586-024-07213-6)), and only 2 of 15 Finnish R446G homozygotes had a hospital IM diagnosis.
- **Expressivity:** probably variable. The data are insufficient.
- **Prevalence:**
  - Unknown. Only three patients have been described molecularly.
  - FinnGen states "around 300 Finns have it". It is unclear whether this means homozygotes or carriers, and it conflicts with the 15 homozygotes found in FinnGen.
  - FinnGen says the defect is "approximately 50 times more common in Finns than in other populations", with carriers concentrated in Kymenlaakso, the Helsinki region and Savo.
- **Founder effect:** rs201107107 is a Finnish-enriched allele, consistent with a founder effect.
- **Families:** FinnGen describes the index patients as "three French children".
- **Not reported:** consanguinity, sex ratio, anticipation, mosaicism.

---

## 10. Diagnostics

**Laboratory work-up for suspected severe IM.** These are standard tests, not disease-specific:
- EBV serology
- EBV PCR viral load
- Blood counts
- Liver enzymes
- Inflammatory markers
- Lymphocyte immunophenotyping

**Specialized functional tests (research)**
- IL-27RA surface staining on activated T cells.
- IL-27-induced pSTAT1/pSTAT3 by flow cytometry or Western blot.
- IL-27-enhanced TCR-driven proliferation assays.

**Anti-IL-27 autoantibody testing (research).** Worth considering in sporadic severe or chronic EBV cases as a phenocopy.

**Genetic testing**
- IL27RA is on IEI panels, including PanelApp Australia (Amber, moderate evidence) and Genomics England PanelApp ([GEL](https://panelapp.genomicsengland.co.uk/panels/398/gene/IL27RA/)).
- Exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing) is appropriate.
- CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.

**Differential diagnosis: other EBV-susceptibility IEIs**
- SH2D1A/XLP1
- XIAP/XLP2
- CD27, CD70, CD137 (TNFRSF9)
- ITK, MAGT1, RASGRP1, CTPS1, CORO1A
- These differ mainly by their frequent HLH and lymphoma (PMID 31942615).
- In contrast, IL-27RA deficiency has a benign outcome without lymphoma.

**Other differentials**
- Chronic active EBV, MONDO:0009194 (immunodeficiency 32B), noting that this term's label is "immunodeficiency 32B".
- Ordinary infectious mononucleosis, MONDO:0005810 (infectious mononucleosis).

**Screening:** no newborn or carrier screening exists.

---

## 11. Outcome / prognosis

- **Survival:** all three patients survived and were free of lymphoma or EBV+ lymphoproliferation at 6, 17 and 3 years of follow-up.
- **Outcome described as:** "favourable" (abstract), with "minimal treatment".
- **Morbidity:** prolonged hospitalised illness.
- **Long-term outcomes:** unknown. FinnGen notes the patients were followed "for only a few years".
- **Prognostic biomarkers:** none established.

---

## 12. Treatment

- **Specific treatments given to the patients:** not retrieved. The abstract reports only minimal treatment.
- **Supportive care for severe IM:** standard. Corticosteroids (NCIT:C2322, Corticosteroid) are used in severe IM generally; their use in these patients is not confirmed.
- **Escalation therapy for EBV lymphoproliferation or HLH in other EBV IEIs:**
  - NCIT:C1702 (Rituximab)
  - NCIT:C491 (Etoposide)
  - NCIT:C15431 (Hematopoietic Cell Transplantation)
  - None of these is documented as needed or used in IMD134. HSCT is not indicated, given the benign course.
- **Gene therapy, cell therapy, RNA therapy, clinical trials:** none.
- **Therapeutic concept:** "Inactivation of the IL-27 pathway could represent a new therapeutic avenue" against EBV-driven B-cell malignancies (Imagine). This is preclinical.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Vaccine:** no licensed EBV vaccine exists.
- **Genetic counseling (NCIT:C15240):** 25% recurrence risk for siblings of an affected child. Cascade testing of siblings is reasonable, and particularly relevant for Finnish-ancestry families (R446G).
- **Tertiary prevention:**
  - Monitor affected individuals during and after primary EBV infection.
  - Long-term lymphoma surveillance is uncertain, since none has been observed.
- **Behavioral and public-health measures:** none specific.

---

## 14. Other species / natural disease

- **Naturally occurring disease in animals:** none reported. No OMIA entry was retrieved.
- **EBV host range:** EBV infects humans only, so there is no direct animal equivalent of the disease.
- **Mouse ortholog:** Il27ra (WSX-1/TCCR) in NCBITaxon:10090 (Mus musculus). The NCBI Gene ID was not retrieved.

---

## 15. Model organisms

**Mouse Il27ra (WSX-1) knockouts**

| Study | Finding |
|---|---|
| Yoshida et al., *Immunity* 2001 (PMID 11672539) | WSX-1⁻/⁻ mice were "remarkably susceptible to *Leishmania major* infection" with impaired early IFN-γ. "WSX-1 is essential for the initial mounting of Th1 responses but dispensable for their maintenance." |
| Artis et al. 2004 (PMID 15067040) | The early WSX-1 requirement depends on IL-4. WSX-1⁻/⁻ mice control other protozoa. |
| Villarino et al., *Immunity* 2003;19:645–655 (PMID not retrieved) | Toxoplasma-infected WSX-1⁻/⁻ mice "develop a lethal, T cell-mediated inflammatory disease". This revealed IL-27R as an "antagonist of T cell-mediated immune hyperactivity". |
| Chronic toxoplasmosis | Severe CD4+ T-cell–dependent neuroinflammation with a prominent IL-17 response. |
| Anderson et al. (PMID 19748991) | More severe *L. major* lesions with IL-17+ CD4+ cells. |

**Phenotype recapitulation is poor.** Mice are not EBV hosts, and the knockouts mainly show IL-27's anti-inflammatory and regulatory roles rather than co-stimulation of CD8+ antiviral expansion. No humanized-mouse IL27RA/EBV model was found.

**Cellular models**
- Patient T cells and EBV-transformed B lymphoblastoid lines.
- IL27RA re-expression rescue.
- CRISPR-Cas9 IL27 knockout in EBV-B cells (PMID 39705573).

---

### Key references
- Martin E, Winter S, Garcin C, Tanita K, Hoshino A, … Latour S. Role of IL-27 in Epstein–Barr virus infection revealed by IL-27RA deficiency. *Nature* 2024;628:620–629. PMID 38509369; doi:10.1038/s41586-024-07213-6. [Nature](https://www.nature.com/articles/s41586-024-07213-6); [HAL copy](https://hal.science/hal-04790731v1/file/Martin_et_al_Nature_2024.pdf); [RePEc](https://ideas.repec.org/a/nat/nature/v628y2024i8008d10.1038_s41586-024-07213-6.html)
- Martin E, Latour S. L'interleukine 27 : un élément clé de la réponse immunitaire contre l'infection par le virus d'Epstein-Barr. *Med Sci (Paris)* 2024;40:982–985. PMID 39705573. [Link](https://www.medecinesciences.org/en/articles/medsci/full_html/2024/11/msc240233/msc240233.html)
- OMIM [*605350](https://omim.org/entry/605350) and [#621405](https://www.omim.org/entry/621405) (search excerpts)
- [MalaCards IMD134](https://malacards.org/card/immunodeficiency_134); [PanelApp AUS](https://panelapp-aus.org/panels/237/gene/IL27RA/); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/IL27RA/); [MARRVEL](https://marrvel.org/human/gene/9466)
- [IUIS 2024 IEI classification](https://rupress.org/jhi/article/1/1/e20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the); [JACI, monogenic landscape of infectious diseases](https://www.jacionline.org/article/S0091-6749(24)02411-4/fulltext)
- [FinnGen press release](https://finngen.fi/en/new-gene-defect-discovery-helps-unlock-mystery-severe-infectious-mononucleosis); [Institut Imagine (30 Jul 2025)](https://institutimagine.org/en/identification-new-key-player-immune-control-epstein-barr-virus-infection-1655); [GWAS Stories (22 Jun 2024)](https://www.gwasstories.com/p/epstein-barr-virus-and-il27-signaling)
- Tangye SG, Latour S. *Blood* 2020;135:644–655. PMID 31942615
- Devergne O, et al. *J Virol* 1996. PMID 8551575
- Yoshida H, et al. *Immunity* 2001;15:569–578. PMID 11672539
- Artis D, et al. 2004. PMID 15067040
- Anderson CF, et al. PMID 19748991
- Villarino A, et al. *Immunity* 2003;19:645–655

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

38 of 39 terms resolved to a current term; the rest could not be looked up either way.