---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T18:08:53.642134'
end_time: '2026-12-14T18:16:18.398601'
duration_seconds: 444.76
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Baylisascariasis
  mondo_id: MONDO:0000297
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Baylisascaris procyonis caused disease or disorder; Baylisascaris procyonis
    disease or disorder; Baylisascaris procyonis infectious disease; raccoon roundworm
    infection
provider_config:
  trajectory_id: bf07dfbf-74fa-43bc-bd3e-f44ca7169842
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: bf07dfbf-74fa-43bc-bd3e-f44ca7169842
trajectory_id: bf07dfbf-74fa-43bc-bd3e-f44ca7169842
answer_status: successful
citation_count: 38
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0000297
    reported_labels:
    - baylisascariasis; identifier supplied in the question
    ontology_label: baylisascariasis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Baylisascariasis-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Baylisascariasis-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000018 The requested fundus photographs from
    Figure 1, showing the subretinal nematode before (A) and after (B) laser ablation
    treatment i'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Baylisascariasis
- **MONDO ID:** MONDO:0000297 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Baylisascaris procyonis caused disease or disorder; Baylisascaris procyonis disease or disorder; Baylisascaris procyonis infectious disease; raccoon roundworm infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Baylisascariasis** covering all of the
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

# Baylisascariasis: disease-characteristics research report

**Disease identity and causal gene.** Baylisascariasis, MONDO:0000297 (baylisascariasis; identifier supplied in the question), is an acquired infection caused principally by larvae of the raccoon roundworm *Baylisascaris procyonis*. **There is no established human causal gene**: the initiating cause is ingestion of infectious parasite eggs, not an inherited human variant. Human infection can produce neural, ocular, or visceral larva migrans, or remain clinically unrecognized. “Raccoon roundworm infection” and “*B. procyonis* infection” are useful synonyms; *B. procyonis* is the organism, not a gene symbol. (graeffteixeira2016updateonbaylisascariasis pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 2-3, sircar2016raccoonroundworminfection pages 1-2)

**Scope and provenance.** This is a synthesis of published case reports, CDC investigations, laboratory studies, serosurveys, and animal investigations—not an individual electronic health record. Apart from the question-supplied MONDO identifier, an exact OMIM, Orphanet, ICD-10/11, MeSH, HPO, GO, CL, UBERON, CHEBI, NCIT, HGNC, or NCBITaxon identifier was **not independently verified** in the retrieved sources. Such identifiers are therefore deliberately not assigned. Where useful, candidate *concepts* for subsequent ontology curation are named without invented CURIEs. The retrieved articles did not establish PMIDs reliably; verified publication dates and DOI URLs appear below instead. (graeffteixeira2016updateonbaylisascariasis pages 1-2, sircar2016raccoonroundworminfection pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 1-2)

## 1. Disease information

Adult worms generally inhabit raccoon intestines; raccoons shed eggs in feces, and humans are accidental hosts in which larvae migrate through tissues rather than establish a typical egg-shedding intestinal infection. Neural infection is especially destructive; isolated ocular infection may present chiefly as impaired vision. A 2016 CDC investigation noted that U.S. disease was not nationally notifiable and that only 22 documented U.S. cases had been reported during 1973–2010, underscoring the difference between *reported cases* and population incidence. The disease is not appropriately classified as an OMIM-style Mendelian disorder. (sircar2016raccoonroundworminfection pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 2-3)

## 2. Etiology, risk, and protection

**Infectious cause and exposure.** Raccoon feces contaminate communal latrines, soil, rooftops, yards, and objects; shed eggs become infectious after approximately **2–4 weeks** in the environment and can persist for years. Infection follows inadvertent oral ingestion of embryonated eggs. Egg dose and the eventual sites of larval migration influence clinical severity. Young children with hand-to-mouth behavior and people with pica or geophagia have particularly clear exposure risks; older people can also be affected during outdoor or occupational activities. Direct handling of a raccoon is *not* required: a 2024 Los Angeles investigation found feces beneath a rooftop latrine at one patient’s residence, although that specific source was not proven. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, vaughan2025baylisascariasis(raccoonroundworm pages 4-5, rascoe2013interlaboratoryoptimizationand pages 1-2)

**Protective factors.** Preventing ingestion—not changing a genetic susceptibility—is the established approach: supervise children outdoors, prevent soil/feces ingestion, wash hands after outdoor activity, avoid feeding or keeping raccoons, secure food and refuse, cover sandboxes, exclude raccoons, and remove latrines safely. The epidemiologic evidence supports these as exposure-reduction measures, not as quantified individual protective effect sizes. Heat or steam is favored for contaminated surfaces because eggs resist common disinfection; the 2016 review reports egg inactivation at **62°C for less than one minute** under studied conditions. (vaughan2025baylisascariasis(raccoonroundworm pages 4-5, graeffteixeira2016updateonbaylisascariasis pages 20-21, sircar2016raccoonroundworminfection pages 1-2)

**Genetics and gene–environment interaction.** No pathogenic human allele, protective allele, modifier gene, heritable penetrance estimate, or validated host genotype-by-exposure interaction was identified. Developmental disability can increase exposure *behaviorally* when associated with pica; it should not be annotated as a demonstrated genetic cause of baylisascariasis. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 4-5)

## 3. Phenotypes and functional impact

The following are **phenotype concepts for later HPO lookup**, not verified HP-coded annotations. Frequencies cannot be generalized from the heavily selected published cases; case-specific percentages below refer to laboratory measurements, not symptom frequency. (sircar2016raccoonroundworminfection pages 1-2, brosius2022clinicalreasoninga pages 1-3)

