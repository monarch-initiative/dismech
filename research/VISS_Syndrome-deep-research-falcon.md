---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:03:47.431637'
end_time: '2026-12-12T09:09:19.512426'
duration_seconds: 332.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: VISS Syndrome
  mondo_id: MONDO:0859177
  category: Mendelian
  causal_genes: IPO8
  omim_id: OMIM:619472
  synonyms: IPO8-related Loeys-Dietz syndrome
provider_config:
  trajectory_id: 7c8a28ab-4964-4b46-8dc4-8a3f43b25639
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 7c8a28ab-4964-4b46-8dc4-8a3f43b25639
trajectory_id: 7c8a28ab-4964-4b46-8dc4-8a3f43b25639
answer_status: successful
citation_count: 23
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:619472
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  edison_answer_artifacts: 1
artifacts:
- filename: artifact-00.md
  path: VISS_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** VISS Syndrome
- **MONDO ID:** MONDO:0859177 (if available)
- **Causal gene(s):** IPO8
- **OMIM:** OMIM:619472
- **Synonyms:** IPO8-related Loeys-Dietz syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **VISS Syndrome** covering all of the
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

# VISS syndrome: disease-characteristics research report

**VISS syndrome is an autosomal-recessive connective-tissue and vascular disorder caused by biallelic pathogenic variants in *IPO8*, which encodes the nuclear-transport protein importin 8.** It combines early-onset aortic disease with skeletal, craniofacial, developmental and, in some individuals, allergic or inflammatory manifestations. The name “IPO8-related Loeys–Dietz syndrome” describes substantial phenotypic overlap; it must not be mistaken for the usually autosomal-dominant disorders caused by *TGFBR1*, *TGFBR2*, *SMAD2*, *SMAD3*, *TGFB2* or *TGFB3*. The strongest disease-specific evidence remains two separately ascertained discovery studies published in 2021. (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 1-2, maccarrick2026loeysdietzsyndrome2026 pages 1-3)

**Evidence key.** “Human” denotes findings in affected individuals; “mouse,” “zebrafish” and “in vitro” identify experimental evidence. Recommendations adapted from broader Loeys–Dietz syndrome (LDS) guidance are explicitly identified as **extrapolation**, not demonstrated IPO8-specific benefits. Phenotype fractions below describe small, selected case series, **not** population frequencies. An ontology identifier is supplied only where it was provided in the question or verified in the examined material; unverified HP, GO, CL, UBERON, CHEBI, HGNC and NCIT identifiers are deliberately not invented. (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 1-2, isselbacher20232022accahaguideline pages 34-35, isselbacher20232022accahaguideline pages 35-37)

## 1. Disease information and evidence provenance

The supplied identifiers are **MONDO:0859177 (VISS syndrome)** and **OMIM:619472**; the primary paper separately identifies the *IPO8* **gene** as MIM **605600**, which should not be confused with the disease entry. Descriptive names include VISS syndrome, IPO8-related Loeys–Dietz syndrome, IPO8-related syndromic thoracic aortic aneurysm and IPO8 deficiency. The supplied MONDO mapping was not independently verified against a live ontology record in the available sources. No distinct, verified Orphanet, ICD-10, ICD-11 or MeSH identifier was established; a general aortic-aneurysm code would not be a VISS-specific code. The evidence derives from published, aggregated research cohorts whose investigators examined individual patients—not a population EHR extract or representative disease registry. (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 1-2)

Van Gucht and colleagues described **seven individuals from six families**; Ziegler and colleagues described **12 individuals from nine families**. The latter explicitly called the former “seven additional IPO8-deficient individuals.” Thus **19 reported individuals across these discovery reports** is a reasonable description of their published samples, not an estimate of all diagnosed people today. Their respective sources are *American Journal of Human Genetics* 108:1115–1125 and 108:1126–1137, published **3 June 2021**, with online publication reported **18 May 2021** for the Ziegler article: https://doi.org/10.1016/j.ajhg.2021.04.019 and https://doi.org/10.1016/j.ajhg.2021.04.020. PMID numbers could not be verified from the accessible texts and are therefore not supplied. (gucht2021ahumanimportinβrelated pages 1-2, ziegler2021biallelicvariantsin pages 1-2, ziegler2021biallelicvariantsin pages 10-11)

**Exact primary-abstract excerpts:** Van Gucht and colleagues: “Seven individuals from six unrelated families showed a consistent phenotype with early-onset TAA, motor developmental delay, connective tissue findings, and craniofacial dysmorphic features.” Ziegler and colleagues: “Here, we report 12 individuals with bi-allelic loss-of-function variants in IPO8” presenting with cardiovascular, joint, developmental and immune features. These statements are from primary human reports, not a mechanistic proof that every patient has every manifestation. (gucht2021ahumanimportinβrelated pages 1-2, ziegler2021biallelicvariantsin pages 1-2)

## 2. Etiology, risk, protection and gene–environment interactions

**Cause:** Inherited, germline, biallelic *IPO8* dysfunction is the demonstrated cause. The observed alleles include truncating, splice-altering and functionally supported missense variants. Unaffected heterozygous family members and segregation of two disease alleles support recessive transmission; a single heterozygous variant alone does **not** establish VISS syndrome. Consanguinity is documented in some discovery pedigrees and can increase the probability of homozygosity, but is not required: compound-heterozygous patients were also identified. (gucht2021ahumanimportinβrelated pages 2-3, ziegler2021biallelicvariantsin pages 5-7, gucht2021ahumanimportinβrelated pages 3-4)

