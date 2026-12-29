---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:06:43.167904'
end_time: '2026-12-12T09:17:37.469399'
duration_seconds: 654.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Infantile-Onset Generalized Dyskinesia With Orofacial Involvement
  mondo_id: MONDO:0044637
  category: Mendelian
  causal_genes: PDE10A
  omim_id: OMIM:616921
  synonyms: IOLOD; dyskinesia, limb and orofacial, infantile-onset; infantile-onset
    orofacial-trunk-limbs dyskinesia
provider_config:
  trajectory_id: 28f0cc5d-ff0e-4374-b23e-fd837bfadab6
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 28f0cc5d-ff0e-4374-b23e-fd837bfadab6
trajectory_id: 28f0cc5d-ff0e-4374-b23e-fd837bfadab6
answer_status: successful
citation_count: 53
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 4
  off_topic: 1
  off_topic_references:
  - DOI:10.3390/cells14151174
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 10
  verified: 9
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 9
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Infantile-Onset_Generalized_Dyskinesia_With_Orofacial_Involvement-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Infantile-Onset_Generalized_Dyskinesia_With_Orofacial_Involvement-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000037 Figure 1 from the document includes panel
    A (pedigrees of Family 1 and Family 2) and panel C (PET images and scatter plot).
    Panel C'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Infantile-Onset Generalized Dyskinesia With Orofacial Involvement
- **MONDO ID:** MONDO:0044637 (if available)
- **Causal gene(s):** PDE10A
- **OMIM:** OMIM:616921
- **Synonyms:** IOLOD; dyskinesia, limb and orofacial, infantile-onset; infantile-onset orofacial-trunk-limbs dyskinesia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Infantile-Onset Generalized Dyskinesia With Orofacial Involvement** covering all of the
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

# Disease characteristics report: PDE10A-related infantile-onset dyskinesia

**Infantile-onset generalized dyskinesia with orofacial involvement is caused by biallelic germline variants in *PDE10A*, which encodes phosphodiesterase 10A.** It is a very rare Mendelian movement disorder characterized by early hypotonia and involuntary movements affecting the limbs, trunk, and face. The evidence defining this particular disease comes principally from eight affected people in two families, not a population registry. Importantly, heterozygous *PDE10A* variants can cause a **different**, usually later-onset disorder with characteristic striatal MRI abnormalities; those cases must not be counted as infantile-onset recessive disease. (OpenTargets Search: infantile-onset generalized dyskinesia with orofacial involvement-PDE10A, diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9)

