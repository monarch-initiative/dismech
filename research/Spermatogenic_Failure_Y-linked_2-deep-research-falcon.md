---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-31T15:32:46.575974'
end_time: '2026-12-31T15:40:07.080192'
duration_seconds: 440.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spermatogenic Failure Y-linked 2
  mondo_id: MONDO:0010767
  category: Mendelian
  causal_genes: USP9Y
  omim_id: OMIM:415000
  synonyms: spermatogenic failure, Y-linked, 2, Y-linked; spermatogenic failure, Y-linked,
    type 2
provider_config:
  trajectory_id: 01dc2324-acde-4aae-a9bd-1ff537feb2e8
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 01dc2324-acde-4aae-a9bd-1ff537feb2e8
trajectory_id: 01dc2324-acde-4aae-a9bd-1ff537feb2e8
answer_status: successful
citation_count: 25
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 1
  not_configured_terms:
  - OMIM:415000
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Spermatogenic_Failure_Y-linked_2-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Spermatogenic_Failure_Y-linked_2-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000015 I have found Figure 2, which illustrates
    the USP9Y deletion breakpoint in the azoospermia factor (AZF) region of the human
    Y chromo'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spermatogenic Failure Y-linked 2
- **MONDO ID:** MONDO:0010767 (if available)
- **Causal gene(s):** USP9Y
- **OMIM:** OMIM:415000
- **Synonyms:** spermatogenic failure, Y-linked, 2, Y-linked; spermatogenic failure, Y-linked, type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spermatogenic Failure Y-linked 2** covering all of the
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

# Disease-characteristics report: Spermatogenic failure, Y-linked, 2

**USP9Y** is the gene associated with spermatogenic failure, Y-linked, 2 (**OMIM:415000**; supplied disease identifier **MONDO:0010767**). The name denotes a proposed Y-linked cause of impaired sperm production, but it must not be interpreted as a uniformly penetrant USP9Y-null disorder. Men lacking all or part of USP9Y have produced sperm and fathered sons naturally. In contrast, a *complete AZFa-region deletion* also removes **DDX3Y** and has a substantially different prognosis. The strongest current knowledge-base annotation is therefore **USP9Y disruption associated with a variable, incompletely established contribution to spermatogenic impairment**, not “USP9Y loss invariably causes azoospermia.” These conclusions derive from published patients and families, experimental models, and aggregate guidelines—not individual electronic health records supplied for this report. (krausz2006naturaltransmissionof pages 1-3, luddi2009spermatogenesisina pages 1-2, sun2025intactspermatogenesisin pages 1-2, krausz2023eaaemqnbestpractice pages 5-6)

**Evidence convention.** “Human” below denotes a clinical or family observation; “mouse” denotes experimental evidence. Counts from infertility clinics are not population prevalence. Publication years and links for the principal sources appear in §15. No HPO, GO, CL, UBERON, CHEBI, NCIT, HGNC, or NCBITaxon *identifiers* were verified in the retrieved material; relevant concepts are named without invented ontology CURIEs. The MONDO identifier above was provided in the question, rather than independently verified against a live ontology record.

## 1. Disease information

The characteristic clinical concern is reduced male reproductive capacity associated with abnormal spermatogenesis or semen parameters in a carrier of a USP9Y lesion. Alternative names include *spermatogenic failure, Y-linked, type 2* and *spermatogenic failure, Y-linked 2*; **DFFRY** is an older *gene* name, not a separate disease. USP9Y resides in the approximately 792-kb AZFa interval on Yq together with DDX3Y. An AZFa-marker deletion does not, by itself, specify whether either gene is absent. (luddi2009spermatogenesisina pages 1-2, krausz2023eaaemqnbestpractice pages 5-6)

The disease-specific OMIM number and supplied MONDO identifier are available above. A **distinct, disease-specific** Orphanet designation, ICD-10/ICD-11 code, or MeSH descriptor was not established from the retrieved evidence; generic codes for male infertility or azoospermia should not be represented as unique identifiers for OMIM:415000.

## 2. Etiology: causal, risk, protective, and environmental factors

**Genetic evidence.** Reported lesions include a historical de novo four-base-pair USP9Y splice-donor deletion in an azoospermic man; two different, naturally transmitted partial USP9Y-region deletions; a complete gene deletion in a sperm-producing man; and a later reported stop-gain variant. Their discordant phenotypes prevent a simple assertion that a predicted loss-of-function allele is, on its own, sufficient for infertility. DDX3Y involvement, deletion boundaries, and other causes of infertility must be evaluated independently. (nuti2008genepolymorphismsmutationsrelevant pages 5-6, krausz2006naturaltransmissionof pages 3-4, luddi2009spermatogenesisina pages 2-4, batiha2022screeningbysinglemolecule pages 5-6, sun2025intactspermatogenesisin pages 1-2)

**Potential modifiers—not established protective alleles.** Investigators proposed genetic background, the X-linked paralogue USP9X, other Y genes, the reproductive status of the partner, and other testicular disease as explanations for variable fertility. No specific human USP9X protective variant, quantified gene–environment interaction, or USP9Y-specific protective diet or medication was demonstrated. In the 2025 obstructive-azoospermia case, a homozygous **CFTR TG12-5T** finding and congenital bilateral absence of the vas deferens supplied an alternative explanation for absent sperm in semen despite preserved production in the testis. (krausz2006naturaltransmissionof pages 5-6, sun2025intactspermatogenesisin pages 1-2)

Smoking, heat, gonadotoxic therapy, environmental toxicants, infection, and lifestyle can matter in *general* male-infertility assessment, but the retrieved studies do not identify any as a verified cause, protector, or effect modifier **specific to USP9Y-linked disease**. Nor does a Y-linked genetic association imply that this condition is infectious or environmentally acquired. (panel2024diagnosisandtreatment pages 5-6, krausz2006naturaltransmissionof pages 5-6)

## 3. Phenotypes and their evidential limits

