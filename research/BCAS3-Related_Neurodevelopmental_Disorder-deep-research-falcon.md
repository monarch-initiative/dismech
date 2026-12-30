---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:07:17.907313'
end_time: '2026-12-12T09:13:47.968703'
duration_seconds: 390.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: BCAS3-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0859208
  category: Mendelian
  causal_genes: BCAS3
  omim_id: OMIM:619641
  synonyms: HEMARS; global developmental delay-intellectual disability-microcephaly-short
    stature-brain iron accumulation syndrome; neurodevelopmental disorder with spasticity,
    facial dysmorphism, and brain abnormalities
provider_config:
  trajectory_id: 3209962f-8dc9-4b36-9b87-79d65da0822b
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 3209962f-8dc9-4b36-9b87-79d65da0822b
trajectory_id: 3209962f-8dc9-4b36-9b87-79d65da0822b
answer_status: successful
citation_count: 17
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 5
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:619641
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: BCAS3-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: BCAS3-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000029 I have extracted Figure 2A, which displays
    the phenotype frequencies with their respective numerators and denominators, and
    Figure '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** BCAS3-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0859208 (if available)
- **Causal gene(s):** BCAS3
- **OMIM:** OMIM:619641
- **Synonyms:** HEMARS; global developmental delay-intellectual disability-microcephaly-short stature-brain iron accumulation syndrome; neurodevelopmental disorder with spasticity, facial dysmorphism, and brain abnormalities
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **BCAS3-Related Neurodevelopmental Disorder** covering all of the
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

# BCAS3-related neurodevelopmental disorder: disease-characteristics report

**BCAS3 is the causal gene** for the Mendelian condition indexed as MONDO:0859208 (Hengel–Maroofian–Schöls syndrome; HEMARS) and designated OMIM:619641 in the question. Its defining evidence is a series of **15 affected individuals from eight unrelated families** with predominantly biallelic BCAS3 variants, severe developmental impairment, pyramidal motor signs, postnatal growth restriction, and characteristic brain imaging. These are observations from a small, clinically selected patient series—not estimates from electronic health records or a population registry. The underlying publication is Hengel *et al.*, published online **21 May 2021**, *American Journal of Human Genetics* 108:1069–1082, **PMID:34022130**, https://doi.org/10.1016/j.ajhg.2021.04.024. Its abstract states: “We report 15 individuals from eight unrelated families with germline bi-allelic loss-of-function variants in BCAS3.” (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 12-13, OpenTargets Search: Hengel-Maroofian-Schols syndrome-BCAS3)

## 1. Disease information and evidence provenance

The preferred verified ontology mapping is **MONDO:0859208 (Hengel-Maroofian-Schols syndrome)**; the human gene is BCAS3, formerly associated with the name breast carcinoma amplified sequence 3, and the primary paper identifies gene OMIM **607470**. The question supplies disease OMIM **619641**; that identifier is not the gene OMIM and should be kept distinct. Descriptive alternatives include *BCAS3-related neurodevelopmental disorder*, *syndromic neurodevelopmental disorder with spasticity and brain abnormalities*, and the supplied longer developmental-delay/microcephaly/short-stature/brain-iron-accumulation wording. No independently verified disease-specific Orphanet, ICD-10, ICD-11, or MeSH identifier was retrieved; do not infer one from general developmental-delay codes. Open Targets explicitly associates BCAS3 with MONDO:0859208 and cites PMID:34022130. (hengel2021bialleliclossoffunctionvariants pages 1-2, OpenTargets Search: Hengel-Maroofian-Schols syndrome-BCAS3)

**Evidence hierarchy and update:** the 2021 paper contains human clinical observations, patient-derived fibroblast experiments, and fly experiments; a 2018 mouse paper addresses developmental vascular biology; a **June 2025** zebrafish paper adds a living vertebrate neurodevelopment model. A **2022** paper by Wong *et al.* is titled “BCAS3-related neurodevelopmental disorder shows magnetic resonance imaging features resembling brain iron accumulation,” *Movement Disorders* 37:870–872, https://doi.org/10.1002/mds.28915, but its full text was not obtainable here. Thus its title supports **imaging resemblance**, not a verified frequency, biochemical proof of excess brain iron, or a newly established iron-metabolism mechanism. No independently substantiated 2023–2024 BCAS3-specific patient series emerged from this search; recency alone is not grounds to substitute research on other genes. (hengel2021bialleliclossoffunctionvariants pages 1-2, liu2025knockoutofbcas3 pages 13-14, liu2025knockoutofbcas3 pages 1-2)

