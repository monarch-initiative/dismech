---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-08T16:02:05.271057'
end_time: '2026-12-08T16:18:01.465590'
duration_seconds: 956.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lacrimoauriculodentodigital Syndrome
  mondo_id: MONDO:0007872
  category: Mendelian
  causal_genes: FGFR2, FGFR3, FGF10
  omim_id: not recorded
  synonyms: Lacrimo-auriculo-dento-digital syndrome; Lacrimoauriculodento-digital
    syndrome; Lacrimoauriculoradiodental syndrome; Levy Hollister syndrome; Levy-Hollister
    syndrome; lard syndrome
provider_config:
  trajectory_id: 9a155469-04a7-4543-bef6-d84351f3a9f9
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9a155469-04a7-4543-bef6-d84351f3a9f9
trajectory_id: 9a155469-04a7-4543-bef6-d84351f3a9f9
answer_status: successful
citation_count: 57
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  relevance_assessed: 13
  on_topic: 5
  unresolved_references:
  - DOI:10.1038/s41598-024-65227-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  edison_answer_artifacts: 1
artifacts:
- filename: artifact-00.md
  path: Lacrimoauriculodentodigital_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lacrimoauriculodentodigital Syndrome
- **MONDO ID:** MONDO:0007872 (if available)
- **Causal gene(s):** FGFR2, FGFR3, FGF10
- **OMIM:** not recorded
- **Synonyms:** Lacrimo-auriculo-dento-digital syndrome; Lacrimoauriculodento-digital syndrome; Lacrimoauriculoradiodental syndrome; Levy Hollister syndrome; Levy-Hollister syndrome; lard syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lacrimoauriculodentodigital Syndrome** covering all of the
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

# Lacrimoauriculodentodigital syndrome: disease-characteristics report

**Lacrimoauriculodentodigital syndrome (LADD) is a congenital, predominantly autosomal-dominant developmental disorder caused by pathogenic variants in *FGF10, FGFR2,* or *FGFR3*.** These genes affect fibroblast-growth-factor signaling during formation of the tear-drainage apparatus, exocrine glands, ears, teeth and limbs. This report concerns the umbrella disease **MONDO:0007872 (LADD syndrome)**, not an unrelated FGFR-associated skeletal dysplasia or the separate but overlapping diagnosis of aplasia of lacrimal and salivary glands (ALSG). Evidence comes chiefly from published patients and families, functional experiments and mouse models—not a population-wide electronic-health-record cohort. (OpenTargets Search: lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3, bzdega2022phenotypicspectrumof pages 5-6, milunsky2006laddsyndromeis pages 2-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 1-2)

## 1. Disease information and identifiers

LADD, also called **lacrimo-auriculo-dento-digital syndrome**, **Levy–Hollister syndrome**, lacrimoauriculoradiodental syndrome or LARD syndrome, describes a variable combination of lacrimal drainage or gland abnormalities, auricular and hearing abnormalities, abnormal dentition, and digital malformations. The literature identifies the clinical syndrome as **MIM 149730**, although the supplied knowledge-base template says “OMIM: not recorded”; that discrepancy should be retained as a *source-mapping issue*, rather than treated as evidence that no MIM entry exists. **MIM 180920** refers to ALSG and should not automatically replace the LADD identifier. Gene-associated numbered LADD entities exist, but the requested MONDO identifier denotes the broader phenotype. No specific Orphanet, ICD-10/ICD-11 or MeSH identifier was verified from the retrieved sources; none is assigned here by inference. (OpenTargets Search: lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3, bzdega2022phenotypicspectrumof pages 5-6, mikolajczak2016interrogationofa pages 1-2, zhang2023identificationofa pages 1-2, pathivada2016acaseof pages 1-3)

## 2. Etiology, risks and potential protection

**Established cause:** constitutional, usually heterozygous pathogenic changes in *FGF10* or the receptors *FGFR2* and *FGFR3*. *FGF10* defects include missense, nonsense, frameshift and exon-spanning deletion alleles. Impaired *FGF10*–FGFR2b activity is demonstrated experimentally for several LADD alleles; the specific biochemical effect of an individual *FGFR3* allele should not be assumed to be identical without an assay. A family history is a strong clinical clue, but de novo *FGF10* variants occur. There is no evidence that a pathogen, toxin, diet or lifestyle exposure is a primary cause of this Mendelian syndrome. (milunsky2006laddsyndromeis pages 2-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8, bzdega2022phenotypicspectrumof pages 6-8)

**Modifiers and gene–environment interactions:** severity can differ dramatically between relatives carrying the same allele. An *FGF10* deletion was associated with largely nonlethal LADD manifestations in relatives but lethal pulmonary acinar hypoplasia in one infant; additional genetic variation was proposed, not established as a validated individual prognostic test. A study summarized in the systematic review found noncoding variants near a lung-specific *TBX4* enhancer in infants with severe pulmonary disease, a candidate modifier observation rather than proof of a general LADD gene–environment interaction. No protective allele or environmental intervention has been demonstrated to prevent the underlying congenital syndrome. Environmental measures can nevertheless reduce *secondary* dryness-related injury and caries. (bzdega2022phenotypicspectrumof pages 8-10, milunsky2006laddsyndromeis pages 4-5, pathivada2016acaseof pages 1-3)

## 3. Phenotypes, timing and functional effects

