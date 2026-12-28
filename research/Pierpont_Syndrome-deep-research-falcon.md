---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:27:59.142536'
end_time: '2026-12-14T13:35:56.506327'
duration_seconds: 477.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pierpont Syndrome
  mondo_id: MONDO:0011213
  category: Mendelian
  causal_genes: TBL1XR1
  omim_id: OMIM:602342
  synonyms: plantar lipomatosis-facial dysmorphism-developmental delay syndrome; plantar
    lipomatosis-unusual facies-developmental delay syndrome
provider_config:
  trajectory_id: 980df858-13eb-44ff-aca4-a8c532b63f58
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 980df858-13eb-44ff-aca4-a8c532b63f58
trajectory_id: 980df858-13eb-44ff-aca4-a8c532b63f58
answer_status: successful
citation_count: 48
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 3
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
  path: Pierpont_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Pierpont_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000017 Table 1 details the clinical features
    of six genetically confirmed Pierpont cases. As requested, the table shows the
    totals for eac'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pierpont Syndrome
- **MONDO ID:** MONDO:0011213 (if available)
- **Causal gene(s):** TBL1XR1
- **OMIM:** OMIM:602342
- **Synonyms:** plantar lipomatosis-facial dysmorphism-developmental delay syndrome; plantar lipomatosis-unusual facies-developmental delay syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pierpont Syndrome** covering all of the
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

# Pierpont syndrome: disease-characteristics research report

**Scope and evidence standard.** Pierpont syndrome is a congenital, autosomal-dominant disorder caused by germline variants in **TBL1XR1**, especially the recurrent p.Tyr446Cys substitution. Its recognizable combination is developmental impairment, distinctive facial features, and prominent distal-limb fat pads with deep palmar and plantar grooves; hearing impairment and poor growth are frequent. It must **not** be equated with every TBL1XR1-related neurodevelopmental disorder: other variants and deletions can produce substantially different phenotypes. The most informative syndrome-specific denominator remains a highly selected series of six people with p.Tyr446Cys, supplemented by individual reports. A 2024 survey of 41 people concerns the **broader TBL1XR1 spectrum**, not 41 molecularly confirmed Pierpont cases. (heinen2016aspecificmutation pages 1-1, heinen2016aspecificmutation pages 1-2, nagy2024thespectrumof pages 2-4, nagy2024thespectrumof pages 4-5)

**Source note.** Dates and DOI URLs below identify the accessible primary publications. The retrieved articles did not reliably display PMID numbers; none is supplied by inference. Quotation marks identify short, exact phrases from the cited abstracts. Ontology labels below are *annotation suggestions*, not asserted database mappings unless an identifier was independently evidenced. (heinen2016aspecificmutation pages 1-1, pereiranunes2023novelarthrogryposismultiplex pages 1-2, nagy2024thespectrumof pages 1-2)

## 1. Disease information and identifiers

Pierpont syndrome was recognized clinically before its molecular cause was established. The verified phenotype identifier is **OMIM:602342**; the TBL1XR1 **gene** is **OMIM:608628**, while TBL1XR1-associated intellectual developmental disorder 41 is separately described as **OMIM:616944**. The supplied **MONDO:0011213** is retained as the requested disease identifier, but its cross-reference was not independently confirmed in the retrieved literature. Synonyms include *plantar lipomatosis–unusual facies–developmental delay syndrome* and *plantar lipomatosis–facial dysmorphism–developmental delay syndrome*. A definitive Orphanet number, disease-specific ICD-10/ICD-11 code, and MeSH descriptor were **not verified**; do not substitute a generic developmental-disorder code as a confirmed Pierpont-specific code. Suggested disease annotation: **MONDO:0011213**, pending cross-reference validation. (pereiranunes2023novelarthrogryposismultiplex pages 1-2, bajaj2022noveldenovo pages 2-3, nagy2024thespectrumof pages 1-2, toropchina2026bilateralsensorineuraldeafness pages 1-2)

These findings are aggregated from published, individually examined patients, functional experiments, and a caregiver survey—not patient-level EHR extraction or population surveillance. Heinen and colleagues’ molecular study was first published online **14 January 2016**: https://doi.org/10.1136/jmedgenet-2015-103233. Its abstract defines the syndrome as the combination of “developmental delay, facial characteristics, hearing loss and abnormal fat distribution in the distal limbs.” (heinen2016aspecificmutation pages 1-1, nagy2024thespectrumof pages 2-4)

## 2. Etiology, risk, protection, and gene–environment interaction

**Established cause:** a pathogenic heterozygous germline TBL1XR1 variant; the six original molecularly studied individuals shared p.Tyr446Cys, which was absent in their tested parents. Other single-patient variants have been proposed in people with partial or overlapping Pierpont features, including p.Tyr446His, p.Cys325Tyr, p.Gly237Asp, and p.His348Arg. Their inclusion should require variant-specific assessment **and** recognizable clinical features, rather than the gene name alone. The 2022 p.His348Arg case was de novo and called likely pathogenic by its investigators; its reported absence from gnomAD and 1000 Genomes is **not** a measured population allele frequency. The recurrent p.Tyr446Cys substitution was absent from the historical population-control datasets examined in 2016; a current numerical gnomAD frequency was not verified. (heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 5-6, pereiranunes2023novelarthrogryposismultiplex pages 1-2, pereiranunes2023novelarthrogryposismultiplex pages 2-4, bajaj2022noveldenovo pages 2-3, bajaj2022noveldenovo pages 3-4)

**Risk and protection:** having a pathogenic allele is the established genetic risk; no validated common susceptibility locus, modifier gene, protective allele, preventive diet, toxin exposure, infectious trigger, or lifestyle risk factor was found for this Mendelian syndrome. Family history is often negative because reported variants arose de novo. Germline mosaicism is a counseling possibility, not demonstrated as a population frequency. Experimental work shows that diet and temperature can influence adipocyte expression in general and hypothesizes unidentified local influences on fat-pad formation; this is **not** evidence that either causes or prevents Pierpont syndrome. Perinatal events and additional genetic findings may affect observed functioning in the broader TBL1XR1 survey, but a syndrome-specific gene–environment interaction has not been established. (heinen2016aspecificmutation pages 5-6, hu2022ananimalmodel pages 7-8, nagy2024thespectrumof pages 4-5, nagy2024thespectrumof pages 9-10, bajaj2022noveldenovo pages 2-3)

