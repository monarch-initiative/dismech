---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:56:07.672555'
end_time: '2026-12-14T18:02:17.891600'
duration_seconds: 370.22
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hearing Loss Y-linked 1
  mondo_id: MONDO:0010764
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:400043
  synonyms: DFNY1
provider_config:
  trajectory_id: 9ef9b86b-556b-4529-af32-575550146770
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9ef9b86b-556b-4529-af32-575550146770
trajectory_id: 9ef9b86b-556b-4529-af32-575550146770
answer_status: successful
citation_count: 42
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  relevance_assessed: 9
  on_topic: 0
  unresolved_references:
  - DOI:10.13201/j.issn.2096-7993.2023.03.005
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Hearing_Loss_Y-linked_1-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Hearing_Loss_Y-linked_1-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000024 The requested Figure 3 panels A and B
    from page 4 show the structure of unaffected versus affected DFNY1 Y chromosomes.
    Panel A dep'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hearing Loss Y-linked 1
- **MONDO ID:** MONDO:0010764 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:400043
- **Synonyms:** DFNY1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hearing Loss Y-linked 1** covering all of the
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

# Hearing loss, Y-linked 1 (DFNY1): disease-characteristics report

**Causal gene: no individual gene has been established.** DFNY1 refers to a rare, postlingual, progressive, nonsyndromic hearing-loss phenotype segregating with a **complex Y-chromosome structural rearrangement**, not a proven pathogenic variant in a named Y-linked gene. In the best-characterized Chinese pedigree, the rearranged Y chromosome carries duplicated Y-derived segments and approximately 160 kb of chromosome-1 DNA from the DFNA49 hearing-loss interval. The inserted segment includes **CASQ1, PEA15, DCAF8, PEX19, COPA**, and part of **NCSTN**; these are *positional candidates*, not individually established DFNY1 causal genes. This distinction is essential when interpreting MONDO:0010764 (hearing loss, Y-linked 1) and OMIM 400043. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2013geneticbasisof media b4dd5fa3)

**Evidence convention.** “DFNY1-specific” below refers principally to the original human pedigree and its subsequent molecular investigation. Studies of other hereditary hearing-loss subtypes inform general clinical practice but do **not** establish DFNY1-specific mechanisms, outcomes, or treatment efficacy. A compact evidence summary follows. (wang2013geneticbasisof pages 1-2, wang2004ylinkedinheritanceof pages 4-5, zhang2023[geneticsofpediatric pages 1-3)

| Feature | Human evidence | Interpretation / knowledge-base constraint |
|---|---|---|
| Founding pedigree and penetrance | Seven-generation Chinese pedigree with 129 members; 29 of 32 patrilineal relatives had bilateral, symmetric sensorineural hearing loss, corresponding to 91% penetrance. Onset ranged from 7 to 27 years, with a mean of 12.7 ± 6.4 years. (wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5, wang2004ylinkedinheritanceof pages 1-1) | Postlingual, progressive, nonsyndromic Y-linked hearing loss; estimates derive from one extended family rather than population surveillance. |
| Audiometric severity | Among 18 patrilineal relatives evaluated audiometrically, 11 had severe, six had moderate, and one had mild hearing loss. (wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5) | Severity is variable and generally moderate to severe; no disease-wide frequency can be inferred beyond this pedigree. |
| Tinnitus and vestibular findings | Tinnitus occurred in 3 of 18 evaluated affected relatives; no obvious vestibular dysfunction was reported. Temporal-bone CT in seven individuals showed no abnormality. (wang2004ylinkedinheritanceof pages 4-5) | Tinnitus is an occasional associated symptom; vestibular dysfunction and gross temporal-bone malformation are not established DFNY1 features. |
| Inheritance and lesion | Father-to-son transmission cosegregated with a germline complex pericentric-Yp rearrangement comprising discontinuous Y-chromosome duplications and an approximately 160-kb chromosome-1 insertion derived entirely from DFNA49. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2013geneticbasisof media b4dd5fa3) | Record the causal factor as a Y-linked structural rearrangement, not a pathogenic sequence variant in a named Y-chromosome gene. |
| Inserted gene content | The chromosome-1 insert contains **CASQ1**, **PEA15**, **DCAF8**, **PEX19**, **COPA**, and exons 1–3 of **NCSTN**. (wang2013geneticbasisof pages 2-5, wang2013geneticbasisof media b4dd5fa3) | These are positional candidates within the inserted segment; none has been individually proven to cause DFNY1. |
| Proposed mechanism | Investigators hypothesized that a third copy of one or more DFNA49-region genes causes hearing loss through dosage sensitivity; altered expression and truncation or fusion products were also considered. No DFNY1-family expression data or nonsynonymous variants in the inserted RefSeq genes were found. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5) | The mechanism remains inferred. Do not assign a single causal gene, protein defect, molecular pathway, or ACMG-classified sequence variant. |
| Distinct **TBL1Y** disorder | A separate Italian pedigree carried **TBL1Y** c.206A>T, p.Asp69Val and had adult-onset sensorineural hearing loss with benign prostatic hyperplasia and an increased free-to-total PSA ratio. (stazio2019tbl1yanew pages 6-8, stazio2019tbl1yanew pages 1-2) | This is syndromic TBL1Y-associated hearing loss and must not be conflated with OMIM 400043 or DFNY1 in the Chinese pedigree. |
| Contemporary interventions | Evidence published in 2024 supports genetic testing, hearing rehabilitation, communication training, hearing aids, and cochlear implantation for hearing loss generally. (sansovic2024spectrumofgenetic pages 1-2, marcotti2024effectivenessofthe pages 1-2, cuda2024improvingqualityof pages 1-2, zhuri2024investigationoftargeted pages 1-2) | These implementations are not DFNY1-specific; no DFNY1-targeted drug, gene therapy, clinical trial, or treatment-response series is established. |


