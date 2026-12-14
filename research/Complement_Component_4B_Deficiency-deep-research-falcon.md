---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-11T19:52:40.744288'
end_time: '2026-12-11T19:58:51.932478'
duration_seconds: 371.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Complement Component 4B Deficiency
  mondo_id: MONDO:0013720
  category: Mendelian
  causal_genes: C4B
  omim_id: OMIM:614379
  synonyms: C4B classic complement early component deficiency; classic complement
    early component deficiency caused by mutation in C4B
provider_config:
  trajectory_id: 6108521f-58f8-4605-98d4-3cd50934d9d8
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 6108521f-58f8-4605-98d4-3cd50934d9d8
trajectory_id: 6108521f-58f8-4605-98d4-3cd50934d9d8
answer_status: successful
citation_count: 34
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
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
  path: Complement_Component_4B_Deficiency-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Complement_Component_4B_Deficiency-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000038 I have extracted Table 2 from page 6,
    which compares autoimmune conditions across three groups: homozygous C4A-deficient,
    homozygou'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Complement Component 4B Deficiency
- **MONDO ID:** MONDO:0013720 (if available)
- **Causal gene(s):** C4B
- **OMIM:** OMIM:614379
- **Synonyms:** C4B classic complement early component deficiency; classic complement early component deficiency caused by mutation in C4B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Complement Component 4B Deficiency** covering all of the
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

# Complement component 4B deficiency: disease-characteristics report

**Complement component 4B deficiency is caused by loss of functional copies of the *C4B* gene.** It denotes absence or reduction of the C4B protein isotype, usually through copy-number variation and sometimes through a sequence variant. **Isolated C4B deficiency is not complete C4 deficiency:** many affected people retain functional *C4A*, and findings from patients lacking *both* isotypes must not be assigned to this condition. The strongest C4B-specific clinical dataset is a retrospective study of 87 people with no functional C4B; its clinical associations are exploratory rather than a uniform, highly penetrant syndrome. (liesmaa2018clinicalfeaturesof pages 1-2, liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7, rupert2002themolecularbasis pages 1-2)

**Evidence convention.** “Human cohort” below means observed in the 87-person C4B-null group; “human case” means an individual or family; “model” means an experimental animal result; “inference” identifies a plausible consequence not demonstrated specifically in isolated C4B deficiency. Many requested disease-level fields have no reliable C4B-specific estimate. The reported cohort was assembled from clinical records, **not** individual EHR records supplied for this knowledge-base entry. (liesmaa2018clinicalfeaturesof pages 2-4, liesmaa2018clinicalfeaturesof pages 8-10)

## 1. Disease information and identifiers

The supplied identifiers are **MONDO:0013720** and **OMIM:614379**; the causal-gene identifier is *C4B* (gene OMIM **120820**; *C4A* is a different gene, OMIM **120810**). Suggested names are “complement component 4B deficiency,” “C4B classic complement early-component deficiency,” and “classic complement early-component deficiency caused by mutation in *C4B*.” These supplied disease identifiers were not independently resolved against the live MONDO/OMIM records during this search; retain the supplied mapping rather than substitute an identically named *C4A* or combined-C4 condition. C4B is a circulating component of the classical **and** lectin complement pathways. A reliably C4B-specific Orphanet number, ICD-10/ICD-11 code, and MeSH descriptor were not established; broader complement-deficiency coding should not be presented as specific to this genotype. (liesmaa2018clinicalfeaturesof pages 1-2, wang2021complementc4infections pages 1-3)

The primary evidence combines aggregate disease-level studies, one retrospective hospital-record cohort, and selected molecularly investigated families. Open Targets associates C4B with broader complement deficiency and classical-pathway immunodeficiency, but its target–disease association is not itself proof of the phenotype or penetrance of isolated C4B loss. (OpenTargets Search: -C4B, liesmaa2018clinicalfeaturesof pages 2-4, zhou2021humancomplementc4b pages 1-2)

## 2. Etiology: causes, risks, protection, and gene–environment interaction

**Cause.** Constitutional absence of functional *C4B* copies can result from an RCCX/MHC class-III haplotype containing no C4B gene, or from C4B copies that fail to produce protein. *C4A* and *C4B* have variable copy number and lie in a complex, HLA-linked region of chromosome 6; a C4B copy count alone cannot establish that every copy functions. Genetically intact *C4A* can preserve some total C4 activity. These are germline, inherited defects in the reported families, not established somatic disease mutations. (zhou2021humancomplementc4b pages 1-2, liesmaa2018clinicalfeaturesof pages 1-2, zhou2021humancomplementc4b pages 12-13)

**Modifiers and risk interpretation.** Total C4 dosage, retained C4A copies, and nearby HLA haplotypes complicate causal attribution. In the 87-person cohort, **60/87 (69.0%)** had three C4A copies; the clinical effect of that extra C4A copy was unknown. A European family carried a linked HLA-A30/B18/DR7 haplotype containing two mutant C4B copies, alongside other HLA/C4 haplotypes. No independently established C4B-specific environmental, sex, age, smoking, dietary, toxin, or occupational *cause* was identified. Infections are potential challenges to host defense, not causes of the inherited genotype; their effect on isolated C4B penetrance has not been quantified. Preservation of functional C4A is a plausible functional buffer, **not a validated protective allele or quantified protective effect**. (liesmaa2018clinicalfeaturesof pages 7-8, zhou2021humancomplementc4b pages 10-12, zhou2021humancomplementc4b pages 12-13, liesmaa2018clinicalfeaturesof pages 8-10)

Genotype–environment interactions have not been estimated in a prospective C4B-null cohort. One retrospective association involved symptoms occurring after bacterial or viral infection; antibiotic intolerance was also recorded, but whether C4B loss caused either observation is unresolved. (liesmaa2018clinicalfeaturesof pages 8-10, liesmaa2018clinicalfeaturesof pages 5-7)

## 3. Phenotypes and quality of life