## 2. Etiology, risks, protection, and gene–environment interactions

**Established cause:** germline biallelic BCAS3 dysfunction, generally consistent with autosomal-recessive inheritance. The original series included six families described as homozygous and two as compound heterozygous; consanguinity was reported in most homozygous families. An additional individual carried a paternally inherited and a de novo stop variant, but their phase was **not proven** and therefore should not be coded as molecularly confirmed compound heterozygosity. BCAS3 is on chromosome **17q23.2** and encodes a conserved cytoskeletal protein; disease-associated molecular classes include nonsense and frameshift variants, two functionally investigated missense variants, a splice-region deletion, and an intragenic deletion. (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 21-23)

**Risk interpretation:** having two deleterious alleles, rather than sex, an exposure, or the presence of a common BCAS3-associated GWAS signal, is the demonstrated disease risk. Consanguinity increases the chance of *homozygosity* in an affected family but is not itself a biochemical cause. No validated protective alleles, modifier genes, diet, toxin, infection, occupational risk, lifestyle risk, or BCAS3-specific gene–environment interaction was identified. A second homozygous HELZ variant in one family was considered unlikely to be the principal explanation by the investigators; it is **not** an established BCAS3 modifier. Do not transpose BCAS3 associations with gout, coronary disease, or cancer onto the inheritance or manifestations of this rare biallelic syndrome. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 11-12, hengel2021bialleliclossoffunctionvariants pages 12-13, OpenTargets Search: -BCAS3)

## 3. Phenotypes and functional effects

The human series describes early-childhood severe global developmental delay/intellectual disability, markedly impaired speech and mobility, lower-limb hyperreflexia/spasticity, and subsequently emerging microcephaly or short stature. Median recorded head circumference and height in affected subsets were approximately **−3.1** and **−2.6 SD**, respectively. Ten individuals reportedly had vocabularies of only **2–12 words** and four never acquired speech; **10/14** eventually walked, substantially late. These findings imply major communication, mobility, educational, and caregiver burdens, but disease-specific EQ-5D, SF-36, PROMIS, or other quantified quality-of-life outcomes were not reported. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6)

The table below gives **observed/assessed**, not population prevalence, and distinguishes missing assessments from absence of a feature. Suggested phenotype labels include global developmental delay, intellectual disability, spasticity, hyperreflexia, microcephaly, short stature, seizures, strabismus, dysmorphic facial features, and corpus-callosum dysgenesis. Of these, the directly verified HPO mapping available here is **HP:0001263 (Global developmental delay)**; numerical HPO identifiers for the others are intentionally omitted rather than guessed. (OpenTargets Search: -BCAS3, hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6)

| Phenotype | Observed / assessed | Observed frequency | Notes |
|---|---:|---:|---|
| Severe global developmental delay | 15/15 | 100% | All reported affected individuals |
| Lower-limb hyperreflexia/spasticity | 15/15 | 100% | Pyramidal-tract involvement |
| Dystonic or dyskinetic movements | 5/15 | 33% | Additional movement disorder |
| Microcephaly | 11/13 | 85% | Postnatal; median −3.1 SD |
| Short stature | 11/14 | 79% | Postnatal; median −2.6 SD |
| Seizures | 7/15 | 47% | Febrile or generalized tonic/tonic-clonic; one pharmacoresistant |
| Acquired walking | 10/14 | 71% | Markedly delayed; later motor regression occurred in some older individuals |
| Strabismus | 10/15 | 67% | Frequent ophthalmologic manifestation |
| Everted lower lip | 15/15 | 100% | Characteristic facial feature |
| Open mouth | 15/15 | 100% | Characteristic facial feature |
| Long face | 13/15 | 87% | Characteristic facial feature |
| Full lips | 9/12 | 75% | Denominator reflects available assessment |
| Short philtrum | 8/11 | 73% | Denominator reflects available assessment |
| Dental anomalies | 10/14 | 71% | Large, malformed, widely spaced, or malpositioned teeth |
| Dysgenic/thin corpus callosum | 13/13 scanned | 100% | Predominantly posterior/splenial involvement |
| **Evidence caveat** | **15 individuals from 8 families** | **Not population prevalence** | **Small, clinically selected discovery cohort; frequencies are descriptive and susceptible to ascertainment bias.** (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9) |


*Table: Exact phenotype counts from the Hengel et al. 2021 BCAS3 cohort. These descriptive frequencies come from a small discovery cohort and should not be interpreted as population estimates.*