*Table: Human evidence defining DFNY1 and the principal constraints for knowledge-base annotation. The table separates demonstrated pedigree and structural-variant findings from hypotheses, unrelated TBL1Y disease, and generic hearing-loss interventions.*

## 1. Disease information

DFNY1, also called **hearing loss Y-linked 1**, **Y-linked nonsyndromic hearing impairment**, or **Y-linked deafness 1**, describes sensorineural hearing loss transmitted down a paternal line. Its principal identifiers are **MONDO:0010764 (hearing loss, Y-linked 1)**, as supplied for this entry, and **OMIM 400043** ([OMIM record](https://omim.org/entry/400043)). An independently verified DFNY1-specific Orphanet number, MeSH descriptor, or ICD-10/ICD-11 code was not established in the retrieved sources; generic hearing-loss codes should not be presented as unique DFNY1 identifiers. Evidence is from recruited relatives, examinations, and molecular investigations, subsequently summarized at disease level—not an electronic-health-record prevalence cohort. (wang2013geneticbasisof pages 1-2, wang2004ylinkedinheritanceof pages 1-1)

The originating report, published **June 2004**, described a **129-member, seven-generation Chinese family**. The investigators characterized the hearing impairment as “**bilateral, symmetrical, sensorineural, postlingual, and progressive**.” A molecular study appeared online **24 January 2013**, with a February 2013 journal issue. (wang2004ylinkedinheritanceof pages 1-1, wang2013geneticbasisof pages 2-5)

## 2. Etiology: causes, risks, protection, and interactions

**Established association.** The affected paternal branch carries a germline, complex rearrangement near the Y centromere comprising discontinuously duplicated Y sequence and chromosome-1 DNA; tested affected relatives shared the duplication, whereas tested unaffected relatives did not. The authors considered the rearrangement likely causal because it arose on the affected branch, but did not prove which inserted gene, regulatory element, or molecular effect produces deafness. Paternal inheritance and age are therefore the useful DFNY1-specific risk indicators; belonging to a family with *unrelated* inherited hearing loss does not imply this particular rearrangement. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5)

**Environmental context, not a demonstrated DFNY1 trigger.** The original investigators considered known hearing-loss exposures and found no explanatory aminoglycoside history among the affected patrilineal relatives. One daughter of an affected father also had hearing impairment, but she had received repeated **gentamicin** treatment at age three; her phenotype should not be counted as evidence of female Y-linked transmission. Noise, infection, aging, and ototoxic medications can independently damage hearing, but no DFNY1-specific environmental susceptibility, protective allele, modifier gene, diet, or quantitative gene–environment interaction has been demonstrated. Avoiding unnecessary ototoxic exposure and harmful noise is sensible *general* hearing protection, not prevention of the inherited DFNY1 lesion. (wang2004ylinkedinheritanceof pages 2-3, wang2004ylinkedinheritanceof pages 4-5, rosa2024hearinglossgenetic pages 1-2)

## 3. Phenotypes

| Phenotype and type | DFNY1-specific characterization | Ontology suggestion |
|---|---|---|
| Bilateral sensorineural hearing impairment; clinical sign and audiometric abnormality | **29/32** patrilineal relatives were described as affected (**90.6%** in that pedigree); hearing loss was usually symmetric, postlingual, and progressive. Reported onset: **7–27 years**, mean **12.7 ± 6.4 years**. Among **18** audiometrically assessed relatives: **11 severe**, **six moderate**, **one mild**. These are family observations, not population-wide frequencies. | **HP:0000407 (Sensorineural hearing impairment)**; broader **HP:0000365 (Hearing impairment)**. (wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5, wang2004ylinkedinheritanceof pages 1-1) |
| Tinnitus; symptom | **Three of 18** assessed affected relatives reported tinnitus; onset was separately described at ages **10, 37, and 50**. Its frequency outside this pedigree is unknown. No independently verified tinnitus-specific HP identifier is assigned here. | No verified CURIE. (wang2004ylinkedinheritanceof pages 4-5) |
| Vestibular dysfunction, gross temporal-bone abnormality, or systemic syndrome | **Not established as DFNY1 phenotypes**: no obvious vestibular dysfunction was reported; temporal-bone CT in seven examined individuals found no abnormality; history and examination did not identify a consistent cardiovascular, visual, metabolic, or neurologic syndrome. | Do not annotate absent findings as positive phenotypes. (wang2004ylinkedinheritanceof pages 4-5) |

Hearing impairment plausibly compromises speech understanding, communication, education, employment, and social participation. **No DFNY1-specific EQ-5D, SF-36, WHOQOL, or speech-language outcome dataset was identified**; these consequences and measures should be recorded as general hearing-loss considerations, not measured DFNY1 outcomes. For context only, a **2024** prospective study of **100 older adults with severe-to-profound hearing loss of unspecified etiology** found mean health-utility improvement of **0.13** at 18 months after cochlear implantation; none was identified as having DFNY1. (cuda2024improvingqualityof pages 1-2)

## 4. Genetic and molecular information

**Lesion and evidence.** Sequencing of closely related affected and unaffected family Y chromosomes found only four base-substitution differences; the substitution specific to the affected branch lay outside an annotated gene and was considered a poor causal candidate. Read-depth analysis, comparative genomic hybridization, breakpoint analysis, metaphase fluorescence in situ hybridization (**FISH**), and fiber-FISH instead characterized **three discontinuously duplicated Y segments** originating between the TSPY1 array at approximately **9.3 Mb** and the centromeric gap at approximately **10.1 Mb**, together with an approximately **160-kb chromosome-1 insertion** in pericentric Yp. The chromosome-1 junctions were near **160.16 Mb** and **160.32 Mb** in the study’s reference-coordinate context; the paper also describes hg19/GRCh37 Y coordinates. Published junction accessions are **KC489797–KC489798**. These are not sufficient to generate an unambiguous patient-specific HGVS variant designation without the full validated rearrangement representation. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, xue2009humanychromosome pages 1-2)