- **Male subfertility/infertility—clinical reproductive outcome.** Typically recognized during an adult fertility evaluation; severity ranges from spontaneous fatherhood to requiring assisted reproduction. Natural conception occurred in carriers of partial deletions, so infertility frequency and penetrance cannot be calculated from selected case reports. The main documented life impact is impaired ability to conceive; disease-specific EQ-5D, SF-36, or PROMIS measurements were not found. Suggested *HPO concepts for later identifier verification*: male infertility and subfertility. (krausz2006naturaltransmissionof pages 1-3, krausz2006naturaltransmissionof pages 4-5, luddi2009spermatogenesisina pages 1-2)
- **Oligozoospermia, impaired motility, abnormal morphology—semen laboratory findings.** In one 2006 proband, concentration was **14 million/mL**, progressive motility **15%**, and morphologically normal forms **20%**. In the second, repeated concentrations ranged from **1.4 to 18 million/mL**, progressive motility **2–18%**, and normal forms **1–4%**. Neither individual required a medically indicated testicular biopsy. These are observations, not phenotype frequencies or a proven progressive sequence. Suggested HPO concepts: oligozoospermia, asthenozoospermia, and teratozoospermia; identifiers require verification. (krausz2006naturaltransmissionof pages 6-9, krausz2006naturaltransmissionof pages 3-4)
- **Azoospermia—semen laboratory finding.** The historically reported splice-site case and a later sequencing-panel carrier had azoospermia; isolated USP9Y loss does **not** consistently produce it. In particular, the azoospermia reported with USP9Y deletion in 2025 was **obstructive**, accompanying absent vasa deferentia and intact testicular spermatogenesis; it must not be assigned as a USP9Y-driven sperm-production phenotype. Suggested HPO concept: azoospermia, subject to identifier verification. (nuti2008genepolymorphismsmutationsrelevant pages 5-6, batiha2022screeningbysinglemolecule pages 5-6, sun2025intactspermatogenesisin pages 1-2)
- **Hypospermatogenesis or focal maturation impairment—testicular histopathology.** Historical single-gene reports described reduced germ-cell production and occasional tubules containing only premeiotic or meiotic cells. **Uniform Sertoli-cell-only histology is associated with complete, multigene AZFa deletion**, not established for isolated USP9Y loss. Suggested HPO concepts: hypospermatogenesis and spermatogenic arrest, if their exact ontology labels can be validated. (krausz2006naturaltransmissionof pages 1-3, nuti2008genepolymorphismsmutationsrelevant pages 5-6, krausz2023eaaemqnbestpractice pages 5-6)
- **Preserved sperm production—important counterphenotype.** A man with an entire-USP9Y deletion had **54–66 million sperm/mL**, mean **330 million per ejaculate**, and progressive motility **28–34%**; his father and brother carried the deletion but did not provide semen specimens. A later marker-defined partial-deletion carrier also had essentially normal concentration and motility. These observations make any estimate that azoospermia occurs in “all” carriers untenable. (luddi2009spermatogenesisina pages 2-4, alksere2019caseofinherited pages 1-2)

No characteristic behavioral syndrome, neonatal manifestations, episodic symptoms, or USP9Y-specific extratesticular phenotype is established by these cases. A miscarriage or failed pregnancy in a reported couple should not automatically be classified as a direct manifestation of the man's USP9Y deletion. (krausz2006naturaltransmissionof pages 5-6, zhao2025afamilywith pages 1-2)

## 4. Genetic and molecular information

**Causal-gene annotation:** USP9Y, Y-linked ubiquitin-specific peptidase 9; DDX3Y is a **different gene** within the same AZFa region and must not be silently added as an alternative name for OMIM:415000. The molecular classes actually reported include an intragenic splice-donor deletion, deletion of the 3′ portion of USP9Y, a promoter/5′-portion deletion, complete gene loss, and a proposed stop-gain. Krausz and colleagues mapped **31,925-bp** and **389,404-bp** lesions in separate families, retaining DDX3Y; Luddi and colleagues mapped a **513,594-bp** deletion encompassing the entire USP9Y gene. The latter's publication includes a breakpoint schematic and sequence alignment; it does **not** show DDX3Y loss. (krausz2006naturaltransmissionof pages 1-3, krausz2006naturaltransmissionof pages 3-4, luddi2009spermatogenesisina pages 2-4, luddi2009spermatogenesisina media 12b2dfb0)

In a study published online in **2021**, targeted sequencing of **69** azoospermic Jordanian men identified **USP9Y c.6537T>A**, reported to introduce a premature stop codon. Its authors called it pathogenic, but inheritance was unknown and a single case without demonstrated functional consequences cannot independently establish disease-wide penetrance or a universal ACMG/ClinVar classification. The study initially described **142** eligible men but sequenced a smaller analyzed subset; the two denominators should not be interchanged. No reliable, variant-specific population allele frequency or accession was verified here. (batiha2022screeningbysinglemolecule pages 5-6, batiha2022screeningbysinglemolecule pages 3-4)

These reported variants are constitutional/Y-chromosome findings where transmitted or detected in blood; there is **no evidence that somatic mutation is the usual mechanism**. No human disease-specific modifier allele, validated methylation signature, histone-modification lesion, recurrent founder allele, or cytogenetically visible translocation was established. Conventional karyotyping can be normal despite a small Y deletion: the complete-USP9Y-deletion proband had **46,XY**. (luddi2009spermatogenesisina pages 2-4, krausz2006naturaltransmissionof pages 5-6)

**Recent genetic context.** A 2025 report described a **384.9-kb** deletion that removed USP9Y while retaining DDX3Y in an azoospermic man, his fertile brother, and their father; the proband's **CFTR-associated obstruction** was demonstrably separate from his preserved spermatogenesis. Another 2025 father–son study included a **30.6-kb AZFa-marker-region** deletion *and* partial AZFc deletions: it is **not** an isolated USP9Y genotype and cannot establish this entry's penetrance. (sun2025intactspermatogenesisin pages 1-2, zhao2025afamilywith pages 1-2)

The following primary-human observations summarize why deletion extent and the cause of azoospermia must be recorded together:

| Report/date | USP9Y-region lesion | Clinical phenotype | Causality qualification |
|---|---|---|---|
| Sun et al., 1999 | De novo 4-bp splice-donor deletion causing abnormal splicing and predicted protein truncation | One azoospermic man; secondary sources describe hypospermatogenesis with occasional tubules containing only premeiotic or meiotic germ cells | Historical index case supporting association, but single-patient evidence cannot establish penetrance or prove that isolated USP9Y loss is sufficient; details here are from secondary discussion because the primary report was unavailable (nuti2008genepolymorphismsmutationsrelevant pages 5-6, krausz2006naturaltransmissionof pages 5-6) |
| Krausz et al., 2006 | Two different partial deletions: 31,925 bp, removing USP9Y from intron 33 through its distal end; and 389,404 bp, removing the promoter/5′ region through intron 28 while retaining DDX3Y | Two unrelated probands had moderate/mild oligoasthenoteratozoospermia. The 31,925-bp lesion segregated through a family with spontaneous father-to-son transmission; the 389,404-bp lesion was transmitted naturally to a son. Two cases were found among 995 selected infertile men without complete AZF deletions | Strong evidence against complete penetrance or an essential USP9Y role. The reported 2/995 is a frequency in an ascertained infertility cohort—not population prevalence—and relatives’ fertility shows compatibility with natural conception (krausz2006naturaltransmissionof pages 1-3, krausz2006naturaltransmissionof pages 3-4, krausz2006naturaltransmissionof pages 4-5, krausz2006naturaltransmissionof pages 6-9) |
| Luddi et al., 2009 | 513,594-bp deletion removing the entire USP9Y gene while sparing DDX3Y; also present in the proband’s father and brother | Proband had 54–66 million sperm/mL, mean 330 million sperm per ejaculate, mildly reduced progressive motility of 28–34%, and otherwise largely normal semen characteristics; father and brother did not provide semen samples | Direct evidence that complete USP9Y absence can coexist with sperm production and familial transmission; argues strongly against USP9Y being obligatorily required for human spermatogenesis, although relatives’ semen phenotypes remain unknown (luddi2009spermatogenesisina pages 1-2, luddi2009spermatogenesisina pages 2-4) |
| Alksere et al., 2019 | Inherited partial AZFa deletion removing the noncoding/5′ portion of USP9Y while leaving its 3′ marker and DDX3Y intact; exact breakpoints were not mapped | A 31-year-old man had essentially normal semen concentration and motility, 4% normal morphology, and 13% sperm-DNA fragmentation; the same marker-defined deletion was present in his father | Supports a benign or low-effect interpretation for this particular inherited partial deletion, but incomplete breakpoint mapping limits variant-level conclusions (alksere2019caseofinherited pages 1-2, alksere2019caseofinherited pages 2-4) |
| Batiha et al., published online 2021 | Hemizygous USP9Y c.6537T>A, predicted to introduce a premature stop codon; inheritance unknown | One carrier among 69 sequenced azoospermic Jordanian men | Authors classified the variant as pathogenic, but evidence is a single case without segregation or reported functional validation; the classification should not be treated as independently established causality or penetrance (batiha2022screeningbysinglemolecule pages 5-6, batiha2022screeningbysinglemolecule pages 3-4) |
| Sun et al., 2025 | 384.9-kb partial AZFa deletion removing USP9Y but retaining DDX3Y; present in the proband, fertile brother, and father; proband also had homozygous CFTR TG12-5T | Azoospermia was obstructive because of congenital bilateral absence of the vas deferens; hormones were normal, and micro-TESE, histology, and immunofluorescence showed intact spermatogenesis | Particularly strong counterevidence to attributing this patient’s azoospermia to USP9Y: the reproductive-tract obstruction was CFTR-associated, while testicular sperm production was preserved (sun2025intactspermatogenesisin pages 1-2) |
| Zhao et al., 2025 | Familial 30.6-kb AZFa-region sY86 deletion plus different 1.3- and 1.6-Mb partial AZFc deletions in father and son | Father and son showed preserved fertility/normal sperm motility; the son had two failed pregnancies and a high proportion of sperm-head defects | Not an isolated USP9Y observation because AZFc was also deleted; useful mainly as evidence that an isolated STS-marker result cannot define gene content or predict spermatogenesis without deletion-extension analysis (zhao2025afamilywith pages 1-2) |


*Table: Case-level evidence shows highly variable reproductive phenotypes after USP9Y disruption, including natural transmission and intact spermatogenesis. The table separates isolated or predominantly USP9Y lesions from confounded regional deletions and qualifies the strength of causal inference.*

## 5. Environmental and lifestyle information

There is no demonstrated USP9Y-specific toxin, radiation dose, dietary exposure, infectious agent, or occupational exposure associated with OMIM:415000 in the retrieved primary reports. Assessing potentially modifiable causes of male infertility remains appropriate **alongside**, not instead of, investigating the genotype. Avoiding medically unnecessary gonadotoxic exposure and discussing fertility preservation before chemotherapy or radiation are general guideline-based measures; they do not prevent inheritance or reverse an existing USP9Y deletion. (panel2024diagnosisandtreatment pages 5-6, krausz2006naturaltransmissionof pages 5-6)

## 6. Mechanism/pathophysiology

**Ordered causal chain—each inferential step is marked.**

1. A constitutional USP9Y splice-disrupting, truncating, or gene-deleting lesion **leads to** loss or alteration of USP9Y transcript/protein; the transcript effect was directly examined for one 2006 partial deletion, while the precise protein effect varies by lesion. (krausz2006naturaltransmissionof pages 3-4, krausz2006naturaltransmissionof pages 1-3)
2. Reduced USP9Y deubiquitinating capacity **may lead to** altered germ-cell ubiquitin/protein homeostasis; this proposed intermediate is **inferred**, not a demonstrated USP9Y-specific substrate-to-phenotype pathway in affected human testes. (luddi2009spermatogenesisina pages 1-2, krausz2006naturaltransmissionof pages 5-6)
3. **Branch A, susceptible background:** that putative molecular disturbance **may lead to** inefficient germ-cell development or sperm output (**inferred causal link**), **resulting in** observed oligozoospermia, altered motility/morphology, or, in selected cases, azoospermia. The precise vulnerable germ-cell stage is unresolved. (krausz2006naturaltransmissionof pages 6-9, nuti2008genepolymorphismsmutationsrelevant pages 5-6)
4. **Branch B, preserved function:** residual and/or parallel pathways **may lead to** sufficient spermatogenesis despite absent USP9Y (**compensation is inferred**), **resulting in** normal-range sperm concentration or natural fatherhood. USP9X buffering is a hypothesis, not a proven protective mechanism in human carriers. (luddi2009spermatogenesisina pages 2-4, krausz2006naturaltransmissionof pages 4-5, krausz2006naturaltransmissionof pages 5-6)
5. **Separate multigene branch:** deletion of complete AZFa **leads to** loss of USP9Y **and DDX3Y**, **resulting in** a characteristic severe germ-cell-depletion/Sertoli-cell-only presentation; attributing that phenotype specifically to USP9Y is unjustified. (krausz2023eaaemqnbestpractice pages 5-6, krausz2023eaaemqnbestpractice pages 6-7)
6. **Separate non-spermatogenic branch:** a CFTR-related congenital absence of the vasa deferentia **leads to** obstruction, **resulting in** an azoospermic ejaculate **despite** intact testicular sperm production; a coexisting USP9Y deletion does not make this production failure. (sun2025intactspermatogenesisin pages 1-2)