| Phenotype and type | Onset, course and effect | Evidence on frequency |
|---|---|---|
| Absent or abnormal lacrimal puncta/canaliculi, obstructed nasolacrimal ducts or fistulae; **structural signs** | Congenital; obstruction may cause persistent tearing, discharge and occasionally infection. Gland absence and duct obstruction are **different** mechanisms and can yield opposite tear symptoms. | In one older literature comparison, combined lacrimal/**salivary** aplasia, atresia or hypoplasia was reported in **71%**, not 71% for any one anatomical lesion. (milunsky2006laddsyndromeis pages 4-5, zhang2023identificationofa pages 1-2, zhang2023identificationofa pages 3-5) |
| Lacrimal-gland hypoplasia/aplasia and reduced tears; **sign/symptom** | Congenital gland abnormality with ongoing dry-eye and ocular-surface risk; not obligatory. A 2023 family had normal-appearing glands and no dry eyes despite pronounced duct disease. (bzdega2022phenotypicspectrumof pages 5-6, zhang2023identificationofa pages 5-6) | No reliable gene-stratified percentage. |
| Salivary-gland hypoplasia/aplasia and xerostomia; **sign/symptom** | Typically apparent in childhood; can complicate feeding and increase caries and oral-infection risk. Some affected people have no xerostomia. (milunsky2006laddsyndromeis pages 1-2, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 5-6) | Not independently quantified in an unbiased cohort. |
| Small or cup-shaped ears and hearing impairment; **structural/functional signs** | Congenital external-ear difference; hearing impairment can affect communication and learning and warrants individual assessment. (milunsky2006laddsyndromeis pages 2-4, reynafabian2024decipheringtheetiology pages 6-7) | Historical selected cases: **70%** cup-shaped ears; **55%** hearing loss. (milunsky2006laddsyndromeis pages 4-5) |
| Enamel dysplasia, conical/peg-shaped or missing teeth, caries; **structural signs and acquired complications** | Congenital tooth-development defects become evident with eruption; caries may accumulate, particularly with reduced saliva, impairing eating and oral comfort. (milunsky2006laddsyndromeis pages 2-4, pathivada2016acaseof pages 1-3) | Historical selected cases: **90%** dental anomalies. (milunsky2006laddsyndromeis pages 4-5) |
| Thumb duplication or hypoplasia, syndactyly and other radial/digital anomalies; **structural signs** | Congenital, generally persistent unless reconstructed; hand function varies. (milunsky2006laddsyndromeis pages 2-4, zhang2023identificationofa pages 3-5) | Historical selected cases: **95%** digital anomalies. (milunsky2006laddsyndromeis pages 4-5) |
| Renal, genitourinary, gastrointestinal or pulmonary malformations; **variable secondary-system findings** | Congenital; particularly severe pulmonary developmental disease can present in infancy. These are not universal LADD diagnostic requirements. (bzdega2022phenotypicspectrumof pages 5-6, shams2007lacrimoauriculodentodigitalsyndromeis pages 1-2, bzdega2022phenotypicspectrumof pages 8-10) | No defensible syndrome-wide percentages. |

The historical percentages above come from a **2006 comparison of previously reported cases**, not prospective ascertainment, and are vulnerable to recognition and publication bias. A 2024 patient with an inherited *FGFR2* p.Arg210Gln variant had unusually severe anophthalmia/microphthalmia and corneal opacity; these findings should be annotated as **reported in a patient**, not assumed typical of all LADD. Formal LADD-specific EQ-5D, SF-36 or other quality-of-life scores were not identified. HPO concepts worth mapping include lacrimal punctum/canaliculus aplasia, epiphora, alacrima, xerostomia, cup-shaped ear, hearing loss, enamel hypoplasia, hypodontia, polydactyly and syndactyly; **HP identifiers and labels are deliberately omitted because their exact ontology records were not verified**. (milunsky2006laddsyndromeis pages 4-5, reynafabian2024decipheringtheetiology pages 6-7, reynafabian2024decipheringtheetiology pages 7-8, pathivada2016acaseof pages 1-3)

## 4. Genetic and molecular evidence

The following examples distinguish **observed human segregation**, **measured protein dysfunction**, and **computational predictions**. Published ACMG descriptions are author assessments, not a fresh ClinVar/ClinGen reclassification. No current gnomAD allele frequency or accession-specific HGNC identifier was independently verified for every allele. (milunsky2006laddsyndromeis pages 2-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, reynafabian2024decipheringtheetiology pages 7-8, zhang2023identificationofa pages 1-2)

| Gene and variant | Evidence and effect | Caveat | Publication DOI/year |
|---|---|---|---|
| **FGF10** NM_004465.1:c.234dupC, p.Trp79Leufs*15 | **Strong human segregation; predicted loss of function.** Found in six affected relatives and two clinically unaffected carriers in a three-generation family; predicted truncation or nonsense-mediated decay. Classified pathogenic by the authors under ACMG/AMP criteria. (zhang2023identificationofa pages 1-2, zhang2023identificationofa pages 3-5) | Two unaffected carriers indicate incomplete penetrance. Loss of function was predicted, not demonstrated experimentally; authors requested further validation. | [10.18240/ijo.2023.04.02](https://doi.org/10.18240/ijo.2023.04.02), 2023 |
| **FGF10** c.467T>G, p.Ile156Arg | **Strong human plus functional evidence.** De novo in an affected child and absent from 500 control chromosomes; mutant FGF10 had approximately ninefold lower FGFR2b-binding affinity and failed to activate receptor autophosphorylation, FRS2/Shc phosphorylation, or MAPK signaling. (milunsky2006laddsyndromeis pages 2-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4) | Functional assays used recombinant protein and engineered cell lines rather than patient tissue. | [10.1111/j.1399-0004.2006.00597.x](https://doi.org/10.1111/j.1399-0004.2006.00597.x), 2006; [10.1128/MCB.00544-07](https://doi.org/10.1128/MCB.00544-07), 2007 |
| **FGF10** c.409A>T, p.Lys137* | **Strong human segregation; predicted loss of function.** Shared by a mother with ALSG and her daughter with LADD; truncation removes the carboxy-terminal receptor-interaction region and was considered likely unstable or nonfunctional. (milunsky2006laddsyndromeis pages 2-4, milunsky2006laddsyndromeis pages 4-5) | Contrasting ALSG and LADD presentations demonstrate marked variable expressivity; the truncated protein’s effect was inferred because it could not be produced for direct functional testing. | [10.1111/j.1399-0004.2006.00597.x](https://doi.org/10.1111/j.1399-0004.2006.00597.x), 2006; [10.1128/MCB.00544-07](https://doi.org/10.1128/MCB.00544-07), 2007 |
| **FGF10** heterozygous 12,158-bp deletion removing exons 2–3 | **Strong multigenerational human evidence; loss-of-function CNV.** Present in seven relatives with variable LADD features; one carrier died in infancy from pulmonary acinar hypoplasia. The deletion supports FGF10 haploinsufficiency and defective terminal branching. (bzdega2022phenotypicspectrumof pages 6-8) | Extreme intrafamilial variability—from comparatively mild LADD to lethal pulmonary disease—suggests additional genetic modifiers; the deletion was identified in 2021 and published in a 2022 journal issue. | [10.1038/s41431-021-00902-0](https://doi.org/10.1038/s41431-021-00902-0), online 2021 / issue 2022 |
| **FGFR2** p.Ala628Thr, p.Ala648Thr, and p.Arg649Ser | **Strong functional evidence linked to human variants.** All three kinase-domain substitutions markedly reduced receptor autophosphorylation, FRS2/Shc phosphorylation, and MAPK signaling; p.Arg649Ser exerted dominant interference when coexpressed with wild-type FGFR2b. (shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, shams2007lacrimoauriculodentodigitalsyndromeis pages 4-6, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8) | Dominant interference was directly demonstrated only for p.Arg649Ser; assays used transfected cells, and the three variants showed differing residual kinase activity. | [10.1128/MCB.00544-07](https://doi.org/10.1128/MCB.00544-07), 2007 |
| **FGFR2** c.629G>A, p.Arg210Gln | **Moderate human and computational evidence.** A novel heterozygous, likely pathogenic variant identified by WES and inherited from an affected father; modeling predicted loss of contacts at the FGFR2–FGF interaction interface. (reynafabian2024decipheringtheetiology pages 7-8, reynafabian2024decipheringtheetiology pages 3-4, reynafabian2024decipheringtheetiology pages 4-5) | Functional effect is **computational only**; no biochemical or cellular assay was reported. The proband’s severe microphthalmia/anophthalmia expands the proposed phenotype but may involve modifiers or another undetected cause. | [10.1038/s41598-024-65227-6](https://doi.org/10.1038/s41598-024-65227-6), 2024 |
| **FGFR3** p.Asp513Asn | **Moderate human genetic evidence.** Reported in a patient/family study as a LADD-associated tyrosine-kinase-domain substitution and subsequently cited in the pathway-focused functional literature. (OpenTargets Search: lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8) | Unlike the FGFR2 variants, p.Asp513Asn was not independently functionally characterized in the cited 2007 study; its specific biochemical mechanism therefore remains less certain. | [10.1038/ng1757](https://doi.org/10.1038/ng1757), 2006; discussed in [10.1128/MCB.00544-07](https://doi.org/10.1128/MCB.00544-07), 2007 |


*Table: Selected MONDO:0007872 variant examples spanning FGF10, FGFR2, and FGFR3, graded by human segregation and functional support. Caveats distinguish demonstrated molecular effects from predicted or computational consequences.*

Additional precision matters: the 2023 paper prints the frameshift protein notation as “p.Trp79Leus*15,” whereas standardized shorthand may appear as p.Trp79Leufs*15; confirm the transcript and representation before importing the latter into a variant database. In that family **six relatives were clinically affected and two additional variant carriers were described as unaffected**, providing evidence for incomplete penetrance in that pedigree—not a population penetrance estimate. The FGFR2 p.Arg210Gln structural effect in the 2024 report was **modeled**, not measured in a receptor-signaling assay. *FGFR3* p.Asp513Asn was reported in the original human genetic literature and discussed subsequently, but was not tested alongside the three FGFR2 mutants in the cited biochemical experiments. Somatic origin is not implicated in the studied families. No reproducible LADD-specific DNA-methylation signature, pathogenic aneuploidy, established epigenetic modifier or validated protective variant was identified. (reynafabian2024decipheringtheetiology pages 7-8, reynafabian2024decipheringtheetiology pages 3-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8, zhang2023identificationofa pages 3-5, zhang2023identificationofa pages 5-6)

## 5. Environmental information

No infectious agent or environmental exposure is established as a trigger for this inherited developmental disorder. Dry climate and other exposures can exacerbate **dry-eye symptoms generally**, but such observations must not be recast as evidence that they cause LADD. Tooth decay and infection are potential downstream consequences of dental defects or reduced saliva, rather than the initiating lesion. The hypothesized contribution of unspecified environmental conditions to variation among members of one family has not been quantified experimentally. (finburgh2023roleoffgf10fgfr2b pages 1-2, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 5-6)

## 6. Mechanism and pathophysiology

**Ordered causal chain**—the first steps are supported by human genetics and cell assays; organ-to-symptom links combine human observations and developmental-model evidence:

1. **A germline *FGF10* loss-of-function allele leads to reduced available FGF10 ligand; alternatively, a LADD-associated *FGFR2* kinase-domain allele leads to weaker receptor phosphorylation, and an *FGFR3* allele is inferred to perturb related signaling but lacks equivalent allele-specific functional demonstration.** (shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8)
2. **Reduced mesenchymal FGF10 signaling to epithelial FGFR2b leads to less receptor activation and diminished FRS2/SHC–MAPK signaling.** Receptor phosphorylation, substrates and MAPK were directly assayed for selected human alleles; involvement of PI3K–AKT and PLCγ–calcium/PKC follows the established pathway architecture but was not demonstrated as a LADD-specific patient signature. (shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8, bzdega2022phenotypicspectrumof pages 3-5)
3. **Weaker signaling during embryogenesis leads to impaired epithelial induction, migration, proliferation and branching of lacrimal and salivary primordia** in experimental systems; extension of a given cellular measurement to every LADD patient is **inferred**. Periocular neural-crest-derived mesenchyme supplies *Fgf10* downstream of ALX4 in mouse experiments, whereas gland epithelium receives the signal. (garg2017alx4relayssequential pages 1-2, bzdega2022phenotypicspectrumof pages 6-8)
4. **Gland-branch defect leads to gland hypoplasia/aplasia and reduced secretion, which results in ocular dryness, xerostomia and susceptibility to ocular/oral complications.** In a separate **branch**, abnormal lacrimal drainage development leads to punctal/canalicular defects, obstruction, tearing and discharge—even when glands and tear production appear normal. The exact developmental connection from particular alleles to duct canalization remains **inferred**. (bzdega2022phenotypicspectrumof pages 5-6, milunsky2006laddsyndromeis pages 1-2, zhang2023identificationofa pages 3-5, zhang2023identificationofa pages 5-6)
5. **In other branches, altered growth of the developing pinna leads to auricular shape defects**, with mouse experiments attributing the pinna-extension defect to reduced proliferation rather than excess apoptosis; **disrupted limb, tooth or pulmonary development results in variable digital/dental defects or, rarely, severe neonatal pulmonary disease**. The pinna mechanism and cross-organ extrapolation are **model-based**, not direct measurements in patient embryonic tissue. (bzdega2022phenotypicspectrumof pages 8-10, zhang2020anessentialrequirement pages 1-2)

The initiating lesion is a **ligand–receptor developmental-signaling defect**, not an enzyme deficiency, primary autoimmune disorder or established metabolic disease. *FGF10* p.Ile156Arg shows approximately **ninefold weaker FGFR2b binding** in the reported binding assay; p.Cys106Phe is unstable at physiological temperature; FGFR2 p.Ala628Thr, p.Ala648Thr and p.Arg649Ser reduce receptor signaling, and p.Arg649Ser interferes with coexpressed wild-type receptor. The proposed dominant-negative model therefore applies specifically to tested receptor behavior, whereas ligand haploinsufficiency is a separate mechanism. An *FGF10* p.Gly138Glu experiment suggested impaired nuclear translocation and secretory trafficking, but the contribution of this **in-vitro** observation to clinical LADD remains uncertain. Neither immunodeficiency nor a disease-specific metabolomic, lipidomic, proteomic, single-cell or spatial-transcriptomic signature has been established. GO terms for receptor tyrosine-kinase signaling, MAPK cascade, epithelial branching morphogenesis and cell proliferation, and CL terms for glandular epithelial cells, periocular mesenchymal cells and neural-crest-derived cells are **concept suggestions only**; exact GO/CL CURIEs were not checked and must be resolved before database ingestion. (shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, mikolajczak2016interrogationofa pages 1-2, garg2017alx4relayssequential pages 1-2, shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8)

## 7. Affected anatomy

The primary sites are the **lacrimal glands and drainage structures**, **major salivary glands**, **external and potentially internal ear**, **teeth/jaws**, and **upper-limb digits**. Renal/urogenital, gastrointestinal and lung abnormalities are variably reported; one *FGF10*-deletion family illustrates particularly severe involvement of pulmonary acini. Relevant tissue compartments include mesenchyme that supplies FGF10, developing gland epithelium expressing FGFR2b, and cartilage/muscle-associated tissues of the pinna in mouse experiments. FGF10 is a secreted extracellular ligand; FGFR2b is a cell-surface transmembrane receptor with a cytoplasmic kinase domain. Human defects may be bilateral or asymmetric: a 2023 family documented unilateral as well as bilateral punctal/duct abnormalities. The mouse **Harderian gland is not a normal mature human anatomical target** and must not be listed as a human LADD organ. Precise UBERON, CL and GO cellular-component identifiers were not verified and are therefore not assigned. (shams2007lacrimoauriculodentodigitalsyndromeis pages 1-2, garg2017alx4relayssequential pages 1-2, ikeda2024harderianglanddevelopment pages 1-2, zhang2020anessentialrequirement pages 1-2, zhang2023identificationofa pages 3-5)

## 8. Temporal development

The underlying abnormalities arise **prenatally**, with duct defects, limb anomalies or gland dysfunction sometimes recognized at birth and dental manifestations becoming more apparent during tooth eruption. Structural malformations are usually lifelong; severity and complications may evolve through repeated infections, caries, ocular-surface injury or impaired function. The evidence does not support a universal sequence of mild/intermediate/advanced stages, a standard progression rate, spontaneous remission of congenital agenesis or a defined age-dependent penetrance curve. Embryonic gland induction and branching are critical developmental windows inferred from models; early postnatal assessment and correction of clinically important obstruction are practical opportunities, not proven interventions that reverse the genetic developmental defect. (milunsky2006laddsyndromeis pages 1-2, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 3-5, bzdega2022phenotypicspectrumof pages 6-8)

## 9. Inheritance and population

Autosomal-dominant transmission, de novo occurrence, variable expressivity and—in at least one directly studied family—incomplete penetrance are supported. A 2023 three-generation family had **six symptomatic relatives plus two apparently unaffected carriers** of *FGF10* c.234dupC. The authors reported no consanguineous marriages in this family. Families have been reported in different countries, but the material reviewed does **not** establish a founder mutation, ancestry-specific risk, sex ratio, carrier frequency, prevalence per 100,000 or annual incidence. Neither genetic anticipation nor a defined germline-mosaicism rate is demonstrated. Reports of two unaffected carriers should not be converted into a generalized “75% penetrance” figure: the pedigree is small and clinically ascertained. (milunsky2006laddsyndromeis pages 2-4, zhang2023identificationofa pages 1-2, zhang2023identificationofa pages 2-3, zhang2023identificationofa pages 5-6, zhang2023identificationofa pages 3-5)

## 10. Diagnosis and differential diagnosis

**Clinical recognition:** examine tear production **and** drainage separately; assess ocular surface, puncta/canaliculi, ears and hearing, dentition/salivary flow, digits, and any symptoms suggesting renal or pulmonary involvement. Published assessments include slit-lamp examination, lacrimal probing and computed-tomography dacryocystography for drainage disease; panoramic dental radiography and MRI have illustrated missing teeth and salivary/lacrimal gland aplasia in an individual patient. Audiology and targeted renal/pulmonary assessment are reasonable phenotype-directed evaluations, not validated universal screening protocols. No disease-specific blood enzyme assay, circulating biomarker, characteristic biopsy, EEG or ECG pattern has been established. (zhang2023identificationofa pages 1-2, zhang2023identificationofa pages 2-3, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 3-5)

**Molecular confirmation:** use an inherited-ocular/craniofacial-development or ectodermal-dysplasia panel that actually covers ***FGF10, FGFR2* and *FGFR3***, or exome sequencing when the phenotype is broad or a panel is uninformative; confirm candidate variants, examine family segregation and assess *FGF10* copy-number loss when sequence testing is negative. Genome sequencing can reveal relevant deletions missed by coding-only analysis: the published **12,158-bp *FGF10* deletion** was found by WGS. In the 2024 study of **ten** children with mixed complex ocular conditions, exome sequencing established a genetic cause in **40% overall**, including an inherited likely pathogenic *FGFR2* c.629G>A, p.Arg210Gln case; **40% is not a LADD-specific test sensitivity**. Chromosomal microarray may be useful for suspected deletions or a broader malformation phenotype; routine karyotype, FISH, mitochondrial sequencing and repeat-expansion testing are not indicated by this evidence alone. A variant of uncertain significance does not itself establish a diagnosis. (bzdega2022phenotypicspectrumof pages 6-8, reynafabian2024decipheringtheetiology pages 2-3, reynafabian2024decipheringtheetiology pages 7-8, reynafabian2024decipheringtheetiology pages 3-4, reynafabian2024decipheringtheetiology pages 1-2, reynafabian2024decipheringtheetiology pages 4-5)

**Differential:** distinguish isolated congenital nasolacrimal duct obstruction and isolated ALSG from multisystem LADD; consider other syndromic lacrimal/dental/limb disorders when their defining additional features are present, and distinguish FGFR2-related craniosynostosis disorders through the phenotype and variant-specific effect. In the 2024 *FGFR2* family, absence of craniosynostosis was explicitly relevant to differential interpretation. No independently validated numerical LADD clinical-criteria score was found. (bzdega2022phenotypicspectrumof pages 5-6, reynafabian2024decipheringtheetiology pages 6-7, reynafabian2024decipheringtheetiology pages 7-8, shams2007lacrimoauriculodentodigitalsyndromeis pages 4-6, zhang2023identificationofa pages 1-2)

## 11. Outcomes and prognosis

Long-term burden depends on the particular organs involved: ocular discomfort and infection, epiphora, xerostomia, caries, hearing-related communication difficulty and altered hand function can require continuing care. The spectrum includes **rare, potentially lethal pulmonary acinar hypoplasia** in a deletion carrier, but that outcome cannot be predicted for all carriers or all *FGF10* alleles. One small surgical series reported reduced discharge and tearing after lacrimal reconstruction, sometimes with residual symptoms; an individual dental case reported restoration, fluoride-based prevention, salivary substitute and a space maintainer. No defensible five- or ten-year survival estimate, typical life expectancy, disease-specific mortality rate, validated prognostic biomarker or standardized quality-of-life score was identified. (bzdega2022phenotypicspectrumof pages 8-10, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 3-5)

## 12. Treatment and current implementations

Treatment is **phenotype-directed**, ideally coordinated between clinical genetics, ophthalmology/oculoplastics, dentistry, audiology/ENT and hand surgery or rehabilitation as needed. For dry eyes, lubricating tears/gels and monitoring for ocular-surface damage are symptomatic approaches; their use does not restore an absent gland. For obstructed drainage, management depends on anatomy: in the 2023 pedigree, lacrimal canalicular reconstruction, dacryocystorhinostomy and bicanalicular intubation improved pus-related symptoms and often reduced epiphora, although some tearing persisted. These are small observational reports, not controlled response-rate estimates. (finburgh2023roleoffgf10fgfr2b pages 1-2, garg2017alx4relayssequential pages 1-2, zhang2023identificationofa pages 2-3, zhang2023identificationofa pages 3-5)

For xerostomia and dental defects, care can include saliva substitutes, oral-hygiene instruction, topical fluoride, restorative treatment and space maintenance; a published child tolerated a dental appliance with a saliva substitute and was reassessed after **three years**. Hearing assessment should guide support or amplification when indicated, and upper-limb reconstruction is individualized according to function. There is no demonstrated LADD-specific pharmacogenomic regimen, approved gene/RNA/cell therapy, systemic FGFR-targeted drug or quantitative comparative treatment trial. **FGF10 injected into adult mouse lacrimal glands in Sjögren-like inflammatory models increased proliferation and reduced B-cell counts** in a 2023 study; those are **not LADD patients** and the findings do not establish FGF10 replacement as effective for congenital gland agenesis. A search of the clinical-trial source did not identify a directly pertinent registered LADD interventional trial. NCIT procedure/drug identifiers and CHEBI chemical identifiers are omitted rather than guessed; candidate mapping concepts include artificial tears, saliva substitute, fluoride, dacryocystorhinostomy, hearing aid and reconstructive surgery. (finburgh2023roleoffgf10fgfr2b pages 1-2, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 3-5)

## 13. Prevention and counseling

**Primary prevention of a pathogenic germline allele is not established**; vaccination, infection control and lifestyle changes do not prevent LADD itself. For families with a confirmed variant, genetic counseling can address autosomal-dominant transmission, de novo cases, variable expression, apparently unaffected carriers and reproductive options; testing at-risk relatives may enable earlier clinical evaluation. In a straightforward heterozygous autosomal-dominant family, the theoretical transmission probability from a variant-carrying parent is one in two per pregnancy, but **clinical severity cannot be predicted from that probability**. Pregnancy-specific prenatal or preimplantation testing is technically contingent on a securely established familial pathogenic variant and specialist counseling; no LADD population-screening or newborn biochemical-screening program was identified. Secondary/tertiary prevention focuses on early recognition of ocular-surface or drainage complications, dental prevention and hearing assessment. (milunsky2006laddsyndromeis pages 2-4, milunsky2006laddsyndromeis pages 4-5, zhang2023identificationofa pages 1-2, pathivada2016acaseof pages 1-3, zhang2023identificationofa pages 3-5)

## 14. Other species and naturally occurring disease

The human clinical syndrome is documented in **Homo sapiens**, and orthologous *Fgf10*/*Fgfr* developmental pathways are experimentally studied in **Mus musculus**. Mouse phenotypes are **engineered comparative models**, not evidence of naturally occurring veterinary LADD. No confirmed naturally occurring companion-animal breed disorder, veterinary case series or zoonotic mechanism was identified. The 2024 mouse Harderian-gland findings particularly illustrate why an animal anatomical phenotype should not automatically be transferred to humans: the prominent murine gland does not persist as a mature gland in humans. NCBITaxon identifiers, breed-VBO terms and mouse NCBI Gene accessions were not independently checked and are omitted. (garg2017alx4relayssequential pages 1-2, ikeda2024harderianglanddevelopment pages 1-2)