The insert contains five complete RefSeq genes—**CASQ1, PEA15, DCAF8, PEX19, COPA**—and **NCSTN exons 1–3**. The Y-derived duplicated material includes **TSPY1**, but the authors considered increased TSPY1 copy number an unlikely explanation: copy number varies in other individuals without reported deafness. Their preferred, *unconfirmed* explanation was increased dosage of one or more chromosome-1 genes in the overlapping **DFNA49** interval; alternative explanations included inappropriate expression or altered/truncated/fusion products. In their words, “**No expression data are available from the DFNY1 family**.” No nonsynonymous mutation was identified in the inserted RefSeq genes. Assign **no proven causal gene, HGNC gene–disease association, pathogenic sequence variant, population allele frequency, ACMG/AMP classification for a particular small variant, protein loss-of-function label, or DFNY1 modifier**. Germline inheritance of the rearranged Y is supported by its segregation; a somatic disease mechanism is not. (wang2013geneticbasisof pages 2-5, wang2013geneticbasisof media b4dd5fa3)

**Do not conflate with TBL1Y.** A *different*, Italian family was reported with **TBL1Y c.206A>T, p.Asp69Val** and hearing loss accompanied by benign prostatic hyperplasia. Its reported cell experiments support TBL1Y-protein instability, but neither that variant nor its proposed protein mechanism was demonstrated in the original DFNY1 Chinese pedigree. It must not be silently assigned to OMIM 400043. No DFNY1-specific DNA-methylation, histone, or chromatin signature has been reported in the examined sources. (stazio2019tbl1yanew pages 6-8, stazio2019tbl1yanew pages 1-2)

## 5. Environmental information

No toxin, occupation, radiation exposure, dietary pattern, smoking status, alcohol exposure, or infectious agent has been identified as the initiating cause of **this inherited syndrome**. Clinically, document noise history, childhood infection, head injury, and potentially ototoxic drugs to recognize *additional* causes of hearing loss; the daughter exposed to gentamicin in the original pedigree illustrates the importance of separating coincidental hearing loss from paternal Y-linked transmission. There is no applicable DFNY1 pathogen, infectious transmission route, vaccine, or CHEBI-annotated disease-specific therapeutic compound established by these reports. (wang2004ylinkedinheritanceof pages 2-3, wang2004ylinkedinheritanceof pages 4-5, rosa2024hearinglossgenetic pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—observations and inferences distinguished:**

1. A germline rearrangement of the paternal Y chromosome **leads to** local duplication of discontinuous Y segments and insertion of approximately 160 kb of chromosome-1 DNA into pericentric Yp; its presence in the affected branch is **demonstrated**. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2013geneticbasisof media b4dd5fa3)
2. The insertion **results in** an additional genomic copy of the chromosome-1 fragment containing CASQ1, PEA15, DCAF8, PEX19, COPA, and part of NCSTN; the **DNA copy change is demonstrated**, whereas increased expression of any one gene is **inferred, not measured**. (wang2013geneticbasisof pages 2-5)
3. **Proposed primary branch:** increased dosage or altered regulation of one or more DFNA49-region genes **leads to** abnormal auditory-system function; **alternative branch:** breakpoint-associated truncation/fusion or ectopic expression **leads to** the same proposed dysfunction. **Neither branch has been experimentally established in DFNY1 tissue**, and the responsible cell population and biochemical process remain unidentified. (wang2013geneticbasisof pages 2-5)
4. The unidentified auditory dysfunction **results in**, by **clinical inference**, progressively impaired sound detection/processing and **leads to** the *observed* postlingual bilateral sensorineural hearing loss; occasional tinnitus follows or accompanies hearing impairment, but its specific causal connection has not been established. (wang2004ylinkedinheritanceof pages 4-5, wang2004ylinkedinheritanceof pages 1-1)

