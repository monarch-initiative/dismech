---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:02:42.778906'
end_time: '2026-12-12T09:12:14.397836'
duration_seconds: 571.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Type A Insulin Resistance Syndrome
  mondo_id: MONDO:0012520
  category: Endocrine
  causal_genes: INSR
  omim_id: OMIM:610549
  synonyms: insulin resistant diabetes mellitus with acanthosis nigricans and hyperandrogenism
provider_config:
  trajectory_id: 4c92f0b3-e566-473c-b9aa-d5cdbb01a001
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 4c92f0b3-e566-473c-b9aa-d5cdbb01a001
trajectory_id: 4c92f0b3-e566-473c-b9aa-d5cdbb01a001
answer_status: successful
citation_count: 88
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 2
  relevance_assessed: 20
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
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
  path: Type_A_Insulin_Resistance_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Type_A_Insulin_Resistance_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000049 Figure 2 shows the patient''s clinical
    features. The photo on the right specifically illustrates the axillary acanthosis
    nigricans, '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Type A Insulin Resistance Syndrome
- **MONDO ID:** MONDO:0012520 (if available)
- **Causal gene(s):** INSR
- **OMIM:** OMIM:610549
- **Synonyms:** insulin resistant diabetes mellitus with acanthosis nigricans and hyperandrogenism
- **Category:** Endocrine

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Type A Insulin Resistance Syndrome** covering all of the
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

# Type A insulin resistance syndrome: disease-characteristics report

**Type A insulin resistance syndrome is an inherited disorder of the insulin receptor caused principally by germline variants in *INSR*, HGNC:6091 (insulin receptor).** It typically produces insulin resistance out of proportion to adiposity, compensatory hyperinsulinemia, and variable dysglycemia; hyperandrogenism often makes affected girls recognizable around puberty. This report concerns **MONDO:0012520 (Type A insulin resistance syndrome), OMIM 610549**, not antibody-mediated type B insulin resistance or the usually more severe, biallelic *INSR* disorders Donohue and Rabson–Mendenhall syndromes. The disease-level MONDO identifier was supplied in the question; the OMIM association and gene identifier are corroborated in the literature. (collinchavagnac2025insulinreceptorvariants pages 1-2, pliszka2025severeinsulinresistance pages 2-4)

**Evidence convention.** “Human” denotes clinical observations or genetic analyses; “model” denotes experimental systems; “inferred” identifies a plausible biological connection not demonstrated for every type A variant. Case-series proportions are *not* population prevalence. Publication dates and DOI links are provided below; a PMID is stated only when verified in the retrieved material. Findings from 2025 peer-reviewed work and a clearly labeled 2026 **preprint** update the 2023–2024 evidence but should not supersede its limitations. (takeuchi2020clinicalcharacteristicsof pages 1-5, collinchavagnac2025insulinreceptorvariants pages 1-2, brown2026comprehensiveassessmentof pages 6-8)

## 1. Disease information and identifiers