The MRI series emphasizes posterior/splenial callosal dysgenesis, with variable delayed myelination in younger children and cerebral/cerebellar atrophy more conspicuous in older individuals; this pattern is **suggestive but not pathognomonic**. Figure 2 of the original paper displays the phenotype counts and representative MRIs. Two patients had an asymptomatic bicuspid aortic valve, and one of 13 imaged patients had a probable vein-of-Galen malformation; these findings do not establish frequent vascular disease. Behavioral readouts such as anxiety-like behavior and aggression were reported in **fish**, not measured as characteristic frequencies in human patients. (hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 11-12, hengel2021bialleliclossoffunctionvariants media b9ef39c8, hengel2021bialleliclossoffunctionvariants media 626dafe7, liu2025knockoutofbcas3 pages 2-5)

## 4. Genetic and molecular information

The primary report describes **ten distinct disease-associated variant alleles across eight families**; its supplementary table additionally lists two stop alleles from the separately described, incompletely phased F9 individual. Examples below use the paper’s **NM_001099432.3** transcript and should not be interpreted as a fresh laboratory ACMG/AMP classification:

| Family/allele | Reported variant | Molecular interpretation |
|---|---|---|
| F1, F2, F3, F5 | c.73C>T (p.Gln25*); c.726T>G (p.Tyr242*); c.1457C>G (p.Ser486*); c.2227C>T (p.Gln743*) | Premature stops; predicted loss of function. |
| F6, F7 | c.1133delT (p.Val378fs*5); c.530delT (p.Met177fs*23) | Frameshifts. |
| F4, in trans as reported | c.1700C>T (p.Pro567Leu); c.1729G>A (p.Gly577Arg) | Missense; BCAS3 was undetectable in this patient's fibroblasts, supporting reduced protein stability rather than proven gain of function. |
| F8 | paternal ~311-kb deletion involving exons 13–23, c.994-3230_2426-136134del; maternal c.2074+4_2074+7delAGTA | Structural and splice-region alleles; precise protein consequence of the latter was not established. |
| Additional F9 | c.337C>T (p.Gln113*); c.576C>A (p.Cys192*) | One paternal, one de novo; **phase unresolved**. |

All are **germline**, not tumor-acquired mutations. The authors report that identified disease alleles were absent or exceptionally rare in gnomAD: for the two F4 missense alleles, v2.1.1 frequencies were **2.03×10⁻⁵** and **1.61×10⁻⁵**, respectively; an observed/expected loss-of-function ratio of **0.31** was reported for BCAS3. The supplementary table supplies ClinVar submissions **SCV001470694–SCV001470703**, plus **SCV001548239** and **SCV001548240** for F9; a submission accession does **not** by itself establish a current consensus pathogenic classification. The 311-kb deletion is a concrete chromosomal structural variant; there is no evidence that recurrent whole-chromosome aneuploidy causes the syndrome. A separately listed historical c.2470G>C (p.Gly824Arg) was labeled a **candidate**, not a confirmed member of the main cohort. No syndrome-specific methylation signature, chromatin lesion, or disease-modifying allele has been validated. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 12-13, hengel2021bialleliclossoffunctionvariants pages 21-23)

## 5. Environmental and infectious information

No disease-causing toxicant, radiation exposure, diet, smoking or alcohol exposure, pathogen, or infectious transmission is demonstrated. Common environmental and perinatal causes of developmental delay remain clinically relevant *alternatives*, not established etiologies or modifiers of confirmed biallelic BCAS3 disease. Correspondingly, no disease-specific environmental CHEBI annotation is justified by the available data. (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 4-5)

## 6. Pathophysiology: ordered causal chain

