---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:48:36.993752'
end_time: '2026-12-14T17:59:53.190184'
duration_seconds: 676.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypospadias
  mondo_id: MONDO:0005345
  category: Complex
  causal_genes: AR, MAMLD1
  omim_id: not recorded
  synonyms: hypospadias (disease)
provider_config:
  trajectory_id: 29195d36-b549-45cd-b3b5-decf02ebcd2b
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 29195d36-b549-45cd-b3b5-decf02ebcd2b
trajectory_id: 29195d36-b549-45cd-b3b5-decf02ebcd2b
answer_status: successful
citation_count: 93
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 36
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Hypospadias-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Hypospadias-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000024 The requested visual content is panel
    H of Figure 3, which displays the PANTHER enriched signaling pathways for androgen
    receptor/p'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypospadias
- **MONDO ID:** MONDO:0005345 (if available)
- **Causal gene(s):** AR, MAMLD1
- **OMIM:** not recorded
- **Synonyms:** hypospadias (disease)
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypospadias** covering all of the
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

# Hypospadias (MONDO:0005345): disease-characteristics research report

**Scope and evidence standard.** Hypospadias is a congenital malformation in which the urethral opening is displaced onto the ventral penis, sometimes as far proximally as the scrotum or perineum. **AR** and **MAMLD1** are the genes specified for this entry: pathogenic *AR* variants can cause an androgen-insensitivity phenotype that includes hypospadias, whereas the sufficiency of many reported *MAMLD1* variants is disputed. Neither gene explains most isolated hypospadias, which is generally a complex developmental phenotype. This report distinguishes observations in affected people, selected 46,XY differences-of-sex-development (DSD) cohorts, experimental models, and hypotheses; a DSD-cohort estimate must not be applied to all people with hypospadias. (bever2024genomewidemethylationanalysis pages 1-2, camats2015humanmamld1gene pages 1-2, chen2024applicationandinsights pages 1-2)

**Source conventions.** Citations in parentheses link to retrieved evidence. DOI links identify the publications and give accessible routes to bibliographic records, including PMIDs where indexed; **PMIDs not verified in the retrieved material are not invented**. Quotation marks below indicate short verbatim extracts from retrieved abstracts or article text. Proposed ontology labels are *annotation suggestions*, not assertions that every code or cross-map was independently verified.

## 1. Disease information and identifiers

The principal anatomical finding is a urethral meatus proximal to its usual position at the glans tip. Classification by meatal position distinguishes distal/glanular or coronal, midshaft, and proximal/penoscrotal, scrotal or perineal forms; curvature and ventral-tissue quality add clinically important severity information. Approximately 70% are described as distal in clinical literature, but proportions depend on ascertainment and definitions. Synonyms include **hypospadias**, **hypospadias (disease)** and, when explicitly qualified, *penile*, *penoscrotal* or *perineal hypospadias*. Do not equate these site-specific subtypes with separate proven single-gene diseases. (bever2024genomewidemethylationanalysis pages 1-2, scougall2023predictorsofsurgical pages 1-2, priyadarshini2024geneticdiagnosisin pages 2-4)

**Knowledge-base identifiers:** supplied **MONDO:0005345**; **ICD-10 Q54** is the hypospadias code family, with site-specific subdivisions requiring coding-system verification. A primary paper cites **OMIM 300758**, but this is encountered in *MAMLD1*-associated disease discussions: the supplied entry states “OMIM not recorded,” so **do not automatically assign 300758 as the OMIM identity of the broad MONDO disease**. A definitive Orphanet identifier, ICD-11 identifier, MeSH identifier, HGNC numeric IDs, and cross-ontology mappings were **not independently established** from the retrieved sources; leave these fields unfilled pending direct ontology/database lookup rather than guessing. Evidence here comes from aggregate registries, research cohorts, case reports and reviews—not an individual patient’s EHR supplied by the user. (iannuzzi2020clinicalcytogeneticand pages 1-2, bever2024genomewidemethylationanalysis pages 1-2, chen2024applicationandinsights pages 1-2)

## 2. Etiology, risks, protective factors and gene–environment relationships

**Established framework.** Normal male external-genital development requires gonadal androgen production, conversion of testosterone to dihydrotestosterone by SRD5A2, functional AR signaling, and coordinated urethral-epithelial and surrounding mesenchymal morphogenesis. Variants affecting these processes can cause hypospadias, particularly within proximal/DSD-associated presentations. Common susceptibility alleles and placental or environmental factors may also contribute; an isolated case usually has no identifiable single cause. No infectious agent is established as a cause. (ko2026unravelingtheandrogen pages 1-2, haller2024streamlinedidentificationof pages 1-2, idris2025genomictechnologiesand pages 2-4)

**Genetic susceptibility versus causation.** In a landmark human GWAS, the *DGKK* rs1934179 risk allele was associated with isolated anterior/middle hypospadias, OR **2.46** (95% CI **1.88–3.21**), and rs7063116 with OR **2.25** (1.72–2.96). Lower *DGKK* expression in risk-allele prepuce supports, but does not prove, a regulatory mechanism. A separate GWAS identified 18 genome-wide-significant regions including developmental-gene regions near *HOXA4*, *IRX5/IRX6* and *EYA1*; common loci are **not** individually diagnostic pathogenic variants. In 322 Han Chinese cases and 1,008 controls, five *DGKK* SNPs showed overall ORs **1.64–1.76**, with stronger evidence in mild/moderate than severe cases. (zanden2011commonvariantsin pages 1-6, geller2014genomewideassociationanalyses pages 1-2, xie2018associationbetweendiacylglycerol pages 1-2)

**Gestational and environmental associations.** A 2024 meta-analysis encompassing 48 observational studies, 46 meta-analyzed, reported an adjusted OR of **1.26** (95% CI **1.18–1.35**) for maternal endocrine-disrupting-chemical exposure and offspring hypospadias; pesticide, phthalate, alkylphenol and heavy-metal subgroups showed associations, whereas PCB exposure did not show a significant hypospadias association in that analysis. These are pooled *associations*, not estimates of risk from any particular chemical or proof of fetal antiandrogen action in humans. In a Japanese cohort comprising 103,060 pregnancies, maternal **own** birth weight below 2,500 g was associated with hypospadias in male offspring, adjusted OR **1.804** (1.130–2.881); this should not be confused with the infant’s birth weight. Restricted fetal growth and placental dysfunction are also implicated, but causal direction and confounding remain difficult to resolve. (albadawi2024theassociationbetween pages 1-2, hamada2024associationbetweenmaternal pages 1-2, bever2024genomewidemethylationanalysis pages 1-2, sharpe2024endocrinedisruptionand pages 1-3)

**Expert disagreement and protection.** Sharpe’s 2024 assessment emphasizes that epidemiologic associations are equivocal for many endocrine disruptors, that some epidemiologically relevant phthalate exposures are far below rodent androgen-suppression doses, and that experiments with human fetal testis have not reproduced the rat testosterone effect at high exposures. Diet and placental health may confound exposure associations. A 2023 bias analysis found that an apparently *protective* maternal-smoking association could arise if exposed hypospadias cases were at least **1.2-fold less likely to participate** than exposed controls; smoking must **not** be labeled protective. No reproducibly validated protective *AR*/*MAMLD1* allele or hypospadias-specific preventive supplement was found. Reducing avoidable hazardous occupational/chemical exposure and optimizing pregnancy health are prudent, but neither constitutes a proven hypospadias-prevention intervention. Specific *AR*/*MAMLD1* × chemical interaction effect sizes and validated modifier alleles remain unavailable. (sharpe2024endocrinedisruptionand pages 1-3, petersen2023biasanalysesto pages 1-3, albadawi2024theassociationbetween pages 1-2)

## 3. Phenotypes and quality of life

All anatomical features have **congenital onset**; the malformation is structurally stable unless reconstructed, although urinary and sexual consequences become more apparent with growth. Frequencies below refer only to the specified cohorts and must not be extrapolated to all affected births. Suggested HPO labels should be checked against the current HPO release before attaching term identifiers. (bever2024genomewidemethylationanalysis pages 1-2, tack2021adolescentandyoung pages 1-2)

