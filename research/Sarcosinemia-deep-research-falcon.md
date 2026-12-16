---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-11T19:54:13.604997'
end_time: '2026-12-11T20:00:38.925192'
duration_seconds: 385.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Sarcosinemia
  mondo_id: MONDO:0010008
  category: Mendelian
  causal_genes: SARDH
  omim_id: OMIM:268900
  synonyms: hypersarcosinemia; sarcosine dehydrogenase deficiency; SARDH deficiency;
    sarcosinaemia
provider_config:
  trajectory_id: 2025697b-a224-4278-8ba2-0f1429597026
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 2025697b-a224-4278-8ba2-0f1429597026
trajectory_id: 2025697b-a224-4278-8ba2-0f1429597026
answer_status: successful
citation_count: 35
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Sarcosinemia-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Sarcosinemia-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000024 As requested, here is a tight crop of
    Table 1 from page 95 of the document. This table contains the biochemical analysis
    results fo'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sarcosinemia
- **MONDO ID:** MONDO:0010008 (if available)
- **Causal gene(s):** SARDH
- **OMIM:** OMIM:268900
- **Synonyms:** hypersarcosinemia; sarcosine dehydrogenase deficiency; SARDH deficiency; sarcosinaemia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sarcosinemia** covering all of the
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


## Output

# Sarcosinemia: disease-characteristics research report

**Sarcosinemia associated with the causal gene *SARDH*** is a rare, usually autosomal-recessive disorder of sarcosine metabolism, identified here as **MONDO:0010008 / OMIM:268900**. Reduced sarcosine dehydrogenase activity impairs conversion of sarcosine (N-methylglycine) to glycine, producing elevated circulating sarcosine and sarcosinuria. The biochemical phenotype is better established than a uniform clinical syndrome: some affected people are apparently well, whereas selected reports describe neurodevelopmental or neurological findings. Consequently, an elevated sarcosine result alone should not be taken to establish that every co-occurring symptom was caused by *SARDH* deficiency. The MONDO–*SARDH* association is present in Open Targets. (OpenTargets Search: sarcosinemia-SARDH, benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8)

