---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2026-12-16T22:46:20.907438'
end_time: '2026-12-16T22:50:58.893412'
duration_seconds: 277.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ARMC5-Related Primary Bilateral Macronodular Adrenal Hyperplasia
  mondo_id: MONDO:0014416
  category: Mendelian
  causal_genes: ARMC5
  omim_id: OMIM:615954
  synonyms: ACTH-independent macronodular adrenal hyperplasia 2, autosomal dominant,
    somatic mutation; ACTH-independent macronodular adrenal hyperplasia type 2; AIMAH2;
    ARMC5 Cushing syndrome due to macronodular adrenal hyperplasia; Cushing syndrome
    due to macronodular adrenal hyperplasia caused by mutation in ARMC5; primary macronodular
    adrenal hyperplasia
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 21
reference_validation:
  total_references: 14
  verified: 9
  not_found: 2
  unverifiable: 3
  confabulation_rate: 0.182
  relevance_assessed: 9
  on_topic: 9
  unresolved_references:
  - DOI:10.1371/journal.pone.0191602
  - DOI:10.1161/JAHA.119.012508
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:615954
  - OMIM:615549
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ARMC5-Related Primary Bilateral Macronodular Adrenal Hyperplasia
- **MONDO ID:** MONDO:0014416 (if available)
- **Causal gene(s):** ARMC5
- **OMIM:** OMIM:615954
- **Synonyms:** ACTH-independent macronodular adrenal hyperplasia 2, autosomal dominant, somatic mutation; ACTH-independent macronodular adrenal hyperplasia type 2; AIMAH2; ARMC5 Cushing syndrome due to macronodular adrenal hyperplasia; Cushing syndrome due to macronodular adrenal hyperplasia caused by mutation in ARMC5; primary macronodular adrenal hyperplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ARMC5-Related Primary Bilateral Macronodular Adrenal Hyperplasia** covering all of the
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

# ARMC5-Related Primary Bilateral Macronodular Adrenal Hyperplasia: An In-Depth Characterization

ARMC5-related primary bilateral macronodular adrenal hyperplasia is a rare, genetically determined form of adrenal Cushing syndrome in which heterozygous germline inactivating variants in the tumor suppressor gene **ARMC5** (HGNC:ARMC5) located at 16p11.2 predispose to the development of bilateral adrenocortical macronodules and autonomous cortisol secretion, typically via a two-hit mechanism involving loss of the second allele in adrenal tissue.[1][4][11][15] This condition corresponds to MONDO:0014416 (ACTH-independent macronodular adrenal hyperplasia 2), and is catalogued in OMIM as OMIM:615954, where it is described as an autosomal dominant tumor susceptibility syndrome with incomplete penetrance that primarily manifests as primary bilateral macronodular adrenal hyperplasia (PBMAH) but can also be associated with extra-adrenal tumors, particularly intracranial meningiomas.[11][14][20] Over the past decade, a combination of linkage analysis, whole-genome and whole-exome sequencing, and systematic variant curation has established ARMC5 as the most frequently mutated gene in PBMAH, accounting for approximately 20–25% of apparently sporadic cases and up to 80% of familial presentations, and has revealed a broad mutational spectrum dominated by truncating and clearly inactivating variants.[1][3][4][8] Clinically, patients exhibit a highly heterogeneous phenotype ranging from incidentally discovered bilateral adrenal enlargement without hormonal hypersecretion through mild autonomous cortisol excess and metabolic comorbidities to overt Cushing syndrome with severe cardiometabolic complications, and emerging data suggest that ARMC5-mutated cases tend to have more severe hypercortisolism than non-mutated PBMAH.[6][9][19] This report synthesizes current knowledge on disease definition, etiology, phenotype, genetics, mechanisms, diagnostics, management, and prognosis of ARMC5-related PBMAH, integrating landmark discovery papers, recent systematic reviews and variant catalogues, and clinically oriented series and case reports to provide a comprehensive, structured description suitable for a disease knowledge base.

## 1. Disease Information and Definitions

ARMC5-related primary bilateral macronodular adrenal hyperplasia is a Mendelian endocrine tumor predisposition syndrome characterized primarily by multiple benign nodules arising in both adrenal cortices, leading to adrenal enlargement (hyperplasia) and variable degrees of autonomous cortisol secretion with or without clinical Cushing syndrome.[1][4][5][9] Historically, this entity was known as *ACTH-independent macronodular adrenal hyperplasia* (AIMAH), reflecting the fact that cortisol excess appeared to occur without elevated pituitary corticotropin, but subsequent discoveries that adrenal nodules often produce ACTH in a paracrine fashion and that the disease is fundamentally adrenal in origin have led to adoption of the term *primary bilateral macronodular adrenal hyperplasia* (PBMAH).[5][8][9] In ARMC5-related disease, germline inactivating variants in ARMC5 confer a tumor-susceptibility state that, upon acquisition of somatic second hits in adrenal nodules, results in the PBMAH phenotype; this is recognized in OMIM as ACTH-independent macronodular adrenal hyperplasia 2 (AIMAH2) and in MedGen as ACTH-independent macronodular adrenal hyperplasia 2 with concept ID C4014803.[11][14][20] MedGen explicitly notes that “ACTH-independent macronodular adrenal hyperplasia-2 is an autosomal dominant tumor susceptibility with syndromic incomplete penetrance, as a second hit to the ARMC5 gene is required to develop macronodular hyperplasia (Assié et al., 2013),” thereby emphasizing both the inheritance model and the underlying two-hit mechanism.[14]

From a nosologic standpoint, this disease is categorized within monogenic endocrine disorders and adrenal causes of Cushing syndrome, typically under the broader umbrella of *adrenal hyperplasias* in classification systems such as ICD-10 and ICD-11, though specific codes for PBMAH or ARMC5-related forms are not consistently defined across jurisdictions.[5][9] The primary human disease concept is captured by MONDO:0014416 (ACTH-independent macronodular adrenal hyperplasia 2), which links to OMIM:615954 and identifies ARMC5 (16p11.2) as the causal gene.[14] OMIM assigns ARMC5 the gene/locus entry OMIM:615549, annotated as *armadillo repeat-containing protein 5; ARMC5*, and explicitly links heterozygous germline ARMC5 mutations, coupled with somatic mutations of the other allele in adrenal tumors, to AIMAH2.[11][15] As a Mendelian entity, ARMC5-related PBMAH is distinguished from more polygenic or acquired causes of adrenal hyperplasia by its familial aggregation, clearly pathogenic variants, and tumor suppressor–like two-hit behavior.

A variety of synonyms and alternative names appear in the literature and databases for this disease. MedGen lists *PRIMARY MACRONODULAR ADRENAL HYPERPLASIA* as a synonym for ACTH-independent macronodular adrenal hyperplasia 2.[14] OMIM and related resources employ names such as *ACTH-independent macronodular adrenal hyperplasia 2, autosomal dominant, somatic mutation*; *ACTH-independent macronodular adrenal hyperplasia type 2*; *AIMAH2*; *ARMC5 Cushing syndrome due to macronodular adrenal hyperplasia*; *Cushing syndrome due to macronodular adrenal hyperplasia caused by mutation in ARMC5*; and *primary macronodular adrenal hyperplasia*.[11][14][15] In clinical reviews, the term *primary bilateral macronodular adrenal hyperplasia* is strongly preferred, both to avoid the implication that ACTH is irrelevant (since intra-adrenal ACTH production is now well documented) and to emphasize the bilateral, primary adrenal nature of the process.[3][5][9] When the ARMC5 etiology is known, terms such as *ARMC5-related PBMAH* or *ARMC5-related AIMAH2* are appropriate for precision.

Information on this disease in the present synthesis is drawn predominantly from aggregated disease-level resources and peer-reviewed publications, rather than from raw electronic health records. Key aggregated resources include OMIM entries for AIMAH2 and ARMC5, MedGen’s concept description and linked references, the Genetic Testing Registry (GTR) condition page for ACTH-independent macronodular adrenal hyperplasia 2, and ClinVar entries for ARMC5 variants associated with this condition.[10][11][13][14][15] These are complemented by landmark discovery and mechanistic studies such as Assié et al. 2013 in the New England Journal of Medicine, which first identified ARMC5 as the most frequently mutated gene in PBMAH patients undergoing adrenalectomy for Cushing syndrome, and Gagliardi et al. 2014, which established ARMC5 mutations as a frequent cause of primary macronodular adrenal hyperplasia.[1][2] More recent disease-level syntheses include a 2019 Endocrine-Related Cancer review on diagnosis and management of PBMAH, a 2014 Current Opinion in Endocrinology review summarizing epidemiology and pathophysiology, and a 2022 Nature Reviews Endocrinology article that presents PBMAH, including ARMC5-related forms, as definitively genetic disorders.[3][5][9]

The disease description is therefore rooted in aggregated interpretations of multiple patient cohorts, family studies, molecular analyses, and clinical case reports, rather than simple anecdotal individual cases. However, detailed phenotypic expansion, especially for rarer manifestations such as meningiomas or combined hormone hypersecretion, often relies on single-family or single-patient reports, which introduce some uncertainty regarding frequency and penetrance.[18][20] As in many rare disease domains, the combination of curated database entries with focused natural-history cohorts and mechanistic studies provides the most robust framework for characterizing ARMC5-related PBMAH.

## 2. Etiology, Causal Factors, and Risk Modifiers

The primary causal factor in ARMC5-related PBMAH is genetic: heterozygous germline inactivating variants in the **ARMC5** gene on chromosome 16p11.2, behaving as a classic tumor suppressor with a requirement for somatic inactivation of the second allele in affected tissues.[1][4][11][15][20] ARMC5 encodes an armadillo repeat–containing protein whose precise physiological roles remain incompletely defined, but functional studies in vitro indicate that ARMC5 inactivation decreases steroidogenesis, while overexpression alters cell survival, supporting a role in regulating both adrenal cell proliferation and cortisol production.[1] Assié et al. identified germline ARMC5 variants by whole-genome sequencing in PBMAH patients, finding that “the most frequent mutation identified by means of whole-genome sequencing was in ARMC5, located at 16p11.2,” and that ARMC5 mutations were present in tumors from 18 of 33 patients (55%), with both alleles mutated in all cases (one germline, one somatic).[1] OMIM summarizes this as a paradigm of autosomal dominant tumor susceptibility with somatic second hits, and MedGen echoes that a second hit in ARMC5 is required to develop macronodular hyperplasia.[11][14][15]

Subsequent series and variant catalogues have refined the proportion of PBMAH attributable to ARMC5 mutations. A 2014 JCEM study of Brazilian PBMAH patients identified a heterozygous germline ARMC5 variant (p.Leu365Pro) by whole-exome sequencing and concluded that inherited autosomal dominant ARMC5 mutations are a frequent cause of primary macronodular adrenal hyperplasia.[2] A 2018 PLoS One study examining three Chinese PBMAH families and 23 sporadic patients found ARMC5 pathogenic germline mutations in all three families and in 5 of the sporadic patients, stating that “ARMC5 pathogenic germline mutations are common in familial and sporadic Chinese PBMAH patients,” and highlighting the importance of ARMC5 screening in family members.[8] More recently, a 2022 Nature Reviews Endocrinology review and a 2025 Orphanet Journal of Rare Diseases variant compendium estimated that pathogenic germline ARMC5 variants account for approximately 20–25% of apparently sporadic PBMAH cases and around 80% of familial presentations.[3][4] The 2025 review, which assembled 146 distinct germline ARMC5 variants from the literature and new observations, demonstrated that mutations are distributed throughout the coding sequence and are predominantly truncating or clearly disruptive, reinforcing the concept that loss of function underlies disease.[4]

Beyond ARMC5 itself, other genes can cause PBMAH, underscoring genetic heterogeneity while not diluting the central role of ARMC5 in the *ARMC5-related* form. Germline variants in KDM1A have been identified in more than 90% of PBMAH cases presenting with food-dependent Cushing syndrome, reflecting a distinct pathophysiological mechanism involving aberrant expression of gastric inhibitory polypeptide receptors.[3] Additional susceptibility genes include those involved in cyclic AMP signaling and tumor suppression, such as PDE11A, APC, and FH, which have been reported in association with PBMAH, sometimes in the context of broader multitumor syndromes.[18] However, these genes are not typically classified as causing ARMC5-related AIMAH2; rather, they delineate separate genetic subtypes within the broader PBMAH spectrum, and the focus here is on ARMC5 as the defining causal gene.

