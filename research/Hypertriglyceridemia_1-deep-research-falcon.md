---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T14:04:52.816247'
end_time: '2026-12-14T14:12:55.652994'
duration_seconds: 482.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypertriglyceridemia 1
  mondo_id: MONDO:0007788
  category: Complex
  causal_genes: APOA5
  omim_id: OMIM:145750
  synonyms: hypertriglyceridemia, familial
provider_config:
  trajectory_id: 07b5a651-0b3c-4f11-8a0b-99dcac5092c2
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 07b5a651-0b3c-4f11-8a0b-99dcac5092c2
trajectory_id: 07b5a651-0b3c-4f11-8a0b-99dcac5092c2
answer_status: successful
citation_count: 83
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 31
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 21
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
  path: Hypertriglyceridemia_1-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Hypertriglyceridemia_1-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000050 I have successfully extracted Table 1,
    which compares the plasma triglyceride (TG) levels in 12-week-old male and female
    wild-type '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypertriglyceridemia 1
- **MONDO ID:** MONDO:0007788 (if available)
- **Causal gene(s):** APOA5
- **OMIM:** OMIM:145750
- **Synonyms:** hypertriglyceridemia, familial
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypertriglyceridemia 1** covering all of the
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

# Hypertriglyceridemia 1: APOA5-associated disease characteristics

**Disease scope.** This report concerns **APOA5**, which encodes apolipoprotein A-V, and the hypertriglyceridemia phenotype associated with **OMIM 145750**; it does not treat every familial hypertriglyceridemia or every numbered hypertriglyceridemia as the same genetic disease. Rare **biallelic pathogenic APOA5 variants** can produce familial chylomicronemia syndrome (FCS), whereas a single pathogenic allele or common APOA5 risk alleles more often contribute to a variable, complex hypertriglyceridemia phenotype. The literature explicitly distinguishes these situations: “common polymorphisms of APOA5 … are sometimes misattributed as being causal for chylomicronemia, when they are merely risk alleles.” **MONDO:0007788 is the identifier supplied for this entry, but its current database cross-reference could not be independently verified from the retrieved records.** (perera2023geneticvariationin pages 1-2, caussy2014anapoa53 pages 1-2)

**Evidence convention.** “APOA5-specific” below denotes observations in genotyped APOA5 families or experimental APOA5 systems. Statistics from FCS registries and treatment trials usually combine **multiple causal genes** and must not be interpreted as APOA5-specific penetrance, prognosis, or drug efficacy. The evidence comprises published family observations, aggregated registries, experiments, and trials—not access to individual electronic health records. (dussaillant2012apoa5q97xmutation pages 1-2, bashir2024ethnicdiversityand pages 1-2, bashir2024ethnicdiversityand pages 3-4, NCT04568434 chunk 1)

## 1. Disease information and identifiers

Hypertriglyceridemia is excess circulating triglyceride (TG); **≥150 mg/dL (1.7 mmol/L)** is a commonly used biochemical threshold, while sustained fasting TG of approximately **≥885 mg/dL (10 mmol/L)** indicates chylomicronemia and substantial pancreatitis concern. Severe APOA5 deficiency impairs clearance of triglyceride-rich lipoproteins (TRLs), especially intestinal chylomicrons, and may cause recurrent abdominal pain or pancreatitis. Milder familial hypertriglyceridemia can instead involve VLDL-rich, multifactorial disease; **Fredrickson type I, IV, and V are lipoprotein phenotypes, not interchangeable APOA5 diagnoses**. (vasiluev2022aclinicalcase pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2, perera2023geneticvariationin pages 1-2, albers2014homozygosityfora pages 1-2)

- **Disease identifier:** OMIM **145750**, cited for hypertriglyceridemia in a primary APOA5 regulatory study; **MONDO:0007788**, provided by the question but not independently cross-validated. **APOA5 gene OMIM 606368** is a *gene* identifier, not the disease entry. The broader FCS phenotype has separately been described as **OMIM 238600**. (caussy2014anapoa53 pages 1-2, perera2023geneticvariationin pages 1-2)
- **Useful descriptive names:** APOA5-associated hypertriglyceridemia; familial hypertriglyceridemia; APOA5 deficiency; APOA5-associated familial chylomicronemia **only when the molecular and clinical criteria fit**. “Hyperchylomicronemia” and “type V hyperlipoproteinemia” describe particular presentations, not synonyms for every carrier. (marcais2005apoa5q139xtruncation pages 1-2, perera2023geneticvariationin pages 1-2, mendozabarbera2013structuralandfunctional pages 1-2)
- **Coding/ontology caution:** ICD-10 **E78.1** is a broad code for pure hyperglyceridemia, not an APOA5-genotype code. A verified disease-specific Orphanet identifier, ICD-11 leaf code, and MeSH identifier for **this precise MONDO–OMIM–APOA5 combination** were not established in the available evidence; avoid assigning an FCS-specific code to every patient with an APOA5 risk allele. Open Targets links APOA5 to broad hypertriglyceridemia and FCS concepts but does not settle that exact crosswalk. (OpenTargets Search: hypertriglyceridemia-APOA5, perera2023geneticvariationin pages 1-2)

## 2. Etiology, risk, protection, and gene–environment interactions

**Primary genetic cause:** rare germline APOA5 loss of function, including nonsense, frameshift, or secretion-defective in-frame deletion alleles. Homozygosity or two pathogenic alleles in trans can cause profound chylomicronemia; monoallelic truncations show incomplete and variable expression. Common **p.Ser19Trp**, **p.Gly185Cys**, and the APOA5*2 regulatory haplotype raise susceptibility but should not alone be classified as monogenic FCS. Other relevant genes—**LPL, APOC2, GPIHBP1, LMF1**—are alternative FCS causes and can also modify an APOA5-associated phenotype; they are **not additional causal genes assigned to this APOA5-specific entry**. (perera2023geneticvariationin pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2, marcais2005apoa5q139xtruncation pages 1-2, caussy2014anapoa53 pages 1-2, vasiluev2022aclinicalcase pages 1-2)

**Non-genetic amplifiers:** dietary fat exposure, obesity, insulin resistance or uncontrolled diabetes, alcohol, pregnancy, hypothyroidism, renal disease, and some medications. In one APOA5-deficient infant, TG fell from **2,230 mg/dL while breast-fed to 201 mg/dL after weaning**, although circulating apoA-V remained undetectable: diet altered expression of the phenotype, not the inherited lesion. A separate patient carrying APOA5 p.Gly185Cys and a functionally impaired LPL allele reached **21.4 mmol/L** during alcohol-associated pancreatitis and remained near normal for approximately **three years of abstinence**; this is compelling case-level, not population-level, interaction evidence. Protective *exposures* include avoiding alcohol and individual dietary triggers, improving glycemia, and maintaining appropriate weight/activity. No independently validated APOA5-specific protective genotype or absolute risk reduction was identified. (albers2014homozygosityfora pages 1-2, yang2021digenicinheritanceand pages 1-2, vasiluev2022aclinicalcase pages 1-2)

## 3. Phenotypes and quality of life

The following **HPO suggestions are candidate annotations**, not verified frequencies for OMIM 145750. Severe manifestations are enriched in **biallelic FCS**; a heterozygote may have normal TG. (perera2023geneticvariationin pages 1-2, marcais2005apoa5q139xtruncation pages 1-2)

