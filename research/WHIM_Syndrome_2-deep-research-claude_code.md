---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T14:33:26.540878'
end_time: '2026-12-09T14:41:37.921057'
duration_seconds: 491.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: WHIM Syndrome 2
  mondo_id: MONDO:0030374
  category: Mendelian
  causal_genes: CXCR2
  omim_id: OMIM:619407
  synonyms: WHIMS2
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
  web_search_requests: 2
  num_turns: 1
  total_cost_usd: 1.2023639799999999
  session_id: ecb3f363-feda-4314-9608-ab8e33725360
  stop_reason: end_turn
  tool_calls: 108
  retrieval_calls: 108
  assistant_text_blocks: 4
citation_count: 11
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:41451234
  relevance_assessed: 20
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 4
  not_configured_terms:
  - EXT_ID:42292363
  - OMIM:619407
  - DOID:0060973
  - MGI:105303
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** WHIM Syndrome 2
- **MONDO ID:** MONDO:0030374 (if available)
- **Causal gene(s):** CXCR2
- **OMIM:** OMIM:619407
- **Synonyms:** WHIMS2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **WHIM Syndrome 2** covering all of the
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

Status: identity confirmed (OMIM 619407 = AR, biallelic CXCR2; Auer 2014 and Marin-Esteban 2021 are the key papers). Now pulling the primary abstracts, case series, and ontology IDs.

I've started a background fetch for the individual case reports: the Auer 2014 family, the 2024 report of three families, the 2026 infant and CRISPR letters, and the key mouse papers. I'm waiting for its results before writing the report.

Items 1 and 4 could not be read, and item 3's full text could not be read either. Items 2, 5 and 6 are done, and item 3 has its abstract. I did not retry any of the timed-out fetches beyond the single retry allowed.

**1. PMID 24777453 (Auer et al., Nat Genet 2014, PMC4050975): not read**
- The full-text fetch timed out ("No data for 30s") on the first attempt and again on the retry. I have no content from this paper.
- Secondary mention only: the 2024 Klimiankou paper (item 2) cites it as ref. 8, "Rare and low-frequency coding variants in CXCR2 and other genes are associated with hematological traits." It says that study reported a homozygous truncating CXCR2 variant (c.968delA) "associated with severe neutropenia and myelokathexis in two siblings." That is the citing paper's description, not my reading of Auer et al.
- Sending the same URL again may work if the endpoint recovers.

**2. PMID 39086298 (Klimiankou et al., Haematologica 2024;109(12):4140-4144; PMC11609805): read**
Title: "Expanding the genetic landscape of congenital neutropenia: CXCR2 mutations in three families revealed through whole exome sequencing." Read at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11609805/fullTextXML. Table 1 is an image and was not readable, so sex and ANC for some relatives are missing.

- **Patients and families:** Three families (A, B, C) from Crete, Greece, described as "three unrelated non-consanguineous families." Index cases:
  - II:1 (family A): age 30, homozygous.
  - II:4 (family B): diagnosed at 14, female ("She had a long history..."), compound heterozygous.
  - II:6 (family C): age 32, female, heterozygous.
  - Affected relatives: II:7 (brother of II:6) has chronic mild neutropenia. Family A's mother and two siblings had mild neutropenia (average ANC 1.5). The family B parents are carriers; their counts are in the unreadable table.
- **Variants** (transcript ENST00000318507.7):
  - c.431G>A, p.Arg144His: homozygous in II:1; heterozygous in II:4 and in relatives of all three families.
  - c.720_727del, p.Lys240AsnfsTer45: heterozygous in II:4 (compound with R144H) and in parent I:4.
  - R144H is classified "likely pathogenic" (PP3, PM2, PM5), with gnomAD allele frequency 0.002% and no homozygotes. K240fs is "likely pathogenic" (PVS1, PM2) and absent from gnomAD and ClinVar.
  - Quote: "Two variants have not been reported so far."
- **ANC:** II:1 average 0.3 x10^9/L; II:4 average 0.5; II:6 average 1.2.
- **Bone marrow:**
  - II:1: increased myeloid cells, myeloid:erythroid ratio about 7:1.
  - II:4: normal maturation, myeloid:erythroid 6:1.
  - No dysmorphic neutrophils suggestive of myelokathexis; no myelokathexis percentage given.
  - II:6 had no marrow study.