Breakpoint microhomology was **consistent with** fork stalling and template switching as a possible *rearrangement-generating process*; it is not proof of the downstream deafness mechanism. No DFNY1-specific Wnt, MAPK, mTOR, PI3K–AKT, inflammatory, apoptotic, mitochondrial, ion-channel, metabolic, immune, or epigenetic pathway has been demonstrated. Likewise, there are **no identified DFNY1-family transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial-transcriptomic, multi-omic, or CRISPR-screen results** in the retrieved evidence. Assigning corresponding GO biological-process or CL cell-type terms as disease-specific mechanistic annotations would overstate the evidence. The verified genomic structural feature is the Y–chromosome-1 insertion/duplication, not a measured downstream molecular signature. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5)

## 7. Anatomical structures affected

The **auditory system** is functionally affected on both sides. Because the phenotype is sensorineural, the inner ear/cochlea and auditory neural pathways are reasonable **anatomical candidates**, but the source does not pinpoint hair cells, supporting cells, spiral ganglion neurons, a particular organelle, or a particular side as the primary lesion. Normal temporal-bone CT in seven assessed relatives does not exclude microscopic or functional cochlear disease. No secondary nonauditory organ involvement was established for this DFNY1 pedigree. Accordingly, specific UBERON, CL, and GO cellular-component disease annotations are withheld pending verified term mappings **and** evidence identifying the involved structure. (wang2004ylinkedinheritanceof pages 4-5)

## 8. Temporal development

The original pedigree's affected individuals developed hearing loss **after language acquisition**, at **7–27 years** in the published assessment, with subsequent **progression** and variable severity. Children aged **under one, two, and four years** in the paternal line had normal hearing when examined; that finding does not show they would remain unaffected after the usual age of onset. The later molecular study described affected adult males in the originally recorded branch but also identified a more distant **unaffected male-line branch** preceding the causative rearrangement. No standardized stages, median time to severe loss, remission rate, or DFNY1-specific longitudinal progression curve are available. Audiologic surveillance during school years and thereafter is prudent for at-risk paternal descendants; its optimum interval has not been tested specifically in DFNY1. (wang2013geneticbasisof pages 1-2, wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5)

## 9. Inheritance and population

Inheritance of the characterized family lesion is **Y-linked, father-to-son**, not X-linked or mitochondrial. The frequently quoted **91%** is **29 affected of 32 patrilineal relatives observed in one pedigree**, not a population-penetrance estimate or proof of lifelong incomplete penetrance: several young relatives were still below the observed onset window. Daughters do not inherit their father's Y chromosome under the usual pattern of sex-chromosome transmission. Variable mild-to-severe expressivity was documented among assessed affected males. Neither genetic anticipation nor germline mosaicism was established. Consanguinity is not needed to explain the observed father-to-son pattern, and no population carrier-frequency estimate exists for this specific complex rearrangement. (wang2013geneticbasisof pages 1-2, wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5)

The molecularly investigated family originated in **Jiangxi Province, China**, and the 2013 investigators noted another reported Y-linked hearing-loss family of **Tujia** ancestry, but wrote that its relationship to the first family was **unknown**. The same causal rearrangement was **not established** in that second family, so it should not be counted as a molecular replication of DFNY1. No defensible DFNY1-specific incidence, prevalence per 100,000, global geographic distribution, founder frequency, or population sex ratio is available; “male only” describes expected inheritance in this reported paternal-line disorder, not a measured epidemiologic ratio. General congenital hearing loss affects approximately **2–3 per 1,000 births** according to a **2024** review, but that statistic **must not** be used as DFNY1 prevalence. (wang2013geneticbasisof pages 5-6, wang2004ylinkedinheritanceof pages 2-3, rosa2024hearinglossgenetic pages 1-2)

## 10. Diagnostics and screening

