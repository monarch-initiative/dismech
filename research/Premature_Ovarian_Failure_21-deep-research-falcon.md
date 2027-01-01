---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-31T15:51:21.484130'
end_time: '2026-12-31T16:00:04.905467'
duration_seconds: 523.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 21
  mondo_id: MONDO:0957216
  category: Mendelian
  causal_genes: TP63
  omim_id: OMIM:620311
  synonyms: not recorded
provider_config:
  trajectory_id: d693a2e7-f139-45b2-80b4-980029aded44
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: d693a2e7-f139-45b2-80b4-980029aded44
trajectory_id: d693a2e7-f139-45b2-80b4-980029aded44
answer_status: successful
citation_count: 29
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 2
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:620311
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Premature_Ovarian_Failure_21-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Premature_Ovarian_Failure_21-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000016 As requested, Figure 4 panels C and D
    from page 7 are provided. Panel C shows immunofluorescence staining for DDX4 (green)
    in ovari'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 21
- **MONDO ID:** MONDO:0957216 (if available)
- **Causal gene(s):** TP63
- **OMIM:** OMIM:620311
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 21** covering all of the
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

# Premature ovarian failure 21: disease-characteristics report

**Premature ovarian failure 21 (POF21) is the TP63-associated form of primary ovarian insufficiency (POI).** It is a rare Mendelian disorder in which a germline **TP63** variant is associated with ovarian dysfunction before age 40. Both absence of menarche and cessation of previously established menses have been reported. The strongest disease-specific evidence links heterozygous variants that disrupt autoinhibition of the oocyte transcription factor TAp63α to premature oocyte loss; TP63 also causes other, sometimes syndromic, conditions that must not be conflated with isolated POF21. This report treats the supplied MONDO:0957216 and OMIM:620311 as the target identifiers and distinguishes **TP63-specific observations** from findings about POI of any cause. (huang2023tp63gainoffunctionmutations pages 1-2, vanderschelden2023heterozygoustp63pathogenic pages 1-2, panay2024evidencebasedguidelinepremature pages 3-4)

**Evidence convention.** “Human” denotes reported patients or cohorts; “mouse” and “cell” denote experimental evidence. A statistic from an unselected POI cohort is not a POF21 frequency. The linked DOI identifies each cited publication; a PMID is not supplied where it could not be verified. Ontology CURIEs appear only where an identifier and label could be checked in the retrieved material; no identifier has been inferred from memory.

## 1. Disease information and identifiers

POI denotes loss of ovarian activity before 40, typically with menstrual disruption, elevated gonadotropins and low estradiol. The preferred contemporary clinical term is *premature ovarian insufficiency*, rather than implying that ovarian function invariably ceases permanently. For this entry, use **MONDO:0957216 (Premature ovarian failure 21)** and **OMIM:620311** as provided; appropriate descriptive alternatives are “TP63-related POI,” “TP63-associated premature ovarian failure,” and, when the examination supports it, “isolated TP63-associated POI.” These are descriptive terms, not separately verified registry synonyms. General POI coding must not be presented as a unique molecular code: a POF21-specific Orphanet number, ICD-10/ICD-11 subcode and MeSH identifier were **not verified**. Source links are https://www.omim.org/entry/620311 and https://mondo.monarchinitiative.org/; the exact MONDO record and OMIM cross-mapping were supplied in the question rather than independently established from a retrieved database record. (panay2024evidencebasedguidelinepremature pages 3-4, huang2023tp63gainoffunctionmutations pages 1-2, vanderschelden2023heterozygoustp63pathogenic pages 1-2)

This is an **aggregated disease-level synthesis**, based chiefly on published, consented clinical cases, sequencing cohorts, functional experiments and society guidance—not an extract of individual electronic health records. The 2024 international POI guideline is applicable to clinical care but is not itself a TP63-specific natural-history study. (vanderschelden2023heterozygoustp63pathogenic pages 2-4, huang2023tp63gainoffunctionmutations pages 1-2, panay2024evidencebasedguidelinepremature pages 3-4)

## 2. Etiology, risk and protection

**Established causal factor.** Heterozygous germline TP63 variants can cause the phenotype through variant- and isoform-dependent effects. In a Chinese cohort of **1,030 women with isolated POI**, six functionally supported, transactivation-inhibitory-domain (TID)-related variants occurred in **eight women, 0.78% of the selected cohort**. Nine rare TP63 variants were initially found in 11 women, but **three variants remained variants of uncertain significance (VUS)**; using 11/1,030 as a confirmed causal fraction would therefore overstate the evidence. Other POI causes—including X-chromosomal changes, FMR1 premutation, autoimmunity and treatment injury—are important *differential etiologies*, not additional causes of the TP63-defined entry. (huang2023tp63gainoffunctionmutations pages 2-3, huang2023tp63gainoffunctionmutations pages 1-2, panay2024evidencebasedguidelinepremature pages 4-6)

**Genetic risk** follows carriage of a disease-relevant TP63 allele and can extend to female relatives even when a transmitting father has no ovarian phenotype. One affected woman inherited an exon 11–13 deletion from a father with isolated cleft lip/palate; a separate report describes two affected sisters who inherited p.Arg643Ter from an apparently unaffected father. These families support variable expression across sexes and tissues but do not establish a numerical penetrance. The functional evidence is strongest for TID-disrupting alleles; not every rare TP63 missense variant is causal. No validated POF21-specific protective allele, modifier gene, founder mutation, susceptibility-locus effect or carrier frequency was identified. (vanderschelden2023heterozygoustp63pathogenic pages 4-5, moleri2025atap63alphatruncating pages 1-2, huang2023tp63gainoffunctionmutations pages 2-3)

**Environment and gene–environment interaction.** DNA-damaging chemotherapy and irradiation activate normal oocyte p63 checkpoint signaling in experimental systems. They are established risks for POI generally; whether a *particular heterozygous TP63 carrier* has an additional, quantified sensitivity to an exposure has **not** been shown. Smoking and avoidable gonadotoxic interventions are modifiable general-POI risks addressed by the 2024 guideline, not demonstrated triggers or cures of inherited POF21. Hormone therapy and a healthy lifestyle can reduce *downstream complications*; they do not prevent inheritance of a pathogenic TP63 variant. No infection, occupation, diet, environmental toxin, immune trigger or protective exposure has been causally established for this molecular subtype. (tuppi2018oocytednadamage pages 1-2, huang2023tp63gainoffunctionmutations pages 1-2, panay2024evidencebasedguidelinepremature pages 4-6, panay2024evidencebasedguidelinepremature pages 6-7)

## 3. Phenotypes and suggested phenotype annotation

The small, selected human series support **variable pubertal/adolescent or young-adult presentation**, not reliable population-wide phenotype percentages. In Huang and colleagues’ 2023 cohort, amenorrhea began at **13–29 years** among women with identified TP63 variants. In Vanderschelden and colleagues’ three cases, two women had primary amenorrhea at diagnosis at **15 and 16 years**, while a third had menarche at 13 and secondary amenorrhea by **23**. **Two of three is a case-series count, not a penetrance or population frequency.** (huang2023tp63gainoffunctionmutations pages 2-3, vanderschelden2023heterozygoustp63pathogenic pages 2-4)

