---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T18:59:09.685360'
end_time: '2026-12-14T19:03:28.119635'
duration_seconds: 258.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hearing Loss Y-linked 2
  mondo_id: MONDO:0027048
  category: Mendelian
  causal_genes: TBL1Y
  omim_id: OMIM:400047
  synonyms: DFNY2
provider_config:
  trajectory_id: ca46c9a6-2f54-4ff5-a517-236341a0c0b2
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: ca46c9a6-2f54-4ff5-a517-236341a0c0b2
trajectory_id: ca46c9a6-2f54-4ff5-a517-236341a0c0b2
answer_status: successful
citation_count: 14
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 5
  on_topic: 1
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
  - OMIM:400047
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  edison_answer_artifacts: 1
artifacts:
- filename: artifact-00.md
  path: Hearing_Loss_Y-linked_2-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hearing Loss Y-linked 2
- **MONDO ID:** MONDO:0027048 (if available)
- **Causal gene(s):** TBL1Y
- **OMIM:** OMIM:400047
- **Synonyms:** DFNY2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hearing Loss Y-linked 2** covering all of the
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

# Hearing loss, Y-linked 2 (DFNY2): disease-characteristics report

**TBL1Y is the proposed causal gene for hearing loss, Y-linked 2 (DFNY2).** The principal disease-specific evidence is a five-generation Italian family with paternal-line transmission of adult-onset, progressive sensorineural hearing loss and reported benign prostatic hyperplasia (BPH). A segregating TBL1Y missense change, p.Asp69Val, was investigated in human tissue and transfected cells. This is a **single-family association supported by functional experiments**, not a population-level characterization or proof of every proposed clinical mechanism. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 8-9)

**Evidence key.** “Human” denotes observations in the family or human tissue; “in vitro” denotes transfected-cell experiments; “contextual” denotes findings about hearing loss or related proteins that were *not* established in DFNY2. Bibliographic PMIDs and ontology identifiers not verified in the retrieved material are deliberately not supplied. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6, lavorando2024comparingtheroles pages 5-6)

## 1. Disease information and identifiers

DFNY2 is a proposed rare, Y-linked form of late-onset, progressive, bilateral sensorineural hearing loss. In the reported pedigree, BPH and an increased *free-to-total* prostate-specific-antigen (PSA) ratio accompanied hearing loss in examined older men; whether prostate disease is invariably part of DFNY2 remains uncertain. Names used here are **hearing loss, Y-linked 2**, **DFNY2**, and **TBL1Y-associated syndromic hearing loss**. The identifiers **MONDO:0027048** and **OMIM:400047** were supplied with the query; their live database records, exact MONDO label, and any corresponding Orphanet, ICD-10/ICD-11 or MeSH entries were not independently verified. These findings derive from an aggregated published family study and molecular experiments, **not** from an individual electronic health record. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 8-9)

**Primary publication:** Di Stazio M, et al. “TBL1Y: a new gene involved in syndromic hearing loss.” *European Journal of Human Genetics* **27**, 466–474; published online **October 2018**, in the **2019** volume. DOI and article URL: https://doi.org/10.1038/s41431-018-0282-4. A verified PMID was unavailable from the retrieved record. The article describes the molecular finding in its abstract as **“r.206A>T leading to p.Asp69Val”**; this is an RNA-style `r.` notation, and should not silently be entered as a validated genomic HGVS description. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 5-6)

The compact table distinguishes the direct observations from their limitations. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6)