**Evidence and currency.** The most directly informative sources retrieved were a 2012 human case, a 2019 study combining observations in 11 children with engineered mice, 2023 rat and fly experiments, and a single genetically investigated case published in 2026. The 2023 studies illuminate *Sardh* biology but are **not** new human sarcosinemia cohorts; no disease-specific 2024 clinical cohort was established by this search. A foundational mutation report, Bar-Joseph *et al.*, *Human Genetics* (2012), DOI [10.1007/s00439-012-1207-x](https://doi.org/10.1007/s00439-012-1207-x), was identified through the bibliography of the 2012 case report, but its primary results could not be checked in retrieved full text. PMID **22825317** is linked to the *SARDH* association in Open Targets; a complete, independently verified PMID inventory was not available, so the source URLs below use verified DOIs rather than invented identifiers. (OpenTargets Search: sarcosinemia-SARDH, benarrosh2012ayoungadult pages 2-4, ai2019endogenousformaldehydeis pages 7-9)

The following table distinguishes observations in patients from experimental systems and records the main limitations of each.

| Evidence/source | System/sample | Observed disease-specific result | Important caveat |
|---|---|---|---|
| Benarrosh et al., 2012; [DOI: 10.1007/8904_2012_185](https://doi.org/10.1007/8904_2012_185) | Human case: one 19-year-old male | Markedly elevated sarcosine in plasma, urine, and CSF accompanied progressive developmental disability, cognitive impairment, dystonia, dysarthria, and ataxia; two years of memantine produced no meaningful gait or cognitive improvement. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4) | No causal **SARDH** sequence variant was identified; maternal isodisomy near 9q34 was only proposed. Plasma and CSF units were printed as mmol/L and cannot safely be reinterpreted as µmol/L. Single uncontrolled case. (benarrosh2012ayoungadult pages 4-4, benarrosh2012ayoungadult pages 1-2) |
| Ai et al., 2019; [DOI: 10.1038/s42003-019-0694-x](https://doi.org/10.1038/s42003-019-0694-x) | Human observational sample of 11 preschool children with sarcosinemia/SARDH mutation plus engineered *Sardh*−/− mice and cellular experiments | Children reportedly had formaldehyde deficiency and low IQ; *Sardh*−/− mice showed impaired spatial memory and reduced NMDA-receptor currents. Formaldehyde rescue and NR2B-C232 experiments supported a proposed SARDH→formaldehyde→NMDA-plasticity mechanism. (ai2019endogenousformaldehydeis pages 7-9, ai2019endogenousformaldehydeis pages 9-9, ai2019endogenousformaldehydeis pages 4-5) | Preliminary, small human sample; much of the causal evidence came from engineered mice, brain slices, and cultured cells. Formaldehyde supplementation is not an established human treatment, and the experiments do not prove that all clinical manifestations result from this pathway. |
| Tanaka et al., 2023; [DOI: 10.1038/s41598-022-26115-z](https://doi.org/10.1038/s41598-022-26115-z) | *Smek2*-dysfunctional ExHC rats and rat hepatoma-cell siRNA experiments | Rats lacked detectable hepatic SARDH protein and had serum sarcosine of approximately 300 µM versus approximately 41–52 µM in congenic controls; *Smek2* knockdown reduced *Sardh* expression, supporting indirect regulation of sarcosine metabolism. (tanaka2023mutationinsmek2 pages 4-6, tanaka2023mutationinsmek2 pages 6-7) | This is a **Smek2** rat model—not inherited human **SARDH** deficiency. Small groups, indirect regulation, and accompanying hyperhomocysteinemia limit disease-specific translation. (tanaka2023mutationinsmek2 pages 7-8) |
| Livelo et al., 2023; [DOI: 10.1038/s41467-023-36474-4](https://doi.org/10.1038/s41467-023-36474-4) | Muscle-specific *Sardh* RNAi in female *Drosophila* obesity models | *Sardh* knockdown caused muscle dysfunction, ectopic lipid accumulation, and loss of the muscle-performance protection normally associated with time-restricted feeding, supporting a conserved role in muscle glycine metabolism. (livelo2023timerestrictedfeedingpromotes pages 5-6, livelo2023timerestrictedfeedingpromotes pages 9-10, livelo2023timerestrictedfeedingpromotes pages 1-2) | The model does not reproduce genetically confirmed human sarcosinemia, and time-restricted feeding is neither a tested nor established clinical treatment for SARDH deficiency. Sardh-specific effect sizes were not available in the retrieved excerpts. |
| Shi et al., 2026; [DOI: 10.1186/s12887-026-07217-3](https://doi.org/10.1186/s12887-026-07217-3) | Human case: one previously healthy 6-year-old boy | Compound-heterozygous **SARDH** variants c.293G>C (p.Arg98Pro; paternal) and c.679C>T (p.Arg227Ter; maternal), marked sarcosinuria, and elevated CSF sarcosine accompanied an acute encephalitis-like illness with persistent symmetric cytotoxic white-matter edema. (shi2026hypersarcosinemiapresentingas pages 1-2, shi2026hypersarcosinemiapresentingas pages 2-5) | Variants were described as suspected pathogenic, and this is one case with possible coincident inflammation. Partial radiological improvement and reduced sarcosinuria after folate/mecobalamin cannot establish efficacy or causality. (shi2026hypersarcosinemiapresentingas pages 8-9, shi2026hypersarcosinemiapresentingas pages 9-10) |


*Table: Human and experimental evidence for SARDH-associated sarcosinemia, ordered chronologically and separated by study system. Caveats distinguish genetically confirmed disease from indirect models and unproven treatment observations.*

## 1. Disease information

**Definition and identifiers.** Sarcosinemia, hypersarcosinemia, sarcosinaemia, sarcosine dehydrogenase deficiency, and *SARDH* deficiency are relevant names for the target condition. The supported identifiers are **MONDO:0010008** and **OMIM:268900**; the human gene is *SARDH*, Ensembl **ENSG00000123453**, at **9q34**. These are disease-level mappings and published observations, **not** an individual EHR extract. A disease-specific Orphanet identifier, MeSH descriptor, and distinct ICD-10/ICD-11 code were **not verified** and should not be populated by guessing or by treating a broad metabolic-disease code as specific. (OpenTargets Search: sarcosinemia-SARDH, benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 4-4)

**Interpretive boundary.** “Hypersarcosinemia” describes a measured biochemical state and is not, without molecular or biochemical evaluation, proof of inherited *SARDH* deficiency. The 2012 clinicians also evaluated another metabolic disorder and noted that the cause of their patient’s *SARDH*-like biochemical phenotype remained genetically unresolved. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 4-4)

## 2. Etiology and risk or protective factors

**Established cause.** Biallelic, functionally consequential germline changes in *SARDH* can reduce the mitochondrial enzyme’s ability to clear sarcosine; the family-based 2026 report documented variants inherited separately from the father and mother. Autosomal-recessive inheritance therefore informs family risk. The presence of sarcosinuria in a patient with **no identified *SARDH* sequence mutation** in the 2012 report illustrates why biochemical and molecular diagnoses should be recorded separately. (shi2026hypersarcosinemiapresentingas pages 1-2, shi2026hypersarcosinemiapresentingas pages 2-5, benarrosh2012ayoungadult pages 4-4)

**Modifiers and environment.** No validated human susceptibility loci, protective alleles, quantitative gene–environment interactions, causal toxins, occupational exposures, infectious cause, or lifestyle risk factors were identified. In **rats**, *Smek2* dysfunction markedly reduced hepatic *Sardh* expression and raised sarcosine even without added dietary cholesterol; this is a plausible **experimental regulatory modifier**, not an established human *SARDH* modifier. An intercurrent inflammatory or infectious trigger was proposed for one child’s acute illness in 2026, but the authors explicitly could not distinguish a metabolic trigger from coincident inflammation or infection. No diet or vitamin regimen has demonstrated prevention of genetically determined sarcosinemia. (tanaka2023mutationinsmek2 pages 4-6, tanaka2023mutationinsmek2 pages 6-7, shi2026hypersarcosinemiapresentingas pages 5-8, shi2026hypersarcosinemiapresentingas pages 8-9)

## 3. Phenotypes and proposed HPO annotations

**Annotation principle:** distinguish the *reproducible biochemical phenotype* from *reported, inconsistently attributable clinical associations*. No representative, genetically stratified cohort supplies reliable percentages for the individual findings below. The 2012 authors estimated that roughly **30 cases had been reported** and cautioned that their descriptions were too sparse to define a dependable clinical phenotype; that historical publication count is **not prevalence**. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4)

| Finding and phenotype type | Onset, severity, course, and frequency supported by reports | Suggested HPO concept; qualification |
|---|---|---|
| Increased plasma/serum sarcosine and sarcosinuria; **laboratory abnormalities** | Detectable biochemically in childhood or later; persistently marked in the studied 2012 adult. Frequency cannot be estimated in all genotypes. | **Increased circulating sarcosine level; sarcosinuria**—use exact HPO IDs only after ontology-browser validation. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4) |
| Increased CSF sarcosine; **laboratory abnormality** | Documented in an affected 2012 adult and a 2026 child; not systematically assessed across patients. | **Increased cerebrospinal fluid sarcosine level**, subject to term validation. (benarrosh2012ayoungadult pages 2-4, shi2026hypersarcosinemiapresentingas pages 2-5) |
| Developmental delay, intellectual disability, impaired speech; **developmental/behavioral findings** | Childhood onset in the 2012 case; sometimes absent, including in the previously healthy child reported in 2026. Variable severity; no valid percentage. Schooling and communication were affected in the 2012 case. | **HP:0001263 Global developmental delay**, **HP:0001249 Intellectual disability**, **HP:0000750 Delayed speech and language development**—the last is a candidate for term-name verification. (benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8) |
| Dystonia, gait instability/ataxia, dysarthria, hypotonia and hyperreflexia; **neurological signs** | In one case, dystonic posture began in infancy, walking deteriorated around age 9, and dysarthria/ataxia emerged around age 16; progression was slow, not a generalizable natural history. Dressing/mobility and coordinated movement were affected. | **HP:0001332 Dystonia**, **HP:0001251 Ataxia**, **HP:0001260 Dysarthria**, **HP:0001252 Muscular hypotonia**, **HP:0001347 Hyperreflexia**; case-level associations. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4) |
| Cerebellar vermian atrophy; **imaging sign** | Mild in one 2012 adult; frequency and specificity unknown. | **Cerebellar vermis atrophy**, exact HP identifier to verify. (benarrosh2012ayoungadult pages 2-4) |
| Acute headache, vomiting, lethargy, fever, and symmetric white-matter restricted diffusion; **symptoms/imaging signs** | An acute episode at age 6 in **one** 2026 patient; MRI abnormalities persisted for months even as symptoms resolved. Not a typical or proven *SARDH*-specific presentation. | **HP:0002315 Headache**, **HP:0002013 Vomiting**, **HP:0001254 Lethargy**; annotate white-matter diffusion restriction descriptively pending term verification. (shi2026hypersarcosinemiapresentingas pages 1-2, shi2026hypersarcosinemiapresentingas pages 2-5, shi2026hypersarcosinemiapresentingas pages 8-9) |
| Visual abnormality, hearing loss, cardiomyopathy, seizures or myoclonus; **historical case associations** | Mentioned among sparse reports; causation, frequency, onset, and course cannot be resolved. A congenital cataract and iris atrophy occurred in the 2012 case, but co-occurrence does not prove disease specificity. | Propose matching HPO terms **only with individual-case provenance**, not as core *SARDH* features. (benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8) |

No disease-specific EQ-5D, SF-36, PROMIS, or phenotype-specific quality-of-life estimates were identified. The reported need for specialized schooling and impaired mobility documents real individual-level functional impact, not an average burden among all people with sarcosinemia. **Abstract wording:** Benarrosh *et al.* wrote, “Although this condition may remain inapparent until later life, it has been reported in rare cases to lead to neurodevelopmental disability.” (benarrosh2012ayoungadult pages 1-2)

## 4. Genetic and molecular information

* **Gene and locus:** *SARDH* encodes sarcosine dehydrogenase and was described at chromosome **9q34**; the 2012 case report described **21 exons** spanning about **75 kb**. Ensembl gene identifier: **ENSG00000123453**. An HGNC numerical identifier and protein accession were **not independently verified** for this report. (OpenTargets Search: sarcosinemia-SARDH, benarrosh2012ayoungadult pages 4-4)
* **Documented family variants:** In the 2026 child, paternal **c.293G>C, p.Arg98Pro** is a missense change; maternal **c.679C>T, p.Arg227Ter** is a premature-stop/nonsense change. The authors called the variant finding **preliminarily suspected pathogenic**; this is **not** a substitute for independently reviewed ClinVar/ClinGen ACMG classifications, transcript-specific normalization, measured residual enzyme activity, or a published allele-frequency estimate. Both parental origins and the child’s compound-heterozygous state were reported. Treat the predicted loss of protein function from p.Arg227Ter as a molecular prediction, not an experimentally measured result in that patient. (shi2026hypersarcosinemiapresentingas pages 2-5)
* **Important counterexample:** No *SARDH* mutation was detected in the severely affected 2012 patient. Maternal isodisomy near 9q34 was proposed as a possible explanation but not demonstrated to be a pathogenic deletion, coding variant, or other defined *SARDH* lesion. Do **not** list that patient as sequence-confirmed. (benarrosh2012ayoungadult pages 4-4)
* **Unresolved:** Population frequencies of these variants; verified founder mutations; penetrance by genotype; established human modifier genes or protective variants; germline mosaicism; disease-causing chromosomal rearrangements; and *SARDH*-specific disease epigenetic changes were not established. Cell-line evidence for post-transcriptional regulation by RNF146/tankyrases does not itself establish a patient modifier or inherited epigenetic mechanism. (nie2020proteomewideanalysisreveals pages 1-3, nie2020proteomewideanalysisreveals pages 18-20)

## 5. Environmental information

No toxin, radiation, pollution, occupational exposure, smoking, alcohol, pathogen, or exercise pattern was shown to cause inherited *SARDH* deficiency. Diet can influence metabolite supply, but the rat result that hypersarcosinemia occurred **with or without dietary cholesterol** is evidence against extrapolating a cholesterol exposure as the primary cause of that rat phenotype. The 2026 child’s fever, CSF pleocytosis, and interleukin-6 elevation could reflect an intercurrent process; an infection-driven *SARDH* decompensation remains a **hypothesis**, not a proven gene–environment interaction. (tanaka2023mutationinsmek2 pages 6-7, tanaka2023mutationinsmek2 pages 4-6, shi2026hypersarcosinemiapresentingas pages 8-9)

## 6. Mechanism and pathophysiology

**Ordered causal chain; evidence status is specified at each branch:**

1. **Biallelic deleterious *SARDH* variants lead to** reduced functional mitochondrial sarcosine dehydrogenase; the family’s variants establish segregation and biochemical association, whereas residual activity for those exact variants was not reported. (shi2026hypersarcosinemiapresentingas pages 2-5, benarrosh2012ayoungadult pages 1-2)
2. **Reduced sarcosine dehydrogenase activity leads to** impaired sarcosine-to-glycine turnover in mitochondrial one-carbon metabolism; this is the established biochemical interpretation of the enzyme defect. (benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8)
3. **Reduced turnover results in** increased circulating sarcosine, renal sarcosine excretion, and, in studied patients, increased CSF sarcosine; these downstream biochemical changes were observed in human cases. (benarrosh2012ayoungadult pages 2-4, benarrosh2012ayoungadult media 8ffa283b, shi2026hypersarcosinemiapresentingas pages 2-5)
4. **Branch A—reduced enzyme-linked endogenous formaldehyde production may lead to** altered hippocampal NMDA-receptor signaling and plasticity, **which may result in** cognitive impairment. This branch is supported substantially by engineered-mouse, brain-slice, and cell experiments, with limited associations in children; it is **not established as the universal human clinical mechanism**. (ai2019endogenousformaldehydeis pages 7-9, ai2019endogenousformaldehydeis pages 9-9, ai2019endogenousformaldehydeis pages 4-5)
5. **Branch B—sarcosine accumulation was inferred to disrupt** other one-carbon or neuronal metabolic processes, **potentially resulting in** white-matter cellular stress or edema. A further proposed branch from metabolic stress to immune activation was **not demonstrated**; intercurrent infection or independent inflammation remains an alternative explanation for the 2026 case. (shi2026hypersarcosinemiapresentingas pages 5-8, shi2026hypersarcosinemiapresentingas pages 8-9)

**Biochemical and cellular detail.** The pathway connects dimethylglycine conversion to sarcosine, *SARDH*-mediated conversion onward to glycine, and mitochondrial one-carbon metabolism. Suitable **provisional** process annotations are *sarcosine metabolic process*, *glycine metabolic process*, *one-carbon metabolic process*, and *tetrahydrofolate metabolic process*; verify exact GO accessions and reaction-specific cofactors against a current ontology or curated pathway before database import. Suggested chemical mappings are **CHEBI:15611 sarcosine** and **CHEBI:15428 glycine**, **subject to accession verification**. No patient-specific Wnt, MAPK, mTOR, PI3K–AKT, apoptosis, autophagy, or primary immune-disease cascade has been demonstrated. (benarrosh2012ayoungadult pages 1-2, tanaka2023mutationinsmek2 pages 6-7, shi2026hypersarcosinemiapresentingas pages 5-8)

**Experimental branch A.** Ai *et al.* reported impaired spatial learning and reduced brain NMDA currents in *Sardh*−/− mice and an association between urinary formaldehyde and cognitive performance in **11** children with sarcosinemia/*SARDH* mutation. In cultured receptor experiments, altering **NR2B C232** reduced formaldehyde enhancement of NMDA currents; excessive formaldehyde could instead suppress NMDA signaling. This dose-dependent laboratory result is **not** evidence for giving formaldehyde to patients. (ai2019endogenousformaldehydeis pages 7-9, ai2019endogenousformaldehydeis pages 9-9, ai2019endogenousformaldehydeis pages 5-7, ai2019endogenousformaldehydeis pages 4-5)

**Experimental regulatory and profiling results.** In *Smek2*-dysfunctional rats, hepatic *Sardh* expression/protein fell, with serum sarcosine about **300 µM versus approximately 41–52 µM** in congenic controls; *Smek2* knockdown reduced *Sardh* expression in rat hepatoma cells. This supplies rat transcriptomic/protein and metabolite evidence, but not a human *SARDH* modifier diagnosis. Separate cultured-cell proteomics associated RNF146 and tankyrase deficiency with higher SARDH abundance; direct patient-level pathogenic consequences were not demonstrated. No validated *SARDH*-patient transcriptomic, lipidomic, spatial, single-cell, multi-omics, CRISPR-screen, or epigenomic disease signature was established. (tanaka2023mutationinsmek2 pages 4-6, tanaka2023mutationinsmek2 pages 6-7, nie2020proteomewideanalysisreveals pages 1-3, nie2020proteomewideanalysisreveals pages 18-20)

## 7. Anatomical structures affected

**Demonstrated biochemical compartment:** mitochondrial sarcosine metabolism, especially in liver; the 2012 authors also noted sarcosine dehydrogenase in brain. Suggested cellular-component annotation: **GO:0005759 mitochondrial matrix** (**verify accession at import**). Hepatocytes are a plausible major metabolic source (**candidate CL:0000182**, verify), but liver histopathology was not demonstrated in the cited human cases. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 4-4, tanaka2023mutationinsmek2 pages 4-6)

**Clinical and experimental nervous system:** cerebellar vermis/anterior cerebellum in the adult MRI, and bilateral cerebral subcortical white matter and corpus-callosum splenium in one child. Suggested anatomical mappings are **UBERON:0002037 cerebellum**, **UBERON:0000955 brain**, and terms for *cerebellar vermis*, *cerebral white matter*, *corpus callosum*, and *liver* after exact-ID verification. Hippocampal neuronal function is experimentally implicated by the mouse learning/NMDA results (**candidate CL:0000540 neuron**, not a proven specifically targeted patient cell type). The 2026 MRI was **bilateral**; neither a universal laterality pattern nor a consistent distribution of tissue injury is known. (benarrosh2012ayoungadult pages 2-4, ai2019endogenousformaldehydeis pages 7-9, shi2026hypersarcosinemiapresentingas pages 2-5)

## 8. Temporal development

The enzymatic liability is inherited, but **clinical onset varies or may not occur**. In the 2012 case, hypotonia/dystonia were noticed in infancy, delayed speech by age 2, worsening gait around age 9, and dysarthria/ataxia around age 16; global IQ was reported stable on four-year follow-up despite mobility problems. A different child was described as previously healthy until an acute presentation at age 6. Thus neither compulsory neonatal neurological onset nor a standard sequence of early/intermediate/end-stage disease is supported. Persistence of the biochemical abnormality does not imply inexorable clinical progression. No established remission distribution or critical treatment window was found. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4, shi2026hypersarcosinemiapresentingas pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8)

## 9. Inheritance and population

Autosomal-recessive inheritance is supported by the disease literature and by the paternal/maternal *SARDH* variant segregation in the 2026 child. For two confirmed heterozygous parental carriers, the **Mendelian genotype risk** in each pregnancy is 25% biallelic, 50% carrier, and 25% neither; this is not a claim that all biallelic children develop neurological symptoms. Clinical penetrance, age-dependent penetrance, carrier frequency, founder effects, consanguinity enrichment, anticipation, germline mosaicism, geographic concentration, sex ratio, incidence, and prevalence **cannot be reliably quantified** from the retrieved cases. The approximately **30 published cases** reported in 2012 are neither a denominator-based prevalence nor a complete current case count. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4, shi2026hypersarcosinemiapresentingas pages 2-5)

## 10. Diagnostics and differential diagnosis

**Practical diagnostic sequence, inferred from published investigations rather than an issued guideline:**

1. **Confirm the biochemical finding:** quantify sarcosine in plasma and urine using a validated amino-acid/metabolite assay, with age-, matrix-, and laboratory-specific reference limits; repeat if unexpected. In an appropriate neurological evaluation, CSF testing may be informative but is not a routine prerequisite. A 2012 adult had repeated high plasma, urine, and CSF measurements; the 2026 child had urine sarcosine still **>70-fold above controls at day 66**, and later CSF sarcosine **5.95-fold above controls**. (benarrosh2012ayoungadult pages 2-4, benarrosh2012ayoungadult media 8ffa283b, shi2026hypersarcosinemiapresentingas pages 2-5)
2. **Investigate alternative metabolic causes or accompanying disorders:** examine other amino acids and metabolic markers according to the differential. The 2012 workup considered and sought to exclude glutaric aciduria type II; in the acute child, infectious/autoimmune testing and serial MRI were important because CSF pleocytosis and fever were **not specific** to sarcosinemia. A sarcosine measurement must not be equated with a *SARDH* genotype. (benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 8-9)
3. **Establish the molecular basis:** sequence *SARDH* in a compatible biochemically confirmed case, consider an inherited-metabolic-disease multigene panel or exome/genome sequencing when the differential is broad, and test parental segregation for suspected biallelic variants. Family exome sequencing and segregation identified the variants in the 2026 patient. Reassess variant classifications against current transcript-specific clinical databases. A negative coding sequence result does **not** explain or exclude all biochemical cases, as illustrated by the 2012 report. (shi2026hypersarcosinemiapresentingas pages 2-5, benarrosh2012ayoungadult pages 4-4)
4. **Assess symptoms on their merits:** neurological/developmental examination, individualized MRI or EEG when clinically indicated; EEG was initially normal in the acutely ill child, and serial diffusion-weighted MRI helped define the persistent white-matter abnormality. Imaging and electrophysiology are **not validated diagnostic biomarkers** for *SARDH* deficiency. (shi2026hypersarcosinemiapresentingas pages 1-2, shi2026hypersarcosinemiapresentingas pages 2-5)

**Data-integrity warning:** the 2012 biochemical **Table 1**, visually checked, prints plasma sarcosine **319, 326, 379 and 238 “mmol/L”** against **“<10”**, urine **1,214, 655 and 631 “mmol/mmol creatinine”** against **“<50”**, and CSF **7, 12 and 12 “mmol/L”** where reference is *undetectable*. These unusually presented units should be transcribed **as printed with an explicit source-unit warning**, **not silently converted to µmol/L or used as a clinical cutoff** without laboratory confirmation. (benarrosh2012ayoungadult pages 2-4, benarrosh2012ayoungadult media 8ffa283b)

No validated disease-specific LOINC mapping, standardized diagnostic threshold, enzyme-assay cutoff, or evidence that this condition belongs to a universal recommended newborn-screening panel was established. Targeted testing and family cascade assessment are reasonable when the family genotype is known; comparative performance of WES, WGS, single-gene testing, and panels is unknown. Chromosomal microarray, karyotyping, FISH, mitochondrial-DNA sequencing, repeat-expansion testing, RNA-seq, proteomics, epigenomics, and liquid biopsy have **no established routine disease-specific role**; broader studies may still be appropriate for a patient’s *independent* differential diagnosis. (shi2026hypersarcosinemiapresentingas pages 2-5, benarrosh2012ayoungadult pages 4-4)

## 11. Outcome and prognosis

No trustworthy disease-specific survival, life expectancy, mortality, disability-adjusted burden, treatment-response probability, or prognostic model was found. The biochemical phenotype can coexist with apparently normal function, while individual cases have had persistent developmental disability or progressive movement problems; one acutely ill child improved clinically while MRI abnormalities persisted. Thus the outcome for a particular individual cannot be predicted from sarcosinuria alone. There are no validated prognostic sarcosine, formaldehyde, imaging, or genotype thresholds and no quantified risk for cardiomyopathy, epilepsy, or organ failure. No disease-specific quality-of-life instrument results were identified. (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4, ai2019endogenousformaldehydeis pages 7-9, shi2026hypersarcosinemiapresentingas pages 8-9)

## 12. Treatment and real-world implementation

**No established disease-modifying therapy or evidence-based treatment algorithm was verified.** The most concrete real-world implementations are metabolic testing, variant/segregation analysis, individualized neurological assessment, family counseling, and supportive therapies when a patient has disabilities. There is no defensible numerical treatment-response rate. (benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 2-5, shi2026hypersarcosinemiapresentingas pages 9-10)

* **Memantine, experimental off-label symptomatic trial:** The 2012 patient received **20 mg/day for year 1, then 40 mg/day for year 2**, alongside rehabilitation and orthopedic care, without meaningful gait or cognitive improvement. The proposed glycine-transporter/NMDA rationale did not translate into benefit in this individual; no controlled efficacy or disease-specific adverse-event estimates exist. NCIT **candidate concepts:** *Memantine*, *Pharmacologic Therapy*—confirm exact NCIT codes before ingestion. **Abstract quote:** “A 2-year pharmacological treatment with memantine was negative on the clinical signs.” (benarrosh2012ayoungadult pages 1-2, benarrosh2012ayoungadult pages 2-4)
* **Folic acid and mecobalamin, unproven single-case supplementation:** A child received **folic acid 5 mg/day and mecobalamin 0.5 mg/day** after discharge; follow-up showed lower sarcosinuria and partial radiological improvement. The investigators specifically state that **no causal therapeutic conclusion can be drawn** because the observation is uncontrolled and concurrent recovery or fluctuation is possible. Suggested NCIT candidates: *Folic Acid*, *Methylcobalamin*, *Vitamin Supplementation*; verify preferred labels/codes. Folate/riboflavin loading was **not performed** in the older case because the authors judged previous therapeutic efficiency weak. (shi2026hypersarcosinemiapresentingas pages 1-2, benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 9-10)
* **Supportive/rehabilitative care:** For documented gait, speech, learning, or other impairments, individualized physical, occupational, speech, and educational interventions can address functional needs; these are **general supportive approaches**, not interventions shown to correct the enzyme defect. NCIT candidate clinical concepts should be checked against the current vocabulary rather than supplied with unverified codes. (benarrosh2012ayoungadult pages 1-2)
* **Not established for this disease:** a validated sarcosine-restricted diet, riboflavin rescue, formaldehyde administration, immunotherapy, surgery, gene or cell therapy, RNA therapy, pharmacogenomic dosing, or a registered disease-specific interventional trial. Formaldehyde replacement in mice is **not a human treatment recommendation**. Searches returned no directly relevant sarcosinemia trial, which should not be interpreted as proof that none exists in any registry. (ai2019endogenousformaldehydeis pages 7-9, shi2026hypersarcosinemiapresentingas pages 9-10)

## 13. Prevention

**Primary:** An inherited *SARDH* genotype is not prevented by immunization, sanitation, toxin avoidance, or ordinary lifestyle change. For informed reproductive choices, offer appropriate counseling when familial variants are known; prenatal or preimplantation testing may be technically considered after variant validation, but outcome counseling must reflect uncertain clinical penetrance. **Secondary:** Test at-risk relatives and investigate confirmed high sarcosine results rather than assuming that nonspecific symptoms represent disease. **Tertiary:** Monitor and manage observed neurological or developmental difficulties and reconsider competing diagnoses if symptoms do not fit the metabolic findings. No proven prophylactic drug, universal screening recommendation, or behavioral prevention program was identified. (shi2026hypersarcosinemiapresentingas pages 2-5, benarrosh2012ayoungadult pages 1-2, shi2026hypersarcosinemiapresentingas pages 5-8)

## 14. Other species and naturally occurring disease

**Human:** *Homo sapiens*, NCBI Taxon **9606**, is the species in which the Mendelian condition is described. Rat (*Rattus norvegicus*, **10116**), mouse (*Mus musculus*, **10090**), and fruit fly (*Drosophila melanogaster*, **7227**) carry studied *Sardh* orthologous biology; these common taxon IDs should be checked against NCBI Taxonomy at data-import time. No spontaneously occurring, clinically characterized *SARDH*-deficiency syndrome in a companion-animal breed or wildlife population, breed/VBO identifier, or veterinary burden estimate was established. The *Smek2* rat phenotype is an inherited **different-gene** experimental comparator, not proof of naturally occurring *SARDH* sarcosinemia in animals. There is no infectious transmission or zoonotic potential for the inherited metabolic defect. (ai2019endogenousformaldehydeis pages 7-9, tanaka2023mutationinsmek2 pages 4-6, livelo2023timerestrictedfeedingpromotes pages 9-10)

## 15. Model organisms and model limitations

* **Engineered *Sardh*−/− mouse:** This is the most directly genotype-relevant experimental model. Ai *et al.* found impaired spatial learning, reduced NMDA currents, and altered formaldehyde-related measurements; exogenous formaldehyde improved some mouse behavioral outcomes. It models a proposed cognitive pathway, **not** the full range, frequency, or treatment response of human disease. Mouse-strain/accession and MGI/IMPC stock identifiers were not established. (ai2019endogenousformaldehydeis pages 7-9, ai2019endogenousformaldehydeis pages 9-9)
* **ExHC *Smek2*-dysfunctional rat:** Markedly reduced hepatic SARDH, hypersarcosinemia, and hyperhomocysteinemia permit study of upstream *Sardh* expression and choline/one-carbon metabolism. Approximately **300 µM** serum sarcosine compared with **41–52 µM** in congenic rats is an experimental effect size, **not human prevalence or a diagnostic threshold**. The 2023 authors described small animal groups and possible indirect regulation; the genotype is ***Smek2*, not *Sardh***. **Abstract quote:** “Microarray analysis revealed that Smek2 dysfunction leads to extremely low sarcosine dehydrogenase (Sardh) expression in the liver of ExHC rats.” (tanaka2023mutationinsmek2 pages 7-8, tanaka2023mutationinsmek2 pages 4-6, tanaka2023mutationinsmek2 pages 6-7)
* **Muscle-specific *Sardh* RNAi fly:** In 2023 Drosophila obesity/time-restricted-feeding experiments, reduced *Sardh* impaired muscle performance and eliminated a feeding-schedule benefit while increasing ectopic muscle lipid. This supports conserved metabolic function but does **not** establish human muscle disease or dietary therapy. **Abstract quote:** “Muscle-specific knockdown of Gnmt, Sardh, and CG5955 lead to muscle dysfunction, ectopic lipid accumulation, and loss of TRF-mediated benefits.” (livelo2023timerestrictedfeedingpromotes pages 5-6, livelo2023timerestrictedfeedingpromotes pages 9-10, livelo2023timerestrictedfeedingpromotes pages 1-2)
* **Cultured-cell systems:** Rat hepatoma-cell *Smek2* siRNA reduced *Sardh* expression; RNF146/tankyrase knockout proteomics implicated regulation of SARDH abundance in other cell lines. These are useful mechanism-discovery systems but not validated patient-derived disease models. No *SARDH*-specific patient iPSC, organoid, zebrafish, yeast, or named deposited animal stock was substantiated here. (tanaka2023mutationinsmek2 pages 4-6, nie2020proteomewideanalysisreveals pages 1-3, nie2020proteomewideanalysisreveals pages 18-20)

**Knowledge-base confidence statement.** Record *SARDH*–sarcosinemia and elevated plasma/urine sarcosine as the strongest associations. Record neurological manifestations as **variable case-level observations**, and formaldehyde–NMDA, acute inflammatory white-matter injury, regulatory modifiers, and vitamin responsiveness as **distinct hypotheses or preliminary experimental findings**, not established defining features. All suggested GO, CL, UBERON, CHEBI, HPO, and NCIT entries above are **candidate mappings** where an exact authoritative accession was not confirmed. (OpenTargets Search: sarcosinemia-SARDH, benarrosh2012ayoungadult pages 1-2, ai2019endogenousformaldehydeis pages 7-9, shi2026hypersarcosinemiapresentingas pages 8-9, shi2026hypersarcosinemiapresentingas pages 9-10)

References

1. (OpenTargets Search: sarcosinemia-SARDH): Open Targets Query (sarcosinemia-SARDH, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (benarrosh2012ayoungadult pages 1-2): A. Benarrosh, R. Garnotel, Audrey Henry, C. Arndt, P. Gillery, J. Motte, and S. Bakchine. A young adult with sarcosinemia. no benefit from long duration treatment with memantine. JIMD reports, 9:93-96, Oct 2012. URL: https://doi.org/10.1007/8904\_2012\_185, doi:10.1007/8904\_2012\_185. This article has 11 citations and is from a peer-reviewed journal.

3. (shi2026hypersarcosinemiapresentingas pages 5-8): Jia Shi, Chunhua Zhang, Shuhong Ren, Weihua Zhang, Xiuwei Zhuo, and Changhong Ding. Hypersarcosinemia presenting as acute leukoencephalopathy with restricted diffusion in a young child. Jun 2026. URL: https://doi.org/10.1186/s12887-026-07217-3, doi:10.1186/s12887-026-07217-3. This article has 0 citations and is from a peer-reviewed journal.

4. (benarrosh2012ayoungadult pages 2-4): A. Benarrosh, R. Garnotel, Audrey Henry, C. Arndt, P. Gillery, J. Motte, and S. Bakchine. A young adult with sarcosinemia. no benefit from long duration treatment with memantine. JIMD reports, 9:93-96, Oct 2012. URL: https://doi.org/10.1007/8904\_2012\_185, doi:10.1007/8904\_2012\_185. This article has 11 citations and is from a peer-reviewed journal.

5. (ai2019endogenousformaldehydeis pages 7-9): Li Ai, Tao Tan, Yonghe Tang, Jun Yang, Dehua Cui, Rui Wang, Aibo Wang, Xuechao Fei, Yalan Di, Xiaoming Wang, Yan Yu, Shengjie Zhao, Weishan Wang, Shangying Bai, Xu Yang, Rongqiao He, Weiying Lin, Hongbin Han, Xiang Cai, and Zhiqian Tong. Endogenous formaldehyde is a memory-related molecule in mice and humans. Communications Biology, Nov 2019. URL: https://doi.org/10.1038/s42003-019-0694-x, doi:10.1038/s42003-019-0694-x. This article has 95 citations and is from a peer-reviewed journal.

6. (benarrosh2012ayoungadult pages 4-4): A. Benarrosh, R. Garnotel, Audrey Henry, C. Arndt, P. Gillery, J. Motte, and S. Bakchine. A young adult with sarcosinemia. no benefit from long duration treatment with memantine. JIMD reports, 9:93-96, Oct 2012. URL: https://doi.org/10.1007/8904\_2012\_185, doi:10.1007/8904\_2012\_185. This article has 11 citations and is from a peer-reviewed journal.

7. (ai2019endogenousformaldehydeis pages 9-9): Li Ai, Tao Tan, Yonghe Tang, Jun Yang, Dehua Cui, Rui Wang, Aibo Wang, Xuechao Fei, Yalan Di, Xiaoming Wang, Yan Yu, Shengjie Zhao, Weishan Wang, Shangying Bai, Xu Yang, Rongqiao He, Weiying Lin, Hongbin Han, Xiang Cai, and Zhiqian Tong. Endogenous formaldehyde is a memory-related molecule in mice and humans. Communications Biology, Nov 2019. URL: https://doi.org/10.1038/s42003-019-0694-x, doi:10.1038/s42003-019-0694-x. This article has 95 citations and is from a peer-reviewed journal.

8. (ai2019endogenousformaldehydeis pages 4-5): Li Ai, Tao Tan, Yonghe Tang, Jun Yang, Dehua Cui, Rui Wang, Aibo Wang, Xuechao Fei, Yalan Di, Xiaoming Wang, Yan Yu, Shengjie Zhao, Weishan Wang, Shangying Bai, Xu Yang, Rongqiao He, Weiying Lin, Hongbin Han, Xiang Cai, and Zhiqian Tong. Endogenous formaldehyde is a memory-related molecule in mice and humans. Communications Biology, Nov 2019. URL: https://doi.org/10.1038/s42003-019-0694-x, doi:10.1038/s42003-019-0694-x. This article has 95 citations and is from a peer-reviewed journal.

9. (tanaka2023mutationinsmek2 pages 4-6): Yasutake Tanaka, Michio Kawano, Sawako Nakashima, Chisato Yamaguchi, Makoto Asahina, Mai Sakamoto, Bungo Shirouchi, Kousuke Tashiro, Katsumi Imaizumi, and Masao Sato. Mutation in smek2 regulating hepatic glucose metabolism causes hypersarcosinemia and hyperhomocysteinemia in rats. Scientific Reports, Feb 2023. URL: https://doi.org/10.1038/s41598-022-26115-z, doi:10.1038/s41598-022-26115-z. This article has 5 citations and is from a peer-reviewed journal.

10. (tanaka2023mutationinsmek2 pages 6-7): Yasutake Tanaka, Michio Kawano, Sawako Nakashima, Chisato Yamaguchi, Makoto Asahina, Mai Sakamoto, Bungo Shirouchi, Kousuke Tashiro, Katsumi Imaizumi, and Masao Sato. Mutation in smek2 regulating hepatic glucose metabolism causes hypersarcosinemia and hyperhomocysteinemia in rats. Scientific Reports, Feb 2023. URL: https://doi.org/10.1038/s41598-022-26115-z, doi:10.1038/s41598-022-26115-z. This article has 5 citations and is from a peer-reviewed journal.

11. (tanaka2023mutationinsmek2 pages 7-8): Yasutake Tanaka, Michio Kawano, Sawako Nakashima, Chisato Yamaguchi, Makoto Asahina, Mai Sakamoto, Bungo Shirouchi, Kousuke Tashiro, Katsumi Imaizumi, and Masao Sato. Mutation in smek2 regulating hepatic glucose metabolism causes hypersarcosinemia and hyperhomocysteinemia in rats. Scientific Reports, Feb 2023. URL: https://doi.org/10.1038/s41598-022-26115-z, doi:10.1038/s41598-022-26115-z. This article has 5 citations and is from a peer-reviewed journal.

12. (livelo2023timerestrictedfeedingpromotes pages 5-6): Christopher Livelo, Yiming Guo, Farah Abou Daya, Vasanthi Rajasekaran, Shweta Varshney, Hiep D. Le, Stephen Barnes, Satchidananda Panda, and Girish C. Melkani. Time-restricted feeding promotes muscle function through purine cycle and ampk signaling in drosophila obesity models. Nature Communications, Feb 2023. URL: https://doi.org/10.1038/s41467-023-36474-4, doi:10.1038/s41467-023-36474-4. This article has 57 citations and is from a highest quality peer-reviewed journal.

13. (livelo2023timerestrictedfeedingpromotes pages 9-10): Christopher Livelo, Yiming Guo, Farah Abou Daya, Vasanthi Rajasekaran, Shweta Varshney, Hiep D. Le, Stephen Barnes, Satchidananda Panda, and Girish C. Melkani. Time-restricted feeding promotes muscle function through purine cycle and ampk signaling in drosophila obesity models. Nature Communications, Feb 2023. URL: https://doi.org/10.1038/s41467-023-36474-4, doi:10.1038/s41467-023-36474-4. This article has 57 citations and is from a highest quality peer-reviewed journal.

14. (livelo2023timerestrictedfeedingpromotes pages 1-2): Christopher Livelo, Yiming Guo, Farah Abou Daya, Vasanthi Rajasekaran, Shweta Varshney, Hiep D. Le, Stephen Barnes, Satchidananda Panda, and Girish C. Melkani. Time-restricted feeding promotes muscle function through purine cycle and ampk signaling in drosophila obesity models. Nature Communications, Feb 2023. URL: https://doi.org/10.1038/s41467-023-36474-4, doi:10.1038/s41467-023-36474-4. This article has 57 citations and is from a highest quality peer-reviewed journal.

15. (shi2026hypersarcosinemiapresentingas pages 1-2): Jia Shi, Chunhua Zhang, Shuhong Ren, Weihua Zhang, Xiuwei Zhuo, and Changhong Ding. Hypersarcosinemia presenting as acute leukoencephalopathy with restricted diffusion in a young child. Jun 2026. URL: https://doi.org/10.1186/s12887-026-07217-3, doi:10.1186/s12887-026-07217-3. This article has 0 citations and is from a peer-reviewed journal.

16. (shi2026hypersarcosinemiapresentingas pages 2-5): Jia Shi, Chunhua Zhang, Shuhong Ren, Weihua Zhang, Xiuwei Zhuo, and Changhong Ding. Hypersarcosinemia presenting as acute leukoencephalopathy with restricted diffusion in a young child. Jun 2026. URL: https://doi.org/10.1186/s12887-026-07217-3, doi:10.1186/s12887-026-07217-3. This article has 0 citations and is from a peer-reviewed journal.

17. (shi2026hypersarcosinemiapresentingas pages 8-9): Jia Shi, Chunhua Zhang, Shuhong Ren, Weihua Zhang, Xiuwei Zhuo, and Changhong Ding. Hypersarcosinemia presenting as acute leukoencephalopathy with restricted diffusion in a young child. Jun 2026. URL: https://doi.org/10.1186/s12887-026-07217-3, doi:10.1186/s12887-026-07217-3. This article has 0 citations and is from a peer-reviewed journal.

18. (shi2026hypersarcosinemiapresentingas pages 9-10): Jia Shi, Chunhua Zhang, Shuhong Ren, Weihua Zhang, Xiuwei Zhuo, and Changhong Ding. Hypersarcosinemia presenting as acute leukoencephalopathy with restricted diffusion in a young child. Jun 2026. URL: https://doi.org/10.1186/s12887-026-07217-3, doi:10.1186/s12887-026-07217-3. This article has 0 citations and is from a peer-reviewed journal.

19. (nie2020proteomewideanalysisreveals pages 1-3): Litong Nie, Chao Wang, Nan Li, Xu Feng, Namsoo Lee, Dan Su, Mengfan Tang, Fan Yao, and Junjie Chen. Proteome-wide analysis reveals substrates of e3 ligase rnf146 targeted for degradation. Dec 2020. URL: https://doi.org/10.1074/mcp.ra120.002290, doi:10.1074/mcp.ra120.002290. This article has 27 citations and is from a domain leading peer-reviewed journal.

20. (nie2020proteomewideanalysisreveals pages 18-20): Litong Nie, Chao Wang, Nan Li, Xu Feng, Namsoo Lee, Dan Su, Mengfan Tang, Fan Yao, and Junjie Chen. Proteome-wide analysis reveals substrates of e3 ligase rnf146 targeted for degradation. Dec 2020. URL: https://doi.org/10.1074/mcp.ra120.002290, doi:10.1074/mcp.ra120.002290. This article has 27 citations and is from a domain leading peer-reviewed journal.

21. (benarrosh2012ayoungadult media 8ffa283b): A. Benarrosh, R. Garnotel, Audrey Henry, C. Arndt, P. Gillery, J. Motte, and S. Bakchine. A young adult with sarcosinemia. no benefit from long duration treatment with memantine. JIMD reports, 9:93-96, Oct 2012. URL: https://doi.org/10.1007/8904\_2012\_185, doi:10.1007/8904\_2012\_185. This article has 11 citations and is from a peer-reviewed journal.

22. (ai2019endogenousformaldehydeis pages 5-7): Li Ai, Tao Tan, Yonghe Tang, Jun Yang, Dehua Cui, Rui Wang, Aibo Wang, Xuechao Fei, Yalan Di, Xiaoming Wang, Yan Yu, Shengjie Zhao, Weishan Wang, Shangying Bai, Xu Yang, Rongqiao He, Weiying Lin, Hongbin Han, Xiang Cai, and Zhiqian Tong. Endogenous formaldehyde is a memory-related molecule in mice and humans. Communications Biology, Nov 2019. URL: https://doi.org/10.1038/s42003-019-0694-x, doi:10.1038/s42003-019-0694-x. This article has 95 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Sarcosinemia-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000024 As requested, here is a tight crop of Table 1 from page 95 of the document. This table contains the biochemical analysis results fo](Sarcosinemia-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

19 of 20 terms resolved to a current term; the rest could not be looked up either way.