**Scope and evidence standard.** Patient fractions below describe the *reported family series*, not population frequencies. Human observations, cultured-cell experiments, and mouse results are distinguished. The most directly relevant original study is Diggle and colleagues, published **7 April 2016** ([DOI](https://doi.org/10.1016/j.ajhg.2016.03.015); **PMID: 27058446**). The principal molecular follow-up is Tejeda and colleagues, published online **23 December 2019**, in the **7 January 2020** issue of *PNAS* ([DOI](https://doi.org/10.1073/pnas.1916398117)). More recent literature helps interpret these findings but often combines recessive and dominant *PDE10A* phenotypes. (diggle2016biallelicmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 1-1, spoto2024exploringthegenetic pages 7-8)

The following evidence summary preserves the distinction between individual-level findings and laboratory models.

| Evidence item | Observations and denominators | Evidence level / limitations | Primary source DOI / PMID |
|---|---|---|---|
| Original human cohort | **8 affected individuals from 2 consanguineous families:** 6 members of a UK family of Pakistani origin and 2 brothers from a northern Finnish family. Findings apply specifically to autosomal-recessive, biallelic *PDE10A* disease, MONDO:0044637 / OMIM 616921. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6) | Primary human genetic and clinical evidence; very small, family-ascertained cohort, precluding population-frequency estimates. | Diggle et al., *American Journal of Human Genetics*, published April 7, 2016. DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/) (OpenTargets Search: infantile-onset generalized dyskinesia with orofacial involvement-PDE10A, diggle2016biallelicmutationsin pages 1-2) |
| Pathogenic genotypes | UK family: **6/8** cases homozygous for NM_001130690.2:c.320A>G (p.Tyr107Cys). Finnish family: **2/8** cases homozygous for NM_001130690.2:c.346G>C (p.Ala116Pro). Both are exon 4 missense substitutions in the GAF-A domain; each segregated with disease and was absent from the population/reference datasets evaluated in 2016. (diggle2016biallelicmutationsin pages 4-6, tejeda2019chorearelatedmutationsin pages 1-1) | Primary segregation plus functional evidence. Historical database absence should not be treated as a current gnomAD frequency measurement or an ACMG/AMP classification without contemporary re-curation. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin pages 4-6) |
| Core infantile motor phenotype | UK family onset averaged **3 months**; affected individuals had axial hypotonia and generalized hyperkinetic movements involving limbs and trunk, with intermittent chorea/ballismus and facial-orolingual dyskinesia, drooling, and dysarthria. Both Finnish brothers developed severe axial hypotonia and dyskinesia of all four limbs, trunk, and face in early infancy. (galosi2022motorepilepticand pages 8-9, diggle2016biallelicmutationsin pages 4-6) | Direct clinical observation; feature-by-feature frequencies were not uniformly reported for every individual, so findings should not automatically be recorded as 8/8 unless explicitly stated. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin pages 4-6) |
| UK-family cognition and intrafamilial variability | The **6 UK cases** had preserved cognition and all graduated from high school. Hyperkinesis varied considerably within the family; the oldest affected individual was least severely affected. (diggle2016biallelicmutationsin pages 4-6) | Primary family-level observation supporting variable expressivity and possible age-related attenuation; not sufficient to establish a general natural-history trajectory. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin pages 4-6) |
| Finnish-family neurodevelopment and complications | Both Finnish brothers (**2/8 overall**) had mild cognitive delay, severe language delay—no expressive language until age 7—and persistent dysarthria. The more severely affected brother had focal epilepsy from age 3.5 years and required gastrostomy feeding; thus focal epilepsy and gastrostomy were each documented in **1/8** cohort members. A later review reports effective seizure control with carbamazepine. (galosi2022motorepilepticand pages 8-9, diggle2016biallelicmutationsin pages 4-6) | Human clinical evidence, but the carbamazepine detail is from a secondary synthesis. Gastrostomy indicates severe feeding impairment in one patient, not a universal feature. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). Clinical synthesis: Galosi et al., 2022, DOI: [10.3389/fneur.2022.886751](https://doi.org/10.3389/fneur.2022.886751). (galosi2022motorepilepticand pages 8-9, diggle2016biallelicmutationsin pages 4-6) |
| Conventional structural imaging | Conventional brain MRI was normal in all **5 explicitly tested patients**: 3 UK-family members and both Finnish brothers. (diggle2016biallelicmutationsin pages 4-6) | Primary imaging evidence. The denominator is 5 tested, not all 8 cases; normal MRI does not exclude molecular striatal dysfunction. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin pages 4-6) |
| PDE10A PET biomarker | In **1 p.Tyr107Cys patient**, [¹¹C]IMA107 PET showed an approximately **70% reduction of PDE10A signal across basal-ganglia regions** relative to **12 healthy controls**; accompanying structural MRI showed no striatal volume loss. (diggle2016biallelicmutationsin media ce864e36, diggle2016biallelicmutationsin pages 4-6) | Direct human molecular-imaging evidence, but single-patient PET; not a validated diagnostic threshold, prognostic biomarker, or routine clinical test. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin media ce864e36, diggle2016biallelicmutationsin pages 4-6) |
| GAF-A trafficking and proteostasis mechanism | Follow-up experiments found that p.Tyr107Cys and p.Ala116Pro impair PDE10A2 palmitoylation, prevent normal plasma-membrane trafficking, increase cytosolic localization, and increase ubiquitin–proteasome-mediated turnover, reducing membrane PDE10A activity. (tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 2-3, tejeda2019chorearelatedmutationsin pages 5-6, tejeda2019chorearelatedmutationsin pages 1-1) | Mechanistic evidence from transfected HEK293 and neuronal culture systems; demonstrates variant effects but is not direct measurement in patient striatal neurons. Autophagic clearance principally characterized dominant GAF-B aggregates and should not be conflated with the recessive GAF-A mechanism. | Tejeda et al., *PNAS*, first published December 23, 2019; issue date January 7, 2020. DOI: [10.1073/pnas.1916398117](https://doi.org/10.1073/pnas.1916398117). (tejeda2019chorearelatedmutationsin pages 5-6, tejeda2019chorearelatedmutationsin pages 1-1) |
| Homologous knock-in mouse | Homozygous *Pde10a* p.Tyr97Cys knock-in mice—the homolog of human p.Tyr107Cys—had reduced striatal PDE10A protein and activity, impaired cAMP hydrolysis, reduced locomotion/rearing and rotarod performance, and no drug-evoked pCREB rise after the PDE10A inhibitor MP-10; wild-type and heterozygous mice showed an approximately 400% pCREB increase. (diggle2016biallelicmutationsin pages 6-7, diggle2016biallelicmutationsin pages 4-6) | Strong in-vivo functional support, but the mouse phenotype was **hypokinetic**, unlike the human hyperkinetic phenotype. The blunted MP-10 response argues against directly inferring therapeutic benefit from PDE10A inhibition; no IOLOD clinical trial or precision therapy was demonstrated. | Diggle et al. 2016, DOI: [10.1016/j.ajhg.2016.03.015](https://doi.org/10.1016/j.ajhg.2016.03.015); PMID: [27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/). (diggle2016biallelicmutationsin pages 6-7, diggle2016biallelicmutationsin pages 4-6) |


*Table: Evidence table restricted to autosomal-recessive PDE10A-associated MONDO:0044637 / OMIM 616921, separating human clinical observations from cellular and mouse-model findings. Denominators and limitations prevent overgeneralization from the eight reported patients.*

## 1. Disease information and identifiers

The disease corresponds to **MONDO:0044637 (infantile-onset generalized dyskinesia with orofacial involvement)** and **OMIM 616921**. Names in use include **IOLOD**, *infantile-onset limb and orofacial dyskinesia*, *dyskinesia, limb and orofacial, infantile-onset*, and *infantile-onset orofacial–trunk–limbs dyskinesia*. The associated gene is **HGNC:8772 (PDE10A)**; Open Targets independently links the MONDO disease record to *PDE10A*. OMIM **616922**, discussed in some of the same papers, denotes the contrasting dominant *PDE10A*-associated striatal disorder, **not** this entry. No disease-specific Orphanet number, ICD-10/ICD-11 code, or MeSH descriptor was verified in the reviewed material; broad movement-disorder codes should not be presented as unique identifiers for IOLOD. The clinical evidence is a published, aggregated description of individually assessed relatives, rather than an EHR-derived population cohort. (OpenTargets Search: infantile-onset generalized dyskinesia with orofacial involvement-PDE10A, diggle2016biallelicmutationsin pages 1-2, galosi2022motorepilepticand pages 8-9, liu2023myocyteenhancerfactor pages 10-12)

## 2. Etiology, risks, protective factors, and gene–environment effects

**Established cause:** homozygosity for a damaging *PDE10A* GAF-A-domain missense variant. The six affected members of a consanguineous UK family of Pakistani origin carried **NM_001130690.2:c.320A>G, p.Tyr107Cys**; two affected brothers of first-cousin parents in northern Finland carried **c.346G>C, p.Ala116Pro**. The original investigators established segregation and showed reduced mutant protein abundance; a later experimental study identified defective localization and turnover. Consanguinity increases the opportunity for a child to inherit the same rare recessive allele from both parents; it is not itself a molecular lesion. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 2-3)

**Not established:** a susceptibility locus beyond these causal alleles, genetic protective allele, modifier gene, founder mutation, sex-specific risk, toxin, infection, nutritional or lifestyle risk/protection, or demonstrated gene–environment interaction. Variation in severity within the UK family is real, but its cause was not established. No reported trigger such as caffeine, exercise, or sleep loss should be imported from other dyskinesias into this diagnosis. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, spoto2024exploringthegenetic pages 8-9)