| Item | Observation | Evidence type and limitation |
|---|---|---|
| Hearing loss | Five-generation Italian paternal-line family with bilateral, symmetric, progressive sensorineural hearing loss, ranging from mild to severe and usually beginning at 20–40 years. No vestibular dysfunction was reported. A 17-year-old variant-positive male had a normal audiogram, consistent with age-dependent onset. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 1-2) | Human pedigree, audiologic, and segregation evidence from one family. Exact frequency-specific thresholds and the total number of clinically affected males could not be verified from the available text. |
| Prostate phenotype | Five examined older men had benign prostatic hyperplasia and increased free-to-total PSA ratios of 0.3–0.6, compared with the article’s cited normal range of 0.10–0.18. (stazio2019tbl1yanew pages 2-5) | Human family observation. Cosegregation suggests a syndromic association but does not independently prove that TBL1Y caused the prostate findings. |
| TBL1Y variant and population frequencies | The article reports the missense variant `NM_134259.1:r.206A>T`, producing `p.Asp69Val` and corresponding to `rs199659121`. Paternal-line segregation and Sanger confirmation supported candidacy. Reported frequencies were 0.12% in ESP, 0.04789% in ExAC, and 0.063% in gnomAD. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 6-8) | Germline Y-chromosomal variant. The article primarily uses RNA-level `r.` notation; genomic or coding-DNA HGVS notation requires independent reference-sequence validation. Its population frequency and identification in only one pedigree warrant cautious interpretation of pathogenicity. |
| Cellular and molecular assays | TBL1Y was detected in adult human cochlear inner and outer hair cells, spiral-ganglion neurons, and prostate. In transfected HEK293 cells, Asp69Val preserved mRNA abundance, nuclear localization, and SMRT binding but reduced protein abundance and persistence, increased ubiquitination by more than 40%, and caused proteasome-sensitive loss of transcriptional repression. MG132 restored protein and reporter function, while altered tryptic-peptide patterns supported misfolding. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6) | Human-tissue expression plus in-vitro overexpression, biochemical, and reporter evidence. Ubiquitin–proteasome destabilization is experimentally supported, but the causal chain from cochlear-cell dysfunction to hearing loss and the proposed thyroid-hormone-receptor contribution remain inferred rather than demonstrated in vivo. |
| Data gaps | No independent second DFNY2 family, disease-specific prevalence or incidence estimate, validated modifier or protective factor, natural-history cohort, TBL1Y-specific animal or iPSC model, biomarker, clinical trial, targeted drug, RNA therapy, or gene therapy was identified. No verified PMID or additional ontology CURIE appeared in the retrieved primary-paper text. | This is a negative literature finding, not proof that such evidence does not exist. Only the supplied `MONDO:0027048` identifier should be retained here; HPO, GO, CL, UBERON, HGNC, NCIT, and PMID identifiers should not be fabricated or inferred from memory. |


*Table: Compact summary of findings directly supported by the reported TBL1Y-associated family and functional assays. It distinguishes demonstrated evidence from interpretation and identifies major data gaps.*

## 2. Etiology, risk and protection

**Established association:** The family’s paternal-line segregation and TBL1Y p.Asp69Val functional results implicate a germline Y-chromosome missense allele. Male sex in a Y-bearing lineage and inheritance of that paternal Y chromosome are the relevant *familial* risk indicators; the 17-year-old allele-positive male’s normal hearing demonstrates that a normal adolescent audiogram does not exclude later disease. Neither that observation nor the available pedigree supplies a reliable lifetime penetrance estimate. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5)

**Unknowns:** No DFNY2-specific susceptibility locus beyond the reported TBL1Y allele, modifier gene, protective allele, environmental cause, infection, diet, occupational risk estimate, or quantified gene–environment interaction was established. Noise exposure, ototoxic drugs and age-related hearing loss matter to the *differential diagnosis* and general hearing preservation, but should not be annotated as demonstrated causes—or demonstrated preventers—of this inherited syndrome. The observed BPH association is not itself evidence that PSA causes hearing loss. (stazio2019tbl1yanew pages 8-9, stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 6-8)

## 3. Phenotypes