Type A disease is the comparatively less severe end of inherited *INSR* receptoropathy. Common descriptions include **type A insulin resistance**, **insulin-resistant diabetes mellitus with acanthosis nigricans and hyperandrogenism**, and *INSR*-related severe insulin resistance. ORPHA **2297** was explicitly assigned to type A disease in a 2024 French rare-disease study; OMIM **610549** was explicitly assigned in a 2025 genetics study. The clinical-trial registry also indexes the broader concept as MeSH supplementary concept **C562710, “Diabetes Mellitus, Insulin-Resistant, with Acanthosis Nigricans”**; this is not established here as an exact disease-specific code. No validated disease-specific ICD-10/ICD-11 code was recovered, so a generic diabetes or insulin-resistance code should not be asserted as equivalent. Relevant resource links are [OMIM 610549](https://omim.org/entry/610549), [Orphanet 2297](https://www.orpha.net/en/disease/detail/2297), and the supplied [MONDO identifier](https://monarchinitiative.org/disease/MONDO:0012520). (NCT00085982 chunk 1, collinchavagnac2025insulinreceptorvariants pages 1-2, donadille2024diagnosticandreferral pages 2-4)

The evidence below combines **aggregated disease-level publications**, anonymized multicenter registry records, and **published individual patients and families**. It is not a patient-specific electronic health record, and observations about one family must not automatically be generalized to all carriers. (takeuchi2020clinicalcharacteristicsof pages 1-5, koca2024typeainsulin pages 2-3, kamrath2023frequencyandcharacteristics pages 2-4, donadille2024diagnosticandreferral pages 2-4)

## 2. Etiology, risk, protection, and gene–environment interaction

**Cause.** Pathogenic or likely pathogenic *INSR* variants impair receptor expression or action. A single affected allele commonly causes the recognizable, usually autosomal-dominant type A phenotype; biallelic variants can yield a spectrum that includes phenotypes labeled type A but more often produce the severe Donohue/Rabson–Mendenhall presentations. The 2025 multicenter genetics study explicitly argues against treating all heterozygous loss-of-function variants as clinically silent: among referrals for insulin resistance, these variants were enriched relative to population data, with reported odds ratio **5.77**. That estimate concerns an ascertained clinical cohort, **not** penetrance or population prevalence. (takeuchi2020clinicalcharacteristicsof pages 5-9, collinchavagnac2025insulinreceptorvariants pages 1-2, collinchavagnac2025insulinreceptorvariants pages 2-3)

**Risk and modifiers.** Family history, adolescence/puberty, and female reproductive presentation affect *recognition* and expression; obesity can add common metabolic resistance to a receptor defect, notably in some heterozygous loss-of-function carriers. In the 2025 study, nearly all of its **11 heterozygous loss-of-function** referrals were overweight or obese. No specific environmental toxin, infectious agent, occupational exposure, validated modifier allele, or protective *INSR* allele was established for this syndrome. A normal-weight carrier can nevertheless be severely affected. Healthy diet, physical activity, and avoidance of excess weight are reasonable measures for metabolic health, **not proven primary prevention of a germline disorder**. Variant–puberty and variant–adiposity interaction is supported by clinical observations, but a quantified disease-specific gene–environment interaction is unavailable. (koca2024typeainsulin pages 1-2, collinchavagnac2025insulinreceptorvariants pages 1-2, collinchavagnac2025insulinreceptorvariants pages 6-7, brown2026comprehensiveassessmentof pages 20-26)

## 3. Phenotypes and effects on daily life

The best-characterized features are **laboratory** hyperinsulinemia and dysglycemia; **physical signs** of acanthosis nigricans and sometimes hirsutism; and, especially after puberty, **clinical/biochemical reproductive** manifestations including hyperandrogenism and menstrual or ovarian abnormalities. Manifestations are variable: one 2024 adolescent had severe acanthosis, whereas another had marked hyperandrogenism and insulin resistance **without** visible acanthosis. Fasting or postprandial hypoglycemia can coexist with, or precede, diabetes. An objectively confirmed frequency for most individual phenotypes in a representative, genetically confirmed type A population is unavailable. (takeuchi2020clinicalcharacteristicsof pages 1-5, song2024anewheterozygous pages 1-3, koca2024typeainsulin pages 1-2, song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 2-3)

The following table separates measured observations from uncertain generalization. The 2019/2020 Japanese survey identified **23 clinically classified type A cases: 19 genetically confirmed and four suspected**. Its diagnostic age averaged **17.6 ± 13.8 years**, illustrating that presentation is not restricted to adolescence. The survey reported fasting insulin **132.0 ± 112.4 μU/mL** at diagnosis for type A, while mean HbA1c was **8.0 ± 2.6%**. These are referral/survey results rather than population-normalized phenotype frequencies. (takeuchi2020clinicalcharacteristicsof pages 5-9, takeuchi2020clinicalcharacteristicsof pages 1-5)

| Phenotype (type) | Onset, course, frequency, or numerical evidence | Certainty caveat |
|---|---|---|
| Severe insulin resistance / hyperinsulinemia (laboratory abnormality) | Usually recognized in childhood, adolescence, or early adulthood; mean diagnostic age in the Japanese cohort was 17.6 years. Mean fasting insulin at diagnosis was 132.0 ± 112.4 μU/mL; 26/27 type A or type X cases with available data exceeded 30 μU/mL. DOI: [10.1111/jdi.13171](https://doi.org/10.1111/jdi.13171). (takeuchi2020clinicalcharacteristicsof pages 9-12, takeuchi2020clinicalcharacteristicsof pages 1-5) | The cohort comprised 23 clinically classified type A cases—19 molecularly confirmed and 4 suspected—so not every observation represents genetically proven disease. Insulin concentrations vary with fasting status, puberty, adiposity, and assay. |
| Dysglycemia / diabetes mellitus (laboratory abnormality and complication) | Hyperglycemia may emerge after years of compensatory hyperinsulinemia. In the Japanese cohort, mean HbA1c at diagnosis was 8.0 ± 2.6%; ages at diagnosis ranged from infancy to 66 years. DOI: [10.1111/jdi.13171](https://doi.org/10.1111/jdi.13171). (takeuchi2020clinicalcharacteristicsof pages 5-9, takeuchi2020clinicalcharacteristicsof pages 24-27) | Overt-diabetes frequency was not reported using a strictly molecularly confirmed type A denominator. Natural history is heterogeneous and depends partly on pancreatic β-cell compensation. |
| Metformin-responsive dysglycemia (treatment-associated laboratory change) | Koca case: fasting insulin fell from 357 to 83 mIU/mL, fasting glucose from 162 to 79 mg/dL, and HbA1c from 11.0% to 5.2% after three months of diet plus metformin 1,000 mg/day. DOI: [10.20945/2359-4292-2021-0305](https://doi.org/10.20945/2359-4292-2021-0305). (koca2024typeainsulin pages 2-3) | Single adolescent case with a likely pathogenic heterozygous variant. Postprandial insulin remained above 1,000 mIU/mL, indicating persistent biochemical insulin resistance despite glycemic improvement. |
| Metformin-responsive dysglycemia (treatment-associated laboratory change) | Song case: initial fasting insulin was 158.17 μIU/mL and HbA1c 9.5%. After poorly effective insulin was replaced with metformin 1,500 mg/day, HbA1c reached 5.8%, fasting glucose 4.8–6.1 mmol/L, and postprandial glucose 4.8–7.9 mmol/L. DOI: [10.2147/DMSO.S481745](https://doi.org/10.2147/DMSO.S481745). (song2024anewheterozygous pages 3-5) | Single case; p.Phe409del was classified as a VUS and lacked functional validation, leaving causality and treatment generalizability uncertain. |
| Acanthosis nigricans (clinical sign) | Often appears around puberty and may progress with hyperinsulinemia. It was severe in the Koca proband from age 11 and became milder after three months of therapy; it was absent in the Song proband despite severe biochemical insulin resistance. (koca2024typeainsulin pages 1-2, song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 2-3) | Variable and not obligatory; absence does not exclude INSR-related disease. No robust frequency is available from a large, exclusively molecularly confirmed type A cohort. |
| Hyperandrogenism, hirsutism, or virilization (clinical and laboratory manifestations) | Female presentation commonly becomes conspicuous around puberty. The Koca case had hypertrichosis and biochemical hyperandrogenemia; the Song case had acne, deepened voice, clitoral and labial enlargement, testosterone 4.13 ng/mL, and low SHBG. (koca2024typeainsulin pages 1-2, song2024anewheterozygous pages 3-5) | Expression is sex- and puberty-dependent. Referral bias likely contributes to female predominance: the Japanese cohort included 19 females and 4 males. (takeuchi2020clinicalcharacteristicsof pages 5-9) |
| Oligo-/amenorrhea and polycystic ovarian morphology (reproductive manifestation) | Ovarian manifestations are variable: the Song patient had absent menarche and bilaterally enlarged, multifollicular ovaries, whereas the Koca patient had absent menarche but no ultrasonographic polycystic ovaries. (song2024anewheterozygous pages 1-3, song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 2-3) | Pubertal stage complicates interpretation. Polycystic ovarian morphology is neither required nor specific, and syndrome-level frequencies are unavailable from the cited type A cohort. |
| Low birth weight / fetal-growth-restriction tendency (developmental manifestation) | The Japanese survey associated type A disease with low birth weight; reported examples included approximately 1,511–2,495 g. The Koca proband was born at 36 weeks weighing 2,600 g, or −1.5 SD. DOI: [10.1111/jdi.13171](https://doi.org/10.1111/jdi.13171). (takeuchi2020clinicalcharacteristicsof pages 24-27, koca2024typeainsulin pages 2-3) | Gestational age and variant severity differ among reports. Marked prenatal and postnatal growth failure favors biallelic Donohue or Rabson–Mendenhall syndrome rather than typical monoallelic type A disease. |
| Hypoglycemia (symptom and laboratory abnormality) | Fasting, nocturnal, or postprandial hyperinsulinemic hypoglycemia can occur and may precede diabetes; it can be the principal manifestation in affected males. (brown2026comprehensiveassessmentof pages 40-43, szablewski2024changesincells pages 9-10) | Frequency is not established in the 23-person Japanese type A cohort. Frequencies from later preprints or biallelic INSR disease should not be applied as established type A estimates. |
| Normal lipid profile and absent hepatic steatosis (negative or relative phenotype) | Normal fasting lipids were documented in both 2024 adolescent cases; the Koca patient also lacked hepatic steatosis. Primary insulin-receptor defects contrast with lipodystrophy by generally lacking severe hypertriglyceridemia and fatty liver. (koca2024typeainsulin pages 1-2, song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 3-4) | This is a relative diagnostic clue, not an invariant feature. Obesity, diabetes duration, diet, or coincident disease can alter lipids and liver fat. |
| Lean or non-obese habitus (physical manifestation) | The classic presentation is severe insulin resistance without generalized obesity or lipoatrophy. The Song patient had BMI 20.57 kg/m²; the Koca patient had BMI 22 kg/m² at the 86th percentile. (song2024anewheterozygous pages 1-3, koca2024typeainsulin pages 2-3) | Mild overweight does not exclude disease, especially around puberty. Obesity may modify expression of some heterozygous loss-of-function variants. |
| Variable expressivity within families (genetic and clinical characteristic) | Koca’s p.Arg1163_Ala1168del variant segregated to a more mildly affected mother; Song’s p.Phe409del was present in the diabetic father but absent from the mother. (koca2024typeainsulin pages 1-2, song2024anewheterozygous pages 3-5) | Segregation supports association but is not equivalent to functional proof. Penetrance and severity may be modified by age, sex, adiposity, puberty, and additional variants. |
| Female-predominant clinical ascertainment (population characteristic) | Japanese nationwide survey: 19/23 clinically classified type A patients were female and 4/23 male; 19 were genetically confirmed and 4 suspected. DOI: [10.1111/jdi.13171](https://doi.org/10.1111/jdi.13171). (takeuchi2020clinicalcharacteristicsof pages 5-9) | This is an ascertainment distribution, not a proven biological sex ratio. The 2023 DPV category of 40 “genetic SIRS or type A” cases must not be treated as 40 molecularly proven type A cases. (kamrath2023frequencyandcharacteristics pages 4-5) |


*Table: Compact phenotype summary grounded in the Japanese nationwide cohort and two 2024 family case reports. It distinguishes measured findings from ascertainment and variant-classification limitations.*

**Functional and quality-of-life implications.** Recurrent hypoglycemia can interfere with activities and medication choice; hyperandrogenism, hirsutism, acne, virilization, menstrual disruption and possible impaired fertility can affect well-being; diabetes adds the burden of glucose monitoring and complication prevention. These are clinically plausible consequences, **not quantified type A-specific EQ-5D, SF-36, PROMIS, disability, or behavioral-disorder outcomes** in the reviewed evidence. The 2024 Koca case includes a cropped clinical image of axillary acanthosis with hyperkeratosis, papillomatosis, and hyperpigmentation. No type A-specific psychiatric phenotype was established. (brown2026comprehensiveassessmentof pages 40-43, song2024anewheterozygous pages 1-3, koca2024typeainsulin pages 2-3, koca2024typeainsulin media 03b8a623)

**Ontology mapping caution:** acanthosis nigricans, hyperinsulinemia, diabetes, hypoglycemia, hyperandrogenism, hirsutism, and menstrual abnormalities are appropriate *candidate concepts* for HPO curation, but verified HP identifier–label pairs were not retrieved. No HP CURIE is assigned by guesswork.

## 4. Genetic and molecular information

*INSR* encodes a receptor synthesized as a precursor that dimerizes and is cleaved into α and β chains; the mature receptor contains **two ligand-binding α and two signaling β chains**. Insulin binding drives intracellular β-chain **trans-autophosphorylation**. The 2025 molecular study explicitly identifies HGNC:6091 (insulin receptor), MANE Select transcript **NM_000208.4**, and chromosome-19 reference **NC_000019.10**. Older case reports use earlier transcript versions, so clinical variant interpretation should record the transcript and genome build. (collinchavagnac2025insulinreceptorvariants pages 1-2, collinchavagnac2025insulinreceptorvariants pages 3-4)

**Illustrative variants, not a universal pathogenic-variant list:**

* **c.3486_3503del, p.Arg1163_Ala1168del:** an **18-bp, in-frame, heterozygous** kinase-region deletion in a 12-year-old girl and her more mildly affected mother. Koca and colleagues judged it **likely pathogenic** using ACMG evidence including PM1, PM2, PM4 and PP3; it was not detected in the gnomAD exome/genome datasets they examined. The effect on kinase activity remains a **prediction**, not direct functional proof. Their 2024 report is available at [DOI:10.20945/2359-4292-2021-0305](https://doi.org/10.20945/2359-4292-2021-0305). (koca2024typeainsulin pages 1-2, koca2024typeainsulin pages 2-3, koca2024typeainsulin pages 3-4)
* **c.3601C>G, p.Arg1201Gly:** a heterozygous kinase-domain variant in an affected adolescent and her diabetic father. Zhao and colleagues classified it **likely pathogenic** and reported absence from the population resources they checked; predicted structural disruption is **computational**. This is different from the independently reported p.Arg1201Trp variant. [Zhao et al., June 2022; DOI:10.1159/000525223](https://doi.org/10.1159/000525223). (zhao2022identificationofa pages 5-6, takeuchi2020clinicalcharacteristicsof pages 24-27)
* **c.1225_1227delTTC, p.Phe409del:** found in a 2024 adolescent and her affected father. Critically, the authors classified it as a **variant of uncertain significance (VUS)** and expressly did **not** functionally establish causality. Their text assigns codon 409 both to exon 19 and to the β chain, assertions that appear internally inconsistent with its much earlier coding position and warrant independent transcript reannotation before database import. Do **not** curate this variant as definitively pathogenic or its proposed kinase mechanism as established. [Song et al., published November 25, 2024; DOI:10.2147/DMSO.S481745](https://doi.org/10.2147/DMSO.S481745). (song2024anewheterozygous pages 3-5, song2024anewheterozygous pages 5-6)

The Japanese study also lists heterozygous p.Gly1146Arg, p.Gln205Ter, p.Arg1201Trp, p.Arg331Ter and other variants, plus a homozygous p.Arg252His case classified clinically as type A. Variant class encompasses missense, premature stop, splice disruption, in-frame deletion and larger copy-number alterations; **classification is variant-specific**. In 2025, **73 unrelated** referred patients comprised **19 biallelic DS/RMS**, **27 heterozygous pathogenic/likely pathogenic intracellular missense**, **11 heterozygous loss-of-function**, and **16 heterozygous VUS** carriers. This classification is not 73 confirmed type A cases. The authors warned that overcalling VUS can cause incorrect diagnosis and unnecessary cascade testing. (takeuchi2020clinicalcharacteristicsof pages 24-27, collinchavagnac2025insulinreceptorvariants pages 1-2, collinchavagnac2025insulinreceptorvariants pages 2-3)

**Inheritance and molecular uncertainty.** Dominant-negative interference by certain intracellular missense receptors is well supported, while loss of one functional allele and some extracellular loss-of-function variants can also contribute; a universal mechanism cannot be assigned solely from variant position. The September 2026 **unreviewed preprint** aggregating **505** monoallelic variant carriers reports normally expressed but autophosphorylation-deficient **p.Met1180Lys** in functional assays and suggests extracellular loss-of-function/haploinsufficiency is more consequential than once assumed. These are valuable newer observations but remain preliminary pending peer review and independent replication. No syndrome-specific epigenetic alteration, disease-defining modifier gene, recurrent aneuploidy or translocation, or somatic oncogenic mechanism was validated in the material reviewed. (collinchavagnac2025insulinreceptorvariants pages 1-2, brown2026comprehensiveassessmentof pages 6-8, brown2026comprehensiveassessmentof pages 16-20)

## 5. Environmental information

No toxin, radiation exposure, pollution source, occupation, or pathogen has been shown to **cause genetically defined type A syndrome**. Diet, inactivity, weight gain, puberty, and pregnancy may affect the magnitude or detection of dysglycemia, but they do not replace an *INSR* lesion as the cause. Primary receptoropathy can be distinguished from ordinary obesity-associated resistance and from lipodystrophy by integrating the degree of hyperinsulinemia with body-fat distribution, triglycerides, liver fat, family history and molecular findings. The 2024 Koca patient, for example, had normal fasting lipids and no ultrasound evidence of hepatic steatosis. Infectious-disease control, immunization against a causal pathogen, and occupational prophylaxis are **not applicable**. (koca2024typeainsulin pages 1-2, koca2024typeainsulin pages 3-4, donadille2024diagnosticandreferral pages 2-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain—demonstrated steps and inferences distinguished:**

1. A deleterious **germline *INSR* variant** **leads to** reduced quantity or altered structure/function of insulin receptor in some tissues; the particular molecular effect must be established **variant by variant**. (collinchavagnac2025insulinreceptorvariants pages 1-2, collinchavagnac2025insulinreceptorvariants pages 12-14)
2. Impaired ligand binding, precursor processing, receptor abundance, or β-chain autophosphorylation **leads to** attenuated receptor-proximal signaling. The existence of these mechanisms is established across *INSR* receptoropathies, but a particular mechanism is **inferred** for untested variants such as p.Phe409del. (collinchavagnac2025insulinreceptorvariants pages 1-2, pliszka2025severeinsulinresistance pages 2-4, song2024anewheterozygous pages 5-6)
3. Reduced receptor signaling **leads to** weaker IRS–PI3K–AKT-mediated metabolic action and downstream effects on glucose transport and hepatic glucose production; applying the exact molecular sequence to each patient or tissue is **inferred from general insulin physiology and models**, not demonstrated by routine clinical testing. A parallel receptor-to-RAS/MAPK growth-signaling branch is also potentially altered. (szablewski2024insulinresistancethe pages 4-6, skovsø2022betacellspecificinsr pages 1-2, coppola2021differentialeffectsof pages 2-6)
4. Reduced systemic insulin action **leads to** pancreatic β-cell compensation and marked insulin secretion, **resulting in** high circulating insulin; when compensation is insufficient, dysglycemia **results in** diabetes. In a branch, changing insulin secretion and nutrient handling **can result in** fasting or post-meal hypoglycemia. The clinical co-occurrence is documented; the precise cause of each hypoglycemic episode requires individual evaluation. (takeuchi2020clinicalcharacteristicsof pages 1-5, collinchavagnac2025insulinreceptorvariants pages 1-2, brown2026comprehensiveassessmentof pages 6-8)
5. Persistent hyperinsulinemia together with tissue-specific receptor/IGF signaling **may lead to** skin proliferation and acanthosis nigricans and **may lead to** ovarian androgen excess, hirsutism, menstrual abnormalities and sometimes polycystic ovarian morphology. **The intervening cell-specific signaling in type A patients is incompletely demonstrated**: these branches are mechanistic interpretations, not a proven claim that all ovarian tissues retain normal insulin sensitivity. (song2024anewheterozygous pages 1-3, song2024anewheterozygous pages 3-5, song2024anewheterozygous pages 5-6)
6. Long-standing abnormal glucose regulation **can lead to** diabetes-associated microvascular and other organ complications; precise lifetime risks and directly attributable tissue-damage mechanisms for *monoallelic type A disease* remain unquantified. (kamrath2023frequencyandcharacteristics pages 1-2, kamrath2023frequencyandcharacteristics pages 4-5)

**Cells and evidence boundaries.** Skeletal myocytes, hepatocytes, adipocytes, pancreatic β cells, epidermal keratinocytes and ovarian steroidogenic cells are biologically relevant; the first three are established insulin-action tissues, whereas the last two relate to characteristic clinical signs. A 2022 **mouse conditional-knockout study**, not a human type A transcriptomic survey, found that β-cell *Insr* loss increased glucose-stimulated insulin secretion and altered sex-dependent gene expression. This supports an additional, context-dependent β-cell branch, **not** a claim that β-cell deletion alone reproduces the whole syndrome. Receptor processing also differs by cell type: experimental *Furin* deletion blocked insulin-receptor processing in mouse β cells but was compensated in liver. **No validated type A-specific human single-cell atlas, spatial transcriptomic map, proteomic, metabolomic, lipidomic, or epigenomic diagnostic signature was found.** (skovsø2022betacellspecificinsr pages 10-14, skovsø2022betacellspecificinsr pages 16-17, skovsø2022betacellspecificinsr pages 1-2, coppola2021differentialeffectsof pages 2-6)

**Suggested concepts awaiting verified ontology mapping:** insulin-receptor signaling, protein tyrosine phosphorylation, glucose transport and insulin secretion for GO biological processes; plasma membrane for GO cellular component; and pancreatic β cell, hepatocyte, adipocyte, skeletal-muscle cell and ovarian steroidogenic cell for CL. No identifier–label pair for these GO/CL concepts was independently verified, so no CURIE is supplied.

## 7. Anatomical structures affected

The primary molecular defect is a **widely expressed cell-surface receptor**, rather than damage localized to one organ. Clinically important sites are **skeletal muscle and adipose tissue** for glucose uptake, **liver** for glucose production, **pancreatic islets** for compensation, **skin folds** for acanthosis, and **ovaries** in affected females; kidney and cardiovascular evaluation becomes relevant when diabetes or hypertension develops. The photographed Koca patient had axillary acanthosis, but this is not evidence of obligatory bilateral or symmetric involvement. The relevant subcellular location is principally the **plasma membrane** with intracellular signaling downstream; protein processing also involves intracellular biosynthetic compartments. No precise disease-specific UBERON, CL, or GO cellular-component identifiers were independently checked, so anatomical laterality and ontology CURIEs are left unassigned. (koca2024typeainsulin pages 2-3, szablewski2024insulinresistancethe pages 4-6, koca2024typeainsulin media 03b8a623, skovsø2022betacellspecificinsr pages 1-2, kamrath2023frequencyandcharacteristics pages 4-5)

## 8. Temporal development

The *genetic lesion* is present from conception, sometimes associated with lower birth weight, while recognizable metabolic or androgenic signs often develop **insidiously around puberty**. Others present in childhood, adulthood, or occasionally with early hypoglycemia. No validated, universally accepted stage system exists; a practical descriptive course is **compensated hyperinsulinemia → variable dysglycemia/hypoglycemia → possible diabetes and complications**, with different branches and rates for different people. The Japanese case series included diagnoses from **age 0 to 66 years**. Pregnancy requires particular glucose surveillance but does not define a fixed progression stage. Individual glycemia may improve substantially on treatment; no evidence establishes spontaneous genetic-disease remission. (takeuchi2020clinicalcharacteristicsof pages 5-9, brown2026comprehensiveassessmentof pages 40-43, collinchavagnac2025insulinreceptorvariants pages 1-2, koca2024typeainsulin pages 2-3)

## 9. Inheritance and population epidemiology

Type A syndrome is **usually autosomal dominant with variable expressivity**, including within a family; occasional clinically classified biallelic cases complicate a rigid boundary with the Donohue/Rabson–Mendenhall spectrum. The 2024 Koca girl and her more mildly affected mother carried the same likely pathogenic deletion. In the Japanese survey, **19/23 patients were female**, but this is a **clinical ascertainment ratio**, not a demonstrated population sex ratio: pubertal ovarian features make affected females easier to identify. **Penetrance, carrier frequency, anticipation, germline mosaicism rates, and variant-specific founder effects are not reliably quantified** for this disease; consanguinity is more pertinent to biallelic severe disease. (takeuchi2020clinicalcharacteristicsof pages 5-9, koca2024typeainsulin pages 1-2, collinchavagnac2025insulinreceptorvariants pages 1-2, koca2024typeainsulin pages 2-3)

A figure of **approximately 1 in 100,000** has been *proposed* for type A disease, but the 2025 genetics study notes that true prevalence is unknown owing to mild or missed cases; it is **not an incidence estimate**. In a separate 2023 multicountry diabetes registry, **67/636,777** diabetic patients had *any* severe insulin-resistance syndrome: **25 lipodystrophy** and **42 congenital insulin-signaling disorders**. Of the latter, **two** were recorded as Rabson–Mendenhall and **40** as **“genetic SIRS or type A”**; these 40 are *not* independently confirmed to be 40 molecularly proven type A cases. The combined registry group’s median age at diabetes diagnosis was **14.4 years** and its last-follow-up median HbA1c **6.9%**; neither value should be presented as type A-only. No disease-specific annual incidence, reliable geographical comparison, or ancestry-adjusted prevalence was identified. [Kamrath et al., 2023; DOI:10.1530/EC-22-0333](https://doi.org/10.1530/EC-22-0333). (collinchavagnac2025insulinreceptorvariants pages 1-2, kamrath2023frequencyandcharacteristics pages 1-2, kamrath2023frequencyandcharacteristics pages 4-5)

## 10. Diagnosis and differential diagnosis

**Clinical approach.** Consider the syndrome when a child, adolescent or young adult—especially one without marked obesity or lipoatrophy—has disproportionate fasting/post-load hyperinsulinemia, acanthosis, dysglycemia or hypoglycemia, ovarian hyperandrogenism, and/or a similarly affected relative. The Japanese investigators found fasting insulin **>30 μU/mL in 26/27 combined type A/type X cases** with available values and suggested this as a clue in lean patients, **not as a validated stand-alone type A criterion**. Measure fasting glucose, HbA1c, insulin and C-peptide, and consider an oral glucose-tolerance test with paired insulin/C-peptide measurements when clinically appropriate. Add lipids, liver tests, blood pressure and complication assessment; assess menstrual history/androgens in relevant patients. Imaging, particularly pelvic ultrasound or evaluation for hepatic steatosis, is **selective**, not a confirmatory receptor test. Routine biopsy, ECG, electrophysiology or broad neuroimaging does not diagnose type A disease. (takeuchi2020clinicalcharacteristicsof pages 9-12, takeuchi2020clinicalcharacteristicsof pages 1-5, song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 2-3, kamrath2023frequencyandcharacteristics pages 4-5)

**Genetic approach.** Sequence *INSR* using targeted sequencing or a validated severe-insulin-resistance/monogenic-diabetes panel, with coverage of coding exons and splice junctions and appropriate deletion/duplication analysis; WES is useful when the phenotype overlaps other monogenic disorders, as in Song’s case. WGS can investigate unresolved coding, structural or noncoding possibilities but is not established as necessary for every patient. Interpret variants using transcript-specific HGVS nomenclature, phenotype, family segregation, rarity, available functional evidence and ACMG/AMP standards; **a VUS does not confirm disease**. The 2025 reference-laboratory panel covered exons, adjacent intronic sequences and some copy-number changes but **not deep-intronic/promoter variants**, an important negative-test limitation. Chromosomal microarray can detect some larger deletions when relevant; routine karyotyping, FISH, mitochondrial sequencing and repeat-expansion testing are **not primary tests** for this single-gene presentation. No clinical RNA-seq, proteomic, metabolomic, epigenomic, or liquid-biopsy diagnostic assay was validated in the retrieved research. (song2024anewheterozygous pages 1-3, collinchavagnac2025insulinreceptorvariants pages 1-2, song2024anewheterozygous pages 3-5, collinchavagnac2025insulinreceptorvariants pages 2-3)

**Differential.** Type B resistance is **acquired, antibody-mediated** and often associated with autoimmunity; *INSR* germline sequencing and, where indicated, anti-receptor antibody assessment help distinguish it. Severe **biallelic** *INSR* disease more often presents in infancy with severe growth and syndromic abnormalities. Lipodystrophy features reduced adipose tissue, often with high triglycerides and fatty liver; ordinary obesity-associated type 2 diabetes, PCOS without monogenic receptoropathy, type 1 diabetes, other insulin-signaling disorders, Cushing syndrome and acromegaly warrant consideration. Genetic-confirmation-based **family cascade assessment** is more appropriate than population or newborn screening; no newborn type A screening program was documented. (takeuchi2020clinicalcharacteristicsof pages 9-12, takeuchi2020clinicalcharacteristicsof pages 1-5, collinchavagnac2025insulinreceptorvariants pages 1-2, kamrath2023frequencyandcharacteristics pages 2-4, donadille2024diagnosticandreferral pages 2-4)

## 11. Outcomes and prognosis

**Prognosis is highly variable.** Some carriers have long periods of compensatory hyperinsulinemia or manageable diabetes, whereas others develop troublesome hypoglycemia, diabetes, reproductive complications or hypertension. In the combined 2023 registry insulin-signaling group, follow-up median HbA1c was **6.9%** and **24/42 (57%)** received insulin; these are **not type A-specific survival or response statistics**. No robust type A-specific 5-/10-year survival, life expectancy, cause-specific mortality, standardized disability, quality-of-life score or validated genotype-based prognostic model was found. High infant mortality described for Donohue disease **must not** be transferred to typical monoallelic type A disease. Prognosis may depend on variant function, β-cell compensation, age, adiposity and treatment, but individual prediction is unvalidated. (collinchavagnac2025insulinreceptorvariants pages 1-2, kamrath2023frequencyandcharacteristics pages 1-2, kamrath2023frequencyandcharacteristics pages 4-5)

## 12. Treatment and present-day implementation

**Management is individualized, not curative.** First address diet, sustainable activity and any concurrent excess adiposity; monitor both **hyperglycemia and hypoglycemia**. Metformin and, where necessary, insulin are used for dysglycemia, while reproductive/dermatologic manifestations and ordinary diabetes complications receive appropriate specialist management. Treatment responses should be checked rather than inferred from genotype or from conventional type 2 diabetes. In a 2024 adolescent with likely pathogenic p.Arg1163_Ala1168del, **diet plus metformin 1,000 mg/day** was associated after three months with HbA1c falling **11.0% → 5.2%** and fasting insulin **357 → 83 mIU/mL**, although postprandial insulin remained **>1,000 mIU/mL**. In a second 2024 adolescent carrying **VUS** p.Phe409del, initial insulin produced poor control; after a switch to **metformin 1,500 mg/day**, HbA1c fell **9.5% → 5.8%**. Neither uncontrolled case establishes an expected response rate. (song2024anewheterozygous pages 3-5, koca2024typeainsulin pages 2-3, kamrath2023frequencyandcharacteristics pages 4-5)

**Other drugs and targeted treatment.** SGLT2 inhibitors are used or investigated for refractory dysglycemia; Zhao’s affected father with p.Arg1201Gly had HbA1c **10.0% → 6.2%** after three months on **metformin, dapagliflozin and preceding short-term insulin infusion**, making attribution to one treatment impossible. The Japanese type A survey recorded use of metformin **13/23**, insulin **8/23**, and SGLT2 inhibitors **4/23**; these are **prescribing frequencies**, not efficacy estimates. DPP-4 inhibitors, sulfonylureas and α-glucosidase inhibitors were also used in a few cases. Thiazolidinediones and GLP-1-based therapy have insufficient type A-specific efficacy evidence; treatment-induced hypoglycemia needs attention. (takeuchi2020clinicalcharacteristicsof pages 5-9, zhao2022identificationofa pages 5-6, semple2023genotypestratifiedtreatmentfor pages 4-5)

A **2023 systematic review** identified **10 non-controlled experimental studies, eight case series and 23 case reports**, rather than controlled trials. In its *INSR*-related subset, rhIGF-1 with or without IGFBP-3 was associated with better HbA1c in **17 treated individuals**, mixing monoallelic and biallelic disease; approximately **1.5–2 percentage points** of improvement was estimated in analyses, with reported hypoglycemia and soft-tissue-overgrowth events. This is low-certainty evidence, **not established type A standard therapy**. Metreleptin and thiazolidinedione effects in that review arose predominantly from **lipodystrophy cohorts**, not from evidence transferable to type A receptoropathy. No approved *INSR* gene editing, gene replacement, RNA therapy, cell therapy, immunotherapy, routine surgery or established variant-directed pharmacogenomic algorithm was identified for type A disease. Immunosuppression targets **type B autoantibody disease**, not a germline receptor variant. [Semple et al., October 2023; DOI:10.1038/s43856-023-00368-9](https://doi.org/10.1038/s43856-023-00368-9). (takeuchi2020clinicalcharacteristicsof pages 1-5, semple2023genotypestratifiedtreatmentfor pages 3-4, semple2023genotypestratifiedtreatmentfor pages 4-5, semple2023genotypestratifiedtreatmentfor pages 2-3)

**Clinical trials.** [NCT04018365](https://clinicaltrials.gov/study/NCT04018365), **EMPIRE-01**, and [NCT04221152](https://clinicaltrials.gov/study/NCT04221152), **EMPIRE-02**, are small, open-label empagliflozin studies (eight enrolled each) covering **multiple diagnoses**, including type A, type B and lipodystrophic diabetes; their records do not establish a type A-specific effect. [NCT00085982](https://clinicaltrials.gov/study/NCT00085982) studied open-label metreleptin in insulin-receptor defects with **11 actual enrollees**, again without assuming that all had monoallelic type A disease. Registry status and enrollment numbers should not be mistaken for demonstrated efficacy. The literature reviewed did not verify exact NCI Thesaurus clinical-intervention identifier–label pairs for these therapies; NCIT CURIEs are therefore intentionally omitted. (NCT00085982 chunk 1, NCT04221152 chunk 1, NCT04018365 chunk 1)

## 13. Prevention and counseling

**Primary prevention of a de novo or inherited *INSR* variant is unavailable.** In a family with an established pathogenic variant, offer genetic counseling, appropriate relative testing and reproductive options such as prenatal or preimplantation testing where clinically and ethically appropriate; do not use a VUS as if it were a proven pathogenic familial allele. **Secondary prevention** consists of recognizing disproportionate insulin resistance and testing affected or at-risk relatives, with longitudinal glucose and symptom review. **Tertiary prevention** consists of individualized glycemic care, attention to hypoglycemia, reproductive health, blood pressure, renal and standard diabetes-complication monitoring. No vaccine, causal antimicrobial prophylaxis, population screening program, or disease-specific preventive medication was identified. (collinchavagnac2025insulinreceptorvariants pages 1-2, song2024anewheterozygous pages 3-5, collinchavagnac2025insulinreceptorvariants pages 2-3, kamrath2023frequencyandcharacteristics pages 4-5)

## 14. Other species and natural disease

The conserved insulin-receptor pathway can be studied in nonhuman organisms, but the retrieved evidence did **not** establish a naturally occurring veterinary syndrome demonstrably equivalent to human *INSR* type A disease, a susceptible breed, or a breed-ontology identifier. No zoonotic or person-to-person transmission exists for the genetic syndrome. The mouse work below represents **engineered experimental models**, not proof of natural disease in wild or companion animals. Verified NCBI Taxon, breed and nonhuman gene-ID/label pairs were not retrieved; they are not supplied from memory. (izuo2023insulinresistanceinduces pages 1-2, hernandezarciga2025mutationinir pages 1-2, skovsø2022betacellspecificinsr pages 1-2)

## 15. Model organisms and research applications

**Whole-body mouse receptor model.** A mouse *Insr* **P1195L knock-in** has insulin resistance without persistent hyperglycemia; crossing it to an amyloid-precursor-protein Alzheimer model accelerated cognitive impairment and altered cholinergic physiology. This is useful for isolating effects of receptor-mediated resistance from sustained hyperglycemia, **but its Alzheimer outcome is not an established manifestation of human type A syndrome**. Background information on P1195L indicates that heterozygous mice survive with hyperinsulinemia, while homozygous animals may die early of diabetic ketoacidosis, illustrating dose-dependent severity. [Izuo et al., 2023; DOI:10.1111/acel.13994](https://doi.org/10.1111/acel.13994). (izuo2023insulinresistanceinduces pages 1-2, hernandezarciga2025mutationinir pages 1-2)

**Conditional mouse and cell models.** In 2022, *Ins1*-Cre **β-cell-specific *Insr* knockout/heterozygote** mice and RNA sequencing of purified β cells showed increased stimulated insulin release, especially in females, with sex-dependent electrical, mitochondrial and transcriptomic effects. Systemic resistance, older age or high-fat feeding could obscure improvement in glucose tolerance. These models illuminate β-cell physiology but **do not reproduce an inherited whole-body type A variant or its ovarian and skin features**. Receptor rescue experiments in whole-body knockout mice likewise demonstrate essential tissue contributions but model an extreme defect. Patient-derived or engineered receptor-cell assays can test expression, ligand response and autophosphorylation for individual variants; the reported 2026 p.Met1180Lys result remains **preprint evidence**. [Skovsø et al., February 2022; DOI:10.1038/s41467-022-28039-8](https://doi.org/10.1038/s41467-022-28039-8); [Okamoto et al., July 2004; DOI:10.1172/JCI200421645](https://doi.org/10.1172/JCI200421645). (brown2026comprehensiveassessmentof pages 6-8, skovsø2022betacellspecificinsr pages 1-2, okamoto2004transgenicrescueof pages 1-2)

### Selected exact abstract quotations and provenance

* **Human nationwide survey, published December 2019:** “Fasting serum insulin levels at diagnosis (means±SD) were **132.0±112.4** … μU/ml for type A IRS,” and the authors distinguish gene abnormalities from receptor autoantibodies. [DOI:10.1111/jdi.13171](https://doi.org/10.1111/jdi.13171). (takeuchi2020clinicalcharacteristicsof pages 1-5)
* **Human 2024 family report:** “The same mutation was associated with **variable phenotypical severity in two subjects within the same family**.” [DOI:10.20945/2359-4292-2021-0305](https://doi.org/10.20945/2359-4292-2021-0305). (koca2024typeainsulin pages 1-2)
* **Human 2024 case report:** “She was **tentatively diagnosed** as type A insulin resistance syndrome”—important because p.Phe409del was subsequently described as a **VUS** in the report. [DOI:10.2147/DMSO.S481745](https://doi.org/10.2147/DMSO.S481745). (song2024anewheterozygous pages 1-3, song2024anewheterozygous pages 3-5)
* **Human 2025 multicenter genetics study:** “Heterozygous *INSR* LoF variants **may increase IR susceptibility**.” [DOI:10.1016/j.gim.2025.101404](https://doi.org/10.1016/j.gim.2025.101404). (collinchavagnac2025insulinreceptorvariants pages 1-2)
* **Mouse 2022 functional study:** “RNA-seq of purified recombined β-cells reveals transcriptomic consequences of *Insr* loss, which **differ between female and male mice**.” [DOI:10.1038/s41467-022-28039-8](https://doi.org/10.1038/s41467-022-28039-8). (skovsø2022betacellspecificinsr pages 1-2)

**Knowledge-base curation limits.** Directly verified disease/gene ontology CURIEs are **MONDO:0012520 (Type A insulin resistance syndrome)**, supplied as the target identifier, and **HGNC:6091 (insulin receptor)**, explicitly observed in the 2025 molecular paper. ORPHA 2297 and OMIM 610549 are corroborated cross-resource identifiers but are not reformatted as one of the requested ontology CURIE families. Although many phenotype, process, cell, anatomy, chemical and intervention *concepts* are described above, verified **HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon identifier–label pairs were unavailable** in the retrieved evidence; inventing numeric mappings would create false database annotations. Likewise, unverified PMIDs are deliberately not fabricated. (collinchavagnac2025insulinreceptorvariants pages 1-2, pliszka2025severeinsulinresistance pages 2-4, donadille2024diagnosticandreferral pages 2-4)

References

1. (collinchavagnac2025insulinreceptorvariants pages 1-2): Delphine Collin-Chavagnac, Cécile Saint-Martin, Lotfi Bedidi, Louis Lebreton, Vahid Aslanzadeh, Corinne Vigouroux, Christine Bellanné-Chantelot, Robert K. Semple, Olivier Lascols, and Isabelle Jéru. Insulin receptor variants: extending the traditional mendelian spectrum. Genetics in Medicine, 27:101404, Jun 2025. URL: https://doi.org/10.1016/j.gim.2025.101404, doi:10.1016/j.gim.2025.101404. This article has 14 citations and is from a highest quality peer-reviewed journal.

2. (pliszka2025severeinsulinresistance pages 2-4): Monika Pliszka and Leszek Szablewski. Severe insulin resistance syndromes: clinical spectrum and management. International Journal of Molecular Sciences, 26:5669, Jun 2025. URL: https://doi.org/10.3390/ijms26125669, doi:10.3390/ijms26125669. This article has 28 citations.

3. (takeuchi2020clinicalcharacteristicsof pages 1-5): Takehito Takeuchi, Yasushi Ishigaki, Yushi Hirota, Yutaka Hasegawa, Tohru Yorifuji, Hiroko Kadowaki, Takashi Akamizu, Wataru Ogawa, and Hideki Katagiri. Clinical characteristics of insulin resistance syndromes: a nationwide survey in japan. Journal of Diabetes Investigation, 11:603-616, Dec 2019. URL: https://doi.org/10.1111/jdi.13171, doi:10.1111/jdi.13171. This article has 45 citations and is from a peer-reviewed journal.

4. (brown2026comprehensiveassessmentof pages 6-8): Rebecca Brown, Jingxiang Xu, Jian'an Luan, Bruno Donadille, Vahid Aslanzadeh, Christine Bellané-Chantelot, Valeria Grasso, Delphine Collin-Chavagnac, Mafalda Mucciolo, Ingrid Allix, Anne Bachelot, Sabine Baron, Danila Benevento, Laurence Blanco, Muriel Bourgeon, Sophie Christin-Maître, Elaine Cochran, Régis Coutant, Lea Dheghani, Annalisa Deodati, Charlotte Djakouré, Danièle Dubois-Laforgue, Lise Duranteau, Claire-Lise Gay, Siri Atma Greeley, Tülay Guran, Balamurugan Kandasamy, Marie Laloi-Michelin, Pascale Mahot, Dominique Maiter, Viswanathan Mohan, Rinki Murphy, Estelle Nobécourt, Novella Rapini, Sylvie Salenave, Pratik Shah, Megan Startzell, Igor Tauveron, Daniel Terral, A Kemal Topaloglu, Praveen V.P., Marie-Christine Vantyghem, Vankatesan Radha, Martin Wabitsch, Peter Winocour, Hannele Yki-Järvinen, Jacques Young, Rachel Williams, Kashyap Patel, Loredana Marcovecchio, Louis Lebreton, Camille Vatier, Nicholas Wareham, Anna Stears, Elise Bismuth, David Savage, Isabelle Jéru, Stephen O'Rahilly, Kevin Colclough, Gemma Brierley, Fabrizio Barbetti, Corinne Vigouroux, and Robert Semple. Comprehensive assessment of the genotype-phenotype spectrum and treatment for monoallelic insulin receptoropathy in a cohort of 505 people. Research Square, Sep 2026. URL: https://doi.org/10.21203/rs.3.rs-10884175/v1, doi:10.21203/rs.3.rs-10884175/v1. This article has 0 citations.

5. (NCT00085982 chunk 1):  Effect of Metreleptin Therapy in the Treatment of Severe Insulin Resistance. National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK). 2003. ClinicalTrials.gov Identifier: NCT00085982

6. (donadille2024diagnosticandreferral pages 2-4): Bruno Donadille, Sonja Janmaat, Héléna Mosbah, Inès Belalem, Sophie Lamothe, Mariana Nedelcu, Anne-Sophie Jannot, Sophie Christin-Maitre, Bruno Fève, Camille Vatier, and Corinne Vigouroux. Diagnostic and referral pathways in patients with rare lipodystrophy and insulin-resistance syndromes: key milestones assessed from a national reference center. Orphanet Journal of Rare Diseases, 19:1-10, Apr 2024. URL: https://doi.org/10.1186/s13023-024-03173-2, doi:10.1186/s13023-024-03173-2. This article has 11 citations and is from a peer-reviewed journal.

7. (koca2024typeainsulin pages 2-3): Serkan Bilge Koca, Melike Ataseven Kulali, Başak Güğüş, and Hüseyin Demirbilek. Type a insulin resistance syndrome due to a novel heterozygous c.3486_3503del (p. arg1163_ala1168del) insr gene mutation in an adolescent girl and her mother. Archives of Endocrinology and Metabolism, Jan 2024. URL: https://doi.org/10.20945/2359-4292-2021-0305, doi:10.20945/2359-4292-2021-0305. This article has 9 citations.

8. (kamrath2023frequencyandcharacteristics pages 2-4): Clemens Kamrath, Alexander Eckert, Birgit Rami-Merhar, Sebastian Kummer, Martin Wabitsch, Katharina Laubner, Florian Kopp, Silvia Müther, Steffen Mühldorfer, Reinhard W Holl, and Justus Liebig University Giessen. Frequency and characteristics of diabetes in lipodystrophies and insulin receptoropathies compared with type 1 and type 2: results from the multicenter dpv registry. Endocrine Connections, Jan 2023. URL: https://doi.org/10.1530/ec-22-0333, doi:10.1530/ec-22-0333. This article has 1 citations and is from a peer-reviewed journal.

9. (takeuchi2020clinicalcharacteristicsof pages 5-9): Takehito Takeuchi, Yasushi Ishigaki, Yushi Hirota, Yutaka Hasegawa, Tohru Yorifuji, Hiroko Kadowaki, Takashi Akamizu, Wataru Ogawa, and Hideki Katagiri. Clinical characteristics of insulin resistance syndromes: a nationwide survey in japan. Journal of Diabetes Investigation, 11:603-616, Dec 2019. URL: https://doi.org/10.1111/jdi.13171, doi:10.1111/jdi.13171. This article has 45 citations and is from a peer-reviewed journal.

10. (collinchavagnac2025insulinreceptorvariants pages 2-3): Delphine Collin-Chavagnac, Cécile Saint-Martin, Lotfi Bedidi, Louis Lebreton, Vahid Aslanzadeh, Corinne Vigouroux, Christine Bellanné-Chantelot, Robert K. Semple, Olivier Lascols, and Isabelle Jéru. Insulin receptor variants: extending the traditional mendelian spectrum. Genetics in Medicine, 27:101404, Jun 2025. URL: https://doi.org/10.1016/j.gim.2025.101404, doi:10.1016/j.gim.2025.101404. This article has 14 citations and is from a highest quality peer-reviewed journal.

11. (koca2024typeainsulin pages 1-2): Serkan Bilge Koca, Melike Ataseven Kulali, Başak Güğüş, and Hüseyin Demirbilek. Type a insulin resistance syndrome due to a novel heterozygous c.3486_3503del (p. arg1163_ala1168del) insr gene mutation in an adolescent girl and her mother. Archives of Endocrinology and Metabolism, Jan 2024. URL: https://doi.org/10.20945/2359-4292-2021-0305, doi:10.20945/2359-4292-2021-0305. This article has 9 citations.

12. (collinchavagnac2025insulinreceptorvariants pages 6-7): Delphine Collin-Chavagnac, Cécile Saint-Martin, Lotfi Bedidi, Louis Lebreton, Vahid Aslanzadeh, Corinne Vigouroux, Christine Bellanné-Chantelot, Robert K. Semple, Olivier Lascols, and Isabelle Jéru. Insulin receptor variants: extending the traditional mendelian spectrum. Genetics in Medicine, 27:101404, Jun 2025. URL: https://doi.org/10.1016/j.gim.2025.101404, doi:10.1016/j.gim.2025.101404. This article has 14 citations and is from a highest quality peer-reviewed journal.

13. (brown2026comprehensiveassessmentof pages 20-26): Rebecca Brown, Jingxiang Xu, Jian'an Luan, Bruno Donadille, Vahid Aslanzadeh, Christine Bellané-Chantelot, Valeria Grasso, Delphine Collin-Chavagnac, Mafalda Mucciolo, Ingrid Allix, Anne Bachelot, Sabine Baron, Danila Benevento, Laurence Blanco, Muriel Bourgeon, Sophie Christin-Maître, Elaine Cochran, Régis Coutant, Lea Dheghani, Annalisa Deodati, Charlotte Djakouré, Danièle Dubois-Laforgue, Lise Duranteau, Claire-Lise Gay, Siri Atma Greeley, Tülay Guran, Balamurugan Kandasamy, Marie Laloi-Michelin, Pascale Mahot, Dominique Maiter, Viswanathan Mohan, Rinki Murphy, Estelle Nobécourt, Novella Rapini, Sylvie Salenave, Pratik Shah, Megan Startzell, Igor Tauveron, Daniel Terral, A Kemal Topaloglu, Praveen V.P., Marie-Christine Vantyghem, Vankatesan Radha, Martin Wabitsch, Peter Winocour, Hannele Yki-Järvinen, Jacques Young, Rachel Williams, Kashyap Patel, Loredana Marcovecchio, Louis Lebreton, Camille Vatier, Nicholas Wareham, Anna Stears, Elise Bismuth, David Savage, Isabelle Jéru, Stephen O'Rahilly, Kevin Colclough, Gemma Brierley, Fabrizio Barbetti, Corinne Vigouroux, and Robert Semple. Comprehensive assessment of the genotype-phenotype spectrum and treatment for monoallelic insulin receptoropathy in a cohort of 505 people. Research Square, Sep 2026. URL: https://doi.org/10.21203/rs.3.rs-10884175/v1, doi:10.21203/rs.3.rs-10884175/v1. This article has 0 citations.

14. (song2024anewheterozygous pages 1-3): Yuqing Song, Wenjie Lei, Qianqian Huang, Jiehan Zhang, Qiao Zhang, Lulu Chen, Huiqing Li, Li Liu, Tianshu Zeng, and Xiang Hu. A new heterozygous variant of c.1225_1227delttc (p.phe409del) in insulin receptor gene associated with severe insulin resistance and hyperandrogenemia in an adolescent female with type a severe insulin resistance syndrome. Diabetes, Metabolic Syndrome and Obesity, 17:4389-4396, Nov 2024. URL: https://doi.org/10.2147/dmso.s481745, doi:10.2147/dmso.s481745. This article has 4 citations and is from a peer-reviewed journal.

15. (song2024anewheterozygous pages 3-5): Yuqing Song, Wenjie Lei, Qianqian Huang, Jiehan Zhang, Qiao Zhang, Lulu Chen, Huiqing Li, Li Liu, Tianshu Zeng, and Xiang Hu. A new heterozygous variant of c.1225_1227delttc (p.phe409del) in insulin receptor gene associated with severe insulin resistance and hyperandrogenemia in an adolescent female with type a severe insulin resistance syndrome. Diabetes, Metabolic Syndrome and Obesity, 17:4389-4396, Nov 2024. URL: https://doi.org/10.2147/dmso.s481745, doi:10.2147/dmso.s481745. This article has 4 citations and is from a peer-reviewed journal.

16. (takeuchi2020clinicalcharacteristicsof pages 9-12): Takehito Takeuchi, Yasushi Ishigaki, Yushi Hirota, Yutaka Hasegawa, Tohru Yorifuji, Hiroko Kadowaki, Takashi Akamizu, Wataru Ogawa, and Hideki Katagiri. Clinical characteristics of insulin resistance syndromes: a nationwide survey in japan. Journal of Diabetes Investigation, 11:603-616, Dec 2019. URL: https://doi.org/10.1111/jdi.13171, doi:10.1111/jdi.13171. This article has 45 citations and is from a peer-reviewed journal.

17. (takeuchi2020clinicalcharacteristicsof pages 24-27): Takehito Takeuchi, Yasushi Ishigaki, Yushi Hirota, Yutaka Hasegawa, Tohru Yorifuji, Hiroko Kadowaki, Takashi Akamizu, Wataru Ogawa, and Hideki Katagiri. Clinical characteristics of insulin resistance syndromes: a nationwide survey in japan. Journal of Diabetes Investigation, 11:603-616, Dec 2019. URL: https://doi.org/10.1111/jdi.13171, doi:10.1111/jdi.13171. This article has 45 citations and is from a peer-reviewed journal.

18. (brown2026comprehensiveassessmentof pages 40-43): Rebecca Brown, Jingxiang Xu, Jian'an Luan, Bruno Donadille, Vahid Aslanzadeh, Christine Bellané-Chantelot, Valeria Grasso, Delphine Collin-Chavagnac, Mafalda Mucciolo, Ingrid Allix, Anne Bachelot, Sabine Baron, Danila Benevento, Laurence Blanco, Muriel Bourgeon, Sophie Christin-Maître, Elaine Cochran, Régis Coutant, Lea Dheghani, Annalisa Deodati, Charlotte Djakouré, Danièle Dubois-Laforgue, Lise Duranteau, Claire-Lise Gay, Siri Atma Greeley, Tülay Guran, Balamurugan Kandasamy, Marie Laloi-Michelin, Pascale Mahot, Dominique Maiter, Viswanathan Mohan, Rinki Murphy, Estelle Nobécourt, Novella Rapini, Sylvie Salenave, Pratik Shah, Megan Startzell, Igor Tauveron, Daniel Terral, A Kemal Topaloglu, Praveen V.P., Marie-Christine Vantyghem, Vankatesan Radha, Martin Wabitsch, Peter Winocour, Hannele Yki-Järvinen, Jacques Young, Rachel Williams, Kashyap Patel, Loredana Marcovecchio, Louis Lebreton, Camille Vatier, Nicholas Wareham, Anna Stears, Elise Bismuth, David Savage, Isabelle Jéru, Stephen O'Rahilly, Kevin Colclough, Gemma Brierley, Fabrizio Barbetti, Corinne Vigouroux, and Robert Semple. Comprehensive assessment of the genotype-phenotype spectrum and treatment for monoallelic insulin receptoropathy in a cohort of 505 people. Research Square, Sep 2026. URL: https://doi.org/10.21203/rs.3.rs-10884175/v1, doi:10.21203/rs.3.rs-10884175/v1. This article has 0 citations.

19. (szablewski2024changesincells pages 9-10): Leszek Szablewski. Changes in cells associated with insulin resistance. International Journal of Molecular Sciences, 25:2397, Feb 2024. URL: https://doi.org/10.3390/ijms25042397, doi:10.3390/ijms25042397. This article has 101 citations.

20. (koca2024typeainsulin pages 3-4): Serkan Bilge Koca, Melike Ataseven Kulali, Başak Güğüş, and Hüseyin Demirbilek. Type a insulin resistance syndrome due to a novel heterozygous c.3486_3503del (p. arg1163_ala1168del) insr gene mutation in an adolescent girl and her mother. Archives of Endocrinology and Metabolism, Jan 2024. URL: https://doi.org/10.20945/2359-4292-2021-0305, doi:10.20945/2359-4292-2021-0305. This article has 9 citations.

21. (kamrath2023frequencyandcharacteristics pages 4-5): Clemens Kamrath, Alexander Eckert, Birgit Rami-Merhar, Sebastian Kummer, Martin Wabitsch, Katharina Laubner, Florian Kopp, Silvia Müther, Steffen Mühldorfer, Reinhard W Holl, and Justus Liebig University Giessen. Frequency and characteristics of diabetes in lipodystrophies and insulin receptoropathies compared with type 1 and type 2: results from the multicenter dpv registry. Endocrine Connections, Jan 2023. URL: https://doi.org/10.1530/ec-22-0333, doi:10.1530/ec-22-0333. This article has 1 citations and is from a peer-reviewed journal.

22. (koca2024typeainsulin media 03b8a623): Serkan Bilge Koca, Melike Ataseven Kulali, Başak Güğüş, and Hüseyin Demirbilek. Type a insulin resistance syndrome due to a novel heterozygous c.3486_3503del (p. arg1163_ala1168del) insr gene mutation in an adolescent girl and her mother. Archives of Endocrinology and Metabolism, Jan 2024. URL: https://doi.org/10.20945/2359-4292-2021-0305, doi:10.20945/2359-4292-2021-0305. This article has 9 citations.

23. (collinchavagnac2025insulinreceptorvariants pages 3-4): Delphine Collin-Chavagnac, Cécile Saint-Martin, Lotfi Bedidi, Louis Lebreton, Vahid Aslanzadeh, Corinne Vigouroux, Christine Bellanné-Chantelot, Robert K. Semple, Olivier Lascols, and Isabelle Jéru. Insulin receptor variants: extending the traditional mendelian spectrum. Genetics in Medicine, 27:101404, Jun 2025. URL: https://doi.org/10.1016/j.gim.2025.101404, doi:10.1016/j.gim.2025.101404. This article has 14 citations and is from a highest quality peer-reviewed journal.

24. (zhao2022identificationofa pages 5-6): Liling Zhao, Hongmei Dai, Qin Zhang, Wenmu Hu, and Ping Jin. Identification of a novel mutation in patients with type a insulin resistance syndrome. Human Heredity, 87:60-68, Jun 2022. URL: https://doi.org/10.1159/000525223, doi:10.1159/000525223. This article has 5 citations and is from a peer-reviewed journal.

25. (song2024anewheterozygous pages 5-6): Yuqing Song, Wenjie Lei, Qianqian Huang, Jiehan Zhang, Qiao Zhang, Lulu Chen, Huiqing Li, Li Liu, Tianshu Zeng, and Xiang Hu. A new heterozygous variant of c.1225_1227delttc (p.phe409del) in insulin receptor gene associated with severe insulin resistance and hyperandrogenemia in an adolescent female with type a severe insulin resistance syndrome. Diabetes, Metabolic Syndrome and Obesity, 17:4389-4396, Nov 2024. URL: https://doi.org/10.2147/dmso.s481745, doi:10.2147/dmso.s481745. This article has 4 citations and is from a peer-reviewed journal.

26. (brown2026comprehensiveassessmentof pages 16-20): Rebecca Brown, Jingxiang Xu, Jian'an Luan, Bruno Donadille, Vahid Aslanzadeh, Christine Bellané-Chantelot, Valeria Grasso, Delphine Collin-Chavagnac, Mafalda Mucciolo, Ingrid Allix, Anne Bachelot, Sabine Baron, Danila Benevento, Laurence Blanco, Muriel Bourgeon, Sophie Christin-Maître, Elaine Cochran, Régis Coutant, Lea Dheghani, Annalisa Deodati, Charlotte Djakouré, Danièle Dubois-Laforgue, Lise Duranteau, Claire-Lise Gay, Siri Atma Greeley, Tülay Guran, Balamurugan Kandasamy, Marie Laloi-Michelin, Pascale Mahot, Dominique Maiter, Viswanathan Mohan, Rinki Murphy, Estelle Nobécourt, Novella Rapini, Sylvie Salenave, Pratik Shah, Megan Startzell, Igor Tauveron, Daniel Terral, A Kemal Topaloglu, Praveen V.P., Marie-Christine Vantyghem, Vankatesan Radha, Martin Wabitsch, Peter Winocour, Hannele Yki-Järvinen, Jacques Young, Rachel Williams, Kashyap Patel, Loredana Marcovecchio, Louis Lebreton, Camille Vatier, Nicholas Wareham, Anna Stears, Elise Bismuth, David Savage, Isabelle Jéru, Stephen O'Rahilly, Kevin Colclough, Gemma Brierley, Fabrizio Barbetti, Corinne Vigouroux, and Robert Semple. Comprehensive assessment of the genotype-phenotype spectrum and treatment for monoallelic insulin receptoropathy in a cohort of 505 people. Research Square, Sep 2026. URL: https://doi.org/10.21203/rs.3.rs-10884175/v1, doi:10.21203/rs.3.rs-10884175/v1. This article has 0 citations.

27. (collinchavagnac2025insulinreceptorvariants pages 12-14): Delphine Collin-Chavagnac, Cécile Saint-Martin, Lotfi Bedidi, Louis Lebreton, Vahid Aslanzadeh, Corinne Vigouroux, Christine Bellanné-Chantelot, Robert K. Semple, Olivier Lascols, and Isabelle Jéru. Insulin receptor variants: extending the traditional mendelian spectrum. Genetics in Medicine, 27:101404, Jun 2025. URL: https://doi.org/10.1016/j.gim.2025.101404, doi:10.1016/j.gim.2025.101404. This article has 14 citations and is from a highest quality peer-reviewed journal.

28. (szablewski2024insulinresistancethe pages 4-6): Leszek Szablewski. Insulin resistance: the increased risk of cancers. Current Oncology, 31:998-1027, Feb 2024. URL: https://doi.org/10.3390/curroncol31020075, doi:10.3390/curroncol31020075. This article has 165 citations.

29. (skovsø2022betacellspecificinsr pages 1-2): Søs Skovsø, Evgeniy Panzhinskiy, Jelena Kolic, Haoning Howard Cen, Derek A. Dionne, Xiao-Qing Dai, Rohit B. Sharma, Lynda Elghazi, Cara E. Ellis, Katharine Faulkner, Stephanie A. M. Marcil, Peter Overby, Nilou Noursadeghi, Daria Hutchinson, Xiaoke Hu, Hong Li, Honey Modi, Jennifer S. Wildi, J. Diego Botezelli, Hye Lim Noh, Sujin Suk, Brian Gablaski, Austin Bautista, Ryekjang Kim, Corentin Cras-Méneur, Stephane Flibotte, Sunita Sinha, Dan S. Luciani, Corey Nislow, Elizabeth J. Rideout, Eric N. Cytrynbaum, Jason K. Kim, Ernesto Bernal-Mizrachi, Laura C. Alonso, Patrick E. MacDonald, and James D. Johnson. Beta-cell specific insr deletion promotes insulin hypersecretion and improves glucose tolerance prior to global insulin resistance. Nature Communications, Feb 2022. URL: https://doi.org/10.1038/s41467-022-28039-8, doi:10.1038/s41467-022-28039-8. This article has 59 citations and is from a highest quality peer-reviewed journal.

30. (coppola2021differentialeffectsof pages 2-6): Ilaria Coppola, Bas Brouwers, Sandra Meulemans, Bruno Ramos-Molina, and John W. M. Creemers. Differential effects of furin deficiency on insulin receptor processing and glucose control in liver and pancreatic β cells of mice. International Journal of Molecular Sciences, 22:6344, Jun 2021. URL: https://doi.org/10.3390/ijms22126344, doi:10.3390/ijms22126344. This article has 16 citations.

31. (kamrath2023frequencyandcharacteristics pages 1-2): Clemens Kamrath, Alexander Eckert, Birgit Rami-Merhar, Sebastian Kummer, Martin Wabitsch, Katharina Laubner, Florian Kopp, Silvia Müther, Steffen Mühldorfer, Reinhard W Holl, and Justus Liebig University Giessen. Frequency and characteristics of diabetes in lipodystrophies and insulin receptoropathies compared with type 1 and type 2: results from the multicenter dpv registry. Endocrine Connections, Jan 2023. URL: https://doi.org/10.1530/ec-22-0333, doi:10.1530/ec-22-0333. This article has 1 citations and is from a peer-reviewed journal.

32. (skovsø2022betacellspecificinsr pages 10-14): Søs Skovsø, Evgeniy Panzhinskiy, Jelena Kolic, Haoning Howard Cen, Derek A. Dionne, Xiao-Qing Dai, Rohit B. Sharma, Lynda Elghazi, Cara E. Ellis, Katharine Faulkner, Stephanie A. M. Marcil, Peter Overby, Nilou Noursadeghi, Daria Hutchinson, Xiaoke Hu, Hong Li, Honey Modi, Jennifer S. Wildi, J. Diego Botezelli, Hye Lim Noh, Sujin Suk, Brian Gablaski, Austin Bautista, Ryekjang Kim, Corentin Cras-Méneur, Stephane Flibotte, Sunita Sinha, Dan S. Luciani, Corey Nislow, Elizabeth J. Rideout, Eric N. Cytrynbaum, Jason K. Kim, Ernesto Bernal-Mizrachi, Laura C. Alonso, Patrick E. MacDonald, and James D. Johnson. Beta-cell specific insr deletion promotes insulin hypersecretion and improves glucose tolerance prior to global insulin resistance. Nature Communications, Feb 2022. URL: https://doi.org/10.1038/s41467-022-28039-8, doi:10.1038/s41467-022-28039-8. This article has 59 citations and is from a highest quality peer-reviewed journal.

33. (skovsø2022betacellspecificinsr pages 16-17): Søs Skovsø, Evgeniy Panzhinskiy, Jelena Kolic, Haoning Howard Cen, Derek A. Dionne, Xiao-Qing Dai, Rohit B. Sharma, Lynda Elghazi, Cara E. Ellis, Katharine Faulkner, Stephanie A. M. Marcil, Peter Overby, Nilou Noursadeghi, Daria Hutchinson, Xiaoke Hu, Hong Li, Honey Modi, Jennifer S. Wildi, J. Diego Botezelli, Hye Lim Noh, Sujin Suk, Brian Gablaski, Austin Bautista, Ryekjang Kim, Corentin Cras-Méneur, Stephane Flibotte, Sunita Sinha, Dan S. Luciani, Corey Nislow, Elizabeth J. Rideout, Eric N. Cytrynbaum, Jason K. Kim, Ernesto Bernal-Mizrachi, Laura C. Alonso, Patrick E. MacDonald, and James D. Johnson. Beta-cell specific insr deletion promotes insulin hypersecretion and improves glucose tolerance prior to global insulin resistance. Nature Communications, Feb 2022. URL: https://doi.org/10.1038/s41467-022-28039-8, doi:10.1038/s41467-022-28039-8. This article has 59 citations and is from a highest quality peer-reviewed journal.

34. (semple2023genotypestratifiedtreatmentfor pages 4-5): Robert K. Semple, Kashyap A. Patel, Sungyoung Auh, Deirdre K. Tobias, Jordi Merino, Abrar Ahmad, Catherine Aiken, Jamie L. Benham, Dhanasekaran Bodhini, Amy L. Clark, Kevin Colclough, Rosa Corcoy, Sara J. Cromer, Daisy Duan, Jamie L. Felton, Ellen C. Francis, Pieter Gillard, Véronique Gingras, Romy Gaillard, Eram Haider, Alice Hughes, Jennifer M. Ikle, Laura M. Jacobsen, Anna R. Kahkoska, Jarno L. T. Kettunen, Raymond J. Kreienkamp, Lee-Ling Lim, Jonna M. E. Männistö, Robert Massey, Niamh-Maire Mclennan, Rachel G. Miller, Mario Luca Morieri, Jasper Most, Rochelle N. Naylor, Bige Ozkan, Kashyap Amratlal Patel, Scott J. Pilla, Katsiaryna Prystupa, Sridaran Raghaven, Mary R. Rooney, Martin Schön, Zhila Semnani-Azad, Magdalena Sevilla-Gonzalez, Pernille Svalastoga, Wubet Worku Takele, Claudia Ha-ting Tam, Anne Cathrine B. Thuesen, Mustafa Tosur, Amelia S. Wallace, Caroline C. Wang, Jessie J. Wong, Jennifer M. Yamamoto, Katherine Young, Chloé Amouyal, Mette K. Andersen, Maxine P. Bonham, Mingling Chen, Feifei Cheng, Tinashe Chikowore, Sian C. Chivers, Christoffer Clemmensen, Dana Dabelea, Adem Y. Dawed, Aaron J. Deutsch, Laura T. Dickens, Linda A. DiMeglio, Monika Dudenhöffer-Pfeifer, Carmella Evans-Molina, María Mercè Fernández-Balsells, Hugo Fitipaldi, Stephanie L. Fitzpatrick, Stephen E. Gitelman, Mark O. Goodarzi, Jessica A. Grieger, Marta Guasch-Ferré, Nahal Habibi, Torben Hansen, Chuiguo Huang, Arianna Harris-Kawano, Heba M. Ismail, Benjamin Hoag, Randi K. Johnson, Angus G. Jones, Robert W. Koivula, Aaron Leong, Gloria K. W. Leung, Ingrid M. Libman, Kai Liu, S. Alice Long, William L. Lowe, Robert W. Morton, Ayesha A. Motala, Suna Onengut-Gumuscu, James S. Pankow, Maleesa Pathirana, Sofia Pazmino, Dianna Perez, John R. Petrie, Camille E. Powe, Alejandra Quinteros, Rashmi Jain, Debashree Ray, Mathias Ried-Larsen, Zeb Saeed, Vanessa Santhakumar, Sarah Kanbour, Sudipa Sarkar, Gabriela S. F. Monaco, Denise M. Scholtens, Elizabeth Selvin, Wayne Huey-Herng Sheu, Cate Speake, Maggie A. Stanislawski, Nele Steenackers, Andrea K. Steck, Norbert Stefan, Julie Støy, Rachael Taylor, Sok Cin Tye, Gebresilasea Gendisha Ukke, Marzhan Urazbayeva, Bart Van der Schueren, Camille Vatier, John M. Wentworth, Wesley Hannah, Sara L. White, Gechang Yu, Yingchai Zhang, Shao J. Zhou, Jacques Beltrand, Michel Polak, Ingvild Aukrust, Elisa de Franco, Sarah E. Flanagan, Kristin A. Maloney, Andrew McGovern, Janne Molnes, Mariam Nakabuye, Pål Rasmus Njølstad, Hugo Pomares-Millan, Michele Provenzano, Cécile Saint-Martin, Cuilin Zhang, Yeyi Zhu, Sungyoung Auh, Russell de Souza, Andrea J. Fawcett, Chandra Gruber, Eskedar Getie Mekonnen, Emily Mixter, Diana Sherifali, Robert H. Eckel, John J. Nolan, Louis H. Philipson, Rebecca J. Brown, Liana K. Billings, Kristen Boyle, Tina Costacou, John M. Dennis, Jose C. Florez, Anna L. Gloyn, Maria F. Gomez, Peter A. Gottlieb, Siri Atma W. Greeley, Kurt Griffin, Andrew T. Hattersley, Irl B. Hirsch, Marie-France Hivert, Korey K. Hood, Jami L. Josefson, Soo Heon Kwak, Lori M. Laffel, Siew S. Lim, Ruth J. F. Loos, Ronald C. W. Ma, Chantal Mathieu, Nestoras Mathioudakis, James B. Meigs, Shivani Misra, Viswanathan Mohan, Rinki Murphy, Richard Oram, Katharine R. Owen, Susan E. Ozanne, Ewan R. Pearson, Wei Perng, Toni I. Pollin, Rodica Pop-Busui, Richard E. Pratley, Leanne M. Redman, Maria J. Redondo, Rebecca M. Reynolds, Jennifer L. Sherr, Emily K. Sims, Arianne Sweeting, Tiinamaija Tuomi, Miriam S. Udler, Kimberly K. Vesco, Tina Vilsbøll, Robert Wagner, Stephen S. Rich, Paul W. Franks, and Rebecca J. Brown. Genotype-stratified treatment for monogenic insulin resistance: a systematic review. Communications Medicine, Oct 2023. URL: https://doi.org/10.1038/s43856-023-00368-9, doi:10.1038/s43856-023-00368-9. This article has 15 citations and is from a peer-reviewed journal.

35. (semple2023genotypestratifiedtreatmentfor pages 3-4): Robert K. Semple, Kashyap A. Patel, Sungyoung Auh, Deirdre K. Tobias, Jordi Merino, Abrar Ahmad, Catherine Aiken, Jamie L. Benham, Dhanasekaran Bodhini, Amy L. Clark, Kevin Colclough, Rosa Corcoy, Sara J. Cromer, Daisy Duan, Jamie L. Felton, Ellen C. Francis, Pieter Gillard, Véronique Gingras, Romy Gaillard, Eram Haider, Alice Hughes, Jennifer M. Ikle, Laura M. Jacobsen, Anna R. Kahkoska, Jarno L. T. Kettunen, Raymond J. Kreienkamp, Lee-Ling Lim, Jonna M. E. Männistö, Robert Massey, Niamh-Maire Mclennan, Rachel G. Miller, Mario Luca Morieri, Jasper Most, Rochelle N. Naylor, Bige Ozkan, Kashyap Amratlal Patel, Scott J. Pilla, Katsiaryna Prystupa, Sridaran Raghaven, Mary R. Rooney, Martin Schön, Zhila Semnani-Azad, Magdalena Sevilla-Gonzalez, Pernille Svalastoga, Wubet Worku Takele, Claudia Ha-ting Tam, Anne Cathrine B. Thuesen, Mustafa Tosur, Amelia S. Wallace, Caroline C. Wang, Jessie J. Wong, Jennifer M. Yamamoto, Katherine Young, Chloé Amouyal, Mette K. Andersen, Maxine P. Bonham, Mingling Chen, Feifei Cheng, Tinashe Chikowore, Sian C. Chivers, Christoffer Clemmensen, Dana Dabelea, Adem Y. Dawed, Aaron J. Deutsch, Laura T. Dickens, Linda A. DiMeglio, Monika Dudenhöffer-Pfeifer, Carmella Evans-Molina, María Mercè Fernández-Balsells, Hugo Fitipaldi, Stephanie L. Fitzpatrick, Stephen E. Gitelman, Mark O. Goodarzi, Jessica A. Grieger, Marta Guasch-Ferré, Nahal Habibi, Torben Hansen, Chuiguo Huang, Arianna Harris-Kawano, Heba M. Ismail, Benjamin Hoag, Randi K. Johnson, Angus G. Jones, Robert W. Koivula, Aaron Leong, Gloria K. W. Leung, Ingrid M. Libman, Kai Liu, S. Alice Long, William L. Lowe, Robert W. Morton, Ayesha A. Motala, Suna Onengut-Gumuscu, James S. Pankow, Maleesa Pathirana, Sofia Pazmino, Dianna Perez, John R. Petrie, Camille E. Powe, Alejandra Quinteros, Rashmi Jain, Debashree Ray, Mathias Ried-Larsen, Zeb Saeed, Vanessa Santhakumar, Sarah Kanbour, Sudipa Sarkar, Gabriela S. F. Monaco, Denise M. Scholtens, Elizabeth Selvin, Wayne Huey-Herng Sheu, Cate Speake, Maggie A. Stanislawski, Nele Steenackers, Andrea K. Steck, Norbert Stefan, Julie Støy, Rachael Taylor, Sok Cin Tye, Gebresilasea Gendisha Ukke, Marzhan Urazbayeva, Bart Van der Schueren, Camille Vatier, John M. Wentworth, Wesley Hannah, Sara L. White, Gechang Yu, Yingchai Zhang, Shao J. Zhou, Jacques Beltrand, Michel Polak, Ingvild Aukrust, Elisa de Franco, Sarah E. Flanagan, Kristin A. Maloney, Andrew McGovern, Janne Molnes, Mariam Nakabuye, Pål Rasmus Njølstad, Hugo Pomares-Millan, Michele Provenzano, Cécile Saint-Martin, Cuilin Zhang, Yeyi Zhu, Sungyoung Auh, Russell de Souza, Andrea J. Fawcett, Chandra Gruber, Eskedar Getie Mekonnen, Emily Mixter, Diana Sherifali, Robert H. Eckel, John J. Nolan, Louis H. Philipson, Rebecca J. Brown, Liana K. Billings, Kristen Boyle, Tina Costacou, John M. Dennis, Jose C. Florez, Anna L. Gloyn, Maria F. Gomez, Peter A. Gottlieb, Siri Atma W. Greeley, Kurt Griffin, Andrew T. Hattersley, Irl B. Hirsch, Marie-France Hivert, Korey K. Hood, Jami L. Josefson, Soo Heon Kwak, Lori M. Laffel, Siew S. Lim, Ruth J. F. Loos, Ronald C. W. Ma, Chantal Mathieu, Nestoras Mathioudakis, James B. Meigs, Shivani Misra, Viswanathan Mohan, Rinki Murphy, Richard Oram, Katharine R. Owen, Susan E. Ozanne, Ewan R. Pearson, Wei Perng, Toni I. Pollin, Rodica Pop-Busui, Richard E. Pratley, Leanne M. Redman, Maria J. Redondo, Rebecca M. Reynolds, Jennifer L. Sherr, Emily K. Sims, Arianne Sweeting, Tiinamaija Tuomi, Miriam S. Udler, Kimberly K. Vesco, Tina Vilsbøll, Robert Wagner, Stephen S. Rich, Paul W. Franks, and Rebecca J. Brown. Genotype-stratified treatment for monogenic insulin resistance: a systematic review. Communications Medicine, Oct 2023. URL: https://doi.org/10.1038/s43856-023-00368-9, doi:10.1038/s43856-023-00368-9. This article has 15 citations and is from a peer-reviewed journal.

36. (semple2023genotypestratifiedtreatmentfor pages 2-3): Robert K. Semple, Kashyap A. Patel, Sungyoung Auh, Deirdre K. Tobias, Jordi Merino, Abrar Ahmad, Catherine Aiken, Jamie L. Benham, Dhanasekaran Bodhini, Amy L. Clark, Kevin Colclough, Rosa Corcoy, Sara J. Cromer, Daisy Duan, Jamie L. Felton, Ellen C. Francis, Pieter Gillard, Véronique Gingras, Romy Gaillard, Eram Haider, Alice Hughes, Jennifer M. Ikle, Laura M. Jacobsen, Anna R. Kahkoska, Jarno L. T. Kettunen, Raymond J. Kreienkamp, Lee-Ling Lim, Jonna M. E. Männistö, Robert Massey, Niamh-Maire Mclennan, Rachel G. Miller, Mario Luca Morieri, Jasper Most, Rochelle N. Naylor, Bige Ozkan, Kashyap Amratlal Patel, Scott J. Pilla, Katsiaryna Prystupa, Sridaran Raghaven, Mary R. Rooney, Martin Schön, Zhila Semnani-Azad, Magdalena Sevilla-Gonzalez, Pernille Svalastoga, Wubet Worku Takele, Claudia Ha-ting Tam, Anne Cathrine B. Thuesen, Mustafa Tosur, Amelia S. Wallace, Caroline C. Wang, Jessie J. Wong, Jennifer M. Yamamoto, Katherine Young, Chloé Amouyal, Mette K. Andersen, Maxine P. Bonham, Mingling Chen, Feifei Cheng, Tinashe Chikowore, Sian C. Chivers, Christoffer Clemmensen, Dana Dabelea, Adem Y. Dawed, Aaron J. Deutsch, Laura T. Dickens, Linda A. DiMeglio, Monika Dudenhöffer-Pfeifer, Carmella Evans-Molina, María Mercè Fernández-Balsells, Hugo Fitipaldi, Stephanie L. Fitzpatrick, Stephen E. Gitelman, Mark O. Goodarzi, Jessica A. Grieger, Marta Guasch-Ferré, Nahal Habibi, Torben Hansen, Chuiguo Huang, Arianna Harris-Kawano, Heba M. Ismail, Benjamin Hoag, Randi K. Johnson, Angus G. Jones, Robert W. Koivula, Aaron Leong, Gloria K. W. Leung, Ingrid M. Libman, Kai Liu, S. Alice Long, William L. Lowe, Robert W. Morton, Ayesha A. Motala, Suna Onengut-Gumuscu, James S. Pankow, Maleesa Pathirana, Sofia Pazmino, Dianna Perez, John R. Petrie, Camille E. Powe, Alejandra Quinteros, Rashmi Jain, Debashree Ray, Mathias Ried-Larsen, Zeb Saeed, Vanessa Santhakumar, Sarah Kanbour, Sudipa Sarkar, Gabriela S. F. Monaco, Denise M. Scholtens, Elizabeth Selvin, Wayne Huey-Herng Sheu, Cate Speake, Maggie A. Stanislawski, Nele Steenackers, Andrea K. Steck, Norbert Stefan, Julie Støy, Rachael Taylor, Sok Cin Tye, Gebresilasea Gendisha Ukke, Marzhan Urazbayeva, Bart Van der Schueren, Camille Vatier, John M. Wentworth, Wesley Hannah, Sara L. White, Gechang Yu, Yingchai Zhang, Shao J. Zhou, Jacques Beltrand, Michel Polak, Ingvild Aukrust, Elisa de Franco, Sarah E. Flanagan, Kristin A. Maloney, Andrew McGovern, Janne Molnes, Mariam Nakabuye, Pål Rasmus Njølstad, Hugo Pomares-Millan, Michele Provenzano, Cécile Saint-Martin, Cuilin Zhang, Yeyi Zhu, Sungyoung Auh, Russell de Souza, Andrea J. Fawcett, Chandra Gruber, Eskedar Getie Mekonnen, Emily Mixter, Diana Sherifali, Robert H. Eckel, John J. Nolan, Louis H. Philipson, Rebecca J. Brown, Liana K. Billings, Kristen Boyle, Tina Costacou, John M. Dennis, Jose C. Florez, Anna L. Gloyn, Maria F. Gomez, Peter A. Gottlieb, Siri Atma W. Greeley, Kurt Griffin, Andrew T. Hattersley, Irl B. Hirsch, Marie-France Hivert, Korey K. Hood, Jami L. Josefson, Soo Heon Kwak, Lori M. Laffel, Siew S. Lim, Ruth J. F. Loos, Ronald C. W. Ma, Chantal Mathieu, Nestoras Mathioudakis, James B. Meigs, Shivani Misra, Viswanathan Mohan, Rinki Murphy, Richard Oram, Katharine R. Owen, Susan E. Ozanne, Ewan R. Pearson, Wei Perng, Toni I. Pollin, Rodica Pop-Busui, Richard E. Pratley, Leanne M. Redman, Maria J. Redondo, Rebecca M. Reynolds, Jennifer L. Sherr, Emily K. Sims, Arianne Sweeting, Tiinamaija Tuomi, Miriam S. Udler, Kimberly K. Vesco, Tina Vilsbøll, Robert Wagner, Stephen S. Rich, Paul W. Franks, and Rebecca J. Brown. Genotype-stratified treatment for monogenic insulin resistance: a systematic review. Communications Medicine, Oct 2023. URL: https://doi.org/10.1038/s43856-023-00368-9, doi:10.1038/s43856-023-00368-9. This article has 15 citations and is from a peer-reviewed journal.

37. (NCT04221152 chunk 1): Wataru Ogawa. A Extension Study of Empagliflozin in Patients With Refractory Diabetes Mellitus With Insulin Resistance ( EMPIRE-02 ). Kobe University. 2020. ClinicalTrials.gov Identifier: NCT04221152

38. (NCT04018365 chunk 1): Wataru Ogawa. A Study of Empagliflozin in Patients With Refractory Diabetes Mellitus With Insulin Resistance. Kobe University. 2019. ClinicalTrials.gov Identifier: NCT04018365

39. (izuo2023insulinresistanceinduces pages 1-2): Naotaka Izuo, Nobuhiro Watanabe, Yoshihiro Noda, Takashi Saito, Takaomi C. Saido, Koutaro Yokote, Harumi Hotta, and Takahiko Shimizu. Insulin resistance induces earlier initiation of cognitive dysfunction mediated by cholinergic deregulation in a mouse model of alzheimer's disease. Aging Cell, Oct 2023. URL: https://doi.org/10.1111/acel.13994, doi:10.1111/acel.13994. This article has 28 citations and is from a domain leading peer-reviewed journal.

40. (hernandezarciga2025mutationinir pages 1-2): Ulalume Hernández-Arciga, Jun Kyoung Kim, Jacob L. Fisher, Alexander Tyshkovskiy, Alibek Moldakozhayev, Catherine Hall, Souvik Ghosh, Yashvandhini Govindaraj, Ian J. Sipula, Jake Kastroll, Diana Cooke, Jinping Luo, Jonathan K. Alder, Stacey J. Sukoff Rizzo, Gene P. Ables, Eunhee Choi, Vadim N. Gladyshev, Michael J. Jurczak, Marc Tatar, and Andrey A. Parkhitko. Mutation in ir or igf1r produces features of long-lived mice while maintaining metabolic health. JCI Insight, Nov 2025. URL: https://doi.org/10.1172/jci.insight.189683, doi:10.1172/jci.insight.189683. This article has 4 citations and is from a domain leading peer-reviewed journal.

41. (okamoto2004transgenicrescueof pages 1-2): Haruka Okamoto, Jun Nakae, Tadahiro Kitamura, Byung-Chul Park, Ioannis Dragatsis, and Domenico Accili. Transgenic rescue of insulin receptor–deficient mice. Journal of Clinical Investigation, 114:214-223, Jul 2004. URL: https://doi.org/10.1172/jci200421645, doi:10.1172/jci200421645. This article has 188 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Type_A_Insulin_Resistance_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000049 Figure 2 shows the patient's clinical features. The photo on the right specifically illustrates the axillary acanthosis nigricans, ](Type_A_Insulin_Resistance_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 20 |
| On topic | 11 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.20945/2359-4292-2021-0305`: "The same mutation was associated with **variable phenotypical severity in two subjects within the same family**."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.gim.2025.101404`: "Heterozygous *INSR* LoF variants **may increase IR susceptibility**."
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

1 of 2 terms resolved to a current term; the rest could not be looked up either way.