## 3. Phenotypes, onset, frequencies, and functional impact

The clinical denominator is **eight affected individuals**, comprising **six UK relatives and two Finnish brothers**. These are ascertainment-based descriptive counts, not estimates of penetrance or general-population phenotype prevalence. Suggested Human Phenotype Ontology (HPO) annotations below are **clinical mappings**, not claims that a formal disease–HPO association or precise casewise percentage has been curated. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, abela2018postsynapticmovementdisorders pages 6-8)

| Clinical feature and type | Observed pattern and clinical consequence | Suggested verified ontology term |
|---|---|---|
| Generalized hyperkinetic limb/trunk movement disorder; clinical sign | Present in the affected relatives described in both families, beginning in infancy. Intermittent chorea and ballismus were described particularly in the UK kindred. Severity varied markedly within that family; movements can interfere with posture and voluntary activity. A specific chorea/dyskinesia HPO identifier was **not verified**, so none is assigned. | — (diggle2016biallelicmutationsin pages 4-6) |
| Facial and orolingual dyskinesia; clinical sign | Described in the **six UK cases** and in the two Finnish brothers; accompanied by drooling and speech impairment. No formally measured swallowing or quality-of-life score is available. | **HP:0002307 (Drooling)** for the documented UK feature; no verified specific orolingual-dyskinesia identifier. (diggle2016biallelicmutationsin pages 4-6, abela2018postsynapticmovementdisorders pages 6-8, narayanan2018familialchoreoathetosisdue pages 1-3) |
| Axial hypotonia; clinical sign | Reported with early presentations in both families; **severe** in the Finnish brothers. The mean reported presenting age in the UK family was **3 months**. It can impair postural/motor development. | **HP:0001290 (Generalized hypotonia)** is a *broader* candidate mapping; retain “axial” in free text rather than implying that hypotonia was demonstrated in every muscle group. (diggle2016biallelicmutationsin pages 4-6, marom2024nationalrapidgenome pages 7-8) |
| Dysarthria and delayed expressive speech; clinical signs | The UK family had dysarthria; the Finnish brothers had no evident expressive language until **age 7 years** and persistent dysarthria. Speech and communication burden appears especially substantial in the latter family. A dysarthria-specific HPO code was not verified here. | **HP:0001263 (Global developmental delay)** only when global rather than isolated speech/motor delay is independently documented. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, cuppens2023sexdifferencecontributes pages 3-5) |
| Cognitive function; developmental finding | **Six UK relatives** had preserved cognition and graduated from high school; **two Finnish brothers** were described as having mild cognitive delay. Do **not** label every affected person intellectually disabled. | **HP:0001249 (Intellectual disability)** is a verified term but **should not be automatically applied** to “mild cognitive delay” without a confirmed intellectual-disability assessment. (diggle2016biallelicmutationsin pages 4-6, abela2018postsynapticmovementdisorders pages 6-8, lewis‐smith2022computationalanalysisof pages 6-7) |
| Focal epilepsy; complication/clinical sign | Documented in **one of eight** affected people, the more severely affected Finnish brother, beginning at **3.5 years**. This proportion is descriptive, not a disease-risk estimate. | **HP:0001250 (Seizure)**, a broader verified term. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, marom2024nationalrapidgenome pages 7-8) |
| Feeding impairment; functional complication | The same Finnish brother required a gastrostomy. The original account establishes tube feeding, but does not justify diagnosing dysphagia in *all* patients. | No disease-specific verified HP identifier assigned. (diggle2016biallelicmutationsin pages 4-6) |

No validated IOLOD-specific EQ-5D, SF-36, PROMIS, behavioral, psychiatric, or laboratory-phenotype frequencies were located. In the original report, the oldest UK relative was least affected, whereas the Finnish brothers had substantial persistent speech deficits; these observations do **not** establish a uniform improving or worsening course. (diggle2016biallelicmutationsin pages 4-6)

## 4. Genetic and molecular information

*PDE10A* (gene-level OMIM **610652**; **HGNC:8772 (PDE10A)**) encodes a phosphodiesterase capable of hydrolyzing cyclic AMP and cyclic GMP. The two disease-associated **germline, homozygous missense** substitutions occur in **exon 4**, within the regulatory **GAF-A** region, on transcript **NM_001130690.2**. In the 2016 study, neither substitution appeared in the dbSNP, 1000 Genomes, NHLBI Exome Sequencing Project, or locally screened exomes examined by the authors. That historical observation is **not a present-day gnomAD allele-frequency estimate**. Segregation, reduced protein in cells, human molecular imaging, and a homologous knock-in mouse support pathogenicity; a current variant-specific ClinVar/ClinGen ACMG/AMP classification was not independently verified and should not be invented. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6, liu2023myocyteenhancerfactor pages 10-12)

**Allelic distinction:** dominant heterozygous GAF-B variants—including p.Phe300Leu, p.Phe334Leu, and p.Phe334Cys—have been associated with childhood-onset chorea and bilateral striatal abnormalities on MRI. Their altered protein handling and phenotype should not be assigned to OMIM 616921. No causal chromosomal rearrangement, somatic lesion, repeat expansion, mitochondrial genotype, or established epigenetic signature was shown for IOLOD. Nor were disease-specific modifier genes demonstrated. (esposito2017apde10ade pages 87-92, galosi2022motorepilepticand pages 8-9, tejeda2019chorearelatedmutationsin pages 1-1, narayanan2018familialchoreoathetosisdue pages 1-3)

## 5. Environmental and lifestyle information

There is no evidence in these families that toxins, occupational exposures, radiation, diet, exercise, smoking, alcohol, or pathogens initiate IOLOD. Supportive avoidance of injury or attention to nutrition does not constitute evidence of prevention of this genetic disease. Likewise, infections, emotional stress, sleep effects, and medication-triggered episodes described in **other** pediatric movement disorders cannot be assumed to be IOLOD triggers. (diggle2016biallelicmutationsin pages 1-2, galosi2022motorepilepticand pages 8-9, spoto2024exploringthegenetic pages 8-9)