**Cell types and pathways.** Germ cells within seminiferous tubules—spermatogonia, spermatocytes, spermatids, and their spermatozoa—are the relevant developmental sequence; Sertoli cells provide the tissue context. USP9Y's proposed biochemical function is deubiquitination, not a demonstrated disease-specific Wnt, MAPK, PI3K–AKT, or mTOR cascade. In a **mouse Usp9x**, rather than Usp9y, germ-cell conditional knockout, early spermatocytes underwent apoptosis and males were infertile; this supports relevance of related deubiquitinases to germ-cell biology but does **not** demonstrate the same lesion or pathway in USP9Y-deficient humans. No specific USP9Y-disease metabolomic, lipidomic, immune, fibrosis, oxidative-stress, spatial-transcriptomic, or human single-cell causal signature was established. Suggested GO concepts for *later identifier lookup*: spermatogenesis, protein deubiquitination, and ubiquitin-specific protease activity; suggested CL concepts: spermatogonium, spermatocyte, spermatid, Sertoli cell, and Leydig cell. (kishi2017spermatogonialdeubiquitinaseusp9x pages 1-2, subrini2025systematicidentificationof pages 1-2, subrini2025systematicidentificationof pages 4-6)

**2025 functional-genomics update.** A **13-Y-deletant mouse** investigation found that isolated *Usp9y* deletion did not measurably impair mating-derived offspring, testicular histology, sperm counts, morphology, motility, or IVF performance under its tested conditions. Combined *Usp9y/Uty/Ddx3y*-region deletion produced deficits not seen after isolated *Usp9y* deletion. Bulk and single-nucleus testis RNA-seq identified broader responses to Y-gene deletions, including somatic-cell transcriptional changes in the multigene model; these results must not be relabeled as a validated human USP9Y-specific biomarker or a direct proof of USP9X compensation. (subrini2025systematicidentificationof pages 1-2, subrini2025systematicidentificationof pages 2-4, subrini2025systematicidentificationof pages 4-6)

## 7. Anatomical structures affected

The **primary organ** for a bona fide sperm-production phenotype is the testis, particularly the seminiferous epithelium and its developing germ cells; ejaculated sperm are the readily measured output. The **vas deferens** belongs in the differential diagnosis of obstructive azoospermia, **not** as an established direct target of USP9Y deficiency. No reproducible heart, brain, immune, or other organ injury attributable to isolated USP9Y loss was documented. The biochemical proposal concerns ubiquitinated proteins in cells, but a disease-specific nuclear, cytoplasmic, mitochondrial, or other subcellular lesion has not been established. The paired testes are evaluated bilaterally; there is no documented USP9Y-specific unilateral or lateralized pattern. Suggested UBERON concepts for later verification: testis, seminiferous tubule, and vas deferens; suggested GO cellular-component concepts should await evidence of the actual disease-relevant compartment. (krausz2006naturaltransmissionof pages 1-3, sun2025intactspermatogenesisin pages 1-2, kishi2017spermatogonialdeubiquitinaseusp9x pages 1-2)

## 8. Temporal development

The genomic lesion is constitutional when inherited, but its **clinical consequence is usually noticed during reproductive-age evaluation**, not necessarily at birth. Published probands include adults in their early thirties and a 42-year-old undergoing infertility evaluation. No validated neonatal presentation, stereotyped early/intermediate/end stage, rate of decline, spontaneous-remission rate, or lifelong longitudinal semen trajectory exists for isolated USP9Y loss. One 2006 proband had varying serial sperm counts; those observations alone do not demonstrate inevitable progression. The practical intervention window is before planned conception or assisted reproduction, when semen evaluation, deletion mapping, and counseling can affect decisions. (luddi2009spermatogenesisina pages 1-2, sun2025intactspermatogenesisin pages 1-2, krausz2006naturaltransmissionof pages 6-9, panel2024diagnosisandtreatment pages 3-5)

## 9. Inheritance and population epidemiology

The lesion is on the male-specific Y chromosome and can pass **father to son**; whether the son develops poor sperm production is a separate question. Krausz and colleagues documented natural transmission in two pedigrees, and later reports found familial USP9Y-region deletion with preserved sperm production. Thus **complete penetrance is contradicted**; numerical penetrance, variant-class-specific expressivity, anticipation, a founder effect, and a population carrier frequency have not been established. Maternal transmission of a Y-linked lesion is not expected, and standard autosomal-recessive carrier/consanguinity calculations do not apply. (krausz2006naturaltransmissionof pages 4-5, luddi2009spermatogenesisina pages 2-4, sun2025intactspermatogenesisin pages 1-2, alksere2019caseofinherited pages 1-2)

In an ascertained cohort, **2 of 995** infertility referrals without complete AZF deletions carried the partial gene-specific deletions studied in 2006 (**0.2%**); **0 of 350** screened normospermic controls had the tested gene-specific deletions. These figures are neither incidence nor prevalence of OMIM:415000. Likewise, aggregate percentages for **all** AZF deletions cannot be substituted for isolated USP9Y disease. No validated cases-per-100,000 estimate, geographic distribution, age distribution, or ethnicity-specific penetrance for this entry was found. Reported individuals with the clinical manifestation were male, consistent with the Y-linked substrate; the disease-specific male:female ratio is not meaningful as a conventional two-sex incidence comparison. (krausz2006naturaltransmissionof pages 3-4, krausz2023eaaemqnbestpractice pages 5-6)

## 10. Diagnostics

**Clinical sequence.** Obtain reproductive and medical histories, physical examination including testes and palpable vasa, and repeated semen analyses when warranted. Assess sperm concentration, total number, motility and morphology; use FSH/testosterone and testicular volume to help evaluate impaired production versus obstruction. Low semen volume, acidic semen, absent vasa, and normal testicular sperm production favor an obstructive diagnosis such as the reported CFTR-associated case. Histology may show reduced germ cells in a selected patient, but routine diagnostic biopsy is **not** recommended solely to distinguish obstructive from nonobstructive azoospermia. Scrotal ultrasound and pelvic imaging are guided by indications rather than routine use; electrophysiology is not part of the established work-up. (panel2024diagnosisandtreatment pages 3-5, sun2025intactspermatogenesisin pages 1-2, nuti2008genepolymorphismsmutationsrelevant pages 5-6)