1. **Biallelic germline BCAS3 truncating, deletion, splice-region, or destabilizing missense alleles lead to** absent or substantially reduced functional BCAS3 protein; loss of detectable protein is **demonstrated in two patients’ fibroblast lines**, while the consequence of each untested allele remains partly inferred. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 9-11)
2. **Reduced BCAS3 leads to** altered cytoskeletal-associated developmental programs and extracellular-structure/angiogenesis-associated gene expression; these expression changes are **observed in fibroblasts and mouse yolk sac**, whereas a particular biochemical pathway driving the *human brain* phenotype is **inferred, not demonstrated**. (hengel2021bialleliclossoffunctionvariants pages 9-11, shetty2018rudhirabcas3isessential pages 7-10, shetty2018rudhirabcas3isessential pages 3-5)
3. **Neural branch:** reduced bcas3 in zebrafish **leads to** altered embryonic-brain-development, startle-response, and neuron-migration transcripts and increased brain-cell-death readouts; their causal ordering and direct occurrence in human neural cells remain **inferred**. (liu2025knockoutofbcas3 pages 1-2, liu2025knockoutofbcas3 pages 5-7, liu2025knockoutofbcas3 pages 7-11)
4. **Neural branch:** impaired neural development/survival **is proposed to result in** small brain size, abnormal neural circuitry and motor behavior in fish; extending that bridge to **human** microcephaly, callosal dysgenesis, spasticity, severe developmental delay, and seizures is an **inference**, although the human phenotype itself is directly observed. Pan-neuronal and motor-neuronal *rudhira* knockdown in flies independently **results in** developmental lethality or locomotor impairment. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 11-12, liu2025knockoutofbcas3 pages 5-7)
5. **Parallel vascular branch:** mouse endothelial Bcas3 loss **leads to** impaired endothelial migration, adhesion, and sprouting, **resulting in** abnormal vascular remodeling and embryonic death. A comparable obligatory vascular intermediate in surviving human patients is **not demonstrated**; their investigated fibroblasts did not show impaired migration. (hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 12-13, shetty2018rudhirabcas3isessential pages 7-10)

**Upstream versus downstream detail.** BCAS3 is a ~928-amino-acid, ~101-kDa, highly conserved cytoskeleton-associated protein, not an established enzyme deficiency or ion-channel disorder. In patient fibroblasts, immunoblotting found no detectable full-length BCAS3 in the tested nonsense-allele and paired-missense-allele lines; a truncated product from p.Ser486* could not be excluded because of antibody epitope position. The paired missense proteins were interpreted as probably unstable. Patient-cell RNA-seq found **804** significantly changed genes and proteomics **59** changed proteins under the authors’ filters; enriched *categories* included extracellular structure organization, angiogenesis, epithelial-cell proliferation, and actomyosin organization. RNA/protein direction of change was correlated (**ρ=0.89, p=2.2×10⁻¹⁶** in the reported comparison). However, CDC42 and vimentin protein levels were roughly unchanged, and patient fibroblasts showed **no disease-consistent migration deficit**; the authors caution against directly equating fibroblast data with neuronal or endothelial pathology. (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 3-4, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 12-13)

**Molecular profiling and newer model evidence.** Whole-larva RNA-seq in 2025 found **1,918** differentially expressed genes in bcas3-null zebrafish at three days postfertilization (**920 increased, 998 decreased**, study thresholds |log₂ fold change|≥2 and P≤0.01), including reductions in *cyfip2, erbb3b, eya4/rpl10, nr2f1b, prkg1b,* and *ackr3b* as reported across analyses. Acridine-orange staining and an increased Bax/decreased Bcl2:Bax ratio suggest apoptosis. A BCAS3–p53–Bax/Bcl2 mechanism was **proposed by analogy with other cellular work**, not causally dissected in affected human neural tissue. Mouse yolk-sac results additionally implicate TGF-β-associated expression, but **do not establish a TGF-β-targeted therapy**. No BCAS3-disease-specific patient-brain single-cell, spatial-transcriptomic, lipidomic, metabolomic, or epigenomic signature was verified. Suggested but **not numerically mapped** GO biological processes are neural development, neuron migration, apoptosis, extracellular-matrix organization, and angiogenesis; suggested relevant cell types are neurons, developing neural cells, brain endothelium and oligodendrocyte-lineage cells, with the last being a **hypothesis**, not a proven target. Verified GO and CL CURIEs were not available from the inspected sources. (hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 12-13, liu2025knockoutofbcas3 pages 1-2, liu2025knockoutofbcas3 pages 2-5, liu2025knockoutofbcas3 pages 5-7, liu2025knockoutofbcas3 pages 7-11, shetty2018rudhirabcas3isessential pages 7-10)

## 7. Anatomy and localization

The **central nervous system** is the principal clinically affected system: cerebral cortex and cerebellum show variable volume loss, the posterior **corpus callosum/splenium** is consistently dysgenic in the imaged cohort, and white-matter maturation can be delayed. The motor examination implicates pyramidal pathways; this does not by itself demonstrate histological loss of corticospinal neurons. Facial and dental development, ocular alignment, and linear/head growth are also affected. Endothelial/yolk-sac/cardiac pathology is compelling **in mice**, whereas most human cardiac examinations were unremarkable. The literature reviewed here does not establish consistent left-versus-right laterality, a proven organ-specific cell-death distribution in patients, or disease-specific subcellular pathology beyond the protein’s cytoskeletal association. Suggested UBERON anatomical concepts are corpus callosum, cerebellum, cerebral cortex, brain white matter and spinal cord, but **unverified UBERON/GO-cellular-component/CL identifiers are withheld**. (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 11-12, shetty2018rudhirabcas3isessential pages 7-10)