## 15. Model organisms and research applications

*Fgf10* heterozygous mice demonstrate dosage-sensitive ocular-gland development; a **2024** study observed marked Harderian-gland degeneration in **more than half** of heterozygotes, often unilateral, with replacement by connective tissue apparent by postnatal day 10. That proportion is a **mouse-model result**, not human LADD penetrance. Mouse *Fgf10* loss also disrupts pinna extension through reduced proliferation, and lacrimal-development experiments support a mesenchymal ALX4–*Fgf10* to epithelial FGFR2b signaling sequence. Knockout severity and the species-specific Harderian gland limit direct phenotype equivalence. Complementary recombinant-ligand and transfected-cell assays have directly measured impaired ligand binding, receptor phosphorylation and MAPK response for particular human variants. These systems are useful for dissecting gene dosage, tissue-specific branching and variant function; no validated LADD-specific organoid, human iPSC, CRISPR-screen or single-cell atlas was identified in the retrieved evidence. (garg2017alx4relayssequential pages 1-2, ikeda2024harderianglanddevelopment pages 1-2, shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4, zhang2020anessentialrequirement pages 1-2, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8)

### Exact abstract excerpts and source trail

- **Human pedigree, 18 April 2023:** Zhang et al., *International Journal of Ophthalmology* 16:499–504, [DOI:10.18240/ijo.2023.04.02](https://doi.org/10.18240/ijo.2023.04.02): “Six patients belonged to this three-generation family” and “A novel frameshift mutation in the FGF10 gene ... c.234dupC ... was identified in all patients via WES.” The authors’ abstract classified it as pathogenic; interpretation of two additional unaffected carriers comes from the full text. (zhang2023identificationofa pages 1-2, zhang2023identificationofa pages 3-5)
- **Human exome series, June 2024:** Reyna-Fabián et al., *Scientific Reports* 14, [DOI:10.1038/s41598-024-65227-6](https://doi.org/10.1038/s41598-024-65227-6): the abstract reports that “WES enabled the identification of the genetic cause in 40% of the cases reported”; its FGFR2 p.Arg210Gln conclusion rests partly on **protein modeling**, not measured kinase function. (reynafabian2024decipheringtheetiology pages 3-4, reynafabian2024decipheringtheetiology pages 1-2)
- **Mouse model, 3 June 2024:** Ikeda et al., *Journal of Developmental Biology* 12:16, [DOI:10.3390/jdb12020016](https://doi.org/10.3390/jdb12020016): “more than half of the Fgf10+/− mice had markedly degenerated HGs, often unilaterally.” (ikeda2024harderianglanddevelopment pages 1-2)
- **Human family, online 2021; 2022 issue:** Wade et al., *European Journal of Human Genetics* 30:480–484, [DOI:10.1038/s41431-021-00902-0](https://doi.org/10.1038/s41431-021-00902-0): the abstract reports “seven members manifesting varying features of LADD syndrome, with one individual dying in early infancy of PAH” and a “12,158 bp deletion” affecting *FGF10*. (bzdega2022phenotypicspectrumof pages 6-8)
- **Foundational human and functional papers:** Milunsky et al., *Clinical Genetics*, April 2006, [DOI:10.1111/j.1399-0004.2006.00597.x](https://doi.org/10.1111/j.1399-0004.2006.00597.x); Rohmann et al., *Nature Genetics*, 2006, [DOI:10.1038/ng1757](https://doi.org/10.1038/ng1757); Shams et al., *Molecular and Cellular Biology*, October 2007, [DOI:10.1128/MCB.00544-07](https://doi.org/10.1128/MCB.00544-07). The directly examined Shams experiments support **reduced**, rather than increased, signaling for its tested LADD variants. DOI links are supplied where an exact PMID could not be verified from the retrieved full texts; PMIDs should be added after independent PubMed record validation, rather than guessed. (milunsky2006laddsyndromeis pages 2-4, shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9, milunsky2006laddsyndromeis pages 4-5, shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8)

**Knowledge-base ingestion note:** the only disease CURIE independently verified here is **MONDO:0007872 (LADD syndrome)**. Phenotypes, cell types, anatomy, pathway processes, chemicals, interventions and gene symbols are described for subsequent ontology matching, but unchecked HP, CL, UBERON, GO, CHEBI, NCIT and HGNC identifiers are intentionally not fabricated. Missing epidemiologic, prognostic and trial statistics indicate **absence of verified disease-specific estimates in the retrieved evidence**, not proof that a feature or intervention can never occur. (OpenTargets Search: lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3, bzdega2022phenotypicspectrumof pages 5-6, milunsky2006laddsyndromeis pages 4-5)

References

1. (OpenTargets Search: lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3): Open Targets Query (lacrimoauriculodentodigital syndrome-FGF10,FGFR2,FGFR3, 14 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (bzdega2022phenotypicspectrumof pages 5-6): Katarzyna Bzdega and J. Karolak. Phenotypic spectrum of fgf10-related disorders: a systematic review. PeerJ, Sep 2022. URL: https://doi.org/10.7717/peerj.14003, doi:10.7717/peerj.14003. This article has 14 citations and is from a peer-reviewed journal.

3. (milunsky2006laddsyndromeis pages 2-4): J. Milunsky, G. Zhao, TA Maher, R. Colby, and DB Everman. Ladd syndrome is caused by fgf10 mutations. Clinical Genetics, 69:349-354, Apr 2006. URL: https://doi.org/10.1111/j.1399-0004.2006.00597.x, doi:10.1111/j.1399-0004.2006.00597.x. This article has 187 citations and is from a peer-reviewed journal.

4. (shams2007lacrimoauriculodentodigitalsyndromeis pages 1-2): Imad Shams, Edyta Rohmann, Veraragavan P. Eswarakumar, Erin D. Lew, Satoru Yuzawa, Bernd Wollnik, Joseph Schlessinger, and Irit Lax. Lacrimo-auriculo-dento-digital syndrome is caused by reduced activity of the fibroblast growth factor 10 (fgf10)-fgf receptor 2 signaling pathway. Oct 2007. URL: https://doi.org/10.1128/mcb.00544-07, doi:10.1128/mcb.00544-07. This article has 87 citations and is from a domain leading peer-reviewed journal.

5. (mikolajczak2016interrogationofa pages 1-2): Marta Mikolajczak, Timothy Goodman, and Mohammad K. Hajihosseini. Interrogation of a lacrimo-auriculo-dento-digital syndrome protein reveals novel modes of fibroblast growth factor 10 (fgf10) function. Biochemical Journal, 473:4593-4607, Dec 2016. URL: https://doi.org/10.1042/bcj20160441, doi:10.1042/bcj20160441. This article has 20 citations and is from a domain leading peer-reviewed journal.

6. (zhang2023identificationofa pages 1-2): Hong-Yang Zhang, Chun-yan Zhang, Fei Wang, H. Tao, Yanni Tian, Xibin Zhou, F. Bai, Peng Wang, Jianzhu Cui, Min-Jie Zhang, and Li-hua Wang. Identification of a novel mutation in the fgf10 gene in a chinese family with obvious congenital lacrimal duct dysplasia in lacrimo-auriculo-dento-digital syndrome. International journal of ophthalmology, 16 4:499-504, Apr 2023. URL: https://doi.org/10.18240/ijo.2023.04.02, doi:10.18240/ijo.2023.04.02. This article has 7 citations and is from a peer-reviewed journal.

7. (pathivada2016acaseof pages 1-3): Lumbini Pathivada, Munagala Karthik Krishna, and Mandeep Rallan. A case of lacrimo-auriculo-dento-digital syndrome with multiple congenitally missing teeth. Case Reports in Dentistry, 2016:1-4, Oct 2016. URL: https://doi.org/10.1155/2016/8563961, doi:10.1155/2016/8563961. This article has 11 citations.

8. (shams2007lacrimoauriculodentodigitalsyndromeis pages 8-9): Imad Shams, Edyta Rohmann, Veraragavan P. Eswarakumar, Erin D. Lew, Satoru Yuzawa, Bernd Wollnik, Joseph Schlessinger, and Irit Lax. Lacrimo-auriculo-dento-digital syndrome is caused by reduced activity of the fibroblast growth factor 10 (fgf10)-fgf receptor 2 signaling pathway. Oct 2007. URL: https://doi.org/10.1128/mcb.00544-07, doi:10.1128/mcb.00544-07. This article has 87 citations and is from a domain leading peer-reviewed journal.

9. (shams2007lacrimoauriculodentodigitalsyndromeis pages 3-4): Imad Shams, Edyta Rohmann, Veraragavan P. Eswarakumar, Erin D. Lew, Satoru Yuzawa, Bernd Wollnik, Joseph Schlessinger, and Irit Lax. Lacrimo-auriculo-dento-digital syndrome is caused by reduced activity of the fibroblast growth factor 10 (fgf10)-fgf receptor 2 signaling pathway. Oct 2007. URL: https://doi.org/10.1128/mcb.00544-07, doi:10.1128/mcb.00544-07. This article has 87 citations and is from a domain leading peer-reviewed journal.

10. (shams2007lacrimoauriculodentodigitalsyndromeis pages 6-8): Imad Shams, Edyta Rohmann, Veraragavan P. Eswarakumar, Erin D. Lew, Satoru Yuzawa, Bernd Wollnik, Joseph Schlessinger, and Irit Lax. Lacrimo-auriculo-dento-digital syndrome is caused by reduced activity of the fibroblast growth factor 10 (fgf10)-fgf receptor 2 signaling pathway. Oct 2007. URL: https://doi.org/10.1128/mcb.00544-07, doi:10.1128/mcb.00544-07. This article has 87 citations and is from a domain leading peer-reviewed journal.

11. (bzdega2022phenotypicspectrumof pages 6-8): Katarzyna Bzdega and J. Karolak. Phenotypic spectrum of fgf10-related disorders: a systematic review. PeerJ, Sep 2022. URL: https://doi.org/10.7717/peerj.14003, doi:10.7717/peerj.14003. This article has 14 citations and is from a peer-reviewed journal.

12. (bzdega2022phenotypicspectrumof pages 8-10): Katarzyna Bzdega and J. Karolak. Phenotypic spectrum of fgf10-related disorders: a systematic review. PeerJ, Sep 2022. URL: https://doi.org/10.7717/peerj.14003, doi:10.7717/peerj.14003. This article has 14 citations and is from a peer-reviewed journal.

13. (milunsky2006laddsyndromeis pages 4-5): J. Milunsky, G. Zhao, TA Maher, R. Colby, and DB Everman. Ladd syndrome is caused by fgf10 mutations. Clinical Genetics, 69:349-354, Apr 2006. URL: https://doi.org/10.1111/j.1399-0004.2006.00597.x, doi:10.1111/j.1399-0004.2006.00597.x. This article has 187 citations and is from a peer-reviewed journal.

14. (zhang2023identificationofa pages 3-5): Hong-Yang Zhang, Chun-yan Zhang, Fei Wang, H. Tao, Yanni Tian, Xibin Zhou, F. Bai, Peng Wang, Jianzhu Cui, Min-Jie Zhang, and Li-hua Wang. Identification of a novel mutation in the fgf10 gene in a chinese family with obvious congenital lacrimal duct dysplasia in lacrimo-auriculo-dento-digital syndrome. International journal of ophthalmology, 16 4:499-504, Apr 2023. URL: https://doi.org/10.18240/ijo.2023.04.02, doi:10.18240/ijo.2023.04.02. This article has 7 citations and is from a peer-reviewed journal.

15. (zhang2023identificationofa pages 5-6): Hong-Yang Zhang, Chun-yan Zhang, Fei Wang, H. Tao, Yanni Tian, Xibin Zhou, F. Bai, Peng Wang, Jianzhu Cui, Min-Jie Zhang, and Li-hua Wang. Identification of a novel mutation in the fgf10 gene in a chinese family with obvious congenital lacrimal duct dysplasia in lacrimo-auriculo-dento-digital syndrome. International journal of ophthalmology, 16 4:499-504, Apr 2023. URL: https://doi.org/10.18240/ijo.2023.04.02, doi:10.18240/ijo.2023.04.02. This article has 7 citations and is from a peer-reviewed journal.

16. (milunsky2006laddsyndromeis pages 1-2): J. Milunsky, G. Zhao, TA Maher, R. Colby, and DB Everman. Ladd syndrome is caused by fgf10 mutations. Clinical Genetics, 69:349-354, Apr 2006. URL: https://doi.org/10.1111/j.1399-0004.2006.00597.x, doi:10.1111/j.1399-0004.2006.00597.x. This article has 187 citations and is from a peer-reviewed journal.

17. (reynafabian2024decipheringtheetiology pages 6-7): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

18. (reynafabian2024decipheringtheetiology pages 7-8): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

19. (shams2007lacrimoauriculodentodigitalsyndromeis pages 4-6): Imad Shams, Edyta Rohmann, Veraragavan P. Eswarakumar, Erin D. Lew, Satoru Yuzawa, Bernd Wollnik, Joseph Schlessinger, and Irit Lax. Lacrimo-auriculo-dento-digital syndrome is caused by reduced activity of the fibroblast growth factor 10 (fgf10)-fgf receptor 2 signaling pathway. Oct 2007. URL: https://doi.org/10.1128/mcb.00544-07, doi:10.1128/mcb.00544-07. This article has 87 citations and is from a domain leading peer-reviewed journal.

20. (reynafabian2024decipheringtheetiology pages 3-4): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

21. (reynafabian2024decipheringtheetiology pages 4-5): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

22. (finburgh2023roleoffgf10fgfr2b pages 1-2): Emma N. Finburgh, Olivier Mauduit, Takako Noguchi, Jennifer J. Bu, Anser A. Abbas, Dominic F. Hakim, Saverio Bellusci, Robyn Meech, Helen P. Makarenkova, and Natalie A. Afshari. Role of fgf10/fgfr2b signaling in homeostasis and regeneration of adult lacrimal gland and corneal epithelium proliferation. Investigative Opthalmology &amp; Visual Science, 64:21, Jan 2023. URL: https://doi.org/10.1167/iovs.64.1.21, doi:10.1167/iovs.64.1.21. This article has 35 citations.

23. (bzdega2022phenotypicspectrumof pages 3-5): Katarzyna Bzdega and J. Karolak. Phenotypic spectrum of fgf10-related disorders: a systematic review. PeerJ, Sep 2022. URL: https://doi.org/10.7717/peerj.14003, doi:10.7717/peerj.14003. This article has 14 citations and is from a peer-reviewed journal.

24. (garg2017alx4relayssequential pages 1-2): Ankur Garg, Mukesh Bansal, Noriko Gotoh, Gen-Sheng Feng, Jian Zhong, Fen Wang, Ariana Kariminejad, Steven Brooks, and Xin Zhang. Alx4 relays sequential fgf signaling to induce lacrimal gland morphogenesis. PLOS Genetics, 13:e1007047, Oct 2017. URL: https://doi.org/10.1371/journal.pgen.1007047, doi:10.1371/journal.pgen.1007047. This article has 33 citations and is from a domain leading peer-reviewed journal.

25. (zhang2020anessentialrequirement pages 1-2): Yang Zhang, Juan M. Fons, Mohammad K. Hajihosseini, Tianyu Zhang, and Abigail S. Tucker. An essential requirement for fgf10 in pinna extension sheds light on auricle defects in ladd syndrome. Frontiers in Cell and Developmental Biology, Dec 2020. URL: https://doi.org/10.3389/fcell.2020.609643, doi:10.3389/fcell.2020.609643. This article has 15 citations.

26. (ikeda2024harderianglanddevelopment pages 1-2): Shiori Ikeda, Keita Sato, Hirofumi Fujita, Hitomi Ono-Minagi, Satoru Miyaishi, Tsutomu Nohno, and Hideyo Ohuchi. Harderian gland development and degeneration in the fgf10-deficient heterozygous mouse. Journal of Developmental Biology, 12:16, Jun 2024. URL: https://doi.org/10.3390/jdb12020016, doi:10.3390/jdb12020016. This article has 2 citations.

27. (zhang2023identificationofa pages 2-3): Hong-Yang Zhang, Chun-yan Zhang, Fei Wang, H. Tao, Yanni Tian, Xibin Zhou, F. Bai, Peng Wang, Jianzhu Cui, Min-Jie Zhang, and Li-hua Wang. Identification of a novel mutation in the fgf10 gene in a chinese family with obvious congenital lacrimal duct dysplasia in lacrimo-auriculo-dento-digital syndrome. International journal of ophthalmology, 16 4:499-504, Apr 2023. URL: https://doi.org/10.18240/ijo.2023.04.02, doi:10.18240/ijo.2023.04.02. This article has 7 citations and is from a peer-reviewed journal.

28. (reynafabian2024decipheringtheetiology pages 2-3): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

29. (reynafabian2024decipheringtheetiology pages 1-2): Miriam E. Reyna-Fabián, Liliana Fernández-Hernández, Sergio Enríquez-Flores, David Apam-Garduño, Carolina Prado-Larrea, Go Hun Seo, Rin Khang, and Vianney Cortés-González. Deciphering the etiology of undiagnosed ocular anomalies along with systemic alterations in pediatric patients through whole exome sequencing. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-65227-6, doi:10.1038/s41598-024-65227-6. This article has 5 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Lacrimoauriculodentodigital_Syndrome-deep-research-falcon_artifacts/artifact-00.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41598-024-65227-6` (18 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.