* **Menstrual and reproductive signs:** primary amenorrhea, secondary amenorrhea or irregular cycles and substantial infertility risk; severity spans failure to establish menses through later ovarian failure. Follicular activity can fluctuate in POI generally, although variant-specific recovery rates are unavailable. Suggested, **verified** annotation for the overarching reproductive finding: **HP:0008209 (Primary ovarian insufficiency)**; the retrieved literature also refers to this HPO identifier as “primary ovarian failure.” Specific amenorrhea or infertility HPO identifiers were not verified and should not be inserted by guesswork. (vanderschelden2023heterozygoustp63pathogenic pages 2-4, huang2023tp63gainoffunctionmutations pages 2-3, panay2024evidencebasedguidelinepremature pages 6-7)
* **Endocrine laboratory abnormalities:** markedly high FSH/LH and low estradiol where measured. Reported FSH values in the three US cases were **128, 73.6 and 145.5 mIU/mL**, respectively; estradiol was **12 pg/mL** in the first and **11 pg/mL** in the third. The first had low anti-Müllerian hormone (AMH); quantitative AMH was not available for all three. These measurements document affected individuals, not disease-wide reference intervals. (vanderschelden2023heterozygoustp63pathogenic pages 2-4)
* **Anatomical and skeletal findings:** small or ultrasonographically unvisualized ovaries, sometimes a small uterus, and low bone density were observed in individual cases. The first and third US cases had low bone density; the third had an age-adjusted bone-density **Z score ≤−2.0**. These findings may result in later skeletal morbidity but their frequency in POF21 is unknown. (vanderschelden2023heterozygoustp63pathogenic pages 2-4, vanderschelden2023heterozygoustp63pathogenic pages 4-5)
* **Symptoms and well-being:** estrogen deficiency in POI generally can affect vasomotor, genitourinary and sexual function, while unexpected infertility and the diagnosis itself can substantially affect psychological well-being. These manifestations merit assessment rather than being assigned an unsupported TP63-specific rate. Routine behavioral or cognitive deficits are **not** established as primary POF21 features. (panay2024evidencebasedguidelinepremature pages 7-8, panay2024evidencebasedguidelinepremature pages 8-9, vincent2026prematureovarianinsufficiency pages 22-24)
* **Boundary with syndromic TP63 disease:** clefting, skin, hair, nail or dental findings should prompt broader TP63 phenotyping, not automatically be coded as obligatory features of *isolated* POF21. A 2026 report of three sisters with p.Arg97Gly described cutaneous and other ectodermal findings and is therefore evidence for the broader TP63 spectrum, **not an isolated-POF21 frequency estimate**. (vanderschelden2023heterozygoustp63pathogenic pages 4-5, valkna2026allinoneexomesequencing pages 4-6)

## 4. Genetic and molecular information

TP63, on chromosome **3q27**, encodes p63 transcription-factor isoforms. TAp63α contains an N-terminal transactivation domain, DNA-binding and oligomerization domains, a sterile-alpha-motif region and a C-terminal TID; an alternative promoter produces ΔNp63 isoforms with different tissue functions. **Transcript specification matters:** the Huang substitutions use **NM_003722.5**, whereas the reported ΔN-specific p.Asn6His uses **NM_001114981**. An HGNC identifier was not independently checked; the appropriate database-facing gene symbol remains **TP63**. (moleri2025atap63alphatruncating pages 1-2, huang2023tp63gainoffunctionmutations pages 2-3, vanderschelden2023heterozygoustp63pathogenic pages 2-4)

The following comparative table separates a reported **germline variant** from its **experimental construct** and from a disease mechanism inferred using non-oocyte cells.

