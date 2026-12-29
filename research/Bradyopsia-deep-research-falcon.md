---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:48:36.975630'
end_time: '2026-12-14T17:55:45.190533'
duration_seconds: 428.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Bradyopsia
  mondo_id: MONDO:0012033
  category: Mendelian
  causal_genes: RGS9, RGS9BP
  omim_id: not recorded
  synonyms: PERRS; prolonged electroretinal response suppression
provider_config:
  trajectory_id: 3f8bfab5-3ead-4a36-b92f-45c6ee487603
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 3f8bfab5-3ead-4a36-b92f-45c6ee487603
trajectory_id: 3f8bfab5-3ead-4a36-b92f-45c6ee487603
answer_status: successful
citation_count: 34
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  edison_answer_artifacts: 1
artifacts:
- filename: artifact-00.md
  path: Bradyopsia-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Bradyopsia
- **MONDO ID:** MONDO:0012033 (if available)
- **Causal gene(s):** RGS9, RGS9BP
- **OMIM:** not recorded
- **Synonyms:** PERRS; prolonged electroretinal response suppression
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Bradyopsia** covering all of the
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

# Bradyopsia: disease-characteristics research report

**Bradyopsia is an inherited disorder of slow visual recovery caused by biallelic variants in either *RGS9* or *RGS9BP* (the latter encodes R9AP).** The disease of interest is MONDO:0012033 (bradyopsia), not a similarly named retinal disorder involving another gene. Affected photoreceptors can respond to light but recover unusually slowly, producing difficulty with changes in illumination and rapidly moving objects. The strongest clinical evidence comes from small, genetically characterized case series; most mechanistic intervention data come from mice. (OpenTargets Search: bradyopsia-RGS9,RGS9BP, michaelides2010novelmutationsand pages 1-3, umino2012therelationshipbetween pages 1-2)

**Evidence and identifiers.** The disease is also called *slow vision*, RGS9/R9AP-associated retinal dysfunction, and prolonged electro-retinal response suppression (**PERRS**). A 2013 ophthalmic review explicitly identifies **MIM 608415** for bradyopsia, despite the supplied template listing OMIM as unrecorded; that number should be checked against the current OMIM record before importing it. Disease-specific Orphanet, ICD-10/ICD-11 and MeSH identifiers were not verified. This report aggregates published observations and disease–gene associations; it is **not** an individual-patient EHR extract. The only disease-ontology CURIE verified in the retrieved database evidence is **MONDO:0012033 (bradyopsia)**. Other requested ontology identifiers—including HGNC, HP, GO, CL, UBERON, CHEBI and NCIT CURIEs—were not independently verified and are intentionally not guessed. (OpenTargets Search: bradyopsia-RGS9,RGS9BP, vincent2013pathognomonic(diagnostic)ergs pages 5-7)

## 1. Disease information and recent research