- **Ventral ectopic urethral meatus:** defining physical sign, approximately **100% by case definition**; distal through perineal position determines anatomical severity. Suggested HPO: *Hypospadias*; refine to site-specific hypospadias terms where verified. Distal position can have little functional impact; proximal position can affect urinary direction and reconstruction difficulty. (scougall2023predictorsofsurgical pages 1-2, long2017intermediate‐termfollowupof pages 1-5)
- **Ventral penile curvature/chordee:** variable congenital sign, more consequential with proximal disease; may interfere with future erections and is specifically assessed during surgical planning. Suggested HPO: *Penile chordee*. An all-hypospadias prevalence was not established. (bever2024genomewidemethylationanalysis pages 1-2, tack2021adolescentandyoung pages 1-2, long2017intermediate‐termfollowupof pages 1-5)
- **Dorsal hooded or deficient ventral prepuce; underdeveloped ventral tissues/small glans:** variable physical signs, relevant to skin availability and repair; suggested HPO labels: *Abnormality of the prepuce* and *Abnormal morphology of the glans penis*, subject to code verification. (tsachouridis2026futureperspectivesin pages 13-22, scougall2023predictorsofsurgical pages 1-2)
- **Micropenis, bifid scrotum and undescended testes:** associated findings, especially in severe 46,XY DSD, **not universal consequences** of isolated hypospadias. Suggested HPO labels: *Micropenis*, *Bifid scrotum*, *Cryptorchidism*. In a highly selected international DSD registry, **every** included boy had at least one other genital finding and **38%** had an extragenital malformation; these figures explicitly **do not represent** population-wide phenotype frequencies. (scougall2023predictorsofsurgical pages 1-1, priyadarshini2024geneticdiagnosisin pages 2-4)
- **Abnormal urinary stream, spraying or obstruction; later sexual/ejaculatory concerns:** functional manifestations, variable and most consequential with proximal disease or complications. Suggested HPO concepts: *Abnormal urinary stream*, *Urethral stricture*, *Ejaculatory dysfunction*, where ontology codes are verified. No robust age-specific frequency for untreated patients was retrieved. In 193 adolescents/young adults previously repaired, **22.1%** had suboptimal voiding and **52.9%** at least one disturbed urinary or suboptimal sexual-functional result; these are *post-treatment follow-up* outcomes, not congenital phenotype prevalences. Effects on body image, sexual well-being and family anxiety warrant patient-reported assessment. (tack2021adolescentandyoung pages 1-2, bhatia2024advancementsinhypospadias pages 1-2, lammers2024whatshouldbe pages 1-3)

## 4. Genetic and molecular characterization

**AR:** An X-linked gene encoding the ligand-activated androgen-receptor transcription factor. A hemizygous germline pathogenic variant can reduce androgen responsiveness, produce partial androgen insensitivity and include hypospadias with variable additional undervirilization. Variants require case-specific ACMG/AMP interpretation, segregation and, when available, validated functional tests: **neither an *AR* variant of uncertain significance nor a measured decrease in AR expression alone proves causation**. The 2024 cohort of 402 patients with diverse 46,XY DSD found *AR* among frequently implicated genes, but its **11.2% (45/402)** overall diagnostic yield is **not a hypospadias-specific or *AR*-specific rate**. A 2023 human/in-vitro study identified functional *DAAM2* variants in androgen insensitivity and demonstrated DHT-responsive nuclear DAAM2–AR transcriptional assemblies, illustrating a possible AR-pathway modifier rather than establishing *DAAM2* as a routine hypospadias diagnosis. (chen2024applicationandinsights pages 1-2, idris2025genomictechnologiesand pages 2-4, ko2026unravelingtheandrogen pages 1-2)

**MAMLD1**, formerly **CXorf6:** An X-linked candidate regulator associated particularly with 46,XY hypospadias/DSD. In 10 variant-carriers studied clinically, **8 had hypospadias**. Reported nonsense variants include protein descriptions **p.Arg356Ter, p.Gln152Ter, p.Gln124Ter**; a separately studied truncation **p.Leu210Ter** showed loss of function across assays. These are reports of variants in selected patients, **not a curated list of ClinVar pathogenic classifications**; transcript-specific cDNA coordinates and population allele frequencies were not reliably verified here. In a functional study of 108 people with 46,XY DSD, most of nine studied *MAMLD1* variants behaved like wild type in vitro, and male *Mamld1*-knockout mice were reported to have normal genitalia. Follow-up exome research found additional candidate variants in carriers, supporting oligogenic possibilities without proving them. Thus, a rare hemizygous *MAMLD1* missense result should ordinarily remain **uncertain until variant-specific evidence supports pathogenicity**. Human inheritance can appear X-linked in causal cases, with variable expressivity; genotype-specific penetrance and carrier frequencies have not been established for the broad MONDO entity. (li2020clinicalandmolecular pages 1-2, camats2015humanmamld1gene pages 1-2, miyado2021mamld1anddifferencesdisorders pages 4-5)

**Other genes and structural findings:** *SRD5A2, NR5A1, WT1, MAP3K1* and other DSD genes enter the differential in selected proximal or syndromic cases; rare CNVs can be relevant and motivate chromosomal microarray when indicated. Reported common *DGKK* alleles are susceptibility markers, not Mendelian pathogenic mutations. A 2024 blood-DNA methylation pilot in **16** 46,XY boys with unexplained proximal hypospadias and **12** matched controls found seven differential methylation regions—five at *LINC00665*—and *MAP3K1* hypermethylation in three boys, **but no recognizable shared episignature**. For this broad phenotype, somatic mutation, founder effect, anticipation and a standard carrier frequency are not established. Germline origin is expected for inherited or de novo causal sequence variants; candidate epigenetic associations should not be reclassified as heritable causal variants. (bever2024genomewidemethylationanalysis pages 1-2, geller2014genomewideassociationanalyses pages 1-2, bever2024genomewidemethylationanalysis pages 2-4)

## 5. Environmental and lifestyle information

The relevant exposure period is **prenatal**, not the affected child’s adult lifestyle. Chemical classes under investigation include phthalates, pesticides and other hormonally active exposures; low fetal growth, placental compromise and some maternal factors are also implicated. Causal inference for any single exposure is limited by mixtures, timing, diet, ascertainment and residual confounding. Smoking must not be listed as protective on the basis of a potentially selection-biased association. **Infectious organisms, contagious transmission, postnatal exercise, and a specific hypospadias-causing radiation exposure are not established** by the reviewed evidence. Example chemical ontology targets, if database-verified, are **CHEBI:17347 testosterone**, **CHEBI:16330 dihydrotestosterone** and named exposure agents such as di(2-ethylhexyl) phthalate; do not attach an unverified CHEBI code for the latter. (albadawi2024theassociationbetween pages 1-2, sharpe2024endocrinedisruptionand pages 1-3, petersen2023biasanalysesto pages 1-3)

## 6. Mechanism/pathophysiology: ordered causal chain

1. **Initiation:** A pathogenic germline **AR** lesion **leads to** impaired androgen-receptor signaling; alternatively, impaired fetal androgen production/conversion **leads to** reduced ligand available to AR. For **MAMLD1** variants, an analogous effect on fetal Leydig-cell transcription/steroidogenesis is **proposed, not established for most variants**. (ko2026unravelingtheandrogen pages 1-2, camats2015humanmamld1gene pages 1-2, chen2024applicationandinsights pages 1-2)
2. **Prenatal environmental branch:** Exposure and/or placental impairment **may lead to** altered fetal growth or hormone-dependent development; direct human fetal-testis androgen suppression by typical phthalate exposure is **not demonstrated consistently**, whereas hormone and oxidative-stress effects are reported in rodents. This branch must remain **inferred for an individual human case**. (sharpe2024endocrinedisruptionand pages 1-3, zhang2024thepotentialmechanisms pages 1-2)
3. **Nuclear-regulatory branch:** DHT–AR activity **leads to** transcriptional programs in developing genital tissues; mouse AR/p300 chromatin mapping implicates WNT-related genes. Mouse *Sall1* loss **leads to** increased *Bmp4* expression, reduced *Wnt5a* and reduced genital-mesenchymal proliferation; applying this precise sequence to a person with an *AR* variant is **inferred**, not demonstrated. (haller2024streamlinedidentificationof pages 1-2, haller2024streamlinedidentificationof pages 7-8, haller2024streamlinedidentificationof pages 5-6, haller2024streamlinedidentificationof media 12180bda)
4. **Tissue-interaction branch:** In mouse embryos, inguinal **Nr5a1-lineage mesenchymal cells migrate** into the genital tubercle; EGF-dependent migration and interaction with periurethral mesenchyme **lead to** appropriate cell differentiation and urethral closure. Experimental ablation of this lineage **results in** severe mouse hypospadias; whether the identical migratory cell population causes human disease is **unknown**. (amato2024anextragenitalcell pages 1-2, amato2024anextragenitalcell pages 5-6)
5. **Shared downstream event:** Disrupted epithelial–mesenchymal growth, signaling, tissue positioning and urethral-fold/canal closure **result in** deficient ventral urethral and penile development, **which leads to** a proximally located ventral meatus; curvature, deficient prepuce and altered urinary flow may accompany it. (scougall2023predictorsofsurgical pages 1-2, amato2024anextragenitalcell pages 1-2, haller2024streamlinedidentificationof pages 7-8)