- **Infections:**
  - II:1: frequent upper respiratory and skin infections.
  - II:4: pharyngitis and bronchitis 1–3 times per year.
  - II:6: no recurrent infections.
- **Oral findings:** II:4 had recurrent oral ulcerations, more than 12 times per year. Gingivitis is not mentioned.
- **Lymphocytes and immunoglobulins:** Hypogammaglobulinemia was not seen in any patient. II:1 was positive for an anti-FcγRIIIb IgG autoantibody. No lymphocyte subset data were reported in the text.
- **Warts:** None. Quote: "none of the patients described in our study displayed any of the key clinical features related to WHIM syndrome."
- **Functional assays:**
  - Flow cytometry: surface CXCR2 is reduced in biallelic patients (II:1, II:4). Heterozygous parents in family B are intermediate. All family C heterozygotes are reduced, which the authors call a "mutant-dosage effect."
  - CXCL8 chemotaxis (5 and 20 nM, IncuCyte): impaired in II:1 and II:4 versus controls, which the authors read as loss of function.
  - Signaling was not tested.
- **Treatment and outcome:** II:1 responded to lenograstim 131.5 µg/day (2 µg/kg/day) every 3 days, with normal ANC and resolution of infections. Antibiotic and HSCT details are not reported.
- **Total known cases:** The paper gives no total. It says "To this date, there is only one report of CXCR2 deficiency with clinical features involving severe neutropenia." That refers to the French registry report (Marin-Esteban et al., ref. 3), which the authors describe as covering four patients.

**3. PMID 42292363 (Liu et al., Front Immunol 2026;17:1845797; PMC13259687): full text not read**
The full-text fetch timed out on the first attempt and again on the retry. The findings below come from the abstract, which is part of the metadata record (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42292363&format=json&resultType=core). Title: "Case Report: Novel CXCR2 compound heterozygous variants in an infant with neutropenia."
- Patient: 12-month-old Chinese boy, with neutropenia and repeated febrile respiratory illnesses from age 10 months.
- ANC during viral episodes: 0.13–0.44 x10^9/L. Hemoglobin and platelets normal.
- Lymphocyte subsets and immunoglobulins normal. Quote: "Lymphocyte subsets and immunoglobulin levels were normal."
- Variants (two novel): c.665delT, p.Val222GlyfsTer4 from the mother, and c.748A>C, p.Met250Leu from the father. Transcript and zygosity details are not in the abstract.
- Treatment: "He required intermittent courses of granulocyte colony-stimulating factor and broad-spectrum antibiotics." No doses or responses in the abstract.
- Not in the abstract: bone marrow, oral findings, warts, functional assays, HSCT, outcome, total case count.

**4. PMID 40874343 (Hinke et al., Haematologica 2026; PMC12862296): not read**
- The full-text fetch timed out on the first attempt and again on the retry. I have no content from this paper, including nothing on the CRISPR correction.
- Retrying later may work.

**5. Search: "CXCR2 and CXCR4 antagonistically regulate neutrophil trafficking" (Europe PMC, one hit): read**
- PMID 20516641, J Clin Invest 2010 Jul; 120(7):2423-2431.
- Full title: "CXCR2 and CXCR4 antagonistically regulate neutrophil trafficking from murine bone marrow." Authors: Eash KJ, Greenbaum AM, Gopalan PK, Link DC.
- Key sentence: "CXCR2 signaling is a second chemokine axis that interacts antagonistically with CXCR4" (verbatim, from the abstract).

**6. Search: Cacalano AND "IL-8 receptor" AND 1994 (Europe PMC, 23 hits): read**
- The target paper is PMID 8036519, Science 1994 Jul; 265(5172):682-684.
- Title: "Neutrophil and B cell expansion in mice that lack the murine IL-8 receptor homolog." First author: Cacalano G.
- Phenotype quote (verbatim, from the abstract): "These mice, although outwardly healthy, had lymphadenopathy, resulting from an increase in B cells, and splenomegaly"
- The paper is not open access in Europe PMC, so the abstract is the only text I have.
- The page also carried a model-generated summary that said this paper was absent. That summary is wrong: the record is in the verbatim text of the first part of the page.

