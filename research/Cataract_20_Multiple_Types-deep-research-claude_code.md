---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:02.135768'
end_time: '2026-12-23T22:34:59.002797'
duration_seconds: 356.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 20 Multiple Types
  mondo_id: MONDO:0007284
  category: Mendelian
  causal_genes: CRYGS
  omim_id: OMIM:116100
  synonyms: cataract (disease) caused by mutation in CRYGS; CRYGS cataract (disease);
    CTRCT20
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
  web_search_requests: 9
  num_turns: 19
  total_cost_usd: 1.4567859600000004
  session_id: f178755c-08c2-4b52-89e9-2930f0365a69
  stop_reason: end_turn
  tool_calls: 62
  retrieval_calls: 62
  assistant_text_blocks: 5
citation_count: 22
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 13
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 20
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 20
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 20 Multiple Types
- **MONDO ID:** MONDO:0007284 (if available)
- **Causal gene(s):** CRYGS
- **OMIM:** OMIM:116100
- **Synonyms:** cataract (disease) caused by mutation in CRYGS; CRYGS cataract (disease); CTRCT20
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 20 Multiple Types** covering all of the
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

I'll research this disease now. Let me load the search tool and begin retrieving sources.

Let me retrieve primary sources in depth and gather more specifics.

Let me verify the key ontology term IDs and labels before writing.

Let me confirm the ontology labels via the OLS REST API directly.

I now have enough verified material. Here is the report.

---

# Comprehensive Research Report: Cataract 20, Multiple Types (CTRCT20)

**Disease:** Cataract 20, multiple types — `MONDO:0007284 (cataract 20 multiple types)`
**Causal gene:** **CRYGS** (crystallin gamma S / γS‑crystallin), `HGNC:2417`, NCBI Gene ID 1427, locus 3q27.3, protein UniProt P22914; gene MIM 123730 ([NCBI Gene 1427](https://www.ncbi.nlm.nih.gov/gene/1427); [MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117))
**Phenotype OMIM:** 116100

> **Interpretation note / scope:** This report concerns the autosomal dominant lens disease caused by mutation in **CRYGS**, as defined by OMIM 116100 and MONDO:0007284. The serial name "Cataract 20" does not itself indicate the gene; I have anchored all content to CRYGS/γS‑crystallin and OMIM 116100. Note two naming hazards: (1) the gene MIM for CRYGS is **123730**, distinct from the phenotype MIM **116100**; and (2) the MedGen record for this disease pulls in a "congenital lamellar cataract" definition that actually describes the *HSF4* gene — that text does not pertain to CRYGS and I have excluded it ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117)). This is a rare Mendelian disorder; many template subsections designed for cancers, infectious, or complex diseases are not applicable and are marked **N/A**.

---

## 1. Disease Information

**Overview.** Cataract 20, multiple types is an inherited (predominantly autosomal dominant) opacification of the ocular lens caused by missense mutations in *CRYGS*, which encodes γS‑crystallin, a major structural protein of the lens fiber cells. Per OMIM, as relayed by MedGen, "Mutation in the CRYGS gene has been identified in multiple types of cataract, which have been described as progressive polymorphic anterior, posterior, peripheral cortical, sutural, and lamellar" ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117)). The "multiple types" designation reflects that different *CRYGS* variants (and even the same variant across individuals) produce varying lens-opacity morphologies.

**Key identifiers (verified this session):**
- OMIM phenotype: **116100** (CTRCT20); gene: 123730 (CRYGS)
- MONDO: `MONDO:0007284 (cataract 20 multiple types)`
- MedGen UID: 101117; UMLS Concept ID: C0524524
- HPO association on the MedGen record: `HP:0010922 (Membranous cataract)` (listed as a synonym/associated term — "Membranous cataract") ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117))
- NCBI Gene: 1427; HGNC:2417; UniProt P22914
- Orphanet, ICD-10/11, and a specific MeSH ID for this exact subtype were **not retrievable** this session; the MedGen page links to MeSH but exposes no MeSH ID. (ICD-10 for congenital cataract generally is Q12.0; I could not verify a code specific to CTRCT20.)