## 3. Phenotypes and their functional consequences

The following are **observed fractions in the six selected, p.Tyr446Cys-positive patients**, not prevalence estimates. Heinen et al. reported ages **5.7–28 years**, four males and two females. In the paper’s clinical table, hearing loss is recorded as **5/5 audiometrically evaluated**, rather than 5/6; intellectual disability, hypotonia, short stature, distinctive distal fat pads, and hand/foot grooves were recorded in all six. The severity of intellectual disability varied: the table defines approximately IQ 50–60, 35–50, and below 35 as increasingly severe categories, with some estimates rather than formal test results. (heinen2016aspecificmutation pages 1-2, heinen2016aspecificmutation pages 2-3, heinen2016aspecificmutation media 65f1395b)

| Phenotype or finding | Positive / assessed | Suggested HPO label |
|---|---:|---|
| Short stature | 6/6 | Short stature |
| Intellectual disability | 6/6 | Intellectual disability |
| Hypotonia | 6/6 | Hypotonia |
| High anterior hairline | 6/6 | High anterior hairline |
| Flat malar region | 6/6 | Malar flattening |
| Broad nasal ridge and tip | 6/6 | Broad nasal ridge; broad nasal tip |
| Smooth philtrum / thin upper vermilion | 6/6 | Smooth philtrum; thin upper lip vermilion |
| Widely spaced teeth or other dental-spacing/eruption abnormality | 6/6 | Widely spaced teeth; abnormality of dental eruption |
| Large ears | 6/6 | Large ears |
| Short fingers and toes | 6/6 | Brachydactyly; short toe |
| Deep palmar/plantar grooves with pillowing | 6/6 | Abnormal palmar creases; abnormal plantar creases |
| Marked fetal finger/toe pads | 6/6 | Persistent fetal fingertip pads |
| Subcalcaneal fat pads | 6/6 | Abnormality of subcutaneous fat tissue |
| Hearing loss, evaluated by audiometry | 5/5 | Hearing impairment |
| Scoliosis | 5/6 | Scoliosis |
| Narrow palpebral fissures | 5/6 | Short palpebral fissure |
| Brain-imaging abnormality | 4/6 | Abnormality of brain morphology |
| Microcornea | 3/6 | Microcornea |
| *Evidence note* | *Highly selected six genotype-confirmed individuals; fractions are cohort frequencies, not population prevalence.* | *(heinen2016aspecificmutation pages 1-2, heinen2016aspecificmutation media 65f1395b)* |


*Table: Phenotype frequencies from the six genetically confirmed individuals in Heinen et al. 2016, with conservative suggested HPO labels. Hearing loss is correctly reported as 5/5 audiometrically assessed, not 5/6.*

The hallmark abnormalities are principally **physical signs**: subcalcaneal and digital fat pads, palmar/plantar pillowing, characteristic facial morphology, and short digits; **neurologic signs and functional impairments** include hypotonia, delayed motor milestones, and intellectual/language disability. Hearing impairment is an audiologically measurable functional abnormality. Feeding difficulty is an early symptom with direct effects on growth and care needs; scoliosis can progress and limit mobility. In one molecularly confirmed patient, speech never developed and scoliosis required rods at age 10; another had no speech or sphincter control by 18. These are individual trajectories, not universal outcomes. No Pierpont-specific EQ-5D, SF-36, PROMIS, or comparable numerical quality-of-life dataset was identified. (heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 1-2, wright2011pierpontsyndromea pages 6-8)

**2023 phenotype extension:** a neonate with the de novo c.1337A>G, p.Tyr446Cys variant had prenatal growth restriction, microcephaly and bilateral clubfeet, plus congenital, nonprogressive contractures of wrists, elbows and knees—an **arthrogryposis multiplex congenita presentation**. The report also documented a duplex kidney and a cataract, but one occurrence does not establish their frequency. Its abstract calls the contracture presentation “novel.” Published **2023**: https://doi.org/10.1177/23247096221150637. Suggested additional HPO labels: arthrogryposis multiplex congenita, talipes equinovarus, microcephaly, feeding difficulties, and cryptorchidism; assess each independently. (pereiranunes2023novelarthrogryposismultiplex pages 1-2, pereiranunes2023novelarthrogryposismultiplex pages 2-4)

**Do not transfer mixed-cohort rates to Pierpont syndrome.** In Nagy et al.’s caregiver survey, **18/41** respondents reported a Pierpont diagnosis, but only **three** reported the established c.1337A>G variant; photographs and independent syndrome examinations were unavailable. Across **all 41 TBL1XR1-related participants**, 25/41 acquired first words, 19/41 two- to three-word sentences, 29/41 independent walking, 14/41 experienced seizures, and 36/41 reported feeding difficulties. Reported ASD was 16/41. These characterize the broader gene-associated population and cannot revise the six-case syndrome-specific frequencies. Published **February 2024**: https://doi.org/10.1186/s13023-024-03083-3. (nagy2024thespectrumof pages 1-2, nagy2024thespectrumof pages 4-5, nagy2024thespectrumof pages 5-7, nagy2024thespectrumof pages 7-9, nagy2024thespectrumof pages 9-10)

## 4. Genetic and molecular information