| Phenotype and type | Observed characteristics | Evidence and annotation caution |
|---|---|---|
| Sensorineural hearing loss; clinical sign and functional impairment | Bilateral, approximately symmetric, progressive; mild to severe; reported onset approximately **20–40 years**. A 17-year-old allele-positive male had normal audiometry. | Human pedigree. No trustworthy population phenotype frequency, precise decibel thresholds or frequency-by-frequency audiogram values could be extracted. Suggested HPO *concepts* requiring identifier verification: bilateral sensorineural hearing impairment, progressive hearing impairment, adult onset. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 1-2) |
| BPH; physical/clinical manifestation | Documented in **five examined older men**: III:4, IV:1, IV:5, IV:7 and IV:9. | Human family association, not an independently proven molecular consequence or generalizable prevalence. Suggested HPO concept: benign prostatic hyperplasia; identifier unverified. (stazio2019tbl1yanew pages 2-5) |
| Elevated free/total PSA **ratio**; laboratory observation | Reported ratios **0.3–0.6**, versus the paper’s stated reference interval **0.10–0.18**, in the five men described above. | Do not substitute “high total PSA”: only the *ratio* and its direction were established in the retrieved evidence. No disease-specific diagnostic cutoff is validated. (stazio2019tbl1yanew pages 2-5) |
| Vestibular dysfunction | **Not reported** among affected relatives. | An observed absence in this family, not an exclusion criterion for all possible future families. (stazio2019tbl1yanew pages 2-5) |

Progressive hearing impairment can interfere with speech understanding, communication and well-being; that consequence is clinically plausible, but **no DFNY2-specific EQ-5D, SF-36, PROMIS or hearing-related quality-of-life scores** were found. A 2024 clinical guideline addresses these consequences in older adults with hearing loss generally, not specifically TBL1Y carriers. No behavioral or neuropsychiatric syndrome was established for DFNY2. (do2024clinicalpracticeguideline pages 1-2, stazio2019tbl1yanew pages 2-5)

## 4. Genetic and molecular information

The reported candidate is **TBL1Y**, the Y-linked homologue of **TBL1X**; TBL1X-associated X-linked deafness and TBL1XR1-associated conditions must **not** be conflated with this TBL1Y-associated disorder. Yan and colleagues characterized TBL1Y independently in 2005, including expression and transcription-reporter differences from related proteins; those data alone did not establish DFNY2. An HGNC identifier and an OMIM *gene* identifier were not verified and should be looked up before database import. (yan2005molecularanalysisof pages 1-2, lavorando2024comparingtheroles pages 5-6)

The family study reports **`NM_134259.1:r.206A>T; p.Asp69Val`**, **rs199659121**. It is a **missense** change on the inherited paternal Y chromosome. The paper reports population frequencies of **0.12% in ESP**, **0.04789% in ExAC**, and **0.063% as a gnomAD minor-allele frequency**; these are quoted historical, resource-specific estimates, not a newly verified present-day gnomAD frequency or estimates of disease prevalence. Carrier phenotype and age were not established for database participants. Sanger-confirmed familial segregation, conservation, predictions and impaired protein stability support pathogenicity, but **a current ClinVar/ClinGen classification and ACMG/AMP evidence-code assessment were not verified**. Do not convert the article’s `r.` notation into a definitive `c.` or genomic coordinate without checking the reference sequence and assembly. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 6-8)

A high-density SNP-array assessment in affected family members reportedly found no explanatory large deletion, insertion or relevant duplication; the proposed lesion is therefore not an established Y-chromosome aneuploidy or pathogenic copy-number change. Another study described TBL1Y haplogroup-associated polymorphisms, including an intronic splice-site change, but did **not** demonstrate that those variants cause this family’s syndrome. No disease-specific somatic variant, independently confirmed modifier, founder effect, epigenetic signature or disease-causing translocation was established. (stazio2019tbl1yanew pages 6-8, yan2005molecularanalysisof pages 1-2)

## 5. Environmental and lifestyle information

There is no verified DFNY2-specific evidence assigning causality to a chemical, radiation exposure, air pollutant, smoking, alcohol, diet, exercise pattern or pathogen; likewise, no intervention has been shown to protect TBL1Y variant carriers from genetically mediated hearing loss. Assess ordinary acquired contributors to hearing impairment *alongside* the genetic diagnosis rather than attributing every threshold change to TBL1Y. No CHEBI identifier for a disease-causing exposure is warranted on the available evidence. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 6-8)