The table summarizes **recorded findings among referred adults**, not the penetrance of a Mendelian clinical syndrome or rates in the general population. Its source study reviewed medical records retrospectively, used hospital-referred controls, and did not correct its many exploratory clinical comparisons for multiple testing. The cropped source image shows the autoimmune-diagnosis comparison directly. (liesmaa2018clinicalfeaturesof pages 1-2, liesmaa2018clinicalfeaturesof media 01b7276e, liesmaa2018clinicalfeaturesof pages 8-10)

| Finding | Isolated C4B-null group (n=87) | Hospital-referred controls (n=120) | Interpretation / evidence grade |
|---|---:|---:|---|
| Mean plasma C4 | 0.20 g/L | 0.27 g/L | Lower with C4B absence; **p<0.0001**. Direct laboratory evidence. (liesmaa2018clinicalfeaturesof pages 4-5) |
| Low plasma C4 | 15/81 (18.5%) | 2/111 (1.8%) | Markedly enriched; **p=0.0001**. Denominators reflect available measurements. (liesmaa2018clinicalfeaturesof pages 4-5) |
| Any autoimmune condition | 42/87 (48.3%) | 55/120 (45.8%) | No association; **p=0.728**. (liesmaa2018clinicalfeaturesof pages 5-7, liesmaa2018clinicalfeaturesof media 01b7276e) |
| Systemic lupus erythematosus | 8/87 (9.2%) | 7/120 (5.8%) | Numerically higher but not significant; **p=0.357**. Does not establish C4B-specific lupus risk. (liesmaa2018clinicalfeaturesof pages 5-7, liesmaa2018clinicalfeaturesof media 01b7276e) |
| Prolonged post-infectious symptoms | 12/87 (13.8%) | 5/120 (4.2%) | Exploratory association: **OR 3.68, 95% CI 1.25–10.87; p=0.013**; symptoms were heterogeneous. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7, liesmaa2018clinicalfeaturesof media 01b7276e) |
| Any adverse drug reaction causing discontinuation | 25/87 (28.7%) | 17/120 (14.2%) | Exploratory association: **OR 2.44, 95% CI 1.22–4.88; p=0.010**. (liesmaa2018clinicalfeaturesof pages 5-7) |
| Sulfonamide discontinuation | 11/87 (12.8%) | 1/120 (0.8%) | Strong exploratory signal: **OR 17.45, 95% CI 2.21–138.0; p<0.001**; very wide CI. (liesmaa2018clinicalfeaturesof pages 5-7) |
| Doxycycline discontinuation | 7/87 (8.1%) | 1/120 (0.8%) | Exploratory signal: **OR 10.54, 95% CI 1.27–87.37; p=0.010**; very wide CI. (liesmaa2018clinicalfeaturesof pages 5-7) |
| CNS herpes-simplex-virus infection | 5/87 (5.7%; all HSV-2) | 2/120 (1.7%) | Numerically increased but not statistically significant. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7) |
| Recurrent or invasive infections overall | No increased rate detected | Reference group | Negative finding; referral-biased controls prevent a reliable population-risk estimate. (liesmaa2018clinicalfeaturesof pages 4-5) |
| Evidence limitations | Retrospective clinical-record cohort enriched for infectious-disease referrals | Hospital-referred rather than healthy controls | Comparisons were exploratory and not corrected for multiple testing; results require replication and **must not be interpreted as population penetrance or incidence**. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7) |


*Table: Evidence-graded findings from Liesmaa et al., published June 21, 2018 (DOI: https://doi.org/10.1371/journal.pone.0199305), comparing 87 isolated C4B-null individuals with 120 hospital-referred controls. The table distinguishes supported laboratory findings from exploratory clinical associations and emphasizes ascertainment limitations.*

**Phenotype classification and suggested HPO mappings.** Reduced circulating C4 is a **laboratory abnormality**; consider an HPO term for *decreased serum complement C4*. SLE, when independently diagnosed, is an **autoimmune clinical diagnosis**; consider *systemic lupus erythematosus*. Post-infectious prolonged fever and arthralgia are **symptoms**; consider *fever* and *arthralgia*, but do not code the whole heterogeneous post-infectious category as a proven disease-specific HPO phenotype. CNS HSV-2 infection is an **infectious diagnosis**, and reported drug intolerance an **adverse-treatment event**, neither a proven defining manifestation. These are suggested term labels, **not validated HPO identifier-to-disease assertions**. The cohort did not show significantly increased overall autoimmune disease, SLE, recurrent/invasive infection, or CNS HSV infection against its referred controls. No distinctive physical, developmental, or behavioral phenotype was established. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7, liesmaa2018clinicalfeaturesof media 01b7276e, liesmaa2018clinicalfeaturesof pages 8-10)

Onset and severity of each isolated-C4B phenotype are unquantified. The cohort’s mean age, **44.08 years**, is age at ascertainment, **not age of onset**. A separate 14-year-old with absent C4B protein had anti-NMDA-receptor encephalitis, but one case cannot establish that encephalitis is a characteristic C4B phenotype. No C4B-stratified EQ-5D, SF-36, PROMIS, employment, or daily-function data were located. Infections or an independently diagnosed autoimmune disorder can impair functioning; the magnitude attributable to C4B deficiency itself is unknown. (liesmaa2018clinicalfeaturesof pages 4-5, zhou2021humancomplementc4b pages 12-13)

## 4. Genetic and molecular information

*C4B* encodes the C4B complement-protein isotype; *C4A* is a paralog, **not an alternative name for the causal gene**. C4A and C4B protein allotypes are approximately 99% homologous, but isotype-defining substitutions alter substrate reactivity. The human RCCX region varies in its number and arrangement of long and short C4 genes, so deletion/no-copy, sequence-disrupting, and expression-null states need to be distinguished. (liesmaa2018clinicalfeaturesof pages 1-2, simoni2020complementc4aregulates pages 1-3, zhou2021humancomplementc4b pages 1-2)

**Reported sequence-level examples—not a ClinVar-classified variant catalogue:**