In terms of genetic risk factors beyond clearly pathogenic germline variants, ARMC5 itself may harbor alleles that modulate related cardiovascular traits in the general population. A notable example is a gene-based association study of hypertension in individuals of African descent (MH-GRID study), which performed targeted single-variant and gene-based analyses of ARMC5 and replicated findings in a subset of 3,015 individuals from the UK Biobank.[16] This study identified several ARMC5 variants showing evidence of selective constraint and potential association with hypertension; for instance, the missense variant rs141923065 (glutamine to arginine) had a minor allele frequency of approximately 0.0004 and was under selection by Genomic Evolutionary Rate Profiling and SiPhy algorithms, with population frequencies differing markedly across ancestries.[16] Although this work does not directly implicate these variants in PBMAH, it raises the possibility that ARMC5 variation outside of classic truncating germline mutations may influence blood pressure regulation and suggests broader roles for ARMC5 in cardiovascular homeostasis.

Other potential genetic modifiers of disease severity and expression within ARMC5-mutated families have been proposed but remain incompletely characterized. Clinical series have documented striking intra-familial variability, with some ARMC5 mutation carriers developing overt Cushing syndrome and large macronodules, while others have subclinical hypercortisolism or imaging-detected adrenal enlargement without biochemical activity.[6][8][18] Yu et al. interpreted this variability within families as supporting a “two-hit” theory whereby individual adrenal nodules acquire distinct somatic ARMC5 mutations on the background of a shared germline defect, leading to nodule-specific behavior and a mosaic of cortisol production within the glands.[8] Additional modifying influences, potentially including polymorphisms in genes of the cAMP/PKA pathway or steroidogenesis, as well as environmental exposures and age-related stochastic factors, are plausible but not yet systematically defined.

Environmental risk factors specific to ARMC5-related PBMAH have not been convincingly demonstrated. PBMAH generally presents in mid to late adulthood, with most series reporting a median age at diagnosis between 45 and 60 years, but this appears to reflect disease latency and the slow growth of adrenal nodules rather than a clear environmental trigger.[3][5][19] A 2023 Russian series of 110 PBMAH patients found a median age of 60 years and a predominance of women (79.1%), but the authors interpreted these findings as reflecting broader patterns of adrenal incidentaloma detection and healthcare utilization rather than well-defined environmental risk factors.[19] There is no consistent evidence linking specific occupational exposures, toxins, infectious agents, or lifestyle behaviors such as smoking or alcohol use to the onset of ARMC5-related PBMAH, although general risk factors for cardiometabolic disease clearly intersect with the consequences of cortisol excess.

Protective factors, in the sense of exposures or genetic variants that measurably reduce the risk of developing ARMC5-related PBMAH in carriers, have not been reported. Given the two-hit mechanism and autosomal dominant tumor-susceptibility nature of AIMAH2, penetrance is incomplete at the clinical level, meaning that not all germline mutation carriers develop overt Cushing syndrome or require intervention.[11][14][18] However, this appears to reflect stochastic variation in the occurrence and timing of somatic second hits and in the functional impact of individual second-hit mutations across different adrenal nodules, rather than identifiable protective alleles or environmental exposures.[4][8][20] It is conceivable that factors influencing adrenal trophic signaling, such as chronic exogenous glucocorticoid use, pituitary ACTH levels, or systemic inflammation, could modulate the probability of nodule growth and hyperfunction, but these relationships have not been formally established in PBMAH cohorts.

The interplay of gene and environment in ARMC5-related PBMAH is therefore best conceptualized as a primarily genetically driven process wherein germline ARMC5 mutations set a permissive background for tumorigenesis, somatic ARMC5 hits in adrenal cells are the proximate cause of nodular hyperplasia, and age-related or stochastic factors determine the timing and distribution of second hits across adrenal nodules. Clinical modifiers such as obesity, hypertension, and diabetes, which are common in patients with cortisol excess, almost certainly worsen morbidity and mortality but are consequences of hypercortisolism rather than causal risk factors for PBMAH.[9][19] In summary, the disease etiology is dominated by ARMC5 loss-of-function mutations, with limited evidence to date for specific environmental or protective factors, although broader ARMC5 variation may influence related traits such as hypertension in the general population.[16]

## 3. Phenotypes and Clinical Spectrum

The phenotypic manifestations of ARMC5-related PBMAH span endocrine, morphological, metabolic, cardiovascular, and neuro-oncologic domains, with considerable intrafamilial and interindividual variability. At the core of the phenotype is bilateral adrenal enlargement due to multiple macronodules in the adrenal cortex, typically measuring more than 1 cm in diameter and often reaching several centimeters, giving both adrenal glands a lobulated, nodular appearance on imaging.[1][5][8][9] These nodules arise in both glands, consistent with the bilateral predisposition conferred by germline ARMC5 mutation, and histologically are composed of benign adrenocortical cells with varying degrees of lipid content and compactness. In the 2013 NEJM series, computed tomography scans showed “bilaterally enlarged adrenal glands with multiple nodules,” and similar descriptions are echoed in subsequent family reports and imaging-based case series.[1][18][20] The anatomic hallmark is therefore a primary, bilateral, macronodular adrenocortical hyperplasia.

Endocrinologically, the defining laboratory abnormality is cortisol hypersecretion that is autonomous or only partially suppressible by dexamethasone, often with suppressed or low-normal plasma ACTH, consistent with negative feedback on the hypothalamic–pituitary axis by chronic cortisol excess.[5][9][19] However, the degree of cortisol excess is highly variable. Some patients manifest overt Cushing syndrome with markedly elevated urinary free cortisol and abnormal low-dose dexamethasone suppression tests, whereas others have mild autonomous cortisol excess (MACE), defined by modestly elevated or nonsuppressible cortisol after a 1 mg overnight dexamethasone test without classic Cushingoid features, and a substantial proportion of PBMAH patients have hormonally inactive tumors without laboratory evidence of hypercortisolism.[5][9][19] In the Russian cohort of 110 PBMAH patients, 37.3% had hormonally inactive disease, 37.3% had MACE, and 25.4% had overt Cushing syndrome, with median cortisol after 1 mg dexamethasone of 173.8 nmol/L and low ACTH levels.[19] Although that study did not stratify by ARMC5 status, other series focusing on ARMC5 mutations suggest that ARMC5-mutated PBMAH is skewed toward more severe cortisol excess.

Faucz et al. examined a series of patients with macronodular adrenal hyperplasia and found that all patients carrying pathogenic ARMC5 mutations (7 of 7, 100%) had clinical Cushing syndrome, compared with only 52% (14 of 27) of those without ARMC5 mutations or with variants predicted to be benign; this difference was statistically significant (P = 0.029) and led the authors to conclude that “ARMC5 mutations are implicated in clinically severe Cushing’s syndrome associated with MAH.”[6] Similarly, Yu et al. noted that all 23 sporadic PBMAH patients in their Chinese series had multiple bilateral adrenal nodules with subclinical or overt Cushing syndrome, and several family members with ARMC5 pathogenic mutations exhibited insidious or variable presentations, underscoring the range from asymptomatic to overt hypercortisolism even among mutation carriers.[8] These findings support a phenotype characterized by variable penetrance of biochemical and clinical hypercortisolism, with ARMC5-mutated individuals tending toward more severe disease than non-mutated PBMAH, at least in cohorts selected for adrenalectomy or specialist referral.[6]

Clinically, overt hypercortisolism manifests with the classic Cushingoid phenotype: central obesity, round facies, proximal muscle weakness, easy bruising, purple striae, thin skin, menstrual irregularities in women, and mood or cognitive changes, although specific frequencies of these features in ARMC5-mutated PBMAH have not been systematically quantified.[5][9] The Russian cohort provides insight into the burden of comorbidities attributable to cortisol excess in a mixed PBMAH population: among patients with overt Cushing syndrome, mild autonomous cortisol excess, and comorbid diseases, the prevalence of diabetes mellitus was 53.7%, arterial hypertension 87.8%, obesity 56%, and osteoporosis 7.3%, with no statistically significant difference in the prevalence of Cushing-associated diseases across the hormonal activity groups.[19] These data indicate that even patients with mild or subclinical cortisol excess can have substantial metabolic and cardiovascular comorbidity, which has important implications for quality of life and management.

Importantly, ARMC5-related PBMAH is increasingly recognized as a syndromic tumor predisposition condition that can include extra-adrenal neoplasms, most notably meningiomas. A multicenter family report described “molecular and clinical evidence for an ARMC5 tumor syndrome,” in which concurrent inactivating germline and somatic ARMC5 mutations were associated with both primary macronodular adrenal hyperplasia and multiple intracranial meningiomas.[20] In that report, a heterozygous germline ARMC5 frameshift mutation (p.A110fs*9) was present in individuals with PBMAH, and analysis of tumor tissue revealed distinct somatic ARMC5 mutations in separate adrenal nodules, consistent with a second-hit mechanism.[20] Strikingly, a damaging somatic ARMC5 frameshift mutation (p.R502fs) was also found in a concomitant meningioma (WHO grade I, meningothelial subtype) but not in a pancreatic tumor from the same patient, suggesting that biallelic inactivation of ARMC5 contributed to meningioma pathogenesis.[20] Additional case reports and small series have identified meningiomas in ARMC5-mutated PBMAH patients, and a 2020 case report described ARMC5 primary bilateral macronodular adrenal hyperplasia associated with a meningioma in a patient carrying a different ARMC5 mutation (c.1379T>C, p.Leu460Pro), noting that “our findings correlate with the literature available, and they support the idea of a new ‘syndrome’ which may include the association between PBMAH and meningioma.”[18] Although precise penetrance figures for meningioma among ARMC5 mutation carriers are not yet available, these observations underscore that ARMC5-related PBMAH is not purely adrenal.

Further expansion of the ARMC5-related phenotype includes associations with pituitary microadenomas and possibly other tumors. A 2026 JCEM Case Reports article described a 63-year-old man with PBMAH harboring a novel germline ARMC5 variant of uncertain significance (c.2525T>C; p.Phe842Ser) and a concomitant pituitary microadenoma, raising the question of whether such pituitary lesions might occasionally be part of the ARMC5 tumor spectrum or coincidental findings given the high prevalence of incidental pituitary microadenomas in the general population.[7] OMIM also notes ARMC5 variants in association with other neoplastic or hyperplastic contexts, but the evidence base outside meningioma remains sparse.[15][20] At present, the best-supported extra-adrenal phenotype is intracranial meningioma, while other associations require further longitudinal and genetic study.

Quality of life in ARMC5-related PBMAH is affected both by the systemic consequences of cortisol excess and by the burden of chronic disease management, surgery, and potential adrenal insufficiency after adrenalectomy. Although disease-specific quality of life instruments have not been developed for PBMAH, generic measures used in Cushing syndrome, such as SF-36 or CushingQoL, consistently demonstrate substantial impairment in physical functioning, vitality, mental health, and social roles among patients with hypercortisolism.[9] The Russian PBMAH series observed a high prevalence of hypertension, diabetes, obesity, and osteoporosis even among those with mild cortisol excess or nominally inactive disease, implying an ongoing negative impact on cardiometabolic health and fracture risk.[19] After surgical treatment, particularly bilateral adrenalectomy, patients require lifelong glucocorticoid and mineralocorticoid replacement, which carries its own quality of life implications, whereas unilateral adrenalectomy, although often effective in controlling hypercortisolism, carries a risk of recurrence and hypoadrenalism that necessitates careful follow-up and chronic monitoring.[17] Together, these facets highlight that ARMC5-related PBMAH is a chronic, systemically impactful condition with variable but often substantial quality of life consequences.

In terms of Human Phenotype Ontology representation, key phenotypic concepts include bilateral adrenal macronodular hyperplasia, Cushing syndrome, autonomous cortisol secretion, adrenal incidentaloma, intracranial meningioma, arterial hypertension, type 2 diabetes mellitus, obesity, osteoporosis, and adrenal insufficiency after surgery, among others. Formal HPO identifiers for these terms are not provided here because they were not directly available in the provided resources, but their inclusion in a disease knowledge base would be essential to capture the full clinical picture.

## 4. Genetic and Molecular Information

### 4.1 Causal Gene and Locus

The causal gene in ARMC5-related primary bilateral macronodular adrenal hyperplasia is **ARMC5**, an armadillo repeat–containing gene located on chromosome 16p11.2.[1][4][11][15] OMIM lists ARMC5 under entry 615549 and associates the locus 16p11.2 with ACTH-independent macronodular adrenal hyperplasia 2 (OMIM:615954), specifying an autosomal dominant inheritance pattern with somatic mutation of the second allele.[11][15] In the initial discovery work by Assié et al., whole-genome sequencing of 33 patients with macronodular adrenal hyperplasia identified ARMC5 as the most frequently mutated gene, and germline ARMC5 mutations were further confirmed in familial cases and relatives of index patients.[1] MedGen and MONDO both connect ACTH-independent macronodular adrenal hyperplasia 2 (MONDO:0014416) to ARMC5 at 16p11.2, cementing the gene–disease relationship in curated genomic resources.[14]