## 6. Mechanism and pathophysiology

**Ordered causal chain.** The distinction between experimentally observed steps and *inferred* tissue-level steps is essential. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6, stazio2019tbl1yanew pages 6-8)

1. **Inherited TBL1Y `r.206A>T`, producing p.Asp69Val, leads to** an altered TBL1Y protein in the affected paternal lineage. **Human genetic observation.** (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5)
2. **The altered protein leads to** reduced protein persistence and increased ubiquitination, consistent with altered folding; misfolding itself is **inferred from biochemical evidence**, not a solved patient-tissue structure. Mutant RNA abundance and cellular localization were not detectably altered in the transfection assays. **In vitro.** (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6)
3. **Increased ubiquitination leads to** enhanced proteasome-sensitive mutant-protein loss and reduced steady-state abundance. Proteasome inhibition with **MG132** restored abundance. **In vitro.** (stazio2019tbl1yanew pages 5-6)
4. **Reduced TBL1Y abundance leads to** impaired repression of a thyroid-response-element transcriptional reporter, despite retained interaction with the **SMRT** corepressor; MG132 rescued reporter repression. **In vitro; this is not a measured patient-cochlea transcriptome.** (stazio2019tbl1yanew pages 5-6)
5. **Inferred auditory branch:** disrupted TBL1Y-dependent transcription in cochlear inner/outer hair cells and/or spiral-ganglion neurons **leads to** impaired auditory function, **resulting in** progressive bilateral sensorineural hearing loss. Human-cell localization and the clinical outcome were observed, but the intervening cell injury, its exact cell of origin and direct in-vivo causal link were **not demonstrated**. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 6-8)
6. **Inferred prostate branch:** altered transcriptional regulation in prostate tissue **may lead to** BPH and the observed free/total PSA-ratio changes. This branch remains **hypothetical**, notwithstanding familial co-occurrence and tissue expression. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 6-8)

**Mechanistic detail and boundaries.** TBL1Y is related to the NCoR/SMRT nuclear transcriptional-corepressor system and thyroid-hormone-receptor-responsive transcription. The 2024 analysis of sex-chromosome homologues emphasizes that **TBL1X** participates in complexes with NCoR/SMRT, HDAC3 and GPS2 and can participate in proteasome-associated corepressor exchange; equivalent activity of **TBL1Y** in the living human cochlea is **not** established. Earlier GAL4-fusion TBL1Y assays and later SMRT-target assays also differed, underscoring assay and cellular-context dependence. No DFNY2-specific demonstration of Wnt, MAPK, mTOR or PI3K–AKT signaling, cell death, inflammation, metabolic remodeling, ion-channel failure, DNA methylation, histone-mark changes, or immune involvement was retrieved. (yan2005molecularanalysisof pages 1-2, lavorando2024comparingtheroles pages 5-6, stazio2019tbl1yanew pages 5-6)

**Evidence-modality inventory:** human pedigree and adult cochlear/prostate expression; transfected-cell qRT-PCR, immunodetection/Western blots, cycloheximide chase, ubiquitination and proteasome-inhibition assays, tryptic-peptide analysis, SMRT interaction and luciferase reporters. No disease-specific single-cell or spatial atlas, patient transcriptomic/proteomic/metabolomic/lipidomic signature, multi-omics study, CRISPR screen or disease-specific GO process identifier was verified. Candidate annotation *concepts*, pending formal lookup, are protein ubiquitination, proteasomal protein catabolism, transcriptional regulation and thyroid-hormone-receptor signaling; the implicated cell *concepts* are cochlear inner/outer hair cells and spiral-ganglion neurons. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6, lavorando2024comparingtheroles pages 5-6)

## 7. Anatomy and localization