## 6. Mechanism and pathophysiology

**Ordered causal chain — recessive GAF-A variants only:** 

1. **Biallelic p.Tyr107Cys or p.Ala116Pro in *PDE10A* → leads to impaired handling of the major striatal PDE10A2 isoform.** This genotype and its cellular effect are experimentally supported. (diggle2016biallelicmutationsin pages 4-6, tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 1-1)
2. **Impaired PDE10A2 handling → leads to reduced palmitoylation and failure of normal plasma-membrane localization.** Demonstrated in transfected cell systems and rat primary striatal neuronal cultures; the identity of any specific palmitoyltransferase responsible remains **inferred**. (tejeda2019chorearelatedmutationsin pages 2-3, tejeda2019chorearelatedmutationsin pages 5-6, tejeda2019chorearelatedmutationsin pages 6-7, tejeda2019chorearelatedmutationsin pages 7-8)
3. **Mislocalized PDE10A2 → leads to increased cytosolic ubiquitin–proteasome turnover and reduced PDE10A protein availability.** Demonstrated in cellular systems; the marked fall in brain PDE10A signal was demonstrated separately in **one human patient**. The **autophagic degradation of aggregated dominant GAF-B mutants is a different mechanistic branch** and must not be substituted for this GAF-A mechanism. (tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 2-3, tejeda2019chorearelatedmutationsin pages 1-1, diggle2016biallelicmutationsin media ce864e36)
4. **Reduced striatal PDE10A → results in reduced capacity to hydrolyze cyclic nucleotides, especially experimentally tested cAMP.** Demonstrated in the homologous knock-in mouse; the predicted resulting change in the exact spatiotemporal cAMP pools of *patients’* neurons remains **inferred**. **GO:0004114 (3′,5′-cyclic-nucleotide phosphodiesterase activity)** describes the affected enzymatic function. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, galande2025rolesofcyclic pages 3-6)
5. **Disrupted cyclic-nucleotide signaling in striatal spiny projection neurons → is inferred to alter dopamine-receptor–coupled direct- and indirect-pathway circuit output → results in impaired movement control.** Both neuronal populations express PDE10A, but the exact pathway imbalance in these patients has not been directly resolved. The mouse shows reduced movement, whereas affected humans show **excess movement**; this is a key translational limitation, not evidence that the chain is fully proven. (galosi2022motorepilepticand pages 2-4, diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7)
6. **Altered basal-ganglia circuit output → is inferred to cause infantile limb, trunk, and orolingual dyskinesia;** co-occurring hypotonia, developmental/speech findings, and the one instance of epilepsy are observed clinically but lack individually demonstrated neuronal-to-symptom causal pathways. (diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7)

**Mechanistic detail and evidence types.** [Human imaging] One individual with p.Tyr107Cys had an approximately **70% reduction** in PDE10A PET signal throughout assessed basal-ganglia regions compared with healthy controls, without corresponding striatal-volume loss on structural MRI. The original Figure 1 juxtaposes the patient's PET image with controls and plots a comparison against **12** controls. PET binding is evidence of reduced target availability, not by itself proof of neuronal death. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin media ce864e36)

[In vitro] Mutant PDE10A2 was depleted at the plasma membrane, relatively enriched in the cytosol, and more susceptible to ubiquitin-mediated degradation; the two recessive substitutions reduced palmitoylation. Thus the implicated processes are protein trafficking/proteostasis and spatial regulation of the cyclic-nucleotide second-messenger pathway, **not** an established Wnt, MAPK, mTOR, or PI3K-AKT disease mechanism. Relevant verified compartment suggestions are **GO:0005886 (plasma membrane)** and **GO:0005737 (cytoplasm)**. (tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 2-3, tejeda2019chorearelatedmutationsin pages 5-6, tejeda2019chorearelatedmutationsin pages 6-7, tejeda2019chorearelatedmutationsin pages 1-1)

[Mouse] Homozygous *Pde10a* p.Tyr97Cys knock-in striatum showed reduced PDE10A activity. The selective experimental inhibitor MP-10 induced approximately **400% more phosphorylated CREB** in wild-type and heterozygous striatum than vehicle, but not a corresponding rise in homozygous knock-in striatum. This is a **pharmacodynamic laboratory result**, not clinical efficacy. No disease-specific metabolomic, lipidomic, immune, oxidative-stress, tissue-necrosis, patient transcriptomic/proteomic, single-cell, spatial-transcriptomic, multi-omic, or CRISPR-screen signature was established by these studies. The observed reduction in mutant protein is a targeted protein measurement, not a patient-wide proteomics profile. (diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7, tejeda2019chorearelatedmutationsin pages 1-2)

## 7. Anatomy: organ, tissue, cell, and compartment

The principal implicated organ is the **brain**, specifically bilateral **striatal/basal-ganglia circuitry**; the clinical manifestations involve face, tongue/oral musculature, trunk, and limbs as downstream motor effectors. The human PET comparison includes **caudate, putamen, and pallidal regions**. Directly relevant cell populations are striatal **medium spiny/projection neurons** in both dopamine-D1-associated direct and dopamine-D2-associated indirect pathways. Their involvement is supported by PDE10A enrichment and circuit biology, rather than by patient-neuron biopsy. The critical subcellular distinction is normally membrane-associated **PDE10A2** versus abnormally cytosolic mutant protein, described by **GO:0005886 (plasma membrane)** and **GO:0005737 (cytoplasm)**. No cell death, clinically consequential muscle pathology, or lateralized lesion was demonstrated in these recessive patients; structural MRI was normal in those examined. Precise CL and UBERON CURIEs were **not independently verified**, so anatomical and cell-type labels are given without guessed IDs. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7, tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 1-1, diggle2016biallelicmutationsin media ce864e36)

## 8. Temporal development and natural history

