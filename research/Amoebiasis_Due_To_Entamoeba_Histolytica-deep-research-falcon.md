---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:52:43.656834'
end_time: '2026-12-14T18:02:17.896317'
duration_seconds: 574.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Amoebiasis due to Entamoeba histolytica
  mondo_id: MONDO:0019028
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Entamoeba histolytica infection; Amebiasis
provider_config:
  trajectory_id: be8f8442-9688-4f3f-a8c9-5fdea8b21e15
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: be8f8442-9688-4f3f-a8c9-5fdea8b21e15
trajectory_id: be8f8442-9688-4f3f-a8c9-5fdea8b21e15
answer_status: successful
citation_count: 106
reference_validation:
  total_references: 30
  verified: 30
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 1
  relevance_assessed: 30
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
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
  path: Amoebiasis_Due_To_Entamoeba_Histolytica-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Amoebiasis_Due_To_Entamoeba_Histolytica-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000042 The proposed treatment algorithm for
    amebic liver abscess (ALA) in Figure 5 categorizes management into uncomplicated
    and complicat'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Amoebiasis due to Entamoeba histolytica
- **MONDO ID:** MONDO:0019028 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Entamoeba histolytica infection; Amebiasis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Amoebiasis due to Entamoeba histolytica** covering all of the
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

# Disease-characteristics report: amoebiasis due to *Entamoeba histolytica*

**Disease identity and causal gene.** The causal agent is the protozoan *Entamoeba histolytica*, **not a human causal gene**; accordingly, the target disease has no established Mendelian causal gene. Human **LEPR** and **CREM**-region variants modify susceptibility, whereas parasite proteins such as the Gal/GalNAc lectin and EhADH contribute to virulence. Infection ranges from asymptomatic colonic carriage to invasive colitis and, less often, amebic liver abscess (ALA). This report refers specifically to *E. histolytica*, not the morphologically similar *E. dispar*. (duggal2011amutationin pages 1-2, guillen2023pathogenicityandvirulence pages 1-2, wojcik2018genomewideassociationstudy pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3)

**Evidence and terminology.** Dates and URLs below identify selected original investigations and specialist syntheses; a PMID is supplied where it was identifiable in the retrieved literature. Statements marked **human**, **animal**, **in vitro**, or **computational** distinguish the evidence setting. Frequencies from selected hospital cohorts are *not* population-wide phenotype frequencies. Ontology terms described as *suggestions* should be checked against the current ontology release before ingestion into a knowledge base.

## 1. Disease information and identifiers

Amoebiasis, amebiasis, entamoebiasis, *E. histolytica* infection, amoebic dysentery, amoebic colitis, and ALA describe infection or particular manifestations. Ingestion of infective cysts leads to intestinal trophozoites; a minority invade the colon or disseminate to the liver. The disease-level identifier supplied for this entry is **MONDO:0019028**; a confirmed disease-specific OMIM or Orphanet number was **not established** in the retrieved material and should not be invented. The trial registry explicitly maps amebiasis to **MeSH D000562**. **ICD-10 A06** is the amebiasis category, with clinical subcodes dependent on manifestation; an exact ICD-11 stem code was not independently verified. These are aggregated disease classifications, **not evidence that an individual patient has the disease**. Individual-patient observations cited below come instead from cohorts, trials and case series. (guillen2023pathogenicityandvirulence pages 1-2, NCT00366730 chunk 1, NCT02734264 chunk 1)

## 2. Etiology, susceptibility and protection

**Infectious and environmental cause.** Fecal contamination of water, food or hands transmits cysts; oral–anal exposure provides another documented route. Inadequate sanitation, crowding and exposure in endemic communities increase opportunity for infection. Travelers, migrants and men who have sex with men can present in non-endemic health systems. Malnutrition is associated with childhood infection; corticosteroid exposure can amplify invasive colitis and is especially important when infection is mistaken for inflammatory bowel disease (IBD). Alcohol use and male sex are associated with ALA, although their mechanisms and the degree of confounding by exposure remain uncertain. Ordinary family history reflects potentially shared exposures rather than Mendelian inheritance. No specific toxin, radiation, smoking exposure or occupational cause is established as necessary for this infection. (sharma2024updatesinmolecules pages 3-5, shirley2026amebiasisasa pages 4-7, duggal2011amutationin pages 1-2, guillen2023pathogenicityandvirulence pages 1-2, lees2025parasiticcolitismisdiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)