Read URLs:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11609805/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42292363&format=json&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22CXCR2%20and%20CXCR4%20antagonistically%20regulate%20neutrophil%20trafficking%22&format=json&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Cacalano%20AND%20%22IL-8%20receptor%22%20AND%201994&format=json&resultType=core

# WHIM Syndrome 2 (WHIMS2; MONDO:0030374): research report

**Scope.** This report covers the disorder at MONDO:0030374 (WHIM syndrome 2) / OMIM:619407. Its cause is **biallelic loss-of-function variants in *CXCR2*** (HGNC:6027 (CXCR2); 2q35; previous symbol IL8RB). This is **not** classic WHIM syndrome (OMIM 193670), which is caused by heterozygous gain-of-function *CXCR4* variants.

**How sources were accessed.** Several sources could not be read:
- **Not read:** the OMIM entry, Orphanet (blocked by a browser check), ClinVar Miner (proxy refused), and full text of Auer 2014 (PMID 24777453) and Hinke 2026 (PMID 40874343). Both papers' full-text fetches timed out.
- **Read directly:** Marin-Esteban 2022 (full letter), Klimiankou 2024 (full text), Heusinkveld 2019 (review, partly read), Nguyen 2025 (abstract and methods), and the database records named below.
- **Abstract only:** Liu 2026, Eash 2010, Cacalano 1994.
- **Quotes are short.** The fetch tool limited quotes from most sites to about 125 characters, so quotes here are short exact fragments rather than full abstract sentences. Anything not quoted is paraphrased.

---

## 1. Disease information

**Overview.** WHIMS2 is an autosomal recessive chronic neutropenia caused by biallelic *CXCR2* loss of function.
- **Typical picture:** onset in childhood, recurrent oral, skin and respiratory infections, gingivitis and oral ulcers.
- **Bone marrow:** myelokathexis is variable and often absent.
- **What is usually missing:** warts, hypogammaglobulinemia and fixed lymphopenia, the other defining WHIM features.

**Definitions in structured databases**
- **Disease Ontology** (DOID:0060973, paraphrased): an autosomal recessive severe congenital neutropenia with early-childhood onset of recurrent oral, skin and respiratory infections and neutropenia. It is caused by "homozygous or compound heterozygous mutation in the CXCR2 gene". DO cites PMIDs 24777453, 34854278 and 40874343. ([DO](https://disease-ontology.org/term/DOID:0060973))
- **MedGen** (C5543622; OMIM-derived definition): opens "Autosomal recessive severe congenital neutropenia-13 (SCN13) is an immunologic disorder" and states it is "clinically and genetically distinct from WHIM syndrome (WHIMS; 193670)". ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5543622))

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0030374 (WHIM syndrome 2); exact synonym WHIMS2 | EBI OLS4 |
| OMIM | 619407 (gene: *CXCR2* 146928) | MedGen, PanelApp |
| DOID | DOID:0060973 ("severe congenital neutropenia 13") | DO |
| MedGen/UMLS | C5543622 (UID 1785594) | MedGen |
| Orphanet | **Not found.** The site was blocked and no ORPHA cross-reference appears in MedGen or DO | — |
| ICD-10/11, MeSH | **Not found** in any source retrieved | — |

**Synonyms:** WHIMS2; SCN13; Neutropenia, severe congenital, 13, autosomal recessive; "Warts, hypogammaglobulinemia, infections, and myelokathexis syndrome 2" (DO, MedGen).

**Naming conflict (lump/split call, flagged rather than resolved).** The same OMIM entry carries both "WHIM syndrome 2" (MONDO, PanelApp, MedGen title) and "SCN13" (DO label, MedGen definition). Most reported patients lack warts and hypogammaglobulinemia, and many lack myelokathexis:
- Marin-Esteban et al. found myelokathexis "in only patient 1 (P1)" of four.
- Klimiankou et al. found "none of the patients described in our study displayed any of the key clinical features related to WHIM syndrome."

The KB label should follow MONDO. The description should make clear that, for most cases, the entity is phenotypically an AR congenital neutropenia rather than a WHIM phenocopy.

**Data basis.** The data come from aggregated case reports and small series (about 10 patients), not from EHR or registry cohorts. The French Severe Chronic Neutropenia Registry contributed the Marin-Esteban series.

