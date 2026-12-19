---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-17T13:42:56.130279'
end_time: '2026-12-17T13:53:47.986754'
duration_seconds: 651.86
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Beta-Ureidopropionase Deficiency
  mondo_id: MONDO:0013164
  category: Mendelian
  causal_genes: UPB1
  omim_id: OMIM:613161
  synonyms: Beta-alanine synthase deficiency
provider_config:
  trajectory_id: 2c489da1-f643-4a83-ad9e-7b9d7e84ef7a
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 2c489da1-f643-4a83-ad9e-7b9d7e84ef7a
trajectory_id: 2c489da1-f643-4a83-ad9e-7b9d7e84ef7a
answer_status: successful
citation_count: 31
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 5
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
  - OMIM:613161
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Beta-Ureidopropionase_Deficiency-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Beta-Ureidopropionase_Deficiency-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000041 The requested visual content is found
    in Figures 1 and 8 of the document. - **Figure 1A** (from page 6) shows a homology
    model of t'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Beta-Ureidopropionase Deficiency
- **MONDO ID:** MONDO:0013164 (if available)
- **Causal gene(s):** UPB1
- **OMIM:** OMIM:613161
- **Synonyms:** Beta-alanine synthase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Beta-Ureidopropionase Deficiency** covering all of the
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

# Beta-ureidopropionase deficiency: disease-characteristics report

**Beta-ureidopropionase deficiency is an inherited deficiency of the enzyme encoded by UPB1**, the gene specified for this entry. Biallelic UPB1 variants can cause a demonstrable block in the final step of uracil and thymine degradation, with characteristic accumulation of N-carbamyl-β-amino acids. Crucially, a biochemical diagnosis **does not establish that UPB1 deficiency caused a patient’s neurological symptoms**: many genetically or biochemically affected people have no substantial clinical findings. This distinction is central to interpreting every phenotype, prognosis, and treatment claim below. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, righetti2022therelationshipbetween pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7)

**Evidence convention.** “Human” denotes patient observations; “in vitro” denotes enzyme or cell experiments; “model” denotes animal experiments; and “inferred” identifies a proposed, unproven link. The report summarizes published, aggregated disease-level evidence and case reports, **not an individual’s electronic health record**. DOI links and publication dates are provided for key papers; PMIDs are given only where identifiable in retrieved primary-literature tables, rather than inferred from a citation. Ontology identifiers are supplied only when verified in retrieved material. (righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 3-4)

The following comparison anchors the quantitative and interpretive claims developed in the report. (nakajima2014clinicalbiochemicaland pages 1-2, righetti2022therelationshipbetween pages 1-2, dobritzsch2022βureidopropionasedeficiencydue pages 1-2, cederfelt2023theallostericregulation pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7)