| Phenotype concept and type | Onset, course, and impact | Evidence |
|---|---|---|
| Fatigue, fever, nausea, lethargy, irritability; symptoms/behavioral change | Often precede neural deficits after a roughly 2–4-week incubation; nonspecific and potentially rapidly progressive. | (brosius2022clinicalreasoninga pages 1-3, graeffteixeira2016updateonbaylisascariasis pages 9-10) |
| Encephalopathy, confusion, developmental regression, decreased interaction; neurologic signs | Variable severity; can progress to coma or persistent cognitive dependence. | (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, graeffteixeira2016updateonbaylisascariasis pages 9-10) |
| Ataxia, gait instability, tremor, weakness, hypertonia, hemiparesis or paralysis; neurologic signs | Common in recognized neural presentations, but no defensible population frequency. Severe disease can impair walking and self-care. | (brosius2022clinicalreasoninga pages 1-3, brosius2022clinicalreasoninga pages 3-5, vaughan2025baylisascariasis(raccoonroundworm pages 2-4) |
| Seizures; neurologic sign | May accompany progressive encephalitis; can contribute to prolonged hospitalization and disability. | (sircar2016raccoonroundworminfection pages 2-3, brosius2022clinicalreasoninga pages 1-3) |
| Visual impairment, retinitis or subretinal larva; ocular signs | May be **unilateral** in isolated ocular disease; damage may be permanent. Cortical visual impairment can occur without a visible retinal lesion. | (sircar2016raccoonroundworminfection pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, brosius2022clinicalreasoninga pages 3-5) |
| Peripheral and cerebrospinal-fluid eosinophilia; laboratory abnormalities | Important diagnostic clues in neural disease, **not obligatory in isolated ocular disease**. In one 2024 child, blood and CSF differentials contained 53% and 16% eosinophils, respectively. | (sircar2016raccoonroundworminfection pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 2-4) |
| Diffuse or multifocal deep white-matter MRI abnormalities; imaging sign | Usually accompany CNS disease and may evolve after symptom onset; not pathognomonic. | (sircar2016raccoonroundworminfection pages 1-2, brosius2022clinicalreasoninga pages 1-3, graeffteixeira2016updateonbaylisascariasis pages 9-10) |
| Dysphagia, incontinence, persistent motor or cognitive deficit; complications | Particularly consequential in severe surviving cases; one 2015 child required rehabilitation after paralysis, dysphagia, and incontinence. | (sircar2016raccoonroundworminfection pages 2-3) |

No disease-specific EQ-5D, SF-36, PROMIS, or per-phenotype quality-of-life estimates were identified. The observed need for a feeding tube, rehabilitation, and persistent visual and cognitive support provides more defensible functional descriptions than an invented numerical quality-of-life score. (vaughan2025baylisascariasis(raccoonroundworm pages 2-4, sircar2016raccoonroundworminfection pages 2-3)

## 4. Genetic and molecular information

**Human disease genetics:** no causal HGNC gene, OMIM gene entry, ACMG-classified pathogenic variant, allele-frequency estimate, somatic/germline variant distinction, chromosomal lesion, founder effect, or demonstrated disease-specific epigenetic change applies or was established. Parasite **rBpRAG1** is a recombinant *parasite antigen used in antibody assays*, **not** a human causal gene or a clinically established pathogenic variant. The assay targets a roughly **37-kDa** antigen band. The relevance of parasite sequence variation to individual human prognosis has not been established by the cited clinical studies. (rascoe2013interlaboratoryoptimizationand pages 1-2, rascoe2013interlaboratoryoptimizationand pages 2-4, huertabeltran2025zoonoticbaylisascarisprocyonis pages 1-3)

## 5. Environmental information

The principal environmental reservoir is persistent embryonated eggs in raccoon-contaminated feces and soil; domestic dogs may also shed *Baylisascaris* eggs, although detecting eggs in a dog sample does not necessarily prove a patent infection because coprophagy or spurious passage is possible. A California study of **215 latrines** reported eggs in **44%–53%** and infectious eggs in **16%–32%**, depending on the surveyed community: these are *latrine* observations, not human infection rates. No evidence establishes cigarette smoking, alcohol, ordinary dietary composition, pollution, radiation, or exercise as specific causal factors. (jones2025distributionandprevalence pages 4-5, jones2025distributionandprevalence pages 3-4, sircar2016raccoonroundworminfection pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—documented steps unless marked inferred:**

1. Raccoon intestinal infection **leads to** shedding of eggs at latrines; environmental embryonation **results in** infectious eggs. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 2-3)
2. Ingestion of contaminated soil, feces, or objects **leads to** larval hatching and intestinal-wall penetration in the accidental human host. (graeffteixeira2016updateonbaylisascariasis pages 2-3, sircar2016raccoonroundworminfection pages 1-2)
3. Hematogenous somatic migration **leads to** distribution to viscera and, in a minority of larvae, CNS and eye; the roughly **5%–7% CNS entry** figure comes chiefly from biological/experimental evidence and is **not** an individually measured human probability. (graeffteixeira2016updateonbaylisascariasis pages 2-3, graeffteixeira2016updateonbaylisascariasis pages 9-10)
4. **Neural branch:** continuing larval migration and enlargement **lead to** tissue tracks, hemorrhage or necrosis and eosinophil-rich inflammation; these **result in** white-matter lesions, encephalopathy, ataxia, seizures, and potentially lasting neurologic injury. The contribution of parasite-induced damage is observed histologically; the exact relative contribution of each inflammatory mediator in humans remains **inferred**. (rascoe2013interlaboratoryoptimizationand pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 16-17, brosius2022clinicalreasoninga pages 3-5)
5. **Ocular branch:** migration into retina or subretinal tissue **leads to** retinitis/neuroretinitis and potentially unilateral visual loss; visualization of a living subretinal nematode has been documented in a 2024 patient. (sircar2016raccoonroundworminfection pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm media a2956a50)
6. **Visceral branch:** migration through lung, liver, myocardium, and other tissues **leads to** eosinophilic inflammation or granuloma formation, occasionally organ-specific injury; most detailed tissue evidence derives from autopsies and animal investigations, not systematic human sampling. (graeffteixeira2016updateonbaylisascariasis pages 9-10, graeffteixeira2016updateonbaylisascariasis pages 16-17)
7. Larval persistence or residual injury **results in** either stabilization/recovery or enduring neurologic and visual disability, depending partly on dose, location, and treatment timing; the individual contribution of prompt therapy remains **inferred from case observations**, not proven in a randomized human trial. (graeffteixeira2016updateonbaylisascariasis pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, brosius2022clinicalreasoninga pages 3-5)

**Cellular and molecular detail.** Primate experimental pathology and human pathology summaries describe migrating larvae with necrotizing tracks, eosinophils, macrophages, lymphocytes, plasma cells, and later gliosis; eosinophil major basic protein was identified in affected tracks. An individual clinical report discusses eosinophil degranulation and neurotoxic mediators, including interleukin-5, but does **not** establish a disease-specific IL-5 intervention target. A review describes an approximately **60–70-µm-diameter** larva with paired lateral alae as a tissue-morphology clue. Candidate GO concepts for curation include larval migration, inflammatory response, eosinophil activation, tissue necrosis, and gliosis; candidate CL concepts include eosinophil, macrophage, lymphocyte, plasma cell, neuron, and microglial cell. Their exact identifiers require separate ontology verification. (graeffteixeira2016updateonbaylisascariasis pages 16-17, brosius2022clinicalreasoninga pages 3-5, pfetzing2024cerebralbaylisascariosisin pages 1-2)

**Boundaries of knowledge.** No *B. procyonis*-specific human Wnt, MAPK, PI3K–AKT, mTOR, metabolic-enzyme, protein-misfolding, epigenetic, transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, integrated multi-omic, or CRISPR-screen causal mechanism was established in the retrieved disease studies. The documented disease mechanism is **larval migration plus host inflammatory injury**, not a specified inherited signaling defect. (graeffteixeira2016updateonbaylisascariasis pages 2-3, graeffteixeira2016updateonbaylisascariasis pages 16-17)

## 7. Anatomical structures affected

The **brain and meninges**, cerebral deep/periventricular white matter, cerebellum, and sometimes spinal cord are primary neural sites; the **retina and subretinal compartment** are ocular sites. Liver, lungs, mesentery, and myocardium can be involved during visceral migration. Neural imaging may be bilateral or asymmetric; isolated ocular disease can be unilateral. Tissue-level lesions involve nervous tissue, vascular and inflammatory compartments, and granulomas. The cited pathology does not establish a particular human intracellular organelle as the initiating site of damage. These are candidate UBERON anatomical concepts and GO cellular-component concepts for curation, **without unverified numerical identifiers**. (graeffteixeira2016updateonbaylisascariasis pages 9-10, graeffteixeira2016updateonbaylisascariasis pages 16-17, sircar2016raccoonroundworminfection pages 2-3, brosius2022clinicalreasoninga pages 1-3)

## 8. Temporal development

Eggs become infectious **weeks after shedding**; clinical neural illness typically begins around **2–4 weeks after ingestion**, often progressing from nonspecific symptoms to neurologic dysfunction over days. Experimental animal CNS signs can begin earlier, but animal timing should not be treated as a fixed human incubation period. Severe cases may have lifelong sequelae; isolated ocular findings and minimally symptomatic antibody-positive exposures illustrate a broader, incompletely quantified spectrum. No validated formal staging system, population remission rate, or reliable relapse rate was identified. One adult in the 2016 series had recurrent symptoms after initial treatment, but whether this represented renewed infection or persistence was unclear. The **highest-leverage intervention window is immediately after recognized ingestion**, before substantial tissue invasion; this is supported most strongly by animal work and expert practice rather than randomized human evidence. (brosius2022clinicalreasoninga pages 1-3, graeffteixeira2016updateonbaylisascariasis pages 9-10, sircar2016raccoonroundworminfection pages 2-3, graeffteixeira2016updateonbaylisascariasis pages 19-20)

## 9. Inheritance, epidemiology, and population

**Inheritance:** none established; concepts such as Mendelian penetrance, anticipation, carrier frequency, consanguinity, and germline mosaicism do not describe this acquired parasitic disease. Sex and age distributions of *reported severe cases* are affected by exposure and ascertainment, not proven sex-linked genetic susceptibility. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, sircar2016raccoonroundworminfection pages 1-2)

**Human burden:** a 2018 investigation summarized **31 documented North American cases**, of which **28/31 (90%)** were described as encephalopathy or meningoencephalitis and **17/31 (55%)** were children younger than two. These proportions characterize published clinically recognized cases, **not all infections**. The 2025 Los Angeles report quoted **35 previously reported U.S. cases**; a 2025 canine-surveillance paper referred to **at least 54 cases in the wider literature**. These counts use different geography, dates, and inclusion criteria and should not be conflated. Population incidence and prevalence of symptomatic disease per 100,000 cannot be calculated from them. (kawakami2018notesfromthe pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 1-2, jones2025distributionandprevalence pages 1-2)

**Evidence for underrecognition:** **24/347** asymptomatic wildlife rehabilitators had antibodies in a 2012–2015 survey (crude **7%**; assay-adjusted **5.7%**). In a 2014–2016 Santa Barbara convenience sample, **11/138** general volunteers were seropositive (apparent **8.0%**; adjusted **6.9%**). Antibodies do **not** demonstrate current illness, lifetime clinical risk, or population-wide prevalence. Both surveys have selection and assay limitations. (sapp2016baylisascarisprocyonisroundworm pages 1-2, weinstein2017seroprevalenceofbaylisascaris pages 1-2)

**Geography and reservoirs:** North America remains a major documented focus, with recognized risk in the Midwest, Northeast, and West Coast; infection also occurs in southeastern U.S. raccoons and introduced European raccoons. A study of raccoons collected in Mississippi during **2023–2024**, published in **2025**, identified worms at necropsy in **6/46 (13.0%)** and fecal DNA in **12/45 (26.7%)**—different methods and denominators, not a human rate. Another study of veterinary submissions from **2017–2023**, published in **2025**, found eggs in **2,927/61,129,486 dog samples (0.0048%)**. Sampling and potential spurious passage limit inference about the true dog population. (sircar2016raccoonroundworminfection pages 1-2, huertabeltran2025zoonoticbaylisascarisprocyonis pages 1-3, jones2025distributionandprevalence pages 1-2, jones2025distributionandprevalence pages 3-4)

The main numerical findings and their appropriate denominators are summarized here:

| Domain | Specific observed results | Evidence type | Interpretation and limitations |
|---|---|---|---|
| Serodiagnosis, 2013 | rBpRAG1 Western blot identified 14/16 patients; sensitivity was 88% and specificity was 98%; no cross-reactivity with *Toxocara*-positive sera was observed. (rascoe2013interlaboratoryoptimizationand pages 1-2, rascoe2013interlaboratoryoptimizationand pages 2-4) | Interlaboratory diagnostic-accuracy study | The positive-case set was small. IgG supports infection or exposure but does not establish timing or active disease. |
| U.S. clinical cases, 2013–2015; published 2016 | Seven cases comprised six neural and one ocular infection. All survived; four CNS patients had neurologic deficits, approximately half of the full series. (sircar2016raccoonroundworminfection pages 1-2, sircar2016raccoonroundworminfection pages 2-3) | CDC case series | Cases were ascertained through specimens submitted to CDC; the findings are not incidence or population-outcome estimates. |
| Occupational serology, 2012–2015; published 2016 | 24/347 asymptomatic wildlife rehabilitators were antibody-positive: crude seroprevalence was 7% (95% CI 4.7%–10.1%) and assay-adjusted prevalence was 5.7% (95% CI 2.2%–9.2%). (sapp2016baylisascarisprocyonisroundworm pages 1-2, sapp2016baylisascarisprocyonisroundworm pages 2-3) | Cross-sectional convenience serosurvey | Seropositivity suggests prior or subclinical infection, not active disease. Convenience sampling and occupational exposure limit generalization. |
| California community serology, 2014–2016; published 2017 | 11/138 general volunteers were seropositive: apparent prevalence was 8.0% (95% CI 4.5%–13.7%) and assay-adjusted prevalence was 6.9% (95% CI 2.5%–13.4%). (weinstein2017theecologyand pages 90-95, weinstein2017seroprevalenceofbaylisascaris pages 1-2) | Community convenience serosurvey | Few participants were positive, and no reliable risk-factor associations emerged. Selection bias, uncertain antibody persistence, and possible cross-reactivity limit inference. |
| Neurologic prognosis and recovery, 2022 | The report cited 31 other CNS cases and stated that more than 25% were lethal; its patient achieved near-complete recovery after albendazole plus corticosteroids. (brosius2022clinicalreasoninga pages 1-3, brosius2022clinicalreasoninga pages 3-5) | Human case report with historical summary | Historical case counts and mortality vary among publications and between summary formulations. Publication bias prevents population-level prognosis estimates. |
| Los Angeles pediatric cases, occurred 2024; published 2025 | Two unrelated children had eosinophilic meningoencephalitis and ocular larvae. After six weeks of albendazole plus corticosteroids, one returned to neurologic baseline; the child diagnosed about three months after onset retained severe cognitive, motor, and visual impairment. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, vaughan2025baylisascariasis(raccoonroundworm pages 4-5) | CDC clinical and public-health investigation | Two cases cannot establish treatment effectiveness. Their contrasting outcomes support, but do not prove, the importance of early treatment. |
| Avian natural disease, 2024 | A 2-month-old rainbow lorikeet developed progressive neurologic signs and died; necropsy showed severe granulomatous-to-necrotizing encephalitis containing a larval nematode. (pfetzing2024cerebralbaylisascariosisin pages 1-2) | Veterinary case report | This demonstrates natural neural larva migrans in a bird, but its pathology and course cannot be extrapolated quantitatively to humans. |
| Canine surveillance, 2017–2023; published 2025 | Baylisascaris eggs were detected in 2,927/61,129,486 canine fecal samples (0.0048%) from 47 U.S. states, Washington, D.C., and Ontario. (jones2025distributionandprevalence pages 1-2, jones2025distributionandprevalence pages 2-3) | Multilaboratory fecal-flotation surveillance | Fecal egg detection does not necessarily prove patent infection. Submission bias, variable methods, coprophagy, and underrepresentation of untreated or feral dogs limit generalization. |
| Mississippi raccoon surveillance, 2023–2024; published 2025 | *B. procyonis* was detected in 6/46 raccoons by necropsy (13.0%) and in 12/45 fecal samples by ddPCR (26.7%). (huertabeltran2025zoonoticbaylisascarisprocyonis pages 1-3) | Wildlife necropsy and molecular survey | These are reservoir data, not human prevalence. The small, geographically restricted sample and method-dependent detection rates preclude statewide prevalence inference. |


*Table: Compact quantitative evidence spanning diagnosis, human disease, seroepidemiology, and animal surveillance. The limitations distinguish antibody exposure, clinical cases, fecal detection, and reservoir prevalence.*

## 10. Diagnostics

**Clinical approach.** Consider the disease in an exposed child or adult with eosinophilic meningoencephalitis, progressive neurologic deficits, or a suggestive retinal larva. Obtain exposure history, complete blood count **with a manual differential when needed**, lumbar puncture and CSF differential when safe, MRI of brain ± spine, and a dilated ophthalmologic examination. In one 2022 case, automated counts misclassified eosinophils as monocytes; repeat testing showed **44% blood eosinophils** and **69% CSF eosinophils**. One commonly used definition of eosinophilic meningoencephalitis is **>10 eosinophils/µL CSF and/or >10% of CSF leukocytes**. Negative stool ova-and-parasite testing does not rule out tissue larva migrans in an accidental human host; the 2018 confirmed toddler had a negative stool study. EEG can document encephalopathic slowing or assess seizures but is not specific. (brosius2022clinicalreasoninga pages 1-3, brosius2022clinicalreasoninga pages 3-5, kawakami2018notesfromthe pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 2-3)

**Specific testing.** Reference-laboratory serum and sometimes CSF **rBpRAG1 immunoblot** support infection in the right clinical setting. An interlaboratory evaluation identified **14/16 patients** and estimated **88% sensitivity and 98% specificity**; its small positive-case sample limits precision. Importantly, IgG may reflect past exposure, and negative CSF with positive serum has occurred in confirmed or strongly suspected patients. The earlier **ELISA** is not interchangeable with the immunoblot: reported performance was approximately **85% sensitivity and 87% specificity**, with some *Toxocara* cross-reactivity. Visible subretinal larvae strongly support ocular infection; tissue larval morphology can support or confirm neural disease but obtaining a brain biopsy is often impractical. MRI white-matter abnormalities are supportive, not diagnostic. Figure 1 of the 2025 CDC report documents the subretinal nematode before and after laser ablation. (rascoe2013interlaboratoryoptimizationand pages 1-2, rascoe2013interlaboratoryoptimizationand pages 2-4, sircar2016raccoonroundworminfection pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm media a2956a50)

**Differential diagnosis.** *Toxocara* infection and other causes of eosinophilic meningitis, including *Angiostrongylus cantonensis* and *Gnathostoma* infection, warrant exposure-directed evaluation. Acute disseminated encephalomyelitis and other neuroinflammatory conditions can mimic MRI findings; a 2024 Los Angeles child was initially treated for presumed autoimmune demyelination before the parasite was considered. There is no established disease-specific genetic testing algorithm, newborn or carrier screening, or validated RNA-/protein-/metabolite-based clinical diagnostic test. Environmental fecal testing can identify a plausible hazard but cannot by itself establish an individual’s exposure source. (brosius2022clinicalreasoninga pages 3-5, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, rascoe2013interlaboratoryoptimizationand pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 4-5)

## 11. Outcome and prognosis

Neural disease can be fatal or leave severe long-term cognitive, motor, visual, swallowing, and continence deficits. A 2022 case-report abstract described **31 other historical CNS cases** and stated that **more than 25%** had been lethal; historical counts and selected literature cohorts do not supply a reliable contemporary mortality probability. In the separate 2013–2015 CDC series, **all seven survived**, yet **four** had neurologic deficits according to the case-summary table. In the two 2024 Los Angeles cases, the earlier-recognized adolescent returned to neurologic baseline, whereas the younger child, diagnosed roughly **three months** after onset, had severe residual cognitive, motor, and visual impairment. A 2022 infant had marked recovery after treatment but still had subtle abnormalities at longer follow-up. These observations favor early recognition but cannot isolate the effect of treatment from dose, initial injury, and other differences. Five-/ten-year survival, population life expectancy, standardized disability scores, and validated prognostic biomarkers have not been established. (brosius2022clinicalreasoninga pages 1-3, sircar2016raccoonroundworminfection pages 1-2, sircar2016raccoonroundworminfection pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 2-4, brosius2022clinicalreasoninga pages 3-5)

## 12. Treatment

**Clinical strategy:** assess exposure and urgency; obtain specimens where feasible **without delaying treatment** in strongly suspected infection; initiate specialist-guided **albendazole plus corticosteroids** for suspected neural disease; treat a visible ocular larva with ophthalmology-directed laser photocoagulation when anatomically safe; address seizures, raised intracranial pressure, swallowing difficulty, mobility, and rehabilitation needs. Albendazole is an anthelmintic directed at larvae; corticosteroids aim to limit inflammatory injury, including the potentially intensified response to dying larvae. Human dose and duration are **not standardized by randomized trials**. These are candidate NCIT clinical-intervention and CHEBI drug concepts for downstream lookup; exact IDs have not been verified. (brosius2022clinicalreasoninga pages 3-5, graeffteixeira2016updateonbaylisascariasis pages 19-20, graeffteixeira2016updateonbaylisascariasis pages 20-21)

For **suspected recent high-risk ingestion before symptoms**, the 2025 CDC report describes oral albendazole **25–50 mg/kg/day for 10–20 days**, begun as soon as possible, **ideally within three days**, as a *possible* postexposure approach—not a proven regimen for all contacts. For **established neural disease**, published regimens differ: a 2017 toddler received **25 mg/kg/day for 28 days** with intravenous steroids and improved; the 2022 infant initially received **40 mg/kg/day divided twice daily**, with corticosteroids, and later another **28-day** course because of evolving findings. Both 2024 Los Angeles patients received **six weeks** of albendazole and corticosteroids. In experimentally infected mice, albendazole at **25–50 mg/kg on postinfection days 1–10** prevented CNS disease; this animal result is **not** a human efficacy or dosing estimate. Clinicians should weigh drug and steroid adverse effects according to the patient and planned duration; disease-specific adverse-event rates and pharmacogenomic guidance were not identified. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, kawakami2018notesfromthe pages 1-2, brosius2022clinicalreasoninga pages 3-5, graeffteixeira2016updateonbaylisascariasis pages 19-20)

