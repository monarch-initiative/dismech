---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:27:13.055977'
end_time: '2026-12-14T13:36:07.164978'
duration_seconds: 534.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mast Syndrome
  mondo_id: MONDO:0009568
  category: Mendelian
  causal_genes: SPG21
  omim_id: OMIM:248900
  synonyms: SPG21; autosomal recessive spastic paraplegia type 21
provider_config:
  trajectory_id: fa7e8473-bdf7-4a66-8588-3faa3f6924cc
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: fa7e8473-bdf7-4a66-8588-3faa3f6924cc
trajectory_id: fa7e8473-bdf7-4a66-8588-3faa3f6924cc
answer_status: successful
citation_count: 66
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 15
  on_topic: 1
  off_topic: 1
  off_topic_references:
  - DOI:10.1177/15459683221147839
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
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
  path: Mast_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Mast_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000045 Table 1 summarizes the demographics and
    clinical characteristics of five patients with SPG21. As requested: - **Upper
    limb hyperref'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mast Syndrome
- **MONDO ID:** MONDO:0009568 (if available)
- **Causal gene(s):** SPG21
- **OMIM:** OMIM:248900
- **Synonyms:** SPG21; autosomal recessive spastic paraplegia type 21
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mast Syndrome** covering all of the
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

# Mast syndrome (SPG21): disease-characteristics research report

**Mast syndrome is caused by biallelic germline variants in *SPG21***, formerly called *ACP33*, which encodes maspardin. It is an autosomal-recessive, complicated hereditary spastic paraplegia (HSP): progressive leg spasticity and gait impairment occur alongside variable cognitive, cerebellar, extrapyramidal and brain-imaging abnormalities. This report concerns **MONDO:0009568 / OMIM:248900**, not mast-cell disease or an HSP caused by another gene. The evidence is principally aggregated from published patients, pedigrees and experimental systems—not an individual electronic health record. Open Targets maps this MONDO disease specifically to *SPG21*. (OpenTargets Search: Mast syndrome-SPG21, simpson2003maspardinismutated pages 1-2, amprosi2022mastsyndromeoutside pages 1-3)

**Evidence convention:** “Human” below denotes observations in affected people; “cell” and “mouse” denote experiments, not demonstrated human neuropathology. Case-series fractions describe those examined and must not be treated as population penetrance or prevalence. Original authors’ variant notation is retained where transcript-specific normalization has not been verified. (simpson2003maspardinismutated pages 1-2, amprosi2022mastsyndromeoutside pages 3-4, jacqmin2025maspardinspg21controlslysosome pages 1-2)

## 1. Disease information and identifiers