ARMC5 encodes a protein with armadillo repeat domains, motifs known to mediate protein–protein interactions, although its precise interactome and pathways remain under investigation. Functional studies in cell models have shown that ARMC5 inactivation decreases steroidogenesis and that its overexpression alters cell survival, consistent with a role in regulating adrenal cortical function and growth.[1] The pattern of mutations and the requirement for biallelic inactivation in adrenal nodules and meningiomas support ARMC5’s classification as a tumor suppressor gene.[1][4][11][20]

### 4.2 Pathogenic Variant Spectrum and Classification

The mutational spectrum of ARMC5 in PBMAH has been characterized in increasing detail over the past decade. The 2025 Orphanet Journal of Rare Diseases review by Bouys and colleagues represents the most comprehensive compilation to date, identifying 146 different germline ARMC5 variants, of which 110 had been previously published and 36 were novel.[4] These germline variants included 46% missense substitutions, 45% truncating variants (nonsense, frameshift), 3% variants affecting splice sites, 4% in-frame variants, and 2% large deletions, demonstrating that pathogenic changes span the entire coding sequence and are not restricted to particular hotspots.[4] In addition to germline events, the authors collated 104 distinct somatic ARMC5 mutations in adrenal tumor tissue, along with evidence of 16p loss-of-heterozygosity, reinforcing the two-hit tumor suppressor model.[4]

ClinVar provides a complementary, clinically curated view of ARMC5 variants associated with ACTH-independent macronodular adrenal hyperplasia 2 and related conditions.[13] Among at least 40 ARMC5 variants linked to this MedGen concept, a substantial subset are classified as pathogenic or likely pathogenic, particularly those causing frameshifts, nonsense changes, or canonical splice-site disruption. Examples of pathogenic variants include c.170del (p.Gly57fs), c.174dup (p.Glu59fs), c.256C>T (p.Gln86Ter), c.283_286del (p.Ser95fs), c.337_338dup (p.Val114fs), and c.799C>T (p.Arg267Ter), many of which correspond to early truncating mutations expected to result in nonsense-mediated decay or severely truncated protein products.[13] Several missense variants, such as c.943C>T (p.Arg315Trp) and c.968G>A (p.Gly323Asp), are classified as likely pathogenic based on segregation, absence from population databases, and in silico predictions, while a number of other missense changes are of uncertain significance pending further functional and segregation data.[13] Some variants, like c.466C>T (p.Leu156Phe), have been classified as benign or likely benign in certain contexts, illustrating the importance of integrating population frequency, phenotype, and functional data in variant interpretation.[13]

The two-hit architecture of ARMC5-related disease is clearly illustrated in several detailed family studies. In the initial NEJM report, Assié et al. showed that in all 18 ARMC5-mutated patients, both alleles were mutated in adrenal tumors: one inherited germline mutation and a second somatic mutation or loss-of-heterozygosity event.[1] OMIM highlights specific examples such as a germline C-to-T transition resulting in an Arg267Ter substitution (R267X) in patients with bilateral AIMAH2 and a germline Arg593Trp (R593W) substitution in a patient with ACTH-dependent macronodular adrenal hyperplasia, illustrating pathogenic nonsense and missense variants.[15] Yu et al. observed that in two adrenal nodules from PBMAH family members with germline ARMC5 mutations, additional somatic ARMC5 mutations were present, leading them to state that “the ‘two-hit’ theory of ARMC5 is considered the most likely underlying cause of the various phenotypes observed in PBMAH family members with ARMC5 pathogenic mutations.”[8] In the ARMC5 tumor syndrome family with meningiomas, somatic truncating mutations were identified in separate adrenal nodules and in a meningioma against a common germline frameshift background, confirming biallelic inactivation across multiple tumor types within the same individual.[20]

The distribution of variant classes across germline and somatic compartments suggests that loss-of-function is the dominant mechanism. Germline mutations are heavily enriched for truncating variants, which are readily classified as pathogenic and likely to abrogate ARMC5 function, whereas somatic mutations include both truncating and missense changes, some of which may have subtler effects on protein stability or protein–protein interactions.[4] The Bouys et al. review applied a multifactorial framework to assign pathogenicity, considering allele frequency in gnomAD, in silico effect predictions, familial segregation, and tumor DNA sequencing for evidence of second hits, thereby distinguishing clearly pathogenic variants from benign polymorphisms or variants of uncertain significance.[4] These efforts are crucial for clinical genetic testing, where ARMC5 sequencing is increasingly undertaken in PBMAH patients and their relatives, and where accurate classification informs surveillance and counseling.

From the perspective of variant type and origin, ARMC5 mutations in PBMAH are predominantly germline heterozygous variants inherited in an autosomal dominant fashion with incomplete penetrance.[2][4][11][14][15] Somatic second hits are acquired specifically within adrenal nodules and occasionally in extra-adrenal tumors such as meningiomas, leading to tissue-restricted biallelic inactivation.[1][4][20] There is currently no compelling evidence that somatic ARMC5 mutations, in the absence of germline variants, cause sporadic unilateral adrenal adenomas or hyperplasias, although this possibility has not been exhaustively excluded in large tumor sequencing efforts. Population allele frequencies for clearly pathogenic ARMC5 variants are extremely low or absent in large datasets such as gnomAD, consistent with their deleterious impact, whereas some missense variants under investigation for hypertension risk occur at higher frequencies and likely have more modest functional consequences.[4][16]

### 4.3 Modifier Genes and Epigenetic Considerations

Although ARMC5 is the central causal gene in AIMAH2, other genes can modify the broader PBMAH phenotype or represent alternative causal pathways. Germline KDM1A variations are responsible for most food-dependent PBMAH cases, which exhibit cortisol secretion driven by meals via aberrant gastric inhibitory polypeptide receptors; these cases are genetically and clinically distinct from ARMC5-mutated PBMAH but coexist within the PBMAH disease space and must be considered in differential diagnosis.[3] Additional genes such as PDE11A, APC, and FH have been implicated in PBMAH associated with multitumor syndromes, with ARMC5 often remaining the most frequently mutated gene overall.[18] The interaction between ARMC5 mutations and other tumor suppressors or signaling pathway components in determining disease expressivity remains an area of ongoing research.

Epigenetic modifications specific to ARMC5-related PBMAH have not been systematically catalogued in public epigenomics databases, and there is no robust evidence yet that DNA methylation, histone modifications, or chromatin structure alterations in ARMC5 or its downstream targets act as primary drivers of disease. However, the involvement of KDM1A, a histone demethylase, in another PBMAH subtype underscores that epigenetic regulation can be critical in adrenal nodular disease in general.[3] It is plausible that epigenetic changes in ARMC5-mutated adrenal cells contribute to nodule-specific expression profiles, aberrant receptor expression, or steroidogenic enzyme regulation, but such hypotheses await formal testing.

No large-scale chromosomal abnormalities, such as recurrent translocations or aneuploidies, have been identified as primary drivers of ARMC5-related PBMAH. The chromosomal locus 16p11.2 is noteworthy because it is involved in several microdeletion and microduplication syndromes, but there is no evidence that these genomic disorders include PBMAH as a consistent feature, nor that large deletions encompassing ARMC5 are common in PBMAH cohorts.[4][11] Instead, ARMC5-related PBMAH appears to be driven predominantly by point mutations, small insertions/deletions, and occasional intragenic deletions that inactivate ARMC5 function.

In summary, at the genetic and molecular level, ARMC5-related PBMAH is a tumor suppressor syndrome characterized by germline heterozygous inactivating ARMC5 variants, a broad mutational spectrum enriched for truncating changes, a consistent requirement for somatic second hits in adrenal nodules and associated meningiomas, and potential interaction with other tumorigenic pathways in determining phenotype severity and spectrum.[1][2][4][6][8][11][15][18][20]

## 5. Environmental and Lifestyle Factors

Evidence for specific environmental or lifestyle contributors to ARMC5-related PBMAH is sparse, and current understanding portrays the disease primarily as a genetically driven tumor-suppressor syndrome. Large case series and reviews emphasize the rarity of PBMAH and the predominance of genetic determinants such as ARMC5 and KDM1A, rather than environmental exposures, in its pathogenesis.[3][5][9] Patients are typically diagnosed in mid-life to late adulthood, often between 45 and 60 years of age, and many present with bilateral adrenal incidentalomas discovered during imaging for unrelated reasons, reflecting both disease latency and increasing use of cross-sectional imaging in clinical practice.[3][5][9][19] The Russian cohort of 110 PBMAH patients, with a median age of 60 years and a female predominance, illustrates these demographic patterns but does not identify environmental risk factors beyond those common in the general adult population.[19]

Lifestyle factors such as obesity, sedentary behavior, high-calorie diets, and smoking may interact with cortisol excess to exacerbate cardiometabolic complications such as hypertension, diabetes, and dyslipidemia, but they are best viewed as modifiers of disease course and morbidity rather than primary etiologic agents. For instance, in the Russian cohort, high prevalences of arterial hypertension, obesity, and diabetes mellitus were observed across patients with overt Cushing syndrome, mild autonomous cortisol excess, and hormonally inactive PBMAH, highlighting the overlapping risk factor profiles between PBMAH patients and the broader population of middle-aged and older adults.[19] The challenge of disentangling causal directionality—whether these conditions arise from subtle cortisol excess, from lifestyle, or from shared background traits—is significant, and no controlled studies have specifically examined lifestyle interventions as modifiers of ARMC5-related PBMAH onset or progression.

Similarly, infectious agents, occupational toxins, radiation, and other environmental exposures have not been linked to the initiation or acceleration of ARMC5-related PBMAH in any systematic way. The bilateral, multifocal nature of adrenal nodules and their emergence on the background of germline tumor-suppressor mutations is more consistent with stochastic, age-related acquisition of somatic mutations across many adrenal cells than with localized environmental insults. Although the adrenal cortex is exposed to circulating xenobiotics and stress hormones, and environmental factors could conceivably influence the rate of somatic mutation or clonal expansion, there is currently no direct evidence for such mechanisms in this disease.

Given these uncertainties, current prevention and management strategies for ARMC5-related PBMAH focus on genetic risk assessment, early detection of adrenal and extra-adrenal tumors in at-risk individuals, and aggressive management of metabolic comorbidities rather than modification of specific environmental exposures. Nonetheless, general lifestyle measures known to reduce cardiovascular risk—such as maintaining a healthy body weight, engaging in regular physical activity, and controlling blood pressure and glucose—are likely to be beneficial in reducing the burden of Cushing-related comorbidities once hypercortisolism emerges, even if they do not influence the primary tumorigenic process.[9][19] Formal studies evaluating the impact of lifestyle interventions on outcomes in PBMAH are yet to be conducted.

In conclusion, while ARMC5-related PBMAH arises in a complex environment where lifestyle and environmental factors shape overall health, the primary etiologic driver is germline and somatic ARMC5 inactivation, and no specific non-genetic risk or protective factors have been established to date.

## 6. Mechanisms and Pathophysiology

### 6.1 Ordered Causal Chain from Mutation to Clinical Disease

Step 1: Germline heterozygous inactivating mutations in ARMC5 lead to a systemic tumor-susceptibility state affecting all adrenal cortical cells and certain other tissues such as meninges.[1][4][11][20]

Step 2: Within this predisposed background, individual adrenal cortical cells acquire somatic second hits in ARMC5 (point mutations, frameshifts, or loss-of-heterozygosity), resulting in biallelic ARMC5 inactivation in those clones and initiating nodular hyperplasia.[1][4][8][20]

Step 3: Biallelic ARMC5 inactivation in adrenal cortical cells leads to dysregulation of cellular survival pathways and steroidogenic function, with experimental evidence indicating reduced steroidogenesis in ARMC5-deficient cells and altered apoptotic balance, which in turn results in expansile nodular growth and structural remodeling of both adrenal glands.[1][6]

Step 4: Within these macronodules, additional molecular alterations, including activation of the cAMP/PKA pathway and aberrant expression of G-protein–coupled hormone receptors, lead to increased cortisol synthesis that becomes partially or completely autonomous from pituitary ACTH regulation.[5][8][9]

Step 5: In many PBMAH nodules, clusters of adrenocortical cells begin to produce ACTH locally, creating a paracrine microenvironment in which intra-adrenal ACTH stimulates melanocortin-2 receptor (MC2R) on neighboring cells, thereby amplifying cortisol production despite suppressed systemic ACTH, which reinforces local hypercortisolism.[5][9]