## 8. Temporal development

The disorder is genetically present from conception, but birth length, weight and head circumference were reported within normal ranges in the original patients; developmental delay and motor signs become evident during childhood. Microcephaly and short stature often develop **postnatally**, and some younger children had less evident atrophy. Motor regression was reported in older patients beginning around **10–15 years**; the available cases do **not** establish that every patient follows a uniformly progressive course. Clinical evaluations in the main report ranged from **19 months to 19 years**, with some supplementary MRI examinations at different ages. There is no validated staging system, measured progression rate, remission pattern, or intervention window; developmental surveillance and early services are sensible clinical practice, not proof of a disease-specific critical period. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 21-23)

## 9. Inheritance and population

The supported pattern is **autosomal recessive**, usually with one disease-associated allele inherited from each parent or homozygosity in consanguineous families. Penetrance among all biallelic genotypes, risk from an individual missense VUS, carrier frequency, and ancestry-specific incidence cannot be estimated from eight ascertained families. Expressivity is variable—for example, seizures and microcephaly are not universal—despite recurrent severe motor/developmental features. No genetic anticipation, founder effect, or confirmed germline mosaicism was established. The unusual F9 second allele arose de novo, but its **unresolved phase** prevents using it as evidence for a novel inheritance mode. Reported families span several ancestry backgrounds, but there are no sound disease-specific prevalence or incidence figures, geographic-risk estimates, or reliable sex-ratio estimates. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 21-23)

## 10. Diagnostics and differential diagnosis

**Practical diagnostic sequence:** recognize severe unexplained developmental delay with pyramidal signs and characteristic growth/facial findings; assess speech, motor function, growth, seizures and vision; obtain brain MRI to assess the posterior callosum, myelination and atrophy; then confirm **two plausibly disease-causing BCAS3 alleles in trans** through phenotype-informed clinical exome or genome sequencing, with parental segregation and copy-number analysis. The discovery families were initially identified with **whole-exome sequencing**; **trio genome sequencing plus chromosomal microarray** resolved an intragenic deletion and a second splice-region allele in another family. A sequencing-only assay could miss that deletion, and a microarray-only assay could miss sequence variants. Targeted BCAS3 analysis or a validated neurodevelopmental/spasticity panel is appropriate when the phenotype is compelling, provided sequencing and deletion/duplication coverage are established. Karyotyping, FISH, mitochondrial-genome testing, and repeat-expansion testing are **not BCAS3-specific confirmation tests** absent another clinical indication. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 21-23)

MRI supports phenotyping, **not molecular confirmation**. EEG is appropriate for suspected seizures; ophthalmologic assessment can document strabismus; echocardiography can be individualized in light of occasional incidental findings. Immunoblotting of patient fibroblasts was **research-level functional evidence**, not a clinically validated blood biomarker. No disease-specific enzyme assay, circulating biomarker, biopsy criterion, methylation classifier, RNA-seq clinical standard, formal diagnostic score, or newborn-screening program was identified. Differential diagnoses include other monogenic severe developmental/spasticity syndromes, hereditary spastic paraplegias with thin callosum, other causes of impaired myelination or cerebral atrophy, and—when an iron-sensitive MRI sequence is concerning—established neurodegeneration-with-brain-iron-accumulation disorders. The 2022 imaging report cannot independently establish that iron truly accumulates in BCAS3 disease. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9, hengel2021bialleliclossoffunctionvariants pages 9-11)

## 11. Outcome and prognosis

The demonstrated morbidity includes profound developmental/cognitive impairment, major speech limitation, mobility difficulty, and epilepsy in **7/15**, with **one** described as pharmacoresistant. Some older individuals lost motor skills, but there are insufficient longitudinal observations to estimate time to loss of walking, life expectancy, five- or ten-year survival, mortality, or genotype-specific prognosis. Disease-specific functional or quality-of-life scales and validated prognostic biomarkers were not reported. Importantly, **seven-day survival in a fly knockdown experiment is not a human survival estimate**. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 14-21)

## 12. Treatment and real-world management