**Synonyms / alternative names:** CTRCT20; "cataract 20 multiple types"; cataract caused by mutation in CRYGS; CRYGS cataract; "Membranous cataract" (per MedGen). Older literature also used "progressive polymorphic cortical cataract" for the index family.

**Data source type:** Information is derived from **aggregated disease-level resources** (OMIM, MedGen, MONDO) and from **individual-patient / family reports** in primary literature (small multigenerational pedigrees), not from EHR-scale or population cohorts.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic, caused by heterozygous (dominant) missense mutations in *CRYGS* ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117)). The founding report (Sun et al., *J Med Genet* 2005;42:706; PMID 16141006) identified a heterozygous c.53G>T, p.Gly18Val (G18V) change in exon 2 segregating with disease across a six‑generation Chinese family with progressive polymorphic cortical cataract — the first *CRYGS* mutation linked to human autosomal dominant cataract ([PubMed 16141006](https://pubmed.ncbi.nlm.nih.gov/16141006/); [J Med Genet PDF](https://jmg.bmj.com/content/jmedgenet/42/9/706.full.pdf)). This corresponds to OMIM allelic variant 123730.0001.

**Genetic risk factors (allelic).** Pathogenic/likely-pathogenic *CRYGS* missense variants reported in cataract families include, in addition to G18V: **p.Val42Met (V42M)** in a north Indian family with bilateral congenital cataract (described as the third reported CRYGS mutation; [PMC2650718](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/)); **p.Gly57Trp (G57W)** in a Chinese family with autosomal dominant pulverulent cataract (described as the fifth report); **p.Asp26Gly (D26G)**; and **p.Ser39Cys (S39C)** among missense changes in an Indian pediatric cataract cohort ([search summary, PMC2650718 / G57W report](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718)). GeneCards further associates *CRYGS* variants with early-onset sutural cataract ([GeneCards CRYGS](https://www.genecards.org/card/CRYGS)). A 2021 review noted roughly eight *CRYGS* variants linked to AD cataract with a broad phenotypic spectrum (search-level, not independently verified).

**Environmental / lifestyle risk factors.** For *this* Mendelian subtype, disease is determined by the germline variant; classic *age-related* cataract risk factors (UV exposure, smoking, diabetes, corticosteroids, oxidative stress) are **not established as causal** for CTRCT20 specifically, though oxidative stress is mechanistically relevant to γS‑crystallin aggregation (see §6). No sex-specific or occupational risk factor is reported.

**Protective factors.** No genetic or environmental protective factors specific to CTRCT20 were retrievable. **N/A / not reported.**

**Gene–environment interactions.** Biophysical data suggest the mutant protein is more vulnerable to **thermal and chemical stress** than wild-type (see §6), implying environmental stressors could in principle modulate aggregation kinetics, but no human GxE study for CTRCT20 was found. **Not established in humans.**

---

## 3. Phenotypes

The core phenotype is **bilateral lens opacity (cataract)**, with morphology varying by variant and pedigree. Reported morphologies across *CRYGS* families include progressive polymorphic cortical, anterior, posterior, peripheral cortical, sutural, lamellar, nuclear, and pulverulent opacities ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117); G57W report via search).

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Cataract (lens opacity) | Clinical sign / physical | Bilateral; congenital-to-childhood onset; often progressive | `HP:0000518 (Cataract)` |
| Cortical cataract | Clinical sign | Wedge/spoke opacities in lens cortex; progressive in index family | `HP:0100019 (Cortical cataract)` |
| Sutural cataract | Clinical sign | Opacity following the Y suture | `HP:0010695 (Sutural cataract)` |
| "Membranous cataract" | Clinical sign | Listed as associated term on MedGen record | `HP:0010922 (Membranous cataract)` |
| Reduced visual acuity / amblyopia | Symptom/functional | Secondary to lens opacity in the visual-development window | (not verified this session) |

**Phenotype characteristics:**
- **Onset:** Ranges from congenital (e.g., V42M bilateral congenital cataract; [PMC2650718](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/)) to childhood/progressive (G18V family: "progressive polymorphic cortical cataract"; [PubMed 16141006](https://pubmed.ncbi.nlm.nih.gov/16141006/)).
- **Severity:** Variable — from mild/clear early lens to visually significant opacity.
- **Progression:** Notably **progressive** in the G18V pedigree, consistent with a protein that is folded at baseline but destabilizes over time under stress (see §6).
- **Frequency among affected:** Within affected pedigrees, cataract is the defining feature with **complete penetrance** reported for G18V ("Mendelian inheritance with complete penetrance"; [PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)). Precise per-phenotype frequencies across all *CRYGS* families were not retrievable.

**Quality-of-life impact.** No CTRCT20-specific QoL instrument data (EQ-5D/SF-36) were found. Generically, untreated bilateral congenital/childhood cataract causes deprivation amblyopia and is a major cause of childhood visual impairment (congenital cataract accounts for an estimated 10–30% of childhood blindness, one-third genetic; [MedGen 78608 definition via MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117)). **Disease-specific QoL data: not available.**

---

## 4. Genetic / Molecular Information

**Causal gene.** *CRYGS* (γS‑crystallin), 3q27.3, NCBI Gene 1427, `HGNC:2417`, gene MIM 123730, protein UniProt P22914 ([NCBI Gene 1427](https://www.ncbi.nlm.nih.gov/gene/1427)). γS‑crystallin is the most abundant γ-crystallin in the adult lens, a monomeric member of the βγ‑crystallin superfamily comprising two paired homologous domains, each with two Greek‑key motifs ([GeneCards](https://www.genecards.org/card/CRYGS); [Proteopedia 7N39](https://proteopedia.org/w/7n39)).

**Pathogenic variants (all human reports are germline, heterozygous, missense):**

| Variant (protein) | cDNA / note | Phenotype & population | Evidence |
|---|---|---|---|
| p.Gly18Val (G18V) | c.53G>T, exon 2; OMIM 123730.0001 | Progressive polymorphic cortical cataract, AD, 6‑generation Chinese family | [PMID 16141006](https://pubmed.ncbi.nlm.nih.gov/16141006/) |
| p.Val42Met (V42M) | conserved Val→Met | Bilateral congenital cataract, AD, north Indian family ("third reported CRYGS mutation") | [PMC2650718](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/) |
| p.Gly57Trp (G57W) | — | AD pulverulent/central cataract, Chinese family ("fifth report"); destabilizing, aggregation-prone | search-level |
| p.Asp26Gly (D26G) | conserved region | Chinese congenital cataract screen | search-level |
| p.Ser39Cys (S39C) | — | Indian pediatric cataract cohort | search-level |

- **ACMG/AMP classification:** Individual reports describe variants as disease-causing/pathogenic by segregation + absence in controls + functional data; a current ClinVar tally was **not directly retrieved** (GeneCards cited ~54 clinically significant variants, unverified). Treat classifications per primary report.
- **Variant type/class:** Predominantly **missense**; no frameshift/nonsense/structural variants are the recognized human cause of CTRCT20.
- **Allele frequency:** These are rare/private familial variants; specific gnomAD frequencies were **not retrieved** this session.
- **Somatic vs germline:** **Germline.**
- **Functional consequence:** Best characterized for **G18V** as a **destabilizing / conformational** defect (reduced thermodynamic/thermal stability, aggregation propensity) rather than simple loss of function — see §6. Gly18 "is conserved in all βγ‑crystallins, from zebrafish to human," because glycine is the only residue reaching the dihedral angle needed for the βγ hairpin ([PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)). Because mouse *Crygs* **knockout** produces no obvious opacity (only focusing defects), the human dominant disease is best explained by a **dominant-negative / toxic gain-of-aggregation** mechanism rather than haploinsufficiency ([PMC3429115](https://pmc.ncbi.nlm.nih.gov/articles/PMC3429115)).

**Modifier genes:** None established for CTRCT20. **N/A / not reported.**
**Epigenetic information:** No DNA-methylation/histone data specific to CTRCT20 retrievable. **N/A.**
**Chromosomal abnormalities:** None — this is a point-mutation disorder, not a copy-number/structural syndrome. **N/A.**

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation:** Not causal for this Mendelian subtype. Mechanistically, γS‑crystallin aggregation can be driven by oxidative damage and metal ions (copper, zinc) in vitro ([PubMed 32510933](https://pubmed.ncbi.nlm.nih.gov/32510933/)), but these are general lens-biology findings, not documented CTRCT20 triggers.
- **Lifestyle factors:** Not applicable to the inherited disease. **N/A.**
- **Infectious agents:** **N/A** — non-infectious genetic disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A germline heterozygous missense mutation in *CRYGS* (e.g., c.53G>T, p.G18V) **→ leads to** a single amino-acid substitution in γS‑crystallin at a residue critical for the Greek-key βγ hairpin (Gly18) ([PMID 16141006](https://pubmed.ncbi.nlm.nih.gov/16141006/); [PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)).
2. The substitution **→ results in** a protein that is near-native and monomeric under mild conditions but **thermodynamically and thermally destabilized**: GuHCl unfolding shows a reduced ΔG° and a populated partially folded intermediate (midpoint of first transition ~0.5 M vs wild-type ~1.96 M), and the thermal melting temperature drops ~9–10 °C (CD Tm ≈ 65 °C mutant vs ≈ 75 °C wild-type) ([PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)).
3. Reduced conformational stability **→ leads to**, under lifelong thermal/oxidative/chemical stress in the lens, increased exposure of hydrophobic surfaces (ANS binding, red-shifted Trp fluorescence) and a greater propensity to **misfold and aggregate**; the mutant "could not attain a native-like conformation" upon refolding ([PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)). *(Branch: oxidation/metal-ion exposure independently promotes γS aggregation into globular, non-fibrillar species — [PubMed 32510933](https://pubmed.ncbi.nlm.nih.gov/32510933/) — an inferred amplifier rather than a demonstrated step in patients.)*
4. Protein aggregation and loss of the ordered short-range packing required for transparency **→ results in** light scattering within lens fiber cells and progressive **lens opacity (cataract)**.
5. Lens opacity **→ leads to** reduced retinal image quality and, when onset is in the visual-development window, **deprivation amblyopia** and childhood visual impairment ([MedGen 101117](https://www.ncbi.nlm.nih.gov/medgen/101117)).

**Upstream vs downstream:** The mutation and protein destabilization are **upstream**; aggregation, light scatter, and clinical opacity are **downstream**. The dominant inheritance with normal knockout lenses implies the defect acts by a **toxic/dominant-negative aggregation** mechanism, not loss of the protein's normal amount ([PMC3429115](https://pmc.ncbi.nlm.nih.gov/articles/PMC3429115)).

**Checklist coverage:**
- *Protein dysfunction:* misfolding/aggregation, decreased stability — the central mechanism (`GO:0005212 (structural constituent of eye lens)`; `GO:0006457 (protein folding)`; `GO:0042802 (identical protein binding)`).
- *Cellular processes:* disruption of lens fiber-cell organization; mouse Opj data show disrupted fiber maturation with retained nuclei/particles ([PMID 11121426](https://pubmed.ncbi.nlm.nih.gov/11121426/)). A recessive mouse model suggested additional roles in epithelial proliferation/apoptosis/migration ([PMID 12079281](https://pubmed.ncbi.nlm.nih.gov/12079281/)).
- *Molecular pathways / metabolic / immune:* No specific signaling pathway (Wnt/MAPK/etc.), metabolic defect, or immune mechanism is implicated — the disease is a **protein-conformational/aggregation** disorder, not a pathway or inflammatory disease. **N/A** for those categories.
- *Tissue damage:* oxidative stress is a plausible aggregation amplifier ([PubMed 32510933](https://pubmed.ncbi.nlm.nih.gov/32510933/)).
- *Omics/single-cell/spatial/functional-genomics:* no CTRCT20-specific datasets retrieved. **N/A.**

**Suggested GO/CL terms:** `GO:0005212 (structural constituent of eye lens)`, `GO:0006457 (protein folding)`, `GO:0002088 (lens development in camera-type eye)`, `GO:0043010 (camera-type eye development)`; cell types `CL:0011004 (lens fiber cell)`, `CL:0002224 (lens epithelial cell)`.

---

## 7. Anatomical Structures Affected

- **Organ level:** The **ocular lens** is the primary (and essentially sole) affected structure; body system is the visual/ocular system. No secondary organ involvement — this is a **non-syndromic**, lens-restricted disease. `UBERON:0000965 (lens of camera-type eye)`; the lens capsule is `UBERON:0001804 (capsule of lens)`.
- **Tissue/cell level:** Lens fiber cells (where γS‑crystallin is most abundant) and lens epithelium: `CL:0011004 (lens fiber cell)`, `CL:0002224 (lens epithelial cell)`. Mouse data show disrupted fiber-cell maturation and organization ([PMID 11121426](https://pubmed.ncbi.nlm.nih.gov/11121426/)).
- **Subcellular level:** γS‑crystallin is a soluble **cytoplasmic** protein of lens fiber cells; pathology is cytoplasmic protein aggregation (no mitochondrial/ER/lysosomal compartment specifically implicated).
- **Localization / lateralization:** **Bilateral** lens involvement is the rule in reported families (e.g., "bilateral congenital cataract"; [PMC2650718](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/)). Opacity location within the lens varies (cortical, sutural, nuclear, polymorphic).

---

## 8. Temporal Development

- **Onset:** Congenital to early childhood; the index G18V family showed **progressive** cataract, and V42M presented as **bilateral congenital** cataract ([PMID 16141006](https://pubmed.ncbi.nlm.nih.gov/16141006/); [PMC2650718](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/)). Onset pattern is generally **chronic/insidious and progressive** rather than acute.
- **Progression:** Variable; the cortical phenotype is explicitly described as **progressive**, consistent with gradual accumulation of destabilized/aggregated protein. Rate not quantified.
- **Course:** Chronic, lifelong until surgically treated; non-episodic, non-remitting.
- **Critical period:** The first weeks–months of life are the critical window for **intervention** — early surgery before irreversible deprivation amblyopia sets in (see §12). No spontaneous remission.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** for the recognized human *CRYGS* cataract families (locus table lists CTRCT20 at 3q27.3, AD, gene CRYGS; [search / MedGen](https://www.ncbi.nlm.nih.gov/medgen/101117)). (A *recessive* γS‑crystallin cataract exists in **mouse**, not established as the human mechanism — [PMID 12079281](https://pubmed.ncbi.nlm.nih.gov/12079281/).)
- **Penetrance:** Reported **complete** for G18V ("Mendelian inheritance with complete penetrance"; [PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)).
- **Expressivity:** **Variable** — morphology and severity differ ("multiple types"), even reflected in the disease name.
- **Anticipation / mosaicism / founder effect / consanguinity / carrier frequency:** No evidence of repeat-expansion anticipation (missense disease); no founder effect or germline-mosaicism data specific to CTRCT20 retrieved. These are **not reported / N/A**.
- **Epidemiology:** No prevalence/incidence figure exists for CTRCT20 specifically (it is very rare, known from a handful of pedigrees). For the parent category, **congenital cataract**, a 2016 systematic review/meta-analysis (17 studies, ~8.3M children) gave a pooled prevalence of **4.24 per 10,000**, classifying it a rare disease by WHO standards, with study-level estimates of 2.2–13.6/10,000 ([PMID 27334676](https://pubmed.ncbi.nlm.nih.gov/27334676/); [PMC4917826](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4917826/)). Inherited forms are a minority (~8–25% of congenital cataract by one review; ~75% of hereditary cases are AD) ([search summary](https://pubmed.ncbi.nlm.nih.gov/27334676/)); *CRYGS* is one of >25 genes/loci for congenital cataract.
- **Population demographics:** Reported families are Chinese (G18V, G57W, D26G) and Indian (V42M, S39C); this reflects ascertainment, not a true ethnic predilection. No sex bias expected for an autosomal, lens-restricted trait. **Geographic concentration: not established.**

---

## 10. Diagnostics

- **Clinical exam:** Diagnosis is primarily by **slit-lamp biomicroscopy** documenting bilateral lens opacity and its morphology (cortical, sutural, nuclear, pulverulent, polymorphic), plus dilated fundus and visual-acuity/red-reflex assessment in children. (Standard ophthalmic practice; no CTRCT20-specific imaging biomarker.)
- **Laboratory / biomarkers / electrophysiology / biopsy:** No blood/urine biomarker; diagnosis is not made by lab chemistry. Lens biopsy is not used diagnostically. **N/A.**
- **Genetic testing (confirmatory):** Molecular confirmation by **single-gene *CRYGS* sequencing**, a **congenital/inherited cataract gene panel**, or **whole-exome sequencing** is the definitive test, especially given locus heterogeneity (>25 genes). GTR lists clinical tests for CRYGS including full coding-region sequence analysis, deletion/duplication, and targeted variant analysis ([MedGen/GTR, Gene 1427](https://www.ncbi.nlm.nih.gov/gtr/genes/1427)). WGS/CMA/karyotype/FISH/mtDNA/repeat-expansion testing are **not indicated** for this point-mutation disorder.
- **Clinical criteria / differential diagnosis:** No formal DSM/ICD operational criteria. **Differential:** other genetic cataracts (other crystallins — CRYAA, CRYBB2, CRYGC/D; connexins GJA3/GJA8; MIP; HSF4; BFSP), metabolic cataract (galactosemia), intrauterine infection (congenital rubella), and syndromic cataract — distinguished by systemic features, metabolic screening, and gene testing.
- **Screening:** Newborn **red-reflex screening** detects congenital cataract generally; **cascade genetic testing** of at-risk relatives is appropriate once a familial *CRYGS* variant is identified.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** This is a **non–life-threatening, vision-affecting** disorder; no mortality impact. Life expectancy is normal. **Disease-specific mortality: none/N/A.**
- **Morbidity / function:** Principal morbidity is **visual impairment and amblyopia** from lens opacity, which is **largely preventable/treatable** with timely surgery. Untreated bilateral childhood cataract is a leading cause of childhood visual disability.
- **Disease course / complications:** Progressive opacity; post-surgical complications of childhood cataract surgery include **secondary glaucoma**, posterior capsule opacification, and refractive/amblyopia management challenges ([PMC5885399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/); [search summary](https://www.nature.com/articles/6702845)).
- **Recovery potential:** Good visual prognosis with **early surgery + consistent amblyopia therapy**; delayed surgery or poor amblyopia compliance worsens acuity outcomes ([PMC5885399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/)).
- **Prognostic factors:** Age at surgery, laterality (bilateral vs unilateral), amblyopia-therapy adherence, and secondary glaucoma are the main determinants of final acuity ([search summary, pediatric cataract outcomes](https://pubmed.ncbi.nlm.nih.gov/40582417/)). No molecular prognostic biomarker specific to CTRCT20.

---

## 12. Treatment

There is **no pharmacologic or gene-based therapy** for CTRCT20; management is the surgical/visual-rehabilitation pathway for inherited cataract.

- **Surgical/interventional (mainstay):** **Lens extraction / cataract surgery** (`NCIT:C157809 (Cataract Surgery)`) with or without **intraocular lens implantation** (`NCIT:C49999 (Intraocular Lens Implant Device)`), timed early in visually significant congenital/childhood cases. Evidence supports **early surgery** (often ~3 months for dense bilateral cataract) to reduce deprivation amblyopia, balanced against a higher aphakic-glaucoma risk with very early surgery ([PMC3310432](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310432); [PMC5885399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/); Lloyd et al., *Eye* — [Nature 6702845](https://www.nature.com/articles/6702845)).
- **Optical correction of aphakia:** contact lenses, spectacles, or IOL; the Infant Aphakia Treatment Study (IATS) found 5‑year acuity after primary IOL similar to contact-lens aphakia ([RCOphth/IATS summary](https://www.rcophth.ac.uk/wp-content/uploads/2023/01/College-News-July-2022-FOCUS.pdf)).
- **Supportive/rehabilitative:** **Amblyopia therapy** (patching), refractive correction, and visual rehabilitation are essential; adherence strongly predicts outcome ([PMC5885399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/)).
- **Pharmacotherapy / pharmacogenomics:** **N/A** — no disease-modifying drug.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None approved or in trials specifically for CTRCT20; `NCIT:C15238 (Gene Therapy)` listed only as a conceptual future category. **Experimental: none identified (no NCT found this session).**
- **Treatment strategy:** Genotype does not currently alter surgical management; care is individualized by laterality, density, and age.

Suggested NCIT intervention terms: `NCIT:C157809 (Cataract Surgery)`, `NCIT:C49999 (Intraocular Lens Implant Device)`, `NCIT:C15240 (Genetic Counseling)`.

---

## 13. Prevention

- **Primary prevention:** Not possible for a germline Mendelian disease; **genetic counseling** (`NCIT:C15240 (Genetic Counseling)`) informs reproductive decisions. Prenatal testing or preimplantation genetic testing is theoretically available once a familial *CRYGS* variant is known.
- **Secondary prevention (early detection):** **Newborn red-reflex screening** and **cascade genetic testing** of relatives allow early identification and timely surgery within the amblyopia-critical window.
- **Tertiary prevention:** Prompt surgery + amblyopia therapy to prevent irreversible visual deprivation; post-operative surveillance for **glaucoma** and visual-axis opacification.
- **Immunization / public-health / environmental / prophylaxis interventions:** **N/A** (non-infectious, non-environmental genetic disease).
- **Behavioral interventions:** Adherence support for patching/follow-up is the key modifiable factor ([PMC5885399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/)).

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human `NCBITaxon:9606 (Homo sapiens)`; mouse `NCBITaxon:10090 (Mus musculus)`.
- **Orthologous gene:** Mouse *Crygs* (NCBI Gene ID 12970) is the ortholog of human *CRYGS* ([NCBI Gene 12970](https://www.ncbi.nlm.nih.gov/gene/12970)).
- **Natural/spontaneous animal disease:** Spontaneous mouse *Crygs* cataracts exist: the **Opj** cataract is caused by a **temperature-sensitive** *Crygs* mutation causing γS unfolding, progressive opacity (more severe in homozygotes), and severe disruption of lens-cell organization ([PMID 11121426](https://pubmed.ncbi.nlm.nih.gov/11121426/)); a **recessive** mouse *Crygs* mutation causes nuclear-region opacity ([PMID 12079281](https://pubmed.ncbi.nlm.nih.gov/12079281/)).
- **Comparative biology / conservation:** Gly18 is conserved across βγ‑crystallins from zebrafish to human, underscoring deep evolutionary conservation of the aggregation-relevant residue ([PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)).
- **Zoonotic potential:** **N/A** (genetic, non-transmissible).

---

## 15. Model Organisms

- **Mouse (primary model, `NCBITaxon:10090`):**
  - **Spontaneous/point-mutant models:** *Opj* — temperature-sensitive *Crygs* mutation; progressive, dose-dependent opacity with disrupted fiber-cell maturation (nuclei/particles retained), a good mechanistic analogue of conformational γS cataract ([PMID 11121426](https://pubmed.ncbi.nlm.nih.gov/11121426/)). A separate recessive *Crygs* mutation (Kunming mice) causes nuclear cataract and suggested roles in lens epithelial proliferation/apoptosis/migration ([PMID 12079281](https://pubmed.ncbi.nlm.nih.gov/12079281/)).
  - **Knockout:** *Crygs*-null mice show **no obvious opacity** but **focusing defects**, indicating the protein's role in lens optics and arguing that human dominant disease is **not haploinsufficiency** ([PMC3429115](https://pmc.ncbi.nlm.nih.gov/articles/PMC3429115)).
  - **Phenotype recapitulation:** Point-mutant (Opj) models recapitulate progressive, conformationally driven opacity well; the knockout does **not** recapitulate human cataract — an important limitation showing the mechanism is a gain-of-aggregation/dominant effect.
- **In vitro / biophysical models:** Recombinant human γS‑crystallin (E. coli expression) with site-directed G18V mutagenesis has been the key system for defining destabilization and aggregation (analytical ultracentrifugation, CD, fluorescence, GuHCl/thermal unfolding) ([PMC2735583](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)); crystal structures of wild-type, deamidated, and other γS variants are deposited in the PDB (e.g., 7N36–7N3B) ([Proteopedia 7N39](https://proteopedia.org/w/7n39)).
- **Databases/resources:** MGI (mouse *Crygs*/Opj allele records), NCBI Gene, PDB/Proteopedia. No zebrafish/Drosophila/organoid/iPSC CTRCT20-specific model was retrieved.

---

## Evidence source legend
- **Human clinical/family:** PMID 16141006 (G18V); PMC2650718 (V42M); G57W/D26G/S39C (search-level, primary sources not fully fetched).
- **In vitro / biophysical:** PMC2735583 (PMID 19558189, G18V stability); PubMed 32510933 (oxidation/metal aggregation).
- **Model organism:** PMID 11121426 (Opj), PMID 12079281 (recessive mouse), PMC3429115 (knockout).
- **Aggregated/ontology resources:** MedGen 101117, MONDO:0007284, NCBI Gene 1427/12970, GeneCards; EBI OLS4 (ontology labels verified this session).
- **Epidemiology (parent category):** PMID 27334676 / PMC4917826.

## Limitations / not retrievable this session
- Full texts of several primary reports (Sun 2005; V42M; G57W/D26G/S39C) returned access challenges; their variant/phenotype claims rest on abstracts and database summaries, not full-text verification.
- No Orphanet number, specific MeSH/ICD code for CTRCT20, gnomAD allele frequencies, or ClinVar classification counts were directly confirmed.
- Several template sections (immunology, metabolomics, single-cell/spatial omics, staging, immunotherapy, infectious/zoonotic) are genuinely **N/A** for this non-syndromic, lens-restricted protein-conformational disease.

**Sources:**
- [MedGen 101117 — Cataract 20 multiple types](https://www.ncbi.nlm.nih.gov/medgen/101117)
- [NCBI Gene 1427 — CRYGS](https://www.ncbi.nlm.nih.gov/gene/1427) · [NCBI Gene 12970 — mouse Crygs](https://www.ncbi.nlm.nih.gov/gene/12970) · [GTR genes/1427](https://www.ncbi.nlm.nih.gov/gtr/genes/1427)
- [PubMed 16141006 — Sun et al. 2005, CRYGS G18V](https://pubmed.ncbi.nlm.nih.gov/16141006/) · [J Med Genet full PDF](https://jmg.bmj.com/content/jmedgenet/42/9/706.full.pdf)
- [PMC2735583 — G18V thermal/chemical destabilization (PMID 19558189)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2735583/)
- [PMC2650718 — V42M CRYGS mutation](https://pmc.ncbi.nlm.nih.gov/articles/PMC2650718/)
- [PubMed 11121426 — Opj temperature-sensitive Crygs mouse](https://pubmed.ncbi.nlm.nih.gov/11121426/) · [PubMed 12079281 — recessive Crygs mouse cataract](https://pubmed.ncbi.nlm.nih.gov/12079281/) · [PMC3429115 — Crygs knockout/focusing](https://pmc.ncbi.nlm.nih.gov/articles/PMC3429115)
- [PubMed 32510933 — γS-crystallin copper/oxidative aggregation](https://pubmed.ncbi.nlm.nih.gov/32510933/) · [Proteopedia 7N39 — human γS structure](https://proteopedia.org/w/7n39)
- [GeneCards CRYGS](https://www.genecards.org/card/CRYGS)
- [PubMed 27334676 / PMC4917826 — congenital cataract prevalence meta-analysis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4917826/)
- [PMC5885399 — pediatric cataract surgery timing/amblyopia](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5885399/) · [PMC3310432 — bilateral cataract surgery timing](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310432) · [Nature 6702845 — Lloyd et al., Eye](https://www.nature.com/articles/6702845) · [RCOphth/IATS summary](https://www.rcophth.ac.uk/wp-content/uploads/2023/01/College-News-July-2022-FOCUS.pdf) · [PubMed 40582417 — age/laterality outcomes](https://pubmed.ncbi.nlm.nih.gov/40582417/)
- Ontology labels verified via EBI OLS4 API (HPO, UBERON, CL, GO, NCIT, MONDO, CHEBI, NCBITaxon).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 20 |
| Terms named correctly | 20 |
| Terms named as a **different** term | 0 |

20 of 21 terms resolved to a current term; the rest could not be looked up either way.