Onset was **infantile**, averaging **3 months in the UK family**; the two Finnish brothers also presented from early infancy. The published phenotype is persistent, rather than a demonstrated single, brief paroxysmal syndrome. Hyperkinesis varied among UK relatives and was least severe in the oldest, but the available observations cannot establish staged progression, spontaneous remission rates, or an age-specific treatment window. Delayed expressive speech persisted into childhood in the Finnish brothers, and one developed epilepsy at **3.5 years**. There is no validated natural-history curve, median disease duration, or established adult end stage for the disease as a whole. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, abela2018postsynapticmovementdisorders pages 6-8)

## 9. Inheritance, epidemiology, and populations

The documented phenotype is **autosomal recessive**: affected people inherited damaging *PDE10A* variants on both alleles in each of two consanguineous pedigrees. Under standard recessive Mendelian assumptions, two carriers of the *same disease-causing allele* have a **25% affected-child risk per pregnancy**; family-specific counseling must confirm both parents’ variants and segregation. Healthy carrier parents support recessivity, but available family data do not quantify penetrance for every conceivable biallelic genotype. Within-family expressivity varies. No anticipation, germline mosaicism, statistically established founder effect, or validated carrier frequency was demonstrated. (diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6, abela2018postsynapticmovementdisorders pages 6-8)

The UK family had Pakistani ancestry and the second family lived in northern Finland. **Two reported families do not establish ethnic predilection or a geographic distribution.** Prevalence per 100,000, annual incidence, population sex ratio, and sex-specific penetrance cannot be calculated from these selected cases. Both Finnish cases were male, but this is insufficient evidence of male predominance. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6)

## 10. Diagnostics and differential diagnosis

**Clinical recognition:** consider the recessive *PDE10A* phenotype in an infant with axial hypotonia plus generalized limb/trunk and facial/orolingual dyskinesia, particularly with affected siblings or consanguineous parents. A pediatric-neurology examination, movement phenomenology, developmental/speech evaluation, family history, and feeding/seizure assessment establish the phenotype; there is no verified disease-specific formal clinical-criteria score. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, abela2018postsynapticmovementdisorders pages 6-8)

**Molecular confirmation:** sequence *PDE10A* using a movement-disorder gene panel containing it or exome sequencing, review **both alleles**, and confirm inheritance/segregation in relatives. The original diagnoses used homozygosity analysis, whole-exome sequencing, and Sanger segregation confirmation. Genome sequencing is a reasonable broader diagnostic option when exome/panel testing is unrevealing, but a specific IOLOD genome-versus-exome yield has not been measured. Rare variants require phenotype and functional/segregation interpretation; an isolated variant of uncertain significance does not establish the diagnosis. (diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6, gamba2025decodingthealphabet pages 6-7)

**Ancillary tests:** structural brain MRI was normal in **five explicitly examined patients**—three UK relatives and both Finnish brothers—and must not be used to rule out recessive disease. One research **[¹¹C]IMA107 PET** study demonstrated loss of PDE10A; there is no validated PET cut-off or evidence that PET is required for routine diagnosis. EEG is appropriate when events suggest epilepsy; the review describes an abnormal EEG in the one affected Finnish brother with focal seizures. The original families’ array-based chromosomal studies and muscle biopsies did not reveal an alternative explanation; neither biopsy nor a blood/urine enzyme test is an established confirmatory assay. No validated liquid biopsy, RNA-seq, proteomic, metabolomic, methylation, or electrophysiological biomarker was identified for IOLOD. Chromosomal microarray, karyotype, FISH, mitochondrial-DNA testing, and repeat-expansion analysis are **not tests for the demonstrated PDE10A point mutations**; their use depends on a broader differential diagnosis. (diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, diggle2016biallelicmutationsin media ce864e36)

**Critical differential:** dominant *PDE10A*-associated disease commonly has later childhood onset and **bilateral striatal signal abnormalities**, whereas the imaged recessive cases lacked structural lesions. Other genetic causes of early chorea/dyskinesia include *ADCY5*, *PDE2A*, and *NKX2-1*; overlapping symptoms are insufficient for a gene assignment. The 2024 pediatric-chorea synthesis combines multiple genes and both *PDE10A* inheritance modes, so its imaging and treatment columns cannot be read as recessive-disease-specific estimates. (esposito2017apde10ade pages 87-92, galosi2022motorepilepticand pages 8-9, spoto2024exploringthegenetic pages 7-8, gamba2025decodingthealphabet pages 6-7)

## 11. Outcomes, prognosis, and quality of life

The reported UK relatives reached adulthood with preserved cognition and completed high school, demonstrating that disease does **not inevitably** cause profound intellectual disability. Conversely, the Finnish brothers had marked communication impairment, and one needed gastrostomy feeding and developed focal epilepsy. These observations support variable disability, not a reliable prognostic model or proof of progressively degenerative disease. Quantitative survival probabilities, mortality, life expectancy, standardized quality-of-life measures, rates of recovery, and independently validated prognostic biomarkers are **unavailable**. A lower mutant-protein signal in cell experiments was suggested as a possible explanation for greater severity in the Finnish family, but **two alleles in two families cannot establish a predictive genotype–severity relationship**. (diggle2016biallelicmutationsin pages 4-6, abela2018postsynapticmovementdisorders pages 6-8)

## 12. Treatment and real-world implementation

**Current practice is supportive and individualized, not disease-modifying.** Assess whether involuntary movements require symptomatic management; address posture and mobility with physical/occupational rehabilitation, evaluate speech and swallowing/feeding, and provide nutritional support when clinically needed. These are reasonable care measures given the reported disabilities, **not treatments with demonstrated IOLOD-specific response rates**. The clinical series documents **gastrostomy in one person**. A later review describes effective **carbamazepine for that individual's focal epilepsy**, not for the underlying dyskinesia. No medication for chorea has a documented reproducible IOLOD response rate or disease-specific adverse-event profile, and no variant-guided pharmacogenomic rule has been validated. No IOLOD-specific benefit from deep-brain stimulation, pallidotomy, or another surgical movement intervention was established; results for *ADCY5* or *GNAO1* must not be transferred to this disease. NCIT intervention identifiers were not independently verified and are therefore not assigned. (diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9, abela2018postsynapticmovementdisorders pages 6-8)

