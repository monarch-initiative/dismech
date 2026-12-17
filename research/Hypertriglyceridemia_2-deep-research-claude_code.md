---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-12T03:48:12.459865'
end_time: '2026-12-12T03:53:13.344081'
duration_seconds: 300.88
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypertriglyceridemia 2
  mondo_id: MONDO:0859149
  category: Mendelian
  causal_genes: CREB3L3
  omim_id: OMIM:619324
  synonyms: HYTG2; CREB3L3-related hypertriglyceridemia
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
  web_search_requests: 5
  num_turns: 13
  total_cost_usd: 0.9833584750000001
  session_id: 622d4be1-9926-4896-8f56-df99af5039b1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 78
  retrieval_calls: 76
  assistant_text_blocks: 4
citation_count: 9
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 22
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  not_configured: 1
  not_configured_terms:
  - OMIM:619324
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypertriglyceridemia 2
- **MONDO ID:** MONDO:0859149 (if available)
- **Causal gene(s):** CREB3L3
- **OMIM:** OMIM:619324
- **Synonyms:** HYTG2; CREB3L3-related hypertriglyceridemia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypertriglyceridemia 2** covering all of the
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

Status: I've found the main CREB3L3 papers (the 2011 Nature Medicine paper, Dron 2020, case reports, and mouse models). Next I'm pulling the abstracts and ontology IDs.

The efetch call returned all 16 records, but I can't reproduce the full abstracts verbatim. This source is not on the preapproved list, so I can quote at most 125 characters from each abstract. Each excerpt below is an exact quote of 125 characters or fewer. The complete abstracts are at the efetch URL, which you can query directly. Page 3 of the search loaded and is listed below.

**Efetch records (16 PMIDs; title, journal and year from the record)**

1. **21666694**: "The transcription factor cyclic AMP-responsive element-binding protein H regulates triglyceride metabolism." Nat Med. 2011. Excerpt: "CREB-H-deficient mice showed hypertriglyceridemia secondary to inefficient triglyceride clearance"
2. **32580631**: "Loss-of-Function CREB3L3 Variants in Patients With Severe Hypertriglyceridemia." Arterioscler Thromb Vasc Biol. 2020. Excerpt: "rare variants in a noncanonical gene for triglyceride metabolism, namely CREB3L3, contribute significantly"
3. **26427795**: "Novel CREB3L3 Nonsense Mutation in a Family With Dominant Hypertriglyceridemia." Arterioscler Thromb Vasc Biol. 2015. Excerpt: "We have identified a novel pathogenic mutation in CREB3L3 gene in a family with dominant hypertriglyceridemia"
4. **29954705**: "Co-occurrence of heterozygous CREB3L3 and APOA5 nonsense variants and polygenic risk in a patient with severe hypertriglyceridemia exacerbated by estrogen administration." J Clin Lipidol. 2018. Excerpt: "likely caused by double heterozygosity of a known pathogenic APOA5 nonsense variant (p.Q275X)"
5. **39562229**: "Hypertriglyceridemia-induced acute pancreatitis in pregnancy associated with CREB3L3 mutation." J Clin Lipidol. 2025. Excerpt: "Genetic testing revealed a heterozygous variant in the CREB3L3 gene predisposing to severe hypertriglyceridemia."
6. **43150325**: "CREB3L3 associated severe hypertriglyceridemia: targeted NGS identification of a novel truncating variant and systematic review." Orphanet J Rare Dis. 2026. Excerpt: "This study reports the first association of the CREB3L3 c.271G > T (p.Glu91Ter) variant with severe HTG"
7. **42746246**: "A novel homozygous CREB3L3 variant associated with severe hypertriglyceridaemia: a case report." Eur Heart J Case Rep. 2026. Excerpt: "This case supports a causal role for biallelic CREB3L3 loss-of-function variants in severe HTG"
8. **40449732**: "Creb3l3 deficiency promotes intestinal lipid accumulation and alters ApoB-containing lipoprotein kinetics." J Lipid Res. 2025. Excerpt: "creb3l3 is essential for regulating postprandial lipid flux in enterocytes"
9. **27291420**: "Hyperlipidemia and hepatitis in liver-specific CREB3L3 knockout mice generated using a one-step CRISPR/Cas9 system." Sci Rep. 2016. Excerpt: "LKO mice exhibited hypercholesterolemia in contrast to hypocholesterolemia in global KO mice."
10. **34491909**: "CREBH normalizes dyslipidemia and halts atherosclerosis in diabetes by decreasing circulating remnant lipoproteins." J Clin Invest. 2021. Excerpt: "CREBH acts through an APOE-dependent pathway to increase hepatic clearance of remnant lipoproteins"
11. **36649378**: "A hepatokine derived from the ER protein CREBH promotes triglyceride metabolism by stimulating lipoprotein lipase activity." Sci Signal. 2023. Excerpt: "CREBH-C administration promoted plasma triglyceride clearance and partitioning into peripheral tissues"
12. **22135386**: "Excess of rare variants in non-genome-wide association study candidate genes in patients with hypertriglyceridemia." Circ Cardiovasc Genet. 2012. Excerpt: "a significant accumulation of rare genetic variants in non-GWAS candidate genes among patients with polygenic HTG"
13. **30385734**: "Dietary protein restriction reduces circulating VLDL triglyceride levels via CREBH-APOA5-dependent and -independent mechanisms." JCI Insight. 2018. Excerpt: "4-6 weeks of reduced protein intake (7%-9% of calories) decreased VLDL particle number"
14. **22262056**: "The role of CREB-H transcription factor in triglyceride metabolism." Curr Opin Lipidol. 2012. Excerpt: "In liver and small intestine, CREB-H induces LPL coactivators, Apoa4, Apoa5, and Apoc2"
15. **42907354**: "Genetic Characterization of Familial and Multifactorial Chylomicronemia in Taiwanese Patients with Severe Hypertriglyceridemia." J Atheroscler Thromb. 2026 (online ahead of print). Excerpt: "WES-based genetic testing helps define the genetic architecture of FCS and MCS"
16. **41099101**: "Contemporary Management of Familial and Multifactorial Chylomicronemia Syndromes in Italy: Insights From the National LIPIGEN Registry." Arterioscler Thromb Vasc Biol. 2025. Excerpt: "Lomitapide and volanesorsen provide better triglyceride control, yet only one-third of FCS were treated"