Step 6: Chronic systemic cortisol excess arising from bilateral adrenal macronodules leads to suppression of pituitary corticotrophs, reduced circulating ACTH, and further functional autonomy of adrenal nodules, while simultaneously causing multisystem metabolic, cardiovascular, musculoskeletal, and neuropsychiatric consequences characteristic of Cushing syndrome.[5][9][19]

Step 7: In some ARMC5 mutation carriers, similar two-hit events occur in extra-adrenal tissues such as meninges, leading to biallelic ARMC5 inactivation in meningeal cells and the development of intracranial meningiomas, thereby extending the tumor spectrum beyond adrenals.[18][20]

Step 8: Over time, the interplay of nodular growth, hormone autonomy, and systemic hypercortisolism determines the clinical presentation, ranging from asymptomatic adrenal enlargement with subtle cortisol excess to overt Cushing syndrome with severe comorbidities, and surgical or medical interventions then modulate the trajectory by reducing cortisol production and altering feedback loops.[5][9][17][19]

This chain integrates experimentally demonstrated steps, such as biallelic ARMC5 inactivation and altered cell survival, with some mechanistic inferences, such as precise downstream pathway perturbations, which are inferred from related tumor suppressor biology and cAMP signaling in adrenal tissue.

### 6.2 Tumor Suppressor Inactivation and Cellular Processes

At the cellular level, ARMC5 behaves as a tumor suppressor whose inactivation predisposes to benign but proliferative lesions in adrenal cortex and meninges. The two-hit model is strongly supported by combined germline and somatic mutation data from adrenal nodules and meningiomas.[1][4][8][20] In the NEJM series, all 18 ARMC5-mutated PBMAH patients had both germline and somatic ARMC5 mutations in their adrenal tumors, with evidence of 16p loss-of-heterozygosity in many cases, fulfilling Knudson’s criteria for tumor suppressor genes.[1] The ARMC5 tumor syndrome report extended this model to meningiomas, where a somatic ARMC5 frameshift mutation (p.R502fs) was identified in a meningioma on top of a germline ARMC5 frameshift (p.A110fs*9), while a pancreatic tumor from the same individual did not harbor a somatic ARMC5 hit, suggesting tissue-specific vulnerability and confirming that biallelic inactivation contributes directly to meningioma pathogenesis.[20]

Functional assays in vitro have begun to unravel the consequences of ARMC5 loss. Assié et al. tested ARMC5 inactivation and overexpression in cell-culture models, reporting that “ARMC5 inactivation decreased steroidogenesis in vitro, and its overexpression altered cell survival.”[1] Although decreased steroidogenesis in ARMC5-deficient isolated cells might appear paradoxical in a disease characterized by cortisol excess, this observation may reflect a dual role for ARMC5 in coordinating steroidogenesis and apoptosis or cell cycle regulation; loss of ARMC5 may dampen per-cell steroid output but permit unchecked proliferation and survival of adrenal cortical cells, so that total nodular steroid output increases due to a larger number of cells. Similarly, ARMC5 overexpression affecting cell survival suggests that fine-tuning of ARMC5 levels is critical for normal adrenal homeostasis, and that ARMC5 may intersect with pathways such as apoptosis (e.g., via Bcl-2 family proteins) or cell cycle checkpoints.

The net cellular phenotype of ARMC5 biallelic inactivation in vivo is nodular hyperplasia rather than high-grade malignancy. Histologically, PBMAH nodules typically display benign adrenocortical morphology without significant atypia or invasive features, and adrenal carcinomas are rare in this context.[5][9] This benign proliferative phenotype aligns with other tumor suppressor syndromes where biallelic inactivation leads to hyperplasia or adenomas rather than carcinomas, perhaps due to the absence of cooperating oncogenic events. Nonetheless, the multiplicity of nodules and their diffuse distribution in both adrenals reflect extensive clonal expansion of ARMC5-null cells.

### 6.3 Signaling Pathways: cAMP/PKA and Aberrant GPCRs

The cAMP/PKA pathway is a central regulator of adrenal steroidogenesis and growth, and its dysregulation is a convergent mechanism in multiple forms of adrenal Cushing syndrome, including PBMAH. A 2019 Endocrine-Related Cancer review emphasized that “activation of cAMP/PKA pathway, either due to alterations of the different downstream signaling pathways or through aberrantly expressed G-protein-coupled receptors, relates to both cortisol secretion and adrenal growth” in PBMAH.[9] In ARMC5-related PBMAH, although ARMC5 itself is not a canonical component of cAMP signaling, the downstream phenotype of nodular hyperplasia with aberrant receptor expression suggests crosstalk between ARMC5-regulated pathways and cAMP-driven proliferative and steroidogenic programs.

One distinctive feature of PBMAH, irrespective of genetic subtype, is the frequent expression of aberrant G-protein–coupled hormone receptors on adrenocortical cells, which confer responsiveness of cortisol secretion to non-ACTH stimuli such as gastric inhibitory polypeptide (GIP), vasopressin, catecholamines, or luteinizing hormone.[5][8][9] These receptors signal via Gs proteins to stimulate adenylyl cyclase, raise cAMP, and activate PKA, thereby mimicking or amplifying the effects of ACTH on cortisol production. Clinical testing often reveals cortisol responses to diverse stimuli in PBMAH patients, and medical therapies targeting these receptors or their ligands—for example, using beta-blockers to blunt catecholamine-responsive cortisol secretion—have been proposed.[5][9] ARMC5 inactivation may facilitate or maintain this aberrant receptor expression by altering transcriptional control or chromatin accessibility in adrenal cortical cells, though direct mechanistic links remain to be elucidated.

Paracrine ACTH production within adrenal nodules adds another layer to this signaling network. Elbelt and colleagues and other groups have shown ectopic ACTH production by clusters of adrenocortical cells in PBMAH tissues, challenging the notion of ACTH-independence and supporting a model of *primary* adrenal disease with local ACTH-driven amplification loops.[5] A 2014 review argued that “the recent finding of ectopic adrenocortical production of adrenocorticotropic hormone in clusters of bilateral macronodular adrenal hyperplasia tissues and its regulation by aberrant hormone receptors opens new horizons for eventual medical therapy using melanocortin-2 receptor and G-protein-coupled receptor antagonists.”[5] In ARMC5-mutated nodules, such intra-adrenal ACTH production likely cooperates with ARMC5-driven proliferative and survival advantages to sustain cortisol hypersecretion even in the face of suppressed pituitary ACTH.

### 6.4 Biochemical and Metabolic Consequences

The biochemical hallmark of ARMC5-related PBMAH is dysregulated cortisol production with loss of normal circadian rhythm, impaired suppression by dexamethasone, and suppression of systemic ACTH.[5][9][19] However, the detailed metabolic signature likely reflects a combination of ARMC5-mediated cellular changes and downstream effects of chronic hypercortisolism. In vitro evidence that ARMC5-deficient cells have reduced steroidogenesis suggests that per-cell cortisol synthesis might be suboptimal, but the expanded mass of ARMC5-null nodules overcomes this deficit and results in net hypercortisolism at the organism level.[1] This type of metabolic compensation is reminiscent of other hyperplastic endocrine conditions where mass expansion compensates for reduced functional capacity per cell.

Systemically, chronic cortisol excess drives insulin resistance, visceral adiposity, hypertension, dyslipidemia, bone resorption, and muscle wasting, reflected clinically by high prevalences of diabetes, hypertension, obesity, and osteoporosis in PBMAH cohorts.[5][9][19] The Russian series, for instance, found that more than 80% of patients had arterial hypertension and over half had diabetes or obesity, regardless of whether they had overt Cushing syndrome or MACE, underscoring that even modest biochemical cortisol excess can significantly perturb metabolism.[19] These metabolic derangements not only increase cardiovascular and fracture risk but may also feed back on adrenal physiology, as obesity and insulin resistance can alter adrenal sensitivity to ACTH and other trophic signals, though specific bidirectional influences in ARMC5-related PBMAH remain speculative.

### 6.5 Immune and Extra-Adrenal Mechanisms

The discovery of ARMC5 involvement in meningioma formation suggests a broader role for this tumor suppressor in maintaining normal cell homeostasis in non-adrenal tissues, particularly in the central nervous system meninges.[18][20] In the ARMC5 tumor syndrome family, multiple intracranial meningiomas were found, and a somatic ARMC5 frameshift mutation was present in a meningioma but not in a pancreatic tumor, indicating tumor-type specificity for ARMC5-driven tumorigenesis.[20] Although detailed immunological profiling of these meningiomas has not been reported, the fact that ARMC5 is expressed in brain and meningeal tissues points to functions beyond steroidogenesis and suggests that ARMC5 may participate in pathways regulating cell adhesion, migration, or immune interactions in the meningeal microenvironment.

Beyond meningiomas, ARMC5 has been implicated more broadly in immune function and lymphocyte biology in experimental models, but such data were not included among the provided resources and therefore cannot be detailed here. The possibility that ARMC5 mutations might influence systemic immune responses, inflammatory states, or susceptibility to infections in PBMAH patients is an area worthy of future study but currently lacks robust human evidence.

### 6.6 Upstream vs Downstream Mechanisms and Cell Types Involved

In terms of mechanistic hierarchy, ARMC5 germline and somatic mutations are upstream events that initiate the tumor-susceptible state and nodular hyperplasia, respectively.[1][4][11][20] Downstream of ARMC5 inactivation, cellular processes such as altered apoptosis, proliferative signaling, and steroidogenic regulation are perturbed, leading to macronodule formation and dysregulated cortisol synthesis.[1][6] Further downstream, cAMP/PKA signaling and aberrant GPCR expression in nodules integrate multiple trophic inputs and confer complex hormonal responsiveness, while paracrine ACTH production via intra-adrenal corticotropes amplifies local MC2R-driven cortisol production.[5][9] At the systemic level, chronic hypercortisolism drives metabolic syndrome, cardiovascular disease, and neuropsychiatric changes, which are the most clinically apparent outcomes.

The primary cell type involved is the adrenocortical cell, particularly in the zona fasciculata, which normally produces cortisol under ACTH regulation and expresses steroidogenic enzymes such as CYP11B1 and CYP17A1.[5][9] Within PBMAH nodules, adrenocortical cells may differentiate into various phenotypes with distinct lipid content and steroidogenic capacity, and small clusters of ACTH-producing cells exhibit mixed features that blur the line between classical cortical and corticotrope phenotypes.[5] In the meningioma component of the syndrome, meningeal cells, particularly arachnoid cap cells, are the relevant cell type undergoing ARMC5-driven transformation.[20] The exact Cell Ontology identifiers for these cell types are not provided here but would include classes corresponding to adrenocortical cells and meningeal cells.

In summary, the pathophysiology of ARMC5-related PBMAH is a multistep process beginning with germline ARMC5 loss-of-function, progressing through somatic second hits and adrenal nodular hyperplasia, and culminating in complex alterations in intra-adrenal signaling and systemic cortisol excess that together produce the heterogeneous clinical phenotype. The disease exemplifies how a single tumor suppressor gene can influence multiple organs through tissue-specific two-hit events and shared downstream endocrine pathways.[1][4][5][8][9][18][20]

## 7. Anatomical Structures and Localization

The primary anatomical structures affected in ARMC5-related PBMAH are the adrenal glands, specifically both adrenal cortices, which exhibit marked bilateral enlargement due to multiple macronodular lesions.[1][5][8][9] Radiologically, computed tomography (CT) or magnetic resonance imaging (MRI) reveals “bilaterally enlarged adrenal glands with multiple nodules,” often with nodules measuring up to 2–3 cm or more in diameter in each gland.[1][20] The normal adrenal architecture, consisting of a thin cortex surrounding a central medulla, is replaced by a lobulated, nodular contour, although the medulla itself is generally preserved. The bilateral nature of the disease is a key distinguishing feature from unilateral adrenal adenomas or carcinomas causing Cushing syndrome, and reflects the systemic distribution of germline ARMC5 mutations across both glands.

At the tissue level, the adrenal cortex is composed of three histological zones: zona glomerulosa (mineralocorticoid production), zona fasciculata (glucocorticoid production), and zona reticularis (androgen production). In PBMAH, nodules typically arise predominantly from the zona fasciculata/reticularis regions, consistent with their cortisol-secreting phenotype, although nodules can display mixed features. Histopathologically, PBMAH nodules consist of benign adrenocortical cells, often with variable lipid content giving rise to clear or compact cell morphology, and may show multinodular hyperplasia with intervening atrophic cortical tissue corresponding to regions suppressed by chronic hypercortisolism.[5][9] Immunohistochemistry may show expression of steroidogenic enzymes such as CYP11B1 and CYP17A1 in nodular tissue, supporting their glucocorticoid-producing capacity, but detailed profiling in ARMC5-mutated versus non-mutated PBMAH has not been comprehensively standardized.