**No curative or BCAS3-directed human treatment, approved gene therapy, RNA therapy, targeted drug, or BCAS3-specific interventional trial was established in the retrieved evidence.** Clinical management is therefore individualized and supportive: developmental pediatrics/neurology review; physical and occupational therapies and mobility/orthotic assessment for spasticity; speech-language therapy and augmentative communication; seizure assessment and conventional antiseizure medication when indicated; ophthalmologic assessment and treatment of strabismus; and nutrition, swallowing, dental, educational, and psychosocial support as indicated. These are **reasonable management implications of observed impairments**, not interventions with measured BCAS3-specific response rates. Antispastic medication or botulinum-toxin procedures may be considered on ordinary clinical grounds but cannot be represented as proven BCAS3 therapies; no validated disease-specific dose, response, adverse-event profile, pharmacogenomic algorithm, combination regimen or surgery has been reported. NCIT intervention CURIEs have not been verified and are not supplied. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 5-6, hengel2021bialleliclossoffunctionvariants pages 7-9)

**Experimental, not clinical:** one-cell-stage expression of **human BCAS3** in the 2025 zebrafish knockout improved larval body/head measures and abnormal locomotor readouts. This is a **cross-species rescue experiment**, not evidence that viral gene delivery, CRISPR correction, apoptosis inhibitors, or iron chelation benefits patients. The source reports **n=20–24 per comparison group** for selected rescue measurements and significance thresholds up to **P<0.001**; it does not provide human efficacy or toxicity data. (liu2025knockoutofbcas3 pages 1-2, liu2025knockoutofbcas3 pages 5-7, liu2025knockoutofbcas3 pages 7-11)

## 13. Prevention and counseling

There is no demonstrated lifestyle, vaccine, antimicrobial or environmental intervention that prevents occurrence of this germline disorder. **Primary reproductive options** for a molecularly characterized family include genetic counseling, familial-variant testing of prospective parents, and discussion of prenatal or preimplantation testing where appropriate and available; these are family-planning options, not treatments. With both parents confirmed to carry pathogenic variants in an autosomal-recessive configuration, the usual **25% affected risk per pregnancy** follows Mendelian segregation; this should be individualized if allele phase or pathogenicity is uncertain, especially for F9-like findings. **Secondary/tertiary prevention** consists of early recognition, timely developmental services, seizure care, fall/mobility assessment, and monitoring for preventable complications. No BCAS3-specific population newborn screening, prophylactic drug, or public-health exposure-control program is established. (hengel2021bialleliclossoffunctionvariants pages 4-5, hengel2021bialleliclossoffunctionvariants pages 7-9)

## 14. Other species and natural disease

The identified BCAS3/*Bcas3*/*rudhira* ortholog work concerns laboratory **human, mouse, zebrafish, and fruit-fly** systems, not verified spontaneous veterinary cases. The primary human study reports **98% mouse–human protein identity**; the 2025 fish study reports **85.16% zebrafish–human identity**, and the fly protein shares about **32% identity**. Conservation and human-gene rescue in zebrafish support comparative functional relevance but do not imply identical severity across species. No naturally occurring disease-associated breed, validated VBO identifier, veterinary incidence, zoonotic potential, or infectious cross-species transmission is applicable or established. NCBITaxon and ortholog NCBI Gene numerical identifiers were not directly verified and are deliberately not guessed. (hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 9-11, liu2025knockoutofbcas3 pages 1-2)

## 15. Experimental models and translational limits