* A **single-C deletion at C4B codon 522, exon 13**, causes a frameshift and premature termination. Crucially, the homozygous family also had a separate homozygous *C4A* frameshift: its severe clinical course demonstrates **complete C4A/C4B deficiency, not isolated C4B deficiency**. (rupert2002themolecularbasis pages 1-2, rupert2002themolecularbasis pages 7-8)
* A **private C deletion at codon 755, exon 17**, frameshifted the sole C4B gene in a healthy subject, providing a direct example of nonpenetrant or clinically silent C4B protein absence in one person. (zhou2021humancomplementc4b pages 1-2, zhou2021humancomplementc4b pages 10-12)
* A **GT→AT intron-28 donor-splice change** disrupted two C4B genes on a shared European HLA haplotype; studied relatives nevertheless had a third C4B copy on another haplotype. The associated familial lupus cannot be assigned solely to isolated, complete C4B loss. (zhou2021humancomplementc4b pages 10-12, zhou2021humancomplementc4b pages 12-13)
* **p.Trp660Ter (W660*, genomic-study designation G2030A)** eliminated expression of a C4B copy in an East-Asian family. It was detected in **7/468 screened healthy East-Asian subjects (1.5%)**, but not in the screened East-Asian SLE cases or non-Asian healthy subjects; **1.5% is a screened variant-carrier frequency, not the prevalence of C4B-deficiency disease**. A patient with two retained C4A copies and the sole mutant C4B copy had absent detectable C4B. (zhou2021humancomplementc4b pages 12-13, zhou2021humancomplementc4b pages 13-15)

The papers demonstrate loss of expression/function for these reported variants; **no current ClinVar pathogenicity classification, HGNC number, gnomAD allele frequency, or standardized HGVS transcript-level designation was verified here**. Do not translate study-specific codon numbering into a clinical HGVS call without a reference transcript. Neither an independently proven modifier gene nor disease-specific methylation/histone mechanism was established. RCCX structural copy-number variation is central; chromosomal aneuploidy, translocation, repeat-expansion disease, and mitochondrial inheritance are not implicated. (zhou2021humancomplementc4b pages 1-2, zhou2021humancomplementc4b pages 12-13, rupert2002themolecularbasis pages 5-6)

## 5. Environmental and infectious information

No exposure to pollution, radiation, toxins, diet, alcohol, or exercise has been established as causing germline C4B absence. Recorded post-infectious symptoms followed bacterial or viral illness and included prolonged fever, arthralgia, vasculitis, or myocarditis, but were clinically heterogeneous. **HSV-2** caused all five recorded CNS HSV infections in the C4B-null cohort; the between-group difference was not significant, and no specific pathogen is proven to cause the deficiency. Encapsulated bacteria are a prevention concern for complement disorders in general, but an increased rate of invasive infection from isolated C4B loss was **not demonstrated** in this cohort. Suggested pathogen annotations are therefore *HSV-2* as an observed infection and *Streptococcus pneumoniae*, *Neisseria meningitidis*, and *Haemophilus influenzae* as **general complement-deficiency prevention targets**, not C4B-specific causal agents. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 8-10, brodszki2020europeansocietyfor pages 10-12)

## 6. Mechanism and pathophysiology

**Ordered causal chain—evidence and inference explicitly separated:**

1. **Inherited C4B copy absence or a protein-null *C4B* variant leads to reduced or absent C4B protein**, while retained C4A may remain present. **Demonstrated** by C4 isotype genotyping and protein typing in humans. (zhou2021humancomplementc4b pages 1-2, zhou2021humancomplementc4b pages 12-13)
2. **Reduced available C4B leads to lower total circulating C4 on average**, but does not necessarily abolish C4-mediated classical/lectin activity when C4A remains. The lower mean C4 is **demonstrated**; the degree of retained pathway function in isolated C4B-null people is incompletely measured. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 7-8)
3. **On an activating target, C1s or lectin-pathway MASP-2 normally cleaves C4 into C4a and surface-binding C4b; C4b with cleaved C2 leads to C4b2a C3 convertase, which leads to C3b opsonization and downstream complement activity.** This is established complement biochemistry; *quantitative attenuation of each reaction specifically in isolated C4B-null patients remains inferred*. Here **C4B** names a gene/isotype, whereas **C4b** names the activated cleavage fragment from C4. (wang2021complementc4infections pages 1-3, wang2021complementc4infections pages 8-9, brodszki2020europeansocietyfor pages 2-3)
4. **Branch A—host defense:** diminished C4B-dependent attachment to hydroxyl-containing microbial surfaces **could lead to** weaker opsonization and altered microbial clearance. This is a **mechanistic inference for isolated C4B absence**, not evidence that recurrent invasive infections are more frequent in that genotype. (wang2021complementc4infections pages 3-4, liesmaa2018clinicalfeaturesof pages 4-5)
5. **Branch B—self tolerance:** reduced C4-mediated removal of immune complexes/apoptotic material **could lead to** greater self-antigen persistence, autoreactive B-cell selection, autoantibodies, and—in susceptible hosts—immune-complex tissue injury. The chain is **demonstrated for experimental total-C4 loss and C4-isotype comparisons; C4B-specific clinical causation is unproven**. Model mice expressing human C4A were *more*, not less, protected from humoral lupus than C4B-expressing mice. (chen2000complementc4inhibits pages 1-2, simoni2020complementc4aregulates pages 1-3, liesmaa2018clinicalfeaturesof pages 5-7)
6. **Downstream clinical manifestations:** either branch **may result in** infection-related illness or inflammation; a sufficiently developed autoimmune disorder **can result in** renal, vascular, or neurologic injury. Such severe organ outcomes were described in **combined C4A/C4B-deficient patients** or selected families and must **not** be coded as inevitable consequences of isolated C4B loss. (rupert2002themolecularbasis pages 1-2, zhou2021humancomplementc4b pages 12-13, liesmaa2018clinicalfeaturesof pages 5-7)