Beyond the adrenals, the meninges are increasingly recognized as a secondary anatomical site in the ARMC5 tumor spectrum. In the reported ARMC5 tumor syndrome families, imaging and histopathology revealed multiple intracranial meningiomas, most often located along the convexities or falx cerebri, with WHO grade I meningothelial histology.[18][20] These tumors arise from arachnoid cap cells within the meninges and form well-circumscribed, dural-based masses that can cause focal neurological symptoms or be discovered incidentally on imaging. The presence of ARMC5 biallelic inactivation in these meningiomas underscores that ARMC5’s role extends beyond adrenal cortex to meningeal tissues, although other organs such as pancreas or kidney do not appear to be uniformly involved, as illustrated by the absence of somatic ARMC5 mutations in a pancreatic tumor from an ARMC5-mutated patient.[20]

From a systemic perspective, ARMC5-related PBMAH involves multiple body systems through the endocrine effects of cortisol excess. The cardiovascular system is affected through hypertension, endothelial dysfunction, and increased risk of atherosclerotic disease.[9][16][19] The metabolic system is impacted via insulin resistance, central obesity, dyslipidemia, and type 2 diabetes mellitus.[5][9][19] The musculoskeletal system suffers from bone mineral loss and muscle wasting, contributing to osteoporosis and sarcopenia.[5][19] The central nervous system experiences neuropsychiatric effects including mood disorders, cognitive impairment, and, in some cases, compressive symptoms from meningiomas.[5][18][20] These systemic manifestations arise not from local structural lesions but from the widespread hormonal milieu created by bilateral adrenal hyperfunction.

Subcellular localization of ARMC5 protein has not been extensively documented in the provided abstracts, but as an armadillo repeat–containing protein, ARMC5 is likely to function in the cytoplasm and possibly the nucleus, mediating protein–protein interactions that influence transcriptional regulation or signal transduction. The observation that ARMC5 overexpression alters cell survival suggests involvement in pathways controlling apoptosis or cell cycle progression, which often involve nuclear and cytoplasmic signaling complexes.[1] However, without direct immunolocalization data in adrenal tissue, precise subcellular compartment assignments remain tentative.

Anatomically, ARMC5-related PBMAH is bilateral, involving both left and right adrenal glands, typically symmetrically but with potential differences in nodule size and distribution between sides.[1][5][9][17][19] Surgical series of unilateral adrenalectomy often choose the side with the larger or more active gland, but both glands are pathologically involved, and residual contralateral disease can drive recurrence of hypercortisolism.[17] This bilateral, multifocal pattern has important implications for surgical planning and long-term follow-up.

In ontological terms, the affected structures correspond to adrenal gland (an endocrine organ in the retroperitoneum), adrenal cortex (cortical tissue), and meninges (particularly cranial meninges) for the primary and secondary tumor sites. MONDO:0014416 (ACTH-independent macronodular adrenal hyperplasia 2) captures the disease entity affecting these structures.[14] More granular UBERON identifiers for adrenal gland and meninges were not provided in the available resources but would be appropriate additions in a structured knowledge base.

## 8. Temporal Development, Onset, and Progression

ARMC5-related PBMAH is typically an adult-onset disorder with a chronic, insidious course. Most PBMAH patients, including those with ARMC5 mutations, are diagnosed in their fourth to sixth decades of life, often when evaluating adrenal incidentalomas detected on imaging performed for unrelated reasons or when investigating hypertension, diabetes, or unexplained Cushingoid features.[3][5][9][19] The 2022 Nature Reviews Endocrinology article notes that PBMAH is “mostly diagnosed in adults aged 45–60 years,” emphasizing that despite its genetic basis, the clinical onset is delayed relative to congenital adrenal hyperplasias.[3] The Russian cohort confirms this demographic pattern, with a median age of 60 years in 110 PBMAH patients.[19]

The onset pattern is usually insidious and chronic rather than acute. Adrenal nodules grow slowly over years, and cortisol excess accumulates gradually, leading to subtle metabolic changes and often nonspecific symptoms before full-blown Cushing syndrome manifests.[5][9][19] As a result, early disease stages may be asymptomatic or present only with mild autonomous cortisol excess in the absence of overt Cushingoid stigmata. In the Russian series, a substantial proportion of patients had hormonally inactive PBMAH or mild autonomous cortisol excess, yet already had significant rates of metabolic comorbidities, illustrating how the disease can evolve silently over long periods.[19] Within ARMC5-mutated families, longitudinal observations show that some mutation carriers exhibit normal adrenal imaging and hormonal profiles in early adulthood but develop nodular hyperplasia and hypercortisolism later in life, consistent with an age-dependent accumulation of somatic second hits and clonal expansion.[8][18][20]

Disease progression in ARMC5-related PBMAH can be conceptualized in several stages. An early preclinical stage involves germline ARMC5 mutation carriers with structurally normal adrenals and normal cortisol secretion; this stage may last for decades and is identifiable only through genetic testing in families.[2][4][8][18] An intermediate stage involves the development of small bilateral adrenal nodules with or without mild cortisol hypersecretion, often discovered incidentally; this corresponds clinically to PBMAH with hormonally inactive or mild autonomous cortisol excess.[5][9][19] A later stage involves progression to larger macronodules and clearly autonomous cortisol secretion, culminating in overt Cushing syndrome with systemic manifestations.[5][6][9][19] Additional stages may include development of extra-adrenal tumors such as meningiomas in a subset of patients, and the post-treatment phase following unilateral or bilateral adrenalectomy, characterized by either controlled cortisol levels with residual disease or full adrenal insufficiency requiring lifelong replacement.[17][18][20]

The rate of progression across these stages is highly variable. Some ARMC5 mutation carriers remain asymptomatic with stable adrenal imaging and hormonal profiles for many years, while others progress relatively quickly to overt Cushing syndrome and require surgical intervention.[2][6][8] Factors that might influence progression rate include the number, timing, and functional impact of somatic second hits in adrenal cells; the presence of aberrant GPCR expression; individual differences in adrenal sensitivity to trophic signals; and general health factors such as obesity or systemic inflammation, though these remain speculative without longitudinal mechanistic studies.

Remission patterns in ARMC5-related PBMAH are largely treatment-induced rather than spontaneous. Bilateral adrenalectomy provides definitive control of hypercortisolism at the cost of permanent adrenal insufficiency, while unilateral adrenalectomy can induce remission of Cushing syndrome in a high proportion of patients but carries risks of persistent hypercortisolism or recurrence from the contralateral gland.[5][9][17] A 2020 analysis of 71 PBMAH cases treated with unilateral adrenalectomy reported that following surgery, 94.4% of patients had remission of hypercortisolism, but recurrence occurred in 19.4% and hypoadrenalism in 29.6% over follow-up; recurrence was more likely when the remaining gland was larger (≥3.5 cm) at baseline.[17] These data suggest that while unilateral adrenalectomy can successfully induce remission, the underlying bilateral disease biology persists, and the long-term course depends on residual adrenal mass and nodular activity.

Critical windows of vulnerability or opportunity for intervention likely include the transition from mild autonomous cortisol excess to overt Cushing syndrome, during which metabolic comorbidities become more entrenched, and the period before meningiomas grow large enough to cause neurological symptoms. Early identification of ARMC5 mutation carriers and careful monitoring of adrenal imaging and hormonal status could allow preemptive intervention at a stage when unilateral adrenalectomy or targeted medical therapy might control hypercortisolism with minimal long-term morbidity.[4][8][18][20] However, formal natural history studies specifically tracking ARMC5 mutation carriers over time are still limited.

Overall, ARMC5-related PBMAH is a lifelong condition with age-dependent penetrance, a chronic and often slowly progressive course, and treatment-dependent remission patterns, highlighting the importance of longitudinal care and individualized timing of interventions.[2][3][5][8][9][17][18][19][20]

## 9. Inheritance, Epidemiology, and Population Characteristics

ARMC5-related primary bilateral macronodular adrenal hyperplasia follows an autosomal dominant inheritance pattern with incomplete penetrance at the level of clinically overt disease.[2][4][11][14][15][18][20] Heterozygous germline ARMC5 mutations are transmitted from affected parents to their offspring with a 50% probability, and multiple families have been documented in which several first-degree relatives carry the same pathogenic variant but exhibit variable expression, ranging from overt Cushing syndrome and large bilateral nodules to subclinical hypercortisolism or normal adrenal imaging and hormone profiles.[2][6][8][18][20] MedGen and OMIM both describe ACTH-independent macronodular adrenal hyperplasia 2 as “autosomal dominant tumor susceptibility with syndromic incomplete penetrance, as a second hit to the ARMC5 gene is required to develop macronodular hyperplasia,” explicitly recognizing the two-hit mechanism and incomplete clinical penetrance.[11][14][15]

The penetrance of adrenal hyperplasia and hypercortisolism among ARMC5 mutation carriers has not been precisely quantified in large, unselected family cohorts, but available data suggest that many carriers develop at least subclinical adrenal changes by late adulthood. In the Chinese PBMAH families studied by Yu et al., all three families harbored ARMC5 pathogenic germline mutations, and multiple family members with the mutation displayed various clinical manifestations, including overt hypercortisolism, subclinical Cushing syndrome, and adrenal nodules of different sizes.[8] In the ARMC5 tumor syndrome family, several relatives carrying the germline frameshift mutation had PBMAH, and some also developed meningiomas, while others had yet to manifest clinically significant disease at the time of study.[20] These observations support both variable expressivity and age-dependent penetrance.

Epidemiologically, PBMAH itself is a rare cause of Cushing syndrome and an even rarer cause of adrenal incidentalomas, with prevalence estimates complicated by underdiagnosis and the overlap with other adrenal disorders.[3][5][9][19] PBMAH is generally considered to account for 1–2% of endogenous Cushing syndrome cases in most series, although more recent imaging-based studies suggest that bilateral adrenal enlargements with subclinical cortisol excess may be more common than previously recognized, especially in older adults.[5][9] Within the PBMAH population, ARMC5 mutations are responsible for approximately 20–25% of apparently sporadic cases and around 80% of familial cases, as summarized by the 2022 Nature Reviews Endocrinology article and the 2025 ARMC5 variant compendium.[3][4] This implies that ARMC5-related PBMAH is itself a rare disorder, likely affecting at most a few individuals per million in the general population, but more common among patients presenting with bilateral adrenal hyperplasia and Cushing syndrome.

Population demographics of PBMAH show a female predominance and a tendency toward diagnosis in middle to older age, but these figures are influenced by referral and detection bias.[5][9][19] The Russian cohort of 110 PBMAH patients found that 79.1% were women and the median age was 60 years, which is consistent with other cohorts and suggests that either women may be more susceptible to adrenal hyperplasia or more likely to undergo imaging and endocrine evaluation.[19] However, in ARMC5-mutated families, both men and women are affected, and specific sex differences in penetrance or phenotype have not been rigorously quantified.[2][6][8][18][20]

Ethnically, ARMC5 mutations have been reported in diverse populations, including European, Brazilian, Chinese, and other ancestries, suggesting that the disorder is pan-ethnic.[1][2][4][6][8][18][20] The 2018 PLoS One study documenting ARMC5 pathogenic mutations in familial and sporadic PBMAH in Chinese patients underscores that ARMC5-related PBMAH is not confined to Western populations and that ARMC5 screening is relevant in Asian cohorts as well.[8] No specific founder mutations have been definitively established, although some recurrent truncating variants such as Arg267Ter (R267X) and certain frameshifts appear in multiple unrelated families, potentially reflecting mutational hotspots rather than founder effects.[1][4][11][15] Population allele frequency data from gnomAD and other databases show that clearly pathogenic ARMC5 variants are extremely rare or absent in the general population, consistent with their deleterious impact, while some missense variants associated with hypertension risk have higher frequencies in specific ancestries, such as African or South Asian populations.[4][16]

Genetic anticipation has not been reported in ARMC5-related PBMAH; successive generations do not show progressively earlier onset or more severe disease that would suggest repeat expansion mechanisms. Germline mosaicism has not been systematically investigated but could in principle account for occasional de novo cases or discordances between parental genotypes and offspring phenotypes. Consanguinity does not play a major role, as the inheritance pattern is autosomal dominant with heterozygous germline mutations; homozygous ARMC5 loss-of-function has not been reported in humans and might be incompatible with normal development.