| Phenotype; suggested HPO term | Type and presentation | Onset, course, frequency, and effect |
|---|---|---|
| Hypertriglyceridemia — **HP:0002155**; chylomicronemia — verify HPO identifier before import | Laboratory abnormality; potentially milky/lactescent plasma | Persistent or fluctuating, from infancy to adulthood depending on genotype and triggers. Extremely high levels occurred in an APOA5-deficient boy by **18 months**, and in Q97X sisters from early adulthood. **No reliable APOA5-only population frequency** is available. (vasiluev2022aclinicalcase pages 2-5, dussaillant2012apoa5q97xmutation pages 1-2) |
| Recurrent abdominal pain — **HP:0002027**; acute pancreatitis — **HP:0001733** | Symptoms and potentially life-threatening complication | Episodic, often precipitated by extreme TG or pregnancy. In a **mixed-gene** UK registry, unexplained abdominal pain affected **84% of FCS versus 52% of multifactorial chylomicronemia (MCS)**, and acute pancreatitis **84% versus 60%**; these are **not APOA5-specific percentages**. (bashir2024ethnicdiversityand pages 1-2) |
| Eruptive xanthomas — **HP:0001012**; hepatosplenomegaly — **HP:0001433** | Physical signs | Variable and typically associated with marked lipemia; both xanthoma-like lesions and hepatosplenomegaly were described in an APOA5 frameshift-affected child. Denominators for this genotype are unavailable. (vasiluev2022aclinicalcase pages 2-5) |
| Reduced HDL cholesterol — **HP:0003233**, provisional ontology match | Laboratory abnormality | Can accompany marked hypertriglyceridemia: the breast-fed APOA5-deficient infant had HDL cholesterol **26 mg/dL**. Not obligatory or diagnostic. (albers2014homozygosityfora pages 1-2) |