The relevant upstream pathway is **classical/lectin complement activation**, not a demonstrated primary Wnt, MAPK, mTOR, or PI3K–AKT disorder. Downstream processes include extracellular protein cleavage, target-surface opsonization, phagocytic clearance, immune-complex handling, B-cell tolerance, and, conditionally, inflammation. Relevant **suggested GO labels** are *complement activation, classical pathway*; *complement activation, lectin pathway*; *opsonization*; *phagocytosis*; and *regulation of B-cell activation*. Suggested **CL labels** are *macrophage*, *B cell*, and *dendritic cell* as mechanistic participants, not populations proven abnormal in the C4B-specific cohort. The primary altered biochemical quantity is serum C4/C4B, not an established lipidomic or energy-metabolism signature. No C4B-deficiency-specific epigenomic, transcriptomic, single-cell, spatial, metabolomic, lipidomic, multi-omic, or CRISPR-screen patient signature was identified. (wang2021complementc4infections pages 3-4, simoni2020complementc4aregulates pages 1-3, liesmaa2018clinicalfeaturesof pages 4-5)

## 7. Anatomical structures and localization

The **principal site of the defect is the extracellular, circulating complement system**; suggest GO cellular component *extracellular region* and *blood microparticle/plasma* only after ontology review. Immune-complex processing involves circulating proteins and phagocytic cells. Organ disease is **secondary and conditional**: kidneys and glomeruli in independently diagnosed lupus nephritis; skin/vasculature or joints with clinically characterized inflammatory symptoms; CNS in documented HSV encephalitis or anti-NMDA-receptor encephalitis cases. **Neither a particular organ nor lateralization is established as an invariant site of isolated C4B deficiency.** Suggested UBERON labels for annotation review are *blood*, *kidney*, *renal glomerulus*, *brain*, and *spleen*, each qualified as systemic site or conditional complication rather than a specifically proven primary lesion. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 5-7, zhou2021humancomplementc4b pages 12-13, rupert2002themolecularbasis pages 1-2)

## 8. Temporal development

The genetic state is present from conception, but an individual can remain clinically well; no characteristic neonatal, pediatric, or adult **symptom-onset age** is established. Infections and post-infectious symptoms, when present, are episodic; genotype and absent C4B expression are persistent. The study contains neither prospective stages, progression rates, relapse probabilities, nor a genotype-specific remission curve. The 14-year-old encephalitis case establishes only that a comorbidity can present in adolescence. Clinical vulnerability during infections is a plausible preventive consideration, not a documented C4B-specific critical developmental period. (zhou2021humancomplementc4b pages 1-2, liesmaa2018clinicalfeaturesof pages 4-5, zhou2021humancomplementc4b pages 12-13, liesmaa2018clinicalfeaturesof pages 8-10)

## 9. Inheritance and population

This is **autosomal, chromosome-6 C4B isotype loss**. Absence of all functional C4B copies is frequently called “homozygous C4B deficiency,” although complex, multi-copy RCCX haplotypes make it inaccurate to assume the simple two-allele structure of a conventional recessive single-copy gene. Familial segregation establishes inherited C4B-null haplotypes; a single defective copy can coexist with functional copies and a normal C4B phenotype. Clinical penetrance is variable and not reliably estimated. There is no demonstrated anticipation or germline mosaicism mechanism; consanguinity is not required by the reported examples. HLA-linked recurrent haplotypes occur, but the data do not establish a disease-wide founder effect. (liesmaa2018clinicalfeaturesof pages 1-2, zhou2021humancomplementc4b pages 12-13, zhou2021humancomplementc4b pages 13-15, rupert2002themolecularbasis pages 7-8)

A previous synthesis reported **absence of functional C4B in approximately 1–10% of studied healthy populations**, depending on ancestry and assay. **This is a genotype/isotype frequency, not prevalence of clinically manifest Mendelian disease**; a population incidence, sex ratio among all affected genotypes, country-specific disease rate, and carrier frequency standardized across ancestries have not been established. The 87 C4B-null individuals among 2,173 tested hospital patients likewise do not supply population prevalence. The screened W660* carrier frequency of 7/468 healthy East-Asian subjects cannot be generalized to all ancestries or to disease incidence. In the referred cohort, women constituted **59/87 (67.8%)**, versus **72/120 (60.0%)** controls; this is **not** a population sex ratio. (liesmaa2018clinicalfeaturesof pages 1-2, liesmaa2018clinicalfeaturesof pages 2-4, liesmaa2018clinicalfeaturesof pages 4-5, zhou2021humancomplementc4b pages 12-13)

## 10. Diagnostics and differential diagnosis

**Practical sequence:** (1) review recurrent/unusual infections, autoimmune manifestations, and family history; (2) obtain properly handled **CH50** classical-pathway and **AH50** alternative-pathway functional assays, with C3/C4 concentrations; (3) interpret partial activity cautiously—retained C4A means a C4B-null patient need not have the absent CH50 expected in *complete* C4 deficiency; (4) establish **C4A versus C4B copy number and protein allotypes/expression** by validated isotype-specific methods; (5) if copies are present without protein, sequence the relevant C4B gene(s) with a method that distinguishes this highly homologous locus, and assess segregation and protein consequence. Repeat low complement testing when consumption, infection, autoimmune activity, or specimen mishandling may confound interpretation. This is a reasoned, guideline-consistent approach rather than a validated C4B-specific diagnostic criterion. (brodszki2020europeansocietyfor pages 3-5, zhou2021humancomplementc4b pages 1-2, zhou2021humancomplementc4b pages 5-7, liesmaa2018clinicalfeaturesof pages 4-5)

In the human study, C4A/C4B copies were assessed by genomic quantitative PCR; the molecular study additionally used isotype-resolved plasma immunofixation, restriction-fragment analyses, long-range PCR, and sequencing. Whole-exome panels can investigate complement genes, but short-read mapping and copy-number calling at RCCX require special validation; genome sequencing may help resolve structural haplotypes if interpreted with orthogonal copy-number/isotype assays. A targeted complement-deficiency panel could include *C4B*, *C4A*, *C1QA/C1QB/C1QC*, *C1R*, *C1S*, *C2*, and *C3* as a **suggested differential-diagnostic panel**, not a verified commercial test specification. Routine karyotyping, FISH, mitochondrial sequencing, repeat-expansion testing, liquid biopsy, and multi-omic testing have no established first-line role for isolated C4B loss; chromosomal microarray alone may not resolve the RCCX alleles. (liesmaa2018clinicalfeaturesof pages 1-2, zhou2021humancomplementc4b pages 5-7, brodszki2020europeansocietyfor pages 3-5)