Carrier frequency estimates for ARMC5 pathogenic variants in the general population are uncertain but likely extremely low given their absence or near-absence in large population databases and the rarity of PBMAH presentations.[4][11][13][15] However, the hypertension association study in Blacks suggests that certain ARMC5 variants, not necessarily classic PBMAH-causing alleles, may be present at measurable frequencies in specific populations and influence blood pressure, underscoring the need for careful interpretation of ARMC5 variants in different clinical contexts.[16]

In sum, ARMC5-related PBMAH is a rare, autosomal dominant tumor-susceptibility syndrome with incomplete penetrance and variable expressivity, affecting multiple ancestries and typically presenting in mid to late adulthood, often in women, with a prevalence far below that of more common endocrine and cardiovascular disorders but with significant clinical consequences for affected individuals and families.[2][3][4][5][6][8][9][11][14][15][18][19][20]

## 10. Diagnostics and Screening

### 10.1 Clinical and Biochemical Evaluation

The diagnostic approach to ARMC5-related PBMAH builds on general principles for evaluating Cushing syndrome and adrenal incidentalomas, with specific attention to bilateral adrenal morphology and the possibility of a genetic etiology. A 2019 Endocrine-Related Cancer review outlines that the diagnostic workup for PBMAH includes detailed hormonal evaluation and imaging characterization.[9] In incidentally detected PBMAH, hormonal assessment encompasses screening for primary aldosteronism, pheochromocytoma, and autonomous cortisol secretion, typically using the 1 mg overnight dexamethasone suppression test (1 mg-DST) as the initial tool.[9] Failure of serum cortisol to suppress below a defined threshold after 1 mg dexamethasone suggests autonomous cortisol secretion and warrants further evaluation with 24-hour urinary free cortisol measurements, late-night salivary cortisol, and plasma ACTH levels.

In the Russian PBMAH cohort, hormonal evaluation revealed a median cortisol level after 1 mg-DST of 173.8 nmol/L, low ACTH levels (median 3.35 pg/mL), and elevated 24-hour urinary free cortisol values, reflecting autonomous cortisol production with negative feedback on the pituitary.[19] Similar biochemical profiles are reported in ARMC5-mutated PBMAH series, though detailed stratification by genotype is not always available.[1][2][6][8] Dynamic testing for aberrant receptor–mediated cortisol responses—for example, measuring cortisol changes in response to mixed meals, vasopressin, metoclopramide, or other stimuli—can reveal idiosyncratic cortisol responses and support a diagnosis of PBMAH with aberrant GPCR expression, but these tests are more specialized and not uniformly performed.[5][9]

Measurement of plasma ACTH plays a key role in distinguishing adrenal from pituitary causes of Cushing syndrome. In ARMC5-related PBMAH, systemic ACTH is typically low or low-normal due to negative feedback from chronic cortisol excess, even though intra-adrenal ACTH production may be elevated within nodules.[5][9] This pattern—low ACTH with bilateral adrenal enlargement—helps narrow the differential diagnosis to PBMAH or other rare bilateral adrenal hyperplasias, such as primary pigmented nodular adrenocortical disease (PPNAD), rather than pituitary Cushing disease or ectopic ACTH syndrome.

### 10.2 Imaging Studies

Radiologic imaging is central to diagnosing PBMAH and ARMC5-related disease. Cross-sectional imaging by CT or MRI reveals bilateral adrenal enlargement with multiple nodules, differentiating PBMAH from unilateral adenomas or carcinomas.[1][5][8][9][19] Nodules often exhibit low attenuation on CT (reflecting lipid-rich adrenocortical tissue) and variable contrast enhancement, and can measure anywhere from 1 cm to several centimeters in diameter. In the ARMC5 tumor syndrome report, CT scans showed “bilaterally enlarged adrenal glands with multiple nodules (up to 3.0 cm on the right side), with little and inhomogeneous enhancement after the administration of a contrast agent.”[20] Radiologic evaluation also helps exclude other pathologies such as metastases or pheochromocytomas.

Functional imaging modalities, such as adrenal scintigraphy with ^131I-6β-iodomethyl-19-norcholesterol (NP-59) or positron emission tomography (PET) with specific tracers, have been employed in selected PBMAH cases to assess differential nodule function and guide unilateral adrenalectomy, but standardized protocols are lacking.[5][9][17] Imaging of the brain by MRI may be indicated in ARMC5 mutation carriers or PBMAH patients with neurological symptoms, given the association with meningiomas, and can reveal dural-based, enhancing masses consistent with meningiomas.[18][20]

### 10.3 Histopathology and Pathology Findings

Histological examination of adrenal tissue after adrenalectomy confirms the diagnosis of macronodular hyperplasia. Grossly, adrenal glands are enlarged and studded with multiple nodules, often with a bosselated surface. Microscopically, nodules are composed of benign adrenocortical cells with variable cytoplasmic lipid content, arranged in nests or cords, with a background of atrophic cortex between nodules, reflecting suppression by cortisol excess.[5][9] Mitotic figures are rare, and there is no vascular or capsular invasion, distinguishing these lesions from adrenocortical carcinoma. Immunohistochemistry can demonstrate expression of steroidogenic enzymes consistent with cortisol synthesis; however, specific patterns in ARMC5-mutated versus non-mutated PBMAH have not been fully delineated in the available abstracts.

In meningiomas associated with ARMC5 mutations, neuropathological examination reveals WHO grade I meningothelial tumors, with typical histologic features such as whorls of meningothelial cells and psammoma bodies.[18][20] Molecular analysis confirms the presence of biallelic ARMC5 inactivation in these meningiomas, supporting their inclusion in the ARMC5 tumor spectrum.[20]

### 10.4 Genetic Testing Strategies

Genetic testing plays an increasingly important role in the diagnosis and management of PBMAH, particularly for identifying ARMC5-related disease and enabling cascade testing in families. The Genetic Testing Registry (GTR) lists ACTH-independent macronodular adrenal hyperplasia 2 as a condition associated with ARMC5, with multiple laboratories offering ARMC5 sequencing as part of adrenal or Cushing syndrome gene panels or as single-gene tests.[10] Given the diversity of ARMC5 variants and the absence of a limited hotspot region, full coding-sequence and intron–exon boundary sequencing of ARMC5 is recommended, typically using next-generation sequencing (NGS) approaches.

Whole-exome sequencing (WES) and whole-genome sequencing (WGS) have been instrumental in the discovery of ARMC5 and KDM1A as PBMAH genes and remain valuable in cases where targeted panels are negative or where a broader multitumor syndrome is suspected.[1][2][3][8] However, for routine clinical diagnosis in known PBMAH cases, targeted NGS panels that include ARMC5, KDM1A, PDE11A, and other endocrine tumor genes may be more cost-effective and efficient.[2][4][8] Single-gene testing of ARMC5 is appropriate in families with a strong history of PBMAH or in individuals with characteristic bilateral adrenal macronodular enlargement and Cushing syndrome, particularly when ARMC5 mutations have been identified in relatives.[2][4][18][20]

Chromosomal microarray, karyotyping, fluorescence in situ hybridization (FISH), mitochondrial DNA testing, and repeat expansion assays are not routinely indicated in ARMC5-related PBMAH, as large-scale chromosomal abnormalities and mitochondrial defects have not been implicated in this disease.[4][11][15] Structural variants such as intragenic deletions can occur but are generally detectable with high-coverage NGS and appropriate bioinformatic pipelines; in select cases with convincing clinical suspicion and negative sequencing, copy-number analysis focused on ARMC5 may be considered.[4]

Interpretation of ARMC5 variants relies on standard ACMG/AMP guidelines, integrating variant type, population frequency, segregation data, functional evidence, and tumor sequencing data. The 2025 ARMC5 variant compendium provides a valuable framework for classifying variants by pathogenicity, while ClinVar entries offer clinical assertions from multiple laboratories.[4][13] Variants of uncertain significance require cautious interpretation and should not be used as the sole basis for invasive interventions.

### 10.5 Clinical Criteria and Differential Diagnosis

Standardized diagnostic criteria specific to ARMC5-related PBMAH have not been formalized in society guidelines, but PBMAH itself is diagnosed based on the presence of bilateral adrenal macronodular hyperplasia (typically nodules ≥1 cm bilaterally) and biochemical evidence of autonomous cortisol secretion, with or without overt Cushing syndrome.[5][9] Within this framework, ARMC5-related PBMAH is suspected when there is a family history of PBMAH or Cushing syndrome, presence of meningiomas, early or severe disease, or identification of germline ARMC5 mutations. Differentiating PBMAH from other causes of Cushing syndrome is critical and involves evaluation of ACTH levels, pituitary MRI, and imaging of the adrenals and other potential ectopic ACTH sources.

The differential diagnosis includes pituitary Cushing disease (ACTH-dependent), ectopic ACTH syndrome from neuroendocrine tumors, unilateral cortisol-producing adrenal adenomas or carcinomas, primary pigmented nodular adrenocortical disease (PPNAD), and exogenous glucocorticoid exposure.[5][9] PBMAH is distinguished by low or suppressed ACTH, bilateral macronodular adrenal enlargement, and, in ARMC5-related cases, a genetic background of ARMC5 mutations. PPNAD, often associated with Carney complex, typically presents with multiple small pigmented nodules and a different genetic basis (e.g., PRKAR1A mutations), and imaging may show normal-sized or slightly enlarged adrenals with micronodular changes rather than large macronodules.[5][9] Unilateral adenomas produce a single dominant mass with contralateral adrenal atrophy, while carcinomas show radiologic features such as irregular margins, necrosis, and invasion.

### 10.6 Screening

Screening for ARMC5-related PBMAH in the general population is not indicated, given the rarity of the disease. However, targeted screening within families and in specific clinical contexts is appropriate. For families in which a pathogenic germline ARMC5 variant has been identified, cascade genetic testing of first-degree relatives is recommended to identify carriers, who can then undergo periodic clinical, biochemical, and imaging surveillance for adrenal nodular disease and possibly meningiomas.[2][4][8][18][20] Yu et al. emphasized that “ARMC5 screening in PBMAH family members [is important] to detect patients with insidious PBMAH,” reinforcing the role of genetic cascade screening.[8] There are no established newborn screening programs for ARMC5-related PBMAH, as clinical manifestations usually arise in adulthood and early detection in infancy would not change immediate management.

In summary, diagnosis of ARMC5-related PBMAH relies on integrating endocrine testing, bilateral adrenal imaging, histopathology when available, and genetic testing for ARMC5 mutations, with a focus on distinguishing this entity from other causes of Cushing syndrome and leveraging genetic information for family screening and personalized management.[1][2][4][5][8][9][13][17][18][19][20]

## 11. Outcomes, Prognosis, and Complications

The prognosis of ARMC5-related PBMAH is shaped by the severity and duration of cortisol excess, the effectiveness and timing of interventions to control hypercortisolism, and the burden of associated tumors such as meningiomas. As with other forms of Cushing syndrome, untreated or inadequately controlled hypercortisolism confers increased morbidity and mortality due to cardiovascular disease, infections, thromboembolic events, and metabolic complications.[5][9][19] Although specific survival statistics for ARMC5-mutated PBMAH are lacking, extrapolation from broader Cushing syndrome cohorts suggests that normalization of cortisol levels improves, but may not fully normalize, long-term survival and cardiovascular risk.

Morbidity in ARMC5-related PBMAH is substantial, particularly in patients with overt Cushing syndrome or prolonged mild autonomous cortisol excess. The Russian PBMAH cohort demonstrates high prevalences of arterial hypertension (87.8%), diabetes mellitus (53.7%), obesity (56%), and osteoporosis (7.3%) among patients with overt Cushing syndrome, MACE, and even hormonally inactive disease, underscoring that structural adrenal pathology and subtle hormonal disturbances can significantly impact health.[19] These comorbidities contribute to reduced quality of life, increased healthcare utilization, and increased risk of cardiovascular events, fractures, and disability. ARMC5-mutated patients appear to have more severe hypercortisolism than those without ARMC5 mutations, as indicated by the Faucz et al. study where all ARMC5 mutation carriers had clinical Cushing syndrome, suggesting that ARMC5-related PBMAH may be associated with a particularly high morbidity burden.[6]

Surgical outcomes influence prognosis considerably. Unilateral adrenalectomy achieves remission of hypercortisolism in the majority of PBMAH patients but is associated with risks of recurrence and hypoadrenalism. The 2020 analysis of 71 PBMAH cases treated with unilateral adrenalectomy reported a remission rate of 94.4%, with recurrence in 19.4% of cases and hypoadrenalism in 29.6%.[17] The size of the remaining adrenal gland at the time of surgery was predictive: when the contralateral gland was ≥3.5 cm, persistent Cushing syndrome occurred in 21.4% and recurrence in 27.3% after about 20 months, whereas when the remaining gland was <3.5 cm, Cushing syndrome resolved in all cases and recurrence occurred in 21.2% after a much longer interval (65.6 months on average).[17] These figures highlight that while unilateral adrenalectomy can confer substantial medium-term control, careful and long-term monitoring is necessary, and some patients may eventually require contralateral adrenalectomy or medical therapy.