**Search page 3** (https://pubmed.ncbi.nlm.nih.gov/?term=CREB3L3+hypertriglyceridemia&page=3, HTTP 200). This is the last page, and results 1-26 are now all listed.

21. 27582413, Glucagon regulates hepatic lipid metabolism via cAMP and Insig-2 signaling: implication for the pathogenesis of hypertriglyceridemia and hepatic steatosis, 2016
22. 27230129, Low-Density Lipoprotein Receptor Signaling Mediates the Triglyceride-Lowering Action of Akkermansia muciniphila in Genetic-Induced Hyperlipidemia, 2016
23. 24424044, Liver-enriched transcription factor CREBH interacts with peroxisome proliferator-activated receptor α to regulate metabolic hormone FGF21, 2014
24. 26007286, Activation of hepatic CREBH and Insig signaling in the anti-hypertriglyceridemic mechanism of R-α-lipoic acid, 2015
25. 22989885, Activation of cannabinoid receptor type 1 (Cb1r) disrupts hepatic insulin receptor signaling via cyclic AMP-response element-binding protein H (Crebh)-mediated induction of Lipin1 gene, 2012
26. 22095841, Endoplasmic reticulum-tethered transcription factor cAMP responsive element-binding protein, hepatocyte specific, regulates hepatic lipogenesis, fatty acid oxidation, and lipolysis upon metabolic stress in mice, 2012

**URLs read:**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21666694,32580631,26427795,29954705,39562229,43150325,42746246,40449732,27291420,34491909,36649378,22135386,30385734,22262056,42907354,41099101&rettype=abstract&retmode=text
- https://pubmed.ncbi.nlm.nih.gov/?term=CREB3L3+hypertriglyceridemia&page=3

I fetched the four new PMIDs (22095841, 24424044, 29738435, 34579081) from the efetch URL and used the earlier efetch text for the other 16. Each entry below is my paraphrase, with one exact quote of 125 characters or fewer for the key sentence. Where the abstract does not give a requested item, I say so.

**1. PMID 21666694**, Lee JH et al., Nat Med 2011
- CREB-H knockout mice were hypertriglyceridemic. The cause was inefficient LPL-mediated triglyceride clearance, with lower Apoc2, Apoa4 and Apoa5 and higher Apoc3, an LPL inhibitor.
- Several nonsynonymous CREB3L3 mutations in humans with extreme hypertriglyceridemia produced hypomorphic or nonfunctional protein. No variant names, patient numbers or TG values are given.
- Key quote: "CREB-H-deficient mice showed hypertriglyceridemia secondary to inefficient triglyceride clearance"

**2. PMID 32580631**, Dron JS et al., Arterioscler Thromb Vasc Biol 2020
- Targeted sequencing of 69 metabolism genes in 265 European-descent patients with severe HTG (at least 10 mmol/L or 885 mg/dL) and 477 normolipidemic controls.
- Rare heterozygous loss-of-function CREB3L3 variants were far more common in patients: odds ratio 20.2 (95% CI 1.11-366.1; P=0.03). Carrier counts, variant names, inheritance and pancreatitis are not given.
- Key quote: "rare variants in a noncanonical gene for triglyceride metabolism, namely CREB3L3, contribute significantly"

**3. PMID 26427795**, Cefalù AB et al., Arterioscler Thromb Vasc Biol 2015
- Autosomal dominant family. The novel variant is a frameshift in exon 3, c.359delG (p.K120fsX20), predicted to give a nonfunctional truncated protein.
- The proband had TG up to 1300 mg/dL (14.68 mmol/L). Her brother had up to 1600 mg/dL (18.06 mmol/L). Her father had a history of moderate HTG.
- Heterozygotes had a severe phenotype later in life. The proband and brother responded to diet and a hypotriglyceridemic drug, which the abstract does not name.
- A 13-year-old carrier daughter was normotriglyceridemic, which suggests variable penetrance. The abstract notes that only four kindreds with two nonsense variants (245fs and W46X) had been reported before.
- Key quote: "We have identified a novel pathogenic mutation in CREB3L3 gene in a family with dominant hypertriglyceridemia"

**4. PMID 29954705**, Wójcik C et al., J Clin Lipidol 2018
- One 36-year-old woman, doubly heterozygous for a known APOA5 nonsense variant (p.Q275X) and a novel CREB3L3 nonsense variant (p.C296X), on a background of strong polygenic risk.
- Oral estradiol (2 mg twice daily for 2 weeks, as part of an IVF protocol) worsened her TG and caused eruptive xanthomata. TG and xanthomata returned to baseline after the hormones were stopped, and the pregnancy ended.
- She then took eicosapentaenoic acid ethyl ester plus gemfibrozil, which cut TG about 80%. She continued it through a later pregnancy that ended in the birth of healthy twins at term. Absolute TG values and pancreatitis are not given.
- Key quote: "likely caused by double heterozygosity of a known pathogenic APOA5 nonsense variant (p.Q275X)"

**5. PMID 39562229**, Gurevitz C et al., J Clin Lipidol 2025
- A 40-year-old woman at 35 weeks gestation had TG above 5000 mg/dL and acute pancreatitis.
- She was managed with NPO, IV insulin and peripheral parenteral nutrition. Preeclampsia developed, and she was delivered at 36 weeks.
- Genetic testing found a heterozygous CREB3L3 variant, which the abstract does not name. Postpartum low-fat diet and exercise significantly improved her lipids. No fibrate or omega-3 is mentioned.
- Key quote: "Genetic testing revealed a heterozygous variant in the CREB3L3 gene predisposing to severe hypertriglyceridemia."

**6. PMID 43150325**, Ain Q et al., Orphanet J Rare Dis 2026
- Pakistani family. The 25-year-old male proband had fasting TG of 1300 mg/dL (14.7 mmol/L). The variant is NM_032607.3:c.271G>T (p.Glu91Ter) in exon 3, absent from ClinVar.
- Fenofibrate plus diet cut TG by 33.5%.
- Relatives: the father carried the variant in a mosaic state (29% allele fraction). He had HTG, triple-vessel coronary disease and prior bypass surgery. The asymptomatic sister also carried it.
- Systematic review (PRISMA): 24 previously reported cases, with variable TG (mild to severe HTG). Acute pancreatitis in 3 cases (12.5%).
- Key quote: "This study reports the first association of the CREB3L3 c.271G > T (p.Glu91Ter) variant with severe HTG"

**7. PMID 42746246**, Kalkan I et al., Eur Heart J Case Rep 2026
- A 33-year-old woman with peak TG of 11.4 mmol/L, BMI 39 kg/m2 and fat mass 48.6%, with no secondary causes.
- Imaging showed hepatosplenomegaly without steatosis or fibrosis. A post-heparin test suggested impaired TG clearance.
- The variant is a novel homozygous nonsense change, c.1069C>T (p.Arg357*). A heterozygous relative had hypercholesterolemia.
- The treatment used is not stated. The authors argue that biallelic loss-of-function variants cause severe HTG and that obesity strongly modulates expression.
- Key quote: "This case supports a causal role for biallelic CREB3L3 loss-of-function variants in severe HTG"

**8. PMID 40449732**, Sweeney DW et al., J Lipid Res 2025
- Zebrafish double mutants lacking both creb3l3a and creb3l3b. Intestinal apoC2 and apoA4 were significantly reduced.
- Two lipoprotein reporter lines showed similar total lipoprotein levels but impaired lipoprotein turnover. The intestines had more and larger enterocyte lipid droplets.
- Plasma TG, LPL activity and steatosis as a liver phenotype are not reported. There are no human data.
- Key quote: "creb3l3 is essential for regulating postprandial lipid flux in enterocytes"

**9. PMID 27291420**, Nakagawa Y et al., Sci Rep 2016
- Liver-specific (LKO) and intestine-specific (IKO) Creb3l3 knockout mice were made with one-step CRISPR/Cas9.
- Both LKO and global knockout mice were hypertriglyceridemic. LKO mice were hypercholesterolemic, while global knockouts were hypocholesterolemic. LKO mice had higher hepatic Srebf2 and its targets.
- IKO mice did not differ from floxed controls. On a methionine-choline-deficient diet, LKO mice had severe liver injury, a model for NASH.
- Key quote: "LKO mice exhibited hypercholesterolemia in contrast to hypocholesterolemia in global KO mice."

**10. PMID 34491909**, Shimizu-Albergine M et al., J Clin Invest 2021
- In a type 1 diabetes mouse model, greater hepatic CREBH expression normalized raised plasma TG and cholesterol.
- The remnant lipoproteins were enriched in APOE and depleted of APOC3, which fits increased hepatic clearance.
- The effect did not depend on LPL, since LPL-deficient mice also responded. It did depend on APOE, since Apoe-/- mice did not respond.
- Humans with CREB3L3 loss-of-function mutations had more remnant lipoproteins lacking APOE. Hepatic CREBH prevented diabetes-accelerated atherosclerosis. No patient numbers are given.
- Key quote: "CREBH acts through an APOE-dependent pathway to increase hepatic clearance of remnant lipoproteins"

**11. PMID 36649378**, Kim H et al., Sci Signal 2023
- The C-terminal fragment of CREBH (CREBH-C) is secreted as a hepatokine during fasting or hepatic stress. CaMKII-mediated phosphorylation is needed for secretion.
- CREBH-C blocks ANGPTL3-ANGPTL8 complex formation, which raises LPL activity in plasma and tissues.
- In high-fat-fed mice, CREBH-C administration increased TG clearance and reduced hypertriglyceridemia and hepatic steatosis.
- People with obesity had higher circulating CREBH-C. Human CREBH loss-of-function variants were linked to abnormal plasma TG. Numbers are not given. The authors disclose a related patent application.
- Key quote: "CREBH-C administration promoted plasma triglyceride clearance and partitioning into peripheral tissues"

**12. PMID 22135386**, Johansen CT et al., Circ Cardiovasc Genet 2012
- Resequenced five candidate genes: APOC2, GPIHBP1, LMF1, CREB3L3 and ZHX3.
- 41 distinct heterozygous rare variants were found, 29 of them singletons. There were 47 rare variants in 413 HTG patients and 16 in 324 controls (odds ratio 2.3; P=0.0050).
- The burden was greatest in LMF1 and APOC2 and also present in CREB3L3. No CREB3L3 variant names or TG values are given.
- Key quote: "a significant accumulation of rare genetic variants in non-GWAS candidate genes among patients with polygenic HTG"

**13. PMID 30385734**, Treviño-Villarreal JH et al., JCI Insight 2018
- A one-week protein-free diet without calorie restriction lowered circulating TG in lean and diet-induced obese mice.
- Protein restriction raised VLDL-bound APOA5 and increased VLDL-TG clearance. CREBH controls this Apoa5 induction. CREBH also regulates Fgf21 and Ppara.
- Constitutive hepatic mTORC1 activation blunted CREBH and APOA5 and caused hypertriglyceridemia that did not respond to protein restriction. The GCN2 arm was not needed.
- In a randomized trial, 4-6 weeks of 7-9% of calories as protein lowered VLDL particle number, raised VLDL-APOA5 and lowered TG. The number of participants is not given.
- Key quote: "4-6 weeks of reduced protein intake (7%-9% of calories) decreased VLDL particle number"

**14. PMID 22262056**, Lee AH, Curr Opin Lipidol 2012 (review)
- Fasting activates hepatic CREB-H, which induces Apoa4, Apoa5 and Apoc2. These apolipoproteins stimulate LPL.
- CREB-H-deficient mice were hypertriglyceridemic, with defective apolipoprotein production and lower LPL activity.
- Sequencing found multiple nonsynonymous CREB3L3 mutations in people with extreme hypertriglyceridemia. The review adds no new patient numbers.
- Key quote: "In liver and small intestine, CREB-H induces LPL coactivators, Apoa4, Apoa5, and Apoc2"

**15. PMID 42907354**, Lin CF et al., J Atheroscler Thromb 2026 (online ahead of print)
- Taiwanese patients with fasting TG of 500 mg/dL or more. 20 patients (mean age 47.2 years, 60% male) had whole-exome sequencing; 5 had familial chylomicronemia syndrome (FCS) and 15 had multifactorial chylomicronemia syndrome (MCS).
- In FCS, four patients were homozygous for APOA5 G185C. One had compound heterozygous LPL variants (R270H, plus linked L279R/S474X).
- MCS showed heterozygous variants in FCS genes, APOE ε2/ε2, and candidate TG-raising variants in APOA5, LMF1, APOC3, CREB3L3, GCKR, MLXIPL and NCAN.
- Mean highest untreated TG was 2163 mg/dL in FCS and 3197 mg/dL in MCS. Cascade screening supported autosomal recessive inheritance for LPL- or APOA5-related FCS. Pancreatitis is not mentioned.
- Key quote: "WES-based genetic testing helps define the genetic architecture of FCS and MCS"

**16. PMID 41099101**, D'Erasmo L et al., Arterioscler Thromb Vasc Biol 2025
- LIPIGEN-sHTG registry, 169 patients retrospectively analyzed: 57 FCS, 51 MCS and 61 variant-negative MCS.
- In FCS, 72% had biallelic LPL variants and 28% had non-LPL variants. In MCS, 38% (n=19) had LPL variants, 38% (n=19) had APOA5 variants, and the rest carried LMF1 (n=3), GPIHBP1 (n=2), or CREB3L3 or GPD1 (n=8) variants. CREB3L3 carriers are not counted separately.
- Peak TG was 3000 mg/dL in FCS, 1817 mg/dL in MCS and 1340 mg/dL in variant-negative MCS. FCS had a 3.4-fold higher risk of acute pancreatitis.
- In FCS patients on lomitapide or volanesorsen (35%), TG fell 62%, against 11% on conventional treatment. Posttreatment TG was 895 mg/dL (FCS), 352 mg/dL (MCS) and 386 mg/dL (variant-negative MCS).
- Key quote: "Lomitapide and volanesorsen provide better triglyceride control, yet only one-third of FCS were treated"

**17. PMID 22095841**, Zhang C et al., Hepatology 2012
- In chow-fed CrebH knockout mice, hepatic lipids fell modestly, but plasma TG rose.
- On an atherogenic high-fat diet, knockouts accumulated massive hepatic lipids and had significantly higher plasma TG. They also gained less weight, had less abdominal fat and had more NASH activity.
- CREBH drives genes for de novo lipogenesis, TG and cholesterol synthesis, fatty acid elongation and oxidation, lipolysis and lipid transport. Forced expression of activated CREBH raised hepatic lipids and lowered plasma TG. No human data.
- Key quote: "CrebH knockout mice display a modest decrease in hepatic lipid contents, but an increase in plasma triglycerides"

**18. PMID 24424044**, Kim H et al., Endocrinology 2014
- CREBH and PPARα act together to activate FGF21. The CREBH-PPARα complex binds CRE-PPRE motifs in the FGF21 promoter.
- Gain- and loss-of-function studies show CREBH regulates TG and fatty acid metabolism during fasting or on an atherogenic high-fat diet.
- Infusing recombinant FGF21 reversed hypertriglyceridemia and hypoketonemia and partly rescued NASH in CREBH-null mice on that diet. No human data.
- Key quote: "infusion of recombinant FGF21 protein can reverse hypertriglyceridemia and hypoketonemia"

**19. PMID 29738435**, Nakagawa Y and Shimano H, Int J Mol Sci 2018 (review)
- In the liver, CREBH regulates fatty acid oxidation, ketogenesis and apolipoproteins that activate LPL. In the intestine, it reduces Npc1l1 and suppresses dietary cholesterol absorption.
- CREBH deficiency in mice causes severe hypertriglyceridemia, fatty liver and atherosclerosis.
- CREBH works with PPARα to upregulate Fgf21 and co-activates PPARα and LXRα. No new numbers.
- Key quote: "A deficiency of CREBH in mice leads to severe hypertriglyceridemia, fatty liver, and atherosclerosis."

**20. PMID 34579081**, Nakagawa Y et al., Nutrients 2021 (review)
- CREBH is controlled transcriptionally and post-translationally, and its activity follows the circadian rhythm. In the liver it drives fatty acid oxidation, lipophagy and apolipoproteins that activate LPL, and it suppresses lipogenesis. In the intestine it reduces dietary lipid absorption.
- Knockout mice develop severe hypertriglyceridemia and fatty liver when fasted or on a high-fat diet.
- Crossing knockouts onto Ldlr-knockout mice gives severe atherosclerosis. Liver-specific and intestine-specific knockouts both show this, which the authors read as enterohepatic control of lipids.
- Key quote: "CREBH deficiency in mice leads to severe hypertriglyceridemia and fatty liver in the fasted state"

**Gaps:** No abstract gives inheritance-based carrier frequency in controls except PMID 32580631 (odds ratio) and PMID 22135386 (rare variant counts). Only the case reports and PMID 41099101 describe specific treatments. Fibrates appear only in PMIDs 43150325 (fenofibrate) and 29954705 (gemfibrozil). Omega-3 appears only in PMID 29954705 (EPA ethyl ester). Insulin and parenteral nutrition appear only in PMID 39562229. Plasmapheresis is not mentioned in any of these 20 abstracts.

**URLs read for this request:**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22095841,24424044,29738435,34579081&rettype=abstract&retmode=text
- Efetch text for the other 16 PMIDs from the earlier call to https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21666694,32580631,26427795,29954705,39562229,43150325,42746246,40449732,27291420,34491909,36649378,22135386,30385734,22262056,42907354,41099101&rettype=abstract&retmode=text

# Hypertriglyceridemia 2 (HYTG2; CREB3L3-related hypertriglyceridemia): Research Report

**Scope.** This report covers MONDO:0859149 (hypertriglyceridemia 2), OMIM:619324. The causal gene is **CREB3L3** (HGNC:18855, CREB3L3), on chromosome 19p13.3. The gene is OMIM 611998 and NCBI Gene 84699; aliases are CREB-H and CREBH.

**How the sources were read.** Most PubMed records were read as E-utilities abstracts. The direct quotes below are short excerpts, 125 characters or fewer, taken from those abstracts. I could not open full texts or the OMIM, Orphanet, ClinVar or gnomAD records directly. Where a fact came from a secondary page (PanelApp, ClinVar Miner, a search-result summary), I say so.

---

## 1. Disease information

**What it is.** HYTG2 is a monogenic, dominantly inherited disorder caused by heterozygous loss-of-function (LoF) variants in *CREB3L3*. Plasma triglycerides (TG) rise, sometimes to the chylomicronemic range, and expression varies. CREB3L3 encodes CREB-H, a transcription factor anchored in the endoplasmic reticulum (ER) and enriched in liver and intestine. CREB-H switches on genes that activate lipoprotein lipase (LPL).
- The 2011 discovery paper states: "Here we report that the transcription factor cyclic AMP-responsive element-binding protein H (CREB-H, encoded by CREB3L3) is required for the maintenance of normal plasma triglyceride concentrations" (Lee JH et al., *Nat Med* 2011, PMID 21666694).
- A commercial gene summary (Abcam) describes HYTG2 as autosomal dominant. Several PanelApp pages list monoallelic inheritance with variable penetrance ([PanelApp Australia](https://panelapp-aus.org/panels/137/gene/CREB3L3/); [Genomics England PanelApp, FCS panel](https://panelapp.genomicsengland.co.uk/panels/527/gene/CREB3L3/)).

**Identifiers.**

| Resource | Identifier |
|---|---|
| Disease (this entry) | MONDO:0859149 (hypertriglyceridemia 2) |
| Parent concept | MONDO:0005347 (hypertriglyceridemia) |
| OMIM, phenotype | 619324 |
| OMIM, gene | 611998 |
| Related entities | MONDO:0018637 (familial chylomicronemia syndrome); MONDO:0007762 (hyperlipoproteinemia type V) |
| Orphanet, ICD-10/11, MeSH | Not retrieved. No HYTG2-specific Orphanet or ICD code was found. Generic hypertriglyceridemia codes would apply (not verified). |

**Synonyms.** HYTG2; CREB3L3-related hypertriglyceridemia; CREBH-deficiency hypertriglyceridemia (descriptive).

**Source of evidence.** The data come from published reports of individual patients and families (case reports, family studies) and from case-control sequencing cohorts. There are no EHR-based or registry-specific HYTG2 datasets. The Italian LIPIGEN registry pools CREB3L3 carriers with GPD1 carriers (PMID 41099101).

---

## 2. Etiology

**Causal factors**
- The primary cause is a germline heterozygous LoF variant in *CREB3L3* (nonsense, frameshift or hypomorphic missense).
- Biallelic (homozygous) LoF has now been reported, with a severe phenotype (PMID 42746246).
- Lee et al. found "multiple nonsynonymous mutations in CREB3L3 that produced hypomorphic or nonfunctional CREB-H protein in humans with extreme hypertriglyceridemia" (PMID 21666694).

**Genetic risk factors**
- **Dron et al. 2020** (PMID 32580631) sequenced 69 genes in 265 European-descent patients with severe HTG (TG ≥10 mmol/L) and 477 normolipidemic controls.
  - Patients were more likely to carry rare CREB3L3 LoF variants: OR 20.2 (95% CI 1.11–366.1; P=0.03).
  - 5 cases and 0 controls carried LoF variants; 3 of the 5 had p.Lys245GlufsTer130 (search summary of the paper).
  - Authors' conclusion: "rare variants in a noncanonical gene for triglyceride metabolism, namely CREB3L3, contribute significantly" to severe HTG.
- **Johansen et al. 2012** (PMID 22135386) found an excess of rare variants in non-GWAS candidate genes (APOC2, GPIHBP1, LMF1, CREB3L3, ZHX3).
  - 47 rare variants in 413 HTG patients versus 16 in 324 controls (OR 2.3; P=0.005).
  - CREB3L3 contributed to this burden.
- **Polygenic background and oligogenic co-inheritance modify severity.** One woman was doubly heterozygous for CREB3L3 p.C296X and APOA5 p.Q275X, against a high polygenic TG score (Wójcik et al. 2018, PMID 29954705).
- **Multifactorial chylomicronemia syndrome (MCS) cohorts** list CREB3L3 among candidate TG-raising genes:
  - Taiwanese cohort (PMID 42907354);
  - Italian LIPIGEN registry (PMID 41099101).

**Environmental and acquired risk factors.** These act as "second hits" that unmask or worsen the disease:
- **Estrogen exposure.** Oral estradiol during IVF made TG worse and produced eruptive xanthomata (PMID 29954705).
- **Pregnancy.** Third-trimester TG rose above 5000 mg/dL, with acute pancreatitis (PMID 39562229).
- **Obesity.** BMI 39 was described as strongly modulating expression in a homozygous patient (PMID 42746246).
- **Age.** Heterozygotes develop a severe phenotype "later in life", while a 13-year-old carrier was normotriglyceridemic (PMID 26427795).

**Protective factors**
- No protective genetic variants specific to HYTG2 were found.
- **Diet and exercise.** A postpartum low-fat diet and exercise improved lipids markedly (PMID 39562229). Diet plus a TG-lowering drug controlled TG in the Cefalù family (PMID 26427795).
- **Dietary protein restriction.** In mice and a human randomized trial, protein restriction lowered VLDL-TG through a CREBH–APOA5 pathway (PMID 30385734). Note that this pathway needs functional CREBH, so its benefit in LoF carriers is unproven.

**Gene–environment interactions**
- *CREB3L3* haploinsufficiency combines with estrogen, pregnancy, obesity or a high-fat diet to push TG into the chylomicronemic range.
- In mice, the phenotype is unmasked by fasting or an atherogenic high-fat diet (PMIDs 22095841, 34579081).
- I found no CTD or other formal GxE database entries.

---

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset, severity and course | Frequency / evidence |
|---|---|---|---|---|
| Elevated plasma TG | HP:0002155 (Hypertriglyceridemia) | Lab abnormality | Adolescence or adulthood. Mild to severe; reported values 1300–>5000 mg/dL. Fluctuates with triggers. | Core feature, about 100% of affected people. Penetrance is incomplete. TG ranged from mild to severe across 24 reviewed cases (PMID 43150325). |
| Chylomicronemia | HP:0012238 (Increased circulating chylomicron concentration) | Lab abnormality | When TG >10 mmol/L | Seen in the severe-HTG cohorts (PMID 32580631) |
| Acute pancreatitis | HP:0001735 (Acute pancreatitis) | Clinical sign / complication | Episodic; can be life-threatening; triggered by pregnancy | 3 of 24 reviewed cases (12.5%) (PMID 43150325). Case report: PMID 39562229. |
| Eruptive xanthomas | HP:0001013 (Eruptive xanthomas) | Physical sign | Appeared during estrogen exposure; went away when the trigger was removed | Case report (PMID 29954705) |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | Physical sign | Adult | Homozygous case (PMID 42746246) |
| Hypercholesterolemia | HP:0003124 (Hypercholesterolemia) | Lab abnormality | Variable | Heterozygous relative of the homozygous proband (PMID 42746246). Liver-knockout mice (PMID 27291420). |
| Remnant lipoproteins depleted of APOE | No specific HPO term located | Lab abnormality | Not specified | Humans with CREB3L3 LoF (PMID 34491909) |
| Abdominal pain | HP:0002027 (Abdominal pain) | Symptom | Comes with pancreatitis | Inferred from the pancreatitis cases |
| Hepatic steatosis | HP:0001397 (Hepatic steatosis) | Imaging/pathology | Not specified | Shown in mice (PMIDs 22095841, 29738435). Absent in the homozygous human case (PMID 42746246). Human data are insufficient. |
| Possibly coronary artery disease | No term assigned | Clinical | Not specified | Mosaic carrier father had triple-vessel coronary disease (PMID 43150325). The authors note that cardiovascular risk is uncertain because LoF carriers are rare. |

**Inheritance and expressivity terms:** HP:0000006 (Autosomal dominant inheritance); HP:0003829 (Typified by incomplete penetrance); HP:0003828 (Variable expressivity).

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist for HYTG2. The main burden comes from the risk of pancreatitis, dietary restriction and, in pregnancy, preterm delivery (PMID 39562229).

---

## 4. Genetic and molecular information

**Gene.** *CREB3L3* (HGNC:18855), 19p13.3.
- The protein is a bZIP transcription factor of the CREB3/OASIS family, anchored in the ER membrane.
- Reported variants cluster in the N-terminal region before the bZIP domain (Nature Medicine paper, via search summary). These variants would remove or truncate the DNA-binding and transmembrane domains.

**Reported variants** (all germline; reference transcript NM_032607.3 where stated)

| Variant | Type | Zygosity | Source |
|---|---|---|---|
| c.732dup, p.Lys245GlufsTer130 ("245fs"); rs780374391 | Frameshift | Heterozygous | PMIDs 21666694, 32580631. ClinVar Miner lists a population frequency of about 0.00038 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/5347/gene/CREB3L3)). PanelApp notes this frequency is higher than expected for a fully penetrant dominant disorder. |
| p.W46X | Nonsense | Heterozygous | PMID 21666694 (cited in PMID 26427795) |
| c.359delG, p.K120fsX20 | Frameshift | Heterozygous; autosomal dominant family | PMID 26427795 |
| p.C296X | Nonsense | Heterozygous, together with APOA5 p.Q275X | PMID 29954705 |
| c.271G>T, p.Glu91Ter | Nonsense | Heterozygous; father was mosaic (about 29% variant allele fraction) | PMID 43150325 |
| c.1069C>T, p.Arg357* | Nonsense | Homozygous | PMID 42746246 |
| Several hypomorphic missense variants | Missense | Heterozygous | PMID 21666694. Not individually retrieved. |

- **ACMG/ClinVar classifications** were not retrieved directly. Genomics England PanelApp rates *CREB3L3* Green for familial chylomicronemia syndrome; older entries were Amber.
- **Functional consequence:** loss of function (haploinsufficiency). No gain-of-function or dominant-negative mechanism has been shown.
- **Somatic origin:** none reported. Note the germline/somatic mosaic father (PMID 43150325).

**Modifier genes**
- APOA5 (PMID 29954705).
- Polygenic TG risk scores (PMIDs 29954705, 32580631).
- Other MCS genes: LPL, APOC3, GCKR, MLXIPL, LMF1 (PMID 42907354).

**Epigenetics and chromosomal abnormalities.** Neither has been reported. The 19p13.3 region has no reported deletion syndrome linked to HYTG2.

---

## 5. Environmental information

- **Environmental and toxic exposures:** none identified.
- **Lifestyle factors:**
  - obesity and adiposity (PMID 42746246);
  - high-fat diet (mouse data; PMIDs 22095841, 24424044);
  - exogenous estrogen and pregnancy (PMIDs 29954705, 39562229).
  - Alcohol is likely relevant by analogy to other forms of HTG, but there are no HYTG2-specific data.
- **Infectious agents:** not applicable. CREBH is activated during the inflammatory acute-phase response (PMID 16469704), but no infectious trigger for HYTG2 has been reported.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A germline heterozygous (rarely homozygous) LoF variant in *CREB3L3* **leads to** loss of functional CREB-H protein in hepatocytes and enterocytes (PMIDs 21666694, 26427795).
2. CREB-H is normally kept in the ER membrane. On fasting, ER stress or inflammation it moves to the Golgi, where site-1 and site-2 proteases cut it (regulated intramembrane proteolysis). The released N-terminal fragment enters the nucleus (Zhang et al. 2006, PMID 16469704; PMID 36649378).
   - Loss of CREB-H **results in** reduced transcription of LPL co-activator apolipoproteins: *APOA4*, *APOA5* and *APOC2*. It also raises the LPL inhibitor *APOC3*.
   - Evidence: mouse, PMID 21666694. Review summary: "In liver and small intestine, CREB-H induces LPL coactivators, Apoa4, Apoa5, and Apoc2" (PMID 22262056).
3. **Branch A: LPL-dependent lipolysis.** Less APOA5 and APOC2 plus more APOC3 **leads to** lower LPL activity and inefficient hydrolysis of triglyceride-rich lipoprotein (TRL) TG.
   - Mouse evidence: "CREB-H-deficient mice showed hypertriglyceridemia secondary to inefficient triglyceride clearance" (PMID 21666694).
   - A secreted C-terminal fragment of CREBH (CREBH-C) normally boosts LPL by disrupting the ANGPTL3–ANGPTL8 complex. Loss of this fragment is *inferred* to reduce LPL activity further (mouse, PMID 36649378).
4. **Branch B: hepatic clearance of remnants that depends on APOE (independent of LPL).** Loss of CREBH **results in** remnant particles depleted of APOE and enriched in APOC3, which **leads to** reduced hepatic uptake of remnants.
   - "CREBH acts through an APOE-dependent pathway to increase hepatic clearance of remnant lipoproteins" (mouse plus human LoF carriers, PMID 34491909).
5. **Branch C: intestine.** Loss of creb3l3 in enterocytes **leads to** reduced apoC2 and apoA4, larger enterocyte lipid droplets and altered turnover of apoB-lipoproteins (zebrafish, PMID 40449732).
6. **Branch D: hepatic fatty acid oxidation and FGF21.** CREBH normally partners with PPARα to induce FGF21. Loss of CREBH **leads to** impaired fasting fatty acid oxidation, low ketones and, on a high-fat diet, steatosis and NASH.
   - Recombinant FGF21 reversed hypertriglyceridemia in CREBH-null mice (mouse, PMID 24424044).
   - The relevance of this branch to human disease is *inferred*.
7. Steps 3–5 together **result in** accumulation of VLDL, remnants and chylomicrons, causing fasting HTG (HP:0002155). With a second hit (estrogen, pregnancy, obesity, polygenic load), this becomes chylomicronemia (PMIDs 29954705, 39562229, 42746246).
8. Very high TG (>10 mmol/L) **leads to** acute pancreatitis (HP:0001735), with hydrolysis of TG to free fatty acids in the pancreas inferred by analogy with other chylomicronemias, and to eruptive xanthomas.
   - TRL remnants may also add to atherosclerosis. CREBH deficiency speeds atherosclerosis in mice (PMIDs 29738435, 34579081), but human cardiovascular risk has not been established.

**Checklist detail**
- **Pathways:** transcriptional control of apolipoproteins that activate LPL; ANGPTL3/8–LPL axis; PPARα–FGF21; the ER-stress/acute-phase response (CREBH with ATF6, PMID 16469704); mTORC1 suppression of CREBH–APOA5 (PMID 30385734).
- **Protein dysfunction:** truncation or hypomorphism, giving haploinsufficiency.
- **Metabolic changes:** impaired TRL lipolysis and clearance. Knockout mice show higher plasma TG with modestly lower hepatic lipid on chow (PMID 22095841).
- **Immune involvement:** CREBH regulates acute-phase proteins such as CRP and serum amyloid P (PMID 16469704). There is no immune phenotype in patients.
- **Omics:** no human transcriptomic, proteomic or lipidomic studies are specific to HYTG2.
- **Suggested GO terms:**
  - GO:0006641 (triglyceride metabolic process)
  - GO:0051006 (positive regulation of lipoprotein lipase activity)
  - GO:0004465 (lipoprotein lipase activity) — the activity of LPL, the downstream effector
  - GO:0071830 (triglyceride-rich lipoprotein particle clearance)
  - GO:0034976 (response to endoplasmic reticulum stress)
  - GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
- **Cell types:** CL:0000182 (hepatocyte); CL:0019033 (enterocyte); CL:0000136 (adipocyte), as a peripheral site of LPL action.

---

## 7. Anatomical structures affected

- **Primary organs:** UBERON:0002107 (liver) and UBERON:0002108 (small intestine), where CREB3L3 is expressed. UBERON:0001969 (blood plasma) is where the lipid phenotype shows.
- **Secondary organs:** UBERON:0001264 (pancreas), through pancreatitis; skin, through xanthomas; spleen and liver, through hepatosplenomegaly; arteries, possibly.
- **Body systems:** metabolic/endocrine, digestive, possibly cardiovascular.
- **Tissue level:** UBERON:0001013 (adipose tissue), as a peripheral LPL site.
- **Subcellular level:** GO:0005789 (endoplasmic reticulum membrane), where the precursor sits; GO:0005794 (Golgi apparatus), where it is cleaved; GO:0005634 (nucleus), where the active fragment works; GO:0034361 (very-low-density lipoprotein particle).
- **Lateralization:** not applicable (systemic disorder).

---

## 8. Temporal development

- **Onset:** usually adult, and insidious.
  - A carrier daughter was normal at age 13, while adult relatives had TG of 1300–1600 mg/dL (PMID 26427795).
  - Probands in reports were aged 25–40 (PMIDs 43150325, 29954705, 39562229, 42746246).
- **Course:** chronic and lifelong, with episodic flares of severe HTG during pregnancy, estrogen therapy or weight gain.
- **Remission:** induced by treatment or by removing the trigger. TG and xanthomata returned to baseline after estrogen was stopped (PMID 29954705). TG fell about 80% on EPA plus gemfibrozil (same source).
- **Critical periods:** pregnancy (especially the third trimester) and estrogen therapy (PMIDs 39562229, 29954705).
- **Staging:** no formal staging system exists.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant with incomplete penetrance and variable expressivity (PMID 26427795; PanelApp). The homozygous case suggests a semi-dominant, dose-dependent effect (PMID 42746246).
- **Penetrance:** incomplete and age-dependent. The relatively high population frequency of K245fs argues against full penetrance (PanelApp).
- **Anticipation:** none.
- **Mosaicism:** a parental mosaic carrier with about 29% variant allele fraction has been reported (PMID 43150325).
- **Founder effects and carrier frequency:**
  - K245fs (rs780374391) has a population frequency of about 0.00038, ancestry group not specified (ClinVar Miner).
  - LoF carrier rate: 0 of 477 controls versus 5 of 265 severe-HTG patients (PMID 32580631).
- **Prevalence and incidence:** not established.
  - Reported cases: a systematic review identified 24 previously reported cases (PMID 43150325).
  - Ancestries reported: European (PMIDs 32580631, 26427795), Pakistani (PMID 43150325), Taiwanese (PMID 42907354) and Turkish-region (PMID 42746246, inferred from the authors and journal).
- **Sex ratio:** no data. Female carriers may be more prone to flares through pregnancy and estrogen (case-level observation only).

---

## 10. Diagnostics

**Laboratory tests**
- Fasting lipid profile: TG ≥500 mg/dL counts as severe HTG; ≥885 mg/dL (10 mmol/L) is chylomicronemic (PMIDs 32580631, 42907354).
- Lipoprotein profiling for remnant lipoproteins and APOE content (research use; PMID 34491909).
- Post-heparin LPL testing suggested impaired TG clearance in the homozygous case (PMID 42746246).

**Imaging**
- Abdominal ultrasound or CT for pancreatitis, hepatosplenomegaly and steatosis (PMID 42746246).

**Genetic testing**
- Use a targeted NGS lipid panel that includes LPL, APOC2, APOA5, LMF1, GPIHBP1 and CREB3L3, or whole-exome sequencing.
  - Targeted NGS: PMIDs 43150325, 32580631.
  - WES: PMID 42907354.
- Add a polygenic TG score where available (PMIDs 29954705, 32580631).
- *CREB3L3* is on the Genomics England FCS panel (Green).
- Copy-number analysis, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant.

**Clinical criteria and differential diagnosis.** There are no HYTG2-specific criteria. Differentials:
- familial chylomicronemia syndrome, MONDO:0018637 (familial chylomicronemia syndrome): biallelic LPL, APOC2, APOA5, LMF1 or GPIHBP1 variants; earlier onset; very high pancreatitis risk (PMID 41099101);
- multifactorial chylomicronemia / hyperlipoproteinemia type V, MONDO:0007762 (hyperlipoproteinemia type V);
- other monogenic HTG (heterozygous APOA5 or LPL);
- secondary HTG: diabetes, alcohol, hypothyroidism, renal disease, drugs including estrogen.

**Screening.** Cascade testing of relatives identified asymptomatic carriers (PMIDs 26427795, 43150325). There is no newborn or population screening.

---

## 11. Outcome and prognosis

- **Survival and mortality:** no data specific to HYTG2. No deaths are reported in the retrieved case literature.
- **Morbidity:**
  - acute pancreatitis in about 12.5% of reported cases (PMID 43150325);
  - pregnancy complications, including pancreatitis, preeclampsia and delivery at 36 weeks (PMID 39562229);
  - possible premature coronary disease (one mosaic carrier; PMID 43150325). Cardiovascular risk has not been established.
- **For comparison:** in the LIPIGEN registry, FCS carried a 3.4-fold higher pancreatitis risk than MCS, the category where CREB3L3 carriers fall (PMID 41099101).
- **Prognostic factors:** peak TG, BMI/obesity, pregnancy or estrogen exposure, co-inherited variants and polygenic load, and biallelic versus monoallelic status.
- **Recovery:** good with lifestyle change and TG-lowering drugs in the reported cases.

---

## 12. Treatment

There are no HYTG2-specific trials. Management follows general guidance for severe HTG. Evidence comes from case reports only.

| Intervention | Evidence | Suggested NCIT term |
|---|---|---|
| Low-fat diet and lifestyle; weight loss | Lowered TG (PMIDs 26427795, 39562229) | NCIT:C15383 (Special Diet Therapy) |
| Fibrates: fenofibrate, CHEBI:5001 (fenofibrate); gemfibrozil | Fenofibrate plus diet cut TG by 33.5% (PMID 43150325). Gemfibrozil plus EPA ethyl ester cut TG about 80% (PMID 29954705). | NCIT:C98150 (Fibrate Antilipidemic Agent) |
| Omega-3: EPA ethyl ester, CHEBI:84883 (ethyl (5Z,8Z,11Z,14Z,17Z)-icosapentaenoate) | PMID 29954705; continued through a successful twin pregnancy | NCIT:C493 (Omega-3 Fatty Acid) |
| IV insulin, fasting (NPO) and parenteral nutrition for HTG-induced pancreatitis; CHEBI:145810 (insulin) | Pregnancy case (PMID 39562229) | Not assigned |
| Stopping the trigger (estrogen, CHEBI:50114 (estrogen)) | TG returned to baseline (PMID 29954705) | Not assigned |
| Plasmapheresis | Not reported in the HYTG2 literature; used for chylomicronemia generally | NCIT:C15304 (Plasmapheresis) |
| APOC3 antisense (volanesorsen) and lomitapide | Used in the FCS/MCS registry; volanesorsen/lomitapide-treated FCS patients had a 62% TG reduction (PMID 41099101). Not tested specifically in CREB3L3 carriers. | NCIT:C152904 (Volanesorsen) |

- **Pharmacogenomics:** none known.
- **Gene or cell therapy:** none.
- **Experimental idea (preclinical only):** recombinant CREBH-C fragment (PMID 36649378) or FGF21 (PMID 24424044) reversed HTG in mice.
- **CREB3L3-specific clinical trials:** none found. I did not search ClinicalTrials.gov directly.

---

## 13. Prevention

- **Primary prevention:** not possible for the genotype. Carriers can avoid triggers: estrogen-containing drugs, excess weight, high-fat diets, and probably alcohol (the last inferred).
- **Secondary prevention:** cascade genetic testing and lipid monitoring of relatives (PMIDs 26427795, 43150325). Carriers should have lipids monitored before and during pregnancy.
- **Tertiary prevention:** keep TG below the threshold for pancreatitis using diet, fibrates and omega-3. Plan pregnancies with a lipid specialist (PMIDs 29954705, 39562229).
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)):
  - 50% recurrence risk to offspring;
  - incomplete penetrance;
  - possible parental mosaicism (PMID 43150325).