The **cochlea** is the observed auditory organ of interest: human-tissue experiments detected TBL1Y in **inner hair cells, outer hair cells and spiral-ganglion neurons**. Which cell population is primarily injured in carriers has not been demonstrated. Hearing loss was **bilateral and symmetric** in the reported family. The **prostate** is the additional implicated organ, with familial BPH and reported adult expression; its causal involvement remains less certain than the hearing phenotype. Affected systems are principally auditory/sensory, with a possible genitourinary manifestation. In transfected cells, mutant and wild-type proteins showed similar nuclear localization; reduced protein abundance, rather than proven relocalization, was the measured abnormality. UBERON, CL and GO cellular-component *identifiers* for these structures and cells were not independently verified and are therefore not assigned. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6)

## 8. Temporal development

Onset in clinically affected relatives was reported at approximately **20–40 years**, rather than at birth. The course was **progressive** and ranged from mild to severe; a 17-year-old allele-positive male had normal hearing at examination. The study does not establish a progression rate in dB/year, formal stages, a maximum attainable severity, remission, a critical therapeutic window or a longitudinal lifetime natural history. Age-dependent ascertainment is particularly important when counseling young male relatives: a normal newborn or adolescent hearing screen does not rule out this reported late-onset phenotype. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5)

## 9. Inheritance and population

Transmission in the reported pedigree followed the **father-to-son Y-chromosome line**; sons inheriting a different father’s Y chromosome should not be treated as carriers on the basis of maternal kinship alone. The observation of an allele-positive, unaffected 17-year-old makes **age-dependent expression** more defensible than an assertion of complete penetrance. Severity varied within the family. No numerical penetrance, anticipation, germline-mosaicism rate, consanguinity contribution, carrier frequency, incidence, prevalence or general-population male:female case ratio can be inferred from one pedigree. Reported cases were from an **Italian family**, not proof of Italian-specific risk or a geographically restricted founder allele. The allele frequencies above are **variant-database frequencies**, not DFNY2 incidence or prevalence. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 8-9, stazio2019tbl1yanew pages 2-5)

## 10. Diagnostics

For a patient with progressive bilateral sensorineural loss, take a **three-generation or longer pedigree**, including father-to-son transmission, and obtain otoscopy, age-appropriate audiometry with air- and bone-conduction thresholds and speech testing; assess competing conductive, asymmetric and acquired causes on their own merits. Ask about prostate symptoms in adult males without using BPH or PSA ratio as a validated DFNY2 diagnostic criterion. Imaging, auditory-brainstem-response testing or other electrophysiology may be selected for standard clinical indications; no disease-specific characteristic CT, MRI, biopsy, histopathology or circulating biomarker was established. A 2024 guideline explicitly recommends an **audiogram** when hearing-loss screening is positive, but its target population is adults aged **50 years and older with age-related hearing loss**, not DFNY2 specifically. (stazio2019tbl1yanew pages 2-5, do2024clinicalpracticeguideline pages 1-2)

When familial findings justify testing, use a laboratory approach that **actually interrogates the Y-chromosome TBL1Y sequence**, validates the reported substitution with an appropriate orthogonal method, and performs paternal-line segregation analysis. Ask the laboratory about Y coverage, paralogous mapping, reference transcript, variant nomenclature and ability to detect structural variants. In the original family, exome sequencing in two men, Sanger confirmation and molecular karyotyping contributed evidence. A negative conventional WES or hearing-loss panel **cannot be assumed** to exclude TBL1Y if Y coverage was not assessed. WGS could address sequence and structural variation more comprehensively, but there is **no measured DFNY2-specific diagnostic yield**. For context only, an unrelated **2025** WGS study found diagnoses in **37/140 hearing-loss families (26%)**; these are **not DFNY2 cases or a DFNY2 sensitivity estimate**. Routine karyotype, FISH, mitochondrial sequencing, repeat-expansion testing, RNA/protein/metabolomic testing and liquid biopsy have no established *specific* DFNY2 diagnostic role. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 6-8, kim2025systematicgeneticassessment pages 1-2, stazio2019tbl1yanew pages 1-2)