The defining abnormality is **delayed termination of rod and cone phototransduction**, not necessarily loss of photoreceptors. The original clinical description used PERRS; subsequent molecular work implicated *RGS9* and *RGS9BP*. A 2023 electrophysiology review emphasizes that standard ERG recordings alone can misclassify the disorder. A 2024 conference report introduced extended testing of two individuals with the same *RGS9* allele; the expanded, peer-reviewed report appeared online **15 September 2025**. A **1 May 2026 bioRxiv preprint**, not peer reviewed, added human cone optoretinography and cell-based binding experiments in *RGS9BP*-associated disease. These later sources extend, rather than replace, the foundational genetic and physiological studies. (vincent2013pathognomonic(diagnostic)ergs pages 5-7, haraguchi2023applicationofelectrophysiology pages 9-10, borchert2024#ccpaper03clinical pages 1-2, borchert2025multimodalimagingand pages 1-2, weiss2026optoretinographyinr9apbradyopsia pages 1-4)

## 2. Etiology, risk, protection and gene–environment interaction

**Established cause:** inherited, usually homozygous or compound-heterozygous, damaging variants in *RGS9* or *RGS9BP*. RGS9 supplies GTPase-accelerating activity; R9AP anchors and helps maintain the functional complex in photoreceptor outer segments. Family history and sharing two pathogenic alleles are the meaningful genetic risks. Consanguinity can increase the chance of homozygosity in recessive disease, but the two probands described in 2025 had **non-consanguineous parents**. No environmental exposure, infection, dietary factor, susceptibility locus, validated modifier gene, protective allele or preventive medication was established as a cause or protector in the retrieved bradyopsia studies. Light level is an important **modifier of symptoms and test responses**, not evidence that light exposure causes the inherited disorder. (michaelides2010novelmutationsand pages 1-3, borchert2025multimodalimagingand pages 2-4, nishiguchi2020improveddaylightvision pages 1-8, umino2012therelationshipbetween pages 1-2)

## 3. Phenotypes and everyday function

| Phenotype type | Characteristic finding and timing | Evidence and interpretation |
|---|---|---|
| Symptoms | Difficulty adjusting between dark and light; photophobia; difficulty following moving objects. Symptoms are generally reported from **early childhood** and can vary between patients. | Reduced visual performance in changing illumination and dynamic scenes is the principal likely daily-life burden; no disease-specific EQ-5D, SF-36 or validated quality-of-life estimate was retrieved. In a selected 2010 series, only **one mutation-positive patient** reported difficulty tracking moving objects, so this symptom is not obligatory. (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7, haraguchi2023applicationofelectrophysiology pages 9-10) |
| Clinical signs | Reduced, often modestly reduced, visual acuity; usually normal color discrimination, fundus appearance and conventional OCT. Better acuity with a pinhole or at lower luminance has been observed. | All **eight** individuals enrolled in the 2010 *cone-dysfunction/normal-color-vision* series had acuity **6/12–6/18**, but only **four** carried *RGS9/RGS9BP* variants: **6/12–6/18 must not be presented as a population-wide bradyopsia range**. Nystagmus is usually absent, although one recent proband had latent nystagmus with additional ocular-motility findings. (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7, borchert2025multimodalimagingand pages 2-4, vincent2013pathognomonic(diagnostic)ergs pages 5-7) |
| Functional laboratory abnormality | Markedly reduced or absent light-adapted 30-Hz flicker and LA3 ERG; preserved dark-adapted cone response to red flashes; attenuated repeated bright-flash responses that recover when flashes are spaced farther apart. | This **stimulus-history-dependent** signature is more discriminating than symptoms alone. Specific response amplitudes vary by stimulus and protocol; a formal percentage frequency for an unselected affected population is unavailable. (michaelides2010novelmutationsand pages 1-3, vincent2013pathognomonic(diagnostic)ergs pages 5-7, borchert2025multimodalimagingand pages 1-2) |
| Imaging/psychophysics | Often preserved cone architecture despite subnormal macular sensitivity. | In two 2025 *RGS9* probands, fundus examination, autofluorescence and OCT were normal. In the male, microperimetry measured **27.6 and 28.6 dB** at baseline versus **25.6 and 26.9 dB** three years later in right and left eyes; the authors judged those changes within test–retest variation. (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 2-4) |

**Suggested HPO concepts for later database mapping, without unverified IDs:** photophobia; reduced visual acuity; abnormal visual adaptation; impaired motion perception; abnormal cone electroretinogram; abnormal electroretinogram recovery. These are suggested *concepts*, not claims that every item is an existing disease-specific HPO annotation. Formal per-phenotype frequencies, severity scales and patient-reported outcome scores are unavailable. (haraguchi2023applicationofelectrophysiology pages 9-10, michaelides2010novelmutationsand pages 1-3)

## 4. Genetic and molecular information

The following table separates alleles and measurements by gene and evidence type; it also records an important discrepancy in deletion notation. (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7, borchert2025multimodalimagingand pages 4-7, weiss2026optoretinographyinr9apbradyopsia pages 4-7)

| Evidence category | Gene / finding | Rigorously verified result | Source and date |
|---|---|---|---|
| Pathogenic variant | **RGS9** c.895T>C, p.(Trp299Arg) | Reported homozygously in affected Dutch families and compound-heterozygously with p.(Arg128Ter); later longitudinal cases were also homozygous. | Michaelides *et al.*, *Ophthalmology*, January 2010 (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7); Borchert *et al.*, online September 15, 2025 (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 4-7) |
| Pathogenic variant | **RGS9** c.382C>T, p.(Arg128Ter) | Novel nonsense allele found in trans with c.895T>C, p.(Trp299Arg), in a British male; described as the first reported RGS9 nonsense mutation. | Michaelides *et al.*, *Ophthalmology*, January 2010 (michaelides2010novelmutationsand pages 6-7, michaelides2010novelmutationsand pages 1-3) |
| Pathogenic variant | **RGS9BP/R9AP** c.607insG, p.(Gly205fs) | Novel homozygous one-base insertion/frameshift in an affected Afghani woman; predicted to disrupt the C-terminal membrane-anchoring region. | Michaelides *et al.*, *Ophthalmology*, January 2010 (michaelides2010novelmutationsand pages 6-7, michaelides2010novelmutationsand pages 1-3) |
| Pathogenic variant | **RGS9BP/R9AP** c.93_101delGGACTCGCA, p.(Asp32_Gln34del) | Homozygous in-frame deletion in two affected Pakistani sisters; absent from 222 control alleles and located in the RGS9–Gβ5-binding domain. | Michaelides *et al.*, *Ophthalmology*, January 2010 (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7) |
| Variant-notation caveat | **RGS9BP/R9AP** p.(Asp32_Gln34del) | A 2026 preprint denotes the sibling deletion as c.94_102del rather than the 2010 c.93_101delGGACTCGCA representation; this may reflect transcript/alignment normalization and should not be entered as an independent allele without reconciliation. | Weiss *et al.*, bioRxiv preprint, May 1, 2026 (weiss2026optoretinographyinr9apbradyopsia pages 1-4, weiss2026optoretinographyinr9apbradyopsia pages 4-7) |
| Population statistic | **RGS9BP** c.307_326del | Carrier frequency reported as **0.9%** in the gnomAD Ashkenazi Jewish dataset; no affected Ashkenazi Jewish patients with the variant were found in the study cohort, possibly because the phenotype is mild and underdiagnosed. This is not a disease-prevalence estimate. | Hanany *et al.*, *European Journal of Human Genetics*, April 2018 (hanany2018carrierfrequencyanalysis pages 5-7) |
| Diagnostic cohort | RGS9/RGS9BP sequencing | **4 of 8** patients from seven families with cone dysfunction and normal color vision carried causal variants: one RGS9-positive patient and three RGS9BP-positive patients. Mutation-positive cases shared distinctive extended-ERG abnormalities absent from the four mutation-negative cases. | Michaelides *et al.*, *Ophthalmology*, January 2010 (michaelides2010novelmutationsand pages 1-3) |
| Longitudinal human evidence | Homozygous **RGS9** c.895T>C | Two probands, aged 37 and 67 years, had normal fundus examination, autofluorescence, and OCT. The male’s ERGs from ages 4 to 38 showed no progression—approximately **34 years** of electrophysiologic follow-up; adaptive-optics cone density and microperimetry were stable over three years. | Borchert *et al.*, online September 15, 2025 (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 2-4) |
| Human functional measurement | Homozygous **RGS9BP/R9AP** p.(Asp32_Gln34del) | Cone optoretinogram activation was preserved but recovery was slowed: one affected subject had an **8.2-second** recovery half-time versus **3.2 and 2.9 seconds** in controls at similar stimulus levels. | Weiss *et al.*, bioRxiv preprint, May 1, 2026; not peer reviewed (weiss2026optoretinographyinr9apbradyopsia pages 1-4, weiss2026optoretinographyinr9apbradyopsia pages 4-7) |
| Therapeutic-status safeguard | AAV-mediated R9AP expression | The reported AAV experiment treated **Cnga3-null and Pde6c-null mouse models of cone dysfunction**, accelerating rod recovery and shifting rod operation toward brighter light. It was not a treatment trial or disease-model rescue study for RGS9/RGS9BP bradyopsia. | Nishiguchi *et al.*, bioRxiv, February 2020 (nishiguchi2020improveddaylightvision pages 1-8) |


*Table: Compact evidence table covering rigorously verified RGS9 and RGS9BP variants, cohort and population findings, longitudinal observations, and functional measurements. It also flags nomenclature uncertainty and prevents misclassification of a mouse cone-dysfunction experiment as bradyopsia therapy.*

**Variant-classification caution.** The 2025 authors describe *RGS9* NM_003835.3:c.895T>C, p.(Trp299Arg), as pathogenic in their abstract but **likely pathogenic** under the evidence assessment presented in their discussion; retain the classification and provenance actually used by a specific laboratory rather than collapsing the two. They report gnomAD v2.1.1 frequencies of **0.000344** in African/African-American and **0.000195** in European populations. Those are **allele frequencies**, not disease prevalence. The 2010 *RGS9BP* insertion's C-terminal anchoring defect was predicted from protein structure; the 2026 preprint experimentally found reduced RGS9-complex binding for the three-residue deletion. Normalize the 2010 c.93–101del and 2026 c.94_102del descriptions against a specified transcript before treating them as the same sequence record or separate alleles. Germline inheritance is supported by family segregation; no bradyopsia-specific somatic, epigenetic or large chromosomal mechanism was established. (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 4-7, borchert2025multimodalimagingand pages 7-8, michaelides2010novelmutationsand pages 6-7, weiss2026optoretinographyinr9apbradyopsia pages 4-7)

**Direct primary-study abstract quotation:** Michaelides and colleagues wrote, “The 4 mutation-positive subjects had concordant characteristic previously described electrophysiologic findings that were not present in the 4 individuals in whom mutations were not identified.” This pertains to a **selected cohort of eight**, not sensitivity or specificity in the general population. *Ophthalmology*, **January 2010**, DOI: https://doi.org/10.1016/j.ophtha.2009.06.011. Its PMID was not verified in the retrieved full text. (michaelides2010novelmutationsand pages 1-3)

## 5. Environmental information

No toxin, occupational exposure, smoking pattern, diet, alcohol use, radiation exposure or infectious organism has been demonstrated to cause this particular Mendelian phenotype. Changes in ambient illumination and the frequency of visual stimulation expose the physiological deficit: responses can be better after adequate recovery time and worse under repeated or bright stimulation. This is **phenotype modulation**, not an established gene–environment effect on disease incidence or progression. No disease-specific protective lifestyle regimen has been demonstrated. (umino2012therelationshipbetween pages 1-2, vincent2013pathognomonic(diagnostic)ergs pages 5-7, michaelides2010novelmutationsand pages 1-3)

## 6. Mechanism and pathophysiology

**Ordered causal chain**—the branch at step 2 distinguishes the two causal genes:

1. Biallelic damaging *RGS9* variants **lead to** deficient catalytic RGS9-1 activity **or**, on the alternative branch, biallelic *RGS9BP* variants **lead to** defective R9AP expression, anchoring or binding of the RGS9-1–Gβ5L complex. The precise molecular effect is variant dependent. (michaelides2010novelmutationsand pages 1-3, michaelides2010novelmutationsand pages 6-7, weiss2026optoretinographyinr9apbradyopsia pages 4-7)
2. Either branch **results in** reduced effective GTPase-accelerating complex at photoreceptor outer-segment membranes; direct human cell-based binding evidence for the three-residue R9AP deletion is **preliminary, preprint evidence**, whereas reduced complex abundance in each affected person's retina remains **inferred**, not directly measured. (nishiguchi2020improveddaylightvision pages 1-8, weiss2026optoretinographyinr9apbradyopsia pages 1-4, weiss2026optoretinographyinr9apbradyopsia pages 4-7)
3. Reduced complex activity **leads to** slower hydrolysis of GTP bound to activated transducin α, which **leads to** prolonged activation of phototransduction phosphodiesterase PDE6. This biochemical relationship is supported by phototransduction studies and knockout physiology. (michaelides2010novelmutationsand pages 1-3, chen2015rgsproteinregulation pages 5-7, umino2012therelationshipbetween pages 1-2)
4. Prolonged PDE6 activity **results in** prolonged suppression of cyclic GMP and delayed reopening of cyclic-GMP-gated cation channels, which **leads to** sustained photoreceptor hyperpolarization and delayed electrical recovery. This downstream explanation is mechanistically established for the pathway; its magnitude in a particular patient's rods or cones is **inferred** unless measured. (chen2015rgsproteinregulation pages 5-7, michaelides2010novelmutationsand pages 1-3)
5. Delayed recovery **results in** attenuation of responses to subsequent flashes or rapid flicker and **leads to** difficulty adapting to luminance changes and, in some individuals, difficulty seeing moving targets and photophobia. The electrophysiological link is observed clinically; photophobia's precise downstream circuit mechanism remains **partly inferred** from mouse behavior. (borchert2025multimodalimagingand pages 1-2, vincent2013pathognomonic(diagnostic)ergs pages 5-7, umino2012therelationshipbetween pages 1-2, kuburas2014photophobiaandabnormally pages 1-2)

The **upstream defect** is G-protein signal *termination*, rather than failure to initiate photon detection. **Cones and rods** are involved, with prominent cone-mediated daylight/rapid-response impairment. In 2026, an unpublished human experiment found broadly preserved cone optoretinogram activation but slowed recovery in two siblings with *RGS9BP* disease; at comparable stimulus levels, recovery half-time was **8.2 seconds** in an affected subject versus **3.2 and 2.9 seconds** in two controls. Its cell-based immunoprecipitation supported reduced binding of mutant R9AP to the complex. These results strengthen the mechanism but must be labelled **not peer reviewed**. (michaelides2010novelmutationsand pages 1-3, weiss2026optoretinographyinr9apbradyopsia pages 4-7, weiss2026optoretinographyinr9apbradyopsia pages 1-4)

**Biological annotation suggestions, pending ontology-ID verification:** phototransduction; regulation of G-protein-coupled receptor signaling; GTP hydrolysis; visual perception; rod photoreceptor cell; cone photoreceptor cell; photoreceptor outer segment and its disc membrane. The relevant small molecules are GTP, GDP, cyclic GMP, calcium and glutamate, but no CHEBI identifiers were verified. This is not presently an established primary immune, inflammatory, apoptotic, mitochondrial-metabolic or epigenetic disease mechanism. No disease-specific transcriptomic, proteomic, metabolomic, lipidomic, spatial/single-cell or CRISPR-screen signature was verified. (chen2015rgsproteinregulation pages 5-7, michaelides2010novelmutationsand pages 1-3, nishiguchi2020improveddaylightvision pages 1-8)

## 7. Anatomical structures affected

The primary organ is the **eye**, specifically retinal rod and cone **outer segments** and their membrane-associated signal-termination machinery. Cone-associated impairment can dominate visual complaints despite structurally preserved retina and cone mosaics. Later retinal and visual-circuit consequences are functional rather than proven widespread cell death. Findings of tinnitus, hearing loss or gait disturbance in two recent patients **must not automatically be attributed to bradyopsia**: the study authors explicitly considered possible coincidence and requested larger studies. The disorder is generally investigated as a bilateral inherited retinal dysfunction; a quantitative laterality distribution was not established. Suggested anatomical/cell concepts for later UBERON/CL/GO identifier lookup are retina, macula, fovea, rod photoreceptor, cone photoreceptor, photoreceptor outer segment and photoreceptor disc membrane. (michaelides2010novelmutationsand pages 1-3, borchert2025multimodalimagingand pages 2-4, borchert2025multimodalimagingand pages 7-8, weiss2026optoretinographyinr9apbradyopsia pages 4-7)

## 8. Temporal development

Visual symptoms commonly begin in **childhood** and are typically described as **stationary**, with short-term fluctuations driven by illumination and time since the last stimulus rather than defined disease stages. One 2025 proband had ERG recordings at ages **4, 12, 18 and 37**, described in the abstract as nonprogressive between ages **4 and 38**; his adaptive-optics and microperimetry assessments were also stable over approximately three years. This does **not** prove lifelong nonprogression in every genotype. No formal early/intermediate/end-stage classification, characteristic remission, critical therapeutic window or population-wide progression rate was established. (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 2-4, michaelides2010novelmutationsand pages 1-3)

## 9. Inheritance and population

Inheritance is **autosomal recessive** for the demonstrated biallelic *RGS9* and *RGS9BP* presentations. Unaffected heterozygous relatives were documented in the 2010 families; two more recent homozygous *RGS9* probands came from non-consanguineous families. A 2018 Israeli carrier-frequency analysis reported **0.9% carriers** of *RGS9BP* c.307_326del in an Ashkenazi Jewish gnomAD dataset, but found **no affected carriers in its recruited cohort**. This is a variant- and ancestry-specific **carrier frequency**, **not** bradyopsia prevalence, an established founder effect, or penetrance. Published family origins include Dutch, British, Pakistani, Afghan and Saudi groups; these reports are ascertainment-driven, not a geographic burden survey. Reliable prevalence, annual incidence, overall carrier frequency, sex ratio, penetrance percentage, anticipation and germline-mosaicism estimates are unavailable. (michaelides2010novelmutationsand pages 6-7, borchert2025multimodalimagingand pages 2-4, borchert2025multimodalimagingand pages 4-7, hanany2018carrierfrequencyanalysis pages 5-7)

## 10. Diagnosis and differential diagnosis

**Practical diagnostic sequence:** document lifelong light-adaptation difficulty and visual function; examine acuity, color vision, ocular motility and fundus; obtain OCT/autofluorescence to evaluate architecture and alternatives; perform **ISCEV-standard full-field ERG**, then **extended testing** if light-adapted responses are flat or unexpectedly severe relative to structure and color vision. Specifically, record dark-adapted red-flash cone *x*-wave and S-cone responses, compare dark-adapted **30-Hz flicker at approximately 2 versus 10 seconds**, and repeat **DA10** bright flashes while increasing the interstimulus interval, for example **20 to 50 seconds**. Recovery of a-wave amplitude or b:a ratio with added time supports bradyopsia. In one 2025 case the DA10 b:a ratio increased from **0.9 to 1.4** when the interval was lengthened; his DA flicker response was present at 2 seconds and absent by 10 seconds. ERG protocols must be interpreted with their exact flash intensities and adaptation conditions. (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 2-4, vincent2013pathognomonic(diagnostic)ergs pages 5-7, borchert2025multimodalimagingand pages 7-8)

**Genetic confirmation:** sequence both *RGS9* and *RGS9BP* using an inherited-retinal-disease panel or appropriately interpreted exome/genome analysis; establish biallelic phase, assess copy-number/structural variants if sequence findings are incomplete, and perform family segregation where available. A 2025 patient was ultimately diagnosed by **whole-genome sequencing after prior analyses had not identified the cause**. There is no evidence here that karyotyping, FISH, mitochondrial sequencing, repeat-expansion testing, liquid biopsy, proteomics or metabolomics are standard bradyopsia tests. The differential includes oligocone trichromacy and achromatopsia/cone dystrophy: normal color vision and preserved structure may overlap, making **recovery-dependent ERG findings and molecular confirmation** decisive. *GNB5*-related neurodevelopmental disease can show bradyopsia-like electrophysiology but is **not the gene-defined disorder addressed here**. No population or newborn screening program was verified. (michaelides2010novelmutationsand pages 1-3, borchert2025multimodalimagingand pages 4-7, aboshiha2015theconedysfunction pages 3-4, wong2025monogenicretinaldiseases pages 9-10)

## 11. Outcome and prognosis

The best-supported outcome is **persistent visual-function impairment without demonstrated generalized retinal degeneration in most reported cases**. The longitudinal 2025 observations are reassuring but based on only two probands; the authors note uncertainty over a previously reported focal outer-retinal abnormality and over extraocular symptoms. Difficulties with bright/variable lighting and moving objects can affect mobility and daily tasks, but standardized disability and quality-of-life scores were not found. Survival, life expectancy, disease-specific mortality, complication probabilities and validated prognostic biomarkers have **not** been quantified for this condition. A genotype- or ERG-based prediction model is unavailable. (borchert2025multimodalimagingand pages 1-2, borchert2025multimodalimagingand pages 7-8, michaelides2010novelmutationsand pages 1-3)

## 12. Treatment and real-world implementation

**No disease-modifying drug, approved *RGS9/RGS9BP* gene therapy, established surgery, response rate or bradyopsia-specific interventional trial was identified in the searched evidence.** Current real-world applications of the research are diagnostic—extended ERG and genetic testing—and individualized supportive care such as assessment of lighting needs, visual aids and adaptation of visually demanding tasks. Such measures are reasonable symptom-management approaches, **not proven genotype-specific treatments**; no disease-specific trial quantified benefits or harms. With no validated intervention nomenclature lookup, NCIT CURIEs are not assigned. (borchert2025multimodalimagingand pages 7-8, haraguchi2023applicationofelectrophysiology pages 9-10, michaelides2010novelmutationsand pages 1-3)

**Important experimental distinction:** a 2020 AAV-mediated **R9AP overexpression** study delivered vector to rod photoreceptors in *Cnga3*−/− and *Pde6c*−/− **mouse models of cone dysfunction**, **not** in patients or knockout models treated for *RGS9/RGS9BP* bradyopsia. In *Cnga3*−/− mice, paired-flash rod recovery time estimates changed from approximately **7.38 seconds untreated** to **2.99 or 2.74 seconds** with different expression constructs. This demonstrates manipulability of the pathway but **does not establish clinical efficacy or safety for bradyopsia**. The source is a February 2020 preprint. (nishiguchi2020improveddaylightvision pages 1-8)

## 13. Prevention and counseling

Because the proven primary cause is inherited, **diet, vaccination, infection control and toxin avoidance cannot currently be claimed to prevent bradyopsia**. Primary reproductive-risk management is genetic counseling once familial pathogenic alleles are established, including discussion of partner/carrier testing and reproductive options where appropriate. Secondary detection can focus on symptomatic children or relatives with a known familial genotype; tertiary support can address lighting and functional limitations. There is no verified disease-specific newborn screen, preventive medicine or prophylactic procedure. For two carrier parents of an autosomal-recessive allele at the same locus, the standard Mendelian **one-in-four affected risk per pregnancy** applies, conditional on correctly established pathogenicity and phase; patient-specific counseling must consider the actual genotype. (michaelides2010novelmutationsand pages 6-7, borchert2025multimodalimagingand pages 2-4, michaelides2010novelmutationsand pages 1-3)

## 14. Other species and natural disease

Experiments establish that the phototransduction-recovery mechanism is conserved in **mice**, but the retrieved evidence does not establish a naturally occurring *RGS9/RGS9BP* bradyopsia syndrome in a companion-animal breed or wildlife population. Accordingly, no breed/VBO, veterinary prevalence, zoonotic transmission or cross-species infection claim is appropriate. NCBITaxon and ortholog NCBI Gene numbers were not independently verified and are omitted. This is an inherited visual-signaling disorder, **not a zoonosis**. (umino2012therelationshipbetween pages 1-2, kuburas2014photophobiaandabnormally pages 1-2, michaelides2010novelmutationsand pages 1-3)

## 15. Model organisms and experimental systems

**Engineered mouse models:** *Rgs9* knockout mice have prolonged photoreceptor recovery and light-aversion behavior. In one study, the illuminance producing a half-maximal behavioral masking response was **0.08 lux** in knockout mice versus **5.0 lux** in wild-type mice; the authors also observed abnormally sustained pupillary constriction. *Rgs9bp/R9AP* knockout mice show impaired temporal visual performance in brighter light while **dim-light, single-photon rod vision can remain relatively unaffected**. These models capture physiological and some behavioral aspects of human bradyopsia; limitations include differences in mouse versus human cone dependence and, for *Rgs9* knockouts, expression of RGS9 outside the eye. R9AP-overexpressing mice help establish the effect of changing complex abundance, but are not themselves a natural-disease model or evidence of patient rescue. The 2026 preprint additionally used transfected **HEK293T cells** for mutant-protein binding assays. No disease-specific rat, zebrafish, invertebrate, iPSC, organoid, knock-in therapy or CRISPR-screen findings were verified. (kuburas2014photophobiaandabnormally pages 1-2, umino2012therelationshipbetween pages 1-2, nishiguchi2020improveddaylightvision pages 1-8, weiss2026optoretinographyinr9apbradyopsia pages 4-7)

**Direct primary-study abstract quotation:** Umino and colleagues reported that in brighter light, “slow photoresponse recovery in rods and cones impaired visual responses to high temporal frequency stimuli.” *Journal of Neuroscience*, **10 October 2012**, DOI: https://doi.org/10.1523/JNEUROSCI.1296-12.2012. The exact PMID was not available in the retrieved text and is not inferred. (umino2012therelationshipbetween pages 1-2)

### Source and interpretation notes

Core human primary sources are Michaelides *et al.* (**January 2010**, https://doi.org/10.1016/j.ophtha.2009.06.011) and Borchert *et al.* (**online 15 September 2025; 2026 print volume**, https://doi.org/10.1080/13816810.2025.2554660). Key model primary sources include Umino *et al.* (**2012**, https://doi.org/10.1523/JNEUROSCI.1296-12.2012) and Kuburas *et al.* (**2014**, https://doi.org/10.1167/iovs.14-14784). The specialist diagnostic synthesis is Haraguchi *et al.* (**November 2023**, https://doi.org/10.3390/jcm12216953). New optoretinography observations come from Weiss *et al.* (**1 May 2026**, https://doi.org/10.64898/2026.04.28.721497), explicitly **a non-peer-reviewed preprint**. The Open Targets association lists foundational literature **PMID:14702087**, but PMIDs for the other individual articles were not independently verified; DOI links identify them without inventing identifiers. Reported case-series percentages, carrier frequencies, normal-control values and experimental mouse results should not be reinterpreted as population penetrance, clinical treatment efficacy or bradyopsia prevalence. (OpenTargets Search: bradyopsia-RGS9,RGS9BP, michaelides2010novelmutationsand pages 1-3, borchert2025multimodalimagingand pages 1-2, umino2012therelationshipbetween pages 1-2, kuburas2014photophobiaandabnormally pages 1-2, haraguchi2023applicationofelectrophysiology pages 9-10, weiss2026optoretinographyinr9apbradyopsia pages 1-4, hanany2018carrierfrequencyanalysis pages 5-7)

References

1. (OpenTargets Search: bradyopsia-RGS9,RGS9BP): Open Targets Query (bradyopsia-RGS9,RGS9BP, 4 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (michaelides2010novelmutationsand pages 1-3): Michel Michaelides, Zheng Li, Naheed A. Rana, Emma C. Richardson, Phil G. Hykin, Anthony T. Moore, Graham E. Holder, and Andrew R. Webster. Novel mutations and electrophysiologic findings in rgs9- and r9ap-associated retinal dysfunction (bradyopsia). Ophthalmology, 117 1:120-127.e1, Jan 2010. URL: https://doi.org/10.1016/j.ophtha.2009.06.011, doi:10.1016/j.ophtha.2009.06.011. This article has 47 citations and is from a highest quality peer-reviewed journal.

3. (umino2012therelationshipbetween pages 1-2): Yumiko Umino, Rolf Herrmann, Ching-Kang Chen, Robert B. Barlow, Vadim Y. Arshavsky, and Eduardo Solessio. The relationship between slow photoresponse recovery rate and temporal resolution of vision. The Journal of Neuroscience, 32:14364-14373, Oct 2012. URL: https://doi.org/10.1523/jneurosci.1296-12.2012, doi:10.1523/jneurosci.1296-12.2012. This article has 33 citations.

4. (vincent2013pathognomonic(diagnostic)ergs pages 5-7): Ajoy Vincent, Anthony G. Robson, and Graham E. Holder. Pathognomonic (diagnostic) ergs a review and update. Retina, 33:5–12, Jan 2013. URL: https://doi.org/10.1097/iae.0b013e31827e2306, doi:10.1097/iae.0b013e31827e2306. This article has 129 citations.

5. (haraguchi2023applicationofelectrophysiology pages 9-10): Yulia Haraguchi, Tsun-Kang Chiang, and Minzhong Yu. Application of electrophysiology in non-macular inherited retinal dystrophies. Journal of Clinical Medicine, 12:6953, Nov 2023. URL: https://doi.org/10.3390/jcm12216953, doi:10.3390/jcm12216953. This article has 13 citations.

6. (borchert2024#ccpaper03clinical pages 1-2): GA Borchert, RCH Jeffery, S Sperring, and M Shanks. # cc-paper-03 clinical and electrophysiological phenotype in probands with homozygous variant, c. 895t> c, in rgs9. Unknown journal, 2024.

7. (borchert2025multimodalimagingand pages 1-2): Grace A. Borchert, Rachael C. Heath Jeffery, Sian Sperring, Morag Shanks, Jennifer Whitfield, Penny Clouston, Tina Lamey, Jennifer A. Thompson, Danial Roshandel, Enid S. Chelva, Charles Cottriall, Kanmin Xue, Samantha R. De Silva, Jasmina Cehajic-Kapetanovic, Robert E. MacLaren, Terri McLaren, Andrea H Nemeth, Susan M. Downes, and Fred K. Chen. Multimodal imaging and electrophysiological features in bradyopsia associated with homozygous variants (c.895t&gt;c) in regulator of g-protein signaling 9 ( <i>rgs9</i> ). Ophthalmic Genetics, 47:14-21, Sep 2025. URL: https://doi.org/10.1080/13816810.2025.2554660, doi:10.1080/13816810.2025.2554660. This article has 0 citations and is from a peer-reviewed journal.

8. (weiss2026optoretinographyinr9apbradyopsia pages 1-4): Connor Weiss, Teng Liu, Vimal P. Pandiyan, Yan Cao, Debarshi Mustafi, Joseph Carroll, Kirill Martemyanov, Edward N. Pugh, and Ramkumar Sabesan. Optoretinography in r9ap-bradyopsia reveals the essential role of g-protein signaling in the human cone elongation response. bioRxiv, May 2026. URL: https://doi.org/10.64898/2026.04.28.721497, doi:10.64898/2026.04.28.721497. This article has 1 citations.

9. (borchert2025multimodalimagingand pages 2-4): Grace A. Borchert, Rachael C. Heath Jeffery, Sian Sperring, Morag Shanks, Jennifer Whitfield, Penny Clouston, Tina Lamey, Jennifer A. Thompson, Danial Roshandel, Enid S. Chelva, Charles Cottriall, Kanmin Xue, Samantha R. De Silva, Jasmina Cehajic-Kapetanovic, Robert E. MacLaren, Terri McLaren, Andrea H Nemeth, Susan M. Downes, and Fred K. Chen. Multimodal imaging and electrophysiological features in bradyopsia associated with homozygous variants (c.895t&gt;c) in regulator of g-protein signaling 9 ( <i>rgs9</i> ). Ophthalmic Genetics, 47:14-21, Sep 2025. URL: https://doi.org/10.1080/13816810.2025.2554660, doi:10.1080/13816810.2025.2554660. This article has 0 citations and is from a peer-reviewed journal.

10. (nishiguchi2020improveddaylightvision pages 1-8): Koji M. Nishiguchi, Kosuke Fujita, Enrico Cristante, James W. Bainbridge, Ronald H. Douglas, Toru Nakazawa, Alexander J. Smith, and Robin R. Ali. Improved daylight vision following aav-mediated expression of r9ap in murine rod photoreceptors. bioRxiv, Feb 2020. URL: https://doi.org/10.1101/2020.02.19.955765, doi:10.1101/2020.02.19.955765. This article has 0 citations.

11. (michaelides2010novelmutationsand pages 6-7): Michel Michaelides, Zheng Li, Naheed A. Rana, Emma C. Richardson, Phil G. Hykin, Anthony T. Moore, Graham E. Holder, and Andrew R. Webster. Novel mutations and electrophysiologic findings in rgs9- and r9ap-associated retinal dysfunction (bradyopsia). Ophthalmology, 117 1:120-127.e1, Jan 2010. URL: https://doi.org/10.1016/j.ophtha.2009.06.011, doi:10.1016/j.ophtha.2009.06.011. This article has 47 citations and is from a highest quality peer-reviewed journal.

12. (borchert2025multimodalimagingand pages 4-7): Grace A. Borchert, Rachael C. Heath Jeffery, Sian Sperring, Morag Shanks, Jennifer Whitfield, Penny Clouston, Tina Lamey, Jennifer A. Thompson, Danial Roshandel, Enid S. Chelva, Charles Cottriall, Kanmin Xue, Samantha R. De Silva, Jasmina Cehajic-Kapetanovic, Robert E. MacLaren, Terri McLaren, Andrea H Nemeth, Susan M. Downes, and Fred K. Chen. Multimodal imaging and electrophysiological features in bradyopsia associated with homozygous variants (c.895t&gt;c) in regulator of g-protein signaling 9 ( <i>rgs9</i> ). Ophthalmic Genetics, 47:14-21, Sep 2025. URL: https://doi.org/10.1080/13816810.2025.2554660, doi:10.1080/13816810.2025.2554660. This article has 0 citations and is from a peer-reviewed journal.

13. (weiss2026optoretinographyinr9apbradyopsia pages 4-7): Connor Weiss, Teng Liu, Vimal P. Pandiyan, Yan Cao, Debarshi Mustafi, Joseph Carroll, Kirill Martemyanov, Edward N. Pugh, and Ramkumar Sabesan. Optoretinography in r9ap-bradyopsia reveals the essential role of g-protein signaling in the human cone elongation response. bioRxiv, May 2026. URL: https://doi.org/10.64898/2026.04.28.721497, doi:10.64898/2026.04.28.721497. This article has 1 citations.

14. (hanany2018carrierfrequencyanalysis pages 5-7): Mor Hanany, Gilad Allon, Adva Kimchi, Anat Blumenfeld, Hadas Newman, Eran Pras, Ohad Wormser, Ohad S. Birk, Libe Gradstein, Eyal Banin, Tamar Ben-Yosef, and Dror Sharon. Carrier frequency analysis of mutations causing autosomal-recessive-inherited retinal diseases in the israeli population. European Journal of Human Genetics, 26:1159-1166, Apr 2018. URL: https://doi.org/10.1038/s41431-018-0152-0, doi:10.1038/s41431-018-0152-0. This article has 21 citations and is from a domain leading peer-reviewed journal.

15. (borchert2025multimodalimagingand pages 7-8): Grace A. Borchert, Rachael C. Heath Jeffery, Sian Sperring, Morag Shanks, Jennifer Whitfield, Penny Clouston, Tina Lamey, Jennifer A. Thompson, Danial Roshandel, Enid S. Chelva, Charles Cottriall, Kanmin Xue, Samantha R. De Silva, Jasmina Cehajic-Kapetanovic, Robert E. MacLaren, Terri McLaren, Andrea H Nemeth, Susan M. Downes, and Fred K. Chen. Multimodal imaging and electrophysiological features in bradyopsia associated with homozygous variants (c.895t&gt;c) in regulator of g-protein signaling 9 ( <i>rgs9</i> ). Ophthalmic Genetics, 47:14-21, Sep 2025. URL: https://doi.org/10.1080/13816810.2025.2554660, doi:10.1080/13816810.2025.2554660. This article has 0 citations and is from a peer-reviewed journal.

16. (chen2015rgsproteinregulation pages 5-7): Ching-Kang Jason Chen. Rgs protein regulation of phototransduction. Progress in molecular biology and translational science, 133:31-45, Jan 2015. URL: https://doi.org/10.1016/bs.pmbts.2015.02.004, doi:10.1016/bs.pmbts.2015.02.004. This article has 13 citations and is from a peer-reviewed journal.

17. (kuburas2014photophobiaandabnormally pages 1-2): A. Kuburas, S. Thompson, N. O. Artemyev, R. H. Kardon, and A. F. Russo. Photophobia and abnormally sustained pupil responses in a mouse model of bradyopsia. Investigative ophthalmology & visual science, 55 10:6878-85, Sep 2014. URL: https://doi.org/10.1167/iovs.14-14784, doi:10.1167/iovs.14-14784. This article has 15 citations and is from a domain leading peer-reviewed journal.

18. (aboshiha2015theconedysfunction pages 3-4): Jonathan Aboshiha, Adam M Dubis, Joseph Carroll, Alison J Hardcastle, and Michel Michaelides. The cone dysfunction syndromes: table 1. British Journal of Ophthalmology, 100:115-121, Mar 2015. URL: https://doi.org/10.1136/bjophthalmol-2014-306505, doi:10.1136/bjophthalmol-2014-306505. This article has 210 citations and is from a highest quality peer-reviewed journal.

19. (wong2025monogenicretinaldiseases pages 9-10): Wendy M. Wong and Omar A. Mahroo. Monogenic retinal diseases associated with genes encoding phototransduction proteins: a review. Clinical & Experimental Ophthalmology, 53:260-280, Feb 2025. URL: https://doi.org/10.1111/ceo.14511, doi:10.1111/ceo.14511. This article has 36 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Bradyopsia-deep-research-falcon_artifacts/artifact-00.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 5 |
| Off topic | 0 |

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
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.