| Evidence type | Source, year | Quantitative observation | Interpretation |
|---|---|---|---|
| Human clinical, biochemical, and functional cohort | [Nakajima et al., 2014](https://doi.org/10.1007/s10545-014-9682-y) | 13 Japanese patients; 10 were screening-detected and 9 remained largely asymptomatic during reported follow-up. UPB1 c.977G>A (p.Arg326Gln) occurred in all 13 and was homozygous in 8. Screening of 110 Japanese controls gave a 0.9% allele frequency. Recombinant p.Arg326Gln activity was no more than 1.3% of wild type. (nakajima2014clinicalbiochemicaland pages 1-2, nakajima2014clinicalbiochemicaland pages 9-10, nakajima2014clinicalbiochemicaland pages 4-6) | Establishes a reproducible biochemical and enzyme defect, but asymptomatic screening detections and limited follow-up argue against estimating neurological penetrance from clinically ascertained cohorts. |
| Critical human evidence review and population analysis | [Righetti et al., 2022](https://doi.org/10.1016/j.ymgme.2022.07.011) | 53 published plus 2 newly reported individuals: 14 were asymptomatic and 4 had transient neurological findings. In gnomAD v2.1.1, the East Asian p.Arg326Gln carrier frequency was 1 in 19 and observed homozygosity was 1 in 907. (righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 4-5) | Strongly challenges a fully penetrant neurological syndrome. The authors designated UPB1 a gene of uncertain clinical significance and advised seeking alternative diagnoses. |
| Human variant discovery with in-vitro functional validation | [Dobritzsch et al., 2022](https://doi.org/10.1016/j.ymgme.2022.01.102) | 10 newly identified deficient individuals; five novel missense and two novel splice-site variants. Mammalian-cell assays showed absent or markedly reduced activity for p.Ala120Ser, p.Thr129Met, p.Ser300Leu, and p.Asn345Ile. Minigene assays showed that c.364+6T>G and c.916+1_916+2dup caused exon 3 and exon 8 skipping, respectively. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2) | Directly supports variant-level loss of enzyme function and defective splicing, but does not resolve whether the deficiency causes the heterogeneous neurological presentations. |
| Human protein structural and biochemical study | [Cederfelt et al., 2023](https://doi.org/10.3390/biom13121763) | Site-directed mutagenesis and cryo-EM identified active-site E207 and dimer-interface H173 and H307 as important for activation. Larger oligomer assembly stabilizes closed entrance loops and properly positions E207. Cryo-EM structure: PDB 8PT4 and EMDB 17867. (cederfelt2023theallostericregulation pages 20-22, cederfelt2023theallostericregulation pages 1-2, cederfelt2023theallostericregulation media 2f4f02d0) | Provides the current molecular model for cooperative activation and explains how substitutions disrupting active-site loops or subunit interfaces can reduce catalytic activity; it does not demonstrate neurological pathogenesis. |
| Single-patient treatment observation | [Lee et al., 2015](https://doi.org/10.1007/8904_2014_379) | In one severely affected child, a restricted purine and pyrimidine diet reportedly reduced drop and generalized tonic-clonic seizures from 20–30 to 1–3 attacks per day; multiple antiseizure medicines continued concurrently. (lee2015akoreancase pages 3-4) | Hypothesis-generating only: uncontrolled single-case evidence, concurrent polytherapy, and uncertain genotype–phenotype causality preclude attributing improvement to the diet. |
| Expert clinical review | [Nassogne et al., 2024](https://doi.org/10.1016/j.ejpn.2023.11.013) | The review describes reported presentations ranging from asymptomatic status to intellectual disability, seizures, and autism, while emphasizing that screening-detected individuals are usually asymptomatic and that the enzyme-deficiency–phenotype relationship remains uncertain. (nassogne2024neurologicalpresentationsof pages 5-6, nassogne2024neurologicalpresentationsof pages 6-7) | Contemporary expert opinion favors cautious interpretation and investigation for alternative or dual diagnoses rather than assuming that UPB1 findings explain neurodevelopmental disease. |
| Human pharmacogenetic cohort | [Yokoi et al., 2020](https://doi.org/10.1111/cas.14553) | Coding exons and flanking regions of DPYD, DPYS, and UPB1 were sequenced in 301 Japanese fluoropyrimidine-treated patients. Two UPB1 variants were found, but no individual tested variant was significantly associated with severe toxicity. (yokoi2020impactofdpyd pages 1-2) | Does not validate UPB1 genotyping for fluoropyrimidine-dose selection. Pharmacological risk from complete beta-ureidopropionase deficiency remains biologically plausible but clinically unproven. |


*Table: Key human, functional, structural, treatment, and pharmacogenetic evidence, emphasizing the contrast between proven enzyme deficiency and uncertain clinical penetrance.*

## 1. Disease information and identifiers

This autosomal-recessive biochemical condition is also called **β-alanine synthase deficiency**, β-ureidopropionase deficiency, or N-carbamyl-β-amino aciduria. Verified identifiers are **MONDO:0013164 (beta-ureidopropionase deficiency)** and **OMIM:613161** for the disease. The UPB1 gene is listed separately as **OMIM *606673**, which must **not** be substituted for the disease OMIM identifier. Open Targets maps the specified MONDO disease to UPB1, Ensembl **ENSG00000100024**; a primary case report explicitly gives disease OMIM #613161. No disease-specific Orphanet, MeSH, ICD-10, or ICD-11 identifier was independently verified here: a broad metabolic-disease code would not be a validated disease-specific cross-reference. (OpenTargets Search: beta-ureidopropionase deficiency-UPB1, lee2015akoreancase pages 1-3, NCT06092346 chunk 1, righetti2022therelationshipbetween pages 1-2)

## 2. Etiology, risk, protection, and gene–environment interactions

**Established cause:** constitutional, generally biallelic loss or marked reduction of UPB1 enzyme function. Homozygous and compound-heterozygous missense and splice-disrupting alleles occur; family segregation supports recessive transmission. A family history of affected relatives or parental consanguinity can increase the probability of encountering a recessive genotype, but cases also occur with nonconsanguineous parents. UPB1 is on chromosome **22q11.2**, comprises **10 exons**, and encodes a **384-amino-acid** protein; the molecular lesion is germline, not a somatic cancer alteration. (fang2019clinicalandgenetic pages 1-2, dobritzsch2022βureidopropionasedeficiencydue pages 1-2, fang2019clinicalandgenetic pages 2-3, kummer2015dihydropyrimidinaseandβureidopropionase pages 1-2)

**Risk is outcome-specific.** Biallelic damaging alleles predict the *enzyme/metabolite phenotype* considerably more securely than they predict seizures or intellectual disability. The common East Asian UPB1 p.Arg326Gln allele has severe effects in expression assays yet occurs among clinically well homozygotes. No validated modifier gene, protective allele, GWAS susceptibility locus, penetrance modifier, or quantitative lifestyle risk factor for the congenital condition was established. Infections have aggravated seizures in an individual case, but are **not causes** of UPB1 deficiency. A coexistence of UPB1 deficiency and **MT-TL1 m.3243A>G**–associated MELAS demonstrates a second diagnosis capable of explaining neurological findings, not a proven UPB1–MT-TL1 interaction. No infectious agent, toxin, radiation, smoking exposure, or vaccination has been established as its cause or prevention. (nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, shu2022casereporta pages 2-4, lee2015akoreancase pages 1-3)

**Medication exposure:** 5-fluorouracil and related fluoropyrimidines traverse this catabolic pathway, making impaired clearance mechanistically plausible. Nevertheless, a 2024 expert review states that the clinical relationship between β-ureidopropionase activity and fluoropyrimidine toxicity is **still unknown**; do not equate this uncertain UPB1 interaction with the established DPYD/DPD pharmacogenetic indication. (cederfelt2023theallostericregulation pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7, yokoi2020impactofdpyd pages 1-2)

## 3. Phenotypes and functional impact

The **most reproducible phenotype is laboratory-based:** increased urine N-carbamyl-β-alanine and N-carbamyl-β-aminoisobutyrate; these metabolites can also be elevated in plasma and cerebrospinal fluid. Increased dihydrothymine or dihydrouracil may accompany the pattern. Plasma β-alanine is often normal or slightly low and CSF β-alanine can be normal; low β-aminoisobutyrate has been observed. These findings need not predict neurological severity. In one reported patient, urine N-carbamyl-β-alanine was **248 versus reference 11.0 ± 9.2 mmol/mol creatinine**, and urine N-carbamyl-β-aminoisobutyrate was **186 versus 1.8 ± 2.3 mmol/mol creatinine**; these are **single-patient measurements, not population thresholds**. (nakajima2014clinicalbiochemicaland pages 9-10, lee2015akoreancase pages 1-3, fang2019clinicalandgenetic pages 1-2)

**Reported, but not uniformly attributable, clinical features** include infantile or childhood seizures—including febrile seizures, infantile spasms, and refractory epilepsy—developmental or speech delay, intellectual disability, autism-spectrum features, microcephaly, hypotonia, growth difficulties, and occasional nonspecific MRI abnormalities such as delayed myelination, cerebral atrophy, or cortical dysplasia. Congenital urogenital/colorectal anomalies and nephrotic syndrome have been described in isolated cases. The reports also include unaffected adults and screened children; therefore none of these findings should be designated an obligatory UPB1 manifestation, and case-report lists cannot supply unbiased symptom frequencies. (righetti2022therelationshipbetween pages 4-4, righetti2022therelationshipbetween pages 3-4, nassogne2024neurologicalpresentationsof pages 6-7, lee2015akoreancase pages 3-4)

**Frequency and age:** Nakajima and colleagues’ 2014 human series included **13 Japanese patients**, of whom **10 were screening-detected**; nine screened patients remained without lasting neurological abnormalities during available follow-up, although follow-up was short for several. The 2022 review assembled **55 reported individuals**, including **14 asymptomatic** and **four with transient neurological findings**; 14/55 and 4/55 describe this *ascertained literature collection*, not population penetrance. Neurological symptoms, when present, have been reported from infancy into childhood, while biochemical deficiency is present from birth. Affected children with severe seizures can experience major learning, mobility, communication, and caregiving burdens; unaffected carriers of a biallelic biochemical phenotype may have no evident daily-life impairment. **Disease-specific EQ-5D, SF-36, or PROMIS measurements were not established.** (nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, lee2015akoreancase pages 3-4, nakajima2014clinicalbiochemicaland pages 4-6)

**Ontology annotation:** candidate HPO concepts for subsequent database validation are elevated urinary N-carbamyl-β-amino acids, seizure/epilepsy, developmental delay, intellectual disability, autistic behavior, microcephaly, hypotonia, and delayed myelination. Their **HP identifiers and labels were not verified**, so no HP CURIE is assigned and no phenotype is represented as definitively causal. (fang2019clinicalandgenetic pages 1-2, righetti2022therelationshipbetween pages 1-2, OpenTargets Search: beta-ureidopropionase deficiency-UPB1)

## 4. Genetic and molecular information

**Selected alleles, with evidence-specific interpretation:**

- **c.977G>A, p.Arg326Gln / p.R326Q:** missense, repeatedly associated with the biochemical phenotype. In the Japanese 2014 study it occurred in **all 13 patients**, including **eight homozygotes**, and recombinant enzyme retained **≤1.3%** activity. Among **110 Japanese people** tested, reported allele frequency was **0.9%**. Conversely, Righetti and colleagues found an East Asian **carrier frequency of 1/19** and observed **homozygosity of 1/907** in gnomAD v2.1.1. Different populations and ascertainment frames explain why these figures must not be averaged; enzyme loss is not evidence of fully penetrant neurological disease. **PMID:24526388** is printed for the 2014 series in the 2022 paper’s patient table. (nakajima2014clinicalbiochemicaland pages 1-2, nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 3-4)
- **p.Glu271Lys:** severe activity reduction in transfected HEK293 cells; **p.Gly31Ser and p.Ile286Thr:** approximately **50% and 70%** residual activity, respectively, so a second causal change or different pathogenic interpretation may be needed in some genotypes. Other functionally affected missense alleles include **p.Ala120Ser, p.Thr129Met, p.Ser300Leu, and p.Asn345Ile**. (nakajima2014clinicalbiochemicaland pages 1-2, dobritzsch2022βureidopropionasedeficiencydue pages 1-2)
- **c.364+6T>G** and **c.916+1_916+2dup:** a 2022 **minigene** study directly demonstrated skipping of **exons 3 and 8**, respectively. Previously reported **c.105-2A>G** and **c.917-1G>A** are additional splice-region alleles; **c.851G>T** and **c.853G>A** were newly reported missense alleles in the 2019 Chinese series. A single patient’s apparent phase should not be assumed when parental segregation was not established. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, fang2019clinicalandgenetic pages 1-2, righetti2022therelationshipbetween pages 1-2)

These descriptions indicate **observed function**, not blanket ClinVar or ACMG/AMP “pathogenic” assertions: no current variant-specific ClinVar classification was verified, and clinical interpretation must account for the uncertain disease–neurological-phenotype relationship. No reproducible disease-causing large chromosomal rearrangement, UPB1-specific epigenetic lesion, anticipation, or germline mosaicism was established. Cancer-tissue UPB1 methylation associations concern cancer biology, **not** demonstrated mechanisms of this recessive metabolic deficiency. The HGNC identifier and other gene-ontology cross-references were not independently verified; retain the unambiguous symbol **UPB1** and the verified Ensembl identifier instead of guessing them. (OpenTargets Search: beta-ureidopropionase deficiency-UPB1, dobritzsch2022βureidopropionasedeficiencydue pages 1-2, righetti2022therelationshipbetween pages 1-2)

## 5. Environmental information

No environmental or infectious exposure is known to create the inherited enzyme defect. Diet, intercurrent infection, medications, and other diagnoses may influence *observed symptoms* independently of causation: one patient’s seizures worsened during minor infections, and a reported restricted purine/pyrimidine diet coincided with improvement. These observations do not establish a preventive diet or a quantitative UPB1 gene–environment effect. Fluoropyrimidine exposure is a biologically relevant potential **drug-response** interaction, not a cause of congenital deficiency. (lee2015akoreancase pages 1-3, nassogne2024neurologicalpresentationsof pages 6-7, lee2015akoreancase pages 3-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established steps and uncertain branch:**

1. **Inherited damaging UPB1 alleles lead to** altered enzyme abundance, folding/assembly, catalytic function, or pre-mRNA splicing; the effect is variant-specific and has been demonstrated experimentally for several alleles. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, nakajima2014clinicalbiochemicaland pages 1-2)
2. **Reduced functional β-ureidopropionase leads to** impaired hydrolysis of **N-carbamyl-β-alanine** and **N-carbamyl-β-aminoisobutyrate**, normally producing **β-alanine** and **β-aminoisobutyrate**, respectively, together with ammonia and carbon dioxide. This is the downstream, final reaction of reductive uracil/thymine catabolism after **DPYD/DPD** and **DPYS/dihydropyrimidinase**. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, cederfelt2023theallostericregulation pages 1-2, nakajima2014clinicalbiochemicaland pages 1-2)
3. **The metabolic block results in** accumulation and urinary excretion of N-carbamyl-β-amino acids, with possible additional changes in upstream metabolites and β-amino-acid concentrations: this biochemical branch is established in humans. (nakajima2014clinicalbiochemicaland pages 9-10, lee2015akoreancase pages 1-3, fang2019clinicalandgenetic pages 1-2)
4. **An inferred neurological branch:** changes in β-alanine/β-aminoisobutyrate supply or accumulated substrates *might lead to* altered neural signaling or development, which *might result in* seizures or neurodevelopmental findings. **Neither the intermediary neuronal injury mechanism nor a necessary UPB1-to-neurological-disease causal sequence has been demonstrated**; symptom-free biallelic individuals and dual diagnoses challenge this branch. (nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7)
5. **A separate pharmacological branch:** enzyme deficiency *could lead to* altered downstream fluoropyrimidine catabolism and *could result in* treatment toxicity; the specific UPB1-to-patient-toxicity step remains clinically unvalidated, unlike the evidence for DPYD. (nassogne2024neurologicalpresentationsof pages 6-7, kummer2015dihydropyrimidinaseandβureidopropionase pages 1-2, yokoi2020impactofdpyd pages 1-2)

**Protein, cellular, and tissue detail.** Human protein experiments using mutagenesis, inhibition studies, and **2023 cryo-electron microscopy** show that productive larger-oligomer formation stabilizes active-site entrance loops and positions catalytic **E207**; dimer-interface **H173** and **H307** participate in activation. Conserved catalytic residues include **E119, K196, C233, and E207**. This directly informs the upstream molecular defect, **not** the proposed downstream neuronal mechanism. The study deposited human structural data as **PDB 8PT4 / EMDB 17867**; its cropped structural Figure 8 illustrates the dimer-to-higher-oligomer transition. In-vitro HEK293 expression, minigene assays, and human urine/plasma/CSF measurements are the strongest variant-to-biochemistry evidence. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, cederfelt2023theallostericregulation pages 1-2, cederfelt2023theallostericregulation media 2f4f02d0, cederfelt2023theallostericregulation media b6af307d)

This is a **pyrimidine-catabolism** defect, not evidence that Wnt, MAPK, PI3K–AKT, mTOR, inflammation, autoimmunity, apoptotic injury, mitochondrial failure, or DNA methylation causes the inherited human syndrome. Studies of **acquired kidney injury** published in 2026 have proposed UPB1/3-ureidopropionate-dependent fatty-acid oxidation, mitochondrial, and methylation effects in renal proximal-tubule settings; they do **not** establish those processes in children with constitutional UPB1 deficiency. No validated disease-specific single-cell atlas, spatial transcriptome, lipidome, proteomic signature, or integrated patient multi-omics mechanism was identified beyond the diagnostic **metabolite profile**. Candidate GO concepts include pyrimidine catabolic process and β-alanine metabolic process, but their GO CURIEs were not verified. Candidate cell types include hepatocytes and renal proximal-tubule epithelial cells for metabolism and neurons for the *hypothesized* clinical branch; assigning CL codes or a directly injured neuronal cell population would exceed the evidence. (hishinuma2020invitroassessment pages 10-13, nakajima2014clinicalbiochemicaland pages 9-10, zhang2026dysregulationofthe pages 20-21, zhang2026dysregulationofthe pages 1-2)

## 7. Anatomical structures affected

The **biochemical process** is associated predominantly with **liver and kidney enzyme activity**; kidneys also excrete the diagnostic metabolites. The **brain** is the site of reported, variable neurological signs and occasional nonspecific MRI changes, **not a proven selectively damaged UPB1 tissue**. Reported urogenital/colorectal anomalies represent isolated associations rather than established primary target organs. There is no consistent organ lateralization or characteristic histopathology, and no demonstrated mitochondrial/lysosomal/ER lesion of the inherited condition. One report describes bilateral parietal white-matter signal abnormalities; this must not be generalized. The 2026 AKI model places acquired UPB1-related responses in proximal renal tubules but does not show that human carriers develop inherited tubulopathy. Appropriate anatomical concepts are liver, kidney, cerebral brain/white matter, and—where separately indicated—urogenital and colorectal structures; **UBERON, CL, and GO cellular-component IDs were not verified** and are therefore omitted. (hishinuma2020invitroassessment pages 10-13, righetti2022therelationshipbetween pages 3-4, nassogne2024neurologicalpresentationsof pages 6-7, fang2019clinicalandgenetic pages 2-3, zhang2026dysregulationofthe pages 1-2)

## 8. Temporal development and natural history

The biochemical defect is congenital and potentially lifelong; detection can occur through newborn urine screening or at any later age during investigation for an unrelated problem. Reported symptoms range from transient infantile convulsions with normal later development to severe, persistent childhood epilepsy and developmental impairment, but **no validated disease stages, progression rate, remission probability, or critical treatment window** exist for UPB1 deficiency. Follow-up in several 2014 screening-detected cases lasted only **1–2 years**, restricting conclusions about lifetime outcomes. A 2022 report followed one child with likely biallelic splice variants whose speech and behavior improved without a UPB1-directed intervention and who attended mainstream school without additional support at **7 years 10 months**. This course is evidence against assuming inevitable neurodegeneration, not proof of spontaneous metabolic remission. (nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, nakajima2014clinicalbiochemicaland pages 4-6)

## 9. Inheritance and population

Inheritance of the **enzyme deficiency** is autosomal recessive; heterozygous parents and affected homozygotes or compound heterozygotes are reported. Counsel that each pregnancy of two confirmed carriers has the usual **25% probability of inheriting both familial alleles**, but **the probability of severe clinical disease among such offspring is not established**. Clinical expressivity is highly variable, and clinical penetrance cannot responsibly be stated as complete. No evidence established anticipation, a disease-specific sex ratio, founder ancestry for every allele, germline mosaicism, or a reliable global carrier frequency. (lee2015akoreancase pages 1-3, righetti2022therelationshipbetween pages 1-2, lee2015akoreancase pages 3-4)

Population figures describe **different things**. A Japanese urine-screening pilot was cited as estimating approximately **1 affected biochemical newborn per 6,000**; Nakajima and colleagues calculated **1/12,500 expected homozygotes** from a small Japanese allele screen. Righetti and colleagues observed an East Asian p.Arg326Gln **carrier frequency of 1/19** and **homozygote frequency of 1/907** in gnomAD v2.1.1. These estimates differ in sampling, assay, ancestry, and variant/genotype definition; **none is a validated prevalence of clinically symptomatic disease**. Population incidence per 100,000 per year, mortality rates, and geographically representative population prevalence are unavailable. (nakajima2014clinicalbiochemicaland pages 9-10, nakajima2014clinicalbiochemicaland pages 1-2, righetti2022therelationshipbetween pages 1-2, lee2015akoreancase pages 3-4)

## 10. Diagnostics and differential diagnosis

**Evidence-supported workflow:** (1) if pyrimidine catabolism is suspected, quantify urinary N-carbamyl-β-alanine and N-carbamyl-β-aminoisobutyrate using **GC–MS** or a validated targeted method; (2) confirm with quantitative pyrimidine metabolites in urine, plasma, and, when otherwise clinically indicated, CSF using **HPLC–electrospray tandem mass spectrometry**; (3) analyze **UPB1 coding/splice-region variants**, their phase, segregation, and when necessary functional consequences; (4) interpret biochemical confirmation and clinical causation **separately**. Broad tandem-MS newborn screens or routine metabolic tests may be nonspecific. Variant assessment may require splice/minigene studies or enzyme-expression work. WES/WGS is useful for unexplained neurological disease and for finding **alternative or dual diagnoses**, not merely for detecting UPB1. Targeted single-gene testing can establish a known familial biochemical genotype; routine inclusion on panels solely to explain developmental disability or on reproductive carrier panels is contested by the 2022 reassessment. (lee2015akoreancase pages 1-3, fang2019clinicalandgenetic pages 1-2, dobritzsch2022βureidopropionasedeficiencydue pages 1-2, righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 4-5)

**Additional tests are phenotype-directed, not diagnostic biomarkers:** EEG characterizes seizures; MRI assesses neurological abnormalities but may be normal or nonspecific. Hearing/vision tests and developmental assessments address individual findings. There is no characteristic biopsy lesion. A normal karyotype in an affected patient does not rule out UPB1 variants, but routine karyotyping, FISH, chromosomal microarray, mitochondrial DNA testing, repeat-expansion testing, RNA-seq, proteomic assays, and liquid biopsy are **not routine UPB1-confirmatory tests**; use them for independently suspected alternative disorders. A single 2015 case employed a **1,461-gene neurological panel** followed by biochemical confirmation. A rapid high-resolution-melting assay has been investigated in a small research series, without establishing population-screening performance. (lee2015akoreancase pages 1-3, lee2015akoreancase pages 3-4, fang2019clinicalandgenetic pages 2-3)

**Differentiate** upstream **DPYD/DPD deficiency** and **DPYS/dihydropyrimidinase deficiency** by their respective metabolite patterns and genes; evaluate common or rare causes of seizures, autism, and developmental delay independently. In a compelling example, a patient with homozygous UPB1 p.Arg326Gln also carried **MT-TL1 m.3243A>G** at **65% heteroplasmy**: persistent lactic acidosis, atypical for isolated UPB1 deficiency, prompted mitochondrial testing and a MELAS diagnosis. Another reported patient had Dravet syndrome in addition to a UPB1 finding. **No UPB1-specific standardized clinical diagnostic criteria were verified.** Urine newborn screening has detected asymptomatic children in research/pilot programs; it should not be mistaken for a universal newborn-screening recommendation. (righetti2022therelationshipbetween pages 4-4, shu2022casereporta pages 2-4, shu2022casereporta pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7)

## 11. Outcomes and prognosis

There are **no defensible 5-/10-year survival estimates, life-expectancy estimates, attributable mortality rates, validated prognostic models, or validated quality-of-life scores** for UPB1 deficiency. Severe disabilities and deaths have appeared in some reported individuals, but ascertainment bias and possible alternate diagnoses prevent assigning them automatically to UPB1. Conversely, screened children and some adults have remained clinically well despite biallelic variants and biochemical deficiency. Biomarker concentration, p.Arg326Gln genotype, and cell-assay residual activity have **not** reliably predicted neurological outcome. An individual’s actual neurological, educational, feeding, and functional needs—not a positive UPB1 result alone—should guide follow-up. (nakajima2014clinicalbiochemicaland pages 9-10, righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 3-4, righetti2022therelationshipbetween pages 4-5)

## 12. Treatment, implementation, and research

There is **no demonstrated disease-modifying pharmacotherapy, approved gene/RNA/cell therapy, enzyme replacement, immunotherapy, surgery, or disease-specific treatment algorithm**. Care is individualized: treat clinically established epilepsy using ordinary epilepsy practice; provide developmental, speech, occupational, physical, nutritional, and educational support when indicated; and investigate additional diagnoses rather than attributing all symptoms to UPB1. These are supportive interventions, not evidence of correcting the enzyme defect. Specific NCIT intervention identifiers were not verified, and no NCIT CURIE is assigned. (righetti2022therelationshipbetween pages 1-2, lee2015akoreancase pages 1-3, shi2025thediagnosisand pages 10-11)

**Intervention evidence is weak and heterogeneous.** β-alanine supplementation for **more than 1.5 years** was reported without clinical improvement. One Korean child with refractory seizures and concurrent multiple antiseizure drugs had a decrease from **20–30 to 1–3 seizures/day** after starting a *restricted purine and pyrimidine* diet at **age 9 years 1 month**; this uncontrolled, confounded observation does **not** establish efficacy, safety, or an appropriate dietary prescription. The same patient continued to have seizures after ketogenic-diet therapy. β-aminoisobutyrate supplementation and enzyme replacement were not established treatments. Treatment-response rates and treatment-specific adverse-event rates are unavailable. (nakajima2014clinicalbiochemicaland pages 9-10, lee2015akoreancase pages 4-5, lee2015akoreancase pages 1-3, lee2015akoreancase pages 3-4)

**Drug-response caution:** a 2015 cohort genotyped **514 fluoropyrimidine-treated patients**, obtaining notable associations for **DPYS**, not a validated UPB1-based dosing algorithm. A 2020 Japanese study sequenced **301** treated patients and found **no significant association** for any individually tested DPYD, DPYS, or UPB1 variant; aggregated rare **DPYD** variants, not UPB1 variants, associated with toxicity. Established DPYD-directed oncology testing and clinician/pharmacist assessment must not be replaced with an invented UPB1 dosing rule. (nassogne2024neurologicalpresentationsof pages 6-7, kummer2015dihydropyrimidinaseandβureidopropionase pages 1-2, yokoi2020impactofdpyd pages 1-2)

**Research implementation, not an intervention trial:** the NIH prospective observational study **[NCT06092346](https://clinicaltrials.gov/study/NCT06092346)** began **19 December 2023**, explicitly lists **UPB1** among eligible purine/pyrimidine disorders, and examines affected people, unaffected family members, and controls with genomic, biochemical, dietary, microbiome, functional, and quality-of-life assessments. Its planned **999 participants cover many disorders**; this is **not** a UPB1-specific sample size or evidence of treatment success. The retrieved trial record reported recruiting status as of **August 2026**. (NCT06092346 chunk 1)

## 13. Prevention and counseling

**Primary prevention of the genotype** by changes in diet, lifestyle, infectious exposure, or vaccination is not available. Families with confirmed biallelic variants can consider segregation testing and reproductive counseling, including discussion of familial-variant prenatal or preimplantation testing **if desired**, while explicitly discussing uncertainty about clinical severity. In 2022, Righetti and colleagues advised that **UPB1 was not then suitable for routine reproductive carrier-panel inclusion** because a meaningful clinical syndrome had not been established. Secondary prevention is therefore not synonymous with universal newborn screening: research urine screening can establish biochemical status, but a clear benefit of population screening has not been shown. Tertiary measures are directed to **documented** epilepsy, developmental needs, nutrition, and investigation of complications or dual diagnoses. No immunization, prophylactic medicine, or environmental public-health intervention is UPB1-specific. (nakajima2014clinicalbiochemicaland pages 1-2, righetti2022therelationshipbetween pages 1-2, righetti2022therelationshipbetween pages 4-5)

## 14. Other species and naturally occurring disease

The documented Mendelian condition concerns **humans**; human UPB1 is functionally compared with **fruit-fly β-ureidopropionase**, which shares approximately **63% amino-acid identity** and has informed oligomer/structure comparisons. Nonhuman enzyme conservation does **not** establish naturally occurring disease in a companion-animal breed or wildlife. No verified OMIA natural case, breed association, cross-species transmission, zoonotic potential, or species-specific NCBITaxon/orthologous-gene identifier was recovered; a human metabolic genotype is not infectious. Consequently no VBO or NCBITaxon CURIE is supplied. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, cederfelt2023theallostericregulation pages 1-2, nakajima2014clinicalbiochemicaland pages 1-2)

## 15. Models and their limitations

**Validated molecular models:** mutant human β-ureidopropionase expressed in **HEK293** cells, minigene splicing systems, recombinant protein assays, human **2023 cryo-EM**, and structurally related **Drosophila** enzyme preparations directly test folding, subunit interactions, catalysis, and splicing. They faithfully recapitulate *specific molecular defects* but cannot, alone, validate human epilepsy or developmental outcomes. The 2022 human review reports that **Upb1-knockout mice lacked a neurological phenotype** in the mouse phenotyping resource but showed **higher body fat and lower lean mass**; extrapolation to human neurological disease or a proven UPB1-specific lipid syndrome is unwarranted. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2, nakajima2014clinicalbiochemicaland pages 1-2, cederfelt2023theallostericregulation pages 1-2, righetti2022therelationshipbetween pages 4-5)

**Separate, newer acquired-injury models:** 2026 experimental work reduced renal Upb1 in ischemia/reperfusion injury and found 3-ureidopropionate accumulation and altered renal fatty-acid oxidation; another 2026 study used UPB1-knockout **HK-2 renal cells** to investigate mitochondrial effects. These are relevant mechanistic research tools but are **not demonstrated models of a naturally occurring, congenital human UPB1 neurological disorder**. No validated UPB1 patient-derived iPSC neuron, disease organoid, zebrafish/rabbit breed model, or human clinical gene-therapy trial was established in the retrieved literature. (zhang2026dysregulationofthe pages 20-21, zhang2026dysregulationofthe pages 1-2, zhou2026carnosineamelioratesrenal pages 7-9, zhou2026carnosineamelioratesrenal pages 1-3)

### Key recent sources, quotations, and interpretation

- **Cederfelt et al., published 8 December 2023**, *Biomolecules* 13:1763, [DOI:10.3390/biom13121763](https://doi.org/10.3390/biom13121763), **in-vitro human protein/structural evidence**: the abstract reports that “**Dimer association to larger assemblies requires closure of active-site loops**,” providing direct support for an enzyme-activation mechanism rather than a proven neurological mechanism. (cederfelt2023theallostericregulation pages 1-2, cederfelt2023theallostericregulation media 2f4f02d0)
- **Nassogne, Marie and Dewulf, January 2024**, *European Journal of Paediatric Neurology* 48:69–77, [DOI:10.1016/j.ejpn.2023.11.013](https://doi.org/10.1016/j.ejpn.2023.11.013), **expert review**: the authors state that “**caution is needed in ascribing clinical significance**” to pyrimidine-degradation biochemical findings in patients with neurodevelopmental phenotypes. This is an expert synthesis, not a new UPB1 patient cohort. (nassogne2024neurologicalpresentationsof pages 5-6, nassogne2024neurologicalpresentationsof pages 6-7)
- **Dobritzsch et al., available online 1 February 2022**, *Molecular Genetics and Metabolism* 136:177–185, [DOI:10.1016/j.ymgme.2022.01.102](https://doi.org/10.1016/j.ymgme.2022.01.102), **human plus in-vitro primary evidence**: its abstract reports “**10 newly identified β-ureidopropionase deficient individuals**” and experimentally demonstrates exon skipping and diminished enzyme activity. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2)
- **Righetti et al., available online 25 July 2022**, *Molecular Genetics and Metabolism* 137:62–67, [DOI:10.1016/j.ymgme.2022.07.011](https://doi.org/10.1016/j.ymgme.2022.07.011), **human follow-up, literature review, and population analysis**: the abstract concludes that “**UPB1 should be considered a ‘gene of uncertain clinical significance’**.” This concerns the evidence for an attributable **clinical phenotype**, not whether UPB1 encodes the deficient enzyme. (righetti2022therelationshipbetween pages 1-2)
- **Nakajima et al., 2014**, *Journal of Inherited Metabolic Disease* 37:801–812, [DOI:10.1007/s10545-014-9682-y](https://doi.org/10.1007/s10545-014-9682-y), **human plus functional primary evidence**, **PMID:24526388** as listed in the later patient table: its abstract describes “**Highly variable phenotypes ranging from neurological involvement … to asymptomatic**.” The source also directly quantifies the common allele and residual enzyme activities. (nakajima2014clinicalbiochemicaland pages 1-2, righetti2022therelationshipbetween pages 3-4)

**Knowledge-base curation conclusion.** Annotate **MONDO:0013164 (beta-ureidopropionase deficiency)** with **UPB1** and a high-confidence **recessive enzyme/metabolite association**. Record neurological features as **reported, variably present, and causally uncertain**; record the dietary case and fluoropyrimidine association as **hypothesis-generating or unvalidated**, not established therapies or actionable pharmacogenomics. HP, GO, CL, UBERON, CHEBI, HGNC, and NCIT identifiers not independently looked up in the retrieved evidence are intentionally **left unset rather than guessed**. (OpenTargets Search: beta-ureidopropionase deficiency-UPB1, dobritzsch2022βureidopropionasedeficiencydue pages 1-2, righetti2022therelationshipbetween pages 1-2, nassogne2024neurologicalpresentationsof pages 6-7)

References

1. (dobritzsch2022βureidopropionasedeficiencydue pages 1-2): Doreen Dobritzsch, Judith Meijer, Rutger Meinsma, Dirk Maurer, Ardeshir A. Monavari, Anders Gummesson, Annika Reims, Jorge A. Cayuela, Natalia Kuklina, Jean-François Benoist, Laurence Perrin, Birgit Assmann, Georg F. Hoffmann, Jörgen Bierau, Angela M. Kaindl, and André B.P. van Kuilenburg. Β-ureidopropionase deficiency due to novel and rare upb1 mutations affecting pre-mrna splicing and protein structural integrity and catalytic activity. Molecular Genetics and Metabolism, 136:177-185, Jul 2022. URL: https://doi.org/10.1016/j.ymgme.2022.01.102, doi:10.1016/j.ymgme.2022.01.102. This article has 21 citations and is from a peer-reviewed journal.

2. (righetti2022therelationshipbetween pages 1-2): Sarah Righetti, Richard J.N. Allcock, Joy Yaplito-Lee, Louisa Adams, Carolyn Ellaway, Kristi J. Jones, Arthavan Selvanathan, Janice Fletcher, James Pitt, André B.P. van Kuilenburg, Martin B. Delatycki, Nigel G. Laing, and Edwin P. Kirk. The relationship between beta-ureidopropionase deficiency due to upb1 variants and human phenotypes is uncertain. Molecular Genetics and Metabolism, 137:62-67, Sep 2022. URL: https://doi.org/10.1016/j.ymgme.2022.07.011, doi:10.1016/j.ymgme.2022.07.011. This article has 13 citations and is from a peer-reviewed journal.

3. (nassogne2024neurologicalpresentationsof pages 6-7): Marie-Cécile Nassogne, Sandrine Marie, and Joseph P. Dewulf. Neurological presentations of inborn errors of purine and pyrimidine metabolism. European Journal of Paediatric Neurology, 48:69-77, Jan 2024. URL: https://doi.org/10.1016/j.ejpn.2023.11.013, doi:10.1016/j.ejpn.2023.11.013. This article has 21 citations and is from a peer-reviewed journal.

4. (righetti2022therelationshipbetween pages 3-4): Sarah Righetti, Richard J.N. Allcock, Joy Yaplito-Lee, Louisa Adams, Carolyn Ellaway, Kristi J. Jones, Arthavan Selvanathan, Janice Fletcher, James Pitt, André B.P. van Kuilenburg, Martin B. Delatycki, Nigel G. Laing, and Edwin P. Kirk. The relationship between beta-ureidopropionase deficiency due to upb1 variants and human phenotypes is uncertain. Molecular Genetics and Metabolism, 137:62-67, Sep 2022. URL: https://doi.org/10.1016/j.ymgme.2022.07.011, doi:10.1016/j.ymgme.2022.07.011. This article has 13 citations and is from a peer-reviewed journal.

5. (nakajima2014clinicalbiochemicaland pages 1-2): Yoko Nakajima, Judith Meijer, Doreen Dobritzsch, Tetsuya Ito, Rutger Meinsma, Nico G. G. M. Abeling, Jeroen Roelofsen, Lida Zoetekouw, Yoriko Watanabe, Kyoko Tashiro, Tomoko Lee, Yasuhiro Takeshima, Hiroshi Mitsubuchi, Akira Yoneyama, Kazuhide Ohta, Kaoru Eto, Kayoko Saito, Tomiko Kuhara, and André B. P. van Kuilenburg. Clinical, biochemical and molecular analysis of 13 japanese patients with β-ureidopropionase deficiency demonstrates high prevalence of the c.977g > a (p.r326q) mutation. Journal of Inherited Metabolic Disease, 37:801-812, Feb 2014. URL: https://doi.org/10.1007/s10545-014-9682-y, doi:10.1007/s10545-014-9682-y. This article has 36 citations and is from a peer-reviewed journal.

6. (cederfelt2023theallostericregulation pages 1-2): Daniela Cederfelt, Dilip Badgujar, Ayan Au Musse, Bernhard Lohkamp, U. Helena Danielson, and Doreen Dobritzsch. The allosteric regulation of β-ureidopropionase depends on fine-tuned stability of active-site loops and subunit interfaces. Biomolecules, 13:1763, Dec 2023. URL: https://doi.org/10.3390/biom13121763, doi:10.3390/biom13121763. This article has 2 citations.

7. (nakajima2014clinicalbiochemicaland pages 9-10): Yoko Nakajima, Judith Meijer, Doreen Dobritzsch, Tetsuya Ito, Rutger Meinsma, Nico G. G. M. Abeling, Jeroen Roelofsen, Lida Zoetekouw, Yoriko Watanabe, Kyoko Tashiro, Tomoko Lee, Yasuhiro Takeshima, Hiroshi Mitsubuchi, Akira Yoneyama, Kazuhide Ohta, Kaoru Eto, Kayoko Saito, Tomiko Kuhara, and André B. P. van Kuilenburg. Clinical, biochemical and molecular analysis of 13 japanese patients with β-ureidopropionase deficiency demonstrates high prevalence of the c.977g > a (p.r326q) mutation. Journal of Inherited Metabolic Disease, 37:801-812, Feb 2014. URL: https://doi.org/10.1007/s10545-014-9682-y, doi:10.1007/s10545-014-9682-y. This article has 36 citations and is from a peer-reviewed journal.

8. (nakajima2014clinicalbiochemicaland pages 4-6): Yoko Nakajima, Judith Meijer, Doreen Dobritzsch, Tetsuya Ito, Rutger Meinsma, Nico G. G. M. Abeling, Jeroen Roelofsen, Lida Zoetekouw, Yoriko Watanabe, Kyoko Tashiro, Tomoko Lee, Yasuhiro Takeshima, Hiroshi Mitsubuchi, Akira Yoneyama, Kazuhide Ohta, Kaoru Eto, Kayoko Saito, Tomiko Kuhara, and André B. P. van Kuilenburg. Clinical, biochemical and molecular analysis of 13 japanese patients with β-ureidopropionase deficiency demonstrates high prevalence of the c.977g > a (p.r326q) mutation. Journal of Inherited Metabolic Disease, 37:801-812, Feb 2014. URL: https://doi.org/10.1007/s10545-014-9682-y, doi:10.1007/s10545-014-9682-y. This article has 36 citations and is from a peer-reviewed journal.

9. (righetti2022therelationshipbetween pages 4-5): Sarah Righetti, Richard J.N. Allcock, Joy Yaplito-Lee, Louisa Adams, Carolyn Ellaway, Kristi J. Jones, Arthavan Selvanathan, Janice Fletcher, James Pitt, André B.P. van Kuilenburg, Martin B. Delatycki, Nigel G. Laing, and Edwin P. Kirk. The relationship between beta-ureidopropionase deficiency due to upb1 variants and human phenotypes is uncertain. Molecular Genetics and Metabolism, 137:62-67, Sep 2022. URL: https://doi.org/10.1016/j.ymgme.2022.07.011, doi:10.1016/j.ymgme.2022.07.011. This article has 13 citations and is from a peer-reviewed journal.

10. (cederfelt2023theallostericregulation pages 20-22): Daniela Cederfelt, Dilip Badgujar, Ayan Au Musse, Bernhard Lohkamp, U. Helena Danielson, and Doreen Dobritzsch. The allosteric regulation of β-ureidopropionase depends on fine-tuned stability of active-site loops and subunit interfaces. Biomolecules, 13:1763, Dec 2023. URL: https://doi.org/10.3390/biom13121763, doi:10.3390/biom13121763. This article has 2 citations.

11. (cederfelt2023theallostericregulation media 2f4f02d0): Daniela Cederfelt, Dilip Badgujar, Ayan Au Musse, Bernhard Lohkamp, U. Helena Danielson, and Doreen Dobritzsch. The allosteric regulation of β-ureidopropionase depends on fine-tuned stability of active-site loops and subunit interfaces. Biomolecules, 13:1763, Dec 2023. URL: https://doi.org/10.3390/biom13121763, doi:10.3390/biom13121763. This article has 2 citations.

12. (lee2015akoreancase pages 3-4): Jun Hwa Lee, André B. P. van Kuilenburg, N. G. G. M. Abeling, Valeria Vasta, and Si Houn Hahn. A korean case of β-ureidopropionase deficiency presenting with intractable seizure, global developmental delay, and microcephaly. JIMD reports, 19:117-21, Jan 2015. URL: https://doi.org/10.1007/8904\_2014\_379, doi:10.1007/8904\_2014\_379. This article has 16 citations and is from a peer-reviewed journal.

13. (nassogne2024neurologicalpresentationsof pages 5-6): Marie-Cécile Nassogne, Sandrine Marie, and Joseph P. Dewulf. Neurological presentations of inborn errors of purine and pyrimidine metabolism. European Journal of Paediatric Neurology, 48:69-77, Jan 2024. URL: https://doi.org/10.1016/j.ejpn.2023.11.013, doi:10.1016/j.ejpn.2023.11.013. This article has 21 citations and is from a peer-reviewed journal.

14. (yokoi2020impactofdpyd pages 1-2): Katsuyuki Yokoi, Yoko Nakajima, Hiroshi Matsuoka, Yasuko Shinkai, Takuma Ishihara, Yasuhiro Maeda, Takema Kato, Hidetoshi Katsuno, Koji Masumori, Kenji Kawada, Tetsushi Yoshikawa, Tetsuya Ito, and Hiroki Kurahashi. Impact of <i>dpyd</i>, <i>dpys</i>, and <i>upb1</i> gene variations on severe drug‐related toxicity in patients with cancer. Cancer Science, 111:3359-3366, Jul 2020. URL: https://doi.org/10.1111/cas.14553, doi:10.1111/cas.14553. This article has 31 citations and is from a peer-reviewed journal.

15. (OpenTargets Search: beta-ureidopropionase deficiency-UPB1): Open Targets Query (beta-ureidopropionase deficiency-UPB1, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

16. (lee2015akoreancase pages 1-3): Jun Hwa Lee, André B. P. van Kuilenburg, N. G. G. M. Abeling, Valeria Vasta, and Si Houn Hahn. A korean case of β-ureidopropionase deficiency presenting with intractable seizure, global developmental delay, and microcephaly. JIMD reports, 19:117-21, Jan 2015. URL: https://doi.org/10.1007/8904\_2014\_379, doi:10.1007/8904\_2014\_379. This article has 16 citations and is from a peer-reviewed journal.

17. (NCT06092346 chunk 1):  A Natural History Study Seeks to Understand the Clinical, Genomic, Pharmacological, Laboratory, and Dietary Determinates of Pyrimidine and Purine Metabolism Disorders. National Human Genome Research Institute (NHGRI). 2023. ClinicalTrials.gov Identifier: NCT06092346

18. (fang2019clinicalandgenetic pages 1-2): Yulian Fang, Chunquan Cai, Chao Wang, Bei Sun, Xinjie Zhang, Wenxuan Fan, Wenchao Hu, Yingtao Meng, Shuxiang Lin, Chunhua Zhang, Yuqin Zhang, and Jianbo Shu. Clinical and genetic analysis of 7 chinese patients with β-ureidopropionase deficiency. Medicine, 98:e14021, Jan 2019. URL: https://doi.org/10.1097/md.0000000000014021, doi:10.1097/md.0000000000014021. This article has 16 citations and is from a peer-reviewed journal.

19. (fang2019clinicalandgenetic pages 2-3): Yulian Fang, Chunquan Cai, Chao Wang, Bei Sun, Xinjie Zhang, Wenxuan Fan, Wenchao Hu, Yingtao Meng, Shuxiang Lin, Chunhua Zhang, Yuqin Zhang, and Jianbo Shu. Clinical and genetic analysis of 7 chinese patients with β-ureidopropionase deficiency. Medicine, 98:e14021, Jan 2019. URL: https://doi.org/10.1097/md.0000000000014021, doi:10.1097/md.0000000000014021. This article has 16 citations and is from a peer-reviewed journal.

20. (kummer2015dihydropyrimidinaseandβureidopropionase pages 1-2): Dominic Kummer, Tanja K Froehlich, Markus Joerger, Stefan Aebi, Johanna Sistonen, Ursula Amstutz, and Carlo R Largiadèr. Dihydropyrimidinase and β-ureidopropionase gene variation and severe fluoropyrimidine-related toxicity. Pharmacogenomics, 16 12:1367-77, Aug 2015. URL: https://doi.org/10.2217/pgs.15.81, doi:10.2217/pgs.15.81. This article has 18 citations and is from a peer-reviewed journal.

21. (shu2022casereporta pages 2-4): Jianbo Shu, Xiufang Zhi, Jing Chen, Meifang Lei, Jie Zheng, Wenchao Sheng, Chunhua Zhang, Dong Li, and Chunquan Cai. Case report: a case of β-ureidopropionase deficiency complicated with melas syndrome caused by upb1 variant and mitochondrial gene variant. Frontiers in Pediatrics, Feb 2022. URL: https://doi.org/10.3389/fped.2022.838341, doi:10.3389/fped.2022.838341. This article has 7 citations.

22. (righetti2022therelationshipbetween pages 4-4): Sarah Righetti, Richard J.N. Allcock, Joy Yaplito-Lee, Louisa Adams, Carolyn Ellaway, Kristi J. Jones, Arthavan Selvanathan, Janice Fletcher, James Pitt, André B.P. van Kuilenburg, Martin B. Delatycki, Nigel G. Laing, and Edwin P. Kirk. The relationship between beta-ureidopropionase deficiency due to upb1 variants and human phenotypes is uncertain. Molecular Genetics and Metabolism, 137:62-67, Sep 2022. URL: https://doi.org/10.1016/j.ymgme.2022.07.011, doi:10.1016/j.ymgme.2022.07.011. This article has 13 citations and is from a peer-reviewed journal.

23. (cederfelt2023theallostericregulation media b6af307d): Daniela Cederfelt, Dilip Badgujar, Ayan Au Musse, Bernhard Lohkamp, U. Helena Danielson, and Doreen Dobritzsch. The allosteric regulation of β-ureidopropionase depends on fine-tuned stability of active-site loops and subunit interfaces. Biomolecules, 13:1763, Dec 2023. URL: https://doi.org/10.3390/biom13121763, doi:10.3390/biom13121763. This article has 2 citations.

24. (hishinuma2020invitroassessment pages 10-13): Eiji Hishinuma, Evelyn Gutiérrez Rico, and Masahiro Hiratsuka. In vitro assessment of fluoropyrimidine-metabolizing enzymes: dihydropyrimidine dehydrogenase, dihydropyrimidinase, and β-ureidopropionase. Journal of Clinical Medicine, 9:2342, Jul 2020. URL: https://doi.org/10.3390/jcm9082342, doi:10.3390/jcm9082342. This article has 23 citations.

25. (zhang2026dysregulationofthe pages 20-21): Yu Zhang, Jia He, R. Zeng, Ming-Zhu Jiang, Shuang Xu, Yu-Xian Guo, Yue Zhang, Zhan-Jun Jia, R. You, Meng-Qiu Wu, Ai-Hua Zhang, and M. Bai. Dysregulation of the upb1-3-ureidopropionate pathway impairs fatty acid metabolism and exacerbates acute kidney injury. International Journal of Biological Sciences, 22:7644-7666, Aug 2026. URL: https://doi.org/10.7150/ijbs.135329, doi:10.7150/ijbs.135329. This article has 0 citations and is from a peer-reviewed journal.

26. (zhang2026dysregulationofthe pages 1-2): Yu Zhang, Jia He, R. Zeng, Ming-Zhu Jiang, Shuang Xu, Yu-Xian Guo, Yue Zhang, Zhan-Jun Jia, R. You, Meng-Qiu Wu, Ai-Hua Zhang, and M. Bai. Dysregulation of the upb1-3-ureidopropionate pathway impairs fatty acid metabolism and exacerbates acute kidney injury. International Journal of Biological Sciences, 22:7644-7666, Aug 2026. URL: https://doi.org/10.7150/ijbs.135329, doi:10.7150/ijbs.135329. This article has 0 citations and is from a peer-reviewed journal.

27. (shu2022casereporta pages 1-2): Jianbo Shu, Xiufang Zhi, Jing Chen, Meifang Lei, Jie Zheng, Wenchao Sheng, Chunhua Zhang, Dong Li, and Chunquan Cai. Case report: a case of β-ureidopropionase deficiency complicated with melas syndrome caused by upb1 variant and mitochondrial gene variant. Frontiers in Pediatrics, Feb 2022. URL: https://doi.org/10.3389/fped.2022.838341, doi:10.3389/fped.2022.838341. This article has 7 citations.

28. (shi2025thediagnosisand pages 10-11): Yuqing Shi, Zihan Wei, Yan Feng, Ya-Jing Gan, Guo-Yan Li, and Yanchun Deng. The diagnosis and treatment of disorders of nucleic acid/nucleotide metabolism associated with epilepsy. Acta Epileptologica, Apr 2025. URL: https://doi.org/10.1186/s42494-025-00201-x, doi:10.1186/s42494-025-00201-x. This article has 3 citations.

29. (lee2015akoreancase pages 4-5): Jun Hwa Lee, André B. P. van Kuilenburg, N. G. G. M. Abeling, Valeria Vasta, and Si Houn Hahn. A korean case of β-ureidopropionase deficiency presenting with intractable seizure, global developmental delay, and microcephaly. JIMD reports, 19:117-21, Jan 2015. URL: https://doi.org/10.1007/8904\_2014\_379, doi:10.1007/8904\_2014\_379. This article has 16 citations and is from a peer-reviewed journal.

30. (zhou2026carnosineamelioratesrenal pages 7-9): Yao Zhou, Jin-Shi Liu, Ling-Zhang Meng, Xiao-Jing Liang, Bo Wang, Guo-Zheng Qiu, Wen-Long Duan, Bao-Yao Zeng, Sheng-Xin Chen, Ming-Yu Pei, Yan-Lin Wei, R. Wu, Wan Chen, and Liwen Lyu. Carnosine ameliorates renal ischaemia–reperfusion injury by modulating mfn2/opa1 to restore mitochondrial homeostasis in upb1 deficiency. Scientific Reports, Sep 2026. URL: https://doi.org/10.1038/s41598-026-68195-1, doi:10.1038/s41598-026-68195-1. This article has 0 citations and is from a peer-reviewed journal.

31. (zhou2026carnosineamelioratesrenal pages 1-3): Yao Zhou, Jin-Shi Liu, Ling-Zhang Meng, Xiao-Jing Liang, Bo Wang, Guo-Zheng Qiu, Wen-Long Duan, Bao-Yao Zeng, Sheng-Xin Chen, Ming-Yu Pei, Yan-Lin Wei, R. Wu, Wan Chen, and Liwen Lyu. Carnosine ameliorates renal ischaemia–reperfusion injury by modulating mfn2/opa1 to restore mitochondrial homeostasis in upb1 deficiency. Scientific Reports, Sep 2026. URL: https://doi.org/10.1038/s41598-026-68195-1, doi:10.1038/s41598-026-68195-1. This article has 0 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Beta-Ureidopropionase_Deficiency-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000041 The requested visual content is found in Figures 1 and 8 of the document. - **Figure 1A** (from page 6) shows a homology model of t](Beta-Ureidopropionase_Deficiency-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 5 |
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

- `OMIM:613161` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.