## 2. Etiology

- **Cause:** biallelic germline *CXCR2* loss-of-function variants (homozygous or compound heterozygous). The variant types reported are a whole-gene deletion, frameshifts and missense changes (Section 4).
- **Genetic risk:** as above. Heterozygous *CXCR2* missense variants are associated with lower white-cell counts at population level. Auer et al. 2014 (PMID 24777453; Nat Genet 46:629) ran an exome-array study in about 31,000 people (abstract paraphrased via Europe PMC).
- **Heterozygotes are inconsistent across reports:**
  - Marin-Esteban: "Parents were heterozygous carriers and their bloodcell counts were within normal ranges" (PMID 34854278).
  - Klimiankou: heterozygous *R144H* relatives had mild neutropenia, with an average ANC of about 1.5 ×10⁹/L in family A's mother and siblings (PMID 39086298).
  - Possible heterozygote effect is therefore a real open question, not settled.
- **Environmental risk factors, protective factors and gene–environment interactions:** none reported. The infection triggers are opportunistic consequences, not causes.

## 3. Phenotypes

Denominators are pooled from about 9 patients with biallelic variants and are approximate. They come from Auer 2014 (n=2, via secondary sources), Marin-Esteban 2022 (n=4), Klimiankou 2024 (n=2) and Liu 2026 (n=1). Hinke 2026 was not read.

| Phenotype | HPO | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Neutropenia (chronic) | HP:0001875 (Decreased total neutrophil count); HP:0410252 (Persistently decreased total neutrophil count) | Infancy to childhood (10 months in Liu; childhood in Marin-Esteban; the Klimiankou index case diagnosed at 14) | All patients. Severity ranges from profound (Marin-Esteban: "profound neutropenia") to moderate. ANC 0.3 and 0.5 ×10⁹/L in the Klimiankou biallelic cases; 0.13–0.44 ×10⁹/L in Liu | PMIDs 34854278, 39086298, 42292363 |
| Myelokathexis | HP:0031160 (Myelokathexis) | — | **Variable.** Present in the Auer siblings (Heusinkveld review: "presented with myelokathexis and recurrent infections"). In Marin-Esteban, 1 of 4 (P1, the null deletion; "affected 35% of myeloid cells"). In Klimiankou, 0 of 2 | PMIDs 31313072, 34854278, 39086298 |
| Myeloid hyperplasia | HP:0031020 (Bone marrow hypercellularity) | — | Myeloid-to-erythroid ratio about 7:1 and 6:1 in the Klimiankou cases | PMID 39086298 |
| Gingivitis | HP:0000230 (Gingivitis) | Childhood | Recurrent in the Marin-Esteban series | PMID 34854278 |
| Oral ulcers / stomatitis | HP:0000155 (Oral ulcer); HP:0010280 (Stomatitis) | Childhood | Marin-Esteban series; Klimiankou II:4 had more than 12 episodes per year | PMIDs 34854278, 39086298 |
| Recurrent respiratory infections | HP:0002205 (Recurrent respiratory infections) | From 10 months (Liu) | Liu; Klimiankou (II:1, II:4) | PMIDs 42292363, 39086298 |
| Recurrent skin infections | HP:0001581 (Recurrent skin infections) | — | Klimiankou II:1 | PMID 39086298 |
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | — | Present in the Auer siblings. Marin-Esteban: patients "did not experience severe recurrent bacterial infections" | PMIDs 31313072, 34854278 |
| Lymphopenia | HP:0001888 (Decreased total lymphocyte count) | — | Only "transient episodes of lymphopenia" (Marin-Esteban). Normal in Liu | PMIDs 34854278, 42292363 |
| Immunoglobulins | — | — | **No hypogammaglobulinemia** in any series. Marin-Esteban reported *raised* IgG and/or IgA (paraphrased) | PMIDs 34854278, 39086298, 42292363 |
| Warts / HPV disease | — | — | Absent in all reports ("No papilloma virus-induced warts, neoplasia or syndromic features") | PMID 34854278 |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — | DO, PanelApp |