The differential includes TBL1X-related X-linked hearing loss and numerous other hereditary or acquired sensorineural disorders. Crucially, **similar gene-family names do not establish the same disorder**. Evaluate relatives at risk by targeted variant testing *only after* the familial variant and its interpretation have been reviewed; repeat hearing assessments are more informative than a single normal test in an adolescent carrier. (yan2005molecularanalysisof pages 1-2, lavorando2024comparingtheroles pages 5-6, stazio2019tbl1yanew pages 1-2)

## 11. Outcome and prognosis

Available evidence supports persistent, progressive auditory disability of variable severity, but **no DFNY2-specific survival curve, mortality excess, life-expectancy estimate, remission frequency, long-term hearing-aid/cochlear-implant outcome, or quantitative quality-of-life measure** was identified. BPH was observed in five examined men, but its penetrance and its effect on prognosis cannot be estimated. Baseline hearing, serial audiograms, speech understanding and functional communication are useful *clinical follow-up measures*, not validated genotype-specific prognostic biomarkers. (stazio2019tbl1yanew pages 2-5, do2024clinicalpracticeguideline pages 1-2)

## 12. Treatment and real-world application

**No intervention was shown to correct TBL1Y-related hearing loss in patients.** Management therefore follows clinical hearing-loss severity and individual communication goals: appropriate hearing aids/amplification, communication strategies and assistive listening technology; consider evaluation for a cochlear implant if hearing and speech understanding remain poor despite appropriate amplification. The **2024** hearing-loss guideline strongly recommends appropriately fitted amplification and cochlear-implant candidacy evaluation for persistent difficulty with poor speech understanding, but its recommendations were developed for **age-related hearing loss**, not tested specifically in DFNY2. No response percentage or DFNY2-specific adverse-event rate should be assigned. Urology evaluation and BPH treatment, if needed, should follow ordinary patient-specific clinical indications rather than an untested DFNY2 protocol. (do2024clinicalpracticeguideline pages 1-2, stazio2019tbl1yanew pages 2-5)

MG132 rescue was a **cell-culture mechanistic experiment**, **not** evidence for administering proteasome inhibitors to patients. No TBL1Y-specific approved drug, pharmacogenomic rule, cochlear surgery outcome study, gene replacement, gene editing, RNA-based therapy, stem-cell intervention, immunotherapy or verified DFNY2 trial/NCT identifier was found in the searched literature and trial results. Investigations of **OTOF** gene therapy or **TBL1XR1** models concern **different genes and conditions** and should not be entered as DFNY2 treatment evidence. NCIT treatment identifiers were not verified; intervention *concepts* for subsequent ontology lookup are hearing aid, cochlear implant, audiologic rehabilitation and genetic counseling. (stazio2019tbl1yanew pages 5-6, lavorando2024comparingtheroles pages 5-6)

## 13. Prevention and counseling

**Primary prevention of the inherited allele:** no vaccine, prophylactic drug or proven protective lifestyle measure prevents its transmission or molecular effect. Prospective family planning and variant-informed genetic counseling are options once the family’s variant has been clinically interpreted. Under ordinary Y transmission, an affected biological father passes his Y chromosome to sons and not to daughters; that rule describes chromosome inheritance, **not** a proven 100% clinical penetrance. No population carrier-screening program for this very rare, incompletely characterized condition was identified. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 8-9)

**Secondary/tertiary prevention:** make audiologic follow-up available to genetically at-risk males despite a normal early audiogram; identify functional hearing difficulties promptly and provide amplification or rehabilitation when indicated. General hearing conservation may reduce additional acquired injury but has **not** been shown to alter TBL1Y-mediated disease. Newborn hearing screening addresses congenital impairment generally and would not necessarily detect the late-onset phenotype observed here. No DFNY2-specific immunization, public-health prophylaxis or validated prenatal screening strategy was identified. (do2024clinicalpracticeguideline pages 1-2, stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 2-5)