**Human genetic modifiers—not pathogenic disease variants.** In a **human** nine-year Dhaka follow-up of 185 children, the LEPR **rs1137101**, p.Gln223Arg (Q223R), **223R/G** allele was associated with recurrent infection: adjusted odds ratio (OR) **4.61**, 95% CI **1.55–13.7**, for more than three infections versus none in QR/RR versus QQ children. An independent male ALA case–control comparison reported RR versus QQ/QR OR **1.9**, 95% CI **1.10–3.27**. Allele-controlled **mice** carrying R showed greater mucosal injury and epithelial apoptosis, consistent with relatively protective Q223-associated leptin signaling and PI3K–AKT survival responses. These estimates describe susceptibility in sampled populations, not penetrance. The original abstract says: “Children carrying the allele for arginine (223R) were nearly 4 times more likely to have an infection.” [Duggal et al., March 2011, DOI 10.1172/JCI45294](https://doi.org/10.1172/JCI45294). (duggal2011amutationin pages 4-6, duggal2011amutationin pages 1-2)

A **human** GWAS in two Bangladeshi infant cohorts linked the **chromosome 10 CREM/CCNY/CUL2 region** to *E. histolytica*-positive diarrhea: each alternative **rs58000832 CA** allele was associated with **2.42-fold higher odds**, *P*meta = **6.05 × 10⁻⁹**. The insertion is **intergenic**, and linkage disequilibrium prevents assigning it definitively to CREM or declaring it the causal variant. CREM-knockout **mice** showed greater colitis susceptibility. A subsequent three-cohort analysis, published **27 June 2025**, found that the infection-resistant reference **C** allele at rs58000832 was associated with *lower* weight-for-age z score at one year (**−0.203 per allele; P = 0.001**); the reference **G** allele at rs2148483 had a corresponding estimate of **−0.161; P = 0.007**. Thus, an allele protective against parasite-associated diarrhea was associated with *worse nutrition* in these cohorts: a gene–environment trade-off, not a general claim that malnutrition protects against amoebiasis. Neither association is a clinical ACMG/AMP pathogenic classification. [Wojcik et al., September 2018, DOI 10.1128/mBio.01668-18](https://doi.org/10.1128/mBio.01668-18); [Brown et al., June 2025, DOI 10.1128/mbio.01390-25](https://doi.org/10.1128/mbio.01390-25). (brown2025thecampresponsive pages 1-2, brown2025thecampresponsive pages 2-4, wojcik2018genomewideassociationstudy pages 1-2)

**Protective biology.** Intact colonic **MUC2** mucus and VAMP8-mediated goblet-cell secretion impede epithelial contact: VAMP8 deletion increased epithelial adherence and injury in cultured cells and infected **mice**. A 2024 **mouse/ex-vivo** study found greater amoebic killing by neutrophils isolated from mice colonized with *Clostridium scindens*; neither bacterial supplementation nor host-genotype selection is an established clinical prevention strategy. Clean water, hygienic food handling, handwashing and sanitation remain the actionable environmental protections. (thompson2024ahighdimensionalplatform pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2, shirley2026amebiasisasa pages 9-10)

## 3. Phenotypes and patient impact

Approximately **90%** of infections are described as asymptomatic; the symptomatic fraction is commonly estimated near **10%**, with differing reviews giving approximately **10%–20%** depending on population and definition. **Suggested HPO labels below are mappings by meaning, not verified HPO identifier assignments.** Numeric symptom prevalences should not be imputed from the overall symptomatic fraction. (shirley2026amebiasisasa pages 2-4, guillen2023pathogenicityandvirulence pages 1-2, rossignol2007nitazoxanideinthe pages 1-2)

| Phenotype type and suggested HPO label | Onset, severity, trajectory and frequency | Functional impact and evidentiary limit |
|---|---|---|
| **Asymptomatic infection/carriage**; no symptom HPO assignment | May occur at any age; predominant outcome, approximately **80%–90%** of infections; may persist with cyst shedding if untreated. | No immediate symptoms, but possible ongoing transmission and later invasive disease. (steverding2025thehistoryof pages 1-2, guillen2023pathogenicityandvirulence pages 1-2, shirley2026amebiasisasa pages 7-9) |
| **Diarrhea**, abdominal pain/tenderness; suggested HPO *Diarrhea*, *Abdominal pain* | Gradual or acute/subacute intestinal symptoms; variable duration and severity; **no defensible universal per-symptom percentage** identified. | Impairs hydration, work or school attendance; recurrent illness can contribute to childhood growth concerns, but amoebiasis-specific EQ-5D/SF-36 estimates were not established. (guillen2023pathogenicityandvirulence pages 1-2, NCT02734264 chunk 1) |
| **Bloody diarrhea**, rectal bleeding and mucus; suggested HPO *Hematochezia*, *Diarrhea* | Invasive dysentery, potentially progressive; frequency among all infected individuals not established. | Anemia or dehydration may develop; bleeding warrants evaluation for alternative colitides. (shirley2026amebiasisasa pages 4-7, NCT02734264 chunk 1) |
| **Fever**, right-upper-quadrant pain, tender **hepatomegaly**; suggested HPO *Fever*, *Hepatomegaly*, *Abdominal pain* | ALA may appear weeks to years after exposure, often without preceding bowel symptoms. In **102 selected Senegalese ALA admissions**, the triad occurred in **78.4%**; mean presenting symptom duration **19.8 days**. | May require admission, analgesia, imaging or drainage; this triad frequency applies only to that hospital series. (shirley2026amebiasisasa pages 4-7, tendeng2026epidemiologypathologydiagnosis pages 1-2) |
| **Hepatic abscess**, sometimes pleural disease; suggested HPO *Hepatic abscess*, *Pleural effusion* | Variable size; in the same Senegalese series **92.2%** were solitary and **16.7%** ruptured. | Severe pain, impaired mobility and potentially intensive or surgical care. These are selected-case frequencies, not lifetime risks. (shirley2026amebiasisasa pages 4-7, tendeng2026epidemiologypathologydiagnosis pages 1-2) |
| **Bowel ulceration/perforation**, peritonitis, shock; suggested HPO *Intestinal perforation*, *Peritonitis* | Uncommon fulminant, rapidly progressive complications; population frequencies not established. | Medical/surgical emergency with potential death. A 2024 fatal perforation case illustrates severity but supplies no incidence estimate. (shirley2026amebiasisasa pages 4-7, lees2025parasiticcolitismisdiagnosis pages 1-2) |
| **Inflammatory/laboratory changes**; suggested HPO *Leukocytosis*, *Elevated alkaline phosphatase* | Neutrophilic leukocytosis and increased alkaline phosphatase commonly accompany ALA; individual frequencies and specific LOINC mappings were not established. | Useful ancillary findings, **not** etiologic confirmation or validated prognostic biomarkers. (shirley2026amebiasisasa pages 4-7) |

There is no established amoebiasis-specific behavioral or psychiatric phenotype. Growth impairment in repeatedly exposed children is a potential downstream functional concern, not a defining diagnostic symptom; the direction of genetic associations with nutrition is complex. (brown2025thecampresponsive pages 1-2, brown2025thecampresponsive pages 2-4)

## 4. Human genetics, parasite molecular biology and omics

**No inherited syndrome.** LEPR and CREM-region findings are **germline host susceptibility associations**. There is no disease-defining human pathogenic allele, penetrance value, inheritance mode, anticipation, germline mosaicism, founder mutation, consanguinity requirement, carrier frequency, chromosome abnormality or clinically useful gnomAD threshold for this infection. Somatic-cancer mutation frameworks, HGNC IDs for parasite genes and ClinVar pathogenic/likely pathogenic labels for these association SNPs would be inappropriate. Reference and alternative alleles at the CREM locus must not be conflated: **rs2148483 G>A** and **rs58000832 C>CA** have alternative-allele frequencies of approximately **0.197–0.230** in the analyzed Bangladeshi cohorts, *not* global frequencies. (duggal2011amutationin pages 1-2, brown2025thecampresponsive pages 2-4, wojcik2018genomewideassociationstudy pages 1-2)

**Parasite virulence genes/proteins.** Gal/GalNAc lectin mediates mucin/epithelial adhesion; parasite cysteine proteases weaken mucus and other barriers; and **EhADH**, associated with the EhCP112 cysteine-protease complex and ESCRT trafficking, supports tissue damage. In **2024 parasite-overexpression, epithelial-cell, mouse-colon and hamster-liver experiments**, the EhADH Bro1 domain increased epithelial permeability and liver damage; this does not identify a human pathogenic variant or establish clinical drug efficacy. Manipulating parasite **EhPTEN1** altered phosphoinositide-dependent endocytosis, motility and trogocytosis **in vitro**: overexpression *reduced* phago-/trogocytosis, while silencing gave the opposite effect. [Zanatta et al., 11 July 2024, DOI 10.3390/ijms25147609](https://doi.org/10.3390/ijms25147609); [Kadri et al., 2 May 2022, DOI 10.1371/journal.ppat.1010147](https://doi.org/10.1371/journal.ppat.1010147). (kadri2022ptendifferentiallyregulates pages 1-2, thompson2024ahighdimensionalplatform pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3)

**Expression, metabolic and epigenetic evidence.** In **2024 THP-1 macrophage culture**, parasite extracellular vesicles altered immune cytokine responses, damped pSTAT6-associated type-2 signaling, and reduced host oxidative phosphorylation and ATP production; these are cell-line observations, **not a validated patient metabolomic signature**. In **2025 primary-cell experiments**, vesicles from parasite clones induced monocyte CD38 and NF-κB/TNF/IL-17-associated transcription, with stronger cytokine release from male-derived cells; parasite EV proteomics and miRNA data were deposited as **PRIDE PXD059636**, with sequencing **PRJNA1201928** and **PRJNA1202027**. Human pediatric transcriptomics/plasma metabolomics and conditional *Crem*-deletion **mice** connect CREM-region variation to mitochondrial-associated expression, but do not yield a clinical omics assay. A **2024 computational** promoter survey found **2,578 predicted parasite heat-shock response elements**; predicted transcription-factor docking does **not** demonstrate human disease-associated epigenetic reprogramming. Disease-specific validated host DNA methylation, spatial transcriptomic, single-cell atlas, lipidomic diagnostic signature and clinical CRISPR screen were not identified. [Chowdhury et al., 2024, DOI 10.1155/2024/7325606](https://doi.org/10.1155/2024/7325606); [Honecker et al., 10 April 2025, DOI 10.1371/journal.pntd.0012997](https://doi.org/10.1371/journal.pntd.0012997); [Dorantes-Palma et al., 21 January 2024, DOI 10.3390/ijms25021319](https://doi.org/10.3390/ijms25021319). (brown2025thecampresponsive pages 1-2, honecker2025entamoebahistolyticaextracellular pages 1-2, dorantespalma2024screeningandstructural pages 1-2, chowdhury2024extracellularvesiclesderived pages 1-2)

The following structured synopsis separates findings with clinical support from experimental explanations.

| Factor or intervention | Evidence and quantitative finding | Interpretation | Evidence grade and setting | Source |
|---|---|---|---|---|
| **Host LEPR rs1137101 (Q223R)** | In 185 Dhaka children followed for 9 years, carriers of the **223R risk allele** had adjusted OR **4.61** (95% CI 1.55–13.7; *P*=0.006) for >3 versus 0 infections. R-allele mice showed greater susceptibility, mucosal destruction and epithelial apoptosis. | A reproducible **host susceptibility modifier**, not a Mendelian cause of amoebiasis; Q223-associated leptin–PI3K–AKT survival signaling appears protective. | **Moderate:** longitudinal human association plus allele-controlled mouse validation | [Duggal et al., 2011](https://doi.org/10.1172/JCI45294) (duggal2011amutationin pages 1-2, duggal2011amutationin pages 4-6) |
| **CREM-region rs58000832** | In two Bangladeshi birth cohorts, each **CA alternative allele** conferred **2.42-fold higher odds** of diarrhea-associated *E. histolytica* infection (*P*meta=6.05×10⁻⁹). In 2025, the infection-resistant reference C allele was associated with lower weight-for-age score (β=−0.203 per allele; *P*=0.001), indicating an infection–nutrition trade-off. | Genome-wide significant **susceptibility locus**, but the insertion is intergenic and not proven causal; it must not be recorded as the disease’s causal gene or as a pathogenic ACMG variant. | **Moderate:** human GWAS with independent cohorts, transcriptomics/metabolomics and mouse functional support | [Wojcik et al., 2018](https://doi.org/10.1128/mBio.01668-18); [Brown et al., 2025](https://doi.org/10.1128/mbio.01390-25) (brown2025thecampresponsive pages 1-2, brown2025thecampresponsive pages 2-4, wojcik2018genomewideassociationstudy pages 1-2) |
| **Host VAMP8-dependent mucin exocytosis** | VAMP8 ablation impaired MUC2 secretion and **increased** amoebic epithelial adherence, caspase-3/9-associated cell death and IL-1α/IL-1β/TNF responses in cultured human goblet cells and *Vamp8*⁻/⁻ mice. | Normal VAMP8 function is protective; **the knockout is not protective**. This supports mucus secretion as an upstream innate barrier mechanism. | **Moderate experimental:** human-cell perturbation plus knockout-mouse infection | [Cornick et al., 2017](https://doi.org/10.1128/mBio.01323-17) (cornick2017entamoebahistolyticainduced pages 1-2) |
| **Parasite EhADH/ALIX Bro1 domain** | Trophozoites overexpressing Bro1 increased epithelial-monolayer destruction and permeability, mouse-colon permeability and hamster-liver damage; pull-down/mass spectrometry linked Bro1 to Gal/GalNAc lectin, cysteine proteases, ESCRT and cytoskeletal proteins. | A **parasite virulence factor**, not a human causal gene or clinically validated drug target. | **Low-to-moderate experimental:** engineered trophozoites, cell culture, mouse and hamster models | [Zanatta et al., 2024](https://doi.org/10.3390/ijms25147609) (zanatta2024entamoebahistolyticaehadh pages 1-3) |
| ***E. histolytica* extracellular vesicles** | Parasite EVs were internalized by THP-1-derived macrophages, altered M1/M2 cytokines, suppressed type-2-associated pSTAT6 responses and reduced oxidative phosphorylation and ATP production. | Supports EV-mediated immune and metabolic reprogramming, but clinical relevance and direction of net protection versus injury remain unproven. | **Low experimental:** single transformed human macrophage cell line, in vitro | [Chowdhury et al., 2024](https://doi.org/10.1155/2024/7325606) (chowdhury2024extracellularvesiclesderived pages 1-2) |
| **Metronidazole followed by paromomycin** | In invasive colitis or liver abscess, tissue-active metronidazole is followed by a luminal agent because nitroimidazoles do not reliably eradicate intestinal cyst carriage. A 2024 review reports symptom resolution within about 72 hours in uncomplicated liver abscess and approximately **10% relapse** when luminal therapy is omitted. | Current standard strategy: treat invasive trophozoites first, then eradicate luminal cysts; treatment is **not genotype guided**. | **Moderate clinical standard:** longstanding practice supported by reviews, observational studies and older trials | [Kumar et al., 2024](https://doi.org/10.4254/wjh.v16.i3.316) (shirley2026amebiasisasa pages 7-9, kumar2024amebicliverabscess pages 1-2, kumar2024amebicliverabscess pages 5-8) |
| **Nitazoxanide** | In a small randomized placebo-controlled intestinal-amoebiasis study, microbiological clearance occurred in **94% (32/34)** with nitazoxanide versus **43% (13/30)** with placebo (*P*<0.0001); symptom resolution was 94% versus 50%. | Promising alternative, but not established as equivalent to standard combination therapy; limitations include small samples, short follow-up, one region and industry involvement. | **Moderate clinical:** randomized double-blind trial, limited external validity | [Rossignol et al., 2007](https://doi.org/10.1016/j.trstmh.2007.04.001); [NCT00366730](https://clinicaltrials.gov/study/NCT00366730); [NCT00366236](https://clinicaltrials.gov/study/NCT00366236) (NCT00366730 chunk 1, NCT00366236 chunk 1, rossignol2007nitazoxanideinthe pages 1-2) |


*Table: Evidence-graded host susceptibility, barrier and parasite mechanisms, and clinically relevant interventions for *Entamoeba histolytica*. Human risk loci are modifiers—not causal disease genes—and experimental findings are separated from established clinical care.*

## 5. Environment and infectious-agent information

The **pathogen itself** is the necessary trigger; its infective cyst persists outside the host and is acquired principally through fecal–oral exposure. Lack of safe drinking water, contaminated raw food and inadequate sanitation are relevant exposures; sexual contact involving fecal exposure is another transmission context. Drinking untreated water was associated with *intestinal protozoa as a group*, not species-confirmed amoebiasis, in one **2024** Jakarta cross-sectional study; its *E. histolytica/dispar* result **cannot** be reported as *E. histolytica*-specific prevalence. There is no established insect-vector stage. Alcohol consumption is an ALA association rather than proof of a direct alcohol-induced lesion; smoking and exercise have no established disease-specific effect. (sharma2024updatesinmolecules pages 3-5, dini2025amoebiccolonizationin pages 1-2, guillen2023pathogenicityandvirulence pages 1-2, kumar2024amebicliverabscess pages 1-2, cooney2024recentadvancesin pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain**—the first steps are established life-cycle biology; mechanisms from cell or animal systems are explicitly identified as such:

1. **Exposure to fecally contaminated material leads to ingestion of infective *E. histolytica* cysts**, which leads to excystation and colonic trophozoite colonization. (dini2025amoebiccolonizationin pages 1-2, cooney2024recentadvancesin pages 1-2)
2. **Colonization leads to lectin-mediated binding to colonic MUC2**, which leads either to **noninvasive persistence and cyst shedding** or, if mucus/host defenses fail, closer epithelial contact. *Which exposed person takes each branch remains incompletely predictable.* (guillen2023pathogenicityandvirulence pages 1-2, thompson2024ahighdimensionalplatform pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2)
3. **Inadequate mucus protection plus parasite proteolysis leads to epithelial contact and barrier damage**, which enables adhesion, cytotoxicity and tissue entry. VAMP8 knockout demonstrates the defensive branch **in cultured goblet cells and mice**; extrapolating a quantitative human effect is inferred. (cornick2017entamoebahistolyticainduced pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3)
4. **Adhesion and parasite actin/phosphoinositide trafficking lead to trogocytosis of living host cells**, which leads to their death and promotes tissue invasion. EhPTEN1 manipulation supports the parasite-trafficking link **in vitro**. (kadri2022ptendifferentiallyregulates pages 1-2, miller2022entamoebahistolyticadevelops pages 1-3)
5. **Cell injury and parasite molecules lead to innate-cell recruitment and inflammatory signaling**, which can cause further mucosal damage and, through ulceration, bloody diarrhea. Neutrophils can also **kill parasites**—a protective branch demonstrated in **mouse-derived cells**; parasite-vesicle effects on macrophages/monocytes are chiefly **in vitro**. (honecker2025entamoebahistolyticaextracellular pages 1-2, chowdhury2024extracellularvesiclesderived pages 1-2, thompson2024ahighdimensionalplatform pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2)
6. **Deep colonic invasion leads to portal-venous dissemination**, which can result in hepatic trophozoite injury and necrosis and then an abscess with fever, right-upper-quadrant pain and hepatomegaly. The specific contribution of each immune mediator to *human* abscess formation is partly **inferred** from experimental systems. (shirley2026amebiasisasa pages 4-7, tendeng2026epidemiologypathologydiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)
7. **Abscess expansion or bowel necrosis leads to rupture or extension**, which can result in peritonitis, pleural/pericardial disease, shock or death; this is a severe, **non-obligatory branch**. (shirley2026amebiasisasa pages 4-7, tendeng2026epidemiologypathologydiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)

**Upstream versus downstream detail.** Trogocytosis is not simply clearance of previously killed cells: live-cell nibbling was shown to contribute to killing and tissue invasion in a landmark **cell/tissue** experiment. Subsequent **in-vitro** work showed that amoebae acquire human membrane proteins during nibbling; reduced surface complement C3b deposition, acquisition of CD59 and protection conferred by introduced CD46 or CD55 offer a plausible complement-evasion route during dissemination. These studies do not quantify its contribution to individual human liver abscesses. [Ralston et al., April 2014, DOI 10.1038/nature13242](https://doi.org/10.1038/nature13242); [Miller et al., 2022, DOI 10.1128/mbio.03163-21](https://doi.org/10.1128/mbio.03163-21). (kadri2022ptendifferentiallyregulates pages 1-2, miller2022entamoebahistolyticadevelops pages 1-3)

Host **LEPR–PI3K–AKT–BCL2** survival signaling and **VAMP8–MUC2** secretion are candidate upstream protection; NF-κB, TNF and cytokine-associated recruitment are inflammatory downstream responses. *E. histolytica* is adapted to low-oxygen gut conditions, and redox-dependent nitroimidazole activation is therapeutically important; mitochondrial gene-expression changes reported for the **host** CREM association should **not** be misreported as parasite mitochondrial dysfunction. Suggested **GO biological processes**, subject to identifier validation: *mucus secretion*, *epithelial cell apoptotic process*, *endocytosis*, *actin cytoskeleton organization*, *innate immune response*, *neutrophil chemotaxis*, *inflammatory response*, *complement activation* and *response to oxidative stress*. Suggested **CL cell types**: intestinal goblet cell, intestinal epithelial cell, neutrophil, monocyte, macrophage and hepatocyte; parasite trophozoites are an organismal life stage, not a human CL cell type. (duggal2011amutationin pages 4-6, brown2025thecampresponsive pages 1-2, honecker2025entamoebahistolyticaextracellular pages 1-2, kadri2022ptendifferentiallyregulates pages 1-2, thompson2024ahighdimensionalplatform pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2)

## 7. Anatomy and localization

The **digestive system** is primary: colonic lumen, **cecum and ascending colon**, sometimes rectum, colonic mucus/epithelium, lamina propria and submucosa; ulcers can have characteristic flask-shaped submucosal extension. The **liver**, usually a **solitary right-lobe** focus in selected ALA series, is the main secondary organ. Extension may involve peritoneum, pleura and pericardium; distant lung or brain disease is uncommon. These lesions are **not obligatorily unilateral**: right-lobe *predominance* must not exclude left-lobe or multiple ALA. Suggested UBERON labels, with IDs requiring verification: *colon*, *cecum*, *rectum*, *intestinal mucosa*, *liver*, *right lobe of liver*, *pleura* and *peritoneum*. Suggested GO cellular components: *extracellular vesicle*, *plasma membrane*, *mucin granule*, *actin cytoskeleton*, *phagocytic cup*, *lysosome* and *nucleus*; a suggested compartment is **not** proof of pathology in every patient. (shirley2026amebiasisasa pages 4-7, kadri2022ptendifferentiallyregulates pages 1-2, miller2022entamoebahistolyticadevelops pages 1-3, cornick2017entamoebahistolyticainduced pages 1-2, tendeng2026epidemiologypathologydiagnosis pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3)

## 8. Temporal development

Infection is **acquired rather than congenital** and occurs in children and adults. A recent review describes an approximately **2–3-week incubation**, with substantial variation; invasive bowel symptoms can be gradual over weeks, while ALA may arise months or even years after exposure and may have no contemporaneous diarrhea. Untreated carriage can persist and shed cysts. Clinical stages for knowledge-base purposes are **exposure → luminal colonization → invasive colitis → possible portal dissemination/ALA → possible rupture or resolution**, **not** a validated formal staging system. Uncomplicated treated ALA frequently improves clinically within roughly **72 hours** of effective tissue therapy, whereas radiographic resolution may take longer; nonresponse or rupture is a window for prompt reassessment and source control. Chronic persistent or recurrent disease is possible, but **lifelong disease is not intrinsic** to adequately eradicated infection. (sharma2024updatesinmolecules pages 3-5, shirley2026amebiasisasa pages 4-7, shirley2026amebiasisasa pages 7-9, kumar2024amebicliverabscess pages 5-8)

## 9. Population, inheritance and burden

No autosomal, X-linked or mitochondrial inheritance applies. Infection can be geographically endemic in parts of South Asia, Africa and Latin America; travelers and migrants account for some cases elsewhere. The oft-repeated **40–50 million cases and 55,000–100,000 deaths annually** are **heterogeneous historical estimates**, not a verified 2024 count; species misclassification and surveillance gaps make precise worldwide prevalence/incidence per 100,000 unavailable from the retrieved studies. A 2024 specialist review cites approximately **55,000 deaths and 2.2 million disability-adjusted life-years** annually from earlier estimates; these should be recorded with source/date and uncertainty. (guillen2023pathogenicityandvirulence pages 1-2, kumar2024amebicliverabscess pages 1-2, cooney2024recentadvancesin pages 1-2)

For a concrete **2024-period human clinical estimate**, a Northern India retrospective series published **December 2024** evaluated **725 liver-abscess patients**, with **82.3% classified ALA** and **85.93% male across the whole liver-abscess cohort**. These are hospital case-mix figures, **not general-population incidence or a population-wide sex ratio**; classification included clinical/serological evidence. The 2026 Senegalese referral series found **80.4% male among 102 ALA admissions**. Children can be affected but ALA disproportionately presents in adult men. The nine-year Bangladeshi cohort's approximately **90% ever-infected** reflects intense exposure in a particular community, **not global prevalence**. [Gupta et al., December 2024, DOI 10.7759/cureus.75454](https://doi.org/10.7759/cureus.75454); [Tendeng et al., 24 July 2026, DOI 10.1097/MS9.0000000000005352](https://doi.org/10.1097/MS9.0000000000005352). (duggal2011amutationin pages 1-2, tendeng2026epidemiologypathologydiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)

## 10. Diagnosis and screening

**Clinical pathway.** Suspect *E. histolytica* in compatible dysentery or colitis with relevant exposure; request a **species-specific stool nucleic-acid test** when available, or a validated *E. histolytica*-specific stool antigen assay. Stool microscopy can show cysts/trophozoites and ingested red cells but **cannot reliably distinguish *E. histolytica* from *E. dispar***. A **2025** multicenter comparison across **18 Italian laboratories and 355 stools** concluded that molecular assays were important for correctly identifying *E. histolytica*, while specimen processing and DNA extraction influenced results. Neither a stool microscopy-positive *Entamoeba* complex nor a positive nonspecific antibody by itself proves current species-confirmed intestinal disease. [Di Pietra et al., August 2025, DOI 10.1186/s13071-025-06879-9](https://doi.org/10.1186/s13071-025-06879-9). (shirley2026amebiasisasa pages 4-7, shirley2026amebiasisasa pages 7-9, pietra2025comparativeanalysisof pages 1-2)

For **suspected ALA**, ultrasound or CT localizes the lesion; blood count and liver tests support severity assessment, **not etiology**. Combine imaging and exposure with serology, recognizing that antibodies may be absent early or remain positive after old exposure; if drainage/aspiration is clinically indicated, parasite-specific PCR or antigen testing of aspirate can assist while bacterial culture helps identify pyogenic or mixed abscess. A 2024 review cites aspirate-PCR sensitivity **84%–100%** and specificity near **100%** across cited studies and describes one comparison of real-time PCR versus aspirate antigen ELISA sensitivity (**97% versus 40%**); these are **study-dependent**, not guaranteed test properties. Sampling before therapy may improve yield. Colonoscopy with biopsy is reserved for appropriate unresolved or severe colitis, where trophozoites and ulceration may be seen; avoid mistaking an ameboma for cancer. (shirley2026amebiasisasa pages 4-7, shirley2026amebiasisasa pages 7-9, kumar2024amebicliverabscess pages 5-8)

**Differential diagnosis:** bacterial dysentery including *Shigella*, IBD, other infectious colitis and colorectal malignancy for bowel disease; pyogenic or fungal abscess, echinococcosis and malignancy for a liver lesion. Empirical corticosteroids for presumed IBD before considering amoebiasis can be dangerous. A **2025 review of published cases**, which is highly selected rather than a population study, documented major morbidity or death in **10/13 steroid-exposed** versus **2/20 non-steroid-exposed** reported amoebiasis cases; this association does not establish a general-patient absolute risk. [Lees et al., 2025, DOI 10.1136/bmjgast-2025-002080](https://doi.org/10.1136/bmjgast-2025-002080). (shirley2026amebiasisasa pages 4-7, lees2025parasiticcolitismisdiagnosis pages 1-2)

**Genetic/omics testing:** do **not** order host WGS, WES, gene panels, LEPR/CREM genotyping, CMA, karyotype, FISH, mitochondrial sequencing, repeat testing or liquid biopsy to diagnose routine amoebiasis. Molecular **parasite** PCR is microbiological testing, not testing for a familial genetic condition. RNA-seq, proteomics, metabolomics and epigenomics remain research tools. No newborn, carrier, prenatal or population-wide asymptomatic screening program was established. Targeted testing can be considered in high-exposure contexts when clinically warranted, particularly before immunosuppression, with confirmation and local expert guidance. (brown2025thecampresponsive pages 1-2, honecker2025entamoebahistolyticaextracellular pages 1-2, shirley2026amebiasisasa pages 7-9, lees2025parasiticcolitismisdiagnosis pages 1-2, wojcik2018genomewideassociationstudy pages 1-2)

## 11. Outcomes and prognosis

Most infections do not progress to symptomatic invasive disease. Appropriately treated uncomplicated colitis/ALA generally has good recovery potential; **5- or 10-year survival and inherited-disease life-expectancy measures are not meaningful standard endpoints** here. In a **2024** North Indian liver-abscess cohort, reported ALA mortality was **1.6%**; in the **2026** Senegalese ALA surgical referral series, **1/102 (1%)** died, while **16.7%** had rupture. These figures are conditioned on selection, local diagnostics and treatment, and **must not** be presented as worldwide case-fatality. Fulminant colitis, perforation, abscess rupture and extension into the thorax or pericardium are major prognostic threats. (shirley2026amebiasisasa pages 4-7, tendeng2026epidemiologypathologydiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)

Larger or subcapsular abscesses, rupture, persistent fever or pain, multiple lesions and delayed source control guide clinical reassessment; hypoalbuminemia and childhood were associated with rupture in the small Senegalese referral series. Neither LEPR genotype, serum cytokines, parasite EV proteins nor a formal ALA omics classifier is a validated clinical prognostic marker. Patient-reported EQ-5D, SF-36 and disease-specific long-term disability estimates were not established in the inspected sources. (shirley2026amebiasisasa pages 4-7, brown2025thecampresponsive pages 1-2, tendeng2026epidemiologypathologydiagnosis pages 1-2, kumar2024amebicliverabscess pages 1-2)

## 12. Treatment and applications

**Algorithm.** First distinguish genuine *E. histolytica* infection from the nonpathogenic *Entamoeba* complex; stabilize dehydration and manage complications. **Confirmed asymptomatic carriage:** give a **luminal agent**, usually **paromomycin** where available. **Invasive colitis or ALA:** administer a **tissue-active nitroimidazole**—usually **metronidazole**, sometimes **tinidazole**—**followed by paromomycin** to clear remaining intestinal infection. A 2026 specialist synthesis gives illustrative, jurisdiction-dependent adult regimens of metronidazole **500–750 mg orally three times daily for 7–10 days** for mild/moderate colitis, intravenous therapy when severe, and paromomycin **25–35 mg/kg/day orally in three doses for seven days**; tinidazole **2 g daily** is a shorter-course alternative. Pediatric, pregnancy, hepatic-disease and drug-interaction decisions require clinician-specific prescribing references rather than automatic extrapolation from this entry. Nitroimidazoles require reductive activation in the parasite and injure cellular macromolecules; minimally absorbed paromomycin inhibits luminal parasite protein synthesis. **Suggested NCIT intervention labels**—*Metronidazole*, *Tinidazole*, *Paromomycin*, *Percutaneous Drainage* and *Colectomy*—require code validation; **suggested ChEBI labels** are the corresponding drug chemical entities, with IDs likewise unverified. (shirley2026amebiasisasa pages 7-9, shirley2026amebiasisasa pages 9-10, kumar2024amebicliverabscess pages 5-8)

**ALA intervention:** most uncomplicated abscesses start with medication rather than automatic drainage. The **2024 reviewed algorithm, inspected as a cropped Figure 5**, recommends considering upfront percutaneous intervention for high-risk findings, reassessing a nonresponding uncomplicated lesion after approximately **3–5 days**, and using drainage with medical therapy for complicated disease; individual lesion size alone is insufficient to mandate drainage. The figure describes thresholds around **<5 cm, 5–10 cm and >10 cm**, but these are a proposed clinical pathway, **not universally validated cutoffs**. Catheter drainage, occasionally surgery, addresses rupture, severe complications or persistent collections; perforated necrotizing colitis can require urgent colectomy. [Kumar et al., 27 March 2024, DOI 10.4254/wjh.v16.i3.316](https://doi.org/10.4254/wjh.v16.i3.316). (kumar2024amebicliverabscess pages 1-2, kumar2024amebicliverabscess pages 5-8, kumar2024amebicliverabscess media f4e01fe6)

**Benefit, toxicity and emerging options.** Metronidazole can cause nausea, metallic taste and, particularly with prolonged exposure, neuropathy; tinidazole may be better tolerated. Luminal therapy matters because tissue therapy does not reliably clear cyst carriage. In a small **human randomized, double-blind, placebo-controlled** Egyptian nitazoxanide study, **32/34 (94%)** treated versus **13/30 (43%)** placebo recipients had parasite-negative follow-up stools, and **32/34 (94%)** versus **15/30 (50%)** had symptom resolution shortly after treatment. High placebo clearance, small sample and short follow-up prevent equating this with established standard combination therapy; **17** additional hepatic cases were nonrandomized. [Rossignol et al., 2007, DOI 10.1016/j.trstmh.2007.04.001; PMID **17658567**](https://doi.org/10.1016/j.trstmh.2007.04.001). The underlying registry records are [NCT00366730](https://clinicaltrials.gov/study/NCT00366730) and [NCT00366236](https://clinicaltrials.gov/study/NCT00366236). (NCT00366730 chunk 1, NCT00366236 chunk 1, rossignol2007nitazoxanideinthe pages 1-2)

A **2023 laboratory** study of ALA isolates measured mean IC₅₀ **20.01 µM** for metronidazole, **16.1 µM** for tinidazole and **3.06 µM** for investigational **andrographolide**. It did **not** establish widespread clinical metronidazole resistance or andrographolide efficacy in patients; detection of **nimE in stool** must not be mistaken for proof that parasite isolates carried it—the authors reported **no nim gene in their *E. histolytica* isolates**. [Singh et al., 27 July 2023, DOI 10.1038/s41598-023-39382-1; PMID **37500681**](https://doi.org/10.1038/s41598-023-39382-1). (shirley2026amebiasisasa pages 13-14, shirley2026amebiasisasa pages 9-10)

Auranofin is a **repurposing candidate**, not established care: [NCT02089048](https://clinicaltrials.gov/study/NCT02089048) studied **15 healthy volunteers** for pharmacokinetics, and the GI-protozoa phase IIa registry [NCT02736968](https://clinicaltrials.gov/study/NCT02736968) enrolled largely non-amebiasis participants; the specialist review reports only **one confirmed amoebiasis participant**, making an amoebiasis efficacy conclusion untenable. Disulfiram plus zinc and vaccine immunogens remain investigational. There is **no indicated host genotype-guided therapy, gene therapy, cell therapy, approved RNA therapy, antiamoebic monoclonal antibody or routine rehabilitation protocol**. Oral/IV fluids, electrolyte correction, nutrition and analgesia are supportive measures as clinically indicated. (shirley2026amebiasisasa pages 9-10, NCT02089048 chunk 1, NCT02736968 chunk 1, rossignol2007nitazoxanideinthe pages 1-2)

## 13. Prevention

**Primary:** safe drinking water and food, sanitation and effective hand hygiene reduce fecal–oral exposure; safer practices that avoid fecal exposure during sex address the sexual route. **Secondary:** recognize compatible illness, use species-discriminating tests, and treat **confirmed** asymptomatic carriers to interrupt cyst shedding; assess amebiasis before immunosuppression in an exposed person with unexplained colitis. **Tertiary:** promptly treat invasive disease, complete subsequent luminal therapy, monitor response and drain appropriately selected complications. There is **no licensed human vaccine**, no established population prophylactic drug and no genetic carrier-screening or prenatal-prevention strategy. Gal/GalNAc lectin and other vaccine constructs have preclinical animal evidence, **not demonstrated human protection**. No insect vector control is indicated. (dini2025amoebiccolonizationin pages 1-2, shirley2026amebiasisasa pages 7-9, shirley2026amebiasisasa pages 9-10, lees2025parasiticcolitismisdiagnosis pages 1-2, kumar2024amebicliverabscess pages 5-8)

## 14. Other species and natural disease

Humans are the main reservoir; **nonhuman primates** and occasionally **dogs** may harbor related or potentially transmissible *Entamoeba*, but the magnitude and direction of *E. histolytica*-specific animal-to-human transmission remain uncertain. Species-level sequencing matters: an animal microscopy result reported only as “*Entamoeba* spp.” cannot establish natural *E. histolytica* disease. A 2025 zoo investigation identified *E. dispar*, *E. hartmanni* and *E. nuttalli* in various animals—**not evidence that they were infected with *E. histolytica***. The pathogen taxon is *E. histolytica*; numeric **NCBI Taxonomy IDs** for parasite or host and breed-level **VBO IDs** were not verified and should remain unset. No breed-specific genetic disorder or cross-species ortholog of a human *causal disease gene* applies. [Dini et al., October 2025, DOI 10.1007/s40588-025-00259-8](https://doi.org/10.1007/s40588-025-00259-8); [Esteban-Sánchez et al., January 2025, DOI 10.3390/ani15010090](https://doi.org/10.3390/ani15010090). (sharma2024updatesinmolecules pages 3-5, dini2025amoebiccolonizationin pages 1-2)

## 15. Experimental models and translational limitations

**In-vitro human-cell models:** goblet-like epithelial monolayers, THP-1-derived macrophages, human monocytes, and living-cell trogocytosis assays resolve adhesion, barrier and immune mechanisms but do not recreate transmission or whole-organism prognosis. **Induced mouse intestinal models:** intracecal parasite challenge and **Lepr-Q223R**, **Vamp8-null** or **Crem-deletion** backgrounds test host susceptibility; colonization and inflammatory lesions approximate selected aspects of human colitis, while infectivity can be variable and natural human fecal–oral infection is not reproduced. **Hamster hepatic models** reproduce experimental liver injury and permit comparison of engineered parasite EhADH domains, without proving corresponding human abscess incidence. A 2024 **spectral-flow mouse-neutrophil/parasite coculture** offers high-dimensional cell-interaction measurements; no validated disease-specific human single-cell clinical test follows from that platform. An *Entamoeba muris* mouse system concerns a **different species**, and must not be entered as natural mouse disease caused by *E. histolytica*. Appropriate resources include experimental-study records, parasite genome repositories, GEO/SRA and **PRIDE PXD059636**; an MGI genotype should only be attached when its actual mouse allele has been independently verified. (duggal2011amutationin pages 4-6, brown2025thecampresponsive pages 1-2, honecker2025entamoebahistolyticaextracellular pages 1-2, kadri2022ptendifferentiallyregulates pages 1-2, thompson2024ahighdimensionalplatform pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2, wojcik2018genomewideassociationstudy pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3)

**Key evidence excerpts for database entry.** Exact short abstract quotations include: “Children carrying the allele for arginine (223R) were nearly 4 times more likely to have an infection” (**human/mouse**, Duggal 2011); “each additional risk allele of rs58000832 conferred 2.42 increased odds” (**human GWAS**, Wojcik 2018); “loss of VAMP8 increased *E. histolytica* adherence to epithelial cells” (**cell/mouse**, Cornick 2017); and “EhEVs stimulated Mϕ to reduce their energy demand by suppressing oxidative phosphorylation (OXPHOS) and adenosine triphosphate (ATP) production” (**in vitro**, Chowdhury 2024). These quotations refer to the cited studies and **must not be generalized into universal patient findings**. (duggal2011amutationin pages 1-2, chowdhury2024extracellularvesiclesderived pages 1-2, cornick2017entamoebahistolyticainduced pages 1-2, wojcik2018genomewideassociationstudy pages 1-2)

**Knowledge-base curation warning.** Record the organism as the **etiologic agent**, LEPR/CREM as **host susceptibility modifiers**, and EhADH/lectin/proteases as **parasite virulence factors**. Leave unsupported OMIM/Orphanet, ICD-11, ontology numeric identifiers, pathogenic-variant designations, global current incidence and population-level phenotype frequencies **unpopulated rather than guessed**. (brown2025thecampresponsive pages 2-4, dini2025amoebiccolonizationin pages 1-2, wojcik2018genomewideassociationstudy pages 1-2, zanatta2024entamoebahistolyticaehadh pages 1-3, kumar2024amebicliverabscess pages 1-2)

References

1. (duggal2011amutationin pages 1-2): Priya Duggal, Xiaoti Guo, Rashidul Haque, Kristine M. Peterson, Stacy Ricklefs, Dinesh Mondal, Faisal Alam, Zannatun Noor, Hans P. Verkerke, Chelsea Marie, Charles A. Leduc, Streamson C. Chua, Martin G. Myers, Rudolph L. Leibel, Eric Houpt, Carol A. Gilchrist, Alan Sher, Stephen F. Porcella, and William A. Petri. A mutation in the leptin receptor is associated with entamoeba histolytica infection in children. Journal of Clinical Investigation, 121:1191-1198, Mar 2011. URL: https://doi.org/10.1172/jci45294, doi:10.1172/jci45294. This article has 125 citations and is from a highest quality peer-reviewed journal.

2. (guillen2023pathogenicityandvirulence pages 1-2): Nancy Guillén. Pathogenicity and virulence of <i>entamoeba histolytica</i> , the agent of amoebiasis. Jan 2023. URL: https://doi.org/10.1080/21505594.2022.2158656, doi:10.1080/21505594.2022.2158656. This article has 129 citations and is from a peer-reviewed journal.

3. (wojcik2018genomewideassociationstudy pages 1-2): Genevieve L. Wojcik, Chelsea Marie, Mayuresh M. Abhyankar, Nobuya Yoshida, Koji Watanabe, Alexander J. Mentzer, Tommy Carstensen, Josyf Mychaleckyj, Beth D. Kirkpatrick, Stephen S. Rich, Patrick Concannon, Rashidul Haque, George C. Tsokos, William A. Petri, and Priya Duggal. Genome-wide association study reveals genetic link between diarrhea-associated entamoeba histolytica infection and inflammatory bowel disease. Nov 2018. URL: https://doi.org/10.1128/mbio.01668-18, doi:10.1128/mbio.01668-18. This article has 31 citations and is from a domain leading peer-reviewed journal.

4. (zanatta2024entamoebahistolyticaehadh pages 1-3): Dxinegueela Zanatta, Abigail Betanzos, Elisa Azuara-Liceaga, Sarita Montaño, and Esther Orozco. Entamoeba histolytica: ehadh, an alix protein, participates in several virulence events through its different domains. Jul 2024. URL: https://doi.org/10.3390/ijms25147609, doi:10.3390/ijms25147609. This article has 6 citations.

5. (NCT00366730 chunk 1):  Study of Nitazoxanide in the Treatment of Amebiasis in Children. Romark Laboratories L.C.. 2004. ClinicalTrials.gov Identifier: NCT00366730

6. (NCT02734264 chunk 1): William Petri, MD. Field Studies of Amebiasis in Bangladesh. University of Virginia. 2008. ClinicalTrials.gov Identifier: NCT02734264

7. (sharma2024updatesinmolecules pages 3-5): Devyani Sharma, Upninder Kaur, and Rakesh Sehgal. Updates in molecules associated with pathogenesis of amoebiasis: a mini review. South Asian Journal of Health Sciences, 1:12-26, Dec 2023. URL: https://doi.org/10.25259/sajhs\_11\_2023, doi:10.25259/sajhs\_11\_2023. This article has 0 citations.

8. (shirley2026amebiasisasa pages 4-7): Debbie-Ann Shirley, Shasika Jayarathne, Cirle A. Warren, and Shannon Moonah. Amebiasis as a neglected tropical disease: current knowledge gaps and future directions. PLOS Neglected Tropical Diseases, 20:e0014423, Jun 2026. URL: https://doi.org/10.1371/journal.pntd.0014423, doi:10.1371/journal.pntd.0014423. This article has 8 citations and is from a domain leading peer-reviewed journal.

9. (lees2025parasiticcolitismisdiagnosis pages 1-2): Robert D Lees, Jenna Fyfe, Laura M Woods, R Alexander Speight, Christopher J Stewart, Richard C G Pollok, and Christopher A Lamb. Parasitic colitis misdiagnosis as inflammatory bowel disease in high-income settings and association with poor clinical outcomes when exposed to corticosteroids: a systematic review of case reports. BMJ Open Gastroenterology, 12(1):e002080, Dec 2025. URL: https://doi.org/10.1136/bmjgast-2025-002080, doi:10.1136/bmjgast-2025-002080. This article has 9 citations and is from a peer-reviewed journal.

10. (kumar2024amebicliverabscess pages 1-2): Ramesh Kumar, Rishabh Patel, Rajeev Nayan Priyadarshi, Ruchika Narayan, Tanmoy Maji, Utpal Anand, and Jinit R Soni. Amebic liver abscess: an update. Mar 2024. URL: https://doi.org/10.4254/wjh.v16.i3.316, doi:10.4254/wjh.v16.i3.316. This article has 68 citations.

11. (duggal2011amutationin pages 4-6): Priya Duggal, Xiaoti Guo, Rashidul Haque, Kristine M. Peterson, Stacy Ricklefs, Dinesh Mondal, Faisal Alam, Zannatun Noor, Hans P. Verkerke, Chelsea Marie, Charles A. Leduc, Streamson C. Chua, Martin G. Myers, Rudolph L. Leibel, Eric Houpt, Carol A. Gilchrist, Alan Sher, Stephen F. Porcella, and William A. Petri. A mutation in the leptin receptor is associated with entamoeba histolytica infection in children. Journal of Clinical Investigation, 121:1191-1198, Mar 2011. URL: https://doi.org/10.1172/jci45294, doi:10.1172/jci45294. This article has 125 citations and is from a highest quality peer-reviewed journal.

12. (brown2025thecampresponsive pages 1-2): Audrey C. Brown, Md Jashim Uddin, Rebecca M Munday, Farha Naz, G. B. Moreau, Girija Ramakrishnan, Stephen S. Rich, Rashidul Haque, Genevieve L. Wojcik, Priya Duggal, Chelsea Marie, Jr William A. Petri, and George Tsokos. The camp responsive element modulator (crem) transcription factor influences susceptibility to undernutrition and infection. mBio, Jun 2025. URL: https://doi.org/10.1128/mbio.01390-25, doi:10.1128/mbio.01390-25. This article has 7 citations and is from a domain leading peer-reviewed journal.

13. (brown2025thecampresponsive pages 2-4): Audrey C. Brown, Md Jashim Uddin, Rebecca M Munday, Farha Naz, G. B. Moreau, Girija Ramakrishnan, Stephen S. Rich, Rashidul Haque, Genevieve L. Wojcik, Priya Duggal, Chelsea Marie, Jr William A. Petri, and George Tsokos. The camp responsive element modulator (crem) transcription factor influences susceptibility to undernutrition and infection. mBio, Jun 2025. URL: https://doi.org/10.1128/mbio.01390-25, doi:10.1128/mbio.01390-25. This article has 7 citations and is from a domain leading peer-reviewed journal.

14. (thompson2024ahighdimensionalplatform pages 1-2): Brandon A. Thompson, Julio Revilla, Savannah Brovero, and Stacey L. Burgess. A high-dimensional platform for observing neutrophil–parasite interactions. Aug 2024. URL: https://doi.org/10.1128/spectrum.00472-24, doi:10.1128/spectrum.00472-24. This article has 1 citations and is from a domain leading peer-reviewed journal.

15. (cornick2017entamoebahistolyticainduced pages 1-2): Steve Cornick, France Moreau, Herbert Y. Gaisano, and Kris Chadee. <i>entamoeba histolytica</i> -induced mucin exocytosis is mediated by vamp8 and is critical in mucosal innate host defense. Nov 2017. URL: https://doi.org/10.1128/mbio.01323-17, doi:10.1128/mbio.01323-17. This article has 41 citations and is from a domain leading peer-reviewed journal.

16. (shirley2026amebiasisasa pages 9-10): Debbie-Ann Shirley, Shasika Jayarathne, Cirle A. Warren, and Shannon Moonah. Amebiasis as a neglected tropical disease: current knowledge gaps and future directions. PLOS Neglected Tropical Diseases, 20:e0014423, Jun 2026. URL: https://doi.org/10.1371/journal.pntd.0014423, doi:10.1371/journal.pntd.0014423. This article has 8 citations and is from a domain leading peer-reviewed journal.

17. (shirley2026amebiasisasa pages 2-4): Debbie-Ann Shirley, Shasika Jayarathne, Cirle A. Warren, and Shannon Moonah. Amebiasis as a neglected tropical disease: current knowledge gaps and future directions. PLOS Neglected Tropical Diseases, 20:e0014423, Jun 2026. URL: https://doi.org/10.1371/journal.pntd.0014423, doi:10.1371/journal.pntd.0014423. This article has 8 citations and is from a domain leading peer-reviewed journal.

18. (rossignol2007nitazoxanideinthe pages 1-2): Jean-François Rossignol, Samir M. Kabil, Yehia El-Gohary, and Azza M. Younis. Nitazoxanide in the treatment of amoebiasis. Transactions of the Royal Society of Tropical Medicine and Hygiene, 101 10:1025-31, Oct 2007. URL: https://doi.org/10.1016/j.trstmh.2007.04.001, doi:10.1016/j.trstmh.2007.04.001. This article has 124 citations and is from a peer-reviewed journal.

19. (steverding2025thehistoryof pages 1-2): Dietmar Steverding. The history of entamoebiasis. Parasitology, 152:563-572, May 2025. URL: https://doi.org/10.1017/s0031182025100279, doi:10.1017/s0031182025100279. This article has 7 citations and is from a peer-reviewed journal.

20. (shirley2026amebiasisasa pages 7-9): Debbie-Ann Shirley, Shasika Jayarathne, Cirle A. Warren, and Shannon Moonah. Amebiasis as a neglected tropical disease: current knowledge gaps and future directions. PLOS Neglected Tropical Diseases, 20:e0014423, Jun 2026. URL: https://doi.org/10.1371/journal.pntd.0014423, doi:10.1371/journal.pntd.0014423. This article has 8 citations and is from a domain leading peer-reviewed journal.

21. (tendeng2026epidemiologypathologydiagnosis pages 1-2): Jacques Noel Tendeng, Guillaume Tcheutchoua Soh, Ousmane Thiam, Diago Anta Dia, Ablaye Ndiaye, Latyr Diagne, Armel Franck Tene Nde, Mohamed Lamine Diao, Philippe Manyacka Ma Nyemb, and Ibrahima Konate. Epidemiology, pathology, diagnosis, and management of amoebic liver abscesses in sub-saharan africa: a retrospective cross-sectional study. Jul 2026. URL: https://doi.org/10.1097/ms9.0000000000005352, doi:10.1097/ms9.0000000000005352. This article has 0 citations.

22. (kadri2022ptendifferentiallyregulates pages 1-2): Samia Kadri, Kumiko Nakada-Tsukui, Natsuki Watanabe, Ghulam Jeelani, and Tomoyoshi Nozaki. Pten differentially regulates endocytosis, migration, and proliferation in the enteric protozoan parasite entamoeba histolytica. May 2022. URL: https://doi.org/10.1371/journal.ppat.1010147, doi:10.1371/journal.ppat.1010147. This article has 9 citations and is from a highest quality peer-reviewed journal.

23. (honecker2025entamoebahistolyticaextracellular pages 1-2): Barbara Honecker, Valentin A. Bärreiter, Katharina Höhn, Balázs Horváth, Karel Harant, Nahla Galal Metwally, Claudia Marggraff, Juliett Anders, Stephanie Leyk, Maria del Pilar Martínez-Tauler, Annika Bea, Charlotte Hansen, Helena Fehling, Melanie Lütkemeyer, Stephan Lorenzen, Sören Franzenburg, Hanna Lotter, and Iris Bruchhaus. Entamoeba histolytica extracellular vesicles drive pro-inflammatory monocyte signaling. Apr 2025. URL: https://doi.org/10.1371/journal.pntd.0012997, doi:10.1371/journal.pntd.0012997. This article has 5 citations and is from a domain leading peer-reviewed journal.

24. (dorantespalma2024screeningandstructural pages 1-2): David Dorantes-Palma, Salvador Pérez-Mora, Elisa Azuara-Liceaga, Ernesto Pérez-Rueda, David Guillermo Pérez-Ishiwara, Misael Coca-González, María Olivia Medel-Flores, and Consuelo Gómez-García. Screening and structural characterization of heat shock response elements (hses) in entamoeba histolytica promoters. International Journal of Molecular Sciences, 25:1319, Jan 2024. URL: https://doi.org/10.3390/ijms25021319, doi:10.3390/ijms25021319. This article has 10 citations.

25. (chowdhury2024extracellularvesiclesderived pages 1-2): Debabrata Chowdhury, Manu Sharma, James W. S. Jahng, and Upinder Singh. Extracellular vesicles derived from entamoeba histolytica have an immunomodulatory effect on thp-1 macrophages. Journal of Parasitology Research, Jan 2024. URL: https://doi.org/10.1155/2024/7325606, doi:10.1155/2024/7325606. This article has 6 citations.

26. (kumar2024amebicliverabscess pages 5-8): Ramesh Kumar, Rishabh Patel, Rajeev Nayan Priyadarshi, Ruchika Narayan, Tanmoy Maji, Utpal Anand, and Jinit R Soni. Amebic liver abscess: an update. Mar 2024. URL: https://doi.org/10.4254/wjh.v16.i3.316, doi:10.4254/wjh.v16.i3.316. This article has 68 citations.

27. (NCT00366236 chunk 1):  Study of Nitazoxanide in the Treatment of Amebiasis in Adults and Adolescents. Romark Laboratories L.C.. 2004. ClinicalTrials.gov Identifier: NCT00366236

28. (dini2025amoebiccolonizationin pages 1-2): Filippo Maria Dini, Roberta Galuppi, Talita Bordoni, Andrea Gustinelli, and Monica Caffara. Amoebic colonization in humans: the role of zoonotic transmission in infection ecology. Current Clinical Microbiology Reports, Oct 2025. URL: https://doi.org/10.1007/s40588-025-00259-8, doi:10.1007/s40588-025-00259-8. This article has 3 citations.

29. (cooney2024recentadvancesin pages 1-2): Joseph Cooney, Spyros I Siakavellas, Peter L Chiodini, Ula Mahadeva, Gauri Godbole, Richard CG Pollok, and Philip J Smith. Recent advances in the diagnosis and management of amoebiasis. Frontline Gastroenterology, 16:37-50, Oct 2024. URL: https://doi.org/10.1136/flgastro-2023-102554, doi:10.1136/flgastro-2023-102554. This article has 37 citations and is from a peer-reviewed journal.

30. (miller2022entamoebahistolyticadevelops pages 1-3): Hannah W. Miller, Tammie S. Y. Tam, and Katherine S. Ralston. Entamoeba histolytica develops resistance to complement deposition and lysis after acquisition of human complement-regulatory proteins through trogocytosis. Apr 2022. URL: https://doi.org/10.1128/mbio.03163-21, doi:10.1128/mbio.03163-21. This article has 27 citations and is from a domain leading peer-reviewed journal.

31. (pietra2025comparativeanalysisof pages 1-2): Giuseppe Di Pietra, Raffaele Gargiulo, M. Ortalli, L. Petrullo, Ester Oliva, A. Raglio, Annachiara Frigo, Ignazio Castagliuolo, and V. Besutti. Comparative analysis of commercial and “in-house” molecular tests for the detection of intestinal protozoa in stool samples. Parasites & Vectors, Aug 2025. URL: https://doi.org/10.1186/s13071-025-06879-9, doi:10.1186/s13071-025-06879-9. This article has 9 citations and is from a peer-reviewed journal.

32. (kumar2024amebicliverabscess media f4e01fe6): Ramesh Kumar, Rishabh Patel, Rajeev Nayan Priyadarshi, Ruchika Narayan, Tanmoy Maji, Utpal Anand, and Jinit R Soni. Amebic liver abscess: an update. Mar 2024. URL: https://doi.org/10.4254/wjh.v16.i3.316, doi:10.4254/wjh.v16.i3.316. This article has 68 citations.

33. (shirley2026amebiasisasa pages 13-14): Debbie-Ann Shirley, Shasika Jayarathne, Cirle A. Warren, and Shannon Moonah. Amebiasis as a neglected tropical disease: current knowledge gaps and future directions. PLOS Neglected Tropical Diseases, 20:e0014423, Jun 2026. URL: https://doi.org/10.1371/journal.pntd.0014423, doi:10.1371/journal.pntd.0014423. This article has 8 citations and is from a domain leading peer-reviewed journal.

34. (NCT02089048 chunk 1):  Auranofin PK Following Oral Dose Administration. National Institute of Allergy and Infectious Diseases (NIAID). 2014. ClinicalTrials.gov Identifier: NCT02089048

35. (NCT02736968 chunk 1):  Auranofin for Giardia Protozoa. National Institute of Allergy and Infectious Diseases (NIAID). 2016. ClinicalTrials.gov Identifier: NCT02736968

## Artifacts

- [Edison artifact artifact-00](Amoebiasis_Due_To_Entamoeba_Histolytica-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000042 The proposed treatment algorithm for amebic liver abscess (ALA) in Figure 5 categorizes management into uncomplicated and complicat](Amoebiasis_Due_To_Entamoeba_Histolytica-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 30 |
| On topic | 7 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1172/JCI45294`: "Children carrying the allele for arginine (223R) were nearly 4 times more likely to have an infection."
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.