The critical differential is **complete C4A plus C4B deficiency** versus isolated isotype loss; also distinguish acquired complement consumption in active lupus/infection from inherited absence, and other classical-pathway deficiencies. A serum total-C4 measurement **alone cannot classify C4B deficiency**: the cohort mean was 0.20 g/L and only 18.5% of tested C4B-null participants were below the laboratory C4 range. Imaging, biopsy, EEG, or organ-specific functional tests are warranted for a suspected **complication**, not for establishing the C4B genotype; kidney biopsy, for example, characterizes nephritis rather than proving C4B loss. No C4B-specific newborn-screening program or formal diagnostic scoring criterion was established. (liesmaa2018clinicalfeaturesof pages 4-5, rupert2002themolecularbasis pages 1-2, brodszki2020europeansocietyfor pages 3-5)

## 11. Outcome and prognosis

**No reliable isolated-C4B-specific survival rate, life expectancy, annual mortality, disability estimate, health-related quality-of-life score, or validated prognostic biomarker was found.** The source cohort found no significant excess of recurrent/invasive infections or autoimmune conditions against clinically referred controls, but its selection and limited follow-up do not prove absence of risk in the population. Severe childhood lupus, nephritis, and fatal CNS vasculitis in a published family occurred with **combined C4A/C4B deficiency**; they are inappropriate as an isolated-C4B prognosis. A C4B-mutant healthy subject demonstrates that an absent isotype can coexist with apparent health at ascertainment. Prognosis should be assessed through actual infections and independently established autoimmune/organ disease, rather than inferred from the genotype alone. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof pages 8-10, rupert2002themolecularbasis pages 1-2, zhou2021humancomplementc4b pages 1-2)

## 12. Treatment and implementation

**There is no established C4B-isotype replacement, genotype-directed drug, gene therapy, RNA therapy, cell therapy, or disease-specific surgical procedure in the retrieved evidence.** The applicable clinical implementation is risk-based management of *a person*, not automatic treatment of an asymptomatic laboratory genotype. The ESID/ERN RITA guidance for complement deficiencies recommends education, an emergency plan, routine vaccines with attention to conjugate **pneumococcal, Hib, MenACWY, and MenB** immunization, possible vaccine-response assessment, and periodic follow-up. Prompt evaluation and appropriate antibiotics are indicated for suspected serious infection; **long-term prophylactic penicillin or a macrolide is individualized and generally reserved for recurrent infections despite vaccination**, not automatically prescribed to every C4B-null person. Drug choice must account for the patient’s recorded adverse reactions; the sulfonamide/doxycycline associations are exploratory and do not prove universal intolerance. (brodszki2020europeansocietyfor pages 10-12, liesmaa2018clinicalfeaturesof pages 5-7)

Treat **confirmed lupus, nephritis, or autoimmune encephalitis according to that diagnosis** and specialist assessment, rather than claiming that immunosuppression repairs C4B. A C4B-deficient adolescent with anti-NMDA-receptor encephalitis improved after plasma exchange **plus rituximab** following unsuccessful initial IVIG/steroids; this uncontrolled, combined treatment **does not establish either therapy as C4B replacement**. C5 inhibitors discussed in complement guidelines treat other complement-mediated disorders and are **not C4B-deficiency therapy**. No C4B-specific treatment-response rate or comparative adverse-event rate is available. Suggested NCIT intervention *labels* for later ontology verification are **vaccination**, **antibiotic therapy**, **antibiotic prophylaxis**, **plasma exchange**, and **rituximab therapy**, each annotated with its actual indication and evidence level; the last two describe a comorbid encephalitis case. (zhou2021humancomplementc4b pages 12-13, brodszki2020europeansocietyfor pages 10-12)

## 13. Prevention

**Primary prevention of the inherited genotype** is not achieved by lifestyle or vaccines; reproductive counseling can explain familial RCCX haplotypes and the distinction between isolated and complete C4 loss. **Secondary prevention** is targeted family evaluation using complement function plus C4A/C4B-specific testing when an informative familial genotype is established; no evidence supports population newborn screening. **Tertiary prevention** comprises appropriate vaccination, rapid assessment of febrile illness, a personalized antibiotic/emergency plan, and monitoring/treating diagnosed organ disease. Standard sanitation and infection avoidance are reasonable general measures but not proven genotype-specific interventions. No validated dietary, smoking-cessation, or environmental-exposure intervention specifically changes C4B-deficiency penetrance. (brodszki2020europeansocietyfor pages 9-10, brodszki2020europeansocietyfor pages 10-12, brodszki2020europeansocietyfor pages 3-5)

## 14. Other species and naturally occurring disease

The documented disease entity and its C4A/C4B isotype distinction concern **humans (*Homo sapiens*, NCBI Taxon 9606)**. Mice (*Mus musculus*, NCBI Taxon 10090) have a functional *C4* locus rather than the same ordinary human two-isotype RCCX organization; a C4-knockout mouse is therefore **not** a naturally occurring human-C4B-null equivalent. A verified companion-animal breed, VBO identifier, naturally occurring veterinary C4B-specific syndrome, and orthologous NCBI Gene ID were not established in the retrieved primary evidence. Inheritance of a complement-gene defect is **not zoonotic transmission**; bacterial infections that may complicate immunodeficiency are a different question. (simoni2020complementc4aregulates pages 1-3, yang2004theintricaterole pages 2-4)

## 15. Model organisms and research applications

**Complete-C4 mouse knockout** models impaired immune-complex clearance, spontaneous antinuclear antibodies, glomerular immune-complex deposition, and glomerulonephritis; in one experiment all knockout females and most males produced ANA by 10 months. This models **total C4 loss**, and its severity must not be transferred to isolated human C4B deficiency. On a lupus-prone background, C4 loss amplified disease differently from C3 loss. (chen2000complementc4inhibits pages 1-2, einav2002complementc4is pages 1-2)