**Clinical assessment.** Document a multigenerational pedigree, especially affected fathers and sons; assess age of onset, hearing in both ears, speech perception, tinnitus, vestibular complaints, medications, infections, and noise exposure. Perform serial pure-tone **air- and bone-conduction audiometry**, speech audiometry as appropriate, tympanometry/acoustic reflexes, and auditory brainstem response when indicated. The founding study used these tests, with conventional karyotyping and temporal-bone CT in selected individuals; **normal routine karyotypes and CT did not exclude** the later-discovered Y rearrangement. Imaging is useful when clinical findings suggest malformation or another diagnosis, not a demonstrated DFNY1 biomarker. No diagnostic serum enzyme assay, blood metabolite, biopsy, or disease-specific electrophysiologic signature beyond evaluation of hearing has been validated. (wang2004ylinkedinheritanceof pages 1-2, wang2004ylinkedinheritanceof pages 4-5, wang2004ylinkedinheritanceof pages 5-6)

**Molecular assessment.** In a family suspected of DFNY1, first confirm the pedigree and consider common alternative inherited/acquired hearing-loss explanations. If the known family rearrangement is documented, a clinical laboratory can design **junction-spanning or copy-number assays** and test segregation across father–son pairs. If it is unknown, **structural-variant-capable whole-genome sequencing** with adequate Y coverage, copy-number analysis, and confirmation by appropriately designed FISH, long-read sequencing, or breakpoint PCR is more directly relevant than a conventional coding-only exome or point-mutation hearing-loss panel. **Chromosomal microarray** might flag duplicated material but may not locate it on Y or reconstruct its architecture; **standard karyotyping** was uninformative in the original family. A negative routine **WES**, panel, or single-gene test cannot rule out this rearrangement. These are **reasoned testing recommendations based on the demonstrated lesion**, not a prospectively validated DFNY1 diagnostic algorithm. Mitochondrial sequencing, repeat-expansion testing, RNA sequencing, proteomics, metabolomics, and liquid biopsy are not specific first-line DFNY1 tests; use them only if another diagnosis is suspected. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2004ylinkedinheritanceof pages 4-5)

The differential includes **autosomal and X-linked inherited hearing loss**, mitochondrial susceptibility to aminoglycoside-associated hearing loss, age/noise-related loss, infection, and other ototoxicity. Male-to-male transmission favors a paternal Y-associated explanation, but *only* segregation with an appropriate rearrangement supports this molecular diagnosis. In a **2024 Croatian study of 306 patients with nonsyndromic hearing loss**, the genetic cause was identified in **121/306 (39.5%)** using its testing strategy; that is a *general* diagnostic-yield illustration, not DFNY1 test sensitivity. Since DFNY1 is generally **postlingual**, a passed newborn hearing screen does not exclude later-onset disease: counsel affected families about follow-up audiometry. There is no validated population DFNY1 carrier-screening assay. (wang2004ylinkedinheritanceof pages 4-5, rosa2024hearinglossgenetic pages 1-2, sansovic2024spectrumofgenetic pages 1-2)

## 11. Outcomes and prognosis

The documented disease burden is **persistent, progressive hearing impairment**, ranging from mild to severe in measured relatives, with occasional tinnitus; untreated communication difficulties are clinically plausible. No DFNY1-specific survival, life expectancy, mortality, hospitalization, employment, quality-of-life score, recovery probability, or genotype-based prognostic biomarker has been published in the sources examined. It would be inappropriate to imply excess DFNY1 mortality or predict cochlear-implant outcomes from unrelated genetic subtypes. In affected families, age of onset and repeated audiograms are more defensible practical prognostic indicators than an unvalidated molecular marker. (wang2004ylinkedinheritanceof pages 3-4, wang2004ylinkedinheritanceof pages 4-5, cuda2024improvingqualityof pages 1-2)

## 12. Treatment and real-world implementation

There is **no established DFNY1-specific drug, pharmacogenomic recommendation, RNA therapy, cell therapy, gene editing, targeted drug, immunotherapy, or approved gene therapy**; no DFNY1-specific interventional NCT study was identified in the retrieved trial searches. Management should instead be individualized to actual hearing thresholds and functional needs: audiology follow-up, hearing aids where amplification helps, assistive listening technology, communication-access accommodations and auditory/communication rehabilitation, and assessment for **cochlear implantation** when hearing loss becomes severe enough and hearing aids provide inadequate benefit. The DFNY1 literature does not report response rates, device adverse-event rates, or a genotype-based device-selection rule. NCIT intervention CURIEs are omitted because exact identifiers were not independently verified. (wang2004ylinkedinheritanceof pages 4-5, marcotti2024effectivenessofthe pages 1-2, cuda2024improvingqualityof pages 1-2)