Bilateral adrenalectomy, while definitive in eliminating hypercortisolism and thereby reducing Cushing-related morbidity, results in permanent adrenal insufficiency requiring lifelong glucocorticoid and mineralocorticoid replacement.[5][9] Adrenal insufficiency carries its own risks, including adrenal crises in the setting of stress or illness and chronic fatigue or quality-of-life impairments due to difficulties in fine-tuning replacement doses. Thus, the choice between unilateral and bilateral adrenalectomy must balance the risks of recurrence versus lifelong hormone dependency.

Extra-adrenal tumors, particularly meningiomas, add another layer of prognostic complexity in ARMC5-related disease. Meningiomas are generally benign, slow-growing tumors with favorable prognosis after surgical resection or observation, but multiple or large lesions can cause significant neurological morbidity, including seizures, focal deficits, or raised intracranial pressure.[18][20] The ARMC5 tumor syndrome reports suggest that ARMC5 mutation carriers may be at increased risk of multiple meningiomas, which may require repeated neurosurgical interventions or long-term imaging surveillance.[18][20] Although meningiomas themselves rarely cause mortality, their presence contributes to morbidity and impacts quality of life.

Quality of life in ARMC5-related PBMAH is influenced by the chronicity of hypercortisolism, the psychological effects of Cushing syndrome, the burden of comorbidities, and the demands of lifelong hormone replacement or surveillance. Studies of Cushing syndrome more broadly document significant impairments in physical functioning, mental health, social functioning, and vitality, even years after biochemical remission, due to residual comorbidities, cognitive changes, and emotional distress.[9] While disease-specific quality of life data for ARMC5-mutated PBMAH are not available, similar patterns are likely, especially in patients with prolonged exposure to cortisol excess or repeated surgeries.

Prognostic factors in ARMC5-related PBMAH likely include age at diagnosis, degree and duration of cortisol excess, presence of cardiovascular risk factors, size and number of adrenal nodules, size of the contralateral gland after unilateral adrenalectomy, ARMC5 mutation type, and presence of extra-adrenal tumors such as meningiomas. Faucz et al.’s observation that ARMC5 mutations are associated with clinically severe Cushing syndrome suggests that genotype (ARMC5-mutated vs non-mutated PBMAH) may be a prognostic marker for disease severity and potential need for more aggressive management.[6] The 2020 unilateral adrenalectomy study implies that imaging measures of adrenal size can predict persistence and recurrence risk.[17] ARMC5 mutational class (truncating vs missense) may also influence penetrance and severity, though systematic genotype–phenotype correlations are still evolving.[4][18]

In the absence of controlled long-term survival studies specific to ARMC5-related PBMAH, clinicians must extrapolate from broader Cushing syndrome data and individual case experience. Nonetheless, it is clear that timely diagnosis and effective control of hypercortisolism substantially improve prognosis by reducing cardiovascular and metabolic complications, and that genetic diagnosis enables appropriate surveillance for extra-adrenal tumors and familial counseling, which further refines risk stratification and management.[3][5][6][8][9][17][18][19][20]

## 12. Treatment and Management

### 12.1 General Principles and Therapeutic Goals

The primary therapeutic goal in ARMC5-related PBMAH is to normalize or adequately control cortisol secretion to prevent or ameliorate the systemic complications of chronic hypercortisolism, while minimizing treatment-related morbidity and preserving as much adrenal function as feasible.[5][9] Additional goals include managing associated comorbidities such as hypertension, diabetes, obesity, osteoporosis, and psychiatric symptoms, and addressing extra-adrenal tumors such as meningiomas when present.[5][9][18][19][20] Management strategies must be individualized based on the severity of cortisol excess, presence of symptoms and comorbidities, size and functional status of adrenal nodules, age and comorbid conditions of the patient, genetic context (ARMC5 vs other genes), and patient preferences regarding surgery versus medical therapy.

### 12.2 Surgical Management

Surgery is the mainstay of definitive therapy for PBMAH with overt Cushing syndrome, and its application in ARMC5-related disease follows the same principles. Bilateral adrenalectomy eliminates the source of cortisol excess and is curative in terms of hypercortisolism, but at the cost of lifelong adrenal insufficiency requiring steroid replacement.[5][9] Historically, bilateral adrenalectomy was the standard approach for PBMAH with severe Cushing syndrome, particularly in the pre-genetic era when bilateral disease was often advanced at diagnosis. With improved understanding of the disease and better imaging and endocrine assessment, unilateral adrenalectomy has emerged as a viable alternative in selected patients.

Unilateral adrenalectomy aims to reduce cortisol secretion sufficiently to resolve hypercortisolism while preserving some residual adrenal function in the contralateral gland.[5][9][17] The 2020 analysis of 71 PBMAH cases provides the most detailed data on this approach: remission of hypercortisolism was achieved in 94.4% of cases, recurrence occurred in 19.4%, and hypoadrenalism developed in 29.6%.[17] The study also demonstrated that outcome was strongly related to the size of the remaining adrenal gland; smaller glands (<3.5 cm) at the time of surgery were associated with complete resolution and later, less frequent recurrence, whereas larger glands (≥3.5 cm) were associated with higher rates of persistent or recurrent Cushing syndrome.[17] These findings suggest that careful preoperative imaging assessment of both adrenals is critical in planning unilateral adrenalectomy and in counseling patients regarding recurrence risk and the potential need for subsequent contralateral surgery.

In ARMC5-related PBMAH, the bilateral, multifocal nature of disease poses particular challenges for surgical decision-making. Because germline ARMC5 mutations predispose both glands equally, long-term recurrence from the contralateral gland may be more likely than in other PBMAH subtypes, although specific ARMC5-stratified data are limited. Genetic knowledge may, however, encourage more proactive surgical management, particularly in younger patients with severe hypercortisolism and ARMC5 mutations, to prevent cumulative damage. Laparoscopic adrenalectomy, when feasible, minimizes surgical morbidity, and intraoperative assessment of adrenal veins and nodules guides resection.

Surgical management of meningiomas in ARMC5 tumor syndrome follows standard neurosurgical practice. Asymptomatic small meningiomas may be surveilled with serial imaging, whereas symptomatic or growing tumors typically undergo surgical resection. The presence of ARMC5 mutations in meningiomas does not change standard treatment, but awareness of the tumor predisposition may prompt more vigilant CNS imaging in ARMC5 mutation carriers.[18][20]

### 12.3 Medical Therapy

Medical therapy for ARMC5-related PBMAH targets cortisol synthesis or action and is particularly relevant in patients who are not surgical candidates, those awaiting surgery, or those with residual hypercortisolism after unilateral adrenalectomy. Steroidogenesis inhibitors such as ketoconazole, metyrapone, osilodrostat, and mitotane can be used to reduce cortisol production, although none have been studied specifically in ARMC5-mutated PBMAH cohorts.[5][9] These agents inhibit enzymes in the cortisol synthesis pathway (e.g., CYP11B1, CYP17A1), leading to reduced cortisol output and improvement in Cushing symptoms, but require careful monitoring for hepatotoxicity, adrenal insufficiency, and other side effects. In PBMAH, high total adrenal mass may necessitate relatively high doses of inhibitors, and long-term medical management may be challenging due to side effects and cost.

An intriguing avenue of therapy in PBMAH involves targeting aberrant hormone receptors and their ligands. Aberrant expression of GIP receptors, vasopressin receptors, beta-adrenergic receptors, or others in adrenal nodules means that cortisol secretion can be modulated by altering stimulation of these receptors.[5][9] For example, in GIP-dependent PBMAH (more often associated with KDM1A mutations), dietary modification or somatostatin analogues may reduce postprandial cortisol spikes, while beta-blockers could attenuate catecholamine-responsive cortisol secretion in cases with aberrant adrenergic receptors.[5][9] The 2014 review suggested that the discovery of intra-adrenal ACTH production and aberrant receptor regulation “opens new horizons for eventual medical therapy using melanocortin-2 receptor and G-protein-coupled receptor antagonists.”[5] In ARMC5-mutated PBMAH, the spectrum of aberrant receptors is similar to other PBMAH forms, so such targeted therapies could have a role, though they remain largely experimental and case-based at present.

Glucocorticoid receptor antagonists such as mifepristone can ameliorate clinical consequences of hypercortisolism by blocking cortisol action at target tissues, without affecting cortisol levels themselves, and may be useful palliative or bridging therapies in selected patients unsuitable for surgery or steroidogenesis inhibitors.[5][9] However, their use requires specialized expertise and careful monitoring of side effects, including hypokalemia and endometrial thickening in women.

### 12.4 Supportive and Comorbidity Management

Supportive management of ARMC5-related PBMAH centers on aggressive treatment of comorbid conditions and mitigation of complications. Hypertension should be managed according to standard guidelines, often requiring combination antihypertensive therapy, and may improve after control of hypercortisolism.[9][16][19] Diabetes and impaired glucose tolerance require appropriate lifestyle interventions and pharmacotherapy, with insulin sensitizers such as metformin and, when indicated, insulin therapy, and metabolic control often improves following reduction of cortisol levels.[9][19] Osteoporosis screening and treatment with bisphosphonates, vitamin D, and calcium may be necessary to prevent fractures, and vertebral fractures should be actively sought in symptomatic patients.[5][19] Psychiatric and psychological support is essential for managing mood disorders, anxiety, and cognitive complaints associated with Cushing syndrome and its treatments.[5][9]

Patients who undergo bilateral adrenalectomy require lifelong glucocorticoid and mineralocorticoid replacement, stress-dose education, and emergency hydrocortisone injection kits to prevent adrenal crisis.[5][9] Those with unilateral adrenalectomy should be monitored for hypoadrenalism in the early postoperative period and, in the longer term, for recurrence of hypercortisolism. Endocrinologists, surgeons, primary care physicians, and, in ARMC5 tumor syndrome cases, neurologists or neurosurgeons must collaborate in a multidisciplinary team.

### 12.5 Experimental and Future Therapies

At present, there are no gene therapies, cell therapies, or RNA-based therapies in clinical use for ARMC5-related PBMAH. However, the clear genetic basis and tumor-suppressor mechanism invite speculation about future approaches, such as somatic gene replacement, genome editing (e.g., CRISPR-based correction of ARMC5 mutations), or targeted degradation of mutant ARMC5 protein. Such strategies are at a very early conceptual stage and would need to overcome major hurdles related to safe, efficient delivery to adrenal cortex and meninges and appropriate control of gene expression.

Functional genomics screens, such as CRISPR knockout or RNAi screens in adrenal cell lines, could help identify ARMC5-interacting partners and downstream effectors, which might be more tractable drug targets. Multi-omics profiling of ARMC5-mutated nodules versus non-mutated adrenal tissue, including transcriptomics, proteomics, and epigenomics, could reveal specific pathways amenable to pharmacologic modulation.

In summary, current treatment of ARMC5-related PBMAH relies on established surgical and medical approaches for Cushing syndrome and PBMAH, with personalized tailoring based on disease severity and patient context. Future therapies may leverage the genetic and molecular insights gained over the past decade to develop more targeted, less morbid interventions.[3][5][9][17][18][19][20]

## 13. Prevention, Counseling, and Risk Reduction

Given the genetic basis of ARMC5-related PBMAH, primary prevention in the sense of averting the occurrence of germline ARMC5 mutations is generally not feasible, except through reproductive options such as preimplantation genetic testing in families who know they carry a pathogenic variant. However, secondary and tertiary prevention strategies—aimed at early detection of disease in mutation carriers and prevention of complications in affected individuals—are highly relevant.

Genetic counseling is a cornerstone of prevention and risk management in ARMC5-related PBMAH. Once a pathogenic ARMC5 mutation is identified in an index patient, first-degree relatives should be offered genetic testing and counseling regarding the autosomal dominant inheritance pattern, incomplete penetrance, and variable expressivity.[2][4][8][18][20] Counselors should explain that a positive test does not guarantee overt Cushing syndrome or adrenal surgery but does confer an increased risk of developing adrenal nodular hyperplasia, hypercortisolism, and possibly meningiomas over the lifespan. Regular clinical, biochemical, and imaging surveillance can then be offered to mutation carriers, tailored to age and baseline findings, with the goal of detecting adrenal or meningeal lesions before severe complications arise.