**Genetic sequence.** The **2024-amended AUA/ASRM** guideline recommends karyotyping for primary infertility with azoospermia or sperm concentration **<5 million/mL** together with elevated FSH, testicular atrophy, or impaired production; it recommends Y-microdeletion testing with azoospermia or **≤1 million/mL** under the stated production-failure conditions. It recommends **CFTR testing, including the 5T allele, for vasal agenesis or idiopathic obstructive azoospermia**. These are *male-infertility guideline indications*, not criteria that alone establish OMIM:415000. (panel2024diagnosisandtreatment pages 3-5)

The **EAA/EMQN “State of the art 2023”** guidance, published online in 2023 and in *Andrology* in **March 2024**, specifies multiplex sequence-tagged-site PCR followed by **deletion-extension/breakpoint analysis**. Updated sY84 primer guidance and the **sY1064** preferred AZFa extension marker matter because sY84/sY86 status does not prove loss of DDX3Y or predict the phenotype of a complete AZFa deletion. An isolated intragenic point variant may escape routine STS deletion testing. Targeted sequencing, an appropriately validated infertility panel, or WES/WGS may be considered in unresolved severe cases, with explicit attention to Y-chromosome coverage and structural-variant confirmation; none is validated here as a universal standalone USP9Y diagnostic assay. Karyotyping cannot reliably define a small intragenic deletion; chromosomal microarray, FISH, RNA sequencing, proteomics, liquid biopsy, mitochondrial testing, and repeat-expansion assays have **no established routine role specifically for this entry**. (krausz2023eaaemqnbestpractice pages 1-3, krausz2023eaaemqnbestpractice pages 5-6, krausz2006naturaltransmissionof pages 3-4, panel2024diagnosisandtreatment pages 3-5)

**Key differential:** complete AZFa loss of USP9Y **and** DDX3Y, other AZF deletions, Klinefelter syndrome, non-Y causes of nonobstructive azoospermia, and **CFTR-associated obstruction**. Genetic counseling should follow the **mapped deletion and clinical phenotype**, not merely an absent AZFa STS signal. (krausz2023eaaemqnbestpractice pages 5-6, sun2025intactspermatogenesisin pages 1-2, krausz2023eaaemqnbestpractice pages 6-7)

## 11. Outcome and prognosis

Prognosis concerns **sperm availability and reproductive options**, not an established disease-specific mortality hazard. Complete USP9Y loss has coexisted with a normal-range sperm concentration; other carriers have had impaired semen parameters. Neither a carrier's chance of fatherhood nor surgical sperm-retrieval probability can be responsibly derived from these few cases. Conversely, EAA/EMQN reports **no recorded successful testicular sperm extraction in men with *complete* AZFa deletions**; that unfavorable estimate **must not** be transferred to an isolated USP9Y deletion. Disease-specific survival rates, life-expectancy reduction, mortality, standardized disability measures, and validated prognostic biomarkers are unavailable. The main possible morbidity is difficulty conceiving and its associated personal/couple impact, which has not been quantified specifically for this genotype. (luddi2009spermatogenesisina pages 2-4, krausz2006naturaltransmissionof pages 4-5, krausz2023eaaemqnbestpractice pages 6-7)

## 12. Treatment and implementation

There is **no validated USP9Y-restoring drug, gene therapy, RNA therapy, stem-cell treatment, or immunotherapy** and no identified clinical trial treating a molecularly confirmed USP9Y condition. Care follows the actual fertility phenotype: semen-based counseling and assisted reproduction when sperm are available; for appropriate men with nonobstructive azoospermia, the AUA/ASRM guideline recommends **microdissection testicular sperm extraction (micro-TESE)**, potentially followed by **intracytoplasmic sperm injection (ICSI)**. In obstructive azoospermia, sperm may instead be retrieved from the testis or epididymis; this is relevant to the **CFTR/vasal-agenesis** case, not a treatment for a USP9Y-mediated testicular defect. The 2025 case demonstrated retrieved testicular sperm but is a single, confounded example, not a USP9Y-specific success rate. (panel2024diagnosisandtreatment pages 3-5, sun2025intactspermatogenesisin pages 1-2)

Treat documented additional causes on their own merits. In particular, gonadotropin-based treatment for hypogonadotropic hypogonadism, or hormone-directed treatment for selected men with low testosterone, **does not repair USP9Y**; exogenous testosterone should not be prescribed to someone pursuing fertility under the cited guideline. The guideline considers evidence for supplements of questionable clinical utility. There are no substantiated disease-specific response rates, drug adverse-event data, or pharmacogenomic rules. Suggested NCIT intervention *concepts* requiring identifier verification: semen analysis, genetic counseling, sperm retrieval, micro-TESE, in vitro fertilization, and ICSI. (panel2024diagnosisandtreatment pages 3-5, panel2024diagnosisandtreatment pages 5-6)

## 13. Prevention and counseling

A constitutional deletion cannot be prevented by vaccination, prophylactic drugs, diet, or lifestyle changes. There is no indicated USP9Y-specific newborn or population-wide carrier-screening program. **Secondary prevention** consists of accurately identifying production failure versus obstruction, mapping a detected Y deletion, and testing in the guideline-defined infertility setting; **tertiary prevention** includes access to reproductive counseling and appropriate fertility preservation/assisted reproduction. Before ICSI, discuss the possibility of transmitting a Y-linked deletion to a son **without claiming that the son is certain to be infertile**. Relatives can be assessed when a transmitted partial deletion is clinically relevant; donor sperm or other family-building options may be discussed as appropriate. General avoidance of gonadotoxic therapy when possible, or sperm banking before required treatment, protects fertility but does not prevent the USP9Y genotype. No vaccine, antimicrobial prophylaxis, or environmental public-health program is specific to the condition. (krausz2023eaaemqnbestpractice pages 6-7, krausz2006naturaltransmissionof pages 4-5, panel2024diagnosisandtreatment pages 5-6)

## 14. Other species and naturally occurring disease