## 14. Other species and natural disease

The documented natural DFNY2-like phenotype is **human**—the Italian pedigree; a formal NCBITaxon CURIE was not verified. No naturally occurring TBL1Y p.Asp69Val-associated hearing disorder, susceptible veterinary breed, VBO identifier, zoonotic pathway or cross-species transmission was found. TBL1X/TBL1Y homology supports comparative molecular questions, but **homology does not establish an animal ortholog with the same Y-linked cochlear phenotype**; other-species gene IDs require direct verification. This is an inherited, **noninfectious** condition rather than a zoonosis. (stazio2019tbl1yanew pages 1-2, yan2005molecularanalysisof pages 1-2, lavorando2024comparingtheroles pages 5-6)

## 15. Models and research priorities

**Available disease-relevant experimental system:** transfected **HEK293** cells expressing wild-type or p.Asp69Val TBL1Y for protein-stability, ubiquitination, SMRT-binding and transcription-reporter experiments. Their strength is tractable testing of the **upstream protein defect**; their critical limitation is that they do **not** reproduce mature human cochlear hair cells, spiral-ganglion physiology, progressive hearing loss or BPH. No validated **TBL1Y-DFNY2** knockout/knock-in animal, patient-derived iPSC inner-ear model, organoid, or in-vivo therapeutic rescue was verified. A published mouse model with a **Tbl1xr1** mutation models **Pierpont syndrome**, not DFNY2. (stazio2019tbl1yanew pages 2-5, stazio2019tbl1yanew pages 5-6)

Highest-priority validation work would include independent TBL1Y families and age-stratified segregation; reference-validated Y-sequence and population-frequency analysis; longitudinal audiograms and prostate phenotyping; and disease-relevant cochlear-cell experiments testing whether restoring normal TBL1Y abundance restores auditory-cell function. These are **proposed studies**, not existing applications or established clinical recommendations. The **2024** homolog review specifically highlights limited understanding of TBL1Y compared with TBL1X. (stazio2019tbl1yanew pages 6-8, lavorando2024comparingtheroles pages 5-6, stazio2019tbl1yanew pages 8-9)

### Source and annotation notes

* **Direct primary human/in-vitro source:** Di Stazio et al., online **2018**, print **2019**, https://doi.org/10.1038/s41431-018-0282-4. Exact abstract fragment: **“r.206A>T leading to p.Asp69Val.”** No PMID was verified from retrieved metadata. (stazio2019tbl1yanew pages 1-2)
* **Earlier primary molecular context, not a DFNY2 patient series:** Yan et al., *Journal of Human Genetics*, **April 2005**, https://doi.org/10.1007/s10038-005-0237-9. (yan2005molecularanalysisof pages 1-2)
* **Recent expert interpretation, not independent DFNY2 validation:** Lavorando et al., *Genes & Development*, **July 2024**, https://doi.org/10.1101/gad.351890.124. (lavorando2024comparingtheroles pages 5-6)
* **Recent clinical guidance and sequencing context, not DFNY2 cohorts:** Tsai Do et al., *Otolaryngology–Head and Neck Surgery*, **April 2024**, https://doi.org/10.1002/ohn.750; Kim et al., *Experimental & Molecular Medicine*, **April 2025**, https://doi.org/10.1038/s12276-025-01428-x. The latter’s abstract states: **“Causative variations were identified in 37 of these families, accounting for 26% of the total.”** That quotation refers to its mixed-etiology 140-family cohort, **not** to TBL1Y. (do2024clinicalpracticeguideline pages 1-2, kim2025systematicgeneticassessment pages 1-2)