**Detail and evidence boundaries.** The cropped pathway panel from the 2024 AR/p300 mouse study shows enriched WNT signaling among transcription-factor hits; its enrichment is evidence about a *screen*, not proof that every screened factor causes human hypospadias. The same study reported β-catenin-deletion sensitivity in **66% of 148** tested transcription-factor hits. In the distinct 2024 mouse single-cell study, Nr5a1-lineage cells and periurethral mesenchyme had **211 predicted ligand–receptor pairs at embryonic day 14.5**, an interaction-screen output rather than 211 validated causal interactions. Rodent phthalate research reviews implicate sex-steroid signaling, epithelial–mesenchymal transition, autophagy, apoptosis, angiogenesis and reactive oxygen species, but these are not all demonstrated causes in humans. Human surgical preputial RNA research reported **152** differential-expression genes in **18** cases versus **9** controls; miR-494, miR-145, miR-6756-5p, miR-182, miR-200c, miR-210 and miR-1199-5p are *research candidates*, not validated diagnostics. There is no established disease-defining metabolic profile, lipidomic pattern, proteomic biomarker, primary immune disorder, or stereotyped inflammatory tissue-damage cascade. (haller2024streamlinedidentificationof media 12180bda, haller2024streamlinedidentificationof pages 5-6, amato2024anextragenitalcell pages 5-6, zhang2024thepotentialmechanisms pages 1-2, bangalore2024understandingtheendocrine pages 1-2, amoushahi2024micrornasandhypospadias pages 1-2)

**Ontology suggestions:** GO biological processes *androgen receptor signaling pathway*, *male genitalia development*, *urethra development*, *canonical Wnt signaling pathway*, *epithelial cell proliferation*, *mesenchymal cell migration* and *epithelial–mesenchymal signaling*; cell concepts CL *Leydig cell*, *Sertoli cell*, *urothelial/urethral epithelial cell* and *fibroblast/mesenchymal cell*. Their exact GO/CL IDs and the anatomical fidelity of each proposed CL term require ontology verification. At subcellular level, AR acts in cytoplasm/nucleus and steroidogenic machinery is associated with mitochondrial/endoplasmic-reticulum compartments; suggested GO cellular components *nucleus*, *cytoplasm*, *mitochondrion* and *endoplasmic reticulum* should be attached to specific proteins/processes, **not** to a generalized claim of organelle injury in hypospadias. (ko2026unravelingtheandrogen pages 1-2, amato2024anextragenitalcell pages 1-2, haller2024streamlinedidentificationof pages 1-2)

## 7. Anatomical structures affected

The primary site is the **ventral penis and penile urethra**, including urethral epithelium/plate, periurethral connective-tissue mesenchyme, glans, foreskin/prepuce, and potentially the corpus spongiosum; the penoscrotal junction, scrotum or perineum may contain the meatus in severe forms. Secondary associated findings can involve testes/gonads, particularly with DSD, but cryptorchidism or systemic anomalies should not be assumed in an isolated distal case. The embryonic Nr5a1-lineage result specifically concerns **mouse inguinal and periurethral mesenchyme**. Suggested UBERON labels: *penis*, *urethra*, *glans penis*, *prepuce*, *scrotum*, *perineum*, *testis* and *placenta* for maternal–fetal risk research; confirm numeric identifiers before database insertion. The defect is typically **ventral/midline**, not a condition with a meaningful left/right lateralization code. (tsachouridis2026futureperspectivesin pages 13-22, scougall2023predictorsofsurgical pages 1-2, amato2024anextragenitalcell pages 1-2)

## 8. Temporal development

The initiating disturbance occurs during **fetal genital morphogenesis**, and the anatomical anomaly is present **at birth**, rather than being acquired in childhood or adulthood. One review places the early androgen-sensitive masculinization window at approximately **8–14 gestational weeks**; specific epithelial closure and genital growth extend beyond a single instant, and animal developmental days are not human gestational-week equivalents. Untreated anatomy does **not** follow relapsing, progressive or spontaneous-remission stages, but effects on voiding, erections, sexual confidence and fertility may become apparent at puberty or adulthood. Surgery changes anatomy; subsequent fistula, stenosis or recurrent curvature may become apparent late. Accordingly, a gestational susceptibility window and infant operative planning window (**commonly 6–18 months**, individualized) are separate concepts. (ciarloni2025geneticepigeneticand pages 4-5, tack2021adolescentandyoung pages 1-2, moloneyUnknownyearevaluationofrecords pages 13-15, lammers2024whatshouldbe pages 1-3)

## 9. Inheritance and population epidemiology

Population frequency varies substantially with surveillance and whether the denominator is **male births** or **all births**. In a 2024 population-based Chinese surveillance analysis of **5,091,580** births monitored during 2007–2021, prevalence was **8.3 per 10,000 male births** (95% CI **8.0–8.7**) and **4.5 per 10,000 total births**; the study reported an upward hypospadias trend. Other clinical summaries estimate approximately **1 in 200–300 boys**, but these are not directly comparable surveillance systems. Congenital *birth prevalence* is the meaningful population measure: a universal new-case-per-100,000-per-year **incidence** or a point prevalence in the general adult population cannot be inferred from these birth data. Disease primarily concerns people with male-typical external genital development; rare female urethral anomalies called female hypospadias exist but should not automatically be merged with this usual penile phenotype. Geographic and maternal-age differences can reflect ascertainment as well as biology. (li2024temporaltrendsin pages 4-5, li2024temporaltrendsin pages 3-4, long2017intermediate‐termfollowupof pages 1-5)