The evidence concerns human patients and experimentally studied mice; a **naturally occurring veterinary disorder equivalent to human OMIM:415000**, affected breed, breed-ontology term, and cross-species transmission were not demonstrated. Comparative primate sequence analyses documented multiple gene-disrupting changes in chimpanzee USP9Y, consistent with substantial evolutionary divergence, but genomic disruption alone is **not** a clinically characterized chimpanzee infertility syndrome. The condition is genetic, not zoonotic. NCBI Taxon and orthologous NCBI Gene accession numbers were not verified and are intentionally omitted. (perry2006theevolutionaryhistory pages 1-2, subrini2025systematicidentificationof pages 1-2)

## 15. Model organisms, evidence quotations, and source register

**Experimental models.** In **2025**, Subrini and colleagues generated **13 mouse Y-deletant models**, including a CRISPR-derived complete-coding-region *Usp9y* single-gene deletion and a **multigene** AZFa-region model. The *Usp9y*-only males fathered offspring without detected impairment across the study's reproductive assays; multigene deletants developed abnormalities absent from the single-gene model. This is useful for testing gene interactions and testis transcriptomes, but even the multigene mouse model retained some sperm production, unlike the characteristic human complete-AZFa phenotype. A **2017 germ-cell-specific *Usp9x*** knockout caused early-spermatocyte apoptosis and infertility; it is an informative **paralogue experiment, not a USP9Y knockout or proof of a human rescue pathway**. No validated USP9Y-patient-derived organoid, iPSC, CRISPR therapeutic screen, or spatial human disease atlas was identified. (subrini2025systematicidentificationof pages 1-2, subrini2025systematicidentificationof pages 2-4, kishi2017spermatogonialdeubiquitinaseusp9x pages 1-2)

**Short exact abstract quotations and their scope:**

> Krausz et al., *Human Molecular Genetics*, published online **7 August 2006**: “USP9Y is more likely a fine tuner that improves efficiency, rather than a provider of an essential function.” This is the authors’ interpretation of **two naturally transmitted partial-deletion pedigrees**, not a measured penetrance estimate. https://doi.org/10.1093/hmg/ddl198. (krausz2006naturaltransmissionof pages 1-3)
>
> Luddi et al., *New England Journal of Medicine*, **26 February 2009**: “an absence of USP9Y in a normospermic man and his brother and father.” The proband's semen was measured; his relatives’ semen was **not**. https://doi.org/10.1056/NEJMoa0806218. (luddi2009spermatogenesisina pages 1-2, luddi2009spermatogenesisina pages 2-4)
>
> Sun et al., *Basic and Clinical Andrology*, **April 2025**: “Microdissection testicular sperm extraction (micro-TESE) revealed intact spermatogenesis.” This describes a **CFTR-associated obstructive** case, not evidence of USP9Y-caused nonobstructive azoospermia. https://doi.org/10.1186/s12610-025-00260-7. (sun2025intactspermatogenesisin pages 1-2)
>
> Subrini et al., *Science*, **24 January 2025**: “In the remaining single Y-gene deletants, spermatogenesis appeared unperturbed, but testis transcription was still altered.” This is **mouse experimental evidence**, with the publication's single-gene and multigene analyses distinguished above. https://doi.org/10.1126/science.ads6495. (subrini2025systematicidentificationof pages 1-2, subrini2025systematicidentificationof pages 2-4)

**Principal sources and dates:** Krausz et al., 2006, https://doi.org/10.1093/hmg/ddl198 (human primary study); Luddi et al., 2009, https://doi.org/10.1056/NEJMoa0806218 (human primary study); Alksere et al., published **31 October 2019**, https://doi.org/10.1155/2019/3802613 (human case); Batiha et al., published online **2021**, https://doi.org/10.1080/14647273.2021.1946173 (human sequencing study); Krausz et al., online **2023**, volume **2024**, https://doi.org/10.1111/andr.13514 (EAA/EMQN expert laboratory guidance); AUA/ASRM, amended **2024**, *Diagnosis and Treatment of Infertility in Men*, https://www.auanet.org/guidelines-and-quality/guidelines/male-infertility (clinical guidance); Sun et al., **2025**, https://doi.org/10.1186/s12610-025-00260-7 (human case); Subrini et al., **2025**, https://doi.org/10.1126/science.ads6495 (mouse primary experiment). The historical Sun et al. *Nature Genetics* **1999** report is at https://doi.org/10.1038/70539, but its full paper was unavailable for direct verification here; the reported splice-site/histology details above are consequently supported through subsequent sources rather than quoted from its original abstract. PMIDs were **not verified** in retrieved records and are omitted rather than guessed. (krausz2006naturaltransmissionof pages 1-3, luddi2009spermatogenesisina pages 1-2, alksere2019caseofinherited pages 1-2, batiha2022screeningbysinglemolecule pages 5-6, krausz2023eaaemqnbestpractice pages 1-3, panel2024diagnosisandtreatment pages 3-5, sun2025intactspermatogenesisin pages 1-2, subrini2025systematicidentificationof pages 1-2, nuti2008genepolymorphismsmutationsrelevant pages 5-6)

**Knowledge-base conclusion:** retain the USP9Y–OMIM:415000 association and the documented range of impaired *and preserved* spermatogenesis; record exact variant/deletion boundaries, DDX3Y retention, semen findings, and competing obstructive causes as separate evidence fields. Do **not** assign universal azoospermia, Sertoli-cell-only histology, a numeric penetrance, an isolated-USP9Y population prevalence, or the complete-AZFa sperm-retrieval prognosis to this entity without new gene-specific evidence. (krausz2006naturaltransmissionof pages 3-4, luddi2009spermatogenesisina pages 2-4, sun2025intactspermatogenesisin pages 1-2, krausz2023eaaemqnbestpractice pages 6-7)

References

1. (krausz2006naturaltransmissionof pages 1-3): Csilla Krausz, Selene Degl'Innocenti, Francesca Nuti, Annamaria Morelli, Federica Felici, Mauro Sansone, Gennaro Varriale, and Gianni Forti. Natural transmission of usp9y gene mutations: a new perspective on the role of azfa genes in male fertility. Human molecular genetics, 15 18:2673-81, Sep 2006. URL: https://doi.org/10.1093/hmg/ddl198, doi:10.1093/hmg/ddl198. This article has 205 citations and is from a domain leading peer-reviewed journal.

