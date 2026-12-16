---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:49:01.349834'
end_time: '2026-12-14T13:53:22.564493'
duration_seconds: 261.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tenorio Syndrome
  mondo_id: MONDO:0014553
  category: Genetic
  causal_genes: RNF125
  omim_id: OMIM:616260
  synonyms: TNORS
provider_config:
  trajectory_id: 87cc324f-847d-44a8-84c5-4a90e019c95e
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 87cc324f-847d-44a8-84c5-4a90e019c95e
trajectory_id: 87cc324f-847d-44a8-84c5-4a90e019c95e
answer_status: successful
citation_count: 12
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  service_unreachable: 2
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Tenorio_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Tenorio_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000018 Table 2 presents the clinical features
    of Tenorio syndrome, categorized by frequency (Very Frequent, Frequent, Infrequent,
    and Rare'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tenorio Syndrome
- **MONDO ID:** MONDO:0014553 (if available)
- **Causal gene(s):** RNF125
- **OMIM:** OMIM:616260
- **Synonyms:** TNORS
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tenorio Syndrome** covering all of the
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

# Tenorio syndrome (TNORS): disease-characteristics research report

**Tenorio syndrome is an RNF125-related genetic neurodevelopmental disorder** with frequent macrocephaly, variable developmental and behavioral manifestations, and *nonobligate* generalized overgrowth. The causal gene is **RNF125**, not the similarly named **RNF135** overgrowth gene. The original description selected families for overgrowth; subsequent ascertainment showed that overgrowth is present in fewer than half of reported individuals. Evidence is principally from individual human cases combined into a small disease-level case series, plus experiments in patient cells and recombinant proteins—not a population registry or an electronic-health-record prevalence study. (tenorio2014anewovergrowth pages 1-5, tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

**Principal sources and publication dates.** Tenorio and colleagues, *Human Mutation* **35**, 1436–1441 (2014), https://doi.org/10.1002/humu.22689, described six individuals from four families. Tenorio-Castaño and colleagues, *Clinical Genetics* **100**, 405–411 (published online July 2021), https://doi.org/10.1111/cge.14020, added 14 and tabulated 20 individuals. Barzak and colleagues, *Clinical Genetics* **105**, 254–261 (accepted 8 November 2023; subsequently assigned to volume 105), https://doi.org/10.1111/cge.14457, studied one additional individual with an **ACMG variant of uncertain significance (VUS)**; that individual must not automatically be added to a count of molecularly established cases. Exact PMIDs were not present in the retrieved publication text and are **not supplied here rather than guessed**. The 2021 paper’s prose refers inconsistently to “eighteen cases” and “89%” macrocephaly; its explicit Table 2 and concluding text specify **20 individuals and 17/20, or 85%,** respectively. (tenorio2014anewovergrowth pages 1-5, tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 1-2, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 1. Disease information and identifiers

**Disease name:** Tenorio syndrome; **synonym:** TNORS; historically described as an *RNF125-related overgrowth syndrome*. **MONDO:** MONDO:0014553, and **OMIM phenotype:** 616260, as specified in the disease-identification request; OMIM 616260 is also stated in the 2021 publication. These identifier strings should be retained as the entry’s identity anchors. A distinct, verified disease-specific Orphanet identifier, MeSH descriptor, or ICD-10/ICD-11 code was **not established from the examined sources**; do not assign a nonspecific neurodevelopmental or overgrowth code as though it were a unique TNORS identifier. Disease category: autosomal-dominant genetic disorder with variable expression. (tenorio‐castano2021tenoriosyndromedescription pages 1-2, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

The most useful current clinical definition is **RNF125-associated neurodevelopmental disease with macrocephaly and variable growth, dysmorphic, and inflammatory findings**, rather than obligatory whole-body overgrowth. The 2021 investigators explicitly wrote: “**Not all patients presented with overgrowth**” and described “**a common pattern of neurodevelopmental disease, macrocephaly and/or large forehead**.” This is an expert interpretation based on deeply phenotyped, genetically ascertained patients, not a formally validated diagnostic criterion. (tenorio‐castano2021tenoriosyndromedescription pages 1-2, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

## 2. Etiology, risk, protective factors, and gene–environment interaction

**Established primary cause:** heterozygous RNF125 alterations affecting an E3 ubiquitin ligase. The initial study found three missense substitutions and one **de novo approximately 9-Mb chromosome-18 deletion** containing RNF125 **and numerous other genes**, so the deletion cannot be interpreted as an RNF125-only experiment. It screened 270 selected individuals/families from a Spanish overgrowth registry and identified six affected people in four families; this ascertainment strongly favors overgrowth and cannot yield population incidence. Some substitutions were de novo and others segregated with affected mothers. The 2021 series found variants inherited from an asymptomatic or mildly affected parent in **53% of probands**, making family history informative but an apparently unaffected carrier insufficient to exclude the diagnosis. (tenorio2014anewovergrowth pages 1-5, tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

No validated TNORS-specific **protective allele, modifier gene, susceptibility locus, environmental risk or protective exposure, dietary measure, toxin, occupational exposure, or quantified gene–environment interaction** was identified. Although viral RNA and experimental poly(I:C) stimulate the pathway studied, **viral infection is not an established cause of this congenital syndrome**; the later patient’s first seizure during fever does not establish a syndrome-specific infectious trigger. An additional likely pathogenic **MED13L** variant in one complex case is a plausible *alternative or additional diagnosis*, not a proven RNF125 modifier. Neither sex-specific risk nor an established penetrance percentage can be inferred from these small, selected families. (tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 3. Phenotypes and HPO annotations

The following frequencies are **descriptive proportions in a 20-person published case compilation**, not frequencies among all people with an RNF125 variant. The table reproduces the authors’ stated HPO annotations; the original table image was also inspected. Presentation includes physical signs, neurodevelopmental/behavioral phenotypes, intercurrent clinical manifestations, and the laboratory finding hypoglycemia. (tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 5-6, tenorio‐castano2021tenoriosyndromedescription media ade18109)

| Feature / type | Affected count and percent | HPO ID (tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 5-6) |
|---|---:|---|
| Macrocephaly — physical sign | 17/20 (85%) | HP:0000256 |
| Developmental delay — neurodevelopmental sign | 12/20 (60%) | HP:0001263 |
| Large forehead — craniofacial sign | 12/20 (60%) | HP:0002003 |
| Intellectual disability — neurodevelopmental phenotype | 11/20 (55%) | HP:0001249 |
| Speech delay/problems — neurodevelopmental sign | 10/20 (50%) | HP:0000750 |
| Wide nose — craniofacial sign | 9/20 (45%) | HP:0000445 |
| Behavioral issues — behavioral phenotype | 9/20 (45%) | HP:0000708 |
| Overgrowth — growth abnormality | 9/20 (45%) | HP:0001548 |
| Thick eyebrows — craniofacial sign | 8/20 (40%) | HP:0000574 |
| Anxiety — behavioral symptom | 7/20 (35%) | HP:0000739 |
| Clumsiness — neurologic sign | 7/20 (35%) | HP:0002312 |
| Macroglossia — oral physical sign | 6/20 (30%) | HP:0000158 |
| Pneumonia — respiratory manifestation | 4/20 (20%) | HP:0002090 |
| Autism — neurobehavioral phenotype | 3/20 (15%) | HP:0000717 |
| Hypoglycemia — laboratory abnormality | 3/20 (15%) | HP:0001943 |
| Raynaud phenomenon — vascular sign | 3/20 (15%) | HP:0030880 |
| Seizures — neurologic symptom | 2/20 (10%) | HP:0001250 |
| Hemihypertrophy — asymmetric growth sign | 1/20 (5%) | HP:0001528 |


*Table: Selected clinical features in the 2021 published Tenorio syndrome cohort (N=20); these case-series proportions are not population prevalence estimates. Macrocephaly is reported here as the tabulated 17/20 (85%), rather than the inconsistent 89% stated in the accompanying narrative.*

Additional tabulated findings include **moderate intellectual disability** 6/20, HP:0002342; **mild intellectual disability** 5/20, HP:0001256; feeding-related problems 5/20, HP:0011968; hypertrichosis 5/20, HP:0000998; telecanthus 4/20, HP:0000506; apnea and keratitis each 3/20, HP:0002104 and HP:0000491; and reflux, conjunctivitis, otitis, osteopenia, stomatitis, recurrent aphthous stomatitis, and keratoconjunctivitis each 2/20. Single observations include scoliosis, syncope, cerebral palsy, and hypoinsulinemia. **HP:0000750 is transcribed from the authors’ table for “speech delay/problems”; ontology label–code consistency should be checked against the live HPO release before database ingestion.** Other rare findings should not automatically be designated core manifestations. (tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 5-6)

**Timing, severity, and functioning:** the neurodevelopmental phenotype arises in childhood; intellectual impairment ranges from mild to moderate in the tabulated cohort, and apparently mildly affected transmitting adults occur. In the later VUS case, developmental delay was recognized at age **2**, speech remained limited until about **5**, seizures occurred at ages **6** and **7**, and medically refractory focal seizures began at **11**. This individual had childhood-onset disability, required responsive neurostimulation, and still experienced breakthrough seizures; it is an illustration of potential functional burden, **not** a typical TNORS progression curve. Some reported behavioral manifestations included severe depression, psychotic behavior, or suicidal tendencies, but causal attribution and lifetime psychiatric risks are unquantified. No syndrome-specific EQ-5D, SF-36, PROMIS, or phenotype-specific quality-of-life estimates were reported. (barzak2023anovelrnf125 pages 2-2, tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 3-3)

## 4. Genetic and molecular information

**Gene/protein:** RNF125 encodes a RING-domain E3 ubiquitin ligase, also called **TRAC-1**. The examined papers did not verify an HGNC numeric identifier or RNF125 gene-OMIM identifier, so neither is invented. Using the publication’s reference transcript **NM_017831.4**, published substitutions include **c.47C>G, p.Ser16Cys; c.146G>C, p.Arg49Pro; c.181A>T, p.Ile61Phe; c.336G>A, p.Met112Ile; c.371A>G, p.Asp124Gly; c.472A>G, p.Ile158Val; c.488C>T, p.Ser163Leu; and c.520C>T, p.Arg174Cys**. The 2021 authors summarized **eight missense variants and one entire-gene deletion** among their 20 individuals. Two substitutions fall in the RING region; many others affect zinc-finger regions or intervening sequence. **The paper’s Figure 2 legend says all variants are in the zinc-finger region, but its discussion and domain labels identify RING/interdomain variants; the latter qualification must be preserved.** (tenorio‐castano2021tenoriosyndromedescription pages 5-6, tenorio‐castano2021tenoriosyndromedescription pages 2-4, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

The 2014 substitutions **p.Met112Ile, p.Ser163Leu, and p.Arg174Cys** were absent from 600 local control chromosomes and 350 local control exomes; p.Ser163Leu and p.Arg174Cys each occurred on **1/13,005 chromosomes, approximately 0.0077%**, in the then-used Exome Variant Server, while p.Met112Ile was absent there. The 2021 paper reports database rarity and variant classifications under ACMG rules, but **variant-level contemporary ClinVar consensus and current gnomAD frequencies were not independently confirmed** here; historical absence is not proof of pathogenicity. The initial five sequence-variant carriers showed heterozygous approximately 1:1 allele dosage, without evidence of mosaicism **in the tested samples**. (tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 4-5)

**Recent functional update:** the later proband carried inherited **RNF125 c.670G>C, p.Glu224Gln** in the C-terminal ubiquitin-interacting motif. Its reported gnomAD allele frequency was **1.42 × 10⁻⁵**; it was also present in his mother and sister, who lacked his principal neurodevelopmental, seizure, and cardiac manifestations. Although altered ubiquitin binding was demonstrated, **the publication explicitly classifies the allele as an ACMG VUS**. It therefore should be recorded as a *candidate TNORS-associated functional variant*, **not reclassified as pathogenic solely because it has a biochemical phenotype**. Tested alterations are presumed **constitutional/germline** from familial or blood-derived investigations; a somatic TNORS mechanism has not been established. (barzak2023anovelrnf125 pages 3-3, barzak2023anovelrnf125 pages 1-2)

The multigene 18q deletion constitutes a **structural/CNV finding**, not evidence for a recurrent isolated RNF125 deletion breakpoint or chromosomal syndrome exclusive to RNF125. No TNORS-specific repeat expansion, mitochondrial variant, chromatin signature, independently validated epigenetic mechanism, or confirmed modifier allele was demonstrated. The original investigators performed genome-wide expression and methylation analyses, but these do **not** establish a clinical diagnostic methylation signature. (tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 5. Environmental and infectious information

No toxin, radiation, pollution, smoking, alcohol, diet, occupation, or organism is established as an initiating cause or disease modifier. Double-stranded RNA mimic **poly(I:C)** was an **experimental cellular challenge**, not an exposure reported to cause TNORS. Inflammation and occasional pneumonia appear among clinical findings; the existence of an antiviral biochemical pathway does not by itself demonstrate TNORS-associated immunodeficiency or pathogen-specific susceptibility. Suggested chemical annotation for the *experiment* is **poly(I:C)**, with chemical-ontology identity requiring independent validation before assigning a CHEBI identifier; no disease-specific drug CHEBI annotation is warranted. (tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 4-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain; “inferred” marks steps not established as disease causation:**

1. **Heterozygous RNF125 alteration leads to** reduced RNF125 expression or an altered ubiquitin-binding/E3-ligase function, **depending on variant**; reduced patient-cell RNA was measured for initial cases, whereas the p.Glu224Gln protein retained measured E3 activity. (tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 1-2)
2. **Reduced RNF125-mediated control leads to** impaired termination of RNA-sensor signaling: after poly(I:C), patient B lymphocytes showed roughly **twofold greater RIG-I induction**, and after blocking protein synthesis they retained approximately **50% of RIG-I at 12 hours**, versus near-complete loss in controls. These are measured cellular findings, not direct measurements of brain development. (tenorio2014anewovergrowth pages 5-9)
3. **Impaired RIG-I turnover leads to** increased abundance of RIG-I and related-pathway transcripts **in the tested cells**; RIG-I, MDA5/IFIH1, and IPS1/MAVS transcripts increased, while PI3K–AKT-associated transcripts changed in **both directions**. The original authors proposed—but did not establish—a downstream growth-signaling consequence. (tenorio2014anewovergrowth pages 5-9, tenorio2014anewovergrowth pages 9-12)
4. **Immune branch [inferred for clinical causation]:** sustained dysregulated RIG-I/MDA5–MAVS signaling **may lead to** inflammatory manifestations in susceptible patients. Individual patients had Raynaud-type, ocular, oral, and other inflammatory complaints; a uniform interferon-high signature **was not shown**—of 15 interferon-pathway transcripts tested, IFNA8 and IFNA14 were decreased and the other 13 were not changed in the reported comparison. (tenorio2014anewovergrowth pages 5-9, tenorio2014anewovergrowth pages 9-12)
5. **Development/growth branch [inferred]:** changed ubiquitin-dependent substrate control and possibly altered PI3K–AKT/mTOR-related regulation **may lead to** macrocephaly, variable body overgrowth, and neurodevelopmental differences; the direct cell-type-specific developmental intermediates remain unknown. An updated expert assessment emphasizes that the RNF125-to-growth-signaling connection remains unclear. (tenorio2014anewovergrowth pages 9-12, prawitt2024molecularmechanismsof pages 7-9, tenorio‐castano2021tenoriosyndromedescription pages 6-7)
6. **UIM-variant branch [measured in vitro, downstream inferred]:** p.Glu224Gln **leads to** approximately **threefold less binding** of purified RNF125 ubiquitin-interacting motif to K63-linked ubiquitin chains, **but does not lead to** detectable loss of the tested intrinsic E3 activity or reduced expression in transfected HEK293 cells. A predicted reduction in ubiquitin-dependent substrate recruitment **could lead to** impaired physiological termination of signaling, but this latter link was **not demonstrated in patient cells**. (barzak2023anovelrnf125 pages 3-3, barzak2023anovelrnf125 pages 4-5, barzak2023anovelrnf125 pages 1-2)

**Molecular interpretation and ontology suggestions.** RNF125 participates in protein ubiquitination and innate RNA-sensor regulation; distinguish **K63-linked activating/scaffold ubiquitin chains** from **K48-linked chains associated with proteasomal turnover**. The initial study measured transcriptome changes by expression arrays and RT-qPCR, alongside protein-turnover assays; this does **not** constitute validated metabolomic, lipidomic, single-cell, spatial-transcriptomic, proteomic clinical biomarker, or CRISPR-screen evidence for TNORS. Relevant biological-process annotations to **consider and validate** are **GO:0016567 protein ubiquitination**, **GO:0006955 immune response**, and **GO:0008283 cell population proliferation** as a *hypothesized downstream process*, not an observed cell-proliferation defect. Relevant cellular-component suggestions are **GO:0005829 cytosol**, **GO:0005886 plasma membrane** only when independently localized, and **GO:0005739 mitochondrion** for MAVS-associated signaling **rather than established mitochondrial RNF125 disease pathology**. The primary experimentally assayed human cell population was **B lymphocytes (CL:0000236)**; HEK293 is a transformed cell line, not a validated affected neuronal cell type. Neither a defined neuron subtype nor cell-type-resolved growth-plate mechanism is known. (tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 4-5, barzak2023anovelrnf125 pages 1-2)

## 7. Anatomy and localization

**Observed organ/system associations:** brain/head (macrocephaly, sometimes enlarged ventricles; neurodevelopmental/behavioral manifestations), growth and craniofacial structures, and variably skin/hair, oral tissues, eyes, respiratory and immune/inflammatory systems. Rare congenital cardiac involvement includes pulmonic stenosis in the later **VUS** case; this is not yet an established population-level core feature. An additional case’s cortical atrophy, small corpus callosum, gastrointestinal findings, and gallstones are confounded by a second likely pathogenic **MED13L** variant. Neither consistent laterality nor a stereotyped affected brain region has been demonstrated; the cohort’s **hemihypertrophy in one individual** should not be generalized into a characteristic asymmetric disease pattern. Suggested *site-mapping candidates, pending ontology-version validation*: **UBERON:0000955 brain**, **UBERON:0002113 kidney only if independently indicated—not currently a core site**, **UBERON:0000948 heart** for the later individual, and **UBERON:0002048 lung** for pneumonia. These terms describe *clinical sites*, not proven RNF125-expressing target cells. (tenorio‐castano2021tenoriosyndromedescription pages 4-5, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 8. Temporal development

Presentation is predominantly **congenital/childhood neurodevelopmental**, with congenital head-size or other physical findings and early developmental concerns; severity varies substantially within families. No validated neonatal-to-adult staging scheme, typical age distribution, annual progression rate, expected duration of epilepsy, critical intervention period, remission probability, or age-specific penetrance estimate exists. An adult mildly affected transmitting parent should not be interpreted as late disease onset. The later patient’s progressive imaging changes and persistent epilepsy are **one person’s history**, not evidence of generally progressive TNORS neurodegeneration. (barzak2023anovelrnf125 pages 2-2, tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

## 9. Inheritance and population

The published familial pattern is **autosomal dominant**, with de novo occurrences, inheritance from affected parents, and some apparently unaffected variant-bearing relatives; **variable expressivity and incomplete penetrance are supported**, but neither has a reliable population estimate. For counseling, a confirmed *heterozygous disease-causing* variant in a parent implies the usual **50% transmission probability per pregnancy**, which is a Mendelian transmission probability **not** a 50% chance of a particular phenotype. No evidence establishes anticipation, a founder effect, disease-specific consanguinity association, germline mosaicism rate, ethnic enrichment, geography-specific risk, carrier frequency, sex ratio, or birth incidence. The **20/270** comparison would also be inappropriate as prevalence: those 270 were clinically selected registry participants, and the six patients included affected relatives from four families. (tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

## 10. Diagnostics

**Clinically actionable diagnostic approach, not a validated TNORS-specific guideline:** document head circumference and growth trajectory, developmental and speech assessment, behavioral evaluation, family pedigree, dysmorphology and neurologic examination; then pursue **exome/genome sequencing or a neurodevelopmental/macrocephaly-overgrowth panel including RNF125**, with coverage of exon–intron boundaries and **deletion/duplication analysis**. The 2021 study used exome sequencing and targeted panels, classified findings under ACMG guidance, and emphasized parent-of-origin/segregation analysis. **Chromosomal microarray** can identify larger CNVs: it identified an approximately 9-Mb 18q deletion in the original series and an *uncertain* 16p12.1 duplication in the later case. Sequencing alone should not be assumed to exclude CNVs. If a familial variant is independently classified as pathogenic/likely pathogenic, targeted testing of relatives and reproductive testing become possible; a **VUS is not a confirmed diagnostic or predictive result**. (tenorio2014anewovergrowth pages 5-9, tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

**Phenotype-driven investigations:** cranial imaging if clinically indicated by macrocephaly, possible ventriculomegaly, or seizures; EEG when seizures are suspected; glucose testing if symptomatic hypoglycemia; and targeted inflammatory/autoimmune assessment when clinically warranted. The later proband had brain MRI and extensive prior nondiagnostic Fragile X, Prader–Willi/Angelman methylation, and autism/intellectual-disability-panel testing before trio exome sequencing. The reports do **not** establish a characteristic EEG, imaging signature, enzyme assay, immunologic biomarker, biopsy pathology, metabolic signature, blood protein cutoff, or diagnostic criteria. Karyotyping, FISH, mitochondrial sequencing, repeat-expansion testing, RNA-seq, proteomics, epigenomic profiling, and liquid biopsy are **not TNORS-specific routine tests** on this evidence; standard differential-diagnosis workups may still warrant some of them. (tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

**Differential diagnosis:** NSD1-related Sotos syndrome, EZH2-related Weaver syndrome, DNMT3A-related Tatton–Brown–Rahman syndrome, Beckwith–Wiedemann spectrum, Simpson–Golabi–Behmel syndrome, and **RNF135**-related macrocephaly/overgrowth should be resolved by distinctive features **and molecular findings**, rather than by macrocephaly alone. The 2021 authors note initial misdiagnosis of some RNF125 carriers as other overgrowth disorders. A co-occurring MED13L finding underscores the importance of considering blended diagnoses. (tenorio2014anewovergrowth pages 1-5, tenorio2014anewovergrowth pages 9-12, tenorio‐castano2021tenoriosyndromedescription pages 5-6, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 11. Outcome and prognosis

No robust **life expectancy, survival probability, mortality rate, standardized disability score, treatment-response rate, or validated prognostic biomarker** has been reported for RNF125-related TNORS. Potential morbidity includes developmental and communication impairment, anxiety/behavioral problems, epilepsy in a minority of tabulated patients, and occasional inflammatory or other organ-specific issues. The published 2021 severe psychiatric histories and the later refractory-epilepsy case demonstrate *possible* substantial functional burden but cannot be used to estimate average long-term outcome. No routine neoplasia predisposition or syndrome-specific cancer-surveillance protocol is established by these RNF125 reports; extrapolating tumor risks from unrelated overgrowth syndromes would be inappropriate. (tenorio‐castano2021tenoriosyndromedescription pages 4-5, tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

## 12. Treatment and current real-world implementation

**No RNF125-correcting drug or proven TNORS-specific treatment exists in the examined evidence.** Practical care is *phenotype-directed extrapolation*: developmental/educational support, speech and occupational therapies when indicated, clinical management of seizures and psychiatric symptoms, and evaluation/treatment of documented cardiac, endocrine, ophthalmic, respiratory, or inflammatory disorders. These are suggested individualized interventions, **not TNORS-tested protocols or quantified response rates**. One later individual received antiseizure medications and **responsive neurostimulation at ages 16 and 19**, yet had breakthrough seizures; that experience cannot establish RNS efficacy for RNF125 disease. A 2021 individual underwent cholecystectomy for gallstones but also had a separate MED13L finding; this is treatment of a coincident clinical problem, not molecular therapy. (tenorio‐castano2021tenoriosyndromedescription pages 5-6, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

There is no disease-specific evidence supporting **PI3K/mTOR inhibition, interferon blockade, immunotherapy, gene replacement/editing, RNA therapy, or transplantation** for TNORS; pathway changes alone are not a treatment indication. No TNORS-specific pharmacogenomic rule, combination-treatment algorithm, adverse-event rate, or treatment-response rate was established. Queries of ClinicalTrials.gov by disease name and RNF125 did **not identify a disease-specific registered trial**; this is a search result, not proof none exists anywhere. Suggested **NCIT intervention concepts**, with exact NCIT codes to verify before ingestion, are *Genetic Counseling*, *Speech Therapy*, *Occupational Therapy*, *Antiepileptic Drug Therapy*, and *Responsive Neurostimulation*; these represent **general clinical interventions**, not approved TNORS-specific therapies. (barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 5-6, Clinical Trial Search: 9764f31db154, Clinical Trial Search: f80e5f7bb474)

## 13. Prevention and screening

Because pathogenic constitutional variants are the established cause, there is **no demonstrated diet, vaccine, medication, or environmental intervention that prevents the syndrome**. Primary prevention in a reproductive context may include *optional*, informed counseling and, once a familial **pathogenic/likely pathogenic** variant is confirmed, discussion of prenatal or preimplantation genetic testing; this is a reproductive option, not prevention of expression in a carrier. Secondary prevention consists of early recognition of developmental, seizure, hearing/speech, and other *individual* needs and tailored assessment of relatives. Tertiary prevention means avoiding complications through standard management of each documented manifestation; neither syndrome-specific surveillance intervals nor evidence of benefit from prophylactic immune treatment is available. Routine immunizations apply under ordinary clinical guidance; there is **no TNORS-specific vaccine strategy** or validated newborn/population screening program in these sources. **Do not use p.Glu224Gln VUS for predictive family screening.** (barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4, tenorio‐castano2021tenoriosyndromedescription pages 5-6)

## 14. Other species and natural disease

The reported natural TNORS phenotype is **human (NCBI Taxonomy: 9606)**. No verified naturally occurring RNF125-ortholog disease, companion-animal breed association/VBO code, veterinary prevalence, or cross-species transmission was established in the examined literature. This inherited syndrome is **not zoonotic**. Cross-species conservation of relevant protein domains was used in the original pathogenicity argument, but sequence conservation is not proof that a given animal develops the human syndrome; no unverified ortholog gene IDs or breed identifiers should be populated. (tenorio2014anewovergrowth pages 5-9, tenorio2014anewovergrowth pages 9-12)

## 15. Model organisms and experimental systems

**Direct disease-relevant models:** patient-derived human B cells assessed after poly(I:C) activation and cycloheximide blockade of protein synthesis; the subsequent report describes patient-derived fibroblast assays. These test RNA-sensor abundance/turnover, **not organismal overgrowth or human neuronal phenotype reproduction**. The 2023 investigators used transfected **human HEK293 cells** to compare RNF125 protein abundance, purified proteins and multi-turnover E3 reactions to assess ligase activity, and an isolated **RNF125 residues 196–232 GST fusion** plus labeled K63-linked ubiquitin to measure binding. Wild-type and p.Glu224Gln proteins had similar expression and E3 activity, whereas the variant UIM bound approximately threefold less ubiquitin chain. These assays are useful for variant-mechanism investigation but do not independently resolve VUS clinical classification. (barzak2023anovelrnf125 pages 4-5, tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 3-3, tenorio‐castano2021tenoriosyndromedescription pages 2-4)

The original paper discussed **RNF135 knockout mice and RIG-I-deficient mice**, which concern *other genes* and **must not be entered as RNF125/Tenorio syndrome animal models**. No experimentally validated **Rnf125 heterozygous knock-in/knockout animal reproducing the syndrome**, relevant breed model, iPSC-derived neuron, organoid, zebrafish model, single-cell atlas, or comparative pathology outcome was established in the inspected reports. MGI/IMPC and other organism databases would be appropriate places to check future RNF125 alleles, but their existence and phenotypic fidelity should not be inferred here. (tenorio2014anewovergrowth pages 9-12, barzak2023anovelrnf125 pages 1-2)

### Evidence and knowledge-base interpretation

A useful exact primary-literature abstract quotation is the original 2014 description: “**We identified one de novo deletion and three missense mutations in RNF125 in six patients from 4 families**”; the authors described RIG-I/PI3K–AKT/interferon signaling as “**putative final effectors**,” not a fully proven growth mechanism. The 2023 abstract provides the crucial qualification for variant curation: “**While the E3 ligase activity of this RNF125 variant is retained, it has an impaired ability to interact with lysine 63-linked ubiquitin chains**.” Clinical claims above are supported by **human case evidence**, turnover/transcript findings by **patient-derived-cell evidence**, UIM findings by **recombinant/in-vitro and transfected-cell evidence**, and developmental pathway connections remain **inference**. For database fields without substantiation—population prevalence, survival, disease-specific drug efficacy, protective factors, confirmed disease-model animals, and unique unverified ontology mappings—record **unknown/not established**, rather than zero or absent. (tenorio2014anewovergrowth pages 1-5, tenorio2014anewovergrowth pages 5-9, barzak2023anovelrnf125 pages 1-2, tenorio‐castano2021tenoriosyndromedescription pages 6-7)

References

1. (tenorio2014anewovergrowth pages 1-5): Jair Tenorio, Alicia Mansilla, María Valencia, Víctor Martínez-Glez, Valeria Romanelli, Pedro Arias, Nerea Castrejón, Fernando Poletta, Encarna Guillén-Navarro, Gema Gordo, Elena Mansilla, Fé García-Santiago, Isabel González-Casado, Elena Vallespín, María Palomares, María A. Mori, Fernando Santos-Simarro, Sixto García-Miñaur, Luis Fernández, Rocío Mena, Sara Benito-Sanz, Ángela del Pozo, Juan Carlos Silla, Kristina Ibañez, Eduardo López-Granados, Alex Martín-Trujillo, David Montaner, Karen E. Heath, Ángel Campos-Barros, Joaquín Dopazo, Julián Nevado, David Monk, Víctor L. Ruiz-Pérez, and Pablo Lapunzina. A new overgrowth syndrome is due to mutations in rnf125. Human Mutation, 35:1436-1441, Dec 2014. URL: https://doi.org/10.1002/humu.22689, doi:10.1002/humu.22689. This article has 38 citations and is from a domain leading peer-reviewed journal.

2. (tenorio‐castano2021tenoriosyndromedescription pages 4-5): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

3. (tenorio‐castano2021tenoriosyndromedescription pages 2-4): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

4. (tenorio‐castano2021tenoriosyndromedescription pages 5-6): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

5. (barzak2023anovelrnf125 pages 1-2): Fareeda M. Barzak, Anita Lu, Alexa R. Geltzeiler, Elizabeth C. Ledgerwood, Wendy K. Chung, and Catherine L. Day. A novel rnf125 variant associated with tenorio syndrome alters ubiquitin chain binding. Clinical Genetics, 105:254-261, Nov 2023. URL: https://doi.org/10.1111/cge.14457, doi:10.1111/cge.14457. This article has 1 citations and is from a peer-reviewed journal.

6. (tenorio‐castano2021tenoriosyndromedescription pages 6-7): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

7. (tenorio‐castano2021tenoriosyndromedescription pages 1-2): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

8. (tenorio2014anewovergrowth pages 5-9): Jair Tenorio, Alicia Mansilla, María Valencia, Víctor Martínez-Glez, Valeria Romanelli, Pedro Arias, Nerea Castrejón, Fernando Poletta, Encarna Guillén-Navarro, Gema Gordo, Elena Mansilla, Fé García-Santiago, Isabel González-Casado, Elena Vallespín, María Palomares, María A. Mori, Fernando Santos-Simarro, Sixto García-Miñaur, Luis Fernández, Rocío Mena, Sara Benito-Sanz, Ángela del Pozo, Juan Carlos Silla, Kristina Ibañez, Eduardo López-Granados, Alex Martín-Trujillo, David Montaner, Karen E. Heath, Ángel Campos-Barros, Joaquín Dopazo, Julián Nevado, David Monk, Víctor L. Ruiz-Pérez, and Pablo Lapunzina. A new overgrowth syndrome is due to mutations in rnf125. Human Mutation, 35:1436-1441, Dec 2014. URL: https://doi.org/10.1002/humu.22689, doi:10.1002/humu.22689. This article has 38 citations and is from a domain leading peer-reviewed journal.

9. (barzak2023anovelrnf125 pages 3-3): Fareeda M. Barzak, Anita Lu, Alexa R. Geltzeiler, Elizabeth C. Ledgerwood, Wendy K. Chung, and Catherine L. Day. A novel rnf125 variant associated with tenorio syndrome alters ubiquitin chain binding. Clinical Genetics, 105:254-261, Nov 2023. URL: https://doi.org/10.1111/cge.14457, doi:10.1111/cge.14457. This article has 1 citations and is from a peer-reviewed journal.

10. (tenorio‐castano2021tenoriosyndromedescription media ade18109): Jair Antonio Tenorio‐Castaño, Pedro Arias, Alberto Fernández‐Jaén, Guillermo Lay‐Son, Gloria Bueno‐Lozano, Allan Bayat, Laurence Faivre, Natalia Gallego, Sergio Ramos, Kameryn M. Butler, Chantal Morel, Stasia Hadjiyannakis, James Lespinasse, Frederic Tran‐Mau‐Them, Fernando Santos‐Simarro, Lucile Pinson, Antonio Federico Martínez‐Monseny, María del Mar O'Callaghan Cord, Sara Álvarez, Elliot S. Stolerman, Camerun Washington, Feliciano J. Ramos, The S. O. G. R. I. Consortium, and Pablo Lapunzina. Tenorio syndrome: description of 14 novel cases and review of the clinical and molecular features. Jul 2021. URL: https://doi.org/10.1111/cge.14020, doi:10.1111/cge.14020. This article has 4 citations and is from a peer-reviewed journal.

11. (barzak2023anovelrnf125 pages 2-2): Fareeda M. Barzak, Anita Lu, Alexa R. Geltzeiler, Elizabeth C. Ledgerwood, Wendy K. Chung, and Catherine L. Day. A novel rnf125 variant associated with tenorio syndrome alters ubiquitin chain binding. Clinical Genetics, 105:254-261, Nov 2023. URL: https://doi.org/10.1111/cge.14457, doi:10.1111/cge.14457. This article has 1 citations and is from a peer-reviewed journal.

12. (tenorio2014anewovergrowth pages 9-12): Jair Tenorio, Alicia Mansilla, María Valencia, Víctor Martínez-Glez, Valeria Romanelli, Pedro Arias, Nerea Castrejón, Fernando Poletta, Encarna Guillén-Navarro, Gema Gordo, Elena Mansilla, Fé García-Santiago, Isabel González-Casado, Elena Vallespín, María Palomares, María A. Mori, Fernando Santos-Simarro, Sixto García-Miñaur, Luis Fernández, Rocío Mena, Sara Benito-Sanz, Ángela del Pozo, Juan Carlos Silla, Kristina Ibañez, Eduardo López-Granados, Alex Martín-Trujillo, David Montaner, Karen E. Heath, Ángel Campos-Barros, Joaquín Dopazo, Julián Nevado, David Monk, Víctor L. Ruiz-Pérez, and Pablo Lapunzina. A new overgrowth syndrome is due to mutations in rnf125. Human Mutation, 35:1436-1441, Dec 2014. URL: https://doi.org/10.1002/humu.22689, doi:10.1002/humu.22689. This article has 38 citations and is from a domain leading peer-reviewed journal.

13. (prawitt2024molecularmechanismsof pages 7-9): Dirk Prawitt and Thomas Eggermann. Molecular mechanisms of human overgrowth and use of omics in its diagnostics: chances and challenges. Frontiers in Genetics, Jun 2024. URL: https://doi.org/10.3389/fgene.2024.1382371, doi:10.3389/fgene.2024.1382371. This article has 6 citations and is from a peer-reviewed journal.

14. (barzak2023anovelrnf125 pages 4-5): Fareeda M. Barzak, Anita Lu, Alexa R. Geltzeiler, Elizabeth C. Ledgerwood, Wendy K. Chung, and Catherine L. Day. A novel rnf125 variant associated with tenorio syndrome alters ubiquitin chain binding. Clinical Genetics, 105:254-261, Nov 2023. URL: https://doi.org/10.1111/cge.14457, doi:10.1111/cge.14457. This article has 1 citations and is from a peer-reviewed journal.

15. (Clinical Trial Search: 9764f31db154): Clinical Trials Search via ClinicalTrials.gov: AREA[Condition]"Tenorio Syndrome"

16. (Clinical Trial Search: f80e5f7bb474): Clinical Trials Search via ClinicalTrials.gov: "Tenorio syndrome" OR (RNF125 AND overgrowth)

## Artifacts

- [Edison artifact artifact-00](Tenorio_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000018 Table 2 presents the clinical features of Tenorio syndrome, categorized by frequency (Very Frequent, Frequent, Infrequent, and Rare](Tenorio_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0030880` (1 mention)
- `HP:0001250` (1 mention)

35 of 37 terms resolved to a current term; the rest could not be looked up either way.