**Gene/protein:** TBL1XR1, also called *TBLR1*, lies at **3q26.32** and encodes a WD40-repeat protein in nuclear-receptor corepressor assemblies. For the recurrent variant, annotate the protein consequence **p.Tyr446Cys** and verify the exact coding transcript before clinical reporting. An important source inconsistency exists: the **2016 discovery article prints c.1337A>C** while calling the protein consequence p.Tyr446Cys; subsequent reports explicitly print **NM_001321194.1:c.1337A>G, p.Tyr446Cys**, and a 2023 mechanistic paper gives c.1337A>G and rs878854402. Accordingly, **do not silently merge A>C and A>G as equivalent HGVS variants**: the original A>C is inconsistent with the later recurrent-variant designation and should be checked against the reference transcript/sequence and a validated clinical laboratory record. The 2023 neonatal case explicitly called its c.1337A>G variant pathogenic. (heinen2016aspecificmutation pages 1-1, heinen2016aspecificmutation pages 4-5, pereiranunes2023novelarthrogryposismultiplex pages 1-2, hu2023theroleof pages 1-2)

Pathogenicity is supported for p.Tyr446Cys by recurrence in clinically concordant unrelated individuals, de novo observations, absence from control datasets examined in 2016, conservation, and direct protein experiments. The substitutions are **germline** in the syndrome; TBL1XR1 is also altered **somatically** in malignancies, which are distinct disease contexts and do not establish an inherited cancer predisposition in these patients. Pierpont-associated disease is not adequately described as simple haploinsufficiency: the mutant protein still assembles with corepressor partners, and its precise abnormal interaction remains unknown. Whole-gene deletions and 3q26 copy-number changes can cause other TBL1XR1-related phenotypes, not automatically Pierpont syndrome. No established penetrance estimate, validated severity-modifier gene, disease-specific methylation episignature, recurrent large chromosomal rearrangement defining Pierpont syndrome, or molecularly confirmed protective allele was identified. An HGNC numeric identifier was not independently verified and is therefore omitted. (heinen2016aspecificmutation pages 5-6, heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 6-7, nagy2024thespectrumof pages 4-5, nagy2024thespectrumof pages 9-10)

## 5. Environmental and lifestyle information