Secondary prevention in ARMC5 mutation carriers might involve periodic baseline and follow-up measurement of blood pressure, fasting glucose and HbA1c, body mass index, and bone mineral density, as well as annual or biennial endocrine screening for autonomous cortisol secretion using 1 mg-DST and, if abnormal, additional tests.[4][8][19] Imaging of the adrenals by CT or MRI at baseline in adulthood and then at defined intervals could help identify the onset of nodular hyperplasia. CNS imaging with MRI might be considered in adulthood or when neurological symptoms arise, given the risk of meningiomas, although there is no consensus guideline on this practice yet.[18][20] The objective of such surveillance is to enable early intervention—surgical or medical—to prevent or limit the chronic exposure to cortisol excess that leads to cardiometabolic complications.

Tertiary prevention focuses on minimizing complications and disability in individuals who already have ARMC5-related PBMAH and may have undergone adrenalectomy or other interventions. This includes rigorous management of hypertension, diabetes, hyperlipidemia, osteoporosis, obesity, and psychiatric conditions, as outlined previously, with the aim of reducing long-term cardiovascular events, fractures, and functional impairment.[5][9][19] For patients with bilateral adrenalectomy, tertiary prevention includes avoiding adrenal crises through education, appropriate stress-dose steroid protocols, and access to emergency hydrocortisone, as well as periodic reassessment of replacement doses to minimize under- or overtreatment.

Behavioral interventions, although not disease-specific, can play an important role in reducing risk of complications. Encouraging smoking cessation, regular physical activity, healthy diets low in sodium and saturated fats, and weight management can reduce hypertension, diabetes, and cardiovascular risk, which are central determinants of morbidity in this condition.[9][19] While such interventions do not prevent the development of adrenal nodules or hypercortisolism per se, they provide resilience against the metabolic onslaught of cortisol excess and thus are important adjuncts to endocrine treatment.

Public health interventions at the population level are not targeted at ARMC5-related PBMAH given its rarity, but awareness among clinicians of PBMAH as a possible cause of bilateral adrenal lesions and Cushing syndrome, and of ARMC5 as a key genetic driver, can improve case detection and referral for appropriate genetic counseling and testing. Developing and disseminating clinical practice guidelines that incorporate genetic testing and family screening for PBMAH will further institutionalize these preventive strategies.

In reproductive counseling, options such as preimplantation genetic testing for monogenic disorders (PGT-M) may be discussed with ARMC5 mutation carriers who wish to avoid transmitting the variant, recognizing the ethical implications and weighing the variable penetrance and generally benign (though morbid) nature of ARMC5-related tumors. Prenatal diagnostic testing is technically feasible but rarely sought for this condition.

Overall, while primary prevention of ARMC5-related PBMAH is constrained by its genetic etiology, robust secondary and tertiary prevention strategies centered on genetic counseling, family screening, surveillance, and aggressive management of comorbidities can meaningfully reduce disease burden and improve outcomes in affected families.[2][4][5][8][9][18][19][20]

## 14. Other Species and Natural Disease

The available literature and databases summarized in the provided resources do not report naturally occurring ARMC5-related primary bilateral macronodular adrenal hyperplasia in non-human species. While spontaneous Cushing-like syndromes due to adrenal hyperplasia or tumors are well recognized in veterinary species such as dogs and horses, specific involvement of ARMC5 as a causal gene in these conditions has not been documented in the sources at hand. As such, ARMC5-related PBMAH currently appears to be a human-specific disease, or at least one that has not yet been identified and characterized in animals.

Orthologs of ARMC5 exist in many vertebrate species, given the conservation of armadillo repeat proteins, and it is likely that ARMC5 plays conserved roles in cellular homeostasis across taxa. However, without documented cases of ARMC5-mutated adrenal disease in animals, comparative pathology cannot be meaningfully elaborated. There is also no evidence that ARMC5-related PBMAH has zoonotic implications or that it can be transmitted between species, as it is a non-infectious, genetically determined tumor-suppressor syndrome.

The absence of reported animal analogues does not preclude the future discovery of ARMC5-associated adrenal diseases in domestic or laboratory animals, particularly as whole-genome sequencing becomes more widespread in veterinary diagnostics. For now, however, ARMC5-related PBMAH remains classified as a human Mendelian condition without a recognized natural counterpart in other species.

## 15. Experimental Models and Research Applications

Direct information about experimental animal models specifically targeting ARMC5 in the adrenal context is not present in the provided abstracts, but in vitro models and human tissue studies have already provided important mechanistic insights. Assié et al. employed cell-culture models to perturb ARMC5 expression, demonstrating that ARMC5 inactivation decreased steroidogenesis and that overexpression altered cell survival, thereby establishing a functional link between ARMC5 and key adrenal cellular processes.[1] These in vitro systems, likely based on adrenal cortical carcinoma cell lines or other steroidogenic cell lines, allow dissection of ARMC5’s roles in steroidogenic enzyme expression, apoptosis, and cell cycle regulation and can be leveraged for further studies using CRISPR-Cas9 gene editing, RNA interference, and pharmacologic perturbations.

Human adrenal tissue obtained at adrenalectomy provides another rich resource for research. Comparative analyses of nodular versus non-nodular cortex, ARMC5-mutated versus non-mutated nodules, and adrenal tissue from ARMC5 mutation carriers versus non-carriers can reveal differential gene expression, protein profiles, and signaling pathway activity. For example, the 2025 ARMC5 variant compendium incorporated tumor DNA sequencing to identify somatic second hits and loss-of-heterozygosity events, demonstrating the feasibility of integrating genomic data from multiple nodules within individual glands.[4] Extending such work to transcriptomics, proteomics, and epigenomics would enable a comprehensive systems-level understanding of how ARMC5 inactivation reshapes the adrenal cellular landscape.

Although not elaborated in the provided references, it is plausible that mouse models with targeted Armc5 disruption have been or will be generated to study in vivo consequences of ARMC5 loss. Such models could include constitutive heterozygous and homozygous knockouts, as well as adrenal cortex–specific conditional knockouts using Cre-lox technology. Heterozygous models might recapitulate aspects of the human tumor-susceptibility state, and adrenal-specific biallelic knockouts could model nodular hyperplasia and cortisol dysregulation. Crossing these models with reporter strains or other tumor-suppressor mutants might uncover genetic interactions and tissue-specific vulnerabilities. However, concrete details on such models are not contained within the provided sources and thus cannot be described here with confidence.

In terms of research applications, ARMC5-related PBMAH models can be used to explore fundamental questions of tumor suppressor biology in endocrine organs, such as how a gene influences both cell survival and hormone production, how bilateral, multifocal hyperplasias arise from germline mutations, and how local autocrine and paracrine signaling (e.g., intra-adrenal ACTH production) interacts with systemic hormonal axes. They also offer opportunities to test novel therapies that target aberrant receptor expression, intra-adrenal ACTH signaling, or downstream metabolic consequences in a controlled experimental context.

Future integration of functional genomics screens (e.g., genome-wide CRISPR knockout or activation screens) in ARMC5-deficient adrenal cells could identify synthetic lethal partners of ARMC5, opening the door to targeted therapies that exploit vulnerabilities unique to ARMC5-null cells. Likewise, drug screening in vitro or in ex vivo adrenal slice cultures from ARMC5-mutated PBMAH patients could prioritize compounds that normalize cortisol secretion or induce selective apoptosis in nodular cells.

In sum, while explicit details on animal models are lacking in the provided literature, existing and potential experimental models of ARMC5 loss in cell systems and, prospectively, in animals hold significant promise for advancing understanding and treatment of ARMC5-related PBMAH.[1][4]

## Conclusion

ARMC5-related primary bilateral macronodular adrenal hyperplasia (MONDO:0014416; OMIM:615954) is now firmly established as a genetically determined tumor-suppressor syndrome in which heterozygous germline inactivating variants in ARMC5 (HGNC:ARMC5) at 16p11.2 predispose to bilateral adrenocortical macronodular hyperplasia and variable autonomous cortisol excess, often accompanied by extra-adrenal tumors such as intracranial meningiomas.[1][3][4][11][14][15][18][20] Since the landmark discovery of ARMC5 mutations in 55% of PBMAH patients in a 2013 NEJM study, subsequent investigations have defined a broad and predominantly truncating mutational spectrum, confirmed a classic two-hit model with somatic inactivation of the second allele in adrenal nodules and meningiomas, and delineated ARMC5-related PBMAH as a distinct Mendelian entity within the heterogeneous PBMAH family.[1][2][4][8][20] Germline pathogenic ARMC5 variants account for roughly one-fifth to one-quarter of apparently sporadic PBMAH and the great majority of familial cases, making ARMC5 the single most important gene in this disease space.[3][4][8]

Clinically, ARMC5-related PBMAH exhibits a wide phenotypic spectrum, from asymptomatic adrenal nodular enlargement with hormonally inactive disease, through mild autonomous cortisol excess with insidious cardiometabolic comorbidities, to overt Cushing syndrome with severe systemic manifestations.[5][6][8][9][19] ARMC5 mutation carriers appear particularly prone to clinically significant hypercortisolism, as evidenced by the high rate of overt Cushing syndrome among mutation carriers in Faucz et al.’s series, and may also face added risks from extra-adrenal neoplasms such as meningiomas, forming an extended ARMC5 tumor syndrome.[6][18][20] The disease typically presents in mid- to late adulthood and follows a chronic, slowly progressive course, with age-dependent penetrance and intrafamilial variability reflecting the stochastic acquisition of somatic second hits and other modifying influences.[2][3][4][8][18][19][20]

At the mechanistic level, ARMC5 acts as a tumor suppressor regulating adrenal cell survival and steroidogenic function, with its inactivation leading to nodular hyperplasia and altered steroidogenesis at the cellular level, and, when compounded by dysregulated cAMP/PKA signaling, aberrant GPCR expression, and intra-adrenal ACTH production, to systemic hypercortisolism.[1][5][6][8][9] The bilateral, multifocal adrenal phenotype and association with meningiomas exemplify how germline tumor suppressor mutations, operating through tissue-specific two-hit events, can cause organ-confined endocrine neoplasia and syndromic tumor predisposition simultaneously. Continued work is needed to clarify ARMC5’s interactome, its downstream pathways, and its roles in non-adrenal tissues.

Diagnostic evaluation relies on identifying bilateral adrenal macronodular hyperplasia on imaging, documenting autonomous cortisol secretion with suppressed pituitary ACTH, and confirming ARMC5 mutations through genetic testing, while excluding other causes of Cushing syndrome.[5][8][9][10][13][19] Genetic diagnosis has important implications for family screening, enabling identification of at-risk relatives who can benefit from surveillance and early intervention. Treatment remains anchored in surgical adrenalectomy—unilateral in many contemporary cases, bilateral in others—supplemented by medical therapies that inhibit steroidogenesis or block cortisol action, and by meticulous management of cardiometabolic comorbidities and adrenal insufficiency where present.[5][9][17][19] Long-term outcomes are largely determined by the degree and duration of pre-treatment hypercortisolism and the adequacy of its control, with substantial morbidity but improvable prognosis when treated appropriately.

Looking forward, several priorities emerge. First, systematic natural history studies of ARMC5 mutation carriers, including asymptomatic relatives, are needed to better quantify penetrance, age-specific risks of adrenal and extra-adrenal tumors, and genotype–phenotype correlations, which in turn will refine counseling and surveillance recommendations.[4][8][18][20] Second, deeper mechanistic investigations, leveraging multi-omics profiling of ARMC5-mutated nodules and experimental models, should elucidate ARMC5’s molecular functions and identify potential drug targets. Third, clinical trials or prospective cohorts evaluating tailored surgical strategies, targeted therapies for aberrant adrenal receptors, and optimized medical regimens specifically in ARMC5-related PBMAH could improve outcome evidence and inform guidelines. Finally, integration of ARMC5-related PBMAH into structured ontologies and disease registries, with standardized phenotype coding (e.g., via HPO) and linked genomic data, will enhance data sharing and accelerate research.

In sum, ARMC5-related PBMAH illustrates how modern genomic approaches can transform a once poorly understood and seemingly idiopathic adrenal disorder into a well-defined tumor-suppressor syndrome with clear genetic underpinnings, distinct pathophysiology, and emerging opportunities for precision diagnosis, family-based prevention, and targeted therapy. Continued translational work bridging molecular genetics, endocrine physiology, and clinical practice will be crucial to fully realize these opportunities for patients and families affected by this rare but informative disease.[1][2][3][4][5][6][8][9][11][14][15][17][18][19][20]

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 3 |
| References weighed for topical relevance | 9 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1371/journal.pone.0191602` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1161/JAHA.119.012508` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615954` (4 mentions)
- `OMIM:615549` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.