**Context, not a DFNY1 treatment trial:** a **2024** randomized study of **114 older hearing-aid users** found that active communication education improved several quality-of-life domains relative to informational lectures, particularly social relationships; a separate **2024** prospective study reported the **0.13** mean health-utility gain after cochlear implantation noted above. Neither enrolled a documented DFNY1 cohort. In another genetic condition, **OTOF-related autosomal-recessive DFNB9**, a **2024** five-child bilateral gene-therapy study reported hearing restoration in all five. This is an important development in *genotype-specific* hearing treatment, **not evidence that OTOF therapy works in DFNY1**, whose causal target remains unresolved. (marcotti2024effectivenessofthe pages 1-2, cuda2024improvingqualityof pages 1-2)

## 13. Prevention

**Primary:** no proven intervention prevents occurrence of the inherited rearrangement in descendants who inherit the affected paternal Y chromosome. General noise protection and avoidance of unnecessary ototoxic exposure can reduce *additional* hearing injury but cannot remove the inherited lesion. Vaccination or antimicrobial prophylaxis is not a DFNY1-specific measure. **Secondary:** identify at-risk sons through pedigree-informed genetic counseling, consider a validated family-specific structural-variant assay where available, and arrange hearing assessment beyond the newborn period; early recognition permits timely support. **Tertiary:** hearing devices, communication access, rehabilitation, and tinnitus assessment aim to limit disability rather than reverse the DNA rearrangement. Prenatal or preimplantation testing is technically conceivable **only after an actionable family-specific rearrangement assay is developed and validated**, with counseling sensitive to the diverse perspectives of deaf people and families. No DFNY1-specific screening program, preventive medication, or demonstrated risk-reduction percentage is available. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2004ylinkedinheritanceof pages 3-4, marcotti2024effectivenessofthe pages 1-2)

## 14. Other species and natural disease

DFNY1 as described here is a **human** pedigree condition; no naturally occurring veterinary counterpart with the *same rearrangement* was identified. There is consequently no substantiated affected breed, veterinary prevalence, cross-species transmission, zoonotic potential, or demonstrably conserved disease-producing Y–chromosome-1 rearrangement. Although named genes in the inserted segment may have orthologs, orthology alone does not establish the analogous condition in another species. Species or breed CURIEs are not supplied without an independently verified ontology entry and relevant disease evidence. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5)

## 15. Model organisms

No **DFNY1-rearrangement-specific** knockout, knock-in, humanized mouse, zebrafish, organoid, induced pluripotent stem-cell, or cellular model with demonstrated recapitulation of the human phenotype was identified. An experimental model would need to reproduce the **interchromosomal insertion and local Y rearrangement**, or separately test candidate chromosome-1 gene dosage in relevant auditory cells; changing **TBL1Y**, **TSPY1**, or **OTOF** alone would not model the established DFNY1 family lesion. No validated DFNY1 rescue experiment, functional-genomics screen, comparative pathology series, model repository accession, or quantified model treatment response can therefore be annotated. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, stazio2019tbl1yanew pages 1-2)

### Selected source records and exact supporting quotations