**Risk factors and modifiers:** Having two pathogenic alleles is the established genetic risk. Family history permits targeted assessment; no validated additional susceptibility locus, modifier allele or genetically protective variant was identified. No toxin, infection, nutritional deficiency or lifestyle factor is established as causing VISS syndrome or preventing its occurrence. Hypertension, exertional blood-pressure surges and pregnancy merit consideration as possible *complication* modifiers by analogy with inherited aortopathies, but their quantitative interaction with *IPO8* has not been measured. Accordingly, counseling to control blood pressure and avoid dangerous exertion is risk management, **not primary prevention of the genotype**. (gucht2021ahumanimportinβrelated pages 2-3, isselbacher20232022accahaguideline pages 35-37, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

## 3. Phenotypes, onset, frequency and functional impact

The clearest case-series comparisons follow. Denominators differ across papers and some investigations were incomplete; absence of a recorded feature must not automatically be interpreted as a normal examination. (ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 4-6)

| Phenotype | Van Gucht et al. 2021 — 7 individuals / 6 families | Ziegler et al. 2021 — 12 individuals / 9 families |
|---|---:|---:|
| Aortic/vascular aneurysm or dilation | Aortic-root and/or ascending-aortic aneurysm: **6/7**; no dissection reported (gucht2021ahumanimportinβrelated pages 1-2) | Aortic dilation: **11/12**; diffuse multiterritory aneurysms in the two oldest siblings (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 7-9) |
| Structural heart defects | **7/7** had ASD, VSD, and/or PDA (gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 4-6) | **7/12** (ziegler2021biallelicvariantsin pages 3-4) |
| Joint hypermobility/hyperlaxity | **7/7** (gucht2021ahumanimportinβrelated pages 1-2) | **11/12**, often with recurrent dislocations (ziegler2021biallelicvariantsin pages 2-3) |
| Scoliosis | **3/7** (gucht2021ahumanimportinβrelated pages 1-2) | **9/12** (ziegler2021biallelicvariantsin pages 2-3) |
| Craniofacial abnormalities | Individual features: frontal bossing **6/7**, hypertelorism **6/7**, retrognathia **6/7**, dolichocephaly **5/7**, ptosis **4/7**, cleft palate/bifid uvula **3/7** (gucht2021ahumanimportinβrelated pages 1-2) | Facial dysmorphism **10/12** (ziegler2021biallelicvariantsin pages 2-3) |
| Developmental/neuromuscular involvement | Hypotonia **7/7** and developmental delay **7/7** (gucht2021ahumanimportinβrelated pages 1-2) | Delayed motor milestones **7/12**; intellectual disability **4/12** (ziegler2021biallelicvariantsin pages 2-3) |
| Hernia | Umbilical and/or inguinal hernia **5/7** (gucht2021ahumanimportinβrelated pages 1-2) | Hernia not separately quantified; skin hyperextensibility and/or hernia **11/12** (ziegler2021biallelicvariantsin pages 2-3) |
| Myopia | **NR** | **8/12**; retinal detachment in 2 and early cataract in 2 (ziegler2021biallelicvariantsin pages 2-3) |
| Allergic/inflammatory disease | **NR** | **6/12**; some also had hyper-IgE, hyper-IgG, hypo-IgA, or hypereosinophilia (ziegler2021biallelicvariantsin pages 2-3) |
| Interpretation and source | Small, phenotype-selected discovery cohort; frequencies are **not population prevalence**. DOI: [10.1016/j.ajhg.2021.04.019](https://doi.org/10.1016/j.ajhg.2021.04.019) (gucht2021ahumanimportinβrelated pages 1-2) | Small, phenotype-selected discovery cohort; frequencies are **not population prevalence**. DOI: [10.1016/j.ajhg.2021.04.020](https://doi.org/10.1016/j.ajhg.2021.04.020) (ziegler2021biallelicvariantsin pages 1-2) |


*Table: Comparison of directly reported phenotype counts in the two independent 2021 IPO8 discovery cohorts. NR indicates that the publication did not separately quantify the requested phenotype; these ascertainment-biased samples cannot establish population prevalence.*

**Vascular and cardiac signs.** Aortic-root/ascending-aortic dilation is often detectable in childhood: the youngest Ziegler case had dilation before one year, and Van Gucht reported detection as early as **1 year 8 months**. Aortic involvement is potentially progressive rather than a one-time congenital measurement. The two oldest Ziegler siblings, assessed first at **59 and 53 years**, had multiterritory aneurysms involving abdominal, iliac, coronary and renal arteries, with thoracic involvement in one. Arterial tortuosity occurred in **4/12** Ziegler patients; Van Gucht reported it in two but noted that head-to-pelvis imaging had not been completed in every patient. Congenital septal defects and patent ductus arteriosus are structural findings rather than laboratory abnormalities. Aortic disease can necessitate continuing imaging and potentially major surgery; the reports do not quantify its patient-reported quality-of-life burden. Candidate phenotype labels for subsequent verified HPO mapping: aortic aneurysm/dilation, arterial tortuosity, atrial septal defect, ventricular septal defect and patent ductus arteriosus. (ziegler2021biallelicvariantsin pages 1-2, ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 4-6)

**Connective tissue, development, eyes and lungs.** Joint laxity, recurrent dislocation, scoliosis, pectus deformity, arachnodactyly, flat feet/clubfoot, hernia, skin hyperextensibility and craniofacial differences occur with variable severity. Delayed motor milestones and hypotonia can affect mobility, while intellectual disability is less consistent; notably, one Van Gucht patient with learning difficulties also had a **19q13.41 duplication** and a family history of learning disability, limiting attribution to *IPO8* alone. In the Ziegler cohort, **myopia occurred in 8/12**, with retinal detachment in two and early cataract in two; **ectopia lentis was not observed**. Two older siblings had recurrent spontaneous pneumothorax, and emphysema was seen in **three** people. Recurrent dislocations, ocular complications and lung disease plausibly affect daily functioning, but syndrome-specific EQ-5D, SF-36 and PROMIS measurements are unavailable. Candidate labels for verified HPO mapping include joint hypermobility, scoliosis, arachnodactyly, motor delay, hypotonia, myopia, retinal detachment, spontaneous pneumothorax and emphysema. (ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 4-6)

**Immune, gastrointestinal and biochemical findings.** Six of 12 Ziegler patients had allergic or inflammatory manifestations, including reported asthma, eczema and intestinal inflammation in individual cases; examples include colitis, dysimmune gastroenterocolitis and celiac disease/gastritis. Some investigated individuals had **increased IgE or IgG, decreased IgA, or eosinophilia**. These are possible laboratory abnormalities, not universal diagnostic biomarkers; assay-specific reference intervals and standardized frequencies for each analyte were not established. A proposed connection to altered TGF-β-dependent immune regulation is biologically plausible but has not been demonstrated cell by cell in human VISS tissues. Candidate labels for verified HPO mapping include eczema, asthma, colitis, elevated serum IgE, IgA deficiency and eosinophilia. (ziegler2021biallelicvariantsin pages 2-3, ziegler2021biallelicvariantsin pages 3-4, ziegler2021biallelicvariantsin pages 4-5)

**Renal/urogenital findings** include isolated descriptions of renal cyst, hydronephrosis or ureteral abnormalities; their penetrance and mechanism remain uncertain. Candidate labels require case-level confirmation before HPO assignment. Severity and timing vary markedly by feature; no defensible population-level frequency or comprehensive per-phenotype quality-of-life score exists. (ziegler2021biallelicvariantsin pages 4-5, ziegler2021biallelicvariantsin pages 2-3)

## 4. Genetic and molecular information

*IPO8* is on **chromosome 12** and was analyzed against transcript **NM_006390.3** in the discovery papers. Its product is a **1,037-amino-acid** importin-β-family transport receptor with an N-terminal importin domain, HEAT-repeat-containing region and RanGTP-associated transport function. Van Gucht deposited variant records **SCV001547250–SCV001547257** and Ziegler **SCV001571677–SCV001571687** in ClinVar. These are submission identifiers: their existence does not establish a uniform current ClinVar review status or permit assigning a freshly verified ACMG classification to every allele. An HGNC numeric identifier was not verified and is omitted. (ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 7-9, ziegler2021biallelicvariantsin pages 9-10, ziegler2021biallelicvariantsin pages 5-7)

**Illustrative patient alleles, with transcript NM_006390.3:** Van Gucht reported homozygous **c.1420C>T, p.Arg474\*** and **c.776G>A, p.Trp259\***; a compound-heterozygous **c.[770_777delTATGGTGG];[1000dupG]** genotype; and a splice/frameshift pair **c.[1428+5G>A];[2597_2601delTTTTC]**. Ziegler reported **c.262G>A, p.Asp88Asn**; **c.2407C>T, p.Arg803\***; **c.2500C>T, p.Arg834Trp**; **c.2695+3_2695+7delAAAGT**; and compound-heterozygous frameshift/splice or frameshift/missense combinations. These are representative, not a complete clinically reclassified variant list. Protein was absent on immunoblot in tested Van Gucht patient fibroblasts and markedly reduced in tested Ziegler fibroblasts or B-cell lines, including two missense-genotype cases. Splice testing demonstrated exon skipping or abnormal splicing for particular alleles. These findings support **loss of function**, not a demonstrated gain-of-function or dominant-negative mechanism. (gucht2021ahumanimportinβrelated pages 2-3, ziegler2021biallelicvariantsin pages 5-7, gucht2021ahumanimportinβrelated pages 3-4)

**Population data at publication:** Van Gucht found one reported frameshift allele once in **250,920 gnomAD alleles**, with the others absent from the version examined. In Ziegler’s reported table, example heterozygous frequencies were approximately **3.98 × 10⁻⁶** for p.Arg803\*, **4.03 × 10⁻⁶** for p.Arg834Trp and **1.06 × 10⁻⁵** for p.Leu760Profs\*10; no homozygotes were listed for those examples. These historical database counts are not updated carrier-frequency estimates and must not substitute for current variant-level verification. (gucht2021ahumanimportinβrelated pages 2-3, ziegler2021biallelicvariantsin pages 5-7)

No reproducible disease-specific modifier gene, methylation signature, pathogenic large chromosomal rearrangement, somatic driver or repeat expansion is established. The single 19q13.41 duplication mentioned above is a potential *confounder in one patient*, not a proven causal VISS lesion. (gucht2021ahumanimportinβrelated pages 4-6)

## 5. Environmental, lifestyle and infectious information

No infectious agent, environmental exposure, occupation, radiation exposure or dietary pattern causes this inherited disorder. Smoking cessation, conventional cardiovascular risk-factor management and individually safe activity can reasonably reduce avoidable vascular stress, but no IPO8-specific gene–environment association or preventive effect size has been established. The 2026 expert LDS primer advises avoiding smoking and considering exercise intensity against the individual vascular and joint phenotype; those recommendations are **extrapolated** to VISS. (gucht2021ahumanimportinβrelated pages 2-3, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

## 6. Mechanism and pathophysiology

**Ordered causal chain; evidence level stated at each branch:** (ziegler2021biallelicvariantsin pages 1-2, ziegler2021biallelicvariantsin pages 7-9, gucht2021ahumanimportinβrelated pages 1-2, ziegler2021biallelicvariantsin pages 9-10, gucht2021ahumanimportinβrelated pages 6-7)

1. **Biallelic germline *IPO8* damaging variants lead to reduced or absent importin 8**; this is demonstrated in tested patient-derived cells. (gucht2021ahumanimportinβrelated pages 2-3, ziegler2021biallelicvariantsin pages 5-7)
2. **Loss of importin-8 transport capacity leads to abnormal nuclear handling of signaling cargo**; reduced nuclear phosphorylated SMAD1/5/9 is demonstrated in *maternal–zygotic zebrafish embryos*, whereas precisely which cargo initiates disease in each human tissue remains **inferred**. (ziegler2021biallelicvariantsin pages 7-9, ziegler2021biallelicvariantsin pages 9-10)
3. **Embryonic BMP/TGF-β signaling disruption leads to altered SMAD-dependent transcription and dorsoventral patterning**, including lower *smad7* expression; this is demonstrated in zebrafish. **Branch A:** impaired embryonic vessel and skeletal development results in zebrafish cardiovascular and skeletal defects that resemble, but do not establish an identical cellular mechanism for, human congenital findings. (ziegler2021biallelicvariantsin pages 7-9, ziegler2021biallelicvariantsin pages 9-10)
4. **In the postnatal vascular branch, *Ipo8* deficiency leads to altered aortic TGF-β-response markers**: mouse aorta has *less* Smad6/Smad7 transcript, *more* Mmp2/Ccn2 transcript and **more nuclear pSmad2**; a feedback/adaptive explanation connecting these observations to the embryonic nuclear-import defect remains **inferred**, not demonstrated. (gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 6-7)
5. **Altered matrix-associated signaling accompanies—and may lead to—elastic-fiber disruption and increased aortic vulnerability**: elastin disorganization/fragmentation is demonstrated histologically in knockout mouse aorta; assigning a necessary causal role to MMP2 or CCN2 in VISS would exceed the intervention data. **Branch B:** the ensuing progressive aortic dilation results in a risk of dissection/rupture, demonstrated in mice and clinically concerning in humans, although no human event rate is established. (gucht2021ahumanimportinβrelated pages 7-9, gucht2021ahumanimportinβrelated pages 6-7, gucht2021ahumanimportinβrelated pages 3-4)
6. **A putative immune branch may lead from disturbed TGF-β-dependent regulation to allergy and intestinal inflammation**; the human manifestations are observed, but this specific mechanistic link is **inferred** rather than directly proven in IPO8-deficient immune-cell populations. (ziegler2021biallelicvariantsin pages 2-3, ziegler2021biallelicvariantsin pages 4-5)

**Key qualification:** The zebrafish result—**less nuclear pSMAD1/5/9 in early embryos**—and mouse result—**more nuclear pSmad2 in diseased aorta**—must not be collapsed into a claim that human aortas have simply reduced or increased nuclear import. They concern different SMAD classes, species, tissues and developmental stages; altered inhibitory feedback (*Smad7*) is a hypothesis, not a fully resolved reconciliation. Mouse aortic RT-qPCR is targeted transcript measurement, whereas zebrafish embryonic transcriptome comparisons were conducted at **13 and 24 hours post-fertilization**. No disease-specific human single-cell, spatial-transcriptomic, proteomic, metabolomic, lipidomic or epigenomic signature was established in these sources. AGO2, microRNAs and other reported importin-8 cargos remain alternative mechanistic candidates rather than proven contributors to the human syndrome. Candidate biological-process labels for later verified GO mapping: nuclear protein import, BMP signaling, TGF-β signaling, extracellular-matrix organization and embryonic vasculature development. (ziegler2021biallelicvariantsin pages 7-9, gucht2021ahumanimportinβrelated pages 7-9, ziegler2021biallelicvariantsin pages 9-10, gucht2021ahumanimportinβrelated pages 6-7)

## 7. Anatomical structures affected

**Organs and tissues:** The aortic root and ascending thoracic aorta are principal documented vascular sites; carotid/cerebral and other arterial branches, abdominal aorta, heart, skeleton/joints, skin, eyes, lungs, gastrointestinal tract and kidneys can also be involved. Aortic medial connective tissue and elastic fibers are directly assessed in **mouse**, not systematically in human VISS aortic surgical tissue. Vascular smooth-muscle cells and endothelial cells are biologically plausible relevant cell populations; the mouse compliance study evaluated their potential contributions but did **not** establish a single cell type as the uniquely affected human target. Subcellular sites implicated experimentally are **cytoplasm, nuclear-import machinery and nucleus**. No consistent right/left laterality is established; some individual lesions were asymmetric. Candidate anatomy/cell labels for later verified UBERON/CL/GO mapping: ascending aorta, aortic wall, vascular smooth-muscle cell, vascular endothelial cell, cytoplasm and nucleus. (ziegler2021biallelicvariantsin pages 2-3, ziegler2021biallelicvariantsin pages 7-9, gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 4-6, gucht2021ahumanimportinβrelated pages 6-7)

## 8. Temporal development and natural history

The genotype is present from conception; skeletal/structural abnormalities can be developmental, while aortic dilation can be recognized in infancy or childhood and can progress. The discovery series includes adults into their **sixth decade**, illustrating persistence and potential later multiterritory arterial disease, but not defining a typical lifetime trajectory. There is **no validated staging system**, measured individual annual growth-rate distribution, remission pattern or evidence of spontaneous reversal of the genetic disorder. Periods for clinical attention include recognition in early childhood, intervals of documented aortic enlargement and reproductive planning; the appropriate imaging interval is individualized. Mouse aneurysms became evident from **8–12 weeks**, which cannot be translated directly into a human age or progression rate. (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 4-6, gucht2021ahumanimportinβrelated pages 3-4)

## 9. Inheritance, epidemiology and population

Transmission is **autosomal recessive**. Where both parents carry pathogenic alleles at the relevant locus, the standard Mendelian probability per conception is **25% affected, 50% heterozygous and 25% inheriting neither parental variant**; actual counseling requires phasing and variant interpretation. Seven reported Van Gucht patients comprised **four males and three females** from its clinical table, but this is not a population sex ratio; the Ziegler cohort spans both sexes. The mouse male predominance of rupture is **not evidence** of an established male-specific human risk. Penetrance, risk to asymptomatic biallelic individuals, founder effects, anticipation, germline mosaicism, carrier frequency, geographical distribution, incidence and prevalence cannot currently be estimated reliably from the case series. The six-family Van Gucht investigation found no additional biallelic cases in **50** subsequently screened, genetically unresolved MFS/LDS/SGS-like probands; this is not a population prevalence survey. (gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 3-4, ziegler2021biallelicvariantsin pages 2-3)

## 10. Diagnostics, testing and differential diagnosis

**Clinical evaluation:** Obtain a detailed pedigree, dysmorphology and musculoskeletal assessment, blood-pressure examination, **transthoracic echocardiography** with measured aortic-root and ascending-aortic dimensions and evaluation of septal/valvular defects, and **MRI/MRA or CT angiography** where needed to define branch-vessel disease. Evaluate eyes, spine, lungs, developmental needs, and gastrointestinal/allergic symptoms according to findings. Immunoglobulins and eosinophil counts can characterize selected patients but are **not validated screening or confirmatory tests**. Neither ECG, EEG, EMG, biopsy nor a blood enzyme assay is an established VISS-specific diagnostic criterion. The aortic elastin histology cited above is **animal-model pathology**, not an obligatory human biopsy finding. (ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 4-6, gucht2021ahumanimportinβrelated pages 6-7)

**Molecular confirmation:** In a patient with a suggestive phenotype, sequence *IPO8* on a heritable-thoracic-aortic-disease/connective-tissue panel **if the panel actually includes it**, or use exome/genome sequencing with explicit analysis of *IPO8* and other aortopathy genes. Confirm candidate variants and their **in-trans** configuration by parental testing where feasible; interpret splice and missense findings with established clinical variant standards and relevant functional evidence. Single-gene *IPO8* analysis is appropriate when a familial genotype is known. Exome or genome sequencing identified original cases, while Sanger testing verified segregation. Copy-number analysis may be indicated for particular unresolved cases, but conventional karyotype, routine FISH, mitochondrial testing and repeat-expansion testing are not established VISS-specific diagnostics. Research fibroblast immunoblot and splice assays may aid difficult variant assessment; RNA sequencing, proteomics, metabolomics, methylation assays and liquid biopsy have no validated routine IPO8 diagnostic role. (ziegler2021biallelicvariantsin pages 1-2, gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 7-9, ziegler2021biallelicvariantsin pages 5-7)

**Differential diagnosis:** Classical LDS due to dominant TGF-β-pathway variants, *FBN1*-related Marfan syndrome, *SKI*-related Shprintzen–Goldberg syndrome and other hereditary aortopathies can overlap clinically. The combination of **two pathogenic *IPO8* alleles**, frequent developmental/structural cardiac features and absence of typical Marfan lens displacement can assist differentiation, but none of these clinical features alone is pathognomonic. In particular, do not assign a VISS diagnosis solely because a patient has an aneurysm and one *IPO8* variant. For relatives of a molecularly confirmed patient, offer **targeted familial-variant/cascade testing** with genetic counseling and vascular evaluation as appropriate; routine population or newborn VISS screening is not established. (ziegler2021biallelicvariantsin pages 2-3, gucht2021ahumanimportinβrelated pages 2-3, gucht2021ahumanimportinβrelated pages 4-6, maccarrick2026loeysdietzsyndrome2026 pages 1-3)

## 11. Outcome and prognosis

The principal serious complication is aortic/arterial aneurysm with potential dissection or rupture; structural heart, skeletal, ocular, pulmonary and inflammatory manifestations contribute to morbidity. The Van Gucht authors observed **no arterial/aortic dissection in their seven young patients**, and cautioned that age may explain this. A 2026 expert LDS primer stated that **no human IPO8-associated aortic dissections had yet been reported** in its reviewed evidence; that absence does not establish safety. In an *Ipo8* knockout mouse follow-up, **3/9 males** died of aortic rupture at **32, 36 and 46 weeks**, versus **0/5 females** and **0/17 wild-type mice**: these are experimental mouse data, **not** human mortality rates. Human five- or ten-year survival, life expectancy, disability-adjusted outcomes, formal quality-of-life scores and validated prognostic biomarkers are unknown. Imaging-measured arterial size and growth are clinically actionable assessments, but no IPO8-specific risk calculator or surgical event threshold is validated. (gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 7-9, gucht2021ahumanimportinβrelated pages 3-4, maccarrick2026loeysdietzsyndrome2026 pages 1-3)

## 12. Treatment and current implementations

**There is no demonstrated disease-modifying treatment specific to *IPO8*.** Management currently centers on a specialist aortopathy team and surveillance, with treatment of measured cardiovascular disease and other symptoms. The **2022 ACC/AHA aortic-disease guideline**, published in this journal edition in **November 2023**, recommends for LDS a baseline echocardiogram, repeat at **six months**, then **annually if stable**; baseline **head-to-pelvis CT/MRI**; annual imaging of affected dilated arterial segments; and, where initial distal imaging is normal, approximately **two-year chest-to-pelvis** and **two-to-three-year cerebral** reassessment as appropriate. These are **LDS-guideline extrapolations** for VISS, requiring adjustment for age, radiation exposure, anatomy and measured progression. URL: https://doi.org/10.1016/j.jtcvs.2023.04.023. (isselbacher20232022accahaguideline pages 34-35)

**Medication, extrapolated from LDS rather than tested in VISS:** A **beta blocker** to reduce aortic hemodynamic stress and/or an **angiotensin-receptor blocker (ARB)** is considered reasonable in maximally tolerated doses under expert supervision. The guideline explicitly states: “There are no randomized trials of medications to reduce aortic growth or the risk of aortic dissection in patients with Loeys-Dietz syndrome.” No IPO8-specific response percentage, dosing trial or pharmacogenomic rule exists. An ARB is **contraindicated during pregnancy**; drug selection must account for contraindications and adverse effects. Examples of drug classes are supplied without unverified CHEBI/NCIT CURIEs. (isselbacher20232022accahaguideline pages 35-37, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

**Surgery and supportive care:** Consider prophylactic repair for progressive/high-risk aortic disease through multidisciplinary, body-size- and age-aware shared decision-making. Published LDS diameter thresholds are **gene-specific** and discuss canonical LDS genes: **do not apply a *TGFBR1/TGFBR2/SMAD3* numerical threshold automatically to *IPO8***. Repair of congenital cardiac defects, retinal detachment treatment, orthopedic interventions, rehabilitation/physical and occupational therapy, allergy care and gastrointestinal evaluation should address actual manifestations. One Van Gucht patient had surgical repair of a patent ductus arteriosus, but no VISS-specific rate of aortic surgery or postoperative outcome is established. No evidence-supported IPO8 gene replacement, gene editing, antisense/RNA treatment, stem-cell therapy, immunotherapy or targeted drug exists clinically. Searches of available trial records did **not** establish an IPO8/VISS-specific interventional trial or NCT identifier; broader LDS studies cannot be represented as testing VISS patients. Suitable **NCIT intervention labels** for later identifier verification include echocardiography, magnetic resonance angiography, beta-blocker therapy, ARB therapy, aortic-root repair, physical therapy and genetic counseling. (gucht2021ahumanimportinβrelated pages 4-6, isselbacher20232022accahaguideline pages 35-37, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

## 13. Prevention and counseling

**Primary:** The inherited genotype cannot be prevented by vaccination, sanitation or lifestyle changes. For families with known pathogenic alleles, reproductive genetic counseling can discuss carrier testing of partners and, where appropriate and available, prenatal diagnosis or preimplantation testing. **Secondary:** Identify at-risk siblings and other relatives by cascade testing and arrange early cardiovascular assessment in affected individuals. **Tertiary:** Monitor aortic dimensions and branches, manage blood pressure, address potentially hazardous exertion on an individualized basis, and intervene on significant aortic, ocular or other complications. There is no VISS-specific vaccine, population screening program, empirically proven prophylactic drug or validated protection threshold. Exercise advice should balance vascular safety with mobility and well-being; intensive isometric/contact activities require individualized specialist review rather than an assertion that all exercise is harmful. (gucht2021ahumanimportinβrelated pages 2-3, isselbacher20232022accahaguideline pages 34-35, isselbacher20232022accahaguideline pages 35-37, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

## 14. Other species and naturally occurring disease

The clinical disorder is documented in **humans**; homologous *Ipo8/ipo8* genes were experimentally studied in **mouse and zebrafish**. No naturally occurring, genetically confirmed VISS-equivalent disease, animal breed association, animal carrier frequency or veterinary syndrome was demonstrated in the examined sources. It is inherited, **not infectious or zoonotic**. Human/mouse importin-8 proteins were reported as **92% identical**, and human/zebrafish proteins as **72% identical**: conservation supports experimental comparison but does not guarantee identical natural histories. Specific NCBITaxon IDs, nonhuman NCBI Gene IDs and breed-ontology IDs were not verified and are omitted. (gucht2021ahumanimportinβrelated pages 2-3, ziegler2021biallelicvariantsin pages 5-7)

## 15. Model organisms and research technologies

**Mouse—genetic knockout, not a naturally occurring syndrome.** C57BL/6N *Ipo8*-null mice developed progressive root/ascending-aortic dilation from roughly **8–12 weeks**. Mouse aorta displayed elastin fragmentation and elevated nuclear pSmad2; targeted aortic RT-qPCR found lower *Smad6/7* and higher *Mmp2/Ccn2*. Male rupture was observed as detailed above. A passive-stiffness increase was a **trend**: the study noted that its Sidak post-hoc comparison did **not** establish a statistically significant genotype-based difference, so it should not be presented as a proven quantitative biomechanical effect. Mouse imaging did not reproduce every human finding, including overt structural cardiac defects or scoliosis. This model is useful for longitudinal vascular studies and hypothesis testing, not as a validated predictor of human surgery timing. (gucht2021ahumanimportinβrelated pages 1-2, gucht2021ahumanimportinβrelated pages 6-7, gucht2021ahumanimportinβrelated pages 3-4, gucht2021ahumanimportinβrelated pages 4-6)

**Zebrafish—CRISPR/Cas9 genetic disruption.** Maternal–zygotic *ipo8* mutants exhibited dorsalization, altered skeletal and vascular development and defective nuclear localization of pSmad1/5/9. Only **4.5%** of **903** mutant embryos were phenotypically normal at the assessed early stage, compared with **96.5%** of **503** wild-type embryos; **81% of 83** assessed mutant larvae displayed cardiac edema at three days. Zygotic mutants supplied with maternal *ipo8* appeared grossly normal, a major **maternal-rescue limitation**. Fish embryonic edema is not equivalent to human aortic aneurysm. These models enable developmental-pathway studies, but neither constitutes proof that modulating a particular pathway treats human VISS. Patient-derived fibroblasts and immortalized B cells provide complementary **in-vitro** variant-function assays. Model-database stock identifiers and verified ontology CURIEs for cell types were not available in the examined sources. (ziegler2021biallelicvariantsin pages 7-9, ziegler2021biallelicvariantsin pages 9-10, ziegler2021biallelicvariantsin pages 5-7)

### Recent research and evidence priorities

The **2024–2026** literature examined chiefly refines broader aortopathy/immune concepts and clinical guidance rather than supplying a new, adequately sized IPO8-specific human natural-history or treatment cohort. Notably, the **2026 LDS care primer** recognizes *IPO8* as causing an overlapping phenotype while explaining that **formal LDS diagnosis in its framework currently requires** a pathogenic variant in one of the six established *TGFBR1/TGFBR2/SMAD3/TGFB2/TGFB3/SMAD2* genes. This terminological distinction reinforces retaining **VISS syndrome / *IPO8*-related disease** as the primary knowledge-base label. The most consequential research gaps are longitudinal head-to-pelvis vascular outcomes, human dissection risk, variant-specific penetrance, immune and developmental mechanisms, and whether any established aortopathy drug changes outcomes in biallelic *IPO8* disease. Expert primer: published **July 2026**, https://doi.org/10.1016/j.gim.2026.102577. (gucht2021ahumanimportinβrelated pages 7-9, maccarrick2026loeysdietzsyndrome2026 pages 1-3, maccarrick2026loeysdietzsyndrome2026 pages 7-8)

References

1. (ziegler2021biallelicvariantsin pages 1-2): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

2. (gucht2021ahumanimportinβrelated pages 1-2): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

3. (maccarrick2026loeysdietzsyndrome2026 pages 1-3): Gretchen MacCarrick, Rana O. Afifi, Rebecca Allen, Konstantinia Almpani, James H. Black, Alison M. Boyce, Alan C. Braverman, Duke E. Cameron, Justin Caplan, Elena Cervi, Myung-Jin Cha, Julie Christensen, Ingrid MBH. van de Laar, Erin Demo, Wendy Dewals, Alexander J. Doyle, Jefferson J. Doyle, Michael P. Fischbein, Julie Fleischer, Fernando Fleischman, Pamela A. Frischmeyer-Guerrerio, Anthony L. Guerrerio, Anna L. Huguenard, Priyam H. Jani, Christopher P. Jordan, H. Jeffrey Kim, Alice Krebsová, Radka Kockova, Janice S. Lee, Katie Lobner, Nupoor Narula, Ava Niknahad, Enid Neptune, Albert J. Pedroza, Monique Perry, Julie Richer, Jennifer Rios-Sanchez, Mary J. Roman, Melissa Russo, Jonathan Schweber, Sherene Shalhub, Rebecca Sorber, Traci Speed, Paul D. Sponseller, T.L. Vincent, Anna Whelan, Steven R. Zeiler, Bart Loeys, and Harry C. Dietz. Loeys-dietz syndrome: 2026 updated care management primer. Genetics in Medicine, 28:102577, Jul 2026. URL: https://doi.org/10.1016/j.gim.2026.102577, doi:10.1016/j.gim.2026.102577. This article has 6 citations and is from a highest quality peer-reviewed journal.

4. (isselbacher20232022accahaguideline pages 34-35): Eric M. Isselbacher, Ourania Preventza, James Hamilton Black, John G. Augoustides, Adam W. Beck, Michael A. Bolen, Alan C. Braverman, Bruce E. Bray, Maya M. Brown-Zimmerman, Edward P. Chen, Tyrone J. Collins, Abe DeAnda, Christina L. Fanola, Leonard N. Girardi, Caitlin W. Hicks, Dawn S. Hui, William Schuyler Jones, Vidyasagar Kalahasti, Karen M. Kim, Dianna M. Milewicz, Gustavo S. Oderich, Laura Ogbechie, Susan B. Promes, Elsie Gyang Ross, Marc L. Schermerhorn, Sabrina Singleton Times, Elaine E. Tseng, Grace J. Wang, Y. Joseph Woo, David P. Faxon, Gilbert R. Upchurch, Aaron W. Aday, Ali Azizzadeh, Michael Boisen, Beau Hawkins, Christopher M. Kramer, Jessica G.Y. Luc, Thomas E. MacGillivray, S. Christopher Malaisrie, Kathryn Osteen, Himanshu J. Patel, Parag J. Patel, Wanda M. Popescu, Evelio Rodriguez, Rebecca Sorber, Philip S. Tsao, Annabelle Santos Volgman, Joshua A. Beckman, Catherine M. Otto, Patrick T. O'Gara, Anastasia Armbruster, Kim K. Birtcher, Lisa de las Fuentes, Anita Deswal, Dave L. Dixon, Bulent Gorenek, Norrisa Haynes, Adrian F. Hernandez, José A. Joglar, W. Schuyler Jones, Daniel Mark, Debabrata Mukherjee, Latha Palaniappan, Mariann R. Piano, Tanveer Rab, Erica S. Spatz, Jacqueline E. Tamis-Holland, and Y. Joseph Woo. 2022 acc/aha guideline for the diagnosis and management of aortic disease. The Journal of Thoracic and Cardiovascular Surgery, 166(5):e182-e331, Nov 2023. URL: https://doi.org/10.1016/j.jtcvs.2023.04.023, doi:10.1016/j.jtcvs.2023.04.023. This article has 1033 citations.

5. (isselbacher20232022accahaguideline pages 35-37): Eric M. Isselbacher, Ourania Preventza, James Hamilton Black, John G. Augoustides, Adam W. Beck, Michael A. Bolen, Alan C. Braverman, Bruce E. Bray, Maya M. Brown-Zimmerman, Edward P. Chen, Tyrone J. Collins, Abe DeAnda, Christina L. Fanola, Leonard N. Girardi, Caitlin W. Hicks, Dawn S. Hui, William Schuyler Jones, Vidyasagar Kalahasti, Karen M. Kim, Dianna M. Milewicz, Gustavo S. Oderich, Laura Ogbechie, Susan B. Promes, Elsie Gyang Ross, Marc L. Schermerhorn, Sabrina Singleton Times, Elaine E. Tseng, Grace J. Wang, Y. Joseph Woo, David P. Faxon, Gilbert R. Upchurch, Aaron W. Aday, Ali Azizzadeh, Michael Boisen, Beau Hawkins, Christopher M. Kramer, Jessica G.Y. Luc, Thomas E. MacGillivray, S. Christopher Malaisrie, Kathryn Osteen, Himanshu J. Patel, Parag J. Patel, Wanda M. Popescu, Evelio Rodriguez, Rebecca Sorber, Philip S. Tsao, Annabelle Santos Volgman, Joshua A. Beckman, Catherine M. Otto, Patrick T. O'Gara, Anastasia Armbruster, Kim K. Birtcher, Lisa de las Fuentes, Anita Deswal, Dave L. Dixon, Bulent Gorenek, Norrisa Haynes, Adrian F. Hernandez, José A. Joglar, W. Schuyler Jones, Daniel Mark, Debabrata Mukherjee, Latha Palaniappan, Mariann R. Piano, Tanveer Rab, Erica S. Spatz, Jacqueline E. Tamis-Holland, and Y. Joseph Woo. 2022 acc/aha guideline for the diagnosis and management of aortic disease. The Journal of Thoracic and Cardiovascular Surgery, 166(5):e182-e331, Nov 2023. URL: https://doi.org/10.1016/j.jtcvs.2023.04.023, doi:10.1016/j.jtcvs.2023.04.023. This article has 1033 citations.

6. (ziegler2021biallelicvariantsin pages 10-11): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

7. (gucht2021ahumanimportinβrelated pages 2-3): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

8. (ziegler2021biallelicvariantsin pages 5-7): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

9. (gucht2021ahumanimportinβrelated pages 3-4): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

10. (maccarrick2026loeysdietzsyndrome2026 pages 7-8): Gretchen MacCarrick, Rana O. Afifi, Rebecca Allen, Konstantinia Almpani, James H. Black, Alison M. Boyce, Alan C. Braverman, Duke E. Cameron, Justin Caplan, Elena Cervi, Myung-Jin Cha, Julie Christensen, Ingrid MBH. van de Laar, Erin Demo, Wendy Dewals, Alexander J. Doyle, Jefferson J. Doyle, Michael P. Fischbein, Julie Fleischer, Fernando Fleischman, Pamela A. Frischmeyer-Guerrerio, Anthony L. Guerrerio, Anna L. Huguenard, Priyam H. Jani, Christopher P. Jordan, H. Jeffrey Kim, Alice Krebsová, Radka Kockova, Janice S. Lee, Katie Lobner, Nupoor Narula, Ava Niknahad, Enid Neptune, Albert J. Pedroza, Monique Perry, Julie Richer, Jennifer Rios-Sanchez, Mary J. Roman, Melissa Russo, Jonathan Schweber, Sherene Shalhub, Rebecca Sorber, Traci Speed, Paul D. Sponseller, T.L. Vincent, Anna Whelan, Steven R. Zeiler, Bart Loeys, and Harry C. Dietz. Loeys-dietz syndrome: 2026 updated care management primer. Genetics in Medicine, 28:102577, Jul 2026. URL: https://doi.org/10.1016/j.gim.2026.102577, doi:10.1016/j.gim.2026.102577. This article has 6 citations and is from a highest quality peer-reviewed journal.

11. (ziegler2021biallelicvariantsin pages 2-3): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

12. (gucht2021ahumanimportinβrelated pages 4-6): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

13. (gucht2021ahumanimportinβrelated pages 7-9): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

14. (ziegler2021biallelicvariantsin pages 3-4): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

15. (ziegler2021biallelicvariantsin pages 4-5): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

16. (ziegler2021biallelicvariantsin pages 9-10): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

17. (ziegler2021biallelicvariantsin pages 7-9): Alban Ziegler, Rémi Duclaux-Loras, Céline Revenu, Fabienne Charbit-Henrion, Bernadette Begue, Karine Duroure, Linda Grimaud, Anne Laure Guihot, Valérie Desquiret-Dumas, Mohammed Zarhrate, Nicolas Cagnard, Emmanuel Mas, Anne Breton, Thomas Edouard, Clarisse Billon, Michael Frank, Estelle Colin, Guy Lenaers, Daniel Henrion, Stanislas Lyonnet, Laurence Faivre, Yves Alembik, Anaïs Philippe, Bruno Moulin, Eyal Reinstein, Shay Tzur, Ruben Attali, George McGillivray, Susan M. White, Lyndon Gallacher, Kerstin Kutsche, Pauline Schneeberger, Katta M. Girisha, Shalini S. Nayak, Lynn Pais, Reza Maroofian, Aboulfazl Rad, Barbara Vona, Ehsan Ghayoor Karimiani, Caroline Lekszas, Thomas Haaf, Ludovic Martin, Frank Ruemmele, Dominique Bonneau, Nadine Cerf-Bensussan, Filippo Del Bene, and Marianna Parlato. Bi-allelic variants in ipo8 cause a connective tissue disorder associated with cardiovascular defects, skeletal abnormalities, and immune dysregulation. The American Journal of Human Genetics, 108:1126-1137, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.020, doi:10.1016/j.ajhg.2021.04.020. This article has 34 citations.

18. (gucht2021ahumanimportinβrelated pages 6-7): Ilse Van Gucht, Josephina A.N. Meester, Jotte Rodrigues Bento, Maaike Bastiaansen, Jarl Bastianen, Ilse Luyckx, Lotte Van Den Heuvel, Cédric H.G. Neutel, Pieter-Jan Guns, Mandy Vermont, Erik Fransen, Melanie H.A.M. Perik, Joe Davis Velchev, Maaike Alaerts, Dorien Schepers, Silke Peeters, Isabel Pintelon, Abdulrahman Almesned, Matteo P. Ferla, Jenny C. Taylor, Anthony R. Dallosso, Maggie Williams, Julie Evans, Jill A. Rosenfeld, Thierry Sluysmans, Desiderio Rodrigues, Ashish Chikermane, Gangadhara Bharmappanavara, Kayal Vijayakumar, Hassan Mottaghi Moghaddam Shahri, Narges Hashemi, Paria Najarzadeh Torbati, Mehran B. Toosi, Zuhair N. Al-Hassnan, Julie Vogt, Nicole Revencu, Isabelle Maystadt, Erin M. Miller, K. Nicole Weaver, Amber Begtrup, Henry Houlden, David Murphy, Reza Maroofian, Alistair T. Pagnamenta, Lut Van Laer, Bart L. Loeys, and Aline Verstraeten. A human importin-β-related disorder: syndromic thoracic aortic aneurysm caused by bi-allelic loss-of-function variants in ipo8. The American Journal of Human Genetics, 108:1115-1125, Jun 2021. URL: https://doi.org/10.1016/j.ajhg.2021.04.019, doi:10.1016/j.ajhg.2021.04.019. This article has 32 citations.

## Artifacts

- [Edison artifact artifact-00](VISS_Syndrome-deep-research-falcon_artifacts/artifact-00.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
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
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619472` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.