Names include **Mast syndrome**, **SPG21**, **spastic paraplegia type 21**, and **autosomal-recessive spastic paraplegia type 21**. The original Amish study called the disorder a complicated HSP “associated with dementia”; its abstract states, “Subtle childhood abnormalities may be present, but the main features develop in early adulthood.” The molecular locus is at chromosome **15q22.31**. *ACP33* is a historical **gene** alias, whereas maspardin is the **protein** name. The verified disease identifiers are MONDO:0009568 and OMIM:248900; the linked Ensembl gene identifier is **ENSG00000090487**. A Mast-syndrome-specific Orphanet number, MeSH identifier, and dedicated ICD-10/ICD-11 code were **not verified** in the retrieved primary sources; do not assign a broad HSP code as though it were disease-specific. [Simpson et al., electronically published **16 October 2003**, PMID **14564668**, https://doi.org/10.1086/379522.] (OpenTargets Search: Mast syndrome-SPG21, simpson2003maspardinismutated pages 1-2, kunselman2025thehereditaryspastic pages 1-2)

## 2. Etiology: causes, risks and protection

**Established cause:** pathogenic *SPG21* alleles on both homologues, either homozygous or compound heterozygous. The original study identified the same homozygous frameshift in **all 14 affected** Amish relatives; subsequent patients have missense, premature-stop, frameshift, multi-exon-deletion and splice-disrupting alleles. Loss or reduction of functional maspardin is the leading interpretation. The risk factors with direct support are **two inherited disease alleles**, family history, and the increased probability of homozygosity in founder/consanguineous families. A shared border-region variant in German and Austrian families suggests—but does not prove—another founder event. (simpson2003maspardinismutated pages 1-2, simpson2003maspardinismutated pages 4-7, amprosi2022mastsyndromeoutside pages 3-4, xue2021identificationofa pages 1-3, saparov2026fibroblasttranscriptomicsin pages 4-5, amprosi2022mastsyndromeoutside pages 5-6)

**Not established:** a disease-causing infectious agent, toxin, diet, smoking exposure, occupation, protective allele, modifier gene, or measured gene–environment interaction. Age affects *when* manifestations become apparent, not whether a person inherits the recessive genotype. Supportive exercise may preserve function but is **not** evidence of protection against inheriting Mast syndrome. No disease-specific epigenetic risk factor was substantiated. (simpson2003maspardinismutated pages 1-2, amprosi2022mastsyndromeoutside pages 1-3, venis2023gaitadaptabilitytrainingin pages 1-2)

## 3. Phenotypes and functioning

The following counts are from **five Austrian/German patients in three families**, not estimates for all people with SPG21. Onset ages were **10, 20, 30, 35 and 40 years**. The study’s cropped Table 1 supports the denominators below; *n.k.* means unrecorded, not negative. Suggested HPO labels are descriptive candidates requiring ontology-browser verification before importing exact accession numbers. [Amprosi et al., published **17 January 2022**, https://doi.org/10.3389/fneur.2021.799953.] (amprosi2022mastsyndromeoutside pages 3-4, amprosi2022mastsyndromeoutside media 14ef698f)

| Phenotype type; suggested HPO label | Observations and clinical course | Functional impact |
|---|---|---|
| **Motor sign:** lower-limb spasticity / spastic paraplegia; hyperreflexia | Spasticity **5/5**, hyperreflexia **5/5**, leg weakness **4/5**; generally progressive. | Gait difficulty, falls and eventual loss of unaided walking. |
| **Motor sign:** upper-limb spasticity / spastic tetraparesis | Upper-limb spasticity and hyperreflexia each **4/5**; weakness **2/5**. | Dexterity, transfers and self-care can deteriorate. |
| **Cognitive/behavioral:** cognitive impairment / progressive dementia; psychiatric abnormalities | Cognitive impairment **5/5**, psychiatric symptoms **3/5**; one patient initially presented with psychosis. | Impaired learning, communication, autonomy and social participation. |
| **Neurologic sign:** ataxia; dysarthria | Each **5/5** in this small European series. | Adds instability and communication difficulty. |
| **Movement disorder:** extrapyramidal abnormality, including chorea/dystonia | Recorded in **4/4 patients with available assessment**, one unrecorded; not obligatory in the reported Japanese phenotype. | Involuntary movement and posturing may further impede mobility and care. |
| **Sphincter symptom:** urinary/fecal incontinence | Urinary **3/4** and fecal **2/4** among patients with recorded status. | Continence care and dependence may increase. |
| **Imaging finding:** thin corpus callosum; cerebral/cerebellar atrophy | Each **4/4 with available imaging**; white-matter lesions **1/4** in this series. | Diagnostic clues, not independently validated severity biomarkers. |

All tabulated counts and consequences are from the five-person series; functional impacts are clinical interpretations of its observed wheelchair dependence, dementia and incontinence, **not** measured EQ-5D/SF-36 effects. The earlier Amish series documented mild childhood developmental/learning problems, predominant progression from early adulthood, and severe later dementia, immobility, dysphagia or akinetic mutism. A Chinese patient had mild developmental delay, later executive decline and a **thin corpus callosum with cerebral and cerebellar atrophy**; his MMSE fell from **25 to 21** on repeat assessment. Suggest additional HPO labels **developmental delay, dysphagia, white-matter abnormality, cerebellar atrophy, abnormal eye movements and peripheral neuropathy** only where actually observed; the last was reported in **one** European patient, rather than being a universal feature. (amprosi2022mastsyndromeoutside pages 3-4, amprosi2022mastsyndromeoutside media 14ef698f, simpson2003maspardinismutated pages 2-4, xue2021identificationofa pages 1-3, amprosi2022mastsyndromeoutside pages 1-3)

## 4. Genetic and molecular information

*SPG21/ACP33* encodes a **308-amino-acid** protein with an α/β-hydrolase-like fold but without the usual complete catalytic triad; **do not annotate maspardin as a demonstrated active hydrolase**. The human genetic evidence supports recessive, predominantly loss-of-function disease. Clinical pathogenicity should nevertheless be classified **per variant and transcript** under ACMG/AMP criteria, with segregation, population frequency and functional results checked against current ClinVar/ClinGen records; a case-report description is not automatically a current ClinVar “pathogenic” assertion. No reproducible disease-specific modifier genes, somatic driver, recurrent aneuploidy or pathogenic epigenetic signature were established. (simpson2003maspardinismutated pages 4-7, kunselman2025thehereditaryspastic pages 1-2, scarlato2017exomesequencingreveals pages 1-3, kunselman2025thehereditaryspastic pages 7-8)

The table collects the principal reported human alleles and distinguishes measured cellular consequences from predictions. (simpson2003maspardinismutated pages 1-2, scarlato2017exomesequencingreveals pages 1-3, amprosi2022mastsyndromeoutside pages 3-4, xue2021identificationofa pages 1-3, saparov2026fibroblasttranscriptomicsin pages 4-5)

| Variant | Source and date | Genotype and demonstrated consequence | Interpretation |
|---|---|---|---|
| **601insA** (historical nomenclature); **fs201–212X213** | Old Order Amish founder pedigree; Simpson et al., 2003 | Homozygous in all 14 affected individuals; exon-7 insertion causes a frameshift and premature termination near residue 213. Absent from 236 non-Amish control chromosomes; one carrier was found among 64 Amish-community chromosomes tested. (simpson2003maspardinismutated pages 1-2, simpson2003maspardinismutated pages 4-7) | Foundational loss-of-function allele establishing **SPG21/ACP33** as causal; historical notation is retained rather than retrospectively normalized. |
| **c.322C>G; p.Ala108Pro** | Japanese family reported by Ishiura et al., 2014; functionally examined in 2025 | Homozygous missense allele associated with a later-onset, comparatively milder phenotype. In cell experiments, p.Ala108Pro markedly reduced maspardin abundance and abolished detectable endolysosomal localization; rescue of TFEB phosphorylation showed only a nonsignificant suggestion of residual activity. (amprosi2022mastsyndromeoutside pages 5-6, jacqmin2025maspardinspg21controlslysosome pages 1-2, kunselman2025thehereditaryspastic pages 7-8) | Disease-associated missense allele with experimental evidence of protein instability and mislocalization; possible partial function remains unproven. |
| **c.118delC; p.Arg40GlufsTer27** | Italian family; Scarlato et al., 2017 | Homozygous frameshift; the mother and sister were heterozygous carriers. Predicted to truncate maspardin at approximately 40 amino acids and remove its alpha/beta-hydrolase interaction domain. (scarlato2017exomesequencingreveals pages 1-3) | Human segregation and predicted near-complete loss of function support causality; no source-specific ClinVar classification is asserted. |
| **c.487delA; reported p.Ile163Ter** | Austrian Family I; Amprosi et al., 17 January 2022 | Homozygous truncating allele producing a premature stop; reported non-Finnish European gnomAD v2.1.1 frequency **0.0000176**. (amprosi2022mastsyndromeoutside pages 1-3, amprosi2022mastsyndromeoutside pages 3-4) | Very rare truncating allele consistent with recessive loss of function; protein notation is reproduced as reported. |
| **c.118C>T; p.Arg40Ter** | Austrian and German Families II–III; Amprosi et al., 2022 | Compound heterozygous with c.153delT in two Austrian siblings and homozygous in two German siblings. The families originated near the German–Austrian border, suggesting, but not proving, a common ancestor. (amprosi2022mastsyndromeoutside pages 3-4, amprosi2022mastsyndromeoutside pages 4-5, amprosi2022mastsyndromeoutside pages 5-6) | Recurrent regional stop allele with segregation supporting autosomal-recessive causality. |
| **c.153delT; p.Val52fs** | Austrian Family II; Amprosi et al., 2022 | Compound heterozygous with c.118C>T in two affected siblings; novel frameshift absent from gnomAD v2.1.1 at publication. (amprosi2022mastsyndromeoutside pages 3-4) | Rare truncating allele consistent with loss of function; an exact downstream stop notation was not supplied in the cited excerpt. |
| **Exons 3–7 deletion; predicted p.(Ile22_Val224del)** | Chinese patient; Xue et al., 2021 | Homozygous multi-exon deletion detected by ExomeDepth after initially nondiagnostic exome analysis and confirmed by long-range primer-walking PCR and segregation; SPG21 transcript remained detectable. (xue2021identificationofa pages 1-3) | First reported large homozygous SPG21 deletion in a Chinese patient; demonstrates the need for exon-level copy-number analysis when sequence-only testing is negative. |
| **NM_016630.7:c.306+6T>A** | Fibroblast RNA-seq diagnosis; Saparov et al., 2026 | Homozygous extended splice-region variant in a 44-year-old man with dystonia, spasticity, and ataxia; patient fibroblast RNA-seq demonstrated aberrant **exon-4 skipping**. (saparov2026fibroblasttranscriptomicsin pages 4-5) | Functional transcript evidence supports pathogenic splice disruption and illustrates RNA sequencing as a diagnostic adjunct; no unsupported categorical ClinVar assertion is made. |


*Table: Human SPG21 alleles reported in Mast syndrome, with segregation, molecular consequences, and functional evidence where available. Historical or author-reported nomenclature is preserved to avoid unsupported HGVS renormalization.*

**Population-frequency caution:** In 2022, the European authors reported a gnomAD v2.1.1 non-Finnish European allele frequency of **0.0000176** for c.487delA and **0.00002637** for one Family-II variant; c.153delT was not listed. These are **allele** frequencies, not disease prevalence or individually validated carrier frequencies. A 2026 diagnostic report identified homozygous **NM_016630.7:c.306+6T>A** with fibroblast exon-4 skipping; it should not be confused with the much more common *SPG11* genotype. (amprosi2022mastsyndromeoutside pages 3-4, saparov2026fibroblasttranscriptomicsin pages 4-5)

## 5. Environmental and lifestyle information

This is an inherited disorder, **not an infection or exposure-induced syndrome**. No SPG21-specific causal exposure, pathogen, lifestyle susceptibility, protective diet or chemical–gene interaction is supported by the reviewed human reports. Physical therapy addresses manifestations rather than genetic causation. Chemical-entity annotations such as **CHEBI for GTP** belong to the *experimental RAB7A signaling mechanism*, and **CHEBI for baclofen** to treatment; neither is an established environmental cause. (simpson2003maspardinismutated pages 1-2, kunselman2025thehereditaryspastic pages 1-2, lallemantdudek2021recentadvancesin pages 5-6)

## 6. Mechanism/pathophysiology

**Ordered causal chain; evidence status is explicit:**

1. **Biallelic pathogenic *SPG21* variants lead to reduced or dysfunctional maspardin**; human segregation and experimental effects of patient variants support this initiating lesion. (simpson2003maspardinismutated pages 1-2, scarlato2017exomesequencingreveals pages 1-3, kunselman2025thehereditaryspastic pages 7-8)
2. **Loss or mislocalization of maspardin leads to disrupted RAB7A-associated endolysosomal regulation**; this is **demonstrated in cultured cells**, including experiments with disease-associated protein variants, but has not been mapped directly in patients’ corticospinal neurons. (kunselman2025thehereditaryspastic pages 1-2, kunselman2025thehereditaryspastic pages 7-8, jacqmin2025maspardinspg21controlslysosome pages 1-2)
3. **One branch:** impaired SPG21–RAB7A function **leads to reduced noncanonical mTORC1-dependent TFEB phosphorylation, which results in greater nuclear TFEB and altered expression of a subset of lysosomal genes**; demonstrated in cell knockdown/knockout studies. Canonical mTORC1 readouts—ULK1, S6K1 and 4E-BP1—were not equivalently suppressed. (kunselman2025thehereditaryspastic pages 1-2, kunselman2025thehereditaryspastic pages 11-13)
4. **A second, experimentally linked branch:** maspardin deficiency **leads to RAB7 redistribution from retromer-positive late endosomes to lysosomes; this reduces RAB7–TBC1D5 contact, results in more GTP-bound RAB7/FYCO1 recruitment, and promotes anterograde lysosome movement on microtubules**. These are cultured-cell findings; their contribution to human axon degeneration is **inferred**. (jacqmin2025maspardinspg21controlslysosome pages 1-2, jacqmin2025maspardinspg21controlslysosome pages 14-16)
5. **Altered endolysosomal signaling/transport may lead to defective development or long-term maintenance of neuronal processes**: *Spg21*-null mouse cortical neurons have abnormal axonal branching in culture, and knockout mice progressively lose hind-limb function. The specific bridge from TFEB or FYCO1 changes to dying human corticospinal axons remains **unproven**. (soderblom2010targeteddisruptionof pages 6-8, soderblom2010targeteddisruptionof pages 1-3, jacqmin2025maspardinspg21controlslysosome pages 1-2)
6. **Dysfunction of long descending motor pathways—and other brain circuits, inferred from signs and MRI—results in progressive spastic paraparesis, with cognitive, cerebellar and extrapyramidal manifestations**. The human clinical phenotype is established; a complete human tissue-level molecular chain is **not**. (simpson2003maspardinismutated pages 1-2, amprosi2022mastsyndromeoutside pages 1-3, soderblom2010targeteddisruptionof pages 6-8)

**Mechanistic detail and recent research.** Kunselman and colleagues (**2025**) showed active, GTP-bound **RAB7A** recruits SPG21 to endolysosomes in cultured cells and rat hippocampal neurons. Patient-associated **p.Ala108Pro** and a residue-201 frameshift lowered expressed protein and abolished detectable endolysosomal localization in their expression system. Their HeLa-cell RNA-seq study used **four knockdown and four control samples**; GEO **GSE304705** is a research transcriptomic dataset, not a validated clinical expression test. The authors’ abstract states, “Disease-associated SPG21 variants reduce expression of SPG21 and disrupt its endolysosomal localization in both nonneuronal cells and neurons.” [Kunselman et al., **October 2025**, https://doi.org/10.1091/mbc.e25-07-0346.] (kunselman2025thehereditaryspastic pages 1-2, kunselman2025thehereditaryspastic pages 7-8, kunselman2025thehereditaryspastic pages 11-13, kunselman2025thehereditaryspastic pages 15-16)

Independently, Jacqmin and colleagues studied **two control and two CRISPR SPG21-knockout HeLa clones**. Knockout reduced the phospho-TFEB/TFEB ratio approximately **twofold**; wild-type maspardin restored this readout, whereas the Amish c.601insA construct did not. Their paper reports the **RAB7–TBC1D5–FYCO1** positioning/motility mechanism. The article was available in **December 2025** and is assigned **Journal of Cell Biology volume 225 (2026)**; this is not a 2024 discovery. [Jacqmin et al., https://doi.org/10.1083/jcb.202501135.] (jacqmin2025maspardinspg21controlslysosome pages 1-2, jacqmin2025maspardinspg21controlslysosome pages 14-16)

**Other candidates and limits:** A 2009 immunoprecipitation/mass-spectrometry study found maspardin binds **ALDH16A1**, but explicitly did **not** establish an aldehyde-metabolism defect or its relevance to the patient phenotype. Earlier identification as an intracellular **CD4** binding protein does **not** establish immunodeficiency or autoimmunity in Mast syndrome. No SPG21-specific patient lipidomic/metabolomic signature, mitochondrial energy defect, oxidative-stress mechanism, apoptotic phenotype, Wnt/MAPK cascade, disease-specific single-cell/spatial atlas, or diagnostic epigenetic profile is established by the retrieved evidence. Suggested process annotations, **pending identifier verification**, are GO **late-endosome/lysosome organization, intracellular organelle transport, regulation of protein phosphorylation, and regulation of transcription**; a *hydrolase catalytic activity* GO annotation would be unsupported. (hanna2009interactionofthe pages 10-11, hanna2009interactionofthe pages 1-3, simpson2003maspardinismutated pages 4-7, kunselman2025thehereditaryspastic pages 11-13)

## 7. Anatomical structures and cells

**Primary system:** central nervous system, particularly long **corticospinal motor pathways**, with bilateral leg-predominant pyramidal dysfunction. Brain MRI additionally implicates the **corpus callosum, cerebral white matter/cortex and cerebellum**. Variable extrapyramidal signs suggest additional motor circuits, but imaging does not establish a specific basal-ganglia lesion in every patient. Bladder/bowel problems and muscle contractures are important downstream functional complications; a primary kidney, muscle, immune or gastrointestinal molecular disease has not been shown. One European patient had electrophysiologic sensorimotor axonal neuropathy, so peripheral nerves are **possible**, not invariably involved. (simpson2003maspardinismutated pages 1-2, amprosi2022mastsyndromeoutside pages 1-3, amprosi2022mastsyndromeoutside pages 3-4, soderblom2010targeteddisruptionof pages 6-8)

Suggested ontology labels to **verify in their source ontologies**: UBERON **brain, cerebral cortex, corpus callosum, cerebellum, spinal cord and corticospinal tract**; CL **upper motor neuron / cerebral cortical projection neuron**, with hippocampal neuron denoting an *experimental localization model*, not a proven primary patient target; GO cellular components **late endosome, lysosome, cytosol, nucleus and microtubule**. Subcellular experiments support endolysosomal SPG21/RAB7A and downstream nuclear TFEB. Clinical lower-limb signs are commonly **bilateral**; no reproducible right–left predilection has been established. (simpson2003maspardinismutated pages 1-2, kunselman2025thehereditaryspastic pages 1-2, jacqmin2025maspardinspg21controlslysosome pages 1-2, kunselman2025thehereditaryspastic pages 7-8)

## 8. Temporal development

Presentation can be **childhood or adulthood**, generally insidious and then slowly progressive; the five European onsets were **10–40 years**. The Amish investigation found subtle childhood learning/motor difficulties and more conspicuous deterioration commonly in early adulthood. There is no validated SPG21-specific staging system: a descriptive sequence is **early learning/gait difficulties → increasing spasticity with cognitive or movement abnormalities → possible wheelchair dependence, severe dementia and dysphagia/mutism**. This is a variable trajectory, not an inevitable timetable. No reliable annual progression rate, remission frequency, genotype-specific therapeutic window or established spontaneous reversal is available. [Simpson et al., 2003; Amprosi et al., 2022.] (simpson2003maspardinismutated pages 2-4, amprosi2022mastsyndromeoutside pages 3-4, scarlato2017exomesequencingreveals pages 1-3)

## 9. Inheritance and population

Inheritance is **autosomal recessive**. For two confirmed heterozygous carrier parents, standard Mendelian segregation predicts **25% affected, 50% carrier and 25% noncarrier per pregnancy**; that is a genetic probability, not a measured incidence. The Old Order Amish allele segregated with disease and was absent from **236** tested control chromosomes; **one heterozygote was detected among 64 tested Amish-community chromosomes**. The latter is a small **chromosome sample**, *not* a population carrier-rate estimate of one person in 64. Consanguinity was reported for the Chinese proband, whereas German/Austrian and Italian reports establish occurrence outside the Amish founder population. Both sexes are affected; a population sex ratio, age-specific penetrance estimate, anticipation, germline mosaicism rate, SPG21-specific prevalence/incidence and global carrier frequency are **not available** from these small, ascertainment-biased reports. General-HSP prevalence must not be copied into an SPG21 entry. (simpson2003maspardinismutated pages 4-7, xue2021identificationofa pages 1-3, amprosi2022mastsyndromeoutside pages 1-3, scarlato2017exomesequencingreveals pages 1-3)

## 10. Diagnostics

**Clinical suspicion** arises with chronic progressive bilateral pyramidal signs plus dementia/cognitive difficulties, ataxia or extrapyramidal movements, especially when MRI shows a **thin corpus callosum** and atrophy. Assess neurologic examination, gait and cognition; brain/spinal MRI helps delineate disease and exclude acquired lesions. Motor/somatosensory evoked potentials were abnormal in the five European patients; nerve-conduction studies can detect accompanying neuropathy or another diagnosis. These findings are **supportive, not pathognomonic**, and there is no validated SPG21-specific blood enzyme assay, circulating biomarker, PET pattern, EEG result or biopsy criterion. (amprosi2022mastsyndromeoutside pages 1-3, amprosi2022mastsyndromeoutside pages 3-4, xue2021identificationofa pages 1-3)

**Molecular confirmation:** sequence *SPG21* within a comprehensive **HSP/spastic-ataxia panel**, **WES** or **WGS**, interpret two plausible alleles in *trans* or homozygosity, and perform family segregation when possible. Add **exon-level copy-number analysis**: in one Chinese patient sequence-based WES was initially nondiagnostic, whereas ExomeDepth identified a homozygous **exon 3–7 deletion**, subsequently confirmed by long-range PCR. If a plausible intronic allele remains unresolved, **patient fibroblast RNA-seq** can demonstrate abnormal splicing: a 2026 study found **NM_016630.7:c.306+6T>A**, exon-4 skipping and reduced encoded protein in one 44-year-old man. RNA-seq is a specialist adjunct, **not routine screening**. Chromosomal microarray may detect sufficiently large deletions but is not a substitute for sequence/CNV-sensitive testing; routine karyotype, FISH, mitochondrial DNA tests and repeat-expansion assays do not independently confirm SPG21 disease. [Xue et al., **2021**, https://doi.org/10.1111/cns.13723; Saparov et al., **2026**, https://doi.org/10.1002/ana.78171.] (xue2021identificationofa pages 1-3, saparov2026fibroblasttranscriptomicsin pages 4-5, saparov2026fibroblasttranscriptomicsin pages 5-7)

**Differential diagnosis:** other thin-corpus-callosum complicated HSPs, particularly *SPG11* and *ZFYVE26/SPG15*, and acquired or treatable spastic-paraparesis mimics. SPG21 diagnosis requires **SPG21** molecular evidence rather than shared MRI morphology. The original Amish work found normal very-long-chain fatty acids and arylsulfatase A in the evaluated differential workup; these are **exclusion tests**, not Mast-syndrome markers. Family/cascade testing is appropriate once familial alleles are established; no population newborn screening program was verified. (simpson2003maspardinismutated pages 2-4, scarlato2017exomesequencingreveals pages 1-3, xue2021identificationofa pages 1-3)

## 11. Outcomes and prognosis

Disability can be substantial. In the five-person European series, **four recorded ages at wheelchair dependence were 41, 49, 50 and 50 years**, and two affected siblings died at **52 and 54 years**. These selected observations cannot establish life expectancy or a mortality rate. One patient’s MMSE fell **from 20 to 6/30 in six years**; in an Italian patient, cognition, speech and social functioning deteriorated while motor examination was comparatively stable over two years. The Amish series documented severe late dementia/akinetic mutism in some. No SPG21-specific survival curve, validated prognostic biomarker, disease-specific EQ-5D/SF-36 estimate or quantified recovery probability was identified. Track function prospectively rather than assigning a uniform prognosis. (amprosi2022mastsyndromeoutside pages 3-4, amprosi2022mastsyndromeoutside media 14ef698f, scarlato2017exomesequencingreveals pages 1-3, simpson2003maspardinismutated pages 2-4)

## 12. Treatment and real-world implementation

**There is no established SPG21 disease-modifying therapy.** Clinical care is individualized **symptom control**: physiotherapy and mobility/strength/balance work; occupational therapy, orthoses and walking aids; assessment for oral antispastic medicines such as **baclofen**; consideration of **focal botulinum toxin A** when appropriate; and multidisciplinary attention to cognition, speech/swallowing, continence, contractures, falls and caregiver needs. Intrathecal baclofen or orthopedic procedures require specialist assessment for refractory spasticity or fixed deformity; no SPG21-specific response or adverse-event rate is established. Suggested NCIT clinical-intervention labels, **without asserting unverified NCIT codes**, are *Physical Therapy, Occupational Therapy, Botulinum Toxin Injection, Baclofen Therapy, Intrathecal Drug Administration* and *Genetic Counseling*. The intervention is not genotype-guided beyond confirming the diagnosis; no established *SPG21* pharmacogenomic rule exists. (lallemantdudek2021recentadvancesin pages 5-6, jabbari2025botulinumtoxintreatment pages 1-2, cipriano2026hereditaryspasticparaplegia pages 3-5, amprosi2022mastsyndromeoutside pages 1-3)

**Recent HSP evidence is not SPG21 efficacy evidence.** A **2023** randomized study in **36 people with *pure* HSP** found no significant between-group benefit of five weeks’ gait-adaptability training for its primary obstacle task (**−0.33 seconds; 95% CI −1.3 to 0.6**). A **2024** observational study in **56 ambulatory HSP patients** found selected clinical/digital gait improvements after individualized botulinum toxin, strongest at one month, with response-prediction balanced accuracy of **66%**; genotype-specific SPG21 results were not established. A **2025** review identified **10** HSP botulinum studies involving **258** patients, but only **one** blinded placebo-controlled study, which did not demonstrate functional improvement. These data argue for caution when extrapolating to a cognitively affected, complicated SPG21 population. [van de Venis et al., **2023**, https://doi.org/10.1177/15459683221147839; Ibrahim et al., **2024**, https://doi.org/10.1111/ene.16367; Jabbari et al., **2025**, https://doi.org/10.3390/toxins17100503.] (venis2023gaitadaptabilitytrainingin pages 1-2, ibrahim2024mobiledigitalgait pages 1-2, jabbari2025botulinumtoxintreatment pages 1-2, cipriano2026hereditaryspasticparaplegia pages 3-5)

**Trial distinction:** ClinicalTrials.gov lists general-HSP studies **[NCT03961906](https://clinicaltrials.gov/study/NCT03961906)**, physiotherapy, **53 enrolled**; **[NCT02604186](https://clinicaltrials.gov/study/NCT02604186)**, botulinum-toxin trial, **55 enrolled**; and **[NCT05613114](https://clinicaltrials.gov/study/NCT05613114)**, dalfampridine pilot, **8 enrolled**. The retrieved records do **not** identify SPG21-specific enrollment or efficacy. No SPG21-specific gene replacement, ASO/siRNA, cell therapy, targeted TFEB drug or trial was substantiated; mechanistic pathway identification must not be mistaken for an available treatment. (NCT03961906 chunk 1, NCT02604186 chunk 1, NCT05613114 chunk 1, kunselman2025thehereditaryspastic pages 1-2)

## 13. Prevention and genetic counseling

**Primary prevention of inherited alleles by diet, vaccination or exposure avoidance is not available.** Once a familial genotype is confirmed, offer voluntary **cascade carrier testing**, reproductive genetic counseling and discussion of prenatal diagnosis or preimplantation genetic testing where appropriate. **Secondary prevention** means timely molecular diagnosis and access to function-oriented rehabilitation, not a proven intervention that stops neuronal loss. **Tertiary prevention** targets falls, immobility, painful spasticity, contractures, swallowing complications and continence problems through coordinated care. No vaccine, population-based newborn test, chemoprophylaxis or evidence-based environmental preventive measure specifically for SPG21 was identified. (simpson2003maspardinismutated pages 1-2, xue2021identificationofa pages 1-3, amprosi2022mastsyndromeoutside pages 1-3, lallemantdudek2021recentadvancesin pages 5-6)

## 14. Other species and natural disease

Humans (**NCBI Taxon 9606**) have the genetically documented natural disease. The *Spg21* orthologue is experimentally disrupted in laboratory mouse (**Mus musculus**, **Taxon 10090**), and fluorescent human SPG21/RAB7A was studied in cultured rat (**Rattus norvegicus**, **Taxon 10116**) hippocampal neurons. These are **models**, not reports of naturally occurring animal Mast syndrome. A naturally occurring companion-animal breed, VBO breed identifier, veterinary burden, zoonotic transmission or cross-species infection has not been established. Species-specific NCBI **Gene IDs** for orthologues were not verified here and should not be inferred from taxon IDs. (soderblom2010targeteddisruptionof pages 1-3, kunselman2025thehereditaryspastic pages 7-8, simpson2003maspardinismutated pages 1-2)

## 15. Model organisms, limitations and research opportunities

**Knockout mouse:** Targeted *Spg21* disruption produced mice appearing normal at birth but developing progressive hind-limb dysfunction over months; foot slips were increased by **2–6 months**. Cultured knockout cortical neurons had **more axonal branching** without altered primary axon length. Importantly, extensive examination did **not** reveal definitive adult mouse CNS/peripheral-nerve histopathology, so the mouse does **not** reproduce every human radiologic and cognitive feature. The later literature notes disagreement between studies about the *direction* of the culture-branching effect. [Soderblom et al., **2010**, https://doi.org/10.1007/s10048-010-0252-7.] (soderblom2010targeteddisruptionof pages 1-3, soderblom2010targeteddisruptionof pages 5-6, soderblom2010targeteddisruptionof pages 6-8, jacqmin2025maspardinspg21controlslysosome pages 1-2)

**Cell and functional-genomics models:** CRISPR-knockout or siRNA-depleted **HeLa cells**, cultured rat hippocampal neurons and expressed patient variants reveal protein recruitment, **RAB7A–TFEB** signaling and lysosome motility; they are useful for target validation but are not a clinical rescue experiment. Fibroblast RNA-seq/proteomics has **one documented patient diagnostic application** for splice interpretation. No disease-specific, well-validated patient iPSC corticospinal-neuron organoid, single-cell/spatial map, therapeutic knock-in mouse, zebrafish phenotype or natural veterinary model was verified by this search. The immediate translational need is to test whether the identified cellular branches actually cause injury in patient-derived **upper motor neurons** and whether correcting them improves function—not merely TFEB phosphorylation in nonneuronal cells. (kunselman2025thehereditaryspastic pages 1-2, jacqmin2025maspardinspg21controlslysosome pages 1-2, soderblom2010targeteddisruptionof pages 6-8, saparov2026fibroblasttranscriptomicsin pages 4-5, saparov2026fibroblasttranscriptomicsin pages 5-7)

**Evidence summary and quotation for database entry:** The original human abstract says, “Mast syndrome is an autosomal recessive, complicated form of hereditary spastic paraplegia with dementia”; the mouse-model abstract reports that knockout mice “developed gradually progressive hind limb dysfunction”; and the 2025 cellular abstract reports that SPG21 depletion “reduces phosphorylation of the noncanonical mTORC1 substrate TFEB.” Those quotations respectively support **human clinical association**, **animal functional recapitulation** and **cellular mechanism**, and should remain separate evidence items. [Simpson et al., PMID **14564668**, https://doi.org/10.1086/379522; Soderblom et al., https://doi.org/10.1007/s10048-010-0252-7; Kunselman et al., https://doi.org/10.1091/mbc.e25-07-0346.] (simpson2003maspardinismutated pages 1-2, soderblom2010targeteddisruptionof pages 1-3, kunselman2025thehereditaryspastic pages 1-2)

**Knowledge-base limitations:** Particularly sparse or absent are SPG21-specific epidemiological denominators, prospective natural history, formal phenotype frequencies, validated patient-reported quality-of-life measures, pathology, omics biomarkers and genotype-stratified treatment trials. Results from **2023–2024 general HSP** research are useful care context, whereas the strongest **disease-specific mechanistic** updates retrieved date to **2025–2026**. Ontology labels above are suggestions; exact HPO/GO/CL/UBERON/CHEBI/NCIT identifiers and Orphanet/ICD mappings require direct registry validation before automated deposition. (amprosi2022mastsyndromeoutside pages 1-3, venis2023gaitadaptabilitytrainingin pages 1-2, ibrahim2024mobiledigitalgait pages 1-2, kunselman2025thehereditaryspastic pages 1-2, jacqmin2025maspardinspg21controlslysosome pages 1-2)

References

1. (OpenTargets Search: Mast syndrome-SPG21): Open Targets Query (Mast syndrome-SPG21, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (simpson2003maspardinismutated pages 1-2): Michael A. Simpson, Harold Cross, Christos Proukakis, Anna Pryde, Ruth Hershberger, Arnaud Chatonnet, Michael A. Patton, and Andrew H. Crosby. Maspardin is mutated in mast syndrome, a complicated form of hereditary spastic paraplegia associated with dementia. American journal of human genetics, 73 5:1147-56, Nov 2003. URL: https://doi.org/10.1086/379522, doi:10.1086/379522. This article has 238 citations and is from a highest quality peer-reviewed journal.

3. (amprosi2022mastsyndromeoutside pages 1-3): Matthias Amprosi, Elisabetta Indelicato, Wolfgang Nachbauer, Anna Hussl, Claudia Stendel, Andreas Eigentler, Constanze Gallenmüller, Sylvia Boesch, and Thomas Klopstock. Mast syndrome outside the amish community: spg21 in europe. Frontiers in Neurology, Jan 2022. URL: https://doi.org/10.3389/fneur.2021.799953, doi:10.3389/fneur.2021.799953. This article has 6 citations and is from a peer-reviewed journal.

4. (amprosi2022mastsyndromeoutside pages 3-4): Matthias Amprosi, Elisabetta Indelicato, Wolfgang Nachbauer, Anna Hussl, Claudia Stendel, Andreas Eigentler, Constanze Gallenmüller, Sylvia Boesch, and Thomas Klopstock. Mast syndrome outside the amish community: spg21 in europe. Frontiers in Neurology, Jan 2022. URL: https://doi.org/10.3389/fneur.2021.799953, doi:10.3389/fneur.2021.799953. This article has 6 citations and is from a peer-reviewed journal.

5. (jacqmin2025maspardinspg21controlslysosome pages 1-2): Thomas Jacqmin, Florentine Gilis, Martine Albert, Jean-François Gaussin, Michel Jadot, and Marielle Boonen. Maspardin/spg21 controls lysosome motility and tfeb phosphorylation through rab7 positioning. Journal of Cell Biology, Dec 2025. URL: https://doi.org/10.1083/jcb.202501135, doi:10.1083/jcb.202501135. This article has 2 citations and is from a highest quality peer-reviewed journal.

6. (kunselman2025thehereditaryspastic pages 1-2): Jennifer M. Kunselman, Chad D. Williamson, Adriana E. Golding, Rui Jia, Mira Sohn, Ryan K. Dale, and Juan S. Bonifacino. The hereditary spastic paraplegia type 21 (spg21) protein is a rab7a effector that promotes noncanonical mtorc1-catalyzed tfeb phosphorylation and cytoplasmic retention. Molecular Biology of the Cell, Oct 2025. URL: https://doi.org/10.1091/mbc.e25-07-0346, doi:10.1091/mbc.e25-07-0346. This article has 1 citations and is from a domain leading peer-reviewed journal.

7. (simpson2003maspardinismutated pages 4-7): Michael A. Simpson, Harold Cross, Christos Proukakis, Anna Pryde, Ruth Hershberger, Arnaud Chatonnet, Michael A. Patton, and Andrew H. Crosby. Maspardin is mutated in mast syndrome, a complicated form of hereditary spastic paraplegia associated with dementia. American journal of human genetics, 73 5:1147-56, Nov 2003. URL: https://doi.org/10.1086/379522, doi:10.1086/379522. This article has 238 citations and is from a highest quality peer-reviewed journal.

8. (xue2021identificationofa pages 1-3): Yan‐Yan Xue, Xue‐Rong Huang, Hai‐Lin Dong, Zhi‐Ying Wu, and Hong‐Fu Li. Identification of a large homozygous spg21 deletion in a chinese patient with mast syndrome. CNS Neuroscience & Therapeutics, 27:1251-1253, Sep 2021. URL: https://doi.org/10.1111/cns.13723, doi:10.1111/cns.13723. This article has 2 citations and is from a peer-reviewed journal.

9. (saparov2026fibroblasttranscriptomicsin pages 4-5): Alice Saparov, Ivana Dzinovic, Theresa Brunet, Vicente A. Yépez, Florian Hölzlwimmer, Elisabetta Indelicato, Birgit Assmann, Susann Badmann, Diana Ballhausen, Steffen Berweck, Felix Brechtmann, Melanie Brugger, Kevork Derderian, Felix Distelmaier, Philip Harrer, Denisa Harvanova, Petra Havrankova, Ann‐Kathrin Jaroszynski, Miriam Kolnikova, Robert Kopajtich, Anne Koy, Magdalena Krygier, Lukas Kunc, Katarina Kusikova, Oliver Maier, Maria Mazurkiewicz‐Bełdzińska, Christian Mertes, Ava Oberlack, Timo Roser, Alexandra Sitzberger, Ugo Sorrentino, Antonia M. Stehr, Katharina Vill, Matias Wagner, Holger Prokisch, Sylvia Boesch, Jan Necpal, Robert Jech, Juliane Winkelmann, Elisabeth Graf, Julien Gagneur, Matej Skorvanek, and Michael Zech. Fibroblast transcriptomics in molecular diagnostics of a comprehensive dystonia cohort. Annals of Neurology, 99:1363-1378, Feb 2026. URL: https://doi.org/10.1002/ana.78171, doi:10.1002/ana.78171. This article has 8 citations and is from a highest quality peer-reviewed journal.

10. (amprosi2022mastsyndromeoutside pages 5-6): Matthias Amprosi, Elisabetta Indelicato, Wolfgang Nachbauer, Anna Hussl, Claudia Stendel, Andreas Eigentler, Constanze Gallenmüller, Sylvia Boesch, and Thomas Klopstock. Mast syndrome outside the amish community: spg21 in europe. Frontiers in Neurology, Jan 2022. URL: https://doi.org/10.3389/fneur.2021.799953, doi:10.3389/fneur.2021.799953. This article has 6 citations and is from a peer-reviewed journal.

11. (venis2023gaitadaptabilitytrainingin pages 1-2): Lotte van de Venis, Bart van de Warrenburg, Vivian Weerdesteyn, Alexander C. H. Geurts, and Jorik Nonnekes. Gait-adaptability training in people with hereditary spastic paraplegia: a randomized clinical trial. Neurorehabilitation and Neural Repair, 37:27-36, Jan 2023. URL: https://doi.org/10.1177/15459683221147839, doi:10.1177/15459683221147839. This article has 17 citations and is from a domain leading peer-reviewed journal.

12. (amprosi2022mastsyndromeoutside media 14ef698f): Matthias Amprosi, Elisabetta Indelicato, Wolfgang Nachbauer, Anna Hussl, Claudia Stendel, Andreas Eigentler, Constanze Gallenmüller, Sylvia Boesch, and Thomas Klopstock. Mast syndrome outside the amish community: spg21 in europe. Frontiers in Neurology, Jan 2022. URL: https://doi.org/10.3389/fneur.2021.799953, doi:10.3389/fneur.2021.799953. This article has 6 citations and is from a peer-reviewed journal.

13. (simpson2003maspardinismutated pages 2-4): Michael A. Simpson, Harold Cross, Christos Proukakis, Anna Pryde, Ruth Hershberger, Arnaud Chatonnet, Michael A. Patton, and Andrew H. Crosby. Maspardin is mutated in mast syndrome, a complicated form of hereditary spastic paraplegia associated with dementia. American journal of human genetics, 73 5:1147-56, Nov 2003. URL: https://doi.org/10.1086/379522, doi:10.1086/379522. This article has 238 citations and is from a highest quality peer-reviewed journal.

14. (scarlato2017exomesequencingreveals pages 1-3): Marina Scarlato, Andrea Citterio, Alessandra Barbieri, Claudia Godi, Elena Panzeri, and Maria Teresa Bassi. Exome sequencing reveals a novel homozygous mutation in acp33 gene in the first italian family with spg21. Journal of Neurology, 264:2021-2023, Sep 2017. URL: https://doi.org/10.1007/s00415-017-8558-0, doi:10.1007/s00415-017-8558-0. This article has 10 citations and is from a domain leading peer-reviewed journal.

15. (kunselman2025thehereditaryspastic pages 7-8): Jennifer M. Kunselman, Chad D. Williamson, Adriana E. Golding, Rui Jia, Mira Sohn, Ryan K. Dale, and Juan S. Bonifacino. The hereditary spastic paraplegia type 21 (spg21) protein is a rab7a effector that promotes noncanonical mtorc1-catalyzed tfeb phosphorylation and cytoplasmic retention. Molecular Biology of the Cell, Oct 2025. URL: https://doi.org/10.1091/mbc.e25-07-0346, doi:10.1091/mbc.e25-07-0346. This article has 1 citations and is from a domain leading peer-reviewed journal.

16. (amprosi2022mastsyndromeoutside pages 4-5): Matthias Amprosi, Elisabetta Indelicato, Wolfgang Nachbauer, Anna Hussl, Claudia Stendel, Andreas Eigentler, Constanze Gallenmüller, Sylvia Boesch, and Thomas Klopstock. Mast syndrome outside the amish community: spg21 in europe. Frontiers in Neurology, Jan 2022. URL: https://doi.org/10.3389/fneur.2021.799953, doi:10.3389/fneur.2021.799953. This article has 6 citations and is from a peer-reviewed journal.

17. (lallemantdudek2021recentadvancesin pages 5-6): Pauline Lallemant-Dudek, Frederic Darios, and Alexandra Durr. Recent advances in understanding hereditary spastic paraplegias and emerging therapies. Faculty Reviews, Mar 2021. URL: https://doi.org/10.12703/r/10-27, doi:10.12703/r/10-27. This article has 21 citations.

18. (kunselman2025thehereditaryspastic pages 11-13): Jennifer M. Kunselman, Chad D. Williamson, Adriana E. Golding, Rui Jia, Mira Sohn, Ryan K. Dale, and Juan S. Bonifacino. The hereditary spastic paraplegia type 21 (spg21) protein is a rab7a effector that promotes noncanonical mtorc1-catalyzed tfeb phosphorylation and cytoplasmic retention. Molecular Biology of the Cell, Oct 2025. URL: https://doi.org/10.1091/mbc.e25-07-0346, doi:10.1091/mbc.e25-07-0346. This article has 1 citations and is from a domain leading peer-reviewed journal.

19. (jacqmin2025maspardinspg21controlslysosome pages 14-16): Thomas Jacqmin, Florentine Gilis, Martine Albert, Jean-François Gaussin, Michel Jadot, and Marielle Boonen. Maspardin/spg21 controls lysosome motility and tfeb phosphorylation through rab7 positioning. Journal of Cell Biology, Dec 2025. URL: https://doi.org/10.1083/jcb.202501135, doi:10.1083/jcb.202501135. This article has 2 citations and is from a highest quality peer-reviewed journal.

20. (soderblom2010targeteddisruptionof pages 6-8): Cynthia Soderblom, Julia Stadler, Henri Jupille, Craig Blackstone, Oleg Shupliakov, and Michael C. Hanna. Targeted disruption of the mast syndrome gene spg21 in mice impairs hind limb function and alters axon branching in cultured cortical neurons. neurogenetics, 11:369-378, Jul 2010. URL: https://doi.org/10.1007/s10048-010-0252-7, doi:10.1007/s10048-010-0252-7. This article has 37 citations and is from a peer-reviewed journal.

21. (soderblom2010targeteddisruptionof pages 1-3): Cynthia Soderblom, Julia Stadler, Henri Jupille, Craig Blackstone, Oleg Shupliakov, and Michael C. Hanna. Targeted disruption of the mast syndrome gene spg21 in mice impairs hind limb function and alters axon branching in cultured cortical neurons. neurogenetics, 11:369-378, Jul 2010. URL: https://doi.org/10.1007/s10048-010-0252-7, doi:10.1007/s10048-010-0252-7. This article has 37 citations and is from a peer-reviewed journal.

22. (kunselman2025thehereditaryspastic pages 15-16): Jennifer M. Kunselman, Chad D. Williamson, Adriana E. Golding, Rui Jia, Mira Sohn, Ryan K. Dale, and Juan S. Bonifacino. The hereditary spastic paraplegia type 21 (spg21) protein is a rab7a effector that promotes noncanonical mtorc1-catalyzed tfeb phosphorylation and cytoplasmic retention. Molecular Biology of the Cell, Oct 2025. URL: https://doi.org/10.1091/mbc.e25-07-0346, doi:10.1091/mbc.e25-07-0346. This article has 1 citations and is from a domain leading peer-reviewed journal.

23. (hanna2009interactionofthe pages 10-11): Michael C. Hanna and Craig Blackstone. Interaction of the spg21 protein acp33/maspardin with the aldehyde dehydrogenase aldh16a1. neurogenetics, 10:217-228, Jan 2009. URL: https://doi.org/10.1007/s10048-009-0172-6, doi:10.1007/s10048-009-0172-6. This article has 62 citations and is from a peer-reviewed journal.

24. (hanna2009interactionofthe pages 1-3): Michael C. Hanna and Craig Blackstone. Interaction of the spg21 protein acp33/maspardin with the aldehyde dehydrogenase aldh16a1. neurogenetics, 10:217-228, Jan 2009. URL: https://doi.org/10.1007/s10048-009-0172-6, doi:10.1007/s10048-009-0172-6. This article has 62 citations and is from a peer-reviewed journal.

25. (saparov2026fibroblasttranscriptomicsin pages 5-7): Alice Saparov, Ivana Dzinovic, Theresa Brunet, Vicente A. Yépez, Florian Hölzlwimmer, Elisabetta Indelicato, Birgit Assmann, Susann Badmann, Diana Ballhausen, Steffen Berweck, Felix Brechtmann, Melanie Brugger, Kevork Derderian, Felix Distelmaier, Philip Harrer, Denisa Harvanova, Petra Havrankova, Ann‐Kathrin Jaroszynski, Miriam Kolnikova, Robert Kopajtich, Anne Koy, Magdalena Krygier, Lukas Kunc, Katarina Kusikova, Oliver Maier, Maria Mazurkiewicz‐Bełdzińska, Christian Mertes, Ava Oberlack, Timo Roser, Alexandra Sitzberger, Ugo Sorrentino, Antonia M. Stehr, Katharina Vill, Matias Wagner, Holger Prokisch, Sylvia Boesch, Jan Necpal, Robert Jech, Juliane Winkelmann, Elisabeth Graf, Julien Gagneur, Matej Skorvanek, and Michael Zech. Fibroblast transcriptomics in molecular diagnostics of a comprehensive dystonia cohort. Annals of Neurology, 99:1363-1378, Feb 2026. URL: https://doi.org/10.1002/ana.78171, doi:10.1002/ana.78171. This article has 8 citations and is from a highest quality peer-reviewed journal.

26. (jabbari2025botulinumtoxintreatment pages 1-2): Bahman Jabbari, Samira Comtesse, and Fattaneh Tavassoli. Botulinum toxin treatment in hereditary spastic paraplegia—a comprehensive review and update. Toxins, 17:503, Oct 2025. URL: https://doi.org/10.3390/toxins17100503, doi:10.3390/toxins17100503. This article has 3 citations.

27. (cipriano2026hereditaryspasticparaplegia pages 3-5): Lorenzo Cipriano, Corrado Angelini, and Filippo Maria Santorelli. Hereditary spastic paraplegia: from decades of therapy to future innovations. Therapeutic Advances in Neurological Disorders, Jan 2026. URL: https://doi.org/10.1177/17562864251406589, doi:10.1177/17562864251406589. This article has 11 citations and is from a peer-reviewed journal.

28. (ibrahim2024mobiledigitalgait pages 1-2): Alzhraa A. Ibrahim, Malte Ollenschläger, Stephan Klebe, Rebecca Schüle, Nicole Jeschonneck, Melanie Kellner, Evelyn Loris, Teresa Greinwalder, Bjoern M. Eskofier, Jürgen Winkler, Heiko Gaßner, and Martin Regensburger. Mobile digital gait analysis captures effects of botulinum toxin in hereditary spastic paraplegia. European Journal of Neurology, Jun 2024. URL: https://doi.org/10.1111/ene.16367, doi:10.1111/ene.16367. This article has 16 citations and is from a domain leading peer-reviewed journal.

29. (NCT03961906 chunk 1): Prof. Dr. Ludger Schöls. Physiotherapy in Hereditary Spastic Paraplegia. University Hospital Tuebingen. 2015. ClinicalTrials.gov Identifier: NCT03961906

30. (NCT02604186 chunk 1): Marcondes Cavalcante França Júnior. Effects of Botulinum Toxin Injections in Patients With Hereditary Spastic Paraplegia. University of Campinas, Brazil. 2016. ClinicalTrials.gov Identifier: NCT02604186

31. (NCT05613114 chunk 1): Ferda Selcuk. Effect of Dalfampridine in Patients With Hereditary Spastic Paraplegia. European University of Lefke. 2020. ClinicalTrials.gov Identifier: NCT05613114

32. (soderblom2010targeteddisruptionof pages 5-6): Cynthia Soderblom, Julia Stadler, Henri Jupille, Craig Blackstone, Oleg Shupliakov, and Michael C. Hanna. Targeted disruption of the mast syndrome gene spg21 in mice impairs hind limb function and alters axon branching in cultured cortical neurons. neurogenetics, 11:369-378, Jul 2010. URL: https://doi.org/10.1007/s10048-010-0252-7, doi:10.1007/s10048-010-0252-7. This article has 37 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Mast_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000045 Table 1 summarizes the demographics and clinical characteristics of five patients with SPG21. As requested: - **Upper limb hyperref](Mast_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 15 |
| On topic | 1 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1177/15459683221147839` (6 mentions) - Gait-Adaptability Training in People With Hereditary Spastic Paraplegia: A Randomized Clinical Trial
  - shared terms: clinical

Weighed against this report's own most characteristic terms: `spg21`, `patient`, `amish`, `established`, `gene`, `syndrome`, `disease`, `mast`, `spg21-specific`, `molecular`, `clinical`, `european`, `motor`, `human`, `cell`, `maspardin`, `identified`, `validated`, `dementia`, `genetic`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

1 of 2 terms resolved to a current term; the rest could not be looked up either way.