When an ocular worm is visible and away from critical structures, laser destruction is an established case-based intervention. The inspected CDC figure directly depicts pretreatment and immediate post-laser appearances. Antihelminthic use for *isolated* ocular disease is less certain than for concurrent neural/visceral disease; treatment should be individualized. A ventriculoperitoneal shunt was used for raised intracranial pressure in one adult; feeding-tube support and rehabilitation were necessary in other severe cases. No established gene, cell, RNA, checkpoint-inhibitor, or other targeted human therapy, nor a disease-specific interventional-trial response rate or verified NCT number, emerged from the searches. (vaughan2025baylisascariasis(raccoonroundworm media a2956a50, graeffteixeira2016updateonbaylisascariasis pages 19-20, sircar2016raccoonroundworminfection pages 2-3, vaughan2025baylisascariasis(raccoonroundworm pages 2-4)

## 13. Prevention and public-health implementation

**Primary:** reduce raccoon attraction and access, avoid contact with feces and latrines, prevent children's pica-related ingestion where possible, wash hands after outdoor work/play, cover sandboxes, and remove or professionally remediate latrines with appropriate precautions and heat-based decontamination. Veterinarians can assess dog parasite prevention; environmental management remains important because deworming an animal does not remove existing infectious eggs. No human vaccine exists. (vaughan2025baylisascariasis(raccoonroundworm pages 4-5, graeffteixeira2016updateonbaylisascariasis pages 20-21, jones2025distributionandprevalence pages 1-2)

**Secondary:** after a credible ingestion or a compatible eosinophilic syndrome, promptly seek clinical/public-health consultation, obtain appropriate diagnostic samples, and consider early albendazole as above. There is no validated universal population, prenatal, newborn, or genetic screening program. **Tertiary:** manage neural inflammation and complications, arrange serial neurologic/ophthalmologic assessment and rehabilitation, and prevent renewed environmental exposure. A concrete real-world response in Los Angeles contacted **476 households and 35 childcare centers** after its two 2024 cases; two siblings at a persistently contaminated residence received a **10-day** albendazole course as individualized prophylaxis. These are implementations, not evidence that population campaigns or contact prophylaxis have a measured efficacy. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2, vaughan2025baylisascariasis(raccoonroundworm pages 4-5, vaughan2025baylisascariasis(raccoonroundworm pages 2-4)

## 14. Other species and natural disease

Raccoons are the main definitive host; dogs can sometimes act as alternative definitive hosts. Numerous birds and mammals are susceptible as accidental/paratenic hosts and may develop neural or ocular disease. A **2024** German veterinary case report described a **two-month-old rainbow lorikeet** with apathy and torticollis, death after four symptomatic days, and a larva within severe granulomatous-to-necrotizing cerebral encephalitis. The investigators inferred *B. procyonis* identity from morphology and epidemiology, a qualification important for evidence annotation. A **2025** survey of **146 German raccoons** found **66.4% infected** in its sampled regions; this is geographically selected reservoir prevalence, not European human risk. No meaningful disease-associated breed, vertebrate-breed ontology term, or inherited cross-species ortholog model is established for this infection. Exact NCBITaxon identifiers were not verified. (pfetzing2024cerebralbaylisascariosisin pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 1-2)

## 15. Model organisms and research gaps

**Experimental models:** egg-challenged mice and experimentally infected nonhuman primates have been used to study larval neuroinvasion, timing, pathology, and early anthelmintic intervention. Mice reproduced fatal neural disease in untreated groups and protection with early albendazole under the cited experimental regimen; primate brain pathology showed larval tracks, hemorrhage, necrosis, and inflammation. **Natural veterinary models:** infected birds, including the 2024 lorikeet, demonstrate severe CNS disease after environmental exposure. Neither model directly estimates human drug effectiveness, human symptom frequencies, or long-term quality of life. The searched evidence did not identify a disease-specific knockout/knock-in, organoid, iPSC, zebrafish, single-cell, spatial-transcriptomic, or CRISPR-screen model. Priorities are better human incidence measurement, test validation in early infection, controlled evaluation of postexposure therapy, optimal treatment duration, and safer environmental control. (graeffteixeira2016updateonbaylisascariasis pages 19-20, graeffteixeira2016updateonbaylisascariasis pages 16-17, pfetzing2024cerebralbaylisascariosisin pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 20-21)

### Primary-source abstract quotations and links

- **Human 2024 cases, published July 31, 2025:** Vaughan et al., *MMWR*, “*Both were treated with albendazole and corticosteroids. The first patient returned to baseline neurologic status, but delays in diagnosis and treatment of the second patient resulted in severe neurologic sequelae.*” The accessible document did not reliably supply a DOI or PMID; identifying title: *Baylisascariasis (Raccoon Roundworm Infection) in Two Unrelated Children—Los Angeles County, California, 2024*. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2)
- **Interlaboratory diagnostic study, published November 2013:** Rascoe et al., “*The rBpRAG1 Western blot assay showed no cross-reactivity with Toxocara-positive serum and had an overall sensitivity of 88% and a specificity of 98%.*” https://doi.org/10.1128/CVI.00387-13. (rascoe2013interlaboratoryoptimizationand pages 1-2)
- **Occupational serosurvey, published December 2016:** Sapp et al., “*We tested 347 asymptomatic adult wildlife rehabilitators for B. procyonis antibodies; 24 were positive*.” https://doi.org/10.3201/eid2212.160467. (sapp2016baylisascarisprocyonisroundworm pages 1-2)
- **Neurologic case, published November 2022:** Brosius et al., “*this child had a remarkably positive outcome with near complete recovery of neurologic function after treatment with albendazole and steroids.*” https://doi.org/10.1212/WNL.0000000000201233. (brosius2022clinicalreasoninga pages 1-3)
- **Natural avian disease, published March 2024:** Pfetzing et al., “*In the cerebrum a focally extensive severe granulomatous to necrotizing encephalitis with an intralesional larval nematode was diagnosed.*” https://doi.org/10.1186/s12917-024-03946-8. (pfetzing2024cerebralbaylisascariosisin pages 1-2)
- **Recent reservoir surveillance, published October 2025:** Huerta-Beltrán et al. screened raccoons collected in **2023–2024** and reported **13.0% necropsy** versus **26.7% fecal ddPCR** positivity. https://doi.org/10.3201/eid3110.250658. (huertabeltran2025zoonoticbaylisascarisprocyonis pages 1-3)

**Interpretive conclusion.** Baylisascariasis is best represented in a disease knowledge base as a **zoonotic, exposure-dependent larva-migrans syndrome** with organ-specific phenotypes, strong clinical evidence for eosinophilic neural injury, and an important early-treatment window supported by animal experiments and human observations. It should **not** be furnished with invented human causal-gene, variant, ontology, incidence, or treatment-response annotations. (graeffteixeira2016updateonbaylisascariasis pages 2-3, sircar2016raccoonroundworminfection pages 1-2, graeffteixeira2016updateonbaylisascariasis pages 19-20, vaughan2025baylisascariasis(raccoonroundworm pages 1-2)

References

1. (graeffteixeira2016updateonbaylisascariasis pages 1-2): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

2. (graeffteixeira2016updateonbaylisascariasis pages 2-3): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

3. (sircar2016raccoonroundworminfection pages 1-2): Anita D. Sircar, Francisca Abanyie, Dean Blumberg, Peter Chin-Hong, Katrina S. Coulter, Dennis Cunningham, W. Charles Huskins, Charles Langelier, Michael Reid, Brian J. Scott, Debbie-Ann Shirley, Jennifer M. Babik, Aleksandra Belova, Sarah G. H. Sapp, Isabel McAuliffe, Hilda N. Rivera, Michael J. Yabsley, and Susan P. Montgomery. Raccoon roundworm infection associated with central nervous system disease and ocular disease — six states, 2013–2015. MMWR. Morbidity and Mortality Weekly Report, 65:930-933, Sep 2016. URL: https://doi.org/10.15585/mmwr.mm6535a2, doi:10.15585/mmwr.mm6535a2. This article has 42 citations.

4. (vaughan2025baylisascariasis(raccoonroundworm pages 1-2): AM Vaughan. Baylisascariasis (raccoon roundworm infection) in two unrelated children—los angeles county, california, 2024. Unknown journal, 2025.

5. (vaughan2025baylisascariasis(raccoonroundworm pages 2-4): AM Vaughan. Baylisascariasis (raccoon roundworm infection) in two unrelated children—los angeles county, california, 2024. Unknown journal, 2025.

6. (vaughan2025baylisascariasis(raccoonroundworm pages 4-5): AM Vaughan. Baylisascariasis (raccoon roundworm infection) in two unrelated children—los angeles county, california, 2024. Unknown journal, 2025.

7. (rascoe2013interlaboratoryoptimizationand pages 1-2): Lisa N. Rascoe, Cynthia Santamaria, Sukwan Handali, Sriveny Dangoudoubiyam, Kevin R. Kazacos, Patricia P. Wilkins, and Momar Ndao. Interlaboratory optimization and evaluation of a serological assay for diagnosis of human baylisascariasis. Clinical and Vaccine Immunology, 20:1758-1763, Nov 2013. URL: https://doi.org/10.1128/cvi.00387-13, doi:10.1128/cvi.00387-13. This article has 35 citations and is from a peer-reviewed journal.

8. (graeffteixeira2016updateonbaylisascariasis pages 20-21): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

9. (brosius2022clinicalreasoninga pages 1-3): Stephanie N. Brosius, William Otto, Amy Waldman, Michael Russo, and Jennifer McGuire. Clinical reasoning: a 12-month-old male child with staring episodes, ataxia, and right-sided weakness. Neurology, 99:805-810, Nov 2022. URL: https://doi.org/10.1212/wnl.0000000000201233, doi:10.1212/wnl.0000000000201233. This article has 2 citations and is from a highest quality peer-reviewed journal.

10. (graeffteixeira2016updateonbaylisascariasis pages 9-10): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

11. (brosius2022clinicalreasoninga pages 3-5): Stephanie N. Brosius, William Otto, Amy Waldman, Michael Russo, and Jennifer McGuire. Clinical reasoning: a 12-month-old male child with staring episodes, ataxia, and right-sided weakness. Neurology, 99:805-810, Nov 2022. URL: https://doi.org/10.1212/wnl.0000000000201233, doi:10.1212/wnl.0000000000201233. This article has 2 citations and is from a highest quality peer-reviewed journal.

12. (sircar2016raccoonroundworminfection pages 2-3): Anita D. Sircar, Francisca Abanyie, Dean Blumberg, Peter Chin-Hong, Katrina S. Coulter, Dennis Cunningham, W. Charles Huskins, Charles Langelier, Michael Reid, Brian J. Scott, Debbie-Ann Shirley, Jennifer M. Babik, Aleksandra Belova, Sarah G. H. Sapp, Isabel McAuliffe, Hilda N. Rivera, Michael J. Yabsley, and Susan P. Montgomery. Raccoon roundworm infection associated with central nervous system disease and ocular disease — six states, 2013–2015. MMWR. Morbidity and Mortality Weekly Report, 65:930-933, Sep 2016. URL: https://doi.org/10.15585/mmwr.mm6535a2, doi:10.15585/mmwr.mm6535a2. This article has 42 citations.

13. (rascoe2013interlaboratoryoptimizationand pages 2-4): Lisa N. Rascoe, Cynthia Santamaria, Sukwan Handali, Sriveny Dangoudoubiyam, Kevin R. Kazacos, Patricia P. Wilkins, and Momar Ndao. Interlaboratory optimization and evaluation of a serological assay for diagnosis of human baylisascariasis. Clinical and Vaccine Immunology, 20:1758-1763, Nov 2013. URL: https://doi.org/10.1128/cvi.00387-13, doi:10.1128/cvi.00387-13. This article has 35 citations and is from a peer-reviewed journal.

14. (huertabeltran2025zoonoticbaylisascarisprocyonis pages 1-3): Bryan L. Huerta-Beltrán, Huan Zhao, Stephen Mills, J. Berry, William Janous, Javian E. Ervin, K. Butler, Aamani Kalluru, Fritz Valerio, Blake Stefano, Trent Selby, Nicole M. Phillips, Steven J. Everman, G. Rosser, C. Hobbs, R. Bradbury, and Scoty M. Hearst. Zoonotic baylisascaris procyonis infection in raccoons, mississippi, usa, 2023–2024. Emerging Infectious Diseases, 31:2013-2016, Oct 2025. URL: https://doi.org/10.3201/eid3110.250658, doi:10.3201/eid3110.250658. This article has 2 citations and is from a domain leading peer-reviewed journal.

15. (jones2025distributionandprevalence pages 4-5): Håkon Jones, Pablo D. Jimenez Castro, Wade Burton, Caroline Sobotyk, Guilherme G. Verocai, Yoko Nagamori, Zephran Warren, Antoinette Marsh, Cassan Pulaski, Heather S.D. Walden, Ashley M. Mitchell, Brian H. Herrin, Jeba R.J. Jesudoss Chelladurai, and Michael J. Yabsley. Distribution and prevalence of baylisascaris in domestic dogs in the united states and canada, 2017–2023. One Health, 20:101095, Jun 2025. URL: https://doi.org/10.1016/j.onehlt.2025.101095, doi:10.1016/j.onehlt.2025.101095. This article has 8 citations and is from a peer-reviewed journal.

16. (jones2025distributionandprevalence pages 3-4): Håkon Jones, Pablo D. Jimenez Castro, Wade Burton, Caroline Sobotyk, Guilherme G. Verocai, Yoko Nagamori, Zephran Warren, Antoinette Marsh, Cassan Pulaski, Heather S.D. Walden, Ashley M. Mitchell, Brian H. Herrin, Jeba R.J. Jesudoss Chelladurai, and Michael J. Yabsley. Distribution and prevalence of baylisascaris in domestic dogs in the united states and canada, 2017–2023. One Health, 20:101095, Jun 2025. URL: https://doi.org/10.1016/j.onehlt.2025.101095, doi:10.1016/j.onehlt.2025.101095. This article has 8 citations and is from a peer-reviewed journal.

17. (graeffteixeira2016updateonbaylisascariasis pages 16-17): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

18. (vaughan2025baylisascariasis(raccoonroundworm media a2956a50): AM Vaughan. Baylisascariasis (raccoon roundworm infection) in two unrelated children—los angeles county, california, 2024. Unknown journal, 2025.

19. (pfetzing2024cerebralbaylisascariosisin pages 1-2): Sarah Pfetzing, Andreas Bernhard, Christian Bauer, and Florian Hansmann. Cerebral baylisascariosis in a rainbow lorikeet (trichoglossus moluccanus) in a german zoo. BMC Veterinary Research, Mar 2024. URL: https://doi.org/10.1186/s12917-024-03946-8, doi:10.1186/s12917-024-03946-8. This article has 3 citations and is from a peer-reviewed journal.

20. (graeffteixeira2016updateonbaylisascariasis pages 19-20): Carlos Graeff-Teixeira, Alessandra Loureiro Morassutti, and Kevin R. Kazacos. Update on baylisascariasis, a highly pathogenic zoonotic infection. Clinical Microbiology Reviews, 29:375-399, Apr 2016. URL: https://doi.org/10.1128/cmr.00044-15, doi:10.1128/cmr.00044-15. This article has 134 citations and is from a highest quality peer-reviewed journal.

21. (kawakami2018notesfromthe pages 1-2): Vance Kawakami, Amanda Casto, Niranjana Natarajan, Anna Snyder, Jonathan Mosser, Jesse Bonwitt, Matthew P. Kronman, and Meagan Kay. Notes from the field: baylisascaris procyonis encephalomyelitis in a toddler — king county, washington, 2017. Morbidity and Mortality Weekly Report, 67:79-80, Jan 2018. URL: https://doi.org/10.15585/mmwr.mm6702a6, doi:10.15585/mmwr.mm6702a6. This article has 4 citations.

22. (jones2025distributionandprevalence pages 1-2): Håkon Jones, Pablo D. Jimenez Castro, Wade Burton, Caroline Sobotyk, Guilherme G. Verocai, Yoko Nagamori, Zephran Warren, Antoinette Marsh, Cassan Pulaski, Heather S.D. Walden, Ashley M. Mitchell, Brian H. Herrin, Jeba R.J. Jesudoss Chelladurai, and Michael J. Yabsley. Distribution and prevalence of baylisascaris in domestic dogs in the united states and canada, 2017–2023. One Health, 20:101095, Jun 2025. URL: https://doi.org/10.1016/j.onehlt.2025.101095, doi:10.1016/j.onehlt.2025.101095. This article has 8 citations and is from a peer-reviewed journal.

23. (sapp2016baylisascarisprocyonisroundworm pages 1-2): S. Sapp, Lisa N. Rascoe, P. Wilkins, S. Handali, E. Gray, M. Eberhard, Dana M. Woodhall, S. Montgomery, Karen L. Bailey, E. Lankau, and M. Yabsley. Baylisascaris procyonis roundworm seroprevalence among wildlife rehabilitators, united states and canada, 2012–2015. Emerging Infectious Diseases, 22:2128-2131, Dec 2016. URL: https://doi.org/10.3201/eid2212.160467, doi:10.3201/eid2212.160467. This article has 36 citations and is from a domain leading peer-reviewed journal.

24. (weinstein2017seroprevalenceofbaylisascaris pages 1-2): S. B. Weinstein, Camille M. Lake, Holly M. Chastain, D. Fisk, S. Handali, Philip L. Kahn, S. Montgomery, P. Wilkins, A. Kuris, and K. Lafferty. Seroprevalence of baylisascaris procyonis infection among humans, santa barbara county, california, usa, 2014–2016. Emerging Infectious Diseases, 23:1397-1399, Aug 2017. URL: https://doi.org/10.3201/eid2308.170222, doi:10.3201/eid2308.170222. This article has 28 citations and is from a domain leading peer-reviewed journal.

25. (sapp2016baylisascarisprocyonisroundworm pages 2-3): S. Sapp, Lisa N. Rascoe, P. Wilkins, S. Handali, E. Gray, M. Eberhard, Dana M. Woodhall, S. Montgomery, Karen L. Bailey, E. Lankau, and M. Yabsley. Baylisascaris procyonis roundworm seroprevalence among wildlife rehabilitators, united states and canada, 2012–2015. Emerging Infectious Diseases, 22:2128-2131, Dec 2016. URL: https://doi.org/10.3201/eid2212.160467, doi:10.3201/eid2212.160467. This article has 36 citations and is from a domain leading peer-reviewed journal.

26. (weinstein2017theecologyand pages 90-95): SB Weinstein. The ecology and transmission of the raccoon roundworm, baylisascaris procyonis. Unknown journal, 2017.

27. (jones2025distributionandprevalence pages 2-3): Håkon Jones, Pablo D. Jimenez Castro, Wade Burton, Caroline Sobotyk, Guilherme G. Verocai, Yoko Nagamori, Zephran Warren, Antoinette Marsh, Cassan Pulaski, Heather S.D. Walden, Ashley M. Mitchell, Brian H. Herrin, Jeba R.J. Jesudoss Chelladurai, and Michael J. Yabsley. Distribution and prevalence of baylisascaris in domestic dogs in the united states and canada, 2017–2023. One Health, 20:101095, Jun 2025. URL: https://doi.org/10.1016/j.onehlt.2025.101095, doi:10.1016/j.onehlt.2025.101095. This article has 8 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Baylisascariasis-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000018 The requested fundus photographs from Figure 1, showing the subretinal nematode before (A) and after (B) laser ablation treatment i](Baylisascariasis-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 1 |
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
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000297` (1 mention) - the report calls it "baylisascariasis; identifier supplied in the question"; MONDO calls it **baylisascariasis**