**Human-isotype gene-edited mice** expressing either human C4A or C4B, crossed into the autoreactive 564Igi model, directly test isotype function: C4A-expressing animals had fewer germinal centers, autoreactive B cells, autoantibodies, and memory B cells than C4B-expressing animals. They clarify differential self-antigen clearance, **not** the frequency or severity of disease in people missing C4B while retaining C4A. Relevant resources to check for individual alleles are MGI/IMSR for mice; a disease-validated C4B-specific patient iPSC, organoid, zebrafish, Drosophila, or naturally affected animal line was not identified. (simoni2020complementc4aregulates pages 1-3)

### Recent research and exact-source statements

The most directly informative C4B-specific human data remain the **21 June 2018** cohort and **26 October 2021** molecular study. The **2024** clinical review concerns complement disorders broadly, not a new C4B-specific natural-history or intervention trial. A **November 2024 medRxiv preprint**, using East-Asian MHC fine mapping, reported reduced **C4A** copy number and increased C4-associated HERV copy number as independent SLE risk signals; it should neither be represented as a peer-reviewed C4B-specific finding nor used to redefine this disorder. (liesmaa2018clinicalfeaturesof pages 1-2, zhou2021humancomplementc4b pages 1-2, yu2024finemappingslemhcassociations pages 1-4)

Useful **exact excerpts**, with evidence type and source URL:

* **Human cohort, Liesmaa et al., 21 June 2018:** “Thirty-two patients with no functional C4A, 87 patients with no C4B and 120 with normal amount of C4 genes were included.” [*PLOS ONE* 13:e0199305](https://doi.org/10.1371/journal.pone.0199305). The source also states: “Medical history was studied retrospectively from patients’ files.” (liesmaa2018clinicalfeaturesof pages 1-2)
* **Human cohort, same paper:** “Homozygous C4B deficiency was not associated with autoimmune condition(s).” Its exploratory post-infectious finding should be read alongside that negative result. (liesmaa2018clinicalfeaturesof pages 4-5, liesmaa2018clinicalfeaturesof media 01b7276e)
* **Human molecular cases, Zhou et al., 26 October 2021:** “in healthy White subject MS630, a C-nucleotide deletion at codon-755 led to frameshift mutations in his single C4B gene, which was a private mutation.” [*Frontiers in Immunology* 12:739430](https://doi.org/10.3389/fimmu.2021.739430). (zhou2021humancomplementc4b pages 1-2)
* **Model organism, Simoni et al., 3 November 2020:** “C4A-like 564Igi mice develop less humoral autoimmunity than C4B-like 564Igi mice.” [*Cell Reports* 33:108330](https://doi.org/10.1016/j.celrep.2020.108330). (simoni2020complementc4aregulates pages 1-3)
* **Clinical guidance, Brodszki et al., 2020:** “Current management strategies for complement disorders associated with infection include education, family testing, vaccinations, antibiotics and emergency planning.” [*Journal of Clinical Immunology* 40:576–591](https://doi.org/10.1007/s10875-020-00754-1). This is guidance for complement deficiency broadly, **not** a C4B-specific treatment trial. (brodszki2020europeansocietyfor pages 1-2, brodszki2020europeansocietyfor pages 10-12)

**Bibliographic limitation:** DOI links and source publication dates above were available; PMID numbers were **not verified** in the retrieved records and are therefore intentionally not invented. Likewise, suggested HPO/GO/CL/UBERON/NCIT terms should be matched to current ontology releases before import, and no unverified CHEBI or HGNC numeric identifiers have been assigned. (liesmaa2018clinicalfeaturesof pages 1-2, zhou2021humancomplementc4b pages 1-2, simoni2020complementc4aregulates pages 1-3)

References

1. (liesmaa2018clinicalfeaturesof pages 1-2): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

2. (liesmaa2018clinicalfeaturesof pages 4-5): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

3. (liesmaa2018clinicalfeaturesof pages 5-7): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

4. (rupert2002themolecularbasis pages 1-2): Kristi L Rupert, Joann M Moulds, Yan Yang, Frank C Arnett, Robert W Warren, John D Reveille, Barry L Myones, Carol A Blanchong, and C Yung Yu. The molecular basis of complete complement c4a and c4b deficiencies in a systemic lupus erythematosus patient with homozygous <i>c4a</i> and <i>c4b</i> mutant genes. The Journal of Immunology, 169:1570-1578, Aug 2002. URL: https://doi.org/10.4049/jimmunol.169.3.1570, doi:10.4049/jimmunol.169.3.1570. This article has 95 citations.

5. (liesmaa2018clinicalfeaturesof pages 2-4): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

6. (liesmaa2018clinicalfeaturesof pages 8-10): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

7. (wang2021complementc4infections pages 1-3): Hongbin Wang and Mengyao Liu. Complement c4, infections, and autoimmune diseases. Frontiers in Immunology, Jul 2021. URL: https://doi.org/10.3389/fimmu.2021.694928, doi:10.3389/fimmu.2021.694928. This article has 181 citations and is from a peer-reviewed journal.

8. (OpenTargets Search: -C4B): Open Targets Query (-C4B, 29 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

9. (zhou2021humancomplementc4b pages 1-2): Danlei Zhou, Michael Rudnicki, Gilbert T. Chua, Simon K. Lawrance, Bi Zhou, Joanne L. Drew, Fatima Barbar-Smiley, Taylor K. Armstrong, Miranda E. Hilt, Daniel J. Birmingham, Werner Passler, Jeffrey J. Auletta, Sasigarn A. Bowden, Robert P. Hoffman, Yee Ling Wu, Wael N. Jarjour, Chi Chiu Mok, Stacy P. Ardoin, Yu Lung Lau, and Chack Yung Yu. Human complement c4b allotypes and deficiencies in selected cases with autoimmune diseases. Frontiers in Immunology, Oct 2021. URL: https://doi.org/10.3389/fimmu.2021.739430, doi:10.3389/fimmu.2021.739430. This article has 25 citations and is from a peer-reviewed journal.

10. (zhou2021humancomplementc4b pages 12-13): Danlei Zhou, Michael Rudnicki, Gilbert T. Chua, Simon K. Lawrance, Bi Zhou, Joanne L. Drew, Fatima Barbar-Smiley, Taylor K. Armstrong, Miranda E. Hilt, Daniel J. Birmingham, Werner Passler, Jeffrey J. Auletta, Sasigarn A. Bowden, Robert P. Hoffman, Yee Ling Wu, Wael N. Jarjour, Chi Chiu Mok, Stacy P. Ardoin, Yu Lung Lau, and Chack Yung Yu. Human complement c4b allotypes and deficiencies in selected cases with autoimmune diseases. Frontiers in Immunology, Oct 2021. URL: https://doi.org/10.3389/fimmu.2021.739430, doi:10.3389/fimmu.2021.739430. This article has 25 citations and is from a peer-reviewed journal.

11. (liesmaa2018clinicalfeaturesof pages 7-8): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

12. (zhou2021humancomplementc4b pages 10-12): Danlei Zhou, Michael Rudnicki, Gilbert T. Chua, Simon K. Lawrance, Bi Zhou, Joanne L. Drew, Fatima Barbar-Smiley, Taylor K. Armstrong, Miranda E. Hilt, Daniel J. Birmingham, Werner Passler, Jeffrey J. Auletta, Sasigarn A. Bowden, Robert P. Hoffman, Yee Ling Wu, Wael N. Jarjour, Chi Chiu Mok, Stacy P. Ardoin, Yu Lung Lau, and Chack Yung Yu. Human complement c4b allotypes and deficiencies in selected cases with autoimmune diseases. Frontiers in Immunology, Oct 2021. URL: https://doi.org/10.3389/fimmu.2021.739430, doi:10.3389/fimmu.2021.739430. This article has 25 citations and is from a peer-reviewed journal.

13. (liesmaa2018clinicalfeaturesof media 01b7276e): Inka Liesmaa, Riitta Paakkanen, Asko Järvinen, Ville Valtonen, and Marja-Liisa Lokki. Clinical features of patients with homozygous complement c4a or c4b deficiency. PLoS ONE, 13:e0199305, Jun 2018. URL: https://doi.org/10.1371/journal.pone.0199305, doi:10.1371/journal.pone.0199305. This article has 34 citations and is from a peer-reviewed journal.

14. (simoni2020complementc4aregulates pages 1-3): Léa Simoni, Jessy Presumey, Cees E. van der Poel, Carlos Castrillon, Sarah E. Chang, Paul J. Utz, and Michael C. Carroll. Complement c4a regulates autoreactive b cells in murine lupus. Cell reports, 33:108330-108330, Nov 2020. URL: https://doi.org/10.1016/j.celrep.2020.108330, doi:10.1016/j.celrep.2020.108330. This article has 26 citations and is from a highest quality peer-reviewed journal.

15. (rupert2002themolecularbasis pages 7-8): Kristi L Rupert, Joann M Moulds, Yan Yang, Frank C Arnett, Robert W Warren, John D Reveille, Barry L Myones, Carol A Blanchong, and C Yung Yu. The molecular basis of complete complement c4a and c4b deficiencies in a systemic lupus erythematosus patient with homozygous <i>c4a</i> and <i>c4b</i> mutant genes. The Journal of Immunology, 169:1570-1578, Aug 2002. URL: https://doi.org/10.4049/jimmunol.169.3.1570, doi:10.4049/jimmunol.169.3.1570. This article has 95 citations.

16. (zhou2021humancomplementc4b pages 13-15): Danlei Zhou, Michael Rudnicki, Gilbert T. Chua, Simon K. Lawrance, Bi Zhou, Joanne L. Drew, Fatima Barbar-Smiley, Taylor K. Armstrong, Miranda E. Hilt, Daniel J. Birmingham, Werner Passler, Jeffrey J. Auletta, Sasigarn A. Bowden, Robert P. Hoffman, Yee Ling Wu, Wael N. Jarjour, Chi Chiu Mok, Stacy P. Ardoin, Yu Lung Lau, and Chack Yung Yu. Human complement c4b allotypes and deficiencies in selected cases with autoimmune diseases. Frontiers in Immunology, Oct 2021. URL: https://doi.org/10.3389/fimmu.2021.739430, doi:10.3389/fimmu.2021.739430. This article has 25 citations and is from a peer-reviewed journal.

17. (rupert2002themolecularbasis pages 5-6): Kristi L Rupert, Joann M Moulds, Yan Yang, Frank C Arnett, Robert W Warren, John D Reveille, Barry L Myones, Carol A Blanchong, and C Yung Yu. The molecular basis of complete complement c4a and c4b deficiencies in a systemic lupus erythematosus patient with homozygous <i>c4a</i> and <i>c4b</i> mutant genes. The Journal of Immunology, 169:1570-1578, Aug 2002. URL: https://doi.org/10.4049/jimmunol.169.3.1570, doi:10.4049/jimmunol.169.3.1570. This article has 95 citations.

18. (brodszki2020europeansocietyfor pages 10-12): Nicholas Brodszki, Ashley Frazer-Abel, Anete S. Grumach, Michael Kirschfink, Jiri Litzman, Elena Perez, Mikko R. J. Seppänen, Kathleen E. Sullivan, and Stephen Jolles. European society for immunodeficiencies (esid) and european reference network on rare primary immunodeficiency, autoinflammatory and autoimmune diseases (ern rita) complement guideline: deficiencies, diagnosis, and management. Journal of Clinical Immunology, 40:576-591, Feb 2020. URL: https://doi.org/10.1007/s10875-020-00754-1, doi:10.1007/s10875-020-00754-1. This article has 132 citations and is from a domain leading peer-reviewed journal.

19. (wang2021complementc4infections pages 8-9): Hongbin Wang and Mengyao Liu. Complement c4, infections, and autoimmune diseases. Frontiers in Immunology, Jul 2021. URL: https://doi.org/10.3389/fimmu.2021.694928, doi:10.3389/fimmu.2021.694928. This article has 181 citations and is from a peer-reviewed journal.

20. (brodszki2020europeansocietyfor pages 2-3): Nicholas Brodszki, Ashley Frazer-Abel, Anete S. Grumach, Michael Kirschfink, Jiri Litzman, Elena Perez, Mikko R. J. Seppänen, Kathleen E. Sullivan, and Stephen Jolles. European society for immunodeficiencies (esid) and european reference network on rare primary immunodeficiency, autoinflammatory and autoimmune diseases (ern rita) complement guideline: deficiencies, diagnosis, and management. Journal of Clinical Immunology, 40:576-591, Feb 2020. URL: https://doi.org/10.1007/s10875-020-00754-1, doi:10.1007/s10875-020-00754-1. This article has 132 citations and is from a domain leading peer-reviewed journal.

21. (wang2021complementc4infections pages 3-4): Hongbin Wang and Mengyao Liu. Complement c4, infections, and autoimmune diseases. Frontiers in Immunology, Jul 2021. URL: https://doi.org/10.3389/fimmu.2021.694928, doi:10.3389/fimmu.2021.694928. This article has 181 citations and is from a peer-reviewed journal.

22. (chen2000complementc4inhibits pages 1-2): Zhibin Chen, Sergei B. Koralov, and Garnett Kelsoe. Complement c4 inhibits systemic autoimmunity through a mechanism independent of complement receptors cr1 and cr2. The Journal of Experimental Medicine, 192:1339-1352, Nov 2000. URL: https://doi.org/10.1084/jem.192.9.1339, doi:10.1084/jem.192.9.1339. This article has 204 citations.

23. (brodszki2020europeansocietyfor pages 3-5): Nicholas Brodszki, Ashley Frazer-Abel, Anete S. Grumach, Michael Kirschfink, Jiri Litzman, Elena Perez, Mikko R. J. Seppänen, Kathleen E. Sullivan, and Stephen Jolles. European society for immunodeficiencies (esid) and european reference network on rare primary immunodeficiency, autoinflammatory and autoimmune diseases (ern rita) complement guideline: deficiencies, diagnosis, and management. Journal of Clinical Immunology, 40:576-591, Feb 2020. URL: https://doi.org/10.1007/s10875-020-00754-1, doi:10.1007/s10875-020-00754-1. This article has 132 citations and is from a domain leading peer-reviewed journal.

24. (zhou2021humancomplementc4b pages 5-7): Danlei Zhou, Michael Rudnicki, Gilbert T. Chua, Simon K. Lawrance, Bi Zhou, Joanne L. Drew, Fatima Barbar-Smiley, Taylor K. Armstrong, Miranda E. Hilt, Daniel J. Birmingham, Werner Passler, Jeffrey J. Auletta, Sasigarn A. Bowden, Robert P. Hoffman, Yee Ling Wu, Wael N. Jarjour, Chi Chiu Mok, Stacy P. Ardoin, Yu Lung Lau, and Chack Yung Yu. Human complement c4b allotypes and deficiencies in selected cases with autoimmune diseases. Frontiers in Immunology, Oct 2021. URL: https://doi.org/10.3389/fimmu.2021.739430, doi:10.3389/fimmu.2021.739430. This article has 25 citations and is from a peer-reviewed journal.

25. (brodszki2020europeansocietyfor pages 9-10): Nicholas Brodszki, Ashley Frazer-Abel, Anete S. Grumach, Michael Kirschfink, Jiri Litzman, Elena Perez, Mikko R. J. Seppänen, Kathleen E. Sullivan, and Stephen Jolles. European society for immunodeficiencies (esid) and european reference network on rare primary immunodeficiency, autoinflammatory and autoimmune diseases (ern rita) complement guideline: deficiencies, diagnosis, and management. Journal of Clinical Immunology, 40:576-591, Feb 2020. URL: https://doi.org/10.1007/s10875-020-00754-1, doi:10.1007/s10875-020-00754-1. This article has 132 citations and is from a domain leading peer-reviewed journal.

26. (yang2004theintricaterole pages 2-4): Y. Yang, E.K. Chung, B. Zhou, K. Lhotta, L.A. Hebert, D.J. Birmingham, B.H. Rovin, and Y. Yu. The Intricate Role of Complement Component C4 in Human Systemic Lupus Erythematosus, pages 98-132. KARGER, Jan 2003. URL: https://doi.org/10.1159/000075689, doi:10.1159/000075689. This article has 190 citations.

27. (einav2002complementc4is pages 1-2): Shirit Einav, Olga O. Pozdnyakova, Minghe Ma, and Michael C. Carroll. Complement c4 is protective for lupus disease independent of c31. The Journal of Immunology, 168:1036-1041, Feb 2002. URL: https://doi.org/10.4049/jimmunol.168.3.1036, doi:10.4049/jimmunol.168.3.1036. This article has 118 citations.

28. (yu2024finemappingslemhcassociations pages 1-4): Chae-Yeon Yu, Dong Mun Shin, Sung Min Kim, Yui Taek Lee, Sungwon Jeon, Sehwan Chun, So-Young Bang, Hye-Soon Lee, Xianyong Yin, Yong Cui, Xuejun Zhang, Jong Bhak, Soon Ji Yoo, Young Jin Kim, Bong-Jo Kim, Sang-Cheol Bae, and Kwangwoo Kim. Fine-mapping sle-mhc associations revealed independent contributions of hla missense variants and c4 copy number variations. MedRxiv, Nov 2024. URL: https://doi.org/10.1101/2024.11.21.24317596, doi:10.1101/2024.11.21.24317596. This article has 0 citations.

29. (brodszki2020europeansocietyfor pages 1-2): Nicholas Brodszki, Ashley Frazer-Abel, Anete S. Grumach, Michael Kirschfink, Jiri Litzman, Elena Perez, Mikko R. J. Seppänen, Kathleen E. Sullivan, and Stephen Jolles. European society for immunodeficiencies (esid) and european reference network on rare primary immunodeficiency, autoinflammatory and autoimmune diseases (ern rita) complement guideline: deficiencies, diagnosis, and management. Journal of Clinical Immunology, 40:576-591, Feb 2020. URL: https://doi.org/10.1007/s10875-020-00754-1, doi:10.1007/s10875-020-00754-1. This article has 132 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Complement_Component_4B_Deficiency-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000038 I have extracted Table 2 from page 6, which compares autoimmune conditions across three groups: homozygous C4A-deficient, homozygou](Complement_Component_4B_Deficiency-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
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
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

1 of 2 terms resolved to a current term; the rest could not be looked up either way.