- **Course:** stable and lifelong. No progression to MDS/AML has been reported, but follow-up is short and this is not evidence of absent risk.
- **Quality of life:** no instrument-based data exist. The burden comes mainly from oral ulcers, gingival disease and infection frequency.
- **Pediatric framing:** onset is in infancy to childhood. One adult with a heterozygous variant (Klimiankou II:6, ANC 1.2) had no infections, which points to a possible milder heterozygous phenotype.

## 4. Genetic and molecular information

**Gene.** *CXCR2* (HGNC:6027). Location 2q35; OMIM 146928; NCBI Gene 3579; Ensembl ENSG00000180871; aliases CMKAR2 and CD182 (HGNC REST).

**Gene-level curation.** Genomics England PanelApp lists *CXCR2* as **Green** (high evidence) as of 3 May 2024, with biallelic inheritance, on panels 398 (primary immunodeficiency) and 519 (cytopenia). It had been Red in 2021, when the note read "Only a single family with variants in this gene and WHIM syndrome described to date," and Amber in October 2023. ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/CXCR2/)) **No ClinGen gene–disease validity assertion was found** (not specifically searched; this is a gap).

**Reported variants**

| Variant | Type | Zygosity / patients | Classification | Source |
|---|---|---|---|---|
| NM_001557.4: c.968del, p.(His323fs). Also written p.H323fs329X / c.968delA | Frameshift, distal C-terminal tail | Homozygous; two siblings (Slovenia) | ClinVar listing (ClinVar Miner search snippet only; ClinVar record not read) | PMID 24777453; review PMID 31313072 |
| 13.4-kb deletion at 2q35 removing only *CXCR2* | Whole-gene deletion (null) | Homozygous; Marin-Esteban P1 | — | PMID 34854278 |
| p.Arg144Cys | Missense | Homozygous; P2 | — | PMID 34854278 |
| p.Arg212Trp | Missense | Homozygous; P3 (the paper also says "Arg184 in P3", an internal inconsistency) | — | PMID 34854278 |
| p.Arg212 / p.Arg289 (p.Arg289Cys) | Missense | Compound heterozygous; P4 | — | PMID 34854278 |
| ENST00000318507.7: c.431G>A, p.Arg144His | Missense | Homozygous in Klimiankou II:1; heterozygous in relatives | Likely pathogenic per authors (PP3, PM2, PM5); gnomAD 0.002%, no homozygotes | PMID 39086298 |
| ENST00000318507.7: c.720_727del, p.Lys240AsnfsTer45 | Frameshift | Compound heterozygous with R144H; Klimiankou II:4 | Likely pathogenic per authors (PVS1, PM2); absent from gnomAD | PMID 39086298 |
| c.665delT, p.Val222GlyfsTer4 (maternal) + c.748A>C, p.Met250Leu (paternal) | Frameshift + missense | Compound heterozygous; Liu infant | — | PMID 42292363 (abstract) |
| Unknown novel variant | — | — | — | Hinke 2026, PMID 40874343 (**not read**) |

- **Recurrence at Arg144:** Arg144Cys (France) and Arg144His (Crete) affect the same residue. This was observed across papers; the authors drew no conclusion from it, so treat it as an observation only.
- **Origin:** all variants are germline.
- **Functional consequence:** loss of function, with no dominant-negative effect demonstrated. Evidence:
  - Surface CXCR2 is absent on P1 neutrophils and intermediate in the heterozygous mother.
  - CXCL8 chemotaxis was "drastically reduced (up to 86%)" for P1 and "more weakly lowered (up to 59%)" for P3 (PMID 34854278).
  - Klimiankou showed reduced surface CXCR2 and impaired CXCL8 chemotaxis, with a "mutant-dosage effect" in heterozygotes (PMID 39086298).
  - Auer et al.: the frameshift abolished ligand-induced signalling and chemotaxis (abstract paraphrased).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported, apart from the 13.4-kb deletion.

## 5. Environmental information