| Study and DOI | Germline **TP63** genotype | Number and phenotype/ages | Mechanism and evidence type/caveat |
|---|---|---|---|
| Huang et al., 2023 — [10.1172/JCI162315](https://doi.org/10.1172/JCI162315) | **NM_003722.5:** c.1703delA (p.Gln568ArgfsTer3), c.1780C>T (p.Arg594Ter), c.1928G>A (p.Arg643Gln), c.1937T>C (p.Leu646Pro), c.1939C>T (p.Arg647Cys), and c.1964G>A (p.Arg655Gln); heterozygous, TID-disrupting | Functionally validated variants in **8/1,030 (0.78%)** Chinese women with isolated POI; primary or secondary amenorrhea began at 13–29 years; p.Arg647Cys occurred in three unrelated patients. | TID disruption weakened TAD–TID autoinhibition, promoted constitutive tetramers, and increased PUMA, NOXA, BAX, and apoptosis in transfected cells. Heterozygous ΔTID and p.Arg647Cys mice demonstrated causal postnatal oocyte loss; p.Arg647Cys was milder. Cell assays used non-oocyte SAOS-2 cells. (huang2023tp63gainoffunctionmutations pages 2-3, huang2023tp63gainoffunctionmutations pages 3-5, huang2023tp63gainoffunctionmutations pages 5-7, huang2023tp63gainoffunctionmutations pages 1-2) |
| Vanderschelden et al., 2023 — [10.1007/s10815-023-02886-w](https://doi.org/10.1007/s10815-023-02886-w) | **NM_003722:** c.1794G>A (p.Trp598Ter); **NM_001114981:** c.16A>C (p.Asn6His); heterozygous 7,195-bp deletion of exons 11–13, predicted p.Thr451IlefsTer5 | Three unrelated women: p.Trp598Ter—primary amenorrhea and POI at 15, FSH 128 mIU/mL; p.Asn6His—secondary amenorrhea at 23, FSH 73.6; exon 11–13 deletion—primary amenorrhea at 16, FSH 145.5. The deletion was inherited from a father with isolated cleft lip/palate. | p.Trp598Ter and the deletion remove TID-containing C-terminal regions, predicting constitutive pro-apoptotic activation. p.Asn6His affects ΔNp63 and has a less certain POI-specific mechanism. Human genetic case series; no variant-specific oocyte functional assay, and expressivity and penetrance are variable. (vanderschelden2023heterozygoustp63pathogenic pages 2-4, vanderschelden2023heterozygoustp63pathogenic pages 4-5, vanderschelden2023heterozygoustp63pathogenic pages 5-7) |
| Fan et al., 2024 — [10.1186/s13048-024-01396-2](https://doi.org/10.1186/s13048-024-01396-2) | **NM_003722:** c.1742_1749+9del; exon 13 skipping predicts p.Ser551ArgfsTer6. Functional plasmid used engineered p.Ser551Ter as a truncation mimic. | One carrier among 93 sporadic POI patients; patient-level age and segregation were not reported in the inspected main text. | Minigene assay demonstrated exon 13 skipping. In engineered 293FT cells, mutant TP63 increased CLCA2 transcription and apoptosis; CLCA2 siRNA or ATM inhibition attenuated apoptosis. Caveat: engineered-cell—not human-oocyte or variant knock-in—evidence; the mimic was not identical to p.Ser551ArgfsTer6. (fan2024tp63truncatingmutation pages 2-4, fan2024tp63truncatingmutation pages 1-2, fan2024tp63truncatingmutation pages 9-12, fan2024tp63truncatingmutation pages 7-9) |
| Moleri et al., 2025 — [10.1186/s13048-025-01881-2](https://doi.org/10.1186/s13048-025-01881-2) | **NM_003722.5:** p.Arg643Ter; heterozygous nonsense variant | Two Italian sisters with hypergonadotropic hypogonadism, primary amenorrhea diagnosed at 16 and 13 years, infertility, and short stature; inherited from an apparently unaffected father. | Contrary to the canonical constitutive-apoptosis model, p.Arg643Ter showed minimal expression, reduced BAX, and increased survival after doxorubicin in SAOS-2 cells. The authors proposed impaired clearance of damaged oocytes plus dysregulated follicular pathways. Caveat: non-germline in-vitro model without the ovarian microenvironment; the result may be variant-specific and requires in-vivo validation. (moleri2025atap63alphatruncating pages 1-2, moleri2025atap63alphatruncating pages 2-4) |


*Table: Disease-specific human evidence linking heterozygous TP63 variants to premature ovarian insufficiency, including clinical presentation, functional mechanisms, and key experimental limitations. The table highlights the conflicting apoptosis result reported for p.Arg643Ter.*

In the 2023 Chinese series, the six authors-classified *pathogenic* TID-related variants were **c.1703delA, p.Gln568fs*3; c.1780C>T, p.Arg594Ter; c.1928G>A, p.Arg643Gln; c.1937T>C, p.Leu646Pro; c.1939C>T, p.Arg647Cys; and c.1964G>A, p.Arg655Gln**. The three other observed variants—p.Ser285Asn, p.Thr538Ala and p.Thr567Ile—were classified **VUS**, not confirmed POF21 alleles. Reported gnomAD frequencies included **0.00001316 for p.Arg647Cys**, **0.000006576 for p.Leu646Pro** and **0.00003290 for p.Arg594Ter** at the time of the study; these are allele frequencies in referenced databases, *not* carrier frequencies or penetrance. A dash in its table means unavailable, not proof of complete absence from every population dataset. Study-level ACMG classifications are not a substitute for checking a current, variant-specific ClinVar submission and its review status. (huang2023tp63gainoffunctionmutations pages 2-3)

The 2023 US report further documents **c.1794G>A, p.Trp598Ter**; a **7,195-bp intragenic exon 11–13 deletion** predicted to yield **p.Thr451Ilefs*5**; and ΔN-specific **c.16A>C, p.Asn6His**. Its authors report pathogenic ClinVar entries for p.Trp598Ter and p.Asn6His, but p.Asn6His occurred in a woman who **also carried SIRT6 p.Arg121His**: attribution of that individual’s ovarian phenotype exclusively to TP63 requires caution. The intragenic deletion escaped the woman’s normal chromosomal microarray, illustrating why a normal karyotype/CMA cannot exclude a small TP63 structural variant. A 2024 case study found **c.1742_1749+9del** affecting exon-13 splicing; its observed splice consequence must be distinguished from the engineered **p.Ser551Ter** truncation used in subsequent assays. Disease-relevant variants reported here are **germline**, not somatic tumour variants. (vanderschelden2023heterozygoustp63pathogenic pages 2-4, vanderschelden2023heterozygoustp63pathogenic pages 4-5, fan2024tp63truncatingmutation pages 2-4, fan2024tp63truncatingmutation pages 7-9)

**Unresolved molecular fields:** no POF21-specific pathogenic chromosomal aneuploidy, methylation signature, histone change, epigenetic biomarker, protective modifier, pharmacogenomic allele or repeat expansion was established. Other causes of POI can involve such alterations, but they must not be assigned to TP63 disease without variant-specific evidence. (panay2024evidencebasedguidelinepremature pages 4-6, vogt2024improvingdiagnosticprecision pages 1-2)

## 5. Environmental information

No pathogen or zoonotic agent is implicated in inherited TP63-associated POF21. Ionizing radiation and platinum/other gonadotoxic drugs can deplete primordial oocytes through DNA-damage responses **in experimental models**, providing biological plausibility for exposure-related *additional* ovarian injury. The interaction between an individual POF21 allele and smoking, pollution, exercise or a specific chemotherapy regimen remains unquantified. Discuss exposure reduction and fertility preservation where relevant, but do not describe them as proven TP63-genotype-specific prophylaxis. (tuppi2018oocytednadamage pages 1-2, huang2023tp63gainoffunctionmutations pages 1-2, panay2024evidencebasedguidelinepremature pages 4-6, panay2024evidencebasedguidelinepremature pages 6-7)

## 6. Mechanism and pathophysiology

**Ordered causal chain—best-supported TID-disruption route:**

1. A heterozygous germline **TP63 TID-disrupting variant** **leads to** weakened TID–transactivation-domain autoinhibition in TAp63α; this has been demonstrated in transfected cells for studied variants. (huang2023tp63gainoffunctionmutations pages 2-3)
2. Weakened autoinhibition **leads to** increased active, open TAp63α tetramers without an exogenous DNA-damage signal; demonstrated in cellular assays, with strong corroboration from engineered mouse alleles. (huang2023tp63gainoffunctionmutations pages 2-3, huang2023tp63gainoffunctionmutations pages 3-5)
3. Activated TAp63α **leads to** increased pro-apoptotic transcription, including **PUMA, NOXA and BAX** in the tested systems; a **branch** in a 2024 engineered-cell study **leads to** increased **CLCA2**, with ATM-dependent apoptosis. The importance of CLCA2 *in human oocytes* is **inferred**, not demonstrated. (huang2023tp63gainoffunctionmutations pages 2-3, huang2023tp63gainoffunctionmutations pages 3-5, fan2024tp63truncatingmutation pages 7-9)
4. Pro-apoptotic signaling **leads to** excess apoptosis of primordial-follicle oocytes and early follicular depletion; directly demonstrated in mutant **mouse ovaries**, but not directly counted longitudinally in living human carriers. (huang2023tp63gainoffunctionmutations pages 3-5, huang2023tp63gainoffunctionmutations media de3c4847)
5. Depletion of ovarian follicles **results in** reduced estradiol production and compensatory high gonadotropins, then primary or secondary amenorrhea and impaired fertility; the ovarian-to-endocrine step is supported by the mouse model and the human clinical phenotype. (huang2023tp63gainoffunctionmutations pages 3-5, vanderschelden2023heterozygoustp63pathogenic pages 2-4)
6. **Complication branch:** prolonged hypoestrogenism **leads to** impaired bone and cardiovascular health and other POI-wide consequences; its absolute risk in TP63 carriers specifically is **inferred**, not measured. (panay2024evidencebasedguidelinepremature pages 7-8, jones2024bonehealthin pages 1-2)

In the **normal** oocyte checkpoint, DNA damage **leads to** CHK2 priming and sequential CK1 phosphorylation of initially inactive TAp63α; tetramerization then **leads to** apoptotic gene transcription. This pathway is an experimentally grounded explanation of TAp63 biology, **not a claim that every inherited TID variant requires prior chemotherapy or radiation**. Experimental inhibition of CK1 or CHEK2 protects exposed mouse oocytes, but checkpoint inhibition has not been established as safe or effective treatment for a woman carrying a POF21 allele. (tuppi2018oocytednadamage pages 1-2, huang2023tp63gainoffunctionmutations pages 1-2)

**Important mechanistic exception.** In 2025, the p.Arg643Ter protein showed **less BAX expression and more survival after doxorubicin** in transfected SAOS-2 cells. The authors proposed a *different branch*: reduced clearance of DNA-damaged oocytes and disturbed follicle-development programs **may lead to** eventual follicle exhaustion. That final ovarian outcome is **inferred** from a non-germline cell line, not proven in a knock-in ovary. It should not be silently reconciled with the more strongly supported pro-apoptotic TID model, nor should p.Arg643Ter be confused with **p.Arg643Gln**. (moleri2025atap63alphatruncating pages 1-2, huang2023tp63gainoffunctionmutations pages 2-3)

**Profiling and biological scope.** RNA sequencing of cells expressing a studied truncation identified **404 differentially expressed genes**, with CLCA2 up-regulation; siRNA and ATM-inhibitor experiments supported a functional contribution. Separately, irradiated **mouse-oocyte** transcriptomics found an enhanced apoptotic signature, including Cdkn1a/Mdm2 changes, and later inflammation-related transcripts. Neither is a validated patient POF21 transcriptomic test. Inflammatory transcription after irradiation does **not** establish autoimmune POF21. No reproducible patient-specific proteomic, metabolomic, lipidomic, methylomic, single-cell, spatial-transcriptomic or multi-omics diagnostic signature was established. The decisive processes are nuclear transcriptional control and oocyte apoptosis; metabolic and mitochondrial measurements in the p.Arg647Cys mouse indicate impaired *oocyte quality*, but a primary systemic metabolic or immune deficiency is unproven. (fan2024tp63truncatingmutation pages 9-12, fester2022enhancedproapoptosisgene pages 1-2, huang2023tp63gainoffunctionmutations pages 5-7, huang2023tp63gainoffunctionmutations pages 3-5)

For knowledge-base annotation, relevant biological-process concepts are **DNA-damage response, transcriptional regulation, intrinsic apoptosis and ovarian-follicle depletion**; the principal cell is the **primordial-follicle oocyte**. Exact GO biological-process and CL cell-type CURIEs were not verified in the retrieved material and therefore are not asserted.

## 7. Anatomical localization

The **primary organ** is the **ovary**, especially oocytes within primordial follicles. **UBERON:0000992 (ovary)** is verified; later reduction in the follicle pool affects the ovarian endocrine system. Small uterus is a reported secondary anatomical finding, and low bone density is a systemic downstream consequence of hormone deficiency rather than evidence that TP63 directly destroys bone. TAp63α is predominantly **nuclear** in primordial/primary-follicle oocytes, while ΔNp63 functions prominently in epithelial tissues; the clinical breadth of some TP63 alleles calls for examination of skin, teeth, nails and craniofacial structures without presuming all are affected in POF21. A normal ovary is paired, so this is generally a **bilateral systemic ovarian-function disorder**; case reports do not establish a disease-specific unilateral or asymmetric pattern. Exact CL, nuclear GO-cellular-component and additional UBERON identifiers were not verified. (moleri2025atap63alphatruncating pages 1-2, vanderschelden2023heterozygoustp63pathogenic pages 2-4, huang2023tp63gainoffunctionmutations pages 1-2, vanderschelden2023heterozygoustp63pathogenic pages 4-5)

## 8. Temporal development

The variant is present from conception; **clinical expression** may emerge before menarche, in adolescence or after established cycles in young adulthood. Human onset in the large TP63 study spanned **13–29 years**. In engineered TID-deletion mice, oocyte numbers were similar to controls at embryonic day 18.5, approximately **40% of controls at postnatal day 1**, scarce by day 5 and absent by day 10; those timings describe **mice, not human neonatal progression**. The p.Arg647Cys mouse lost oocytes more slowly and retained follicles into adulthood. These data support a variable, generally persistent trajectory of ovarian-reserve loss, but no validated POF21 stages, median age at complete failure, remission fraction or longitudinal genotype-specific rate exist. A potential intervention window is *before* marked follicular depletion—for genetic counselling and consideration of fertility preservation—not an established therapeutic window measured in TP63 carriers. (huang2023tp63gainoffunctionmutations pages 2-3, huang2023tp63gainoffunctionmutations pages 3-5, huang2023tp63gainoffunctionmutations media de3c4847, huang2023tp63gainoffunctionmutations pages 5-7, panay2024evidencebasedguidelinepremature pages 6-7)

**Visual evidence:** the cropped **Figure 4C–D** of Huang et al. shows DDX4-labelled oocytes and their quantified decline from embryonic day 18.5 through postnatal day 10 in heterozygous TID-deletion mice versus controls. This is experimental support for step 4, not a human natural-history curve. (huang2023tp63gainoffunctionmutations media de3c4847, huang2023tp63gainoffunctionmutations pages 3-5)

## 9. Inheritance, epidemiology and population

The best-established disease mechanism is **autosomal dominant** susceptibility from a heterozygous germline allele, with **variable expressivity** and potentially incomplete, sex-dependent clinical manifestation. A father can transmit an allele associated with severe ovarian disease in his daughter while exhibiting a different TP63 feature such as clefting. One deletion apparently arose de novo in the father before he transmitted it. An exact female penetrance, male:female genetic-carrier ratio, recurrence rate adjusted for mosaicism, anticipation effect, consanguinity association and founder effect are **not known** for POF21. A male carrier is not a “POF21 patient” merely because he has the allele; this is an ovarian phenotype. (vanderschelden2023heterozygoustp63pathogenic pages 4-5, vanderschelden2023heterozygoustp63pathogenic pages 5-7, huang2023tp63gainoffunctionmutations pages 3-5)

The **0.78% (8/1,030)** figure is the fraction of an **ascertained Chinese isolated-POI cohort** explained by functionally supported TP63 variants; it cannot be converted into POF21 prevalence or annual incidence without population-level sampling and a penetrance estimate. The **approximately 3.5% prevalence** cited in the 2024 guideline concerns **non-iatrogenic POI of all causes**, not TP63 disease. Geography and ancestry of published carriers reflect study recruitment, not proven ethnic restriction. No reliable POF21-specific incidence per 100,000, geographical distribution or age-standardized prevalence was found. (huang2023tp63gainoffunctionmutations pages 2-3, panay2024evidencebasedguidelinepremature pages 3-4)

## 10. Diagnosis and differential diagnosis

**Clinical confirmation first.** The **2024 ESHRE/ASRM/IMS/CRE-WHiRL guideline** recommends investigating menstrual irregularity or spontaneous amenorrhea for **at least four months** plus **one FSH result >25 IU/L** before age 40; repeat FSH after **4–6 weeks** if uncertain. Exclude pregnancy, consider hormonal contraception’s effect on FSH and menstrual patterns, and use low estradiol as corroboration rather than a stand-alone diagnostic criterion. **AMH is not the primary diagnostic test**; it can help clarify an inconclusive FSH result. Ultrasound can document small ovaries or antral follicles and pelvic anatomy, while DXA assesses complications. Ovarian biopsy, electrophysiology, liquid biopsy and specialized omics are **not established routine POF21 diagnostic tests**. (panay2024evidencebasedguidelinepremature pages 3-4, panay2024evidencebasedguidelinepremature pages 4-6, vanderschelden2023heterozygoustp63pathogenic pages 2-4)

**Establishing molecular etiology.** After consent and genetic counselling, perform **chromosomal analysis** and a **specific FMR1 premutation assay** in non-iatrogenic POI. A next-generation-sequencing POI panel or exome may then detect TP63 single-nucleotide and splice-site variants; assess copy number when supported, verify findings and familial segregation, specify transcript, and classify each allele using current ACMG/AMP evidence. A focused TP63 test is reasonable when a familial allele or convincing TP63 spectrum features are already known. **Exome/panel sequencing does not substitute for FMR1 repeat testing**, and ordinary karyotyping or a normal CMA does not rule out the reported small TP63 deletion. Whole-genome sequencing may help resolve undetected structural or noncoding lesions but has no demonstrated POF21-specific diagnostic yield; FISH, mitochondrial-DNA and other repeat-expansion assays are targeted tests when a *different* diagnosis is suspected. (panay2024evidencebasedguidelinepremature pages 4-6, vanderschelden2023heterozygoustp63pathogenic pages 4-5, vogt2024improvingdiagnosticprecision pages 1-2)

A 2024-published prospective study of **100 unselected newly diagnosed POI cases** increased potential etiologic identification from **11% to 41%** by adding expanded genetic and autoantibody assessment. It found chromosomal abnormalities in **8%**, FMR1 premutations in **3%**, POI-related genetic variants in **16%** and autoimmune POI in **3%**, plus **11% VUS**; none of these percentages is the yield of *TP63 testing alone*. The guideline recommends **21-hydroxylase antibodies** when the POI cause is unknown, TSH at diagnosis and periodically thereafter, but not routine anti-ovarian antibodies or thyroid-peroxidase-antibody screening for all. (vogt2024improvingdiagnosticprecision pages 1-2, panay2024evidencebasedguidelinepremature pages 4-6)

Differential diagnoses include pregnancy; functional hypothalamic amenorrhea or other hypothalamic–pituitary causes; thyroid disease and hyperprolactinemia; FMR1-related POI; Turner or other chromosomal conditions; autoimmune oophoritis; and iatrogenic ovarian injury. High FSH together with menstrual loss favors *primary ovarian* dysfunction, while genomic and clinical assessment distinguishes its cause. **Cascade testing** is appropriate when a clinically meaningful TP63 allele is established; population/newborn POF21 screening is not established. (panay2024evidencebasedguidelinepremature pages 3-4, panay2024evidencebasedguidelinepremature pages 4-6, panay2024evidencebasedguidelinepremature pages 6-7)

## 11. Outcomes and prognosis

For confirmed POF21, the major demonstrated outcomes are impaired fertility and estrogen-deficient ovarian function; **5-/10-year survival, life expectancy, mortality and spontaneous-conception probabilities specific to TP63 carriers are unavailable**. In POI overall, intermittent activity and natural pregnancy remain possible, so “failure” should not be treated as proof of permanent sterility. No TP63 variant, AMH threshold or FSH value has been validated as a patient-level prediction model for recovery or live birth. (panay2024evidencebasedguidelinepremature pages 6-7, huang2023tp63gainoffunctionmutations pages 2-3, vincent2026prematureovarianinsufficiency pages 22-24)

**General-POI prognostic context, not a TP63 estimate:** a 2024 Australian **POI/early-menopause combined** cohort found adjusted odds ratios of **1.37 (95% CI 1.07–1.77) for osteoporosis** and **1.45 (1.15–1.81) for fracture**, versus menopause at 45 or older; hormone therapy started by cohort entry was associated with lower odds of osteoporosis/fracture, **OR 0.65 (0.45–0.96)**. The study could not separate POI from menopause at 40–44 or assess genetic causes. The guideline additionally identifies cardiovascular, cognitive, sexual and psychosocial risks in POI generally and recommends therapy and long-term review; it does not quantify their risk for POF21. Quality-of-life or disability scores measured specifically in a representative TP63 cohort were not identified. (jones2024bonehealthin pages 1-2, panay2024evidencebasedguidelinepremature pages 7-8, panay2024evidencebasedguidelinepremature pages 8-9)

## 12. Treatment and current implementation

**No therapy has been demonstrated to reverse a pathogenic TP63 allele or rebuild a depleted follicle pool.** Management follows evidence-based POI care, individualized to pubertal stage, anatomy, fertility goals and contraindications. The 2024 guideline recommends **systemic estrogen replacement until the usual age of menopause**, including for prevention of complications even without prominent symptoms. For bone health it suggests **at least 2 mg oral estradiol daily or 100 μg transdermal estradiol daily**, or an equivalent regimen; a person with an intact uterus also needs an appropriately dosed **progestogen** to prevent endometrial hyperplasia/cancer. Pubertal induction requires age-appropriate individualization rather than automatically starting an adolescent on an adult dose. **Replacement therapy is not contraception**; discuss contraception when pregnancy is unwanted. Selection, adverse effects—including bleeding and individual contraindications—and treatment adherence require clinical review; a TP63-specific drug-response or pharmacogenomic adjustment is not established. Named intervention concepts are *systemic estradiol replacement*, *progestogen endometrial protection* and *contraception*, but NCIT and CHEBI CURIEs for these were not verified and are omitted rather than invented. (panay2024evidencebasedguidelinepremature pages 6-7, panay2024evidencebasedguidelinepremature pages 8-9, panay2024evidencebasedguidelinepremature pages 9-12)

**Monitor and support:** obtain DXA at diagnosis when available; with low bone density, repeat according to risk, approximately **every 1–3 years**; with normal bone density and adequate therapy, repeating within **five years** has low apparent value. Address nutrition, calcium/vitamin-D insufficiency when present, weight-bearing activity, smoking, cardiovascular risk, sexual symptoms and psychological health. Record blood pressure, weight and smoking at least annually; obtain lipids and diabetes screening at diagnosis. Offer local vaginal estrogen for genitourinary symptoms when appropriate. These are secondary/tertiary preventive measures, not TP63-directed molecular therapy. (panay2024evidencebasedguidelinepremature pages 6-7, panay2024evidencebasedguidelinepremature pages 7-8, panay2024evidencebasedguidelinepremature pages 8-9)

**Fertility:** discuss early reproductive consultation and, where reserve remains, individually assess feasible fertility preservation; it is often too late once follicles are depleted. **Donor-oocyte assisted reproduction is established**; pregnancy planning must include individualized medical assessment, and donation pregnancies require appropriate obstetric care. The guideline states that **no intervention has reliably increased ovarian activity and natural conception rates** in POI. Estradiol, ATM/CHK2/CK1 inhibition, CLCA2 knockdown, stem cells and ovarian platelet-rich plasma are **not validated genotype-specific fertility restorers**. An illustrative ClinicalTrials.gov study, **[NCT05308342](https://clinicaltrials.gov/study/NCT05308342)**, plans hormone replacement with or without umbilical-cord mesenchymal cells in general POI (estimated n=66; status unconfirmed/unknown in the retrieved record); **[NCT03542708](https://clinicaltrials.gov/study/NCT03542708)** enrolled 34 women for ovarian platelet-rich-plasma injection. Neither recruited on a TP63 genotype, and the consulted records establish **no POF21 efficacy rate**. No POF21-specific approved gene, RNA, cell, immune or targeted treatment, operation, or clinical trial was identified. (panay2024evidencebasedguidelinepremature pages 6-7, NCT05308342 chunk 1, NCT03542708 chunk 1, fan2024tp63truncatingmutation pages 7-9)

## 13. Prevention

**Primary:** inherited POF21 cannot currently be prevented with a vaccine, diet, medicine or immune therapy. Offer variant-informed reproductive/genetic counselling—including discussion of transmission risk, prenatal or preimplantation options where applicable and desired—and avoid preventable gonadotoxic exposures or unnecessary ovarian injury where possible; exposure avoidance has not been proved to stop genetically driven follicle depletion. **Secondary:** identify at-risk relatives through counselling and targeted familial-variant testing; discuss timely reproductive plans and available fertility-preservation options before ovarian reserve is exhausted. **Tertiary:** replace deficient sex steroids when appropriate, address bone and cardiovascular risks and provide psychological and fertility support. There is no established population screening, immunization, antimicrobial prophylaxis or TP63-specific checkpoint-inhibitor prophylaxis. (panay2024evidencebasedguidelinepremature pages 4-6, panay2024evidencebasedguidelinepremature pages 6-7, tuppi2018oocytednadamage pages 1-2)

## 14. Other species and naturally occurring disease

Human cases are clinical evidence; **engineered mice** are comparative mechanistic evidence. Sequence comparisons also involve other vertebrates, but homology does not establish natural illness in those species. No verified naturally occurring TP63-caused POF21 counterpart in a veterinary breed, wild animal, or companion animal, and no breed/VBO entry, animal carrier frequency or zoonotic transmission was identified. Exact NCBITaxon identifiers, nonhuman orthologue NCBI Gene IDs and breed ontology CURIEs were not independently verified, so none is assigned. (vanderschelden2023heterozygoustp63pathogenic pages 4-5, huang2023tp63gainoffunctionmutations pages 3-5)

## 15. Experimental models and limitations

The most informative **heterozygous mouse** model selectively truncates the p63α TID: females have rapidly depleted postnatal oocytes, high FSH, low estradiol and infertility, while males remain fertile and gross skin or systemic metabolic abnormalities were not observed. A second **p.Arg647Cys knock-in** shows a milder phenotype: approximately half the control oocyte number at postnatal day 10, persistence of follicles into adulthood, reduced litter output and impaired oocyte quality. These models reproduce the ovarian direction of effect and a variant-dependent severity gradient, but **mouse postnatal timing cannot be mapped directly onto human pubertal onset**. (huang2023tp63gainoffunctionmutations pages 3-5, huang2023tp63gainoffunctionmutations media de3c4847, huang2023tp63gainoffunctionmutations pages 5-7)

**In-vitro models** include transfected SAOS-2 and 293FT cells, minigene splicing assays, reporter assays and CLCA2 siRNA. They permit tests of variant expression, tetramerization, promoter activity and apoptosis, but do not replicate a human primordial follicle. The opposing p.Arg643Ter result particularly warrants replication in ovarian-relevant systems. Irradiated or chemotherapy-exposed mouse ovaries inform the *normal* DNA-damage checkpoint, not necessarily the natural history of an inherited TP63 variant. No validated patient-derived iPSC, human ovarian organoid, single-cell/spatial model or therapeutic CRISPR screen was identified for POF21. (huang2023tp63gainoffunctionmutations pages 2-3, tuppi2018oocytednadamage pages 1-2, fan2024tp63truncatingmutation pages 7-9, moleri2025atap63alphatruncating pages 1-2)

**Verbatim abstract evidence and publication links.** Huang et al., *Journal of Clinical Investigation*, **1 March 2023**, https://doi.org/10.1172/JCI162315: “**TID-related variants causing constitutive activation of TAp63α lead to POI by inducing oocyte apoptosis**.” Vanderschelden et al., *Journal of Assisted Reproduction and Genetics*, **2023**, https://doi.org/10.1007/s10815-023-02886-w, identified “**two pathogenic heterozygous single nucleotide variants and one novel intragenic copy number alteration**” in three unrelated women. Fan et al., *Journal of Ovarian Research*, **March 2024**, https://doi.org/10.1186/s13048-024-01396-2: “**Silencing CLCA2 ... or inhibiting the ... ATM pathway ... attenuated cell apoptosis**”; this describes a cell experiment, not proven patient therapy. Moleri et al., *Journal of Ovarian Research*, **December 2025**, https://doi.org/10.1186/s13048-025-01881-2: “**stable R643* variant expression increased cell survival following Doxorubicin treatment**,” underscoring that mechanism should not be assigned solely by the variant’s position. The international guideline is Panay et al., *Human Reproduction Open*, **2024**, https://doi.org/10.1093/hropen/hoae065; primary population context includes Jones et al., *Human Reproduction*, **2024**, https://doi.org/10.1093/humrep/deae037. **PMIDs were not available from the consulted records and have deliberately not been fabricated.** (huang2023tp63gainoffunctionmutations pages 1-2, vanderschelden2023heterozygoustp63pathogenic pages 1-2, fan2024tp63truncatingmutation pages 1-2, moleri2025atap63alphatruncating pages 1-2, panay2024evidencebasedguidelinepremature pages 3-4, jones2024bonehealthin pages 1-2)

References

1. (huang2023tp63gainoffunctionmutations pages 1-2): Chengzi Huang, Simin Zhao, Yajuan Yang, T. Guo, Hanni Ke, Xinling Mi, Yingying Qin, Zi-Jiang Chen, and Shidou Zhao. Tp63 gain-of-function mutations cause premature ovarian insufficiency by inducing oocyte apoptosis. The Journal of Clinical Investigation, Mar 2023. URL: https://doi.org/10.1172/jci162315, doi:10.1172/jci162315. This article has 53 citations.

2. (vanderschelden2023heterozygoustp63pathogenic pages 1-2): Rachel K Vanderschelden, Marta Rodriguez-Escriba, Serena H. Chan, Andrea J. Berman, Aleksandar Rajkovic, and Svetlana A. Yatsenko. Heterozygous tp63 pathogenic variants in isolated primary ovarian insufficiency. Journal of Assisted Reproduction and Genetics, 40:2211-2218, Jul 2023. URL: https://doi.org/10.1007/s10815-023-02886-w, doi:10.1007/s10815-023-02886-w. This article has 9 citations and is from a peer-reviewed journal.

3. (panay2024evidencebasedguidelinepremature pages 3-4): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

4. (vanderschelden2023heterozygoustp63pathogenic pages 2-4): Rachel K Vanderschelden, Marta Rodriguez-Escriba, Serena H. Chan, Andrea J. Berman, Aleksandar Rajkovic, and Svetlana A. Yatsenko. Heterozygous tp63 pathogenic variants in isolated primary ovarian insufficiency. Journal of Assisted Reproduction and Genetics, 40:2211-2218, Jul 2023. URL: https://doi.org/10.1007/s10815-023-02886-w, doi:10.1007/s10815-023-02886-w. This article has 9 citations and is from a peer-reviewed journal.

5. (huang2023tp63gainoffunctionmutations pages 2-3): Chengzi Huang, Simin Zhao, Yajuan Yang, T. Guo, Hanni Ke, Xinling Mi, Yingying Qin, Zi-Jiang Chen, and Shidou Zhao. Tp63 gain-of-function mutations cause premature ovarian insufficiency by inducing oocyte apoptosis. The Journal of Clinical Investigation, Mar 2023. URL: https://doi.org/10.1172/jci162315, doi:10.1172/jci162315. This article has 53 citations.

6. (panay2024evidencebasedguidelinepremature pages 4-6): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

7. (vanderschelden2023heterozygoustp63pathogenic pages 4-5): Rachel K Vanderschelden, Marta Rodriguez-Escriba, Serena H. Chan, Andrea J. Berman, Aleksandar Rajkovic, and Svetlana A. Yatsenko. Heterozygous tp63 pathogenic variants in isolated primary ovarian insufficiency. Journal of Assisted Reproduction and Genetics, 40:2211-2218, Jul 2023. URL: https://doi.org/10.1007/s10815-023-02886-w, doi:10.1007/s10815-023-02886-w. This article has 9 citations and is from a peer-reviewed journal.

8. (moleri2025atap63alphatruncating pages 1-2): Silvia Moleri, Sara Casafina, Maria Orietta Borghi, Luca Persani, and Raffaella Rossetti. A tap63alpha truncating variant associated with primary ovarian insufficiency lowers the cellular apoptotic rate. Journal of Ovarian Research, Dec 2025. URL: https://doi.org/10.1186/s13048-025-01881-2, doi:10.1186/s13048-025-01881-2. This article has 0 citations and is from a peer-reviewed journal.

9. (tuppi2018oocytednadamage pages 1-2): Marcel Tuppi, Sebastian Kehrloesser, Daniel W. Coutandin, Valerio Rossi, Laura M. Luh, Alexander Strubel, Katharina Hötte, Meike Hoffmeister, Birgit Schäfer, Tiago De Oliveira, Florian Greten, Ernst H. K. Stelzer, Stefan Knapp, Massimo De Felici, Christian Behrends, Francesca Gioia Klinger, and Volker Dötsch. Oocyte dna damage quality control requires consecutive interplay of chk2 and ck1 to activate p63. Nature Structural & Molecular Biology, 25:261-269, Feb 2018. URL: https://doi.org/10.1038/s41594-018-0035-7, doi:10.1038/s41594-018-0035-7. This article has 181 citations and is from a highest quality peer-reviewed journal.

10. (panay2024evidencebasedguidelinepremature pages 6-7): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

11. (panay2024evidencebasedguidelinepremature pages 7-8): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

12. (panay2024evidencebasedguidelinepremature pages 8-9): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

13. (vincent2026prematureovarianinsufficiency pages 22-24): Amanda J Vincent and Carolyn Ee. Premature ovarian insufficiency diagnosis and management in general practice: a review based on the 2024 international guideline. Australian Journal of General Practice, 55:181-187, Apr 2026. URL: https://doi.org/10.31128/ajgp-09-25-7842, doi:10.31128/ajgp-09-25-7842. This article has 2 citations.

14. (valkna2026allinoneexomesequencing pages 4-6): Anu Valkna, Triin Kikas, Ülle Jakovlev, Oliver Mõttus, Avirup Dutta, Külli Erlang, Margus Punab, Kristiina Rull, and Maris Laan. All-in-one exome sequencing approach for genetic testing of unexplained premature ovarian insufficiency. Human Reproduction Open, Jun 2026. URL: https://doi.org/10.1093/hropen/hoag058, doi:10.1093/hropen/hoag058. This article has 1 citations.

15. (huang2023tp63gainoffunctionmutations pages 3-5): Chengzi Huang, Simin Zhao, Yajuan Yang, T. Guo, Hanni Ke, Xinling Mi, Yingying Qin, Zi-Jiang Chen, and Shidou Zhao. Tp63 gain-of-function mutations cause premature ovarian insufficiency by inducing oocyte apoptosis. The Journal of Clinical Investigation, Mar 2023. URL: https://doi.org/10.1172/jci162315, doi:10.1172/jci162315. This article has 53 citations.

16. (huang2023tp63gainoffunctionmutations pages 5-7): Chengzi Huang, Simin Zhao, Yajuan Yang, T. Guo, Hanni Ke, Xinling Mi, Yingying Qin, Zi-Jiang Chen, and Shidou Zhao. Tp63 gain-of-function mutations cause premature ovarian insufficiency by inducing oocyte apoptosis. The Journal of Clinical Investigation, Mar 2023. URL: https://doi.org/10.1172/jci162315, doi:10.1172/jci162315. This article has 53 citations.

17. (vanderschelden2023heterozygoustp63pathogenic pages 5-7): Rachel K Vanderschelden, Marta Rodriguez-Escriba, Serena H. Chan, Andrea J. Berman, Aleksandar Rajkovic, and Svetlana A. Yatsenko. Heterozygous tp63 pathogenic variants in isolated primary ovarian insufficiency. Journal of Assisted Reproduction and Genetics, 40:2211-2218, Jul 2023. URL: https://doi.org/10.1007/s10815-023-02886-w, doi:10.1007/s10815-023-02886-w. This article has 9 citations and is from a peer-reviewed journal.

18. (fan2024tp63truncatingmutation pages 2-4): Yali Fan, Shuya Chen, Chunfang Chu, Xiaodan Yin, Jing Jin, Lingyan Zhang, Huihui Yan, Zheng Cao, Ruixia Liu, Mingwei Xin, Lin Li, and Chenghong Yin. Tp63 truncating mutation causes increased cell apoptosis and premature ovarian insufficiency by enhanced transcriptional activation of clca2. Journal of Ovarian Research, Mar 2024. URL: https://doi.org/10.1186/s13048-024-01396-2, doi:10.1186/s13048-024-01396-2. This article has 9 citations and is from a peer-reviewed journal.

19. (fan2024tp63truncatingmutation pages 1-2): Yali Fan, Shuya Chen, Chunfang Chu, Xiaodan Yin, Jing Jin, Lingyan Zhang, Huihui Yan, Zheng Cao, Ruixia Liu, Mingwei Xin, Lin Li, and Chenghong Yin. Tp63 truncating mutation causes increased cell apoptosis and premature ovarian insufficiency by enhanced transcriptional activation of clca2. Journal of Ovarian Research, Mar 2024. URL: https://doi.org/10.1186/s13048-024-01396-2, doi:10.1186/s13048-024-01396-2. This article has 9 citations and is from a peer-reviewed journal.

20. (fan2024tp63truncatingmutation pages 9-12): Yali Fan, Shuya Chen, Chunfang Chu, Xiaodan Yin, Jing Jin, Lingyan Zhang, Huihui Yan, Zheng Cao, Ruixia Liu, Mingwei Xin, Lin Li, and Chenghong Yin. Tp63 truncating mutation causes increased cell apoptosis and premature ovarian insufficiency by enhanced transcriptional activation of clca2. Journal of Ovarian Research, Mar 2024. URL: https://doi.org/10.1186/s13048-024-01396-2, doi:10.1186/s13048-024-01396-2. This article has 9 citations and is from a peer-reviewed journal.

21. (fan2024tp63truncatingmutation pages 7-9): Yali Fan, Shuya Chen, Chunfang Chu, Xiaodan Yin, Jing Jin, Lingyan Zhang, Huihui Yan, Zheng Cao, Ruixia Liu, Mingwei Xin, Lin Li, and Chenghong Yin. Tp63 truncating mutation causes increased cell apoptosis and premature ovarian insufficiency by enhanced transcriptional activation of clca2. Journal of Ovarian Research, Mar 2024. URL: https://doi.org/10.1186/s13048-024-01396-2, doi:10.1186/s13048-024-01396-2. This article has 9 citations and is from a peer-reviewed journal.

22. (moleri2025atap63alphatruncating pages 2-4): Silvia Moleri, Sara Casafina, Maria Orietta Borghi, Luca Persani, and Raffaella Rossetti. A tap63alpha truncating variant associated with primary ovarian insufficiency lowers the cellular apoptotic rate. Journal of Ovarian Research, Dec 2025. URL: https://doi.org/10.1186/s13048-025-01881-2, doi:10.1186/s13048-025-01881-2. This article has 0 citations and is from a peer-reviewed journal.

23. (vogt2024improvingdiagnosticprecision pages 1-2): Elinor Chelsom Vogt, Eirik Bratland, Siren Berland, Ragnhild Berentsen, Agnethe Lund, Sigridur Björnsdottir, Eystein Husebye, and Marianne Øksnes. Improving diagnostic precision in primary ovarian insufficiency using comprehensive genetic and autoantibody testing. Human Reproduction (Oxford, England), 39:177-189, Nov 2023. URL: https://doi.org/10.1093/humrep/dead233, doi:10.1093/humrep/dead233. This article has 34 citations.

24. (huang2023tp63gainoffunctionmutations media de3c4847): Chengzi Huang, Simin Zhao, Yajuan Yang, T. Guo, Hanni Ke, Xinling Mi, Yingying Qin, Zi-Jiang Chen, and Shidou Zhao. Tp63 gain-of-function mutations cause premature ovarian insufficiency by inducing oocyte apoptosis. The Journal of Clinical Investigation, Mar 2023. URL: https://doi.org/10.1172/jci162315, doi:10.1172/jci162315. This article has 53 citations.

25. (jones2024bonehealthin pages 1-2): A R Jones, J Enticott, P R Ebeling, G D Mishra, H T Teede, and A J Vincent. Bone health in women with premature ovarian insufficiency/early menopause: a 23-year longitudinal analysis. Human reproduction, 39:1013-1022, Feb 2024. URL: https://doi.org/10.1093/humrep/deae037, doi:10.1093/humrep/deae037. This article has 76 citations and is from a highest quality peer-reviewed journal.

26. (fester2022enhancedproapoptosisgene pages 1-2): Niclas Fester, Elisabeth Zielonka, Jakob Goldmann, Ann-Sophie Frombach, Uta Müller-Kuller, Niklas Gutfreund, Kristina Riegel, Jos G. A. Smits, Enrico Schleiff, Krishnaraj Rajalingam, Huiqing Zhou, Stefan Simm, and Volker Dötsch. Enhanced pro-apoptosis gene signature following the activation of tap63α in oocytes upon γ irradiation. Cell Death &amp; Disease, Mar 2022. URL: https://doi.org/10.1038/s41419-022-04659-2, doi:10.1038/s41419-022-04659-2. This article has 9 citations and is from a peer-reviewed journal.

27. (panay2024evidencebasedguidelinepremature pages 9-12): Nick Panay, Richard A Anderson, Amy Bennie, Marcelle Cedars, Melanie Davies, Carolyn Ee, Claus H Gravholt, Sophia Kalantaridou, Amanda Kallen, Kimberly Q Kim, Micheline Misrahi, Aya Mousa, Rossella E Nappi, Walter A Rocca, Xiangyan Ruan, Helena Teede, Nathalie Vermeulen, Elinor Vogt, Amanda J Vincent, Ladan Yeganeh, Rinky Giri, and Madeline Flanagan. Evidence-based guideline: premature ovarian insufficiency,. Human Reproduction Open, Jan 2024. URL: https://doi.org/10.1093/hropen/hoae065, doi:10.1093/hropen/hoae065. This article has 445 citations.

28. (NCT05308342 chunk 1): Li-jun Ding. Clinical Study of Human Umbilical Cord Mesenchymal Stem Cells in the Treatment of Premature Ovarian Insufficiency. Li-jun Ding. 2019. ClinicalTrials.gov Identifier: NCT05308342

29. (NCT03542708 chunk 1):  Injections of Autologous PRP in Women With Primary Ovarian Insufficiency. Center for Human Reproduction. 2018. ClinicalTrials.gov Identifier: NCT03542708

## Artifacts

- [Edison artifact artifact-00](Premature_Ovarian_Failure_21-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000016 As requested, Figure 4 panels C and D from page 7 are provided. Panel C shows immunofluorescence staining for DDX4 (green) in ovari](Premature_Ovarian_Failure_21-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 3 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008209` (1 mention) - the report calls it "Primary ovarian insufficiency"; HP calls it **Premature ovarian insufficiency**, and lists "Primary ovarian insufficiency" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620311` (2 mentions)

3 of 4 terms resolved to a current term; the rest could not be looked up either way.