**Ontology-import safeguard:** MONDO:0027048 and OMIM:400047 are the **query-provided identifiers**, not independently authenticated cross-references in this search. The disease-associated phenotype, process, cell, anatomy and intervention *concepts* above are useful lookup targets, but no HP, GO, CL, UBERON, HGNC, CHEBI, NCIT or NCBITaxon CURIE—or exact official label—was confirmed in the retrieved evidence. They should remain unassigned rather than be guessed; likewise, a PMID should be added only after bibliographic verification. (stazio2019tbl1yanew pages 1-2, stazio2019tbl1yanew pages 5-6)

References

1. (stazio2019tbl1yanew pages 1-2): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

2. (stazio2019tbl1yanew pages 2-5): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

3. (stazio2019tbl1yanew pages 8-9): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

4. (stazio2019tbl1yanew pages 5-6): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

5. (lavorando2024comparingtheroles pages 5-6): Ellen Lavorando, Michael C. Owens, and Kathy Fange Liu. Comparing the roles of sex chromosome-encoded protein homologs in gene regulation. Genes &amp; Development, Jul 2024. URL: https://doi.org/10.1101/gad.351890.124, doi:10.1101/gad.351890.124. This article has 16 citations and is from a highest quality peer-reviewed journal.

6. (stazio2019tbl1yanew pages 6-8): Mariateresa Di Stazio, Chiara Collesi, Diego Vozzi, Wei Liu, Mike Myers, Anna Morgan, Pio Adamo D′Adamo, Giorgia Girotto, Elisa Rubinato, Mauro Giacca, and Paolo Gasparini. Tbl1y: a new gene involved in syndromic hearing loss. European Journal of Human Genetics, 27:466-474, Oct 2018. URL: https://doi.org/10.1038/s41431-018-0282-4, doi:10.1038/s41431-018-0282-4. This article has 27 citations and is from a domain leading peer-reviewed journal.

7. (do2024clinicalpracticeguideline pages 1-2): Betty S. Tsai Do, Matthew L. Bush, Heather M. Weinreich, Seth R. Schwartz, Samantha Anne, Oliver F. Adunka, Kaye Bender, Kristen M. Bold, Michael J. Brenner, Ardeshir Z. Hashmi, Teresa A. Keenan, Ana H. Kim, Denée J. Moore, Carrie L. Nieman, Catherine V. Palmer, Erin J. Ross, Kristen K. Steenerson, Kevin Y. Zhan, Joe Reyes, and Nui Dhepyasuwan. Clinical practice guideline: age-related hearing loss. Otolaryngology–head and neck surgery : official journal of American Academy of Otolaryngology-Head and Neck Surgery, 170 Suppl 2:S1-S54, Apr 2024. URL: https://doi.org/10.1002/ohn.750, doi:10.1002/ohn.750. This article has 115 citations.

8. (yan2005molecularanalysisof pages 1-2): Hong-Tao Yan, Toshikatsu Shinka, Keigo Kinoshita, Youichi Sato, Mayumi Umeno, Gang Chen, Keiko Tsuji, Yukiko Unemi, Xin-Jun Yang, Teruaki Iwamoto, and Yutaka Nakahori. Molecular analysis of tbl1y, a y-linked homologue of tbl1x related with x-linked late-onset sensorineural deafness. Journal of Human Genetics, 50(4):175-181, Apr 2005. URL: https://doi.org/10.1007/s10038-005-0237-9, doi:10.1007/s10038-005-0237-9. This article has 32 citations and is from a peer-reviewed journal.

9. (kim2025systematicgeneticassessment pages 1-2): Jung Ah Kim, Seung Hyun Jang, Sun Yung Joo, Se Jin Kim, Jae Young Choi, Jinsei Jung, and Heon Yung Gee. Systematic genetic assessment of hearing loss using whole-genome sequencing identifies pathogenic variants. Experimental & Molecular Medicine, 57:775-787, Apr 2025. URL: https://doi.org/10.1038/s12276-025-01428-x, doi:10.1038/s12276-025-01428-x. This article has 19 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Hearing_Loss_Y-linked_2-deep-research-falcon_artifacts/artifact-00.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 1 |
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

- `OMIM:400047` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.