2. (luddi2009spermatogenesisina pages 1-2): Alice Luddi, Maria Margollicci, Laura Gambera, Francesca Serafini, Maddalena Cioni, Vincenzo De Leo, Paolo Balestri, and Paola Piomboni. Spermatogenesis in a man with complete deletion of usp9y. The New England journal of medicine, 360 9:881-5, Dec 2009. URL: https://doi.org/10.1056/nejmoa0806218, doi:10.1056/nejmoa0806218. This article has 206 citations and is from a highest quality peer-reviewed journal.

3. (sun2025intactspermatogenesisin pages 1-2): Yifan Sun, Beifen Zhong, Zizhou Meng, Yuxiang Zhang, Zheng Li, and Chencheng Yao. Intact spermatogenesis in an azoospermic patient with azfa (sy84 and sy86) microdeletion and a homozygous tg12-5t variant in cftr. Basic and Clinical Andrology, Apr 2025. URL: https://doi.org/10.1186/s12610-025-00260-7, doi:10.1186/s12610-025-00260-7. This article has 6 citations.

4. (krausz2023eaaemqnbestpractice pages 5-6): Csilla Krausz, Paulo Navarro‐Costa, Martina Wilke, and Frank Tüttelmann. Eaa/emqn best practice guidelines for molecular diagnosis of y‐chromosomal microdeletions: state of the art 2023. Andrology, 12:487-504, Sep 2023. URL: https://doi.org/10.1111/andr.13514, doi:10.1111/andr.13514. This article has 104 citations and is from a peer-reviewed journal.

5. (nuti2008genepolymorphismsmutationsrelevant pages 5-6): Francesca Nuti and Csilla Krausz. Gene polymorphisms/mutations relevant to abnormal spermatogenesis. Reproductive biomedicine online, 16 4:504-13, Jan 2008. URL: https://doi.org/10.1016/s1472-6483(10)60457-9, doi:10.1016/s1472-6483(10)60457-9. This article has 226 citations and is from a peer-reviewed journal.

6. (krausz2006naturaltransmissionof pages 3-4): Csilla Krausz, Selene Degl'Innocenti, Francesca Nuti, Annamaria Morelli, Federica Felici, Mauro Sansone, Gennaro Varriale, and Gianni Forti. Natural transmission of usp9y gene mutations: a new perspective on the role of azfa genes in male fertility. Human molecular genetics, 15 18:2673-81, Sep 2006. URL: https://doi.org/10.1093/hmg/ddl198, doi:10.1093/hmg/ddl198. This article has 205 citations and is from a domain leading peer-reviewed journal.

7. (luddi2009spermatogenesisina pages 2-4): Alice Luddi, Maria Margollicci, Laura Gambera, Francesca Serafini, Maddalena Cioni, Vincenzo De Leo, Paolo Balestri, and Paola Piomboni. Spermatogenesis in a man with complete deletion of usp9y. The New England journal of medicine, 360 9:881-5, Dec 2009. URL: https://doi.org/10.1056/nejmoa0806218, doi:10.1056/nejmoa0806218. This article has 206 citations and is from a highest quality peer-reviewed journal.

8. (batiha2022screeningbysinglemolecule pages 5-6): Osamah Batiha, George J. Burghel, Ayesha Alkofahi, Emad Alsharu, Hannah Smith, Bilal Alobaidi, Mohammad Al-Smadi, Nour Awamlah, Lama Hussein, Amid Abdelnour, Harsh Sheth, and Joris Veltman. Screening by single-molecule molecular inversion probes targeted sequencing panel of candidate genes of infertility in azoospermic infertile jordanian males. Human fertility (Cambridge, England), 25:939-946, Jun 2021. URL: https://doi.org/10.1080/14647273.2021.1946173, doi:10.1080/14647273.2021.1946173. This article has 9 citations.

9. (krausz2006naturaltransmissionof pages 5-6): Csilla Krausz, Selene Degl'Innocenti, Francesca Nuti, Annamaria Morelli, Federica Felici, Mauro Sansone, Gennaro Varriale, and Gianni Forti. Natural transmission of usp9y gene mutations: a new perspective on the role of azfa genes in male fertility. Human molecular genetics, 15 18:2673-81, Sep 2006. URL: https://doi.org/10.1093/hmg/ddl198, doi:10.1093/hmg/ddl198. This article has 205 citations and is from a domain leading peer-reviewed journal.

10. (panel2024diagnosisandtreatment pages 5-6): G Panel and A Panel. Diagnosis and treatment of infertility in men: aua/asrm guideline (2020; amended 2024). Unknown journal, 2024.

11. (krausz2006naturaltransmissionof pages 4-5): Csilla Krausz, Selene Degl'Innocenti, Francesca Nuti, Annamaria Morelli, Federica Felici, Mauro Sansone, Gennaro Varriale, and Gianni Forti. Natural transmission of usp9y gene mutations: a new perspective on the role of azfa genes in male fertility. Human molecular genetics, 15 18:2673-81, Sep 2006. URL: https://doi.org/10.1093/hmg/ddl198, doi:10.1093/hmg/ddl198. This article has 205 citations and is from a domain leading peer-reviewed journal.

12. (krausz2006naturaltransmissionof pages 6-9): Csilla Krausz, Selene Degl'Innocenti, Francesca Nuti, Annamaria Morelli, Federica Felici, Mauro Sansone, Gennaro Varriale, and Gianni Forti. Natural transmission of usp9y gene mutations: a new perspective on the role of azfa genes in male fertility. Human molecular genetics, 15 18:2673-81, Sep 2006. URL: https://doi.org/10.1093/hmg/ddl198, doi:10.1093/hmg/ddl198. This article has 205 citations and is from a domain leading peer-reviewed journal.

13. (alksere2019caseofinherited pages 1-2): Baiba Alksere, Dace Berzina, Alesja Dudorova, Una Conka, Santa Andersone, Evija Pimane, Sandra Krasucka, Arita Blumberga, Aigars Dzalbs, Ieva Grinfelde, Natalija Vedmedovska, Violeta Fodina, and Juris Erenpreiss. Case of inherited partial azfa deletion without impact on male fertility. Case Reports in Genetics, 2019:1-5, Oct 2019. URL: https://doi.org/10.1155/2019/3802613, doi:10.1155/2019/3802613. This article has 11 citations.

14. (zhao2025afamilywith pages 1-2): Yuhong Zhao, Weiwei Zhi, Dongsheng Xiong, Ningjing Li, Xinrong Du, Jiuzhi Zeng, Guohui Zhang, and Weixin Liu. A family with normal sperm motility carrying a sy86 deletion in azfa region and partial deletion in azfc region. Frontiers in Genetics, Jan 2025. URL: https://doi.org/10.3389/fgene.2024.1519774, doi:10.3389/fgene.2024.1519774. This article has 3 citations and is from a peer-reviewed journal.