Not applicable as causes. Infections are consequences. No lifestyle or toxin factors have been reported.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic *CXCR2* LoF variants (null deletion, frameshift, or destabilizing missense) **lead to** absent or reduced surface CXCR2 on neutrophils (shown by flow cytometry in PMIDs 34854278 and 39086298).
2. Loss of CXCR2 **results in** loss of CXCL8 (IL-8) and other ELR⁺ CXC chemokine signalling through the G-protein-coupled receptor. Chemotaxis to CXCL8 is impaired in patient cells (shown ex vivo). Residual migration is CXCR1-dependent: it was not blocked by the CXCR2 inhibitor SB265610 (Marin-Esteban; the CXCR1 attribution is the authors' suggestion).
3. In bone marrow, CXCR2 normally counterbalances CXCR4–CXCL12 retention ("CXCR2 signaling is a second chemokine axis that interacts antagonistically with CXCR4"; Eash 2010, PMID 20516641; **mouse**). Loss of CXCR2 therefore **leads to** unopposed CXCR4 retention of mature neutrophils in marrow (*inferred for humans* from the mouse data and the shared phenotype with CXCR4 gain of function; supported by the pharmacologic mouse model, PMID 41451234).
4. Marrow retention **results in** peripheral neutropenia with myeloid hyperplasia (high myeloid-to-erythroid ratio) and, in some patients, myelokathexis. Retained neutrophils may age or apoptose in the marrow (*inferred*; apoptosis not tested in patients).
   - **Branch:** myelokathexis was seen with the null and C-terminal frameshift alleles, but in only 1 of 4 Marin-Esteban patients and in none of the Klimiankou patients. Whether genotype determines this (residual missense function versus null) is *unproven*.
5. Reduced circulating neutrophils plus impaired chemokine-directed migration to tissues **lead to** mucosal infection susceptibility: gingivitis, oral ulcers, and respiratory and skin infections.
6. CXCR2 loss is specific to neutrophils, unlike CXCR4 gain of function, which also affects B cells and lymphocyte trafficking. This **explains** (*inferred*) why B-cell lymphopenia, hypogammaglobulinemia and HPV disease are absent. CXCR4 surface expression was normal in patient cells (PMID 34854278).

**Ontology terms**
- **Processes:** GO:0030593 (neutrophil chemotaxis); GO:1990266 (neutrophil migration); GO:0071621 (granulocyte chemotaxis); GO:0070098 (chemokine-mediated signaling pathway); GO:0007186 (G protein-coupled receptor signaling pathway)
- **Molecular function:** GO:0004918 (interleukin-8 receptor activity)
- **Component:** GO:0005886 (plasma membrane)
- **Cell types:** CL:0000775 (neutrophil); CL:0000096 (mature neutrophil); CL:0011114 (segmented neutrophil of bone marrow); CL:0000580 (neutrophilic myelocyte)
- **No GO term was found for "neutrophil mobilization"** (OLS returned no match).

**Omics, single-cell, CRISPR screens:** none reported. Hinke 2026 describes CRISPR/Cas9 correction of the variant (title only; content not retrieved).

## 7. Anatomical structures

- **Primary sites:** UBERON:0002371 (bone marrow) and UBERON:0000178 (blood).
- **Secondary sites:** UBERON:0001828 (gingiva), oral mucosa, UBERON:0002048 (lung)/respiratory tract, and skin.
- **Subcellular:** GO:0005886 (plasma membrane), where the receptor sits.
- **Laterality:** not applicable.

## 8. Temporal development

- **Onset:** infancy to childhood (from 10 months in Liu; childhood in Marin-Esteban). Some patients are diagnosed later, at 14 years (Klimiankou II:4) or as adults (II:1, age 30), possibly reflecting milder disease.
- **Course:** chronic, stable and lifelong. No staging exists.
- **Remission:** none is spontaneous. ANC normalizes with G-CSF treatment (Section 12).

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007). Consanguinity was present in Marin-Esteban P1–P3 ("consistent with the reported consanguinity of these pedigrees"). The Cretan families were "non-consanguineous", yet II:1 was homozygous for R144H. Whether this is a local founder allele is *unassessed* (my inference, not the authors').
- **Prevalence:** estimated at "less than 1 in 1,000,000" (Nguyen 2025, PMID 41451234). This figure comes from an industry-funded paper and is not registry-derived.
- **Case count:** Nguyen 2025 states "To date, nine cases have been documented in the literature". The Liu 2026 infant would make about 10 (my count; Hinke's patient number is unverified).
- **Penetrance and expressivity:** expressivity is variable (myelokathexis present or absent; ANC profound to moderate). Heterozygote penetrance for mild neutropenia is contested (Section 2).
- **Ancestry and geography reported:** Slovenia, France, Greece (Crete), China, plus Denmark presumably for Hinke/Mogensen (*inferred from author affiliation, not verified*).
- **Sex ratio:** no data.

## 10. Diagnostics

**Laboratory tests**
- Serial CBC/ANC.
- Bone marrow aspirate looking for myelokathexis (hypersegmented, pyknotic neutrophils) and the myeloid-to-erythroid ratio.
- Lymphocyte subsets and immunoglobulins, which are useful *to distinguish* WHIMS2 from CXCR4-WHIM.
- Anti-neutrophil antibodies: autoimmune neutropenia is the key alternative diagnosis. Klimiankou II:1 was positive for anti-FcγRIIIb IgG, so a positive result does not exclude WHIMS2.

**Functional tests (research setting):** neutrophil surface CXCR2 by flow cytometry and CXCL8-directed chemotaxis.

**Genetic testing**
- Congenital neutropenia or inborn-error-of-immunity panels that include *CXCR2* (PanelApp Green), or exome/genome sequencing. The Klimiankou and Auer cases were found by exome analysis.
- Copy-number analysis is required: one case was a 13.4-kb whole-gene homozygous deletion, which sequencing-only panels can miss.

**Differential diagnosis**
- **WHIM syndrome 1 (*CXCR4* gain of function):** AD; warts, hypogammaglobulinemia and B lymphopenia; myelokathexis in more than 95% (Heusinkveld: "Greater than 95% of genotyped myelokathexis cases have CXCR4 mutations").
- **Others:** *ELANE* and *HAX1* congenital neutropenia, cyclic neutropenia, autoimmune neutropenia of infancy, ethnic/benign neutropenia, and GATA2 deficiency.
- **Pediatric point:** autoimmune neutropenia of infancy fits the same age window and phenotype, as in the Liu infant (10–12 months).

**Diagnostic criteria:** none published.

**Screening:** no newborn screening. Cascade carrier testing in families is reasonable (inference).

## 11. Outcome and prognosis

- **Mortality:** no deaths reported. No survival data exist.
- **Morbidity:** recurrent oral ulcers, gingivitis and periodontal disease, and respiratory and skin infections. Marin-Esteban reported no severe recurrent bacterial infections.
- **Leukemic transformation:** none reported, but follow-up is short. This is a gap, not reassurance.
- **Prognostic factors:** none defined. Genotype (null versus missense) is a possible but untested predictor of myelokathexis.

## 12. Treatment

**G-CSF** (NCIT:C26078 (Granulocyte Colony-Stimulating Factor); NCIT:C1474 (Filgrastim))
- Klimiankou II:1 received lenograstim 2 µg/kg/day every 3 days. ANC normalized and infections resolved (PMID 39086298).
- The Liu infant "required intermittent courses of granulocyte colony-stimulating factor and broad-spectrum antibiotics" (PMID 42292363).

**Antibiotics:** treatment of infections; prophylaxis per neutropenia practice (NCIT:C51993 (Antibiotic Prophylaxis)). No prophylaxis data are specific to WHIMS2.

**CXCR4 antagonists** (NCIT:C126660 (Mavorixafor); CHEBI:138865 (AMD 070), a synonym for mavorixafor; NCIT:C1777 (Plerixafor); CHEBI:125354 (plerixafor))
- **No human data** in WHIMS2.
- **Mouse only (PMID 41451234):** CXCR2 was blocked pharmacologically with navarixin in BALB/c mice, which "recapitulated multiple phenotypic features". Oral CXCR4 antagonism "can effectively correct blood and BM neutrophil abnormalities" and "ameliorated the severity of pneumonia".
- The work was funded by X4 Pharmaceuticals, the maker of mavorixafor, and several authors are employees or shareholders. Mechanistically plausible (Section 6, step 3), but unproven in patients.

**HSCT** (NCIT:C15431 (Hematopoietic Cell Transplantation)): no reported use.

**Gene editing:** CRISPR/Cas9 correction was reported by Hinke 2026 (PMID 40874343). Its content was not retrieved, and from the title it appears to be ex vivo or cell-level only.

**Clinical trials:** none found that are specific to *CXCR2* deficiency (ClinicalTrials.gov was not searched; this is a gap).

**Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options (carrier testing for at-risk relatives; prenatal or preimplantation testing once familial variants are known). This is general AR counselling inference, not WHIMS2-specific guidance.
- **Tertiary prevention:** dental and periodontal care, prompt evaluation of fever, G-CSF to keep ANC up, and vaccination per neutropenia norms. These are inferred from congenital neutropenia practice; no WHIMS2 guideline exists.

## 14. Other species

- **Orthologs:** mouse *Cxcr2* (MGI:105303; NCBI Gene 12765) in NCBITaxon:10090 (Mus musculus).
- **Key difference:** mice lack a CXCL8 homologue (noted by Marin-Esteban).
- **Naturally occurring animal disease:** none found (OMIA not searched).

## 15. Model organisms

**Cxcr2 knockout mouse** (Cacalano 1994, PMID 8036519)
- "These mice, although outwardly healthy, had lymphadenopathy, resulting from an increase in B cells, and splenomegaly".
- The knockout shows neutrophilia, the *opposite* of the human neutropenia. Mice reared under non-gnotobiotic conditions are reported to have adverse effects (Garcia 2024, PMID 39478033; title only).
- This makes the germline knockout a poor phenocopy, possibly because of compensatory inflammation or housing effects (inference).

**Bone marrow chimera model** (Eash 2010, PMID 20516641): established the CXCR2–CXCR4 antagonism that governs neutrophil release from marrow.

**Pharmacologic CXCR2 LoF model** (navarixin in BALB/c; PMID 41451234)
- Reproduces neutropenia, a raised myeloid-to-erythroid ratio, myelokathexis-like neutrophils and susceptibility to pneumococcal pneumonia.
- Limits: acute and pharmacologic rather than genetic, and industry-sponsored.

**Patient-derived cells:** CRISPR correction (Hinke 2026; not read).

---

### Key primary sources
- Auer PL … Lettre G. *Nat Genet* 2014;46:629–634. PMID 24777453, doi:10.1038/ng.2962 (primary; full text not read)
- Marin-Esteban V … Bellanné-Chantelot C. *Haematologica* 2022;107:765–769. PMID 34854278, doi:10.3324/haematol.2021.279254 (primary case series) — https://haematologica.org/article/view/10467
- Klimiankou M et al. *Haematologica* 2024;109:4140–4144. PMID 39086298 (primary case series; PMC11609805)
- Liu et al. *Front Immunol* 2026;17:1845797. PMID 42292363 (case report; abstract only)
- Hinke DM … Mogensen TH. *Haematologica* 2026;111:738–744. PMID 40874343, doi:10.3324/haematol.2025.288111 (**not read**)
- Heusinkveld LE et al. *J Clin Immunol* 2019;39:532–556. PMID 31313072 (review) — https://pmc.ncbi.nlm.nih.gov/articles/PMC6698215
- Nguyen CH … Johnson R. *Front Immunol* 2025;16:1658987. PMID 41451234 (mouse; industry-funded) — https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2025.1658987/full
- Eash KJ et al. *J Clin Invest* 2010;120:2423–2431. PMID 20516641 (mouse)
- Cacalano G et al. *Science* 1994;265:682–684. PMID 8036519 (mouse)
- Databases: [Disease Ontology DOID:0060973](https://disease-ontology.org/term/DOID:0060973); [MedGen C5543622](https://www.ncbi.nlm.nih.gov/medgen/C5543622); [PanelApp CXCR2](https://panelapp.genomicsengland.co.uk/panels/398/gene/CXCR2/); [MGI](https://www.informatics.jax.org/disease/OMIM:619407); EBI OLS4; HGNC REST
- Not used in the content above: Geier 2022 (PMID 35947323) is a CXCR4-WHIM cohort and holds no *CXCR2* data.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41451234` *(abstract only)*: "less than 1 in 1,000,000"
  - Text part not found as substring: 'less than 1 in 1,000,000' (note: only abstract available for PMID:41451234, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:42292363` (3 mentions)
- `OMIM:619407` (3 mentions)
- `DOID:0060973` (6 mentions), reported as "severe congenital neutropenia 13"
- `MGI:105303` (1 mention)

37 of 42 terms resolved to a current term; the rest could not be looked up either way.