- **Vaccination:** not applicable.
- **Public health measures:** none.

---

## 14. Other species and natural disease

- No naturally occurring CREB3L3-related HTG was found in OMIA or the veterinary literature. I did not query OMIA directly.
- **Orthologs:**
  - mouse *Creb3l3*, NCBITaxon:10090 (Mus musculus);
  - zebrafish *creb3l3a* and *creb3l3b*, NCBITaxon:7955 (Danio rerio) (PMID 40449732).
- **Conservation:** the role in intestinal apolipoprotein expression (apoC2, apoA4) is conserved from zebrafish to mammals (PMIDs 40449732, 22262056).
- **Zoonotic potential:** none.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| Global *Creb3l3*⁻/⁻ mouse | HTG with low post-heparin LPL activity; lower Apoa4, Apoa5, Apoc2; higher Apoc3. Hypocholesterolemia. | Good for TG and LPL defect | PMID 21666694 |
| Global CrebH KO mouse on atherogenic high-fat diet | Large hepatic lipid accumulation, higher TG, NASH, less abdominal fat. Fasting/HFD unmask severe HTG and fatty liver. | TG yes; steatosis not confirmed in humans | PMIDs 22095841, 34579081 |
| Liver-specific (LKO) and intestine-specific (IKO) CRISPR knockouts | LKO: HTG plus hypercholesterolemia (higher Srebf2) and hepatitis on MCD diet. IKO: no difference from controls. | LKO cholesterol fits the heterozygous human relative with hypercholesterolemia (PMID 42746246) | PMID 27291420 |
| *Crebh* KO × *Ldlr* KO | Severe atherosclerosis | Atherosclerosis risk in humans unproven | PMIDs 29738435, 34579081 |
| Hepatic CREBH overexpression in type 1 diabetic mice; *Lpl*- and *Apoe*-deficient crosses | Normalized TG and cholesterol; the effect depends on APOE but not LPL; halted atherosclerosis | Mechanistic | PMID 34491909 |
| CREBH-null mice given recombinant FGF21 or CREBH-C | Reversal of HTG | Therapeutic proof of concept | PMIDs 24424044, 36649378 |
| Zebrafish *creb3l3a/b* double mutant | Lower intestinal apoC2 and apoA4; enterocyte lipid droplets; impaired lipoprotein turnover | Intestinal branch | PMID 40449732 |