15. (luddi2009spermatogenesisina media 12b2dfb0): Alice Luddi, Maria Margollicci, Laura Gambera, Francesca Serafini, Maddalena Cioni, Vincenzo De Leo, Paolo Balestri, and Paola Piomboni. Spermatogenesis in a man with complete deletion of usp9y. The New England journal of medicine, 360 9:881-5, Dec 2009. URL: https://doi.org/10.1056/nejmoa0806218, doi:10.1056/nejmoa0806218. This article has 206 citations and is from a highest quality peer-reviewed journal.

16. (batiha2022screeningbysinglemolecule pages 3-4): Osamah Batiha, George J. Burghel, Ayesha Alkofahi, Emad Alsharu, Hannah Smith, Bilal Alobaidi, Mohammad Al-Smadi, Nour Awamlah, Lama Hussein, Amid Abdelnour, Harsh Sheth, and Joris Veltman. Screening by single-molecule molecular inversion probes targeted sequencing panel of candidate genes of infertility in azoospermic infertile jordanian males. Human fertility (Cambridge, England), 25:939-946, Jun 2021. URL: https://doi.org/10.1080/14647273.2021.1946173, doi:10.1080/14647273.2021.1946173. This article has 9 citations.

17. (alksere2019caseofinherited pages 2-4): Baiba Alksere, Dace Berzina, Alesja Dudorova, Una Conka, Santa Andersone, Evija Pimane, Sandra Krasucka, Arita Blumberga, Aigars Dzalbs, Ieva Grinfelde, Natalija Vedmedovska, Violeta Fodina, and Juris Erenpreiss. Case of inherited partial azfa deletion without impact on male fertility. Case Reports in Genetics, 2019:1-5, Oct 2019. URL: https://doi.org/10.1155/2019/3802613, doi:10.1155/2019/3802613. This article has 11 citations.

18. (krausz2023eaaemqnbestpractice pages 6-7): Csilla Krausz, Paulo Navarro‐Costa, Martina Wilke, and Frank Tüttelmann. Eaa/emqn best practice guidelines for molecular diagnosis of y‐chromosomal microdeletions: state of the art 2023. Andrology, 12:487-504, Sep 2023. URL: https://doi.org/10.1111/andr.13514, doi:10.1111/andr.13514. This article has 104 citations and is from a peer-reviewed journal.

19. (kishi2017spermatogonialdeubiquitinaseusp9x pages 1-2): Kasane Kishi, Aya Uchida, Hinako M Takase, Hitomi Suzuki, Masamichi Kurohmaru, Naoki Tsunekawa, Masami Kanai-Azuma, Stephen A Wood, and Yoshiakira Kanai. Spermatogonial deubiquitinase usp9x is essential for proper spermatogenesis in mice. Reproduction, 154 2:135-143, Aug 2017. URL: https://doi.org/10.1530/rep-17-0184, doi:10.1530/rep-17-0184. This article has 35 citations and is from a peer-reviewed journal.

20. (subrini2025systematicidentificationof pages 1-2): Jeremie Subrini, Wazeer Varsally, Irina Balaguer Balsells, Maike Bensberg, Georgios Sioutas, Obah Ojarikre, Valdone Maciulyte, Björn Gylemo, Katharine Crawley, Katherine Courtis, Dirk G. de Rooij, and James M. A. Turner. Systematic identification of y-chromosome gene functions in mouse spermatogenesis. Science, 387:393-400, Jan 2025. URL: https://doi.org/10.1126/science.ads6495, doi:10.1126/science.ads6495. This article has 19 citations and is from a highest quality peer-reviewed journal.

21. (subrini2025systematicidentificationof pages 4-6): Jeremie Subrini, Wazeer Varsally, Irina Balaguer Balsells, Maike Bensberg, Georgios Sioutas, Obah Ojarikre, Valdone Maciulyte, Björn Gylemo, Katharine Crawley, Katherine Courtis, Dirk G. de Rooij, and James M. A. Turner. Systematic identification of y-chromosome gene functions in mouse spermatogenesis. Science, 387:393-400, Jan 2025. URL: https://doi.org/10.1126/science.ads6495, doi:10.1126/science.ads6495. This article has 19 citations and is from a highest quality peer-reviewed journal.

22. (subrini2025systematicidentificationof pages 2-4): Jeremie Subrini, Wazeer Varsally, Irina Balaguer Balsells, Maike Bensberg, Georgios Sioutas, Obah Ojarikre, Valdone Maciulyte, Björn Gylemo, Katharine Crawley, Katherine Courtis, Dirk G. de Rooij, and James M. A. Turner. Systematic identification of y-chromosome gene functions in mouse spermatogenesis. Science, 387:393-400, Jan 2025. URL: https://doi.org/10.1126/science.ads6495, doi:10.1126/science.ads6495. This article has 19 citations and is from a highest quality peer-reviewed journal.

23. (panel2024diagnosisandtreatment pages 3-5): G Panel and A Panel. Diagnosis and treatment of infertility in men: aua/asrm guideline (2020; amended 2024). Unknown journal, 2024.

24. (krausz2023eaaemqnbestpractice pages 1-3): Csilla Krausz, Paulo Navarro‐Costa, Martina Wilke, and Frank Tüttelmann. Eaa/emqn best practice guidelines for molecular diagnosis of y‐chromosomal microdeletions: state of the art 2023. Andrology, 12:487-504, Sep 2023. URL: https://doi.org/10.1111/andr.13514, doi:10.1111/andr.13514. This article has 104 citations and is from a peer-reviewed journal.

25. (perry2006theevolutionaryhistory pages 1-2): G. H. Perry, R. Y. Tito, and B. C. Verrelli. The evolutionary history of human and chimpanzee y-chromosome gene loss. Molecular biology and evolution, 24 3:853-9, Dec 2006. URL: https://doi.org/10.1093/molbev/msm002, doi:10.1093/molbev/msm002. This article has 43 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Spermatogenic_Failure_Y-linked_2-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000015 I have found Figure 2, which illustrates the USP9Y deletion breakpoint in the azoospermia factor (AZF) region of the human Y chromo](Spermatogenic_Failure_Y-linked_2-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:415000` (8 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.