**Investigational distinction:** inhibitors of PDE10A have been examined for *other* conditions, but the homologous IOLOD mouse had little downstream pCREB response to experimental MP-10, making efficacy in a primary PDE10A-deficient human disorder uncertain. ClinicalTrials.gov **[NCT05297201](https://clinicaltrials.gov/study/NCT05297201)** enrolled **105 adults with Parkinson disease and levodopa-induced dyskinesia** to test the inhibitor CPL500036; it is **not** an IOLOD study, even though its title contains “dyskinesia.” No IOLOD-specific drug, gene replacement/editing, RNA, cell, or immune therapy trial was established in the searched evidence. Experimental chemicals such as MP-10 should not be entered as proven patient treatments. (diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7, NCT05297201 chunk 1, NCT05297201 chunk 2)

## 13. Prevention and counseling

No vaccine, exposure avoidance, diet, or prophylactic medicine is known to prevent a germline *PDE10A* disorder. **Primary reproductive prevention:** offer molecularly informed counseling and, where appropriate and available, carrier testing of relatives and prenatal or preimplantation testing **after the familial variants are confirmed**. The 25% recurrence calculation applies to two heterozygous carrier parents under an autosomal-recessive model; it is not a population-risk estimate. **Secondary prevention:** early recognition and familial molecular testing may avert diagnostic delay, but no newborn population-screening program or presymptomatic treatment benefit was demonstrated. **Tertiary prevention:** monitor nutrition, speech/feeding safety, mobility, and seizures to reduce avoidable complications. Public-health infection or environmental-control programs have no demonstrated disease-specific role. (diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6, galosi2022motorepilepticand pages 8-9)

## 14. Other species and naturally occurring disease

The proven natural clinical condition is described in humans. *PDE10A/Pde10a* biology is conserved sufficiently that a homologous variant was engineered in the mouse, but **an engineered mouse is not evidence of a spontaneously occurring veterinary disease**. The original authors noted conservation of the implicated residues through zebrafish; that is sequence evidence, **not** a demonstrated zebrafish syndrome. No verified natural animal cases, breed predisposition, veterinary prevalence, or zoonotic transmission were identified. NCBITaxon, breed, and ortholog-gene numeric identifiers are omitted because they were not independently verified in the retrieved evidence. (diggle2016biallelicmutationsin pages 2-3, diggle2016biallelicmutationsin pages 4-6)

## 15. Model organisms, strengths, and limits

The most direct **genetic model** is a homozygous *Pde10a* **p.Tyr97Cys knock-in mouse**, homologous to human p.Tyr107Cys. Compared with wild-type and heterozygous littermates, knock-in mice showed **less** open-field travel and rearing, poorer accelerating-rotarod performance, altered limb weight-bearing, lower striatal PDE10A protein/activity, and impaired cAMP breakdown. These effects were evaluated at juvenile, adult, and older mouse ages. The model robustly tests enzyme loss and movement circuitry but is **hypokinetic rather than human-like hyperkinetic**, and thus incompletely recapitulates clinical motor phenomenology. Heterozygous mice did not display the same demonstrated motor deficits. (diggle2016biallelicmutationsin pages 3-4, diggle2016biallelicmutationsin pages 4-6, diggle2016biallelicmutationsin pages 6-7)

**Cellular models** include human HEK293 cells transfected with the two human disease alleles, other neuronal-like cell lines, and primary rat striatal neuronal cultures used to investigate PDE10A2 localization. These enable testing of palmitoylation, membrane trafficking, cAMP signaling, and proteasomal turnover, but are not patient-derived striatal neurons. No verified IOLOD-specific patient iPSC/organoid model, naturally affected animal strain, zebrafish disease model, or corrective therapeutic rescue was identified. The original report is available through [PubMed PMID 27058446](https://pubmed.ncbi.nlm.nih.gov/27058446/) and its [supplement](https://doi.org/10.1016/j.ajhg.2016.03.015); a definitive model-repository stock identifier was not verified. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 3-4, diggle2016biallelicmutationsin pages 4-6, tejeda2019chorearelatedmutationsin pages 1-2, tejeda2019chorearelatedmutationsin pages 5-6, tejeda2019chorearelatedmutationsin pages 6-7)

### Primary-source statements suitable for evidence annotation

- **Human genetics and imaging — Diggle et al., 2016, PMID 27058446:** “Here, we report on germline PDE10A mutations in eight individuals from two families affected by a hyperkinetic movement disorder due to homozygous mutations c.320A>G (p.Tyr107Cys) and c.346G>C (p.Ala116Pro).” The same abstract states that PET “confirmed that the p.Tyr107Cys variant also reduced striatal PDE10A levels in one of the affected individuals.” [Article](https://doi.org/10.1016/j.ajhg.2016.03.015). (diggle2016biallelicmutationsin pages 1-2)
- **Model evidence — Diggle et al., 2016, PMID 27058446:** “A knock-in mouse model carrying the homologous p.Tyr97Cys variant had decreased striatal PDE10A and also displayed motor abnormalities.” [Article](https://doi.org/10.1016/j.ajhg.2016.03.015). The full text clarifies that these mouse motor abnormalities were **hypokinetic**. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 6-7)
- **Cellular mechanism — Tejeda et al., online 2019/issue 2020:** “Recessive mutations in the GAF-A domain have been shown to impair PDE10A function due to the loss of striatal PDE10A protein levels, but here we show that this paucity is caused by irregular intracellular trafficking and increased PDE10A degradation in the cytosolic compartment.” [Article](https://doi.org/10.1073/pnas.1916398117). This quotation concerns the recessive mechanism; that paper separately analyzes dominant GAF-B aggregation. (tejeda2019chorearelatedmutationsin pages 1-1)

**Bottom line for the knowledge base:** prioritize the **biallelic GAF-A variants, infantile phenotype, intact structural MRI in examined patients, and experimentally reduced striatal PDE10A**. Mark population rates, disease-specific clinical drug efficacy, formal prognosis, most environmental/omics fields, and unverified ontology mappings as **unknown**, rather than filling them from broader *PDE10A* or pediatric-dyskinesia literature. (diggle2016biallelicmutationsin pages 1-2, diggle2016biallelicmutationsin pages 4-6, tejeda2019chorearelatedmutationsin pages 1-2, galosi2022motorepilepticand pages 8-9, diggle2016biallelicmutationsin media ce864e36)

References

1. (OpenTargets Search: infantile-onset generalized dyskinesia with orofacial involvement-PDE10A): Open Targets Query (infantile-onset generalized dyskinesia with orofacial involvement-PDE10A, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (diggle2016biallelicmutationsin pages 1-2): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

3. (diggle2016biallelicmutationsin pages 4-6): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

4. (galosi2022motorepilepticand pages 8-9): Serena Galosi, Luca Pollini, Maria Novelli, Katerina Bernardi, Martina Di Rocco, Simone Martinelli, and Vincenzo Leuzzi. Motor, epileptic, and developmental phenotypes in genetic disorders affecting g protein coupled receptors-camp signaling. Frontiers in Neurology, Aug 2022. URL: https://doi.org/10.3389/fneur.2022.886751, doi:10.3389/fneur.2022.886751. This article has 38 citations and is from a peer-reviewed journal.

5. (tejeda2019chorearelatedmutationsin pages 1-1): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

6. (spoto2024exploringthegenetic pages 7-8): Giulia Spoto, Graziana Ceraolo, Ambra Butera, Gabriella Di Rosa, and Antonio Gennaro Nicotera. Exploring the genetic landscape of chorea in infancy and early childhood: implications for diagnosis and treatment. Jun 2024. URL: https://doi.org/10.3390/cimb46060337, doi:10.3390/cimb46060337. This article has 7 citations.

7. (diggle2016biallelicmutationsin media ce864e36): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

8. (tejeda2019chorearelatedmutationsin pages 1-2): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

9. (tejeda2019chorearelatedmutationsin pages 2-3): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

10. (tejeda2019chorearelatedmutationsin pages 5-6): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

11. (diggle2016biallelicmutationsin pages 6-7): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

12. (liu2023myocyteenhancerfactor pages 10-12): Ben-rong Liu, Wen-chao Ou, Lei Fang, Chao-wei Tian, and Yujuan Xiong. Myocyte enhancer factor 2a plays a central role in the regulatory networks of cellular physiopathology. Aging and Disease, 14:331-349, Apr 2023. URL: https://doi.org/10.14336/ad.2022.0825, doi:10.14336/ad.2022.0825. This article has 35 citations and is from a peer-reviewed journal.

13. (spoto2024exploringthegenetic pages 8-9): Giulia Spoto, Graziana Ceraolo, Ambra Butera, Gabriella Di Rosa, and Antonio Gennaro Nicotera. Exploring the genetic landscape of chorea in infancy and early childhood: implications for diagnosis and treatment. Jun 2024. URL: https://doi.org/10.3390/cimb46060337, doi:10.3390/cimb46060337. This article has 7 citations.

14. (abela2018postsynapticmovementdisorders pages 6-8): Lucia Abela and Manju A. Kurian. Postsynaptic movement disorders: clinical phenotypes, genotypes, and disease mechanisms. Journal of Inherited Metabolic Disease, 41:1077-1091, Jun 2018. URL: https://doi.org/10.1007/s10545-018-0205-0, doi:10.1007/s10545-018-0205-0. This article has 36 citations and is from a peer-reviewed journal.

15. (narayanan2018familialchoreoathetosisdue pages 1-3): Dhanya L. Narayanan, Dipti Deshpande, Aneek Das Bhowmik, Dandu R. Varma, and Ashwin Dalal. Familial choreoathetosis due to novel heterozygous mutation in pde10a. American Journal of Medical Genetics Part A, 176:146-150, Jan 2018. URL: https://doi.org/10.1002/ajmg.a.38507, doi:10.1002/ajmg.a.38507. This article has 15 citations.

16. (marom2024nationalrapidgenome pages 7-8): Daphna Marom, Adi Mory, Sivan Reytan-Miron, Yam Amir, Alina Kurolap, Julia Grinshpun Cohen, Yocheved Morhi, Tatiana Smolkin, Lior Cohen, Shmuel Zangen, Adel Shalata, Arieh Riskin, Amir Peleg, Karen Lavie-Nevo, Dror Mandel, Elana Chervinsky, Clari Felszer Fisch, Vered Fleisher Sheffer, Tzipora C. Falik-Zaccai, Jonathan Rips, Noa Ofek Shlomai, Smadar Eventov Friedman, Calanit Hershkovich Shporen, Sagie Josefsberg Ben-Yehoshua, Aryeh Simmonds, Racheli Goldfarb Yaacobi, Sofia Bauer-Rusek, Hussam Omari, Karin Weiss, Ori Hochwald, Arie Koifman, Omer Globus, Nurit Assia Batzir, Naveh Yaron, Reeval Segel, Iris Morag, Orit Reish, Aviva Eliyahu, Leah Leibovitch, Marina Eskin Schwartz, Ramy Abramsky, Amit Hochberg, Anat Oron, Ehud Banne, Igor Portnov, Nadra Nasser Samra, Amihood Singer, and Hagit Baris Feldman. National rapid genome sequencing in neonatal intensive care. JAMA Network Open, 7:e240146, Feb 2024. URL: https://doi.org/10.1001/jamanetworkopen.2024.0146, doi:10.1001/jamanetworkopen.2024.0146. This article has 47 citations and is from a peer-reviewed journal.

17. (cuppens2023sexdifferencecontributes pages 3-5): Tania Cuppens, Julie Shatto, Loïc Mangnier, Ajay A. Kumar, Andy Cheuk-Him Ng, Manpreet Kaur, Truong An Bui, Mickael Leclercq, Arnaud Droit, Ian Dunham, and Francois V. Bolduc. Sex difference contributes to phenotypic diversity in individuals with neurodevelopmental disorders. Frontiers in Pediatrics, Aug 2023. URL: https://doi.org/10.3389/fped.2023.1172154, doi:10.3389/fped.2023.1172154. This article has 5 citations.

18. (lewis‐smith2022computationalanalysisof pages 6-7): David Lewis‐Smith, Shridhar Parthasarathy, Julie Xian, Michael C. Kaufman, Shiva Ganesan, Peter D. Galer, Rhys H. Thomas, and Ingo Helbig. Computational analysis of neurodevelopmental phenotypes: harmonization empowers clinical discovery. May 2022. URL: https://doi.org/10.1002/humu.24389, doi:10.1002/humu.24389. This article has 34 citations and is from a domain leading peer-reviewed journal.

19. (diggle2016biallelicmutationsin pages 2-3): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

20. (esposito2017apde10ade pages 87-92): S. Esposito, M. Carecchio, D. Tonduti, V. Saletti, Celeste Panteghini, L. Chiapparini, G. Zorzi, C. Pantaleoni, B. Garavaglia, D. Krainc, S. Lubbe, N. Nardocci, and N. Mencacci. A pde10a de novo mutation causes childhood‐onset chorea with diurnal fluctuations. Movement Disorders, Nov 2017. URL: https://doi.org/10.1002/mds.27175, doi:10.1002/mds.27175. This article has 19 citations and is from a highest quality peer-reviewed journal.

21. (tejeda2019chorearelatedmutationsin pages 6-7): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

22. (tejeda2019chorearelatedmutationsin pages 7-8): Gonzalo S. Tejeda, Ellanor L. Whiteley, Tarek Z. Deeb, Roland W. Bürli, Stephen J. Moss, Eamonn Sheridan, Nicholas J. Brandon, and George S. Baillie. Chorea-related mutations in pde10a result in aberrant compartmentalization and functionality of the enzyme. Proceedings of the National Academy of Sciences of the United States of America, 117:677-688, Dec 2019. URL: https://doi.org/10.1073/pnas.1916398117, doi:10.1073/pnas.1916398117. This article has 19 citations and is from a highest quality peer-reviewed journal.

23. (galande2025rolesofcyclic pages 3-6): Kranti K. Galande and Rick H. Cote. Roles of cyclic nucleotide phosphodiesterases in signal transduction pathways in the nematode caenorhabditis elegans. Cells, 14:1174, Jul 2025. URL: https://doi.org/10.3390/cells14151174, doi:10.3390/cells14151174. This article has 6 citations.

24. (galosi2022motorepilepticand pages 2-4): Serena Galosi, Luca Pollini, Maria Novelli, Katerina Bernardi, Martina Di Rocco, Simone Martinelli, and Vincenzo Leuzzi. Motor, epileptic, and developmental phenotypes in genetic disorders affecting g protein coupled receptors-camp signaling. Frontiers in Neurology, Aug 2022. URL: https://doi.org/10.3389/fneur.2022.886751, doi:10.3389/fneur.2022.886751. This article has 38 citations and is from a peer-reviewed journal.

25. (gamba2025decodingthealphabet pages 6-7): Claudia Del Gamba and Giulietta Maria Riboldi. Decoding the alphabet soup: a practical guide to genetic testing in hyperkinetic movement disorders. Tremor and Other Hyperkinetic Movements, 15:28, Jun 2025. URL: https://doi.org/10.5334/tohm.971, doi:10.5334/tohm.971. This article has 1 citations and is from a peer-reviewed journal.

26. (NCT05297201 chunk 1):  Efficacy, Safety and Pharmacokinetic Study of CPL500036 in Patients With Levodopa Induced Dyskinesia. Celon Pharma SA. 2021. ClinicalTrials.gov Identifier: NCT05297201

27. (NCT05297201 chunk 2):  Efficacy, Safety and Pharmacokinetic Study of CPL500036 in Patients With Levodopa Induced Dyskinesia. Celon Pharma SA. 2021. ClinicalTrials.gov Identifier: NCT05297201

28. (diggle2016biallelicmutationsin pages 3-4): Christine P. Diggle, Stacey J. Sukoff Rizzo, Michael Popiolek, Reetta Hinttala, Jan-Philip Schülke, Manju A. Kurian, Ian M. Carr, Alexander F. Markham, David T. Bonthron, Christopher Watson, Saghira Malik Sharif, Veronica Reinhart, Larry C. James, Michelle A. Vanase-Frawley, Erik Charych, Melanie Allen, John Harms, Christopher J. Schmidt, Joanne Ng, Karen Pysden, Christine Strick, Päivi Vieira, Katariina Mankinen, Hannaleena Kokkonen, Matti Kallioinen, Raija Sormunen, Juha O. Rinne, Jarkko Johansson, Kati Alakurtti, Laura Huilaja, Tiina Hurskainen, Kaisa Tasanen, Eija Anttila, Tiago Reis Marques, Oliver Howes, Marius Politis, Somayyeh Fahiminiya, Khanh Q. Nguyen, Jacek Majewski, Johanna Uusimaa, Eamonn Sheridan, and Nicholas J. Brandon. Biallelic mutations in pde10a lead to loss of striatal pde10a and a hyperkinetic movement disorder with onset in infancy. American journal of human genetics, 98 4:735-43, Apr 2016. URL: https://doi.org/10.1016/j.ajhg.2016.03.015, doi:10.1016/j.ajhg.2016.03.015. This article has 96 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Infantile-Onset_Generalized_Dyskinesia_With_Orofacial_Involvement-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000037 Figure 1 from the document includes panel A (pedigrees of Family 1 and Family 2) and panel C (PET images and scatter plot). Panel C](Infantile-Onset_Generalized_Dyskinesia_With_Orofacial_Involvement-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 4 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.3390/cells14151174` (3 mentions) - Roles of Cyclic Nucleotide Phosphodiesterases in Signal Transduction Pathways in the Nematode Caenorhabditis elegans
  - shared terms: none

Weighed against this report's own most characteristic terms: `pde10a`, `demonstrated`, `disease`, `clinical`, `human`, `verified`, `variant`, `striatal`, `movement`, `affected`, `patient`, `dyskinesia`, `disorder`, `genetic`, `family`, `phenotype`, `disease-specific`, `mouse`, `recessive`, `protein`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 0 |

9 of 10 terms resolved to a current term; the rest could not be looked up either way.