There is **no evidence that infection, pollution, radiation, smoking, alcohol, occupation, or a particular diet initiates the syndrome**. Prenatal growth restriction and perinatal feeding or respiratory problems are clinical observations, not proven environmental causes. The mouse-model authors propose local external contributors to uniquely human hand/foot fat-pad localization because their mice lack those pads; the proposal remains untested. No pathogen taxonomy, vaccine-preventable etiology, or syndrome-specific CHEBI chemical exposure should be attached as causal. (pereiranunes2023novelarthrogryposismultiplex pages 1-2, hu2022ananimalmodel pages 7-8, nagy2024thespectrumof pages 4-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain; “inferred” marks a step not demonstrated in Pierpont patients:**

1. A de novo, germline **TBL1XR1 p.Tyr446Cys** lesion **leads to** replacement of a conserved, solvent-exposed amino acid in the WD40 interaction domain. (heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 5-6)
2. The substituted protein’s retained assembly with **NCOR1/NCOR2–GPS2–HDAC3** complexes **leads to** a plausible altered partner interaction or altered targeting of transcriptional regulation—not proven global failure of protein folding; the particular disrupted partner and any dominant-negative action remain **inferred**. (heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 1-1, nagy2024thespectrumof pages 2-4)
3. **Neural branch, inferred for Pierpont:** altered transcriptional control during neurodevelopment **leads to** disturbed progenitor proliferation/differentiation and circuit formation **and then results in** developmental, language, motor, and cognitive impairment. The intermediate proliferation/MAPK findings were directly shown mainly after **Tbl1xr1 knockout**, not in human p.Tyr446Cys tissue. (mastrototaro2021tbl1xr1ensuresbalanced pages 6-8, mastrototaro2021tbl1xr1ensuresbalanced pages 8-10, mastrototaro2021tbl1xr1ensuresbalanced pages 10-11, mastrototaro2021tbl1xr1ensuresbalanced pages 11-13)
4. **Adipose/growth branch:** Y446C in **homozygous knock-in mice** **leads to** changed white-adipose gene expression and lean/fat balance; extrapolation that these changes **result in** human distal fat pads and growth restriction is **inferred**, because the model lacks the characteristic local fat pads. (hu2022ananimalmodel pages 2-3, hu2022ananimalmodel pages 3-4, hu2022ananimalmodel pages 7-8)
5. **Auditory branch:** Y446C in the same mouse model **leads to** increased auditory brainstem-response thresholds; the causal cell type or structural lesion that **results in** human hearing loss is **unresolved**, and ordinary cochlear histology showed no obvious defect in that mouse study. (hu2022ananimalmodel pages 1-2, hu2022ananimalmodel pages 4-5, hu2022ananimalmodel pages 6-7)
6. **Thyroid branch, a constrained hypothesis:** changed corepressor activity **leads to** subtle tissue-dependent thyroid-response transcription in mutant mice; this **does not result in demonstrated central hypothyroidism** in Pierpont patients or an abnormal circulating thyroid-hormone phenotype in the model. (hu2022ananimalmodel pages 2-3, hu2023theroleof pages 1-2)

**Experimental detail and boundaries.** In human postmortem/control tissues, TBL1XR1 transcripts were detected in pituitary, hypothalamus, white/brown fat, muscle and liver; lymphocyte expression was lower in **two patients versus four controls**, too few for statistical inference. HEK293 protein-expression/assembly experiments directly established preserved mutant-complex assembly. TBL1XR1 has recognized nuclear-receptor, Wnt/β-catenin and NF-κB transcriptional roles, but those pathways have **not each been demonstrated to cause the Pierpont phenotype**. Histone-deacetylase recruitment supplies a chromatin-regulation mechanism; a patient-specific DNA-methylation change or episignature has not been established. (heinen2016aspecificmutation pages 1-1, heinen2016aspecificmutation pages 4-5, heinen2016aspecificmutation pages 5-6)

In a separate **2021 knockout**, neural stem-cell RNA sequencing found approximately **3,509 deregulated transcripts**—1,755 higher and 1,754 lower—and fewer proliferating progenitors, increased early differentiation, reduced nuclear NCOR1/HDAC3 and reduced phosphorylated ERK1 despite preserved total ERK1. An accompanying mouse analysis found altered cortical neurons and increased spontaneous excitatory-current frequency (**6.3 ± 0.4 versus 4.0 ± 0.3 Hz**). Critically, lentiviral expression of **Y446C rescued** knockout neural-stem-cell proliferation/differentiation in this assay; it therefore **does not demonstrate** that Y446C produces Pierpont syndrome by the same simple loss-of-function/MAPK mechanism as the knockout. The authors’ abstract says deficiency caused “decreased proliferation and increased differentiation in neural progenitors” and implicates MAPK regulation. https://doi.org/10.3389/fcell.2021.641410, published **23 February 2021**. (mastrototaro2021tbl1xr1ensuresbalanced pages 1-2, mastrototaro2021tbl1xr1ensuresbalanced pages 6-8, mastrototaro2021tbl1xr1ensuresbalanced pages 8-10, mastrototaro2021tbl1xr1ensuresbalanced pages 10-11, mastrototaro2021tbl1xr1ensuresbalanced pages 11-13)

In **2022** homozygous Y446C mice, **Ppara, Ucp1, and Fasn** transcripts increased in white fat, and RNA-seq identified adipogenesis-associated gene sets with **mixed directions**, not a uniform lipidomic signature. The **2023** follow-up found modest thyroid-response changes—higher **Mct8** in white fat and kidney, altered pituitary transcripts, and little change in several other tissues. The authors summarize these as “minor changes in cellular TH metabolism and action.” These are **mouse transcriptomic observations**; human disease-specific proteomics, metabolomics, lipidomics, single-cell/spatial profiling, multi-omics signatures, and CRISPR drug screens were not established. https://doi.org/10.1093/hmg/ddac086 (**2022**); https://doi.org/10.1530/etj-23-0077 (**2023**). (hu2022ananimalmodel pages 2-3, hu2022ananimalmodel pages 3-4, hu2023theroleof pages 1-2, hu2023theroleof pages 5-7)

**Suggested mechanistic labels, not verified accession mappings:** GO biological-process concepts *regulation of transcription*, *chromatin organization*, *histone deacetylation*, *neural precursor-cell proliferation*, *neuron differentiation*, *MAPK cascade*, *auditory-system development*, and *lipid metabolic process*; GO cellular-component concepts *nucleus*, *chromatin*, and *histone-deacetylase complex*. Suggested CL labels are *neural stem cell/neural progenitor cell*, *cortical neuron*, *adipocyte*, and *cochlear hair cell*; the **last cell type is an anatomical hypothesis, not an established target**. Relevant chemical labels, if validated locally, include thyroid hormones T3/T4 and fatty acids; none is an established disease-causing CHEBI exposure. (heinen2016aspecificmutation pages 4-5, mastrototaro2021tbl1xr1ensuresbalanced pages 6-8, mastrototaro2021tbl1xr1ensuresbalanced pages 8-10, hu2022ananimalmodel pages 1-2, hu2023theroleof pages 1-2)

## 7. Anatomical structures affected

**Directly observed systems:** central nervous system and motor development; craniofacial structures and dentition; hands, digits, plantar/heel subcutaneous tissue; auditory function; axial skeleton/spine; and gastrointestinal feeding function. Suggested UBERON site labels are *brain/cerebral cortex*, *hypothalamus*, *pituitary gland*, *inner ear/cochlea*, *hand*, *foot/heel*, *subcutaneous adipose tissue*, and *vertebral column*, subject to identifier-level validation. The original human series records **4/6** brain-imaging abnormalities and **5/6** scoliosis. Fat-pad findings were recorded across hands/feet and subcalcaneal regions, generally on both sides; a reproducible right–left preference was not shown. At the subcellular level, the most directly evidenced compartment is the **nuclear chromatin/corepressor complex**, not mitochondria or lysosomes. (heinen2016aspecificmutation pages 1-2, heinen2016aspecificmutation pages 2-3, heinen2016aspecificmutation pages 4-5, mastrototaro2021tbl1xr1ensuresbalanced pages 6-8)

**Rare possible extensions must be flagged separately.** A 2023 confirmed neonate had a duplex kidney. A **2026** confirmed p.Tyr446Cys case had bilateral dysplastic kidneys progressing to kidney failure and dialysis at four years; its authors expressly state that **causality cannot be established**. A review first published online in **2024** describes **one** TBL1XR1-associated porto-sinusoidal vascular-disorder patient with variceal bleeding at 23, but the retrieved account does not resolve whether the variant and full clinical presentation meet the recurrent, classic Pierpont definition; do not code hepatic vascular disease as a common Pierpont feature. A 2026 ear case reported profound bilateral deafness with major inner-ear and nerve malformations, but its novel truncating variant lacked documented parental confirmation, so it is not evidence that these malformations are usual with p.Tyr446Cys. (pereiranunes2023novelarthrogryposismultiplex pages 2-4, wong2026kidneyfailurein pages 1-2, ciriaci2024geneticpredispositionto pages 6-8, toropchina2026bilateralsensorineuraldeafness pages 1-2, toropchina2026bilateralsensorineuraldeafness pages 2-3)

## 8. Temporal development

Onset is **congenital or early childhood**, usually recognized through characteristic neonatal hands/feet, growth or feeding issues, hypotonia, and later developmental delay. One confirmed newborn had structural signs on second-trimester ultrasound; in the 2016 cohort facial and palmar/plantar findings were evident at birth in an individually described patient. The condition is chronic, with variable acquisition of milestones and possible progressive **secondary** complications such as scoliosis. There is no validated sequence of named stages, predictable progression rate, remission pattern, or curative treatment window. For the *broader* 2024 TBL1XR1 survey, 14/41 reported seizures and 10 reported language regression, with variable ages; these cannot establish Pierpont-specific progression or an inevitably neurodegenerative course. Early developmental and audiologic assessment is a practical intervention opportunity, not a proven genotype-specific critical period. (pereiranunes2023novelarthrogryposismultiplex pages 1-2, heinen2016aspecificmutation pages 4-5, nagy2024thespectrumof pages 5-7, nagy2024thespectrumof pages 7-9, nagy2024thespectrumof pages 9-10)

## 9. Inheritance and population

Inheritance is **autosomal dominant**, despite the historical “X-linked receptor” wording in the gene name: **TBL1XR1 is on chromosome 3**. The original six are four males and two females; this selected fraction is **not a population sex ratio**. Reported cases include patients from multiple geographic and ethnic backgrounds, without a verified founder allele or geographic enrichment. Neither incidence nor population prevalence, carrier frequency, penetrance, anticipation, or an ethnic-specific risk estimate is established. Published cases are too few and differently ascertained to infer population risk; the 41-person online survey cannot serve as a prevalence numerator. Consanguinity is not required for this typically de novo dominant disorder. Offspring of an affected heterozygous individual have a **theoretical 50% transmission probability per pregnancy**; actual clinical penetrance and expressivity in transmitted Pierpont-associated variants are not quantified. Recurrence in unaffected parents is generally low but not zero because germline mosaicism cannot be excluded; one clinical case report counseled **<1%** sibling recurrence for its de novo variant, which is a case-specific counseling estimate rather than a measured cohort rate. (heinen2016aspecificmutation pages 4-5, pereiranunes2023novelarthrogryposismultiplex pages 1-2, bajaj2022noveldenovo pages 2-3, nagy2024thespectrumof pages 2-4, nagy2024thespectrumof pages 4-5)

## 10. Diagnosis and differential diagnosis

**Clinical recognition:** assess developmental and growth history; characteristic face, digital/fetal pads and subcalcaneal fat pads; deep hand/foot grooves; hearing; feeding/swallowing; spinal curvature; and associated congenital anomalies. **Molecular confirmation:** test **TBL1XR1** with trio exome or genome sequencing, or a suitably designed neurodevelopmental/congenital-anomaly panel that actually includes TBL1XR1; verify the exact transcript and sequence, classify the variant using clinical ACMG/AMP practice, confirm relevant results and parental segregation, and re-examine the patient for concordant signs. A highly characteristic familial variant could be assessed by targeted single-gene testing. The 2016 study used four exomes and two targeted Sanger assays. In a confirmed **2023** newborn, prenatal karyotype/array and an **87-gene arthrogryposis panel** were nondiagnostic, while clinical exome found the causative variant; array testing does not rule out a nucleotide substitution. Genome sequencing can additionally assess sequence and structural changes, but no Pierpont-specific WGS-versus-WES diagnostic-yield comparison was found. (heinen2016aspecificmutation pages 1-1, pereiranunes2023novelarthrogryposismultiplex pages 1-2, pereiranunes2023novelarthrogryposismultiplex pages 2-4, nagy2024thespectrumof pages 9-10)

Audiometry/brainstem auditory testing, feeding and growth assessment, examination for scoliosis, and brain MRI **when clinically indicated** evaluate manifestations, rather than establish a unique biochemical diagnosis. Individual reports describe prenatal ultrasound, renal ultrasound, brain/spine MRI, EEG, ophthalmic examinations, and temporal-bone CT/MRI for severe hearing loss; none constitutes a universal positive diagnostic test. There is no established diagnostic enzyme assay, disease-specific blood/urine biomarker, biopsy hallmark, validated RNA/proteomic/metabolomic clinical assay, liquid biopsy, or epigenetic episignature. Routine thyroid tests were normal in one noncanonical variant case and are **not** diagnostic of Pierpont syndrome. Karyotype, CMA and FISH may assess alternative anomalies or CNVs, but standard karyotyping, FISH, mitochondrial sequencing and repeat-expansion testing do not specifically detect the recurrent single-nucleotide substitution. (pereiranunes2023novelarthrogryposismultiplex pages 2-4, bajaj2022noveldenovo pages 2-3, toropchina2026bilateralsensorineuraldeafness pages 1-2, toropchina2026bilateralsensorineuraldeafness pages 2-3, hu2023theroleof pages 1-2)

**Differential:** other causes of developmental delay with characteristic fat pads/facial dysmorphism—including **Coffin–Siris and Wiedemann–Steiner syndromes**—and other TBL1XR1-associated intellectual-disability/autism presentations. Clinical overlap alone is insufficient: the original investigators note that some previously proposed Pierpont cases were reassigned to those other syndromes. No universally accepted Pierpont-specific scoring criteria or population newborn screen was found. (heinen2016aspecificmutation pages 1-1, heinen2016aspecificmutation pages 6-7)

## 11. Outcomes and prognosis

Disability primarily reflects intellectual/language and motor impairment, hearing loss, feeding and growth problems, and potentially progressive spinal curvature. The original six were living at reported ages **5.7–28 years**, but this is **not** a life-expectancy or survival estimate. No validated five- or ten-year survival, mortality rate, standardized quality-of-life score, prognostic model, or predictive biomarker was found. The 2026 renal case demonstrates that severe organ morbidity is *possible* but does not establish a syndrome-attributable risk. Feeding support and rehabilitation can improve individual function; spontaneous recovery of the underlying Mendelian condition has not been shown. Genotype–phenotype severity comparisons remain weak because non-p.Tyr446Cys diagnoses often represent single cases and broader cohorts lack uniform verification. (heinen2016aspecificmutation pages 1-2, heinen2016aspecificmutation pages 4-5, wong2026kidneyfailurein pages 1-2, nagy2024thespectrumof pages 9-10)

## 12. Treatment and implementation

**Strategy: individualized, multidisciplinary supportive care; no demonstrated disease-modifying drug.** Evaluate and address feeding/swallowing and nutrition; arrange audiology and communication support; provide physical, occupational, developmental and speech/language therapy according to impairment; monitor scoliosis and orthopedic problems; assess seizures or behavioral symptoms if present. The 2016 series documents gastrostomy in one patient and spinal rods for progressive scoliosis in another. The 2023 newborn received tube feeding, multidisciplinary follow-up, **Ponseti correction of clubfeet**, and physiotherapy, after which the reported contractures improved. The 2022 noncanonical p.His348Arg case describes physiotherapy, later occupational therapy, and improved social interaction after approximately six months; attribution to therapy rather than development alone is not established. Suggested **NCIT intervention concepts** for local vocabulary matching: *Gastrostomy*, *Enteral Nutrition*, *Physical Therapy*, *Occupational Therapy*, *Speech Therapy*, *Hearing Aid*, *Cochlear Implantation*, *Orthopedic Surgery*, *Genetic Counseling*, and *Anticonvulsant Therapy*; specific NCIT codes were not verified. (heinen2016aspecificmutation pages 4-5, pereiranunes2023novelarthrogryposismultiplex pages 1-2, pereiranunes2023novelarthrogryposismultiplex pages 2-4, bajaj2022noveldenovo pages 2-3)

A 2026 single-case report describes unsuccessful hearing aids and subsequent **left cochlear implantation** in a child with severe congenital auditory malformations; it is not evidence of predictable implant effectiveness for the recurrent p.Tyr446Cys genotype. Treat epilepsy using ordinary patient-specific clinical practice, not an asserted syndrome-specific antiepileptic regimen. **No Pierpont-specific pharmacotherapy, pharmacogenomic rule, molecularly targeted drug, gene/cell/RNA therapy, immunotherapy, controlled treatment-response rate, or disease-specific adverse-event estimate** was found. ClinicalTrials.gov **NCT01793168** (https://clinicaltrials.gov/study/NCT01793168) is a broad **observational rare-disease registry**, not evidence of a Pierpont interventional treatment trial or a proven Pierpont treatment cohort. (toropchina2026bilateralsensorineuraldeafness pages 2-3, toropchina2026bilateralsensorineuraldeafness pages 3-5, NCT01793168 chunk 1)

## 13. Prevention and counseling

Because the initiating lesion is a germline variant, no lifestyle change, environmental remediation, vaccination, or medication is known to prevent occurrence. **Primary prevention** is therefore limited to informed reproductive options in families with a known pathogenic variant, including genetic counseling and, where appropriate, prenatal or preimplantation testing; **secondary prevention** means prompt clinical/genomic diagnosis and early hearing, feeding and developmental assessment; **tertiary prevention** means monitoring and treating complications such as malnutrition, communication impairment, scoliosis and seizures. Routine population carrier or newborn screening specifically for Pierpont syndrome has not been established. Parental testing informs recurrence counseling, but an apparently de novo result does not absolutely exclude parental germline mosaicism. (heinen2016aspecificmutation pages 1-1, bajaj2022noveldenovo pages 2-3, pereiranunes2023novelarthrogryposismultiplex pages 1-2, nagy2024thespectrumof pages 9-10)

## 14. Other species and naturally occurring disease

Pierpont syndrome is established here as a **human** disease (**Homo sapiens; NCBI Taxonomy 9606**). The ortholog **Tbl1xr1** is experimentally studied in **Mus musculus; NCBI Taxonomy 10090**, but these mice have an **engineered**, not documented naturally occurring, syndrome-associated allele. No validated spontaneous veterinary Pierpont syndrome, affected breed/VBO identifier, breed prevalence, comparative spontaneous pathology, zoonotic transmission, or cross-species infectious susceptibility was identified. Mouse and human conservation supports comparative mechanistic study, not an assertion of naturally occurring animal disease. Species-specific NCBI Gene accession numbers were not verified. (heinen2016aspecificmutation pages 5-6, hu2022ananimalmodel pages 2-3, hu2022ananimalmodel pages 4-5)

## 15. Model organisms and research utility

**Most direct allele model:** CRISPR-engineered **Tbl1xr1^Y446C/Y446C** mice. The **heterozygous mice did not show a detectable phenotype** in that study, although human disease is heterozygous. Homozygous males showed reduced postnatal weight gain; mutants had greater relative lean and lower fat mass, reduced bone mineral density, and elevated auditory brainstem-response thresholds. Cochlear histology showed no obvious damage, thyroid hormone concentrations were unchanged, and the tested locomotor assay found no significant deficit. Human-characteristic localized hand/foot fat pads were **not reproduced**. The mouse-model abstract states that mutant animals “displayed delayed growth, altered body composition with increased relative lean mass and impaired hearing.” This model is useful for auditory and adipose mechanisms but does not fully reproduce human dosage, fat-pad localization, or motor delay. https://doi.org/10.1093/hmg/ddac086, **2022**; thyroid follow-up https://doi.org/10.1530/etj-23-0077, **2023**. (hu2022ananimalmodel pages 4-5, hu2022ananimalmodel pages 5-6, hu2022ananimalmodel pages 6-7, hu2022ananimalmodel pages 7-8, hu2023theroleof pages 1-2)

**Complementary—but mechanistically distinct—models:** conditional/Cre-derived **Tbl1xr1 knockout mice**, embryonic mouse neural stem cells, cultured mouse neurons, and HEK293 mutant-protein assembly assays. Knockout mice display cortical, neuronal, motor, memory and social abnormalities; knockout neural progenitors reveal NCOR/HDAC3 and MAPK-related biology, **not a validated Pierpont-specific Y446C loss-of-function mechanism**. The human Y446C protein’s preserved complex assembly and the mutant’s rescue of knockout progenitor proliferation are important limitations on simple extrapolation. Model resources for prospective annotation include MGI/IMSR, but a specific stock/strain accession was not independently verified. No validated Pierpont-specific zebrafish, fly, worm, patient iPSC/organoid, or naturally affected animal model emerged from these sources. (mastrototaro2021tbl1xr1ensuresbalanced pages 1-2, mastrototaro2021tbl1xr1ensuresbalanced pages 4-6, mastrototaro2021tbl1xr1ensuresbalanced pages 6-8, mastrototaro2021tbl1xr1ensuresbalanced pages 10-11, mastrototaro2021tbl1xr1ensuresbalanced pages 11-13, heinen2016aspecificmutation pages 1-1)

**Evidence priority for database entry:** curate the verified p.Tyr446Cys phenotype and its six-case denominators first; keep other variants and the 41-person TBL1XR1 survey in separately qualified evidence records; flag original HGVS inconsistency, single-case organ findings, model-to-human inference, and all unverified ontology accession numbers. (heinen2016aspecificmutation pages 1-1, heinen2016aspecificmutation pages 1-2, heinen2016aspecificmutation media 65f1395b, nagy2024thespectrumof pages 4-5, pereiranunes2023novelarthrogryposismultiplex pages 1-2, mastrototaro2021tbl1xr1ensuresbalanced pages 11-13)

References

1. (heinen2016aspecificmutation pages 1-1): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

2. (heinen2016aspecificmutation pages 1-2): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

3. (nagy2024thespectrumof pages 2-4): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

4. (nagy2024thespectrumof pages 4-5): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

5. (pereiranunes2023novelarthrogryposismultiplex pages 1-2): Joana Pereira-Nunes, Ana Vilan, Ana Grangeia, and Renata d’Oliveira. Novel arthrogryposis multiplex congenita presentation in a newborn with pierpont syndrome. Journal of Investigative Medicine High Impact Case Reports, Jan 2023. URL: https://doi.org/10.1177/23247096221150637, doi:10.1177/23247096221150637. This article has 3 citations.

6. (nagy2024thespectrumof pages 1-2): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

7. (bajaj2022noveldenovo pages 2-3): Shruti Bajaj, Pradnya Gadgil, Venu Seenappa, Phani N. Setty, Vaishali Joshi, and Shailee Shah. Novel de novo tbl1xr1 variant causing pierpont syndrome in an indian child: a case report and genotype–phenotype review of reported patients. Apr 2022. URL: https://doi.org/10.1055/s-0042-1745808, doi:10.1055/s-0042-1745808. This article has 4 citations and is from a peer-reviewed journal.

8. (toropchina2026bilateralsensorineuraldeafness pages 1-2): Liya Vladimirovna Toropchina, Elena Isaakovna Zelikovich, Natalia Nikolaevna Martynovich, Sarkit Kozhabergenovna Kozhantaeva, and Ender Güçlü. Bilateral sensorineural deafness and congenital malformation of the middle, internal ear and auditory nerves in a child with pierpont syndrome: a case report. Düzce Tıp Fakültesi Dergisi, 28:108-112, Apr 2026. URL: https://doi.org/10.18678/dtfd.1808235, doi:10.18678/dtfd.1808235. This article has 0 citations.

9. (heinen2016aspecificmutation pages 4-5): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

10. (heinen2016aspecificmutation pages 5-6): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

11. (pereiranunes2023novelarthrogryposismultiplex pages 2-4): Joana Pereira-Nunes, Ana Vilan, Ana Grangeia, and Renata d’Oliveira. Novel arthrogryposis multiplex congenita presentation in a newborn with pierpont syndrome. Journal of Investigative Medicine High Impact Case Reports, Jan 2023. URL: https://doi.org/10.1177/23247096221150637, doi:10.1177/23247096221150637. This article has 3 citations.

12. (bajaj2022noveldenovo pages 3-4): Shruti Bajaj, Pradnya Gadgil, Venu Seenappa, Phani N. Setty, Vaishali Joshi, and Shailee Shah. Novel de novo tbl1xr1 variant causing pierpont syndrome in an indian child: a case report and genotype–phenotype review of reported patients. Apr 2022. URL: https://doi.org/10.1055/s-0042-1745808, doi:10.1055/s-0042-1745808. This article has 4 citations and is from a peer-reviewed journal.

13. (hu2022ananimalmodel pages 7-8): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

14. (nagy2024thespectrumof pages 9-10): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

15. (heinen2016aspecificmutation pages 2-3): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

16. (heinen2016aspecificmutation media 65f1395b): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

17. (wright2011pierpontsyndromea pages 6-8): Emma M.M. Burkitt Wright, Mohnish Suri, Susan M. White, Nicole de Leeuw, Anneke T. Vulto‐van Silfhout, Fiona Stewart, Shane McKee, Sahar Mansour, Fiona C Connell, Maya Chopra, Edwin P. Kirk, Koen Devriendt, Willie Reardon, Han Brunner, and Dian Donnai. Pierpont syndrome: a collaborative study. American Journal of Medical Genetics Part A, 155:2203-2211, Aug 2011. URL: https://doi.org/10.1002/ajmg.a.34147, doi:10.1002/ajmg.a.34147. This article has 18 citations.

18. (nagy2024thespectrumof pages 5-7): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

19. (nagy2024thespectrumof pages 7-9): Amanda Nagy, Francine Molay, Sarah Hargadon, Claudia Brito Pires, Natalie Grant, Lizbeth De La Rosa Abreu, Jin Yun Chen, Precilla D’Souza, Ellen Macnamara, Cynthia Tifft, Catherine Becker, Claudio Melo De Gusmao, Vikram Khurana, Ann M. Neumeyer, and Florian S. Eichler. The spectrum of neurological presentation in individuals affected by tbl1xr1 gene defects. Orphanet Journal of Rare Diseases, Feb 2024. URL: https://doi.org/10.1186/s13023-024-03083-3, doi:10.1186/s13023-024-03083-3. This article has 6 citations and is from a peer-reviewed journal.

20. (hu2023theroleof pages 1-2): Yalan Hu, Kim Falize, A S Paul van Trotsenburg, Raoul Hennekam, Eric Fliers, Eveline Bruinstroop, and Anita Boelen. The role of transducin β-like 1 x-linked receptor 1 (tbl1xr1) in thyroid hormone metabolism and action in mice. European Thyroid Journal, Jul 2023. URL: https://doi.org/10.1530/etj-23-0077, doi:10.1530/etj-23-0077. This article has 7 citations and is from a peer-reviewed journal.

21. (heinen2016aspecificmutation pages 6-7): Charlotte A Heinen, Aldo Jongejan, Peter J Watson, Bert Redeker, Anita Boelen, Olga Boudzovitch-Surovtseva, Francesca Forzano, Roel Hordijk, Richard Kelley, Ann H Olney, Mary Ella Pierpont, G Bradley Schaefer, Fiona Stewart, A S Paul van Trotsenburg, Eric Fliers, John W R Schwabe, and Raoul C Hennekam. A specific mutation in tbl1xr1 causes pierpont syndrome. Journal of Medical Genetics, 53:330-337, Jan 2016. URL: https://doi.org/10.1136/jmedgenet-2015-103233, doi:10.1136/jmedgenet-2015-103233. This article has 74 citations and is from a domain leading peer-reviewed journal.

22. (mastrototaro2021tbl1xr1ensuresbalanced pages 6-8): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

23. (mastrototaro2021tbl1xr1ensuresbalanced pages 8-10): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

24. (mastrototaro2021tbl1xr1ensuresbalanced pages 10-11): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

25. (mastrototaro2021tbl1xr1ensuresbalanced pages 11-13): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

26. (hu2022ananimalmodel pages 2-3): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

27. (hu2022ananimalmodel pages 3-4): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

28. (hu2022ananimalmodel pages 1-2): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

29. (hu2022ananimalmodel pages 4-5): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

30. (hu2022ananimalmodel pages 6-7): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

31. (mastrototaro2021tbl1xr1ensuresbalanced pages 1-2): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

32. (hu2023theroleof pages 5-7): Yalan Hu, Kim Falize, A S Paul van Trotsenburg, Raoul Hennekam, Eric Fliers, Eveline Bruinstroop, and Anita Boelen. The role of transducin β-like 1 x-linked receptor 1 (tbl1xr1) in thyroid hormone metabolism and action in mice. European Thyroid Journal, Jul 2023. URL: https://doi.org/10.1530/etj-23-0077, doi:10.1530/etj-23-0077. This article has 7 citations and is from a peer-reviewed journal.

33. (wong2026kidneyfailurein pages 1-2): Sze Wa Wong, Pak Chiu Tong, Josephine Shuk Ching Chong, Lettie Chuk Kwan Leung, Eugene Yu Hin Chan, and Alison Lap Tak Ma. Kidney failure in a child with pierpont syndrome: a case report highlight challenges in kidney replacement therapy. Jun 2026. URL: https://doi.org/10.1186/s12882-026-05152-0, doi:10.1186/s12882-026-05152-0. This article has 0 citations and is from a peer-reviewed journal.

34. (ciriaci2024geneticpredispositionto pages 6-8): Nadia Ciriaci, Lise Bertin, and Pierre-Emmanuel Rautou. Genetic predisposition to porto-sinusoidal vascular disorder. Hepatology, Jun 2024. URL: https://doi.org/10.1097/hep.0000000000000973, doi:10.1097/hep.0000000000000973. This article has 25 citations and is from a highest quality peer-reviewed journal.

35. (toropchina2026bilateralsensorineuraldeafness pages 2-3): Liya Vladimirovna Toropchina, Elena Isaakovna Zelikovich, Natalia Nikolaevna Martynovich, Sarkit Kozhabergenovna Kozhantaeva, and Ender Güçlü. Bilateral sensorineural deafness and congenital malformation of the middle, internal ear and auditory nerves in a child with pierpont syndrome: a case report. Düzce Tıp Fakültesi Dergisi, 28:108-112, Apr 2026. URL: https://doi.org/10.18678/dtfd.1808235, doi:10.18678/dtfd.1808235. This article has 0 citations.

36. (toropchina2026bilateralsensorineuraldeafness pages 3-5): Liya Vladimirovna Toropchina, Elena Isaakovna Zelikovich, Natalia Nikolaevna Martynovich, Sarkit Kozhabergenovna Kozhantaeva, and Ender Güçlü. Bilateral sensorineural deafness and congenital malformation of the middle, internal ear and auditory nerves in a child with pierpont syndrome: a case report. Düzce Tıp Fakültesi Dergisi, 28:108-112, Apr 2026. URL: https://doi.org/10.18678/dtfd.1808235, doi:10.18678/dtfd.1808235. This article has 0 citations.

37. (NCT01793168 chunk 1):  Rare Disease Patient Registry & Natural History Study - Coordination of Rare Diseases at Sanford. Sanford Health. 2010. ClinicalTrials.gov Identifier: NCT01793168

38. (hu2022ananimalmodel pages 5-6): Yalan Hu, Peter Lauffer, Michelle Stewart, Gemma Codner, Steffen Mayerl, Heike Heuer, Lily Ng, Douglas Forrest, Paul van Trotsenburg, Aldo Jongejan, Eric Fliers, Raoul Hennekam, and Anita Boelen. An animal model for pierpont syndrome: a mouse bearing the tbl1xr1y446c/y446c mutation. Human Molecular Genetics, 31:2951-2963, Apr 2022. URL: https://doi.org/10.1093/hmg/ddac086, doi:10.1093/hmg/ddac086. This article has 12 citations and is from a domain leading peer-reviewed journal.

39. (mastrototaro2021tbl1xr1ensuresbalanced pages 4-6): Giuseppina Mastrototaro, Mattia Zaghi, Luca Massimino, Matteo Moneta, Neda Mohammadi, Federica Banfi, Edoardo Bellini, Marzia Indrigo, Giulia Fagnocchi, Anna Bagliani, Stefano Taverna, Maria Rohm, Stephan Herzig, and Alessandro Sessa. Tbl1xr1 ensures balanced neural development through ncor complex-mediated regulation of the mapk pathway. Frontiers in Cell and Developmental Biology, Feb 2021. URL: https://doi.org/10.3389/fcell.2021.641410, doi:10.3389/fcell.2021.641410. This article has 24 citations.

## Artifacts

- [Edison artifact artifact-00](Pierpont_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000017 Table 1 details the clinical features of six genetically confirmed Pierpont cases. As requested, the table shows the totals for eac](Pierpont_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

1 of 4 terms resolved to a current term; the rest could not be looked up either way.