- **Mouse, global and Tie2-Cre endothelial conditional knockout:** Shetty *et al.*, *Scientific Reports* **2018**, 8:5632, https://doi.org/10.1038/s41598-018-24014-w. Global-null embryos died at approximately **E9.5**, and endothelial conditional knockouts survived to around **E11.5**, with severe embryonic/extraembryonic vascular-patterning defects; knockdown endothelial cells failed to sprout normally. The authors’ abstract states: “Rudhira null embryos die at embryonic day (E) 9.5 accompanied by severe vascular patterning defects in embryonic and extra-embryonic tissues.” **Limit:** mouse embryonic vascular lethality is much more severe than the usually nonvascular human presentation. (shetty2018rudhirabcas3isessential pages 7-10, shetty2018rudhirabcas3isessential pages 3-5, hengel2021bialleliclossoffunctionvariants pages 11-12)
- **Drosophila, tissue-specific *rudhira* RNA interference:** pan-neuronal and motor-neuronal knockdown caused stage-dependent lethality; one adult-neuronal knockdown line had impaired climbing and all observed flies died by **day 7**, versus controls surviving the **26-day** observation period. **Limit:** some wing, eye and adult-lifespan findings were not replicated with a second RNAi line, and fly sex differences reflected experimental driver dosage, not a demonstrated human sex effect. (hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 11-12, hengel2021bialleliclossoffunctionvariants pages 14-21)
- **Zebrafish, CRISPR/Cas9 bcas3 knockout:** Liu *et al.*, *Biological Research* **June 2025**, 58:34, https://doi.org/10.1186/s40659-025-00615-4. An exon-12 **22-bp insertion** produced a predicted 302-amino-acid truncated protein and reduced transcript. Fish survived into adulthood, permitting analysis of developmental delay (**~1.5–2 hours** embryonically), 5-day larval microcephaly, 4-month growth/behavior, altered RNA expression, brain apoptosis readouts, and human-BCAS3 rescue. **Limits:** fish behavior is not a measured human psychiatric phenotype; altered Bax/Bcl2 and apoptosis do not yet establish a specific human neuronal mechanism. The abstract states: “Notably, human BCAS3 rescued the developmental defects and motor disorders in bcas3 knockout larvae.” (liu2025knockoutofbcas3 pages 1-2, liu2025knockoutofbcas3 pages 2-5, liu2025knockoutofbcas3 pages 5-7, liu2025knockoutofbcas3 pages 7-11)
- **Human primary fibroblast cultures:** patient-derived lines provide accessible evidence of absent protein and altered RNA/protein profiles, but **do not recreate** callosal development, neural circuits or brain endothelium. A disease-matched patient-derived neuron, organoid, validated knock-in mammal, or therapeutic response model was not identified in the assessed primary studies. (hengel2021bialleliclossoffunctionvariants pages 3-4, hengel2021bialleliclossoffunctionvariants pages 9-11, hengel2021bialleliclossoffunctionvariants pages 12-13)

**Ontology and evidence curation note.** Explicitly verified disease/phenotype terms are **MONDO:0859208 (Hengel-Maroofian-Schols syndrome)** and **HP:0001263 (Global developmental delay)**. Other requested HGNC, HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon **numeric CURIEs were not independently looked up in an ontology resource**; only their concept labels or proposed applications are given above, to avoid embedding plausible but unverified identifiers. Clinical percentages refer to the small human cohort; molecular signatures in fibroblasts, mouse, fly, and fish must each retain their corresponding evidence type. (OpenTargets Search: -BCAS3, hengel2021bialleliclossoffunctionvariants pages 1-2, hengel2021bialleliclossoffunctionvariants pages 9-11, liu2025knockoutofbcas3 pages 1-2)

References

1. (hengel2021bialleliclossoffunctionvariants pages 1-2): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

2. (hengel2021bialleliclossoffunctionvariants pages 12-13): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