These are **metabolic**, not defined behavioral or primary neuropsychiatric phenotypes. Pancreatitis, food restrictions, fatigue, and abdominal pain can impair schooling, work, and social life. In a **33-person mixed-genotype FCS** survey published **15 February 2024**, abdominal pain was the initial symptom for **20**, participants reported a mean **2.5 pancreatitis attacks in the preceding year**, and the mean FCS Symptoms and Impacts Scale impact score was **2.1/4**. These self-reports quantify FCS burden, **not an APOA5-only quality-of-life estimate**. [Brown et al., *Patient Related Outcome Measures* 2024; DOI: https://doi.org/10.2147/PROM.S441583.] (brown2024crosssectionalquantitativeevaluation pages 1-2)

## 4. Genetic and molecular characteristics

**Gene annotation:** **APOA5**, apolipoprotein A-V, human Ensembl **ENSG00000110243**, in the **APOA1–APOC3–APOA4–APOA5 cluster at 11q23.3**; gene OMIM **606368**. The initiating alleles discussed here are **germline**, not somatic tumor mutations. An APOA5 coding/regulatory change must be interpreted by zygosity, segregation, variant effect, ancestry-aware population frequency, and clinical context: a computational prediction by itself does **not** establish pathogenicity. Many rare missense changes remain **variants of uncertain significance (VUS)**. (OpenTargets Search: hypertriglyceridemia-APOA5, dussaillant2012apoa5q97xmutation pages 1-2, caussy2014anapoa53 pages 1-2, perera2023geneticvariationin pages 1-2)

The human evidence table below separates rare familial lesions from common susceptibility alleles. **Important nomenclature caveat:** for the 2022 deletion, the primary abstract prints **p.Tyr194Gly*68**, whereas a normalized frameshift-style description would require transcript-level checking; retain the published spelling in clinical records until independently validated. Likewise, exact cDNA assignments for older Q97X/Q139X reports should be checked against a specified APOA5 transcript before database ingestion. (vasiluev2022aclinicalcase pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2, marcais2005apoa5q139xtruncation pages 1-2)

| APOA5 allele | Origin/zygosity and phenotype | Evidence, publication date, and DOI |
|---|---|---|
| **c.289C>T; p.Gln97Ter (Q97X)** | Germline homozygous nonsense variant in two sisters from a consanguineous Chilean family; both had TG **>112 mmol/L**. The proband developed pancreatitis during pregnancy; her sister had recurrent pancreatitis. | Causal segregation and homozygosity mapping; absent from unaffected relatives and unrelated controls. Dussaillant et al., **20 Nov 2012**. [doi:10.1186/1471-2350-13-106](https://doi.org/10.1186/1471-2350-13-106) (dussaillant2012apoa5q97xmutation pages 1-2) |
| **c.415C>T; p.Gln139Ter (Q139X)** | Germline founder truncation identified heterozygously and homozygously; **5/9 carriers** had hyperchylomicronemia. Severe disease in heterozygotes depended strongly on a second TG-raising APOA5 haplotype, demonstrating incomplete penetrance and modifier effects. | Family segregation, haplotype, lipoprotein kinetics, and reduced LPL mass/activity. Marçais et al., **Oct 2005**. [doi:10.1172/JCI24471](https://doi.org/10.1172/JCI24471) (marcais2005apoa5q139xtruncation pages 1-2) |
| **c.16_39del; p.Ala6_Ala13del** | Germline homozygous in-frame signal-peptide deletion in an 11-month-old boy; TG was **2,230 mg/dL while breast-fed** but **201 mg/dL after weaning**. ApoA-V remained undetectable, illustrating a strong dietary interaction. | Hepatocyte-expression experiments showed intracellular missorting to lipid droplets and failed secretion; post-heparin LPL activity was normal. Albers et al., **Mar 2014**. [doi:10.1016/j.atherosclerosis.2013.12.009](https://doi.org/10.1016/j.atherosclerosis.2013.12.009) (albers2014homozygosityfora pages 1-2) |
| **NM_052968:c.579_592delATACGCCGAGAGCC; p.Tyr194GlyfsTer68** | Germline homozygous frameshift in a 4-year-old boy from a consanguineous family; TG **>55 mmol/L**, lactescent plasma, hepatosplenomegaly, pancreatic inflammation, and xanthoma-like lesions. Both parents were heterozygous; an LPL p.Asp36Asn allele modified severity. | Family segregation and clinical characterization. Vasiluev et al., **14 Jun 2022**. [doi:10.3390/genes13061062](https://doi.org/10.3390/genes13061062) (vasiluev2022aclinicalcase pages 1-2, vasiluev2022aclinicalcase pages 2-5) |
| **p.Leu253Pro** | Rare homozygous missense variant in a 5-year-old girl with severe HTG and no other identified TG-raising variants. This is an unusually well-supported functional missense allele; the evidence should **not** be generalized to other rare APOA5 missense variants. | Impaired liposome binding, loss of sortilin and SorLA/LR11 binding, and abnormal inhibition rather than enhancement of LPL activity. Mendoza-Barberá et al., **Mar 2013**. [doi:10.1194/jlr.M031195](https://doi.org/10.1194/jlr.M031195) (mendozabarbera2013structuralandfunctional pages 1-2, perera2023geneticvariationinb pages 9-11) |
| **c.56C>G; p.Ser19Trp; rs3135506** | Common/intermediate-effect **risk allele**, especially described in European-ancestry populations; can raise TG and contribute to polygenic or multifactorial chylomicronemia but is **not sufficient for a monogenic diagnosis**. | Contemporary expert review emphasizes frequent misattribution of this polymorphism as directly causal. Perera and Hegele, **Apr 2024**. [doi:10.1097/MOL.0000000000000916](https://doi.org/10.1097/MOL.0000000000000916) (perera2023geneticvariationin pages 1-2) |
| **c.553G>T; p.Gly185Cys; rs2075291** | Common/intermediate-effect **risk allele**, particularly enriched in East Asian populations; homozygosity may substantially increase susceptibility, but the allele alone should not automatically establish monogenic FCS. Reported frequency varies markedly by ancestry. | Review-based classification plus a 2024 severe-HTG series in which three patients were homozygous and one heterozygous; interpretation requires polygenic and secondary-factor context. Perera and Hegele, **Apr 2024**; Suzuki et al., **9 Feb 2024** online. [doi:10.1097/MOL.0000000000000916](https://doi.org/10.1097/MOL.0000000000000916); [doi:10.1507/endocrj.EJ23-0438](https://doi.org/10.1507/endocrj.EJ23-0438) (suzuki2024geneticandbiochemical pages 4-5, suzuki2024geneticandbiochemical pages 1-2, perera2023geneticvariationin pages 1-2) |
| **NM_052968.4:c.*158T>C; rs2266788** — risk allele is **c.*158C** relative to the reference **T** allele | Common APOA5*2 3′-UTR **risk allele**, not a monogenic FCS allele; APOA5*2 occurs at approximately **7%** in European-descent populations, and c.*158C carriers have about **20–30% higher TG**. | c.*158C creates a functional hepatic miR-485-5p binding site and reduces reporter expression; the effect was reversed by miR-485-5p inhibition. Caussy et al., **2 Jan 2014**. [doi:10.1016/j.ajhg.2013.12.001](https://doi.org/10.1016/j.ajhg.2013.12.001) (caussy2014anapoa53 pages 1-2) |


*Table: Primary human studies illustrate the spectrum from highly penetrant biallelic loss-of-function alleles to incompletely penetrant truncations and common susceptibility alleles. Common p.Ser19Trp, p.Gly185Cys, and c.*158C variants should be treated as risk factors—not as standalone proof of monogenic familial chylomicronemia.*

One APOA5*2 allele creates a **miR-485-5p-binding site** in the 3′ UTR; in the original reporter experiments, the variant reduced expression and a miRNA inhibitor reversed that effect. This is **post-transcriptional regulation**, not proof of an APOA5-specific DNA-methylation disease mechanism. Separately, a human-tissue/cell study found lower APOA5-cluster promoter methylation in liver and re-expression after demethylating intestinal cells; it establishes regulatory potential, **not clinical diagnostic utility**. A case series of **four** severely affected patients published online **9 February 2024** found three homozygous and one heterozygous for **rs2075291**, together with obesity/diabetes or other variation; it should not be interpreted as proving that p.Gly185Cys alone is fully penetrant FCS. Its exploratory lipidomics showed sphingomyelin and glycerophospholipid differences, without an independently validated APOA5-specific biomarker. [Caussy et al., 2014, https://doi.org/10.1016/j.ajhg.2013.12.001; Guardiola et al., 2014, https://doi.org/10.1016/j.atherosclerosis.2014.10.029; Suzuki et al., 2024, https://doi.org/10.1507/endocrj.EJ23-0438.] (caussy2014anapoa53 pages 1-2, guardiola2014tissuespecificdnamethylation pages 1-2, suzuki2024geneticandbiochemical pages 1-2, suzuki2024geneticandbiochemical pages 4-5)

Large recurrent chromosomal rearrangements, anticipation, germline mosaicism, and a characteristic APOA5-disease-specific methylation signature were **not demonstrated** in the reviewed material. A second-gene **LPL p.Asp36Asn** allele was proposed as a severity modifier within one APOA5 frameshift family; this inference should not be generalized to every patient. (vasiluev2022aclinicalcase pages 1-2)

## 5. Environmental information

There is **no infectious agent, zoonotic transmission, radiation exposure, or established occupational toxin** causing APOA5-associated inherited hypertriglyceridemia. Clinically relevant environmental exposures are chiefly nutritional and metabolic: dietary fat increases chylomicron substrate; alcohol and uncontrolled diabetes can amplify triglyceridemia; pregnancy is a particularly consequential period for patients with markedly impaired lipolysis. Smoking is relevant to overall vascular health, but an APOA5-specific causal smoking effect was not established by these sources. The primary breast-feeding/weaning case and alcohol-abstinence case demonstrate large **within-person** variation. (albers2014homozygosityfora pages 1-2, yang2021digenicinheritanceand pages 1-2, vasiluev2022aclinicalcase pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—upstream to downstream:**

1. **Germline APOA5 loss-of-function or secretion-defective variation leads to** reduced effective circulating apoA-V; a signal-peptide deletion causes hepatocyte mis-sorting instead of secretion, while a carboxyl-terminal truncation causes loss of a regulatory interaction. **These variant-specific steps are demonstrated; they are not assumed for every missense variant.** (albers2014homozygosityfora pages 1-2, chen2024carboxylterminalsequencesin pages 1-2)
2. **Reduced functional apoA-V leads to** less suppression of the hepatic **ANGPTL3/ANGPTL8** complex; this **results in** stronger ANGPTL3/8-mediated LPL inhibition and release of LPL from cellular binding sites. **This step is directly supported in biochemical/cell experiments and mice; extrapolation of its quantitative contribution to every human allele is inferred.** (chen2024carboxylterminalsequencesin pages 1-2, yang2023hypertriglyceridemiainapoa5–– pages 1-2)
3. **Less retained, active LPL at GPIHBP1-bearing capillary endothelium leads to** weaker intravascular hydrolysis and clearance of chylomicron/VLDL TG; this **results in** accumulation of TG-rich particles and fasting or postprandial hypertriglyceridemia. Intracapillary LPL reduction was demonstrated directly in **mouse heart and brown-adipose capillaries**, rather than directly imaged in affected humans. (yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2)
4. **Branch A:** severe, sustained chylomicron accumulation **leads to** pancreatitis susceptibility; pancreatic microvascular disturbance and local generation of lipotoxic fatty acids are biologically plausible downstream mediators, **inferred rather than specifically demonstrated for APOA5-genotyped human pancreata**. The clinical result can be abdominal pain, acute attacks, and pancreatic injury. (vasiluev2022aclinicalcase pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2, bashir2024ethnicdiversityand pages 1-2)
5. **Branch B:** excess VLDL/remnant exposure in more multifactorial disease **may lead to** atherosclerotic risk; it is **not valid to infer a uniform coronary-event rate from the TG concentration of biallelic FCS**, where particle composition differs. (marcais2005apoa5q139xtruncation pages 1-2, bashir2024ethnicdiversityand pages 1-2, perera2023geneticvariationin pages 1-2)

**Experimental detail and competing explanations.** In the primary 2023 *JCI* experiment, capillary LPL staining and intravenous antibody binding were reduced in **Apoa5−/−** mouse heart and brown fat; **recombinant APOA5 or an ANGPTL3/8-blocking antibody restored intracapillary LPL and lowered plasma TG**. In the 2024 *PNAS* experiment, full-length but not C-terminally truncated APOA5 blocked ANGPTL3/8 activity and LPL detachment from cultured cells. The authors’ abstract states: “**WT-APOA5, but not APOA5Δ40, increased intracapillary LPL levels and reduced plasma TG levels in Apoa5−/− mice**.” Earlier proposals involving direct LPL activation or TRL binding to endothelial proteoglycans may contribute in particular assays; the ANGPTL3/8–capillary-LPL mechanism has stronger recent direct experimental support. [Yang et al., published **12 October 2023**, https://doi.org/10.1172/JCI172600; Chen et al., published **16 April 2024**, https://doi.org/10.1073/pnas.2322332121.] (yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2, yang2024apoa5deficiencycauses pages 1-2)

**Cell/process/ontology suggestions:** hepatocyte **CL:0000182**—apoA-V production and secretion; vascular endothelial cell **CL:0000115**—GPIHBP1-mediated LPL positioning; adipocyte **CL:0000136** and cardiomyocyte **CL:0000746**—TRL-derived fuel utilization. Candidate GO biological-process concepts are **lipid metabolic process GO:0006629**, **triglyceride metabolic process GO:0006641**, **lipoprotein metabolic process GO:0042157**, and **response to lipid GO:0033993**; use a GO release to verify exact preferred labels before import. Subcellular compartments include the hepatocyte **endoplasmic reticulum, GO:0005783**, secretory pathway and lipid droplet **GO:0005811**, and extracellular capillary lumen; the latter is an **anatomical space**, not a cellular organelle. Immune inflammation and oxidative injury are primarily **downstream pancreatitis mechanisms**, not established primary defects of APOA5. (albers2014homozygosityfora pages 1-2, yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2)

**Profiling/advanced methods:** a 2024 four-person lipidomics study suggested increased serum sphingomyelin and some glycerophospholipids, with phosphatidylcholine, lysophosphatidylinositol and sphingomyelin tending to be higher in those with pancreatitis; these exploratory trends do **not** define a validated diagnostic signature. No reproducible APOA5-genotype-specific single-cell, spatial-transcriptomic, CRISPR-screen, or integrated multi-omics patient classifier was established in the retrieved evidence. (suzuki2024geneticandbiochemical pages 1-2)

## 7. Anatomical structures

The **liver** (**UBERON:0002107**) is the primary source of secreted apoA-V. The principal physiological site of impaired TG processing is the **capillary vascular lumen/endothelium**, experimentally demonstrated in **heart** (**UBERON:0000948**) and **brown adipose tissue**; **skeletal muscle** (**UBERON:0001134**) and white adipose tissue participate in systemic lipid use/storage. The **pancreas** (**UBERON:0001264**) is a secondary target of severe lipemia and pancreatitis; skin can display eruptive xanthomas, and liver/spleen can enlarge. These are **systemic metabolic and vascular effects**, with no characteristic unilateral or lateralized site. UBERON terms for brown fat, capillary, skin, and spleen should be checked against the target ontology release before insertion. (yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2, vasiluev2022aclinicalcase pages 2-5, albers2014homozygosityfora pages 1-2)

## 8. Temporal development

Genetic susceptibility is present from conception, but **clinical onset is variable**. Documented APOA5 cases include chylomicronemia in an **11-month-old infant**, an APOA5 frameshift-affected child with TG **55 mmol/L at 1.5 years**, and Q97X homozygous sisters first exhibiting severe disease in their **twenties and thirties**, exacerbated during pregnancy. Q139X carriers could temporarily normalize TG through diet/activity and later relapse. Thus the appropriate course annotation is **lifelong susceptibility with persistent or episodically exacerbated biochemical expression**, not a fixed pediatric stage sequence or inevitable progression. (albers2014homozygosityfora pages 1-2, vasiluev2022aclinicalcase pages 2-5, dussaillant2012apoa5q97xmutation pages 1-2, marcais2005apoa5q139xtruncation pages 1-2)

For context **across FCS genes**, the 2024 UK registry found median symptom onset **15.0 years** in FCS versus **34.0 years** in MCS and median first pancreatitis **24.0 versus 33.5 years**, respectively. These medians **cannot be assigned to APOA5-only patients**. Remission of TG elevation after removing a trigger is possible without correction of the germline genotype; the infant’s post-weaning reduction is a particularly clear example. Childhood dietary management and pregnancy planning are important intervention windows. (bashir2024ethnicdiversityand pages 1-2, albers2014homozygosityfora pages 1-2)

## 9. Inheritance and population

**Biallelic APOA5 deficiency:** generally **autosomal recessive** FCS. **Monoallelic pathogenic APOA5 variation:** variable, incompletely penetrant TG susceptibility, sometimes apparently vertical in families and amplified by common haplotypes or environment; do not label every heterozygote with FCS. The original Q139X family study observed hyperchylomicronemia in **5 of 9** identified carriers and found that severe hypertriglyceridemia in heterozygotes coincided with a second TG-raising APOA5 haplotype. A Chilean Q97X family illustrates increased homozygosity under consanguinity. Q139X was proposed as a founder allele **within the sampled pedigrees**, not proven to have a globally elevated carrier rate. (perera2023geneticvariationin pages 1-2, marcais2005apoa5q139xtruncation pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2)

**Do not equate general HTG prevalence with APOA5-disease prevalence.** Published estimates for **all-gene FCS** are roughly **1–13 per million**, depending on ascertainment, while multifactorial chylomicronemia has been estimated around **1 in 600**; neither supplies APOA5-specific incidence, carrier frequency, sex ratio, or survival. In a selected **2024 UK clinical registry**, **11 of 74 FCS patients** were reported with biallelic APOA5 genotypes (**6 compound heterozygotes; 5 homozygotes**); these are *referral-cohort proportions*, not population prevalence. A selected **2025 Italian registry** found **5/57 FCS** homozygous for APOA5 variants and **19/51 variant-positive MCS** carrying APOA5 variants. Ascertainment and variant interpretation differ, so the registries should not be pooled into an APOA5 prevalence estimate. (brown2024crosssectionalquantitativeevaluation pages 1-2, bashir2024ethnicdiversityand pages 3-4, d’erasmo2025contemporarymanagementof pages 3-4, d’erasmo2025contemporarymanagementof pages 1-2)

Ancestry matters to allele frequencies: in the 2024 Japanese series, **p.Gly185Cys/rs2075291** had a reported gnomAD global frequency **0.0064** versus **0.07528** in the cited Japanese reference dataset; this is a **risk-allele frequency, not a disease-carrier estimate**. A known family history increases the rationale for cascade biochemical assessment. No APOA5-specific anticipation or established germline mosaicism pattern was identified. (suzuki2024geneticandbiochemical pages 4-5, marcais2005apoa5q139xtruncation pages 1-2)

## 10. Diagnostics and differential diagnosis

**First-line clinical evaluation:** repeat fasting lipid profile including TG, total and HDL cholesterol, and consider **apolipoprotein B** and the TG:cholesterol relationship to distinguish chylomicron-dominant from VLDL/remnant-rich disorders; review medications, alcohol, diet, pregnancy, glycemia, thyroid and renal status, and family history. Persistent fasting TG **≥10 mmol/L** plus lipemic plasma or clinical manifestations warrants specialist assessment; a single result is not proof of FCS. Post-heparin LPL mass/activity and apoA-V protein assays can support specialized research evaluation but are **not universally decisive**: the signal-peptide-deficient infant had **normal post-heparin LPL activity despite undetectable apoA-V**, and studies have reported discordant post-heparin findings. (albers2014homozygosityfora pages 1-2, yang2023hypertriglyceridemiainapoa5–– pages 1-2, perera2023geneticvariationin pages 1-2, bashir2024ethnicdiversityand pages 3-4)

**Genetic approach:** for persistent severe, early-onset or otherwise suspicious disease, use an accredited **FCS/TRL-lipolysis panel** covering **APOA5, LPL, APOC2, GPIHBP1 and LMF1**; analyze sequence variants, relevant splice regions, and deletion/duplication where the assay permits. Confirm an apparent biallelic result, establish **trans** phase when compound heterozygous, and assess segregation and ACMG/AMP classification. Targeted single-gene APOA5 testing is reasonable when a familial pathogenic allele is known. **WES/WGS** can help unresolved cases or detect broader genetic contributors but do not by themselves establish variant pathogenicity; conventional karyotyping, FISH, repeat-expansion testing, and mitochondrial sequencing are **not routine tests** for this presentation. A 2024 UK service used gene sequencing and read-depth copy-number analysis, illustrating real-world panel implementation. [Bashir et al., November 2024, https://doi.org/10.1161/ATVBAHA.124.320955.] (bashir2024ethnicdiversityand pages 3-4, perera2023geneticvariationin pages 1-2)

**When abdominal pain suggests pancreatitis**, test serum lipase/amylase and assess imaging when clinically indicated; registry trial criteria require a compatible presentation plus enzyme or imaging evidence rather than an elevated TG alone. Differential diagnoses include multifactorial chylomicronemia, diabetes- or alcohol-related severe TG elevation, pregnancy-related exacerbation, and biallelic disease in another canonical FCS gene. A **VUS or common APOA5 allele cannot be reported as molecular confirmation of FCS**. No validated RNA-seq, proteomic, metabolomic, liquid-biopsy, or methylation diagnostic test was established for routine APOA5-associated HTG. (NCT05089084 chunk 1, bashir2024ethnicdiversityand pages 3-4, suzuki2024geneticandbiochemical pages 1-2, perera2023geneticvariationin pages 1-2)

## 11. Outcomes and prognosis

The dominant severe-disease morbidity is **recurrent acute pancreatitis**; recurrent attacks may result in pancreatic damage and major disruption to daily life. In the **mixed-gene** UK registry, FCS had **84%** history of acute pancreatitis versus **60%** in MCS; in an Italian registry, the corresponding group-wide pancreatitis prevalences were **61.4%, 45.1%, and 29.5%** for FCS, variant-positive MCS, and variant-negative MCS. These are affected-clinic cohorts with different ascertainment, **not APOA5-specific penetrance or prospective event rates**. Predictive clinical features include sustained severe TG, previous pancreatitis, and metabolic precipitants; an APOA5-only validated prognostic molecular score was not identified. [Bashir et al., 2024, https://doi.org/10.1161/ATVBAHA.124.320955; D’Erasmo et al., December 2025, https://doi.org/10.1161/ATVBAHA.125.323340.] (bashir2024ethnicdiversityand pages 1-2, d’erasmo2025contemporarymanagementof pages 6-8)

Coronary disease is possible, particularly in remnant-rich multifactorial presentations, but it is inappropriate to assume identical cardiovascular risk for biallelic FCS and MCS. **APOA5-specific five-/ten-year survival, disease-attributable mortality, standardized EQ-5D/SF-36 outcomes, and life expectancy were not established** from the available reports. (bashir2024ethnicdiversityand pages 1-2, brown2024crosssectionalquantitativeevaluation pages 1-2)

## 12. Treatment, applications, and implementation

**Phenotype-directed strategy:** address secondary causes and alcohol; in **biallelic FCS**, maintain specialist-supervised, nutritionally adequate **very-low-fat intake**, often approximately **<20 g/day**, while avoiding essential-fatty-acid and fat-soluble-vitamin inadequacy. In multifactorial/heterozygous presentations, emphasize weight and glycemic management and consider **fibrates**, prescription **omega-3 fatty acids**, and cardiovascular-risk-directed **statins** as appropriate. Fibrates/omega-3 agents often have **little efficacy in fully lipolysis-deficient FCS**, but may help when residual lipolysis remains. These are general treatment classes rather than proven APOA5-genotype-specific prescriptions. Suggested **NCIT intervention concepts** for mapping after release-specific verification: dietary intervention, alcohol-cessation counseling, fenofibrate treatment, omega-3-fatty-acid treatment, antisense-oligonucleotide therapy, and siRNA therapy; do not invent unverified NCIT identifiers. (brown2024crosssectionalquantitativeevaluation pages 1-2, spagnuolo2024etiologyandemerging pages 4-5, d’erasmo2025contemporarymanagementof pages 1-2, albers2014homozygosityfora pages 1-2)

**APOC3-directed RNA treatment:** the **BALANCE trial, NCT04568434**, enrolled **66 genetically confirmed FCS patients** and compared monthly olezarsen with placebo; the **80-mg group** achieved about **43.5% TG reduction at six months**, while there was **one pancreatitis event in each active-dose group versus 11 with placebo**. Olezarsen received **US FDA approval for adults with FCS in December 2024**; the trial and approval are **not specifically restricted to APOA5-related FCS**. Injection reactions and laboratory abnormalities warrant attention; avoid asserting absence of all platelet or liver risk. [Trial: https://clinicaltrials.gov/study/NCT04568434; results summarized in https://doi.org/10.1007/s11883-025-01295-x.] (NCT04568434 chunk 1, izar2025noveltherapeuticsfor pages 5-6, hegele2025approachtothe pages 21-22, bajaj2025clinicalconsiderationsfor pages 7-8)

**Volanesorsen** is an APOC3 antisense oligonucleotide with regional FCS approval, but substantial platelet-monitoring concerns. In the **66-person APPROACH randomized trial**, mean TG **fell 77%** at three months versus **rose 18%** on placebo; **15/33** treated participants, but no placebo recipients, had platelet counts **<100,000/µL**. These results concern **all FCS genotypes**, not a measured APOA5 subgroup. [Witztum et al., August 2019, https://doi.org/10.1056/NEJMoa1715944; trial **NCT02211209**.] (tsimikas2025antiapociiitherapiesand pages 2-4, spagnuolo2024etiologyandemerging pages 4-5)

**Plozasiran**, an APOC3 siRNA, was studied quarterly in **75 patients** with genetically identified FCS **or symptomatic persistent chylomicronemia** in **PALISADE, NCT05089084**. The reported month-10 TG falls were approximately **80%/78% in the active groups versus 17% on placebo**; adjudicated pancreatitis affected **2/50 treated versus 5/25 placebo**. Do not extrapolate that mixed-population effect to APOA5-only patients or infer a regulatory indication from trial registration; authorization is **jurisdiction- and date-dependent**. [Trial: https://clinicaltrials.gov/study/NCT05089084; results summarized in https://doi.org/10.1007/s11883-025-01295-x.] (NCT05089084 chunk 1, izar2025noveltherapeuticsfor pages 5-6, chooklin2026beyondtriglycerideclearance pages 15-17)

**Acute pancreatitis** needs hospital assessment, intravenous fluids, analgesia, nutrition and management of genuine metabolic drivers; extracorporeal TG removal is **not established as routine outcome-improving care**. No APOA5 replacement, gene editing, stem-cell therapy, or surgery has been established as routine disease-modifying treatment; recombinant APOA5 and ANGPTL3/8 blockade are **experimental mouse rescue approaches**, not approved APOA5 therapies. Evidence for a clinically actionable APOA5-based pharmacogenomic dosing rule remains insufficient. (yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2, spagnuolo2024etiologyandemerging pages 4-5)

## 13. Prevention

**Primary prevention of an inherited genotype is impossible**, but lowering metabolic exposures can prevent or delay clinical expression: counsel about alcohol avoidance, diet, weight, glycemic control and precipitating medications. **Secondary prevention** uses a lipid profile and family/cascade evaluation after a pathogenic APOA5 variant or early unexplained severe HTG is found; referral for molecular counseling differentiates biallelic reproductive risk from incompletely penetrant heterozygous risk. **Tertiary prevention** aims to avert recurrent pancreatitis with sustained TG management, individualized diet and, when eligible, FCS-directed treatment; plan especially carefully for pregnancy. A disease-specific vaccination, infectious prophylaxis, universal newborn APOA5 screen, or established population-wide APOA5 carrier-screening program was not identified. (albers2014homozygosityfora pages 1-2, dussaillant2012apoa5q97xmutation pages 1-2, yang2021digenicinheritanceand pages 1-2, NCT04568434 chunk 1)

## 14. Other species and naturally occurring disease

**Human: *Homo sapiens*, NCBI Taxon 9606. Mouse: *Mus musculus*, NCBI Taxon 10090.** The mouse ortholog **Apoa5** has experimentally demonstrated conservation of TG regulation, but a breed-specific, naturally occurring veterinary APOA5 hypertriglyceridemia syndrome—and thus a defensible VBO breed identifier—was **not verified**. NCBI Gene IDs for orthologs should be retrieved from the live gene records rather than guessed. The inherited human condition is **not infectious or zoonotic**. Comparative extrapolation requires caution: the 2024 cross-species vascular study found mammalian **GPIHBP1-mediated LPL transport** differs from lower vertebrates, which can express LPL in capillary endothelium; lower-vertebrate lipolysis is therefore not a mechanistically identical substitute for the mouse/human capillary system. [Nguyen et al., September 2024, https://doi.org/10.1172/jci.insight.184940.] (yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2, yang2024apoa5deficiencycauses pages 1-2)

## 15. Model organisms and model limitations

The strongest genotype-specific **experimental model** is the **Apoa5−/− mouse**; complementary systems include human APOA5-overexpressing mice, recombinant full-length versus truncated apoA-V, hepatocyte secretion assays, and engineered endothelial/GPIHBP1 or LPL-expressing cell lines. In a directly inspected table from the **2023 original mouse study**, 12-week-old **ad-libitum-fed males** had mean TG **728.5 ± 215.1 mg/dL** when null versus **117.9 ± 24.9 mg/dL** in wild-type mice; **females** had **580.1 ± 167.2 versus 110.5 ± 49.2 mg/dL**. The heterozygous-versus-wild-type differences were not significant in that experiment. These are **mouse**, not human, effect sizes. The original study restored capillary LPL and improved TG with APOA5 or ANGPTL3/8 inhibition; the 2024 truncated-protein study pinpointed C-terminal functionality. (yang2023hypertriglyceridemiainapoa5–– pages 1-2, yang2023hypertriglyceridemiainapoa5–– media 49a773bc, chen2024carboxylterminalsequencesin pages 1-2)

A **human-derived primary hepatocyte** expression model of **c.16_39del** showed apoA-V mis-sorted to lipid droplets and lost from secretion, explaining an infant’s absent plasma protein; cultured-cell LPL-release assays probe the downstream capillary mechanism. Model limitations include mouse–human differences in lipoprotein physiology, feeding state and TG magnitude, and the absence of evidence that knockout mice reproduce every human complication, particularly pancreatitis or cardiovascular outcomes. **MGI** is the appropriate resource for strain/allele identifiers; a verified strain accession, rabbit breed or disease-specific organoid model was not obtained. [Albers et al., 2014, https://doi.org/10.1016/j.atherosclerosis.2013.12.009; Yang et al., 2023, https://doi.org/10.1172/JCI172600; Chen et al., 2024, https://doi.org/10.1073/pnas.2322332121.] (albers2014homozygosityfora pages 1-2, yang2023hypertriglyceridemiainapoa5–– pages 1-2, chen2024carboxylterminalsequencesin pages 1-2)

**Knowledge-base interpretation.** The defensible core annotation is **APOA5-associated TG dysregulation with variable penetrance**, plus a *conditional* **biallelic APOA5 → FCS** relationship. Preserve allele-specific and evidence-type distinctions; do **not** import all-gene FCS symptom frequencies, trial effects, broad hypertriglyceridemia prevalence, or speculative mechanisms as if measured in APOA5-only patients. The supplied MONDO crosswalk and any additional exact ontology identifiers should be checked against their current authoritative releases before database publication. (perera2023geneticvariationin pages 1-2, bashir2024ethnicdiversityand pages 3-4, bashir2024ethnicdiversityand pages 1-2, OpenTargets Search: hypertriglyceridemia-APOA5)

References

1. (perera2023geneticvariationin pages 1-2): SD Perera and RA Hegele. Genetic variation in apolipoprotein av in hypertriglyceridemia. Unknown journal, 2023.

2. (caussy2014anapoa53 pages 1-2): Cyrielle Caussy, Sybil Charrière, Christophe Marçais, Mathilde Di Filippo, Agnès Sassolas, Mireille Delay, Vanessa Euthine, Audrey Jalabert, Etienne Lefai, Sophie Rome, and Philippe Moulin. An apoa5 3' utr variant associated with plasma triglycerides triggers apoa5 downregulation by creating a functional mir-485-5p binding site. American journal of human genetics, 94 1:129-34, Jan 2014. URL: https://doi.org/10.1016/j.ajhg.2013.12.001, doi:10.1016/j.ajhg.2013.12.001. This article has 73 citations and is from a highest quality peer-reviewed journal.

3. (dussaillant2012apoa5q97xmutation pages 1-2): Catalina Dussaillant, Valentina Serrano, Alberto Maiz, Susana Eyheramendy, Luis Rodrigo Cataldo, Matías Chavez, Susan V Smalley, Marcela Fuentes, Attilio Rigotti, Lorena Rubio, Carlos F Lagos, José Alfredo Martinez, and José Luis Santos. Apoa5 q97x mutation identified through homozygosity mapping causes severe hypertriglyceridemia in a chilean consanguineous family. BMC Medical Genetics, 13:106-106, Nov 2012. URL: https://doi.org/10.1186/1471-2350-13-106, doi:10.1186/1471-2350-13-106. This article has 22 citations and is from a peer-reviewed journal.

4. (bashir2024ethnicdiversityand pages 1-2): Bilal Bashir, Paul Downie, Natalie Forrester, Anthony S. Wierzbicki, Charlotte Dawson, Alan Jones, Fiona Jenkinson, Michael Mansfield, Dev Datta, Hannah Delaney, Yee Teoh, Paul Hamilton, Maryam Ferdousi, See Kwok, Dawn O’Sullivan, Jian Wang, Robert A. Hegele, Paul N. Durrington, and Handrean Soran. Ethnic diversity and distinctive features of familial versus multifactorial chylomicronemia syndrome: insights from the uk fcs national registry. Nov 2024. URL: https://doi.org/10.1161/atvbaha.124.320955, doi:10.1161/atvbaha.124.320955. This article has 28 citations and is from a domain leading peer-reviewed journal.

5. (bashir2024ethnicdiversityand pages 3-4): Bilal Bashir, Paul Downie, Natalie Forrester, Anthony S. Wierzbicki, Charlotte Dawson, Alan Jones, Fiona Jenkinson, Michael Mansfield, Dev Datta, Hannah Delaney, Yee Teoh, Paul Hamilton, Maryam Ferdousi, See Kwok, Dawn O’Sullivan, Jian Wang, Robert A. Hegele, Paul N. Durrington, and Handrean Soran. Ethnic diversity and distinctive features of familial versus multifactorial chylomicronemia syndrome: insights from the uk fcs national registry. Nov 2024. URL: https://doi.org/10.1161/atvbaha.124.320955, doi:10.1161/atvbaha.124.320955. This article has 28 citations and is from a domain leading peer-reviewed journal.

6. (NCT04568434 chunk 1):  A Study of Olezarsen (Formerly Known as AKCEA-APOCIII-LRx) Administered to Patients With Familial Chylomicronemia Syndrome (FCS). Ionis Pharmaceuticals, Inc.. 2020. ClinicalTrials.gov Identifier: NCT04568434

7. (vasiluev2022aclinicalcase pages 1-2): Petr Andreevich Vasiluev, Olga N. Ivanova, Natalia A. Semenova, Tatiana V. Strokova, Natalia N. Taran, Uliana V. Chubykina, Marat V. Ezhov, Ekaterina Y. Zakharova, Elena L. Dadli, and Sergey I. Kutsev. A clinical case of a homozygous deletion in the apoa5 gene with severe hypertriglyceridemia. Genes, 13:1062, Jun 2022. URL: https://doi.org/10.3390/genes13061062, doi:10.3390/genes13061062. This article has 9 citations.

8. (albers2014homozygosityfora pages 1-2): Kirstin Albers, Christian Schlein, Kirsten Wenner, Peter Lohse, Alexander Bartelt, Joerg Heeren, René Santer, and Martin Merkel. Homozygosity for a partial deletion of apoprotein a-v signal peptide results in intracellular missorting of the protein and chylomicronemia in a breast-fed infant. Atherosclerosis, 233:97-103, Mar 2014. URL: https://doi.org/10.1016/j.atherosclerosis.2013.12.009, doi:10.1016/j.atherosclerosis.2013.12.009. This article has 40 citations and is from a domain leading peer-reviewed journal.

9. (marcais2005apoa5q139xtruncation pages 1-2): C. Marçais, B. Vergès, S. Charrière, V. Pruneta, M. Merlin, S. Billon, L. Perrot, J. Drai, A. Sassolas, L. Pennacchio, J. Fruchart‐Najib, J. Fruchart, V. Durlach, and P. Moulin. Apoa5 q139x truncation predisposes to late-onset hyperchylomicronemia due to lipoprotein lipase impairment. The Journal of clinical investigation, 115 10:2862-9, Oct 2005. URL: https://doi.org/10.1172/jci24471, doi:10.1172/jci24471. This article has 215 citations.

10. (mendozabarbera2013structuralandfunctional pages 1-2): Elena Mendoza-Barberá, Josep Julve, Stefan K. Nilsson, Aivar Lookene, Jesús M. Martín-Campos, Rosa Roig, Alfonso M. Lechuga-Sancho, John H. Sloan, Pablo Fuentes-Prior, and Francisco Blanco-Vaca. Structural and functional analysis of apoa5 mutations identified in patients with severe hypertriglyceridemia[s]. Journal of Lipid Research, 54:649-661, Mar 2013. URL: https://doi.org/10.1194/jlr.m031195, doi:10.1194/jlr.m031195. This article has 60 citations and is from a peer-reviewed journal.

11. (OpenTargets Search: hypertriglyceridemia-APOA5): Open Targets Query (hypertriglyceridemia-APOA5, 42 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

12. (yang2021digenicinheritanceand pages 1-2): Qi Yang, Na Pu, Xiao-Yao Li, Xiao-Lei Shi, Wei-Wei Chen, Guo-Fu Zhang, Yue-Peng Hu, Jing Zhou, Fa-Xi Chen, Bai-Qiang Li, Zhi-Hui Tong, Claude Férec, David N. Cooper, Jian-Min Chen, and Wei-Qin Li. Digenic inheritance and gene-environment interaction in a patient with hypertriglyceridemia and acute pancreatitis. Frontiers in Genetics, Apr 2021. URL: https://doi.org/10.3389/fgene.2021.640859, doi:10.3389/fgene.2021.640859. This article has 15 citations and is from a peer-reviewed journal.

13. (vasiluev2022aclinicalcase pages 2-5): Petr Andreevich Vasiluev, Olga N. Ivanova, Natalia A. Semenova, Tatiana V. Strokova, Natalia N. Taran, Uliana V. Chubykina, Marat V. Ezhov, Ekaterina Y. Zakharova, Elena L. Dadli, and Sergey I. Kutsev. A clinical case of a homozygous deletion in the apoa5 gene with severe hypertriglyceridemia. Genes, 13:1062, Jun 2022. URL: https://doi.org/10.3390/genes13061062, doi:10.3390/genes13061062. This article has 9 citations.

14. (brown2024crosssectionalquantitativeevaluation pages 1-2): Michelle Brown, Montserrat Vera-Llonch, Chisom Kanu, A. S. Kessler, Aaron Yarlas, and Sheri Fehnel. Cross-sectional quantitative evaluation of a novel patient-reported outcome measure in familial chylomicronemia syndrome. Patient Related Outcome Measures, 15:45-59, Feb 2024. URL: https://doi.org/10.2147/prom.s441583, doi:10.2147/prom.s441583. This article has 2 citations.

15. (perera2023geneticvariationinb pages 9-11): SD Perera and RA Hegele. Genetic variation in apolipoprotein av in hypertriglyceridemia. Unknown journal, 2023.

16. (suzuki2024geneticandbiochemical pages 4-5): Takashi Suzuki, Makoto Kurano, Akari Isono, Takuya Uchino, Yohei Sayama, Honami Tomomitsu, Daiki Mayumi, Ruriko Shibayama, Toru Sekiguchi, Naoki Edo, Kiyoko Uno-Eder, Kenji Uno, Koji Morita, Toshio Ishikawa, and Kazuhisa Tsukamoto. Genetic and biochemical analysis of severe hypertriglyceridemia complicated with acute pancreatitis or with low post-heparin lipoprotein lipase mass. Endocrine journal, 71:447-460, Feb 2024. URL: https://doi.org/10.1507/endocrj.ej23-0438, doi:10.1507/endocrj.ej23-0438. This article has 0 citations and is from a peer-reviewed journal.

17. (suzuki2024geneticandbiochemical pages 1-2): Takashi Suzuki, Makoto Kurano, Akari Isono, Takuya Uchino, Yohei Sayama, Honami Tomomitsu, Daiki Mayumi, Ruriko Shibayama, Toru Sekiguchi, Naoki Edo, Kiyoko Uno-Eder, Kenji Uno, Koji Morita, Toshio Ishikawa, and Kazuhisa Tsukamoto. Genetic and biochemical analysis of severe hypertriglyceridemia complicated with acute pancreatitis or with low post-heparin lipoprotein lipase mass. Endocrine journal, 71:447-460, Feb 2024. URL: https://doi.org/10.1507/endocrj.ej23-0438, doi:10.1507/endocrj.ej23-0438. This article has 0 citations and is from a peer-reviewed journal.

18. (guardiola2014tissuespecificdnamethylation pages 1-2): Montse Guardiola, Iris Oliva, Amy Guillaumet, Álex Martín-Trujillo, Roser Rosales, Joan Carles Vallvé, Fàtima Sabench, Daniel del Castillo, Silvio Zaina, David Monk, and Josep Ribalta. Tissue-specific dna methylation profiles regulate liver-specific expression of the apoa1/c3/a4/a5 cluster and can be manipulated with demethylating agents on intestinal cells. Atherosclerosis, 237(2):528-535, Dec 2014. URL: https://doi.org/10.1016/j.atherosclerosis.2014.10.029, doi:10.1016/j.atherosclerosis.2014.10.029. This article has 17 citations and is from a domain leading peer-reviewed journal.

19. (chen2024carboxylterminalsequencesin pages 1-2): Yan Q. Chen, Ye Yang, Eugene Y. Zhen, Thomas P. Beyer, Hongxia Li, Yi Wen, Mariam Ehsani, Nicholas Jackson, Katherine Xie, Hyesoo Jung, Julia L. Scheithauer, Anni Kumari, Gabriel Birrane, Anna M. Russell, Deepa Balasubramaniam, Zhongping Liao, Robert W. Siegel, Yuewei Qian, Michael Ploug, Stephen G. Young, and Robert J. Konrad. Carboxyl-terminal sequences in apoa5 are important for suppressing angptl3/8 activity. Proceedings of the National Academy of Sciences of the United States of America, Apr 2024. URL: https://doi.org/10.1073/pnas.2322332121, doi:10.1073/pnas.2322332121. This article has 19 citations and is from a highest quality peer-reviewed journal.

20. (yang2023hypertriglyceridemiainapoa5–– pages 1-2): Ye Yang, Anne P. Beigneux, Wenxin Song, Le Phuong Nguyen, Hyesoo Jung, Yiping Tu, Thomas A. Weston, Caitlyn M. Tran, Katherine Xie, Rachel G. Yu, Anh P. Tran, Kazuya Miyashita, Katsuyuki Nakajima, Masami Murakami, Yan Q. Chen, Eugene Y. Zhen, Joonyoung R. Kim, Paul H. Kim, Gabriel Birrane, Peter Tontonoz, Michael Ploug, Robert J. Konrad, Loren G. Fong, and Stephen G. Young. Hypertriglyceridemia in apoa5–/– mice results from reduced amounts of lipoprotein lipase in the capillary lumen. Journal of Clinical Investigation, Dec 2023. URL: https://doi.org/10.1172/jci172600, doi:10.1172/jci172600. This article has 27 citations and is from a highest quality peer-reviewed journal.

21. (yang2024apoa5deficiencycauses pages 1-2): Ye Yang, Robert J. Konrad, Michael Ploug, and Stephen G. Young. Apoa5 deficiency causes hypertriglyceridemia by reducing amounts of lipoprotein lipase in capillaries. Journal of Lipid Research, 65:100578, Jul 2024. URL: https://doi.org/10.1016/j.jlr.2024.100578, doi:10.1016/j.jlr.2024.100578. This article has 30 citations and is from a peer-reviewed journal.

22. (d’erasmo2025contemporarymanagementof pages 3-4): Laura D’Erasmo, Daniele Tramontano, Alessia Di Costanzo, Manuela Casula, Federica Galimberti, Francesco Baratta, Angelo Baldassare Cefalù, Patrizia Maria Tarugi, Sebastiano Calandra, Alberto Zambon, Maurizio Averna, Alberico Luigi Catapano, Marcello Arca, Giuseppe Banderali, Andrea Bartuli, Guglielmo Beccuti, Andrea Benso, Vanessa Bianconi, Simone Bini, Marta Biolo, Paola Sabrina Buonuomo, Sergio D’Addato, Beatrice Dal Pino, Matteo Di Minno, Maria Donata Di Taranto, Giulia Fainelli, Fortunato Giuliana, Antonina Giammanco, Liliana Grigore, Gabriella Iannuzzo, Jessica Lago, Simonetta Lugari, Giuseppe Mandraffino, Ilenia Minicocci, Giuliana Mombelli, Tiziana Montalcini, Fabio Nascimbeni, Davide Noto, Chiara Pavanello, Cristina Pederiva, Fabio Pellegatta, Salvatore Piro, Matteo Pirro, Arturo Pujia, Luigi Rizzi, Francesco Sbrana, Roberto Scicali, Patrizia Suppressa, Arianna Toscano, Sabina Zambon, and Maria Grazia Zenti. Contemporary management of familial and multifactorial chylomicronemia syndromes in italy: insights from the national lipigen registry. Arteriosclerosis, Thrombosis, and Vascular Biology, 45:2264-2276, Dec 2025. URL: https://doi.org/10.1161/atvbaha.125.323340, doi:10.1161/atvbaha.125.323340. This article has 11 citations and is from a domain leading peer-reviewed journal.

23. (d’erasmo2025contemporarymanagementof pages 1-2): Laura D’Erasmo, Daniele Tramontano, Alessia Di Costanzo, Manuela Casula, Federica Galimberti, Francesco Baratta, Angelo Baldassare Cefalù, Patrizia Maria Tarugi, Sebastiano Calandra, Alberto Zambon, Maurizio Averna, Alberico Luigi Catapano, Marcello Arca, Giuseppe Banderali, Andrea Bartuli, Guglielmo Beccuti, Andrea Benso, Vanessa Bianconi, Simone Bini, Marta Biolo, Paola Sabrina Buonuomo, Sergio D’Addato, Beatrice Dal Pino, Matteo Di Minno, Maria Donata Di Taranto, Giulia Fainelli, Fortunato Giuliana, Antonina Giammanco, Liliana Grigore, Gabriella Iannuzzo, Jessica Lago, Simonetta Lugari, Giuseppe Mandraffino, Ilenia Minicocci, Giuliana Mombelli, Tiziana Montalcini, Fabio Nascimbeni, Davide Noto, Chiara Pavanello, Cristina Pederiva, Fabio Pellegatta, Salvatore Piro, Matteo Pirro, Arturo Pujia, Luigi Rizzi, Francesco Sbrana, Roberto Scicali, Patrizia Suppressa, Arianna Toscano, Sabina Zambon, and Maria Grazia Zenti. Contemporary management of familial and multifactorial chylomicronemia syndromes in italy: insights from the national lipigen registry. Arteriosclerosis, Thrombosis, and Vascular Biology, 45:2264-2276, Dec 2025. URL: https://doi.org/10.1161/atvbaha.125.323340, doi:10.1161/atvbaha.125.323340. This article has 11 citations and is from a domain leading peer-reviewed journal.

24. (NCT05089084 chunk 1):  Study of ARO-APOC3 (Plozasiran) in Adults With Familial Chylomicronemia Syndrome (FCS). Arrowhead Pharmaceuticals. 2021. ClinicalTrials.gov Identifier: NCT05089084

25. (d’erasmo2025contemporarymanagementof pages 6-8): Laura D’Erasmo, Daniele Tramontano, Alessia Di Costanzo, Manuela Casula, Federica Galimberti, Francesco Baratta, Angelo Baldassare Cefalù, Patrizia Maria Tarugi, Sebastiano Calandra, Alberto Zambon, Maurizio Averna, Alberico Luigi Catapano, Marcello Arca, Giuseppe Banderali, Andrea Bartuli, Guglielmo Beccuti, Andrea Benso, Vanessa Bianconi, Simone Bini, Marta Biolo, Paola Sabrina Buonuomo, Sergio D’Addato, Beatrice Dal Pino, Matteo Di Minno, Maria Donata Di Taranto, Giulia Fainelli, Fortunato Giuliana, Antonina Giammanco, Liliana Grigore, Gabriella Iannuzzo, Jessica Lago, Simonetta Lugari, Giuseppe Mandraffino, Ilenia Minicocci, Giuliana Mombelli, Tiziana Montalcini, Fabio Nascimbeni, Davide Noto, Chiara Pavanello, Cristina Pederiva, Fabio Pellegatta, Salvatore Piro, Matteo Pirro, Arturo Pujia, Luigi Rizzi, Francesco Sbrana, Roberto Scicali, Patrizia Suppressa, Arianna Toscano, Sabina Zambon, and Maria Grazia Zenti. Contemporary management of familial and multifactorial chylomicronemia syndromes in italy: insights from the national lipigen registry. Arteriosclerosis, Thrombosis, and Vascular Biology, 45:2264-2276, Dec 2025. URL: https://doi.org/10.1161/atvbaha.125.323340, doi:10.1161/atvbaha.125.323340. This article has 11 citations and is from a domain leading peer-reviewed journal.

26. (spagnuolo2024etiologyandemerging pages 4-5): Catherine M. Spagnuolo and Robert A. Hegele. Etiology and emerging treatments for familial chylomicronemia syndrome. Expert Review of Endocrinology &amp; Metabolism, 19:299-306, Jun 2024. URL: https://doi.org/10.1080/17446651.2024.2365787, doi:10.1080/17446651.2024.2365787. This article has 33 citations and is from a peer-reviewed journal.

27. (izar2025noveltherapeuticsfor pages 5-6): Maria Cristina Izar and Francisco Antonio Helfenstein Fonseca. Novel therapeutics for familial chylomicronemia syndrome. Current Atherosclerosis Reports, Apr 2025. URL: https://doi.org/10.1007/s11883-025-01295-x, doi:10.1007/s11883-025-01295-x. This article has 22 citations and is from a peer-reviewed journal.

28. (hegele2025approachtothe pages 21-22): Robert A Hegele. Approach to the adult patient with chylomicronemia. The Journal of Clinical Endocrinology &amp; Metabolism, 111:845-859, Dec 2025. URL: https://doi.org/10.1210/clinem/dgaf701, doi:10.1210/clinem/dgaf701. This article has 16 citations.

29. (bajaj2025clinicalconsiderationsfor pages 7-8): Archna Bajaj, Elif A. Oral, Alan Brown, Daniel Gaudet, Veronica J. Alexander, Ewa Karwatowska-Prokopczuk, and Seth J. Baum. Clinical considerations for the treatment of patients with familial chylomicronemia syndrome using a hepatic-targeted apoc3 antisense oligonucleotide. American Journal of Preventive Cardiology, 24:101352, Dec 2025. URL: https://doi.org/10.1016/j.ajpc.2025.101352, doi:10.1016/j.ajpc.2025.101352. This article has 4 citations and is from a peer-reviewed journal.

30. (tsimikas2025antiapociiitherapiesand pages 2-4): Sotirios Tsimikas. Anti-apoc-iii therapies and implications for treatment of pancreatitis and cardiovascular disease. Current Atherosclerosis Reports, Oct 2025. URL: https://doi.org/10.1007/s11883-025-01345-4, doi:10.1007/s11883-025-01345-4. This article has 22 citations and is from a peer-reviewed journal.

31. (chooklin2026beyondtriglycerideclearance pages 15-17): Serge Chooklin and Serhii Chuklin. Beyond triglyceride clearance: rethinking hypertriglyceridemia-associated acute pancreatitis in the apoc-iii era. Gastroenterology Report, Feb 2026. URL: https://doi.org/10.1093/gastro/goag107, doi:10.1093/gastro/goag107. This article has 0 citations and is from a peer-reviewed journal.

32. (yang2023hypertriglyceridemiainapoa5–– media 49a773bc): Ye Yang, Anne P. Beigneux, Wenxin Song, Le Phuong Nguyen, Hyesoo Jung, Yiping Tu, Thomas A. Weston, Caitlyn M. Tran, Katherine Xie, Rachel G. Yu, Anh P. Tran, Kazuya Miyashita, Katsuyuki Nakajima, Masami Murakami, Yan Q. Chen, Eugene Y. Zhen, Joonyoung R. Kim, Paul H. Kim, Gabriel Birrane, Peter Tontonoz, Michael Ploug, Robert J. Konrad, Loren G. Fong, and Stephen G. Young. Hypertriglyceridemia in apoa5–/– mice results from reduced amounts of lipoprotein lipase in the capillary lumen. Journal of Clinical Investigation, Dec 2023. URL: https://doi.org/10.1172/jci172600, doi:10.1172/jci172600. This article has 27 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Hypertriglyceridemia_1-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000050 I have successfully extracted Table 1, which compares the plasma triglyceride (TG) levels in 12-week-old male and female wild-type ](Hypertriglyceridemia_1-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 31 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.