- **Wang QJ et al., June 2004**, *Journal of Medical Genetics* **41:e80**, [DOI:10.1136/jmg.2003.012799](https://doi.org/10.1136/jmg.2003.012799). Original human pedigree. Exact article-summary wording: “**the extremely high penetrance (91%) in the patrilineal relatives, but almost no penetrance in the matrilineal relatives**.” This is a *within-pedigree* statement. (wang2004ylinkedinheritanceof pages 1-1)
- **Wang Q et al., online 24 January 2013; February 2013 issue**, *American Journal of Human Genetics* **92:301–306**, [DOI:10.1016/j.ajhg.2012.12.015](https://doi.org/10.1016/j.ajhg.2012.12.015). Human genomic and cytogenetic study. Exact abstract quotation: “**We suggest that a third copy of one or more genes from the shared segment of chromosome 1 might be responsible for the hearing-loss phenotype.**” The word *suggest* is consequential: dosage and the specific gene are **unconfirmed**. The paper’s cropped Figure 3 shows the inserted chromosome-1 material on the affected Y. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof media b4dd5fa3)
- **Di Stazio M et al., published online October 2018; 2019 journal volume**, *European Journal of Human Genetics* **27:466–474**, [DOI:10.1038/s41431-018-0282-4](https://doi.org/10.1038/s41431-018-0282-4). Separate human **TBL1Y** syndromic family and functional experiments; not molecular proof for the Chinese DFNY1 lesion. (stazio2019tbl1yanew pages 6-8, stazio2019tbl1yanew pages 1-2)
- **Zhang J et al., March 2023**, pediatric hearing-genetics review, [DOI:10.13201/j.issn.2096-7993.2023.03.005](https://doi.org/10.13201/j.issn.2096-7993.2023.03.005). Contemporary review from investigators including a member of the original DFNY1 team: it still describes **one DFNY1 locus**, not an identified individual DFNY1 causal gene. (zhang2023[geneticsofpediatric pages 1-3)
- **Sansović I et al., June 2024**, *Croatian Medical Journal* **65:198–209**, [DOI:10.3325/cmj.2024.65.198](https://doi.org/10.3325/cmj.2024.65.198); **Marcotti A et al., October 2024**, *BMC Geriatrics* **24:828**, [DOI:10.1186/s12877-024-05424-0](https://doi.org/10.1186/s12877-024-05424-0); **Cuda D et al., January 2024**, *BMC Geriatrics* **24:16**, [DOI:10.1186/s12877-023-04642-2](https://doi.org/10.1186/s12877-023-04642-2). Respectively, primary evidence on *general* hearing-loss genetic testing, communication rehabilitation, and cochlear-implant quality of life—not DFNY1-specific cohorts. (sansovic2024spectrumofgenetic pages 1-2, marcotti2024effectivenessofthe pages 1-2, cuda2024improvingqualityof pages 1-2)

**Knowledge-base conclusion:** annotate the **paternal Y-linked complex structural rearrangement** and the observed hearing phenotype as the core DFNY1 evidence; retain all named genes as **unproven positional candidates**, and leave unverified ontology IDs, molecular pathways, epidemiological rates, and genotype-specific treatments **unassigned**. (wang2013geneticbasisof pages 1-2, wang2013geneticbasisof pages 2-5, wang2004ylinkedinheritanceof pages 4-5)

References

1. (wang2013geneticbasisof pages 1-2): Qiuju Wang, Yali Xue, Yujun Zhang, Quan Long, Fengtang Yang, Daniel J. Turner, Tomas Fitzgerald, Bee Ling Ng, Yali Zhao, Yuan Chen, Qingjie Liu, Weiyan Yang, Dongyi Han, Michael A. Quail, Harold Swerdlow, John Burton, Ciara Fahey, Zemin Ning, Matthew E. Hurles, Nigel P. Carter, Huanming Yang, and Chris Tyler-Smith. Genetic basis of y-linked hearing impairment. The American Journal of Human Genetics, 92:301-306, Feb 2013. URL: https://doi.org/10.1016/j.ajhg.2012.12.015, doi:10.1016/j.ajhg.2012.12.015. This article has 24 citations.

2. (wang2013geneticbasisof pages 2-5): Qiuju Wang, Yali Xue, Yujun Zhang, Quan Long, Fengtang Yang, Daniel J. Turner, Tomas Fitzgerald, Bee Ling Ng, Yali Zhao, Yuan Chen, Qingjie Liu, Weiyan Yang, Dongyi Han, Michael A. Quail, Harold Swerdlow, John Burton, Ciara Fahey, Zemin Ning, Matthew E. Hurles, Nigel P. Carter, Huanming Yang, and Chris Tyler-Smith. Genetic basis of y-linked hearing impairment. The American Journal of Human Genetics, 92:301-306, Feb 2013. URL: https://doi.org/10.1016/j.ajhg.2012.12.015, doi:10.1016/j.ajhg.2012.12.015. This article has 24 citations.

3. (wang2013geneticbasisof media b4dd5fa3): Qiuju Wang, Yali Xue, Yujun Zhang, Quan Long, Fengtang Yang, Daniel J. Turner, Tomas Fitzgerald, Bee Ling Ng, Yali Zhao, Yuan Chen, Qingjie Liu, Weiyan Yang, Dongyi Han, Michael A. Quail, Harold Swerdlow, John Burton, Ciara Fahey, Zemin Ning, Matthew E. Hurles, Nigel P. Carter, Huanming Yang, and Chris Tyler-Smith. Genetic basis of y-linked hearing impairment. The American Journal of Human Genetics, 92:301-306, Feb 2013. URL: https://doi.org/10.1016/j.ajhg.2012.12.015, doi:10.1016/j.ajhg.2012.12.015. This article has 24 citations.

4. (wang2004ylinkedinheritanceof pages 4-5): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

5. (zhang2023[geneticsofpediatric pages 1-3): Jiao Zhang, J. Guan, and Qiuju Wang. [genetics of pediatric hearing loss]. Lin chuang er bi yan hou tou jing wai ke za zhi = Journal of clinical otorhinolaryngology, head, and neck surgery, 37 3:181-185, Mar 2023. URL: https://doi.org/10.13201/j.issn.2096-7993.2023.03.005, doi:10.13201/j.issn.2096-7993.2023.03.005. This article has 9 citations.

6. (wang2004ylinkedinheritanceof pages 3-4): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

7. (wang2004ylinkedinheritanceof pages 1-1): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

8. (stazio2019tbl1yanew pages 6-8): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

9. (stazio2019tbl1yanew pages 1-2): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

10. (sansovic2024spectrumofgenetic pages 1-2): Ivona Sansović, Ana-Maria Meašić, Adriana Bobinec, Leona Morožin Pohovski, Ljubica Odak, Katarina Vulin, Bernarda Lozić, Mijana Kero, Sanda Huljev Frković, and Silvija Pušeljić. Spectrum of genetic variants in 306 patients with non-syndromic hearing loss from croatia. Croatian Medical Journal, 65:198-209, Jun 2024. URL: https://doi.org/10.3325/cmj.2024.65.198, doi:10.3325/cmj.2024.65.198. This article has 5 citations and is from a peer-reviewed journal.

11. (marcotti2024effectivenessofthe pages 1-2): Anthony Marcotti, Sebastián Rivera, Catherine Silva-Letelier, Javier Galaz-Mella, and Eduardo Fuentes-López. Effectiveness of the active communication education program in improving the general quality of life of older adults who use hearing aids: a randomized clinical trial. BMC Geriatrics, Oct 2024. URL: https://doi.org/10.1186/s12877-024-05424-0, doi:10.1186/s12877-024-05424-0. This article has 9 citations and is from a domain leading peer-reviewed journal.

12. (cuda2024improvingqualityof pages 1-2): D. Cuda, M. Manrique, Á. Ramos, M. Marx, R. Bovo, R. Khnifes, O. Hilly, J. Belmin, G. Stripeikyte, P. L. Graham, C. J. James, P. V. Greenham, and I. Mosnier. Improving quality of life in the elderly: hearing loss treatment with cochlear implants. BMC Geriatrics, Jan 2024. URL: https://doi.org/10.1186/s12877-023-04642-2, doi:10.1186/s12877-023-04642-2. This article has 58 citations and is from a domain leading peer-reviewed journal.

13. (zhuri2024investigationoftargeted pages 1-2): Drenushe Zhuri, Hazal Sezginer Guler, Sinem Yalcintepe, Selma Demir, Engin Atli, Emine Ikbal Atli, and Hakan Gurkan. Investigation of targeted genes and identification of novel variants with next generation sequencing method in hearing loss. The Journal of International Advanced Otology, 20:312-324, Aug 2024. URL: https://doi.org/10.5152/iao.2024.22919, doi:10.5152/iao.2024.22919. This article has 3 citations and is from a peer-reviewed journal.

14. (wang2004ylinkedinheritanceof pages 2-3): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

15. (rosa2024hearinglossgenetic pages 1-2): Maria Agustina De Rosa, Maria T. Bernardi, Soledad Kleppe, and Katherina Walz. Hearing loss: genetic testing, current advances and the situation in latin america. Genes, 15:178, Jan 2024. URL: https://doi.org/10.3390/genes15020178, doi:10.3390/genes15020178. This article has 17 citations.

16. (xue2009humanychromosome pages 1-2): Yali Xue, Qiuju Wang, Quan Long, Bee Ling Ng, Harold Swerdlow, John Burton, Carl Skuce, Ruth Taylor, Zahra Abdellah, Yali Zhao, Daniel G. MacArthur, Michael A. Quail, Nigel P. Carter, Huanming Yang, and Chris Tyler-Smith. Human y chromosome base-substitution mutation rate measured by direct sequencing in a deep-rooting pedigree. Current Biology, 19:1453-1457, Sep 2009. URL: https://doi.org/10.1016/j.cub.2009.07.032, doi:10.1016/j.cub.2009.07.032. This article has 337 citations and is from a highest quality peer-reviewed journal.

17. (wang2013geneticbasisof pages 5-6): Qiuju Wang, Yali Xue, Yujun Zhang, Quan Long, Fengtang Yang, Daniel J. Turner, Tomas Fitzgerald, Bee Ling Ng, Yali Zhao, Yuan Chen, Qingjie Liu, Weiyan Yang, Dongyi Han, Michael A. Quail, Harold Swerdlow, John Burton, Ciara Fahey, Zemin Ning, Matthew E. Hurles, Nigel P. Carter, Huanming Yang, and Chris Tyler-Smith. Genetic basis of y-linked hearing impairment. The American Journal of Human Genetics, 92:301-306, Feb 2013. URL: https://doi.org/10.1016/j.ajhg.2012.12.015, doi:10.1016/j.ajhg.2012.12.015. This article has 24 citations.

18. (wang2004ylinkedinheritanceof pages 1-2): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

19. (wang2004ylinkedinheritanceof pages 5-6): Q. Wang, C. Y. Lu, N. Li, S. Rao, Y. B. Shi, D. Han, X. Li, J. Cao, L. Yu, Q. Z. Li, M. Guan, W. Y. Yang, and Y. Shen. Y-linked inheritance of non-syndromic hearing impairment in a large chinese family. Journal of Medical Genetics, 41:e80-e80, Jun 2004. URL: https://doi.org/10.1136/jmg.2003.012799, doi:10.1136/jmg.2003.012799. This article has 91 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Hearing_Loss_Y-linked_1-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000024 The requested Figure 3 panels A and B from page 4 show the structure of unaffected versus affected DFNY1 Y chromosomes. Panel A dep](Hearing_Loss_Y-linked_1-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 0 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.13201/j.issn.2096-7993.2023.03.005` (7 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.