3. (OpenTargets Search: Hengel-Maroofian-Schols syndrome-BCAS3): Open Targets Query (Hengel-Maroofian-Schols syndrome-BCAS3, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

4. (liu2025knockoutofbcas3 pages 13-14): Huihui Liu, Nianyi Sun, Zhenxing Liu, Jinze Li, and Xianqin Zhang. Knockout of bcas3 gene causes neurodevelopment defects in zebrafish. Biological Research, Jun 2025. URL: https://doi.org/10.1186/s40659-025-00615-4, doi:10.1186/s40659-025-00615-4. This article has 8 citations and is from a peer-reviewed journal.

5. (liu2025knockoutofbcas3 pages 1-2): Huihui Liu, Nianyi Sun, Zhenxing Liu, Jinze Li, and Xianqin Zhang. Knockout of bcas3 gene causes neurodevelopment defects in zebrafish. Biological Research, Jun 2025. URL: https://doi.org/10.1186/s40659-025-00615-4, doi:10.1186/s40659-025-00615-4. This article has 8 citations and is from a peer-reviewed journal.

6. (hengel2021bialleliclossoffunctionvariants pages 4-5): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

7. (hengel2021bialleliclossoffunctionvariants pages 7-9): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

8. (hengel2021bialleliclossoffunctionvariants pages 21-23): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

9. (hengel2021bialleliclossoffunctionvariants pages 11-12): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

10. (OpenTargets Search: -BCAS3): Open Targets Query (-BCAS3, 5 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

11. (hengel2021bialleliclossoffunctionvariants pages 5-6): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

12. (hengel2021bialleliclossoffunctionvariants media b9ef39c8): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

13. (hengel2021bialleliclossoffunctionvariants media 626dafe7): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

14. (liu2025knockoutofbcas3 pages 2-5): Huihui Liu, Nianyi Sun, Zhenxing Liu, Jinze Li, and Xianqin Zhang. Knockout of bcas3 gene causes neurodevelopment defects in zebrafish. Biological Research, Jun 2025. URL: https://doi.org/10.1186/s40659-025-00615-4, doi:10.1186/s40659-025-00615-4. This article has 8 citations and is from a peer-reviewed journal.

15. (hengel2021bialleliclossoffunctionvariants pages 9-11): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

16. (shetty2018rudhirabcas3isessential pages 7-10): Ronak Shetty, Divyesh Joshi, Mamta Jain, Madavan Vasudevan, Jasper Chrysolite Paul, Ganesh Bhat, Poulomi Banerjee, Takaya Abe, Hiroshi Kiyonari, K. VijayRaghavan, and Maneesha S. Inamdar. Rudhira/bcas3 is essential for mouse development and cardiovascular patterning. Scientific Reports, Apr 2018. URL: https://doi.org/10.1038/s41598-018-24014-w, doi:10.1038/s41598-018-24014-w. This article has 30 citations and is from a peer-reviewed journal.

17. (shetty2018rudhirabcas3isessential pages 3-5): Ronak Shetty, Divyesh Joshi, Mamta Jain, Madavan Vasudevan, Jasper Chrysolite Paul, Ganesh Bhat, Poulomi Banerjee, Takaya Abe, Hiroshi Kiyonari, K. VijayRaghavan, and Maneesha S. Inamdar. Rudhira/bcas3 is essential for mouse development and cardiovascular patterning. Scientific Reports, Apr 2018. URL: https://doi.org/10.1038/s41598-018-24014-w, doi:10.1038/s41598-018-24014-w. This article has 30 citations and is from a peer-reviewed journal.

18. (liu2025knockoutofbcas3 pages 5-7): Huihui Liu, Nianyi Sun, Zhenxing Liu, Jinze Li, and Xianqin Zhang. Knockout of bcas3 gene causes neurodevelopment defects in zebrafish. Biological Research, Jun 2025. URL: https://doi.org/10.1186/s40659-025-00615-4, doi:10.1186/s40659-025-00615-4. This article has 8 citations and is from a peer-reviewed journal.

19. (liu2025knockoutofbcas3 pages 7-11): Huihui Liu, Nianyi Sun, Zhenxing Liu, Jinze Li, and Xianqin Zhang. Knockout of bcas3 gene causes neurodevelopment defects in zebrafish. Biological Research, Jun 2025. URL: https://doi.org/10.1186/s40659-025-00615-4, doi:10.1186/s40659-025-00615-4. This article has 8 citations and is from a peer-reviewed journal.

20. (hengel2021bialleliclossoffunctionvariants pages 3-4): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

21. (hengel2021bialleliclossoffunctionvariants pages 14-21): Holger Hengel, Shabab B. Hannan, Sarah Dyack, Sara B. MacKay, Ulrich Schatz, Martin Fleger, Andreas Kurringer, Ghassan Balousha, Zaid Ghanim, Fowzan S. Alkuraya, Hamad Alzaidan, Hessa S. Alsaif, Tadahiro Mitani, Sevcan Bozdogan, Davut Pehlivan, James R. Lupski, Joseph J. Gleeson, Mohammadreza Dehghani, Mohammad Y.V. Mehrjardi, Elliott H. Sherr, Kendall C. Parks, Emanuela Argilli, Amber Begtrup, Hamid Galehdari, Osama Balousha, Gholamreza Shariati, Neda Mazaheri, Reza A. Malamiri, Alistair T. Pagnamenta, Helen Kingston, Siddharth Banka, Adam Jackson, Mathew Osmond, Angelika Rieß, Tobias B. Haack, Thomas Nägele, Stefanie Schuster, Stefan Hauser, Jakob Admard, Nicolas Casadei, Ana Velic, Boris Macek, Stephan Ossowski, Henry Houlden, Reza Maroofian, and Ludger Schöls. Bi-allelic loss-of-function variants in bcas3 cause a syndromic neurodevelopmental disorder. The American Journal of Human Genetics, 108:1069-1082, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.024, doi:10.1016/j.ajhg.2021.04.024. This article has 25 citations.

## Artifacts

- [Edison artifact artifact-00](BCAS3-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000029 I have extracted Figure 2A, which displays the phenotype frequencies with their respective numerators and denominators, and Figure ](BCAS3-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0859208` (4 mentions) - the report calls it "Hengel–Maroofian–Schöls syndrome; HEMARS", "Hengel-Maroofian-Schols syndrome"; MONDO calls it **Hengel-Maroofian-Schols syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0859208` - called "Hengel–Maroofian–Schöls syndrome; HEMARS", "Hengel-Maroofian-Schols syndrome"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619641` (1 mention)

2 of 3 terms resolved to a current term; the rest could not be looked up either way.