**Limitations of the models**
- Mouse models are mostly homozygous knockouts. Humans are mostly heterozygous.
- Mice carry most cholesterol in HDL, which differs from humans.
- Steatosis and NASH in mice are not established in patients.
- The humanized APOE/remnant biology only partly matches.

**Resources:** MGI (*Creb3l3*) and ZFIN (*creb3l3a/b*). I did not query these directly.

---

## Gaps and caveats

- I could not access the OMIM 619324 text, Orphanet, ClinVar assertions, the gnomAD browser, MeSH or ICD records directly.
- The K245fs frequency comes from ClinVar Miner without the gnomAD version or ancestry group.
- No prevalence, survival, quality-of-life or trial data specific to HYTG2 exist in the retrieved literature.

## Sources
- PubMed abstracts retrieved through NCBI E-utilities: PMIDs 21666694, 32580631, 26427795, 29954705, 39562229, 43150325, 42746246, 40449732, 27291420, 34491909, 36649378, 22135386, 30385734, 22262056, 42907354, 41099101, 22095841, 24424044, 29738435, 34579081.
- PMID 16469704 (Zhang et al., *Cell* 2006) is cited from its search-result description only.
- [Nature Medicine 2011](https://www.nature.com/articles/nm.2347)
- [PMC3374483](https://pmc.ncbi.nlm.nih.gov/articles/PMC3374483)
- [PanelApp Australia CREB3L3](https://panelapp-aus.org/panels/137/gene/CREB3L3/)
- [Genomics England PanelApp CREB3L3 (FCS)](https://panelapp.genomicsengland.co.uk/panels/527/gene/CREB3L3/)
- [ClinVar Miner CREB3L3](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/5347/gene/CREB3L3)
- [JCI Insight / JCI 153285](https://www.jci.org/articles/view/153285/ga)
- Ontology IDs come from the EBI OLS4 search API. Gene identifiers come from the HGNC REST API (genenames.org).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619324` (1 mention)

45 of 47 terms resolved to a current term; the rest could not be looked up either way.