For the **broad condition**, the best descriptor is **multifactorial/polygenic with a minority of monogenic or chromosomal/DSD-associated cases**. Clearly pathogenic *AR*-associated presentations can segregate in an X-linked pattern; reported *MAMLD1* presentations may be X-linked but many variant interpretations remain uncertain. Family history has been reported in roughly **one in ten cases** in a reviewed clinical source, not a genotype-specific recurrence risk. Penetrance, anticipation, germline mosaicism, a founder mutation, consanguinity-attributable proportion, population carrier rate and geographic distribution of *AR*/*MAMLD1* pathogenic variants **cannot be assigned a single valid value for MONDO:0005345**. (bever2024genomewidemethylationanalysis pages 1-2, camats2015humanmamld1gene pages 1-2, zanden2011commonvariantsin pages 1-6)

The following table consolidates major quantitative findings and keeps distinct source populations separate.

| Domain/year | Study and population | Exact result | Interpretation / limitation |
|---|---|---|---|
| Epidemiology, 2024 | China National Population-based Birth Defects Surveillance System; 5,091,580 perinatal infants, 2007–2021. [DOI](https://doi.org/10.1007/s12519-024-00844-9) | Hypospadias prevalence was **8.3 per 10,000 male infants** (95% CI 8.0–8.7); overall prevalence was 4.5 per 10,000 births. | Population surveillance estimate, not annual incidence. Rates depend on case ascertainment, diagnostic criteria, and inclusion of perinatal births. (li2024temporaltrendsin pages 4-5, li2024temporaltrendsin pages 3-4) |
| Environment, 2024 | Systematic review of 48 observational studies; 46 entered meta-analysis. [DOI](https://doi.org/10.3390/metabo14090477) | Maternal endocrine-disrupting chemical exposure was associated with hypospadias: **adjusted OR 1.26** (95% CI 1.18–1.35). | Association, not proof of causation; residual confounding and exposure misclassification remain possible. Pesticide and phthalate subgroups were significant. (albadawi2024theassociationbetween pages 1-2, albadawi2024theassociationbetween pages 4-5) |
| Genomic diagnosis, 2024 | Targeted NGS in **402 patients with 46,XY DSD** using 142- or 271-gene panels. [DOI](https://doi.org/10.1186/s13293-024-00648-6) | Molecular diagnostic rate **11.2% (45/402)**; another 15.4% had VUS; trio/duo yield was 13.4% versus 8.6% in singletons. | **Not a hypospadias-specific cohort or yield.** Frequently implicated genes included *SRD5A2*, *AR*, *FGFR1*, *LHCGR*, *NR5A1*, and *CHD7*. (chen2024applicationandinsights pages 1-2) |
| Epigenetics, 2024 | MeD-seq of leukocytes from **16 boys with unexplained proximal hypospadias** and 12 matched controls. [DOI](https://doi.org/10.1080/15592294.2024.2392048) | Seven DMRs were detected; five mapped to *LINC00665*, and three patients had *MAP3K1* hypermethylation, but **no recognizable recurrent epigenetic signature** emerged. | Small pilot using blood rather than developing penile tissue; findings did not establish a disease-level episignature. (bever2024genomewidemethylationanalysis pages 1-2) |
| Transcriptomics, 2024 | Preputial tissue from **18 children with mid/proximal hypospadias** versus 9 phimosis controls. [DOI](https://doi.org/10.1055/s-0044-1787670) | **152 differentially expressed genes:** 93 upregulated and 59 downregulated; implicated proliferation, differentiation, angiogenesis, immune and inflammatory pathways, and lncRNAs. | Exploratory surgical-tissue study; expression differences are not validated diagnostic biomarkers and may reflect age, tissue composition, or disease severity. (bangalore2024understandingtheendocrine pages 1-2) |
| Surgical outcomes, 2023 | International I-DSD Registry: usable data for **160/551 eligible boys** with hypospadias and additional genital anomalies. [DOI](https://doi.org/10.1136/wjps-2023-000599) | Postsurgical complications occurred in **102/160 (64%)**; 38% also had extragenital malformations and 26% had identified gene variants. | Highly selected, predominantly proximal/DSD-associated cohort with only 29% data availability; 64% must not be generalized to all hypospadias. (scougall2023predictorsofsurgical pages 1-1) |
| Surgery, 2024 | Retrospective proximal-hypospadias comparison: modified Koyanagi, n=34; staged Duckett, n=29. [DOI](https://doi.org/10.1186/s12894-024-01608-3) | Complications occurred in **14/34** versus **5/29**; reported success was 58.82% versus 82.75%, with significant differences in overall complications and fistula (P=0.028). | Nonrandomized, small retrospective comparison with short follow-up; procedure selection and anatomy may confound results. (ji2024comparativestudyof pages 1-2) |
| Long-term outcome, 2021 | Cross-sectional follow-up of **193 adolescents/young adults** after childhood repair versus 50 controls; median follow-up 16.4 years. [DOI](https://doi.org/10.1097/JU.0000000000001869) | **39.2% required reoperation**; 52.9% had at least one disturbed urinary or suboptimal sexual-functional outcome. | Demonstrates late morbidity and need for transition follow-up; outcomes were worse with proximal disease and repeated intervention, so severity influences estimates. (tack2021adolescentandyoung pages 1-2) |
| *MAMLD1* causality, 2015 | Functional analysis in **108 patients with 46,XY DSD**; nine *MAMLD1* variants characterized. [DOI](https://doi.org/10.1371/journal.pone.0142831) | **Most variants behaved like wild type in vitro**; only p.Leu210Ter showed loss of function across assays, and no variant effect on CYP17A1 activity was demonstrated. | Strong caution against treating every rare *MAMLD1* variant as monogenic or pathogenic; oligogenic or contextual effects remain possible. (camats2015humanmamld1gene pages 1-2) |


*Table: Compact summary of major epidemiologic, genomic, molecular, and clinical findings relevant to hypospadias. The table distinguishes population evidence from selected DSD cohorts and highlights important causal and generalizability limitations.*

## 10. Diagnostics and screening

**First-line clinical diagnosis:** Examine the newborn’s meatal location, urinary stream when observable, curvature, foreskin, glans width and penile length, scrotal formation and **both gonads**. Document whether anatomy is isolated distal disease or suggests proximal/complex DSD; meatal position alone inadequately describes curvature or tissue quality. Preserve preputial tissue until pediatric-urology evaluation because it may be needed for reconstruction. A clinician may document a structured glans–meatus–shaft or external-masculinization assessment, while recognizing that these are severity documentation tools, **not molecular tests**. In typical isolated distal disease, diagnosis is generally physical and broad genetic/endocrine investigations are not established as universally necessary. (scougall2023predictorsofsurgical pages 1-2, priyadarshini2024geneticdiagnosisin pages 2-4, chen2024applicationandinsights pages 1-2)

**Escalation for proximal disease, micropenis, bilateral undescended gonads, bifid scrotum, familial or syndromic findings:** Arrange coordinated pediatric-urology/endocrine/genetics assessment. Define chromosomal sex with **karyotype** as indicated; consider ultrasound of internal reproductive structures/gonads and targeted measurements of **LH, FSH, testosterone, DHT, AMH, inhibin B and steroid precursors**, with **hCG stimulation** according to age and specialist interpretation. If the phenotype suggests adrenal/steroidogenesis disorders, relevant additional steroids and electrolytes matter for safety. Chromosomal microarray/SNP-array evaluates suspected CNVs, especially syndromic presentations; a DSD panel should include *AR*, *MAMLD1*, *SRD5A2*, *NR5A1*, *WT1* and other phenotype-appropriate genes. If unrevealing, trio WES/WGS can assess broader sequence variation and sometimes structural findings, although these technologies do not guarantee a diagnosis. An actual 2024 selected proximal-hypospadias research cohort used WES, SNP-array, AMH/inhibin B and steroid assessment, with selected hCG tests. In a separate **general DSD**, not hypospadias-specific, 2024 panel study, **45/402 (11.2%)** obtained a molecular diagnosis and **62/402 (15.4%)** had only VUS results. Re-evaluate VUS with segregation and phenotype; do not manage a VUS as confirmed causation. (bever2024genomewidemethylationanalysis pages 2-4, miclea2021molecularandcytogenetic pages 1-2, priyadarshini2024geneticdiagnosisin pages 2-4, chen2024applicationandinsights pages 1-2)

**Differentials:** Epispadias has a dorsal rather than ventral meatus; isolated chordee has curvature without necessarily having a proximally placed meatus; proximal hypospadias plus undervirilization raises partial androgen insensitivity (*AR*), 5α-reductase deficiency (*SRD5A2*), steroidogenic or gonadal-development disorders and sex-chromosome mosaicism. Kidney imaging, MRI, biopsy, FISH and extended testing are **conditional** on the differential, not standard for every uncomplicated distal case. There is no validated universal blood, urine, metabolomic, methylomic or liquid-biopsy diagnostic biomarker; microRNA and placental-marker research is exploratory. Newborn **physical examination** constitutes detection, but a biochemical national newborn screen for isolated hypospadias, routine electrophysiology or diagnostic penile biopsy is not indicated by the evidence retrieved. (miclea2021molecularandcytogenetic pages 1-2, bever2024genomewidemethylationanalysis pages 2-4, amoushahi2024micrornasandhypospadias pages 1-2, idris2025genomictechnologiesand pages 2-4)

## 11. Outcomes and prognosis

Isolated hypospadias is **not normally a lethal condition**; a disease-specific 5-year survival rate, mortality estimate or shortened life expectancy would be misleading. Prognosis centers on urinary flow, penile straightness, cosmetic/personal satisfaction, subsequent sexual function, fertility where relevant, and the burden of additional DSD or surgical complications. In a selected international registry of **160** boys with associated genital anomalies, **102 (64%)** experienced a postoperative complication, but only **160/551 (29%)** eligible cases had analyzable data—this is **not the overall population risk**. In 167 surgically treated proximal cases followed a median **31.7 months**, **56%** had a surgically managed complication; at least two complications occurred in **33%** after single-stage versus **16%** after staged repair. (scougall2023predictorsofsurgical pages 1-1, long2017intermediate‐termfollowupof pages 1-5)

Late outcomes remain important. Among **193** people evaluated aged approximately 16–21 years after childhood repair, **39.2%** had required reoperation and **52.9%** had at least one disturbed urinary or suboptimal sexual-functional result; proximal disease and repeated interventions were associated with poorer outcomes. These results concern a followed *repaired* cohort and should not be presented as the prognosis of every newborn, nor as proof that operating earlier universally worsens outcomes. The 2024 European expert network described posterior disease as affecting lifelong quality of life and called for patient-defined outcomes and transition to adult care. A validated universal molecular prognostic biomarker was not established. (tack2021adolescentandyoung pages 1-2, lammers2024whatshouldbe pages 1-3)

## 12. Treatment and current implementations

**Individualized pathway:** establish severity and whether a DSD evaluation is warranted; discuss urinary function, curvature, sexual development, appearance, surgical burden and preferences with the family and, progressively, the patient. Mild distal cases warrant individualized discussion of whether a functional indication for surgery exists. When reconstruction is chosen, the goals are a functional, well-directed stream, straight penis and acceptable patient-centered appearance; commonly planned timing is infancy, often **6–18 months**, balanced against anatomy and family circumstances. Later follow-up should specifically revisit voiding and patient-reported outcomes through puberty. There is **no drug or gene therapy that reverses an already formed congenital urethral opening**. Suggested NCIT intervention labels, without asserting unverified NCIT codes: *hypospadias repair*, *urethroplasty*, *tubularized incised plate urethroplasty*, *staged urethroplasty*, *androgen therapy*, *psychosocial counseling* and *genetic counseling*. (scougall2023predictorsofsurgical pages 1-2, moloneyUnknownyearevaluationofrecords pages 13-15, bhatia2024advancementsinhypospadias pages 1-2, lammers2024whatshouldbe pages 1-3)

**Surgery:** A preserved urethral plate may permit one-stage **tubularized incised plate (TIP/Snodgrass)** repair, especially in appropriate distal cases; significant proximal curvature or inadequate tissues may call for straightening followed by staged reconstruction using local tissue or grafts. Selection is anatomical, not genotype-mandated. A 2024 retrospective proximal comparison reported complications in **14/34** modified-Koyanagi patients versus **5/29** staged-Duckett patients, with success reported as **58.82% versus 82.75%**; it does **not** establish a universal superiority of Duckett over other techniques. Postoperative problems include fistula, glans breakdown, meatal/urethral stenosis, recurrent curvature and repeat surgery. (ji2024comparativestudyof pages 1-2, long2017intermediate‐termfollowupof pages 1-5, gabra2024outcomesofhypospadias pages 1-2)

**Adjuncts and safety:** In a small **27-child**, nonrandomly allocated prospective study of proximal disease, preoperative intramuscular testosterone increased mean stretched penile length **3.058→3.900 cm** and glans width **1.225→1.750 cm** among treated children; preputial microvessel density was **12.212 versus 8.867 vessels/high-power field** in treated and control groups. This demonstrates tissue effects, **not** a proven universal improvement in lifelong surgical outcomes. Perioperative androgen use is selective and entails counseling about uncertain optimal regimen and adverse effects. A 2023 meta-analysis of **1,398** recipients/nonrecipients of postoperative antibiotics for stented distal repair found no significant difference in repair problems, OR **0.99** (95% CI **0.42–2.34**), supporting avoidance of automatic prolonged prophylaxis while allowing individualized infection-risk decisions. A 2023 single randomized trial of **120** children found fewer edema/complication outcomes after intraoperative local corticosteroid injection, but more skin discoloration; this is **not standard curative pharmacotherapy** and needs replication. No validated hypospadias-specific pharmacogenomic prescribing rule was found. (ali2024effectofpreoperative pages 1-2, tang2023theeffectof pages 1-2, abozamel2023doeslocalinjection pages 1-2, moloneyUnknownyearevaluationofrecords pages 13-15)

**Investigational approaches:** ClinicalTrials.gov records describe **NCT05528276**, standard TIP versus preputial inlay graft, enrollment target **25**, status *unknown* in the retrieved record; **NCT07086963**, TIP versus dorsal inlay graft/TIP, target **584**, listed *recruiting*; **NCT07319780**, fibrin-enhanced TIP versus grafted TIP, target **100**, listed *recruiting*; **NCT07495176**, urine-derived stem-cell exosomes versus control during staged proximal repair, **82** enrolled, listed *completed* but no comparative results supplied; and **NCT06832280**, an enhanced-versus-basic parental-information website, target **324**, listed *recruiting*. These are time-sensitive registry design/status statements, **not demonstrations of efficacy**, and exosomes should not be mistaken for established cell therapy. Trial URLs follow `https://clinicaltrials.gov/study/NCT` plus the stated number. No established gene editing, RNA therapy, immunotherapy or targeted molecular drug treatment for this congenital anatomical condition was identified. (NCT05528276 chunk 1, NCT07086963 chunk 1, NCT07319780 chunk 1, NCT07495176 chunk 1, NCT06832280 chunk 1)

## 13. Prevention and counseling

**Primary prevention:** No intervention is established to prevent all hypospadias, particularly genetically mediated cases. Sensible pregnancy care can address general maternal health, growth and clearly avoidable hazardous occupational exposures; observational associations with endocrine disruptors do **not** prove that any particular dietary substitution, supplement or chemical-avoidance protocol prevents hypospadias. Periconceptional folate has established uses for other birth defects but must **not** be described here as an independently verified hypospadias-specific prophylactic drug. No vaccine is applicable. (sharpe2024endocrinedisruptionand pages 1-3, albadawi2024theassociationbetween pages 1-2, petersen2023biasanalysesto pages 1-3)

**Secondary and tertiary prevention:** Check genital anatomy in the newborn exam; early specialist evaluation identifies urinary or associated DSD issues and allows considered repair without losing potentially useful preputial tissue. Counseling about surgical risks, selection of appropriate reconstruction, attention to fistula or obstruction, and long-term urinary/sexual follow-up limit morbidity; genetic counseling is most informative when a pathogenic familial variant or a syndromic/DSD diagnosis has actually been established. Targeted prenatal or familial variant testing can then be considered on a case-specific basis; universal prenatal screening or preimplantation testing for a *DGKK* risk SNP or an unclassified *MAMLD1* VUS is not justified. (miclea2021molecularandcytogenetic pages 1-2, tack2021adolescentandyoung pages 1-2, zanden2011commonvariantsin pages 1-6, lammers2024whatshouldbe pages 1-3)

## 14. Other species: naturally occurring hypospadias

Natural urethral malformations termed hypospadias have been reported in domestic animals, including **cattle (*Bos taurus*, NCBI Taxon 9913)** and dogs (*Canis lupus familiaris*, NCBI Taxon 9615); species-level and breed-ontology mappings should be validated before importing records. A 2020 primary bovine report documented **one Holstein calf** with perineal hypospadias, growth restriction and ventricular septal defect plus a nonmosaic **59,XY + tan(18;27)** tandem chromosomal fusion with sequence loss. A separate **Piedmontese × Wagyu** crossbred calf had penile hypospadias, preputial hypoplasia and bilateral oral clefts; whole-genome sequencing generated multiple candidate changes but **did not prove that any one is the hypospadias-causing allele**. These cases have veterinary welfare and reproductive relevance and illustrate heterogeneity, not a demonstrated breed-specific founder mutation. No established zoonotic or infectious transmission exists. Specific animal *Ar* and *Mamld1* ortholog NCBI Gene IDs and VBO breed IDs were not verified and should be left blank. (iannuzzi2020clinicalcytogeneticand pages 1-2, marc2023simultaneousoccurrenceof pages 1-2)

## 15. Model organisms and experimental platforms

**Mouse (*Mus musculus*, NCBI Taxon 10090):** Male *Mamld1*-knockout mice reportedly have **normal genitalia**, a crucial *negative* phenotype that limits simple extrapolation from human variant association. In a different 2024 mouse model, conditional *Sall1* loss in genital mesenchyme produced a spectrum from mild meatal displacement to an open ventral cleft and reduced mesenchymal proliferation, with *Bmp4* upregulation as much as **17-fold**. In a second, independent 2024 study, genetic ablation of inguinal-derived **Nr5a1-lineage** cells caused **severe mouse hypospadias**; lineage tracing, single-cell RNA sequencing and EGF-pathway experiments investigated the migration and periurethral-cell interaction. These models interrogate **distinct pathways** and should not be collapsed into an experimentally demonstrated *AR→MAMLD1→NR5A1→SALL1* linear sequence. Prenatal rodent phthalate exposure is an induced model for endocrine/developmental hypotheses but has important human-dose/species limitations. Model repositories such as MGI and IMPC are appropriate for strain/allele lookup; specific stock numbers were not established here. (camats2015humanmamld1gene pages 1-2, haller2024streamlinedidentificationof pages 7-8, amato2024anextragenitalcell pages 1-2, amato2024anextragenitalcell pages 5-6, sharpe2024endocrinedisruptionand pages 1-3, zhang2024thepotentialmechanisms pages 1-2)

**Cell and tissue platforms:** Reporter assays, fetal/genital mesenchymal cells, surgical preputial transcriptomics, live-imaged embryonic mouse genital-tubercle slice culture and selected human fetal-tissue experiments address different pieces of developmental biology. Neither a mouse knockout phenotype nor a foreskin gene-expression difference is by itself a validated test for a human newborn. Human spatial/single-cell tissue mapping and tissue-engineered grafts are emerging research tools, **not established etiologic or curative clinical interventions** for MONDO:0005345. (camats2015humanmamld1gene pages 1-2, haller2024streamlinedidentificationof pages 1-2, bangalore2024understandingtheendocrine pages 1-2, sharpe2024endocrinedisruptionand pages 1-3, lammers2024whatshouldbe pages 1-3)

### Brief, exact source-language evidence extracts

- **Genetic interpretation, human/in vitro:** “Only the L210X mutation showed loss of function in all tests”; the authors concluded that *MAMLD1* variations “may not suffice to explain the phenotype in carriers.” Camats et al., **November 2015**, [DOI:10.1371/journal.pone.0142831](https://doi.org/10.1371/journal.pone.0142831). (camats2015humanmamld1gene pages 1-2)
- **Human environmental evidence, review of observational studies:** “aOR = 1.26, 95% CI: 1.18–1.35” for hypospadias. Albadawi et al., **August 2024**, [DOI:10.3390/metabo14090477](https://doi.org/10.3390/metabo14090477). (albadawi2024theassociationbetween pages 1-2)
- **Experimental mouse causality:** “Ablation of Nr5a1+ cells leads to severe hypospadias.” Amato et al., **December 2024**, [DOI:10.1126/sciadv.adp0673](https://doi.org/10.1126/sciadv.adp0673). This statement concerns **mouse** embryos, not demonstrated human ablation. (amato2024anextragenitalcell pages 1-2)
- **Human DSD testing, not a population hypospadias yield:** “The overall genetic diagnostic rate was 11.2%(45/402).” Chen et al., **September 2024**, [DOI:10.1186/s13293-024-00648-6](https://doi.org/10.1186/s13293-024-00648-6). (chen2024applicationandinsights pages 1-2)
- **Clinical expert consensus:** “A congenital disease is for life.” Lammers et al., **2024**, [DOI:10.1002/nau.25305](https://doi.org/10.1002/nau.25305), on lifelong posterior-hypospadias care. (lammers2024whatshouldbe pages 1-3)

**Knowledge-base caution:** The strongest disease-level statements are congenital ventral meatal displacement and variable severity. *AR* is a well-founded cause within selected androgen-insensitivity presentations; *MAMLD1* is a disputed variant-level attribution for many individuals. Assign phenotype frequencies, pathogenicity labels, ontology numeric IDs and genetic recurrence risks only after checking the specific source population, variant and current curated database record. (scougall2023predictorsofsurgical pages 1-2, chen2024applicationandinsights pages 1-2, camats2015humanmamld1gene pages 1-2)

References

1. (bever2024genomewidemethylationanalysis pages 1-2): Yolande van Bever, Ruben G Boers, Hennie T Brüggenwirth, Wilfred Fj van IJcken, Frank J Magielsen, Annelies de Klein, Joachim B Boers, Leendert Hj Looijenga, Erwin Brosens, Joost Gribnau, and Sabine E Hannema. Genome-wide methylation analysis in patients with proximal hypospadias – a pilot study and review of the literature. Epigenetics, Aug 2024. URL: https://doi.org/10.1080/15592294.2024.2392048, doi:10.1080/15592294.2024.2392048. This article has 3 citations and is from a peer-reviewed journal.

2. (camats2015humanmamld1gene pages 1-2): Núria Camats, Mónica Fernández-Cancio, Laura Audí, Primus E. Mullis, Francisca Moreno, Isabel González Casado, Juan Pedro López-Siguero, Raquel Corripio, José Antonio Bermúdez de la Vega, José Antonio Blanco, and Christa E. Flück. Human mamld1 gene variations seem not sufficient to explain a 46,xy dsd phenotype. PLoS ONE, 10:e0142831, Nov 2015. URL: https://doi.org/10.1371/journal.pone.0142831, doi:10.1371/journal.pone.0142831. This article has 32 citations and is from a peer-reviewed journal.

3. (chen2024applicationandinsights pages 1-2): Hongyu Chen, Guangjie Chen, Fengxia Li, Yong Huang, Linfeng Zhu, Yijun Zhao, Ziyi Jiang, Xiang Yan, and Lan Yu. Application and insights of targeted next-generation sequencing in a large cohort of 46,xy disorders of sex development in chinese. Biology of Sex Differences, Sep 2024. URL: https://doi.org/10.1186/s13293-024-00648-6, doi:10.1186/s13293-024-00648-6. This article has 9 citations and is from a peer-reviewed journal.

4. (scougall2023predictorsofsurgical pages 1-2): Kathryn Scougall, Jillian Bryce, Federico Baronio, Rachel L Boal, Jose Roberto Castera, Sebastián Castro, Tim Cheetham, Eduardo Corrêa Costa, Feyza Darendeliler, Justin H Davies, Mirjam Dirlewanger, Gabriella Gazdagh, Evgenia Globa, Gil Guerra-Junior, Tulay Guran, Gloria Herrmann, Paul-Martin Holterhus, Ahsen Karagözlü Akgül, Renata Markosyan, Kenneth McElreavey, Marcio Lopes Miranda, Anna Nordenstrom, Stuart O’Toole, Sukran Poyrazoglu, Gianni Russo, Valerie Schwitzgebel, Marianna Stancampiano, Michael Steigert, S Faisal Ahmed, and Angela K Lucas-Herald. Predictors of surgical complications in boys with hypospadias: data from an international registry. World Journal of Pediatric Surgery, 6:e000599, Oct 2023. URL: https://doi.org/10.1136/wjps-2023-000599, doi:10.1136/wjps-2023-000599. This article has 16 citations and is from a peer-reviewed journal.

5. (priyadarshini2024geneticdiagnosisin pages 2-4): Sukanya Priyadarshini, Rajni Sharma, and Vandana Jain. Genetic diagnosis in xy disorders of sex development. Journal of Pediatric Endocrinology and Diabetes, 4:58-69, Nov 2024. URL: https://doi.org/10.25259/jped\_42\_2024, doi:10.25259/jped\_42\_2024. This article has 2 citations.

6. (iannuzzi2020clinicalcytogeneticand pages 1-2): Alessandra Iannuzzi, Marina Braun, Viviana Genualdo, Angela Perucatti, Sina Reinartz, Ioannis Proios, Maike Heppelmann, Jürgen Rehage, Kirsten Hülskötter, Andreas Beineke, Julia Metzger, and Ottmar Distl. Clinical, cytogenetic and molecular genetic characterization of a tandem fusion translocation in a male holstein cattle with congenital hypospadias and a ventricular septal defect. PLOS ONE, 15:e0227117, Jan 2020. URL: https://doi.org/10.1371/journal.pone.0227117, doi:10.1371/journal.pone.0227117. This article has 21 citations and is from a peer-reviewed journal.

7. (ko2026unravelingtheandrogen pages 1-2): Sooah Ko, Elizabeth Malm-Buatsi, and Ciro Maurizio Amato. Unraveling the androgen receptor’s role in hypospadias: a systematic review and meta-analysis. International Journal of Molecular Sciences, 27:718, Jan 2026. URL: https://doi.org/10.3390/ijms27020718, doi:10.3390/ijms27020718. This article has 0 citations.

8. (haller2024streamlinedidentificationof pages 1-2): Meade Haller, Yan Yin, Gabe Haller, Tian Li, Qiufang Li, Laura E. Lamb, and Liang Ma. Streamlined identification of clinically and functionally relevant genetic regulators of lower-tract urogenital development. Proceedings of the National Academy of Sciences of the United States of America, Feb 2024. URL: https://doi.org/10.1073/pnas.2309466121, doi:10.1073/pnas.2309466121. This article has 4 citations and is from a highest quality peer-reviewed journal.

9. (idris2025genomictechnologiesand pages 2-4): Firman Idris, Andrew H. Sinclair, and Katie L. Ayers. Genomic technologies and the diagnosis of 46, xy differences of sex development. Andrology, 13:1025-1043, Jul 2024. URL: https://doi.org/10.1111/andr.13708, doi:10.1111/andr.13708. This article has 10 citations and is from a peer-reviewed journal.

10. (zanden2011commonvariantsin pages 1-6): L. F. Zanden, I. Rooij, W. Feitz, Jo Knight, Jo Knight, A. R. T. Donders, K. Renkema, E. Bongers, S. Vermeulen, L. Kiemeney, J. Veltman, A. Arias-Vásquez, Xufeng Zhang, E. Markljung, Liang Qiao, L. Baskin, A. Nordenskjöld, A. Nordenskjöld, N. Roeleveld, B. Franke, and N. Knoers. Common variants in dgkk are strongly associated with risk of hypospadias. Nature Genetics, 43:48-50, Aug 2011. URL: https://doi.org/10.1038/ng.721, doi:10.1038/ng.721. This article has 239 citations and is from a highest quality peer-reviewed journal.

11. (geller2014genomewideassociationanalyses pages 1-2): Frank Geller, Bjarke Feenstra, Lisbeth Carstensen, Tune H Pers, Iris A L M van Rooij, Izabella Baranowska Körberg, Shweta Choudhry, Juha M Karjalainen, Tine H Schnack, Mads V Hollegaard, Wout F J Feitz, Nel Roeleveld, David M Hougaard, Joel N Hirschhorn, Lude Franke, Laurence S Baskin, Agneta Nordenskjöld, Loes F M van der Zanden, and Mads Melbye. Genome-wide association analyses identify variants in developmental genes associated with hypospadias. Nature Genetics, 46:957-963, Sep 2014. URL: https://doi.org/10.1038/ng.3063, doi:10.1038/ng.3063. This article has 138 citations and is from a highest quality peer-reviewed journal.

12. (xie2018associationbetweendiacylglycerol pages 1-2): Hua Xie, Xiao-ling Lin, Song-yue Zhang, Ling Yu, Xiao-Xi Li, Yi-Chen Huang, Yiqing Lyu, Haitao Chen, Jianfeng Xu, and Fang Chen. Association between diacylglycerol kinase kappa variants and hypospadias susceptibility in a han chinese population. Asian Journal of Andrology, 20:85, Jan 2018. URL: https://doi.org/10.4103/aja.aja\_13\_17, doi:10.4103/aja.aja\_13\_17. This article has 17 citations and is from a peer-reviewed journal.

13. (albadawi2024theassociationbetween pages 1-2): Emad Ali Albadawi, Naweed SyedKhaleel Alzaman, Yasir Hassan Elhassan, Heba M. Eltahir, Mekky M. Abouzied, and Muayad Saud Albadrani. The association between maternal endocrine-disrupting chemical exposure during pregnancy and the incidence of male urogenital defects: a systematic review and meta-analysis. Metabolites, 14:477, Aug 2024. URL: https://doi.org/10.3390/metabo14090477, doi:10.3390/metabo14090477. This article has 14 citations.

14. (hamada2024associationbetweenmaternal pages 1-2): Hirotaka Hamada, Noriyuki Iwama, Hasumi Tomita, Kazuma Tagami, Natsumi Kumagai, Rie Kudo, Hongxin Wang, Seiya Izumi, Zen Watanabe, Mami Ishikuro, Taku Obara, Nozomi Tatsuta, Hirohito Metoki, Masatoshi Saito, Chiharu Ota, Shinichi Kuriyama, Takahiro Arima, and Nobuo Yaegashi. Association between maternal birth weight and prevalence of congenital malformations in offspring: the japanese environment and children’s study. Nutrients, 16:531, Feb 2024. URL: https://doi.org/10.3390/nu16040531, doi:10.3390/nu16040531. This article has 5 citations.

15. (sharpe2024endocrinedisruptionand pages 1-3): Richard M Sharpe. Endocrine disruption and male reproductive disorders: unanswered questions. Human Reproduction (Oxford, England), 39:1879-1888, Jun 2024. URL: https://doi.org/10.1093/humrep/deae143, doi:10.1093/humrep/deae143. This article has 28 citations.

16. (petersen2023biasanalysesto pages 1-3): Julie M. Petersen, Jacob C. Kahrs, Nedghie Adrien, Mollie E. Wood, Andrew F. Olshan, Louisa H. Smith, Meredith M. Howley, Elizabeth C. Ailes, Paul A. Romitti, Amy H. Herring, Samantha E. Parker, Gary M. Shaw, and Maria D. Politis. Bias analyses to investigate the impact of differential participation: application to a birth defects case-control study. Paediatric and perinatal epidemiology, 38:535-543, Dec 2023. URL: https://doi.org/10.1111/ppe.13026, doi:10.1111/ppe.13026. This article has 8 citations and is from a peer-reviewed journal.

17. (tack2021adolescentandyoung pages 1-2): Lloyd J. W. Tack, Alexander Springer, Stefan Riedl, Ursula Tonnhofer, Manuela Hiess, Julia Weninger, Ahmed Mahmoud, Erik Van Laecke, Piet Hoebeke, Martine Cools, and Anne-Françoise Spinoit. Adolescent and young adult urogenital outcome following childhood hypospadias repair: perfection revisited. Journal of Urology, 206:734-744, Sep 2021. URL: https://doi.org/10.1097/ju.0000000000001869, doi:10.1097/ju.0000000000001869. This article has 58 citations and is from a domain leading peer-reviewed journal.

18. (long2017intermediate‐termfollowupof pages 1-5): Christopher J. Long, David I. Chu, Robert W. Tenney, Andrew R. Morris, Dana A. Weiss, Aseem R. Shukla, Arun K. Srinivasan, Stephen A. Zderic, Thomas F. Kolon, and Douglas A. Canning. Intermediate‐term followup of proximal hypospadias repair reveals high complication rate. The Journal of Urology, 197:852–857, Mar 2017. URL: https://doi.org/10.1016/j.juro.2016.11.054, doi:10.1016/j.juro.2016.11.054. This article has 181 citations.

19. (tsachouridis2026futureperspectivesin pages 13-22): G Tsachouridis. Future perspectives in hypospadias: from functional evolution to molecular. Unknown journal, 2026.

20. (scougall2023predictorsofsurgical pages 1-1): Kathryn Scougall, Jillian Bryce, Federico Baronio, Rachel L Boal, Jose Roberto Castera, Sebastián Castro, Tim Cheetham, Eduardo Corrêa Costa, Feyza Darendeliler, Justin H Davies, Mirjam Dirlewanger, Gabriella Gazdagh, Evgenia Globa, Gil Guerra-Junior, Tulay Guran, Gloria Herrmann, Paul-Martin Holterhus, Ahsen Karagözlü Akgül, Renata Markosyan, Kenneth McElreavey, Marcio Lopes Miranda, Anna Nordenstrom, Stuart O’Toole, Sukran Poyrazoglu, Gianni Russo, Valerie Schwitzgebel, Marianna Stancampiano, Michael Steigert, S Faisal Ahmed, and Angela K Lucas-Herald. Predictors of surgical complications in boys with hypospadias: data from an international registry. World Journal of Pediatric Surgery, 6:e000599, Oct 2023. URL: https://doi.org/10.1136/wjps-2023-000599, doi:10.1136/wjps-2023-000599. This article has 16 citations and is from a peer-reviewed journal.

21. (bhatia2024advancementsinhypospadias pages 1-2): Vinaya Bhatia, Nicolas Fernandez, Christopher Long, Renea Sturm, Walid Farhat, and Fardod O’Kelly. Advancements in hypospadias management: trends, techniques, training, and patient-centric outcomes. Urology Research &amp; Practice, 50:94-101, Mar 2024. URL: https://doi.org/10.5152/tud.2024.23219, doi:10.5152/tud.2024.23219. This article has 12 citations.

22. (lammers2024whatshouldbe pages 1-3): Rianne J. M. Lammers, George Tsachouridis, Marie K. Andersson, Sarah Dormeus, Teresa O. Ekerhult, Mikołaj Frankiewicz, Callum J. Gunn, Marcin Matuszewski, Keetje L. de Mooij, Rogier P. J. Schroeder, Michel I. A. Wyndaele, Zhentao Xing, Laetitia M. O. De Kort, and Petra de Graaf. What should be next in lifelong posterior hypospadias: conclusions from the 2023 ern eurogen and ejp‐rd networking meeting. Neurourology and Urodynamics, 43:1097-1103, Jan 2024. URL: https://doi.org/10.1002/nau.25305, doi:10.1002/nau.25305. This article has 14 citations and is from a peer-reviewed journal.

23. (li2020clinicalandmolecular pages 1-2): Lele Li, Chang Su, Lijun Fan, Fenqi Gao, Xuejun Liang, and Chunxiu Gong. Clinical and molecular spectrum of 46,xy disorders of sex development that harbour mamld1 variations: case series and review of literature. Orphanet Journal of Rare Diseases, Jul 2020. URL: https://doi.org/10.1186/s13023-020-01459-9, doi:10.1186/s13023-020-01459-9. This article has 20 citations and is from a peer-reviewed journal.

24. (miyado2021mamld1anddifferencesdisorders pages 4-5): Mami Miyado, Maki Fukami, and Tsutomu Ogata. Mamld1 and differences/disorders of sex development: an update. Sexual Development, 16:126-137, Oct 2021. URL: https://doi.org/10.1159/000519298, doi:10.1159/000519298. This article has 12 citations and is from a peer-reviewed journal.

25. (bever2024genomewidemethylationanalysis pages 2-4): Yolande van Bever, Ruben G Boers, Hennie T Brüggenwirth, Wilfred Fj van IJcken, Frank J Magielsen, Annelies de Klein, Joachim B Boers, Leendert Hj Looijenga, Erwin Brosens, Joost Gribnau, and Sabine E Hannema. Genome-wide methylation analysis in patients with proximal hypospadias – a pilot study and review of the literature. Epigenetics, Aug 2024. URL: https://doi.org/10.1080/15592294.2024.2392048, doi:10.1080/15592294.2024.2392048. This article has 3 citations and is from a peer-reviewed journal.

26. (zhang2024thepotentialmechanisms pages 1-2): Youtian Zhang, Jian Wang, Hongchao Yang, and Yong Guan. The potential mechanisms underlying phthalate-induced hypospadias: a systematic review of rodent model studies. Frontiers in Endocrinology, Dec 2024. URL: https://doi.org/10.3389/fendo.2024.1490011, doi:10.3389/fendo.2024.1490011. This article has 9 citations.

27. (haller2024streamlinedidentificationof pages 7-8): Meade Haller, Yan Yin, Gabe Haller, Tian Li, Qiufang Li, Laura E. Lamb, and Liang Ma. Streamlined identification of clinically and functionally relevant genetic regulators of lower-tract urogenital development. Proceedings of the National Academy of Sciences of the United States of America, Feb 2024. URL: https://doi.org/10.1073/pnas.2309466121, doi:10.1073/pnas.2309466121. This article has 4 citations and is from a highest quality peer-reviewed journal.

28. (haller2024streamlinedidentificationof pages 5-6): Meade Haller, Yan Yin, Gabe Haller, Tian Li, Qiufang Li, Laura E. Lamb, and Liang Ma. Streamlined identification of clinically and functionally relevant genetic regulators of lower-tract urogenital development. Proceedings of the National Academy of Sciences of the United States of America, Feb 2024. URL: https://doi.org/10.1073/pnas.2309466121, doi:10.1073/pnas.2309466121. This article has 4 citations and is from a highest quality peer-reviewed journal.

29. (haller2024streamlinedidentificationof media 12180bda): Meade Haller, Yan Yin, Gabe Haller, Tian Li, Qiufang Li, Laura E. Lamb, and Liang Ma. Streamlined identification of clinically and functionally relevant genetic regulators of lower-tract urogenital development. Proceedings of the National Academy of Sciences of the United States of America, Feb 2024. URL: https://doi.org/10.1073/pnas.2309466121, doi:10.1073/pnas.2309466121. This article has 4 citations and is from a highest quality peer-reviewed journal.

30. (amato2024anextragenitalcell pages 1-2): Ciro Maurizio Amato, Xin Xu, and Humphrey Hung-Chang Yao. An extragenital cell population contributes to urethra closure during mouse penis development. Science Advances, Dec 2024. URL: https://doi.org/10.1126/sciadv.adp0673, doi:10.1126/sciadv.adp0673. This article has 5 citations and is from a highest quality peer-reviewed journal.

31. (amato2024anextragenitalcell pages 5-6): Ciro Maurizio Amato, Xin Xu, and Humphrey Hung-Chang Yao. An extragenital cell population contributes to urethra closure during mouse penis development. Science Advances, Dec 2024. URL: https://doi.org/10.1126/sciadv.adp0673, doi:10.1126/sciadv.adp0673. This article has 5 citations and is from a highest quality peer-reviewed journal.

32. (bangalore2024understandingtheendocrine pages 1-2): Raghunath V Bangalore, Suramya Asthana, Reshma V. R., Deepak Kumar Saini, and Anand Alladi. Understanding the endocrine and molecular signaling cascade regulation pathways in children with hypospadias. Journal of Pediatric Genetics, 13:300-307, Jun 2024. URL: https://doi.org/10.1055/s-0044-1787670, doi:10.1055/s-0044-1787670. This article has 2 citations and is from a peer-reviewed journal.

33. (amoushahi2024micrornasandhypospadias pages 1-2): Mahboobeh Amoushahi, Peter Jørgensen, Anastasia Kjeldgaard, Eugene Padi, and Magdalena Fossum. Micrornas and hypospadias: a systematic review. Medicine International, Nov 2024. URL: https://doi.org/10.3892/mi.2024.206, doi:10.3892/mi.2024.206. This article has 6 citations.

34. (ciarloni2025geneticepigeneticand pages 4-5): Alessandro Ciarloni, Nicola delli Muti, Sara Sacco, Nicola Ambo, Valentina Di Giacomi, Michele Perrone, Silvia Rossi, Marinella Balercia, Gianmaria Salvio, and Giancarlo Balercia. Genetic, epigenetic, and non-genetic factors in testicular dysgenesis syndrome: a narrative review. Genes, 17:40, Dec 2025. URL: https://doi.org/10.3390/genes17010040, doi:10.3390/genes17010040. This article has 5 citations.

35. (moloneyUnknownyearevaluationofrecords pages 13-15): J Moloney and J Hewitt. Evaluation of records of medical interventions in children with developmental variations of sex characteristics in …. Unknown journal, Unknown year.

36. (li2024temporaltrendsin pages 4-5): Wen-Yan Li, Zhi-Yu Chen, Wen-Li Xu, Yu-Yang Gao, Zhen Liu, Qi Li, and Li Dai. Temporal trends in the prevalence of major birth defects in china: a nationwide population-based study from 2007 to 2021. World Journal of Pediatrics, 20:1145-1154, Nov 2024. URL: https://doi.org/10.1007/s12519-024-00844-9, doi:10.1007/s12519-024-00844-9. This article has 21 citations and is from a peer-reviewed journal.

37. (li2024temporaltrendsin pages 3-4): Wen-Yan Li, Zhi-Yu Chen, Wen-Li Xu, Yu-Yang Gao, Zhen Liu, Qi Li, and Li Dai. Temporal trends in the prevalence of major birth defects in china: a nationwide population-based study from 2007 to 2021. World Journal of Pediatrics, 20:1145-1154, Nov 2024. URL: https://doi.org/10.1007/s12519-024-00844-9, doi:10.1007/s12519-024-00844-9. This article has 21 citations and is from a peer-reviewed journal.

38. (albadawi2024theassociationbetween pages 4-5): Emad Ali Albadawi, Naweed SyedKhaleel Alzaman, Yasir Hassan Elhassan, Heba M. Eltahir, Mekky M. Abouzied, and Muayad Saud Albadrani. The association between maternal endocrine-disrupting chemical exposure during pregnancy and the incidence of male urogenital defects: a systematic review and meta-analysis. Metabolites, 14:477, Aug 2024. URL: https://doi.org/10.3390/metabo14090477, doi:10.3390/metabo14090477. This article has 14 citations.

39. (ji2024comparativestudyof pages 1-2): Fengming Ji, Junling Chen, Haoyu Tang, Guiping Yao, Chenghao ZhangHuang, and Bing Yan. Comparative study of modified koyanagi and staged duckett for proximal hypospadias. BMC Urology, Oct 2024. URL: https://doi.org/10.1186/s12894-024-01608-3, doi:10.1186/s12894-024-01608-3. This article has 1 citations and is from a peer-reviewed journal.

40. (miclea2021molecularandcytogenetic pages 1-2): Diana Miclea, Camelia Alkhzouz, Simona Bucerzan, Paula Grigorescu-Sido, Radu Anghel Popp, Ionela Maria Pascanu, Victoria Cret, Cristina Ghervan, Ligia Blaga, and Gabriela Zaharie. Molecular and cytogenetic analysis of romanian patients with differences in sex development. Diagnostics, 11:2107, Nov 2021. URL: https://doi.org/10.3390/diagnostics11112107, doi:10.3390/diagnostics11112107. This article has 11 citations.

41. (gabra2024outcomesofhypospadias pages 1-2): Aisha Gabra, Badr Beyari, Sara AlNuwaiser, Sarah Allaf, Reem Alghanmi, Rahaf Alrayiqi, Faisal Mosaad, and Mazen Kurdi. Outcomes of hypospadias repair based on surgical techniques: a 4-year retrospective study. Research and Reports in Urology, 16:79-87, Mar 2024. URL: https://doi.org/10.2147/rru.s451552, doi:10.2147/rru.s451552. This article has 21 citations.

42. (ali2024effectofpreoperative pages 1-2): Md Mokarram Ali. Effect of pre-operative parenteral testosterone on penile dimensions and vascularity in proximal hypospadias: a prospective observational study. African Journal of Paediatric Surgery: AJPS, 21:228-231, Mar 2024. URL: https://doi.org/10.4103/ajps.ajps\_160\_22, doi:10.4103/ajps.ajps\_160\_22. This article has 7 citations.

43. (tang2023theeffectof pages 1-2): Ruipeng Tang, Li Wan, Zhengjin Yi, Yun Luo, Xupan Wei, Shubin Wang, and Chuan Xiao. The effect of the use of postoperative antibiotic prophylaxis compared with non‐use for stented distal hypospadias repair wound: a meta‐analysis. International Wound Journal, 20:3073-3080, Apr 2023. URL: https://doi.org/10.1111/iwj.14182, doi:10.1111/iwj.14182. This article has 2 citations and is from a peer-reviewed journal.

44. (abozamel2023doeslocalinjection pages 1-2): Ahmed Abozamel, Ahmed Rammah, Mohammed Abdelwahed, Amr Mostafa, and Ahmed Yehia AbdelAziz. Does local injection of long acting corticosteroid improve postoperative outcome of hypospadias repair? a randomized controlled trial. International Urology and Nephrology, 56:9-15, Sep 2023. URL: https://doi.org/10.1007/s11255-023-03730-x, doi:10.1007/s11255-023-03730-x. This article has 1 citations and is from a peer-reviewed journal.

45. (NCT05528276 chunk 1): Abdelrahman Mohamed Abdelkader. Does Graft Improves the Outcome TIP Repair for Primary Distal Hypospadias?. Assiut University. 2022. ClinicalTrials.gov Identifier: NCT05528276

46. (NCT07086963 chunk 1): Mohammad Daboos. Is Dorsal Inlay Graft (DIG) With TIP Repair Superior to TIP Alone for Primary Hypospadias?. Mohammad Daboos. 2023. ClinicalTrials.gov Identifier: NCT07086963

47. (NCT07319780 chunk 1): Zafar Abdullaev. Fibrin-Enhanced TIP Versus Grafted TIP Urethroplasty in Distal Hypospadias. National Children's Medical Center, Uzbekistan. 2026. ClinicalTrials.gov Identifier: NCT07319780

48. (NCT07495176 chunk 1):  USC-Exos in Corpus Spongiosum Reconstruction for Hypospadias. Shanghai Children's Hospital. 2021. ClinicalTrials.gov Identifier: NCT07495176

49. (NCT06832280 chunk 1):  Improving Parental Support in Hypospadias Care. University of North Carolina, Chapel Hill. 2025. ClinicalTrials.gov Identifier: NCT06832280

50. (marc2023simultaneousoccurrenceof pages 1-2): Simona Marc, Alexandru Eugeniu Mizeranschi, Cristina Paul, Gabriel Otavă, Jelena Savici, Bogdan Sicoe, Iuliu Torda, Ioan Huțu, Călin Mircu, Daniela Elena Ilie, Mihai Carabaș, and Oana Maria Boldura. Simultaneous occurrence of hypospadias and bilateral cleft lip and jaw in a crossbred calf: clinical, computer tomographic, and genomic characterization. Animals, 13:1709, May 2023. URL: https://doi.org/10.3390/ani13101709, doi:10.3390/ani13101709. This article has 5 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Hypospadias-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000024 The requested visual content is panel H of Figure 3, which displays the PANTHER enriched signaling pathways for androgen receptor/p](Hypospadias-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 36 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.