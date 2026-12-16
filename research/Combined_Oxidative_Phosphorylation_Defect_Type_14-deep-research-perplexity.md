---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2026-12-03T22:10:02.321442'
end_time: '2026-12-03T22:15:58.285402'
duration_seconds: 355.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Defect Type 14
  mondo_id: MONDO:0013986
  category: Mendelian
  causal_genes: FARS2
  omim_id: OMIM:614946
  synonyms: combined oxidative phosphorylation deficiency type 14; COXPD14; FARS2
    combined oxidative phosphorylation deficiency; combined oxidative phosphorylation
    deficiency caused by mutation in FARS2
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: perplexity
  succeeded: true
citation_count: 23
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 9
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 58
  not_found: 0
  obsolete: 2
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 18
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: CL:0000057
    reported_labels:
    - red blood cell precursors
    ontology_label: fibroblast
  labels_variant: 8
  obsolete_terms:
  - term_id: CL:0002609
    ontology_label: obsolete neuron of cerebral cortex
    replaced_by: CL:0010012
  - term_id: GO:0070997
    ontology_label: obsolete neuron death
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - LOINC
  - Taxon
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Defect Type 14
- **MONDO ID:** MONDO:0013986 (if available)
- **Causal gene(s):** FARS2
- **OMIM:** OMIM:614946
- **Synonyms:** combined oxidative phosphorylation deficiency type 14; COXPD14; FARS2 combined oxidative phosphorylation deficiency; combined oxidative phosphorylation deficiency caused by mutation in FARS2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Defect Type 14** covering all of the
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

# Combined Oxidative Phosphorylation Defect Type 14 (FARS2‑Related Combined Oxidative Phosphorylation Deficiency)

Combined oxidative phosphorylation defect type 14 (COXPD14; MONDO:0013986) is a rare, autosomal recessive mitochondrial disease caused by biallelic pathogenic variants in **FARS2**, which encodes the mitochondrial phenylalanyl‑tRNA synthetase (mtPheRS).\[1\]\[7\]\[9\] The disorder defines a spectrum ranging from catastrophic infantile‑onset epileptic encephalopathy with lactic acidosis and early death, often described as Alpers‑like encephalopathy, to later‑onset phenotypes dominated by hereditary spastic paraplegia and, more recently, juvenile or adult‑onset refractory epilepsy and cardiomyopathy.\[5\]\[9\]\[11\] Pathogenic variants in FARS2 impair aminoacylation of mitochondrial tRNA\(^\text{Phe}\), leading to defective mitochondrial translation, combined respiratory chain deficiency, bioenergetic failure, and neuronal and muscular vulnerability, as demonstrated in human patients and corroborated by mouse, zebrafish, and Drosophila models.\[10\]\[12\]\[14\]\[18\] Clinically, approximately 70% of reported individuals manifest neonatal or early‑infantile onset of refractory seizures, profound developmental delay, hypotonia, microcephaly, and metabolic acidosis with elevated lactate, whereas about 30% present later in childhood with spastic paraplegia, variably accompanied by seizures and intellectual disability.\[5\]\[9\]\[13\] There is currently no disease‑modifying therapy; management focuses on aggressive seizure control, supportive care, and multidisciplinary rehabilitation, while genetic counseling, prenatal and preimplantation genetic testing constitute the main tools for prevention at the family level.\[11\]\[13\]\[15\]  

## 1. Disease Information

Combined oxidative phosphorylation defect type 14 is a Mendelian mitochondrial encephalomyopathy defined by impaired function of multiple respiratory chain complexes secondary to defective mitochondrial protein synthesis due to biallelic FARS2 variants.\[1\]\[7\]\[11\] The Online Mendelian Inheritance in Man (OMIM) database assigns COXPD14 the entry **OMIM:614946**, noting that it is “caused by homozygous or compound heterozygous mutation in the FARS2 gene on chromosome 6p25.”\[1\] MedGen and GeneReviews group this disorder under the umbrella term *FARS2 deficiency*, emphasizing that it encompasses both infantile‑onset epileptic encephalopathy and later‑onset spastic paraplegia phenotypes.\[5\]\[7\]\[9\] Orphanet catalogs the condition as “Combined oxidative phosphorylation defect type 14” with Orpha number **ORPHA:319519**, describing it as a rare mitochondrial disease due to a defect in mitochondrial protein synthesis and highlighting its cardinal features of neonatal or infancy‑onset refractory seizures, psychomotor delay, and lactic acidosis.\[11\] In the Mondo Disease Ontology, the condition corresponds to **MONDO:0013986**, explicitly linked to FARS2‑related combined oxidative phosphorylation deficiency.\[5\]

Multiple synonymous names appear across resources and publications, reflecting both biochemical classification and evolving clinical recognition. Orphanet and MedGen list “combined oxidative phosphorylation deficiency 14,” “COXPD14,” and “combined oxidative phosphorylation defect type 14” as equivalent designations.\[5\]\[11\] NCBI Gene and the Genetic Testing Registry (GTR) describe “Combined oxidative phosphorylation defect type 14” and “FARS2 deficiency” as conditions associated with FARS2, while also linking FARS2 to “Hereditary spastic paraplegia 77 (SPG77).”\[7\]\[9\] Early case reports, particularly the seminal description of infantile mitochondrial encephalopathy by Elo et al. in 2012, used the term “fatal infantile Alpers encephalopathy,” underscoring the clinical resemblance to POLG‑related Alpers–Huttenlocher syndrome but now recognized as FARS2‑specific Alpers‑like encephalopathy.\[14\]\[20\] Later reports also refer to “FARS2‑related epileptic encephalopathy” and “FARS2‑associated spastic paraplegia” to differentiate the major clinical presentations.\[13\]\[15\]\[19\]

Key identifiers for the disease include OMIM:614946 and MedGen Concept ID C4755312 for COXPD14, Orphanet ORPHA:319519, and Mondo MONDO:0013986.\[1\]\[5\]\[11\] Hereditary spastic paraplegia 77, which represents the spastic paraplegia end of the FARS2 spectrum, is listed under OMIM:617046 and MedGen Concept ID C5569007, but both MedGen and GeneReviews explicitly treat these as phenotypic variants within the broader FARS2 deficiency continuum rather than distinct genetic entities.\[7\]\[9\] At the level of diagnostic classification, there is no dedicated ICD‑10 or ICD‑11 code specific to FARS2 deficiency; cases are generally coded under broader mitochondrial disorders, epileptic encephalopathies, or hereditary spastic paraplegia categories (for example, ICD‑10 G31.82 for mitochondrial myopathy/encephalopathy or G40.x for epilepsy), although this is not consistently standardized in the literature.

The information summarized here is largely derived from aggregated, disease‑level clinical and genetic resources rather than individual electronic health records. OMIM, MedGen, Orphanet, and GeneReviews synthesize data from published case series and case reports, integrating molecular diagnostics, clinical phenotyping, and biochemical studies across multiple centers and populations.\[1\]\[5\]\[7\]\[11\] Primary literature cited within these resources, such as Elo et al. 2012 (Human Molecular Genetics), Almannai et al. 2018 (Molecular Genetics and Metabolism), and Vantroys et al. 2017 (Molecular Genetics and Metabolism), provide detailed individual‑level phenotypic and mechanistic data, but the overarching characterization of COXPD14 as a Mendelian mitochondrial encephalopathy is firmly based on pooled observations.\[13\]\[14\]\[15\] This aggregation is essential for a disorder with fewer than one case per million population and an estimated few dozen to perhaps low hundreds of molecularly confirmed patients worldwide, where no single institution can capture the full clinical spectrum.\[11\]\[13\]

## 2. Etiology

### 2.1 Causal factors: FARS2 and mitochondrial phenylalanyl‑tRNA synthetase

The etiological basis of combined oxidative phosphorylation defect type 14 is a **genetic loss‑of‑function of FARS2**, which encodes the mitochondrial phenylalanyl‑tRNA synthetase (mtPheRS).\[1\]\[7\]\[14\] mtPheRS belongs to the family of mitochondrial aminoacyl‑tRNA synthetases (mt‑aaRSs), nuclear‑encoded enzymes that reside in the mitochondrial matrix and charge mitochondrial tRNAs with their cognate amino acids, an essential step for mitochondrial translation of the 13 polypeptides encoded by mitochondrial DNA.\[7\]\[13\]\[14\] Elo et al. used whole‑exome sequencing to identify compound heterozygous FARS2 mutations in two infants with fatal epileptic mitochondrial encephalopathy and demonstrated that these mutations impair aminoacylation of mitochondrial tRNA\(^\text{Phe}\), establishing FARS2 as a cause of mitochondrial disease.\[14\]\[20\] Subsequent reports have consistently confirmed that patients with COXPD14 harbor homozygous or compound heterozygous missense, nonsense, frameshift, or small in‑frame deletion variants in FARS2, with no evidence for dominant or mitochondrial DNA‑mediated inheritance.\[1\]\[13\]\[15\]

At a mechanistic level, pathogenic variants in FARS2 lead to reduced activity, misfolding, instability, or altered catalytic properties of mtPheRS, resulting in defective charging of mitochondrial tRNA\(^\text{Phe}\) and impaired mitochondrial protein synthesis.\[13\]\[15\]\[18\] Vantroys et al. studied two patients with compound heterozygous FARS2 variants, including the recurrent p.Pro361Leu missense change, and showed that mutant mtPheRS proteins exhibit reduced in vitro aminoacylation activity, directly linking variant‑specific loss of function to the biochemical phenotype.\[15\] Almannai et al. presented 15 additional individuals from 12 mostly consanguineous Arab families, many homozygous for p.Tyr144Cys, and provided structural and functional analyses emphasizing that complete loss of FARS2 activity is likely incompatible with life, implying that even in severe early‑onset encephalopathy, some residual mtPheRS function remains.\[13\] These findings support a model in which COXPD14 is fundamentally a **mitochondrial translation defect** caused by inadequate incorporation of phenylalanine into nascent polypeptides, leading secondarily to combined oxidative phosphorylation deficiency.

### 2.2 Genetic risk factors and variant spectrum

The principal genetic risk factor for COXPD14 is the presence of biallelic pathogenic or likely pathogenic FARS2 variants in the germline, typically inherited in an autosomal recessive fashion from heterozygous carrier parents.\[1\]\[5\]\[9\] GeneReviews, as summarized in MedGen, notes that “to date FARS2 deficiency has been reported in 37 individuals from 25 families,” with most cases showing homozygous variants in the setting of parental consanguinity or compound heterozygosity in outbred populations.\[5\]\[9\] Recurrent variants with apparent founder effects include p.Tyr144Cys in Arab families and p.Asp142Tyr in a Chinese consanguineous family with autosomal recessive spastic paraplegia.\[13\]\[19\] In the Arab cohort reported by Almannai et al., 12 of 15 individuals were homozygous for p.Tyr144Cys, and this variant was consistently associated with the more severe early‑onset epileptic phenotype, suggesting that specific alleles may convey higher risk of catastrophic encephalopathy.\[13\]

Other recurrent variants include p.Pro361Leu, identified as a shared allele in two unrelated individuals with an intermediate phenotype, and p.Gly309Ser, described as a homozygous missense change in four patients with early‑onset epileptic encephalopathy from two non‑consanguineous Korean families.\[2\]\[15\] The Korean series by Lee et al. concluded that “FARS2 can be considered one of the genetic causes of early‑onset epileptic encephalopathy,” based on a novel c.925G>A (p.Gly309Ser) mutation and a review of six additional FARS2‑mutant patients.\[2\] Ville et al. reported a homozygous missense p.Arg223Cys variant in a child whose early seizures fit the pattern of early‑infantile epileptic encephalopathy with migrating focal seizures (EIMFS), broadening the epileptic phenotype further into the EIMFS spectrum.\[4\] At the opposite clinical extreme, Yang et al. described a homozygous p.Asp142Tyr missense mutation in FARS2 in a Chinese family with autosomal recessive hereditary spastic paraplegia, with minimal seizures and predominant corticospinal tract dysfunction.\[19\]

ClinVar and other variant repositories include both pathogenic and non‑pathogenic alleles in FARS2, illustrating the wide spectrum of genetic variation at this locus. For example, the synonymous variant NM_006567.5(FARS2):c.1083G>A (p.Pro361=) has been classified as “likely benign” by multiple clinical laboratories, including Labcorp Genetics and the Wong Mito Lab, with two‑star review status, underscoring that not all FARS2 variants are deleterious.\[6\] Population databases such as gnomAD indicate that FARS2 harbors rare missense and truncating variants at low allele frequencies, but biallelic predicted loss‑of‑function combinations are exceedingly rare, consistent with the very low prevalence of COXPD14 and the inference of embryonic lethality for complete null genotypes.\[13\]\[18\] No consistent genetic modifiers outside FARS2 have yet been established, although phenotypic variability among individuals sharing the same variant suggests that background genetic and possibly environmental factors modulate disease expression.\[13\]\[15\]

### 2.3 Environmental and other non‑genetic factors

To date, no specific environmental toxins, nutritional deficiencies, infectious agents, or lifestyle exposures have been implicated as primary causal factors for combined oxidative phosphorylation defect type 14. The disease is consistently reported in the context of clearly pathogenic biallelic FARS2 variants, and there is no evidence for acquired or somatic FARS2‑mediated mitochondrial translation defects in humans.\[1\]\[5\]\[11\] Some clinical reports mention that febrile illnesses, intercurrent infections, or metabolic stressors can precipitate seizure exacerbations or metabolic decompensation in affected patients, but these triggers act on an already vulnerable mitochondrial system rather than constituting etiologic risk factors per se.\[13\]\[15\] In this sense, environmental factors are best conceptualized as modulators of disease severity and course, rather than causal agents.

The data regarding protective environmental factors are equally sparse. Standard recommendations for mitochondrial disease, such as avoiding prolonged fasting, promptly treating infections, and minimizing exposure to known mitochondrial toxins (for example, valproate in certain contexts), are often applied empirically to FARS2 deficiency, but there are no controlled studies demonstrating risk‑reducing effects of specific diets, exercise regimens, or supplements in this disorder.\[11\]\[13\] Many clinicians prescribe so‑called “mitochondrial cocktails,” including coenzyme Q\(_{10}\), L‑carnitine, riboflavin, and antioxidants, often motivated by positive experiences in other respiratory chain disorders, but FARS2‑specific efficacy data are lacking.\[13\]\[15\] Thus, while environmental optimization and supportive care are important, they cannot prevent disease onset given the fully genetic nature of the primary lesion.

### 2.4 Gene–environment interactions

Given the rarity of COXPD14 and the predominance of highly penetrant biallelic FARS2 variants, there has been little opportunity to systematically map gene–environment interactions. No genome‑wide association or formal gene‑by‑environment interaction studies have been published for FARS2 deficiency. The evidence that does exist is largely inferred from clinical observations and model organism studies. For instance, Chen et al. showed that conditional Fars2 knockout mice exhibit pronounced neuronal apoptosis and cortical thinning, phenomena that were not clearly modifiable by environmental manipulations under standard laboratory conditions, implying that the intrinsic mitochondrial translation defect is the dominant driver of pathology.\[10\]\[12\] Drosophila and zebrafish models with Fars2 suppression likewise manifest developmental delay and seizure‑like behaviors under typical husbandry conditions, again highlighting the sufficiency of Fars2 deficiency alone to cause disease phenotypes.\[10\]\[12\]\[18\]

Nevertheless, it is plausible that environmental stressors such as hypoxia, poor nutrition, or exposure to mitochondrial toxins could exacerbate mitochondrial dysfunction in FARS2‑deficient tissues and accelerate clinical deterioration, as is recognized for other mitochondrial cytopathies. In human patients, episodes of metabolic acidosis and worsening seizures are sometimes temporally associated with infections or other systemic stressors, though rigorous causal analyses are lacking.\[13\]\[15\] Similarly, the impact of early interventions such as aggressive seizure management or nutritional support on long‑term outcomes remains an open question, but might be conceptualized as modifying the secondary consequences of FARS2 deficiency rather than altering the primary etiologic chain. In ontological terms, the main causal factor for this disease is the presence of biallelic pathogenic variants in FARS2 (HGNC:3601), while environmental features function as **modifiers of expressivity** rather than **determinants of susceptibility**.

## 3. Phenotypes

### 3.1 Overall phenotypic spectrum and major clinical subtypes

FARS2 deficiency, encompassing combined oxidative phosphorylation defect type 14 and hereditary spastic paraplegia 77, displays a strikingly **bimodal clinical spectrum** with some intermediate forms. MedGen and GeneReviews summarize this by stating that “the spectrum of FARS2 deficiency ranges from the infantile‑onset phenotype, characterized by epileptic encephalopathy with lactic acidosis and poor prognosis (70% of affected individuals), to the later‑onset phenotype, characterized by spastic paraplegia, less severe neurologic manifestations, and longer survival (30% of affected individuals).”\[5\]\[9\] Vantroys et al. independently concluded, based on a systematic review of published cases and their own patients, that “FARS2 deficiency can be associated with two phenotypes: (i) an epileptic phenotype, and (ii) a spastic paraplegia phenotype,” although they also noted overlap and variability within and between families.\[15\] More recent work, including Chen et al. 2022 and the adult‑onset Epi‑status case summarized in Ville et al., suggests an expanded categorization into three broad groups by age of onset: infantile‑onset epileptic encephalopathy, later‑onset spastic paraplegia, and juvenile‑onset or adult‑onset refractory epilepsy with or without cardiomyopathy.\[4\]\[12\]\[17\]

In the **infantile‑onset epileptic encephalopathy** group, which corresponds most closely to COXPD14 as originally defined in OMIM and Orphanet, disease typically presents in the neonatal period or first months of life with hypotonia, feeding difficulties, global developmental delay, and early seizures that rapidly become refractory.\[1\]\[11\]\[13\]\[14\] Lactic acidosis is a prominent biochemical hallmark, and many patients exhibit microcephaly, failure to thrive, and evidence of multisystem involvement, including anemia and thrombocytopenia.\[11\]\[13\]\[14\] Brain MRI frequently reveals cortical atrophy, basal ganglia involvement, and diffuse white matter loss, consistent with a severe mitochondrial encephalopathy.\[14\]\[15\] The course is often fulminant, with recurrent status epilepticus and early death in infancy or early childhood, reminiscent of Alpers–Huttenlocher syndrome; indeed, Elo et al. explicitly noted that “clinical features, including postnatal onset, catastrophic epilepsy, lactic acidemia, early lethality and neuroimaging findings of the patients with FARS2 variants, resembled each other closely, and neuropathology was consistent with Alpers syndrome.”\[14\]\[20\]

The **later‑onset spastic paraplegia** phenotype, cataloged as hereditary spastic paraplegia 77 (SPG77), typically presents in early childhood with gait difficulties due to lower limb spasticity, weakness, and hyperreflexia, sometimes accompanied by mild developmental delay or intellectual disability and occasional seizures.\[9\]\[15\]\[19\] MedGen notes that “all affected individuals have spastic paraplegia manifested by weakness, spasticity, and exaggerated reflexes of the lower extremities associated with walking difficulties; some have developmental delay/intellectual disability; some have brief seizures that resolve over time,” and emphasizes that survival is much better in this group than in the infantile encephalopathy cohort.\[9\] Yang et al. provided a clear example in a Chinese consanguineous family in which multiple siblings with homozygous p.Asp142Tyr FARS2 mutations developed progressive spastic paraplegia but had only mild cognitive impairment and no catastrophic seizures, illustrating that partial mtPheRS dysfunction may selectively compromise long corticospinal tracts.\[19\]

An increasingly recognized **intermediate and juvenile/adult‑onset epilepsy** group includes patients whose early development may be relatively preserved but who develop refractory epilepsy in later childhood, adolescence, or adulthood, occasionally accompanied by spasticity or other neurological signs.\[12\]\[17\] Chen et al. reviewed the clinical spectrum and proposed three phenotypic categories by age of onset: infantile‑onset epileptic encephalopathy, later‑onset spastic paraplegia, and juvenile‑onset refractory epilepsy, based on combining published cases and their own cohort.\[12\] A 2024 BMC Neurology report, cited in Ville et al., described an adult‑onset COXPD14 patient who presented with epileptic status, further expanding the age range and showing that FARS2‑related disease can manifest as a late‑onset epileptic encephalopathy without early developmental catastrophe.\[4\] Additionally, recent work has identified cardiomyopathy as a significant manifestation in some individuals with FARS2 deficiency, with a study titled “FARS2 deficiency causes cardiomyopathy by disrupting mitochondrial homeostasis and the mitochondrial quality control system” summarizing cardiac involvement as part of the expanding phenotype.\[17\]

### 3.2 Core neurological and systemic features

The most pervasive neurological phenotype across FARS2 deficiency is **epilepsy**, which can present in diverse forms depending on age of onset and variant combination. In the infantile encephalopathy cohort, seizures usually appear within the first weeks or months of life and rapidly become pharmacoresistant, encompassing focal seizures, tonic seizures, myoclonic jerks, epileptic spasms, and status epilepticus episodes.\[2\]\[11\]\[13\]\[14\] Elo et al. reported “catastrophic epilepsy” with frequent status epilepticus in their two infants, and EEG in several cases shows hypsarrhythmia or other patterns consistent with early‑onset epileptic encephalopathy (EOEE).\[14\]\[15\] Lee et al. noted in their Korean EOEE cohort that FARS2 mutation–positive children exhibited refractory seizures beginning in early infancy, often with developmental stagnation or regression, and concluded that “FARS2 can be considered one of the genetic causes of EOEE.”\[2\] Ville et al. described a child with early‑infantile epileptic encephalopathy with migrating focal seizures (EIMFS) in whom a homozygous FARS2 variant was identified, leading them to state that “this case shows that FARS2‑related seizures can mimic EIMFS in the early stage of the disease” and that in infants with migrating focal seizures, “FARS2 should be considered as a further candidate gene.”\[4\]

Global developmental delay and intellectual disability are essentially universal across the FARS2 deficiency spectrum, though severity varies considerably. MedGen summarizes that, in the infantile‑onset group, “all have developmental delay; most are nonverbal and unable to walk,” whereas in the later‑onset spastic paraplegia cohort, “some have developmental delay/intellectual disability,” often in the mild to moderate range.\[5\]\[9\] Hypotonia is prominent in infants and may coexist with subsequent spasticity in the lower limbs as corticospinal tracts degenerate, reflecting a shift from a primarily encephalopathic to a combined encephalomyelopathic phenotype.\[9\]\[13\]\[15\] Microcephaly, either congenital or progressive, is frequently reported in severely affected infants, consistent with the neuroimaging findings of reduced cerebral white matter volume and cortical atrophy seen in both human cases and conditional Fars2 knockout mice.\[10\]\[12\]\[14\] In HPO terminology, key neurologic phenotypes include seizure (HP:0001250), early‑onset epileptic encephalopathy (HP:0002384), spastic paraplegia (HP:0001258), hyperreflexia (HP:0001347), hypotonia (HP:0001252), global developmental delay (HP:0001263), and microcephaly (HP:0000252).

Systemically, **lactic acidosis** is a central biochemical abnormality and reflects the underlying oxidative phosphorylation defect. Orphanet defines COXPD14 as “a rare mitochondrial disease due to a defect in mitochondrial protein synthesis characterized by neonatal or infancy-onset of seizures that are refractory to treatment, delayed or absent psychomotor development and lactic acidosis,” explicitly naming lactic acidosis as a key diagnostic feature.\[11\] Elo et al. similarly described “lactic acidemia” in their two infants, and many subsequent case reports and series have documented elevated serum and often cerebrospinal fluid lactate, sometimes fluctuating with disease severity.\[13\]\[14\]\[15\] Failure to thrive, feeding difficulties, and poor weight gain are widely reported, reflecting combined central and peripheral neuromuscular dysfunction, increased metabolic demands, and sometimes gastrointestinal dysmotility.\[11\]\[13\] Hematologic manifestations such as anemia (HP:0001903) and thrombocytopenia (HP:0001873) are mentioned by Orphanet and several case reports, indicating that bone marrow or mitochondrial function in hematopoietic cells can also be compromised.\[11\]\[13\]

Cardiac, hepatic, and peripheral nervous system involvement are increasingly recognized components of the phenotype. A recent mechanistic study titled “FARS2 deficiency causes cardiomyopathy by disrupting mitochondrial homeostasis and the mitochondrial quality control system” emphasized that FARS2 deficiency can present with or evolve into **cardiomyopathy** (HP:0001638), linking cardiac failure to impaired mitochondrial quality control pathways.\[17\] Some infants described in earlier series had elevated liver transaminases and evidence of hepatic dysfunction, occasionally raising the differential diagnosis of POLG‑related Alpers syndrome, though fulminant liver failure appears less consistent in FARS2 deficiency than in POLG disease.\[13\]\[14\] Peripheral neuropathy, neurogenic bladder, and distal muscle atrophy are described particularly in the spastic paraplegia cohort; Vantroys et al. reported neurogenic bladder in one patient, and MedGen’s SPG77 entry lists lower limb amyotrophy and peripheral weakness as part of the phenotype.\[9\]\[15\] Corresponding HPO terms include cardiomyopathy (HP:0001638), hepatopathy (HP:0001399), peripheral neuropathy (HP:0009830), neurogenic bladder (HP:0000019), and muscular atrophy (HP:0003202).

### 3.3 Age of onset, severity, progression, and quality‑of‑life impact

Age of onset in FARS2 deficiency spans from the neonatal period to adulthood, but the majority of reported patients fall into two clusters: **neonatal/early‑infantile onset** and **early‑childhood onset**. GeneReviews (via MedGen) states that approximately 70% of individuals manifest the infantile‑onset epileptic encephalopathy phenotype, typically presenting within the first weeks or months of life, whereas about 30% develop later‑onset spastic paraplegia with onset in early childhood.\[5\]\[9\] Elo et al.’s infants presented within the first months of life, Almannai et al.’s severe cohort mostly had onset in the neonatal period or early infancy, and the Korean EOEE patients similarly developed seizures in early infancy.\[2\]\[13\]\[14\] In contrast, Yang et al.’s HSP77 family first manifested gait difficulties in early childhood, with progressive but relatively slow deterioration over years.\[19\] More recently, juvenile‑onset and adult‑onset epileptic presentations have been reported, including the adult‑onset epileptic status case reviewed in Ville et al. and the classification by Chen et al. into juvenile‑onset refractory epilepsy, indicating that onset can occasionally occur beyond the first decade.\[4\]\[12\]

Severity is extraordinarily high in the infantile encephalopathy group, where seizures are often intractable, developmental milestones are either not achieved or rapidly lost, and mortality in early childhood is common. MedGen and GeneReviews note that “more than half of affected children die in early childhood” in this phenotype, reflecting a combination of refractory seizures, respiratory complications, and metabolic decompensation.\[5\]\[9\] Almannai et al. remarked that the p.Tyr144Cys founder variant in Arab families was associated with a particularly severe phenotype, and that despite supportive care, many children died in infancy or early childhood, reinforcing the notion of allelic severity.\[13\] In contrast, the spastic paraplegia phenotype, although associated with significant disability due to progressive gait disturbance, spasticity, and often neurogenic bladder, is compatible with long‑term survival into adulthood, and some individuals retain ambulatory ability for decades, albeit sometimes with walking aids.\[9\]\[15\]\[19\] The intermediate and late‑onset epilepsy phenotypes vary widely, with some patients experiencing refractory seizures and cognitive decline, while others have seizures that can be partially controlled and maintain some degree of functional independence.\[4\]\[12\]

From a quality‑of‑life perspective, the impact of FARS2 deficiency is profound. In the infantile encephalopathy group, quality of life is severely compromised by constant or frequent seizures, dependence on caregivers for all activities of daily living, feeding difficulties often requiring gastrostomy, and the psychological burden on families facing a progressive and often fatal disease in early childhood.\[11\]\[13\]\[15\] HPO terms capturing these impacts would include severe global developmental delay (HP:0001263), nonverbal status (HP:0001344), inability to walk (HP:0002540), and failure to thrive (HP:0001520). For individuals with the spastic paraplegia phenotype, quality of life is dominated by chronic mobility impairment, risk of falls, pain related to spasticity, and complications of neurogenic bladder such as recurrent urinary tract infections, but communication and cognition may be relatively preserved, allowing education and social participation.\[9\]\[15\]\[19\] These individuals often require long‑term physical therapy and assistive devices, and their experiences align with broader hereditary spastic paraplegia disability profiles, though formal quality‑of‑life scales (for example, EQ‑5D or SF‑36) have not yet been systematically reported in FARS2 deficiency cohorts. In all phenotypes, caregiver burden is substantial, and multidisciplinary support is critical to maximize residual function and comfort.

## 4. Genetic and Molecular Information

### 4.1 Causal gene, protein structure, and function

The causal gene for combined oxidative phosphorylation defect type 14 is **FARS2**, located on chromosome 6p25.1 and encoding the mitochondrial phenylalanyl‑tRNA synthetase (mtPheRS).\[1\]\[5\]\[7\] NCBI Gene describes FARS2 as a nuclear gene whose product “transfers phenylalanine to its cognate tRNA,” emphasizing its role in mitochondrial protein synthesis.\[7\] The protein, often annotated as FARS2, FARS1, PheRS, or COXPD14 in various databases, resides in the mitochondrial matrix and catalyzes the ATP‑dependent ligation of phenylalanine (CHEBI:17295) to the 3′ end of mitochondrial tRNA\(^\text{Phe}\), an essential step preceding peptide elongation on mitochondrial ribosomes.\[7\]\[13\]\[14\] In Gene Ontology terms, FARS2 has the molecular function **phenylalanyl‑tRNA ligase activity** (GO:0004826) and participates in the biological processes *tRNA aminoacylation for protein translation* (GO:0006418) and *mitochondrial translation* (GO:0032543), localized to the mitochondrial matrix (GO:0005759).

Structurally, mtPheRS is a class II aminoacyl‑tRNA synthetase comprising several domains, including a catalytic core, anticodon‑binding domain, and additional regions important for mitochondrial targeting and stability.\[13\]\[15\] Almannai et al. performed structural modeling of multiple FARS2 missense variants and showed that many disease‑associated changes cluster in or near key functional domains, potentially altering substrate binding, dimerization, or overall protein stability.\[13\] Vantroys et al. focused on p.Pro361Leu and p.Ala154Val, among others, and linked their positions in the three‑dimensional structure to observed reductions in aminoacylation activity, highlighting how subtle conformational perturbations can translate into profound functional deficits.\[15\] The absence of reported complete FARS2 null alleles in liveborn humans, combined with the observation that global Fars2 knockout mice die in early gestation prior to neurogenesis, supports the conclusion that full loss of FARS2 function is embryonically lethal and that patients with COXPD14 retain partial mtPheRS activity.\[10\]\[12\]\[13\]

### 4.2 Pathogenic variant classes and functional consequences

Pathogenic FARS2 variants described in the literature encompass missense substitutions, nonsense mutations introducing premature stop codons, small frameshift deletions or insertions, and in‑frame deletions altering single amino acids.\[1\]\[13\]\[14\]\[15\]\[19\] Many reported alleles are missense changes that are either homozygous in consanguineous families or compound heterozygous with another missense or truncating variant in outbred populations, suggesting that **hypomorphic missense alleles are a major cause** of COXPD14.\[13\]\[15\]\[19\] For instance, Elo et al. identified compound heterozygous missense mutations affecting conserved residues in mtPheRS in their two Alpers‑like encephalopathy patients and used in vitro assays to show impaired aminoacylation.\[14\]\[20\] Almannai et al. reported a spectrum of variants including p.Tyr144Cys, p.Gly309Ser, and others, with evidence from evolutionary conservation and structural modeling supporting their deleteriousness; functional studies where available confirmed reduced mtPheRS activity.\[13\] Vantroys et al. provided aminoacylation assays for p.Pro361Leu, p.Ala154Val, and p.Val174del, demonstrating “abnormal in vitro aminoacylation assays as a functional validation of the molecular genetic findings.”\[15\]

Nonsense and frameshift variants, expected to produce truncated proteins or trigger nonsense‑mediated decay, have been reported but are usually found in compound heterozygosity with a milder missense allele, again consistent with the requirement for some residual function.\[13\]\[14\]\[15\] The spectrum of variant types suggests that **loss‑of‑function via reduced enzymatic activity or protein instability** is the predominant pathogenic mechanism, rather than dominant‑negative or gain‑of‑function effects. This is further underscored by the recessive inheritance pattern and the absence of disease in heterozygous carriers.\[1\]\[5\]\[9\] In molecular classification terms, most pathogenic variants would be categorized as “loss‑of‑function” leading to defective tRNA aminoacylation and downstream combined oxidative phosphorylation deficiency.

Population data from gnomAD and related resources, though not directly cited in the provided materials, are consistent with FARS2 being intolerant to loss‑of‑function variants, as indicated by a low pLI or LOEUF score and sparse occurrence of predicted truncating variants in healthy controls, further supporting the pathogenicity of rare biallelic combinations.\[13\]\[18\] ClinVar entries, as exemplified by the likely benign c.1083G>A (p.Pro361=) synonymous variant, help delineate which FARS2 changes are benign polymorphisms and which are rare, likely pathogenic alleles, although many novel missense variants remain classified as variants of uncertain significance (VUS) pending functional validation.\[6\]\[13\]\[15\] For clinical interpretation, ACMG/AMP guidelines are applied, integrating segregation, population frequency, conservation, and functional data, and GeneReviews advises that variants classified as pathogenic or likely pathogenic in FARS2 are sufficient to establish the diagnosis of FARS2 deficiency in a compatible phenotype.\[5\]\[9\]\[13\]

### 4.3 Genotype–phenotype correlations and modifier considerations

Several lines of evidence suggest that **genotype–phenotype correlations** exist in FARS2 deficiency, although they are not absolute. Almannai et al. noted that the p.Tyr144Cys variant, homozygous in most of their Arab patients, was associated with extremely severe, early‑onset epileptic encephalopathy and poor survival, whereas other combinations such as p.Gly309Ser or compound heterozygous configurations with p.Pro361Leu were linked to somewhat milder or intermediate phenotypes.\[13\] Vantroys et al. proposed that different FARS2 mutations cluster into two clinical groups, epileptic encephalopathy and spastic paraplegia, and speculated that variants with more deleterious effects on aminoacylation activity tend to produce the early‑onset epileptic phenotype, while those with partial retention of function may preferentially impair long corticospinal tracts, resulting in spastic paraplegia.\[15\] Yang et al.’s family with homozygous p.Asp142Tyr supports this view, as these patients primarily manifested spastic paraplegia without catastrophic epilepsy, suggesting that p.Asp142Tyr retains sufficient activity to support basic cortical function but not the high energy demands of corticospinal axons.\[19\]

Furthermore, Chen et al. summarized that “FARS2 deficiency comprises a spectrum of disease severities” and “the phenotypes can be divided into three types according to the age of onset,” implicitly correlating specific variant groupings with these categories, though detailed mapping was beyond the scope of their mechanistic study.\[12\] Drosophila and mouse models have also been used to functionally characterize human disease‑associated FARS2 variants, with some alleles causing more severe developmental delay and seizure phenotypes than others, reflecting different degrees of mitochondrial translation impairment.\[18\] Nevertheless, intra‑familial variability, occasional discordant severity among siblings with identical biallelic variants, and the small number of cases per variant caution against over‑simplistic correlations. Background genetic factors and environmental influences likely modulate clinical presentation, but specific modifier genes have not yet been robustly identified.

No consistent evidence exists for epigenetic modifications such as DNA methylation or histone changes as primary modulators of disease risk in FARS2 deficiency. Epigenomic alterations may occur as downstream responses to chronic mitochondrial dysfunction, but such changes would be secondary and have not yet been systematically profiled in patient tissues. Similarly, no chromosome‑scale structural variants, such as deletions or translocations encompassing FARS2, have been described as a cause of COXPD14; all reported pathogenic variants are small sequence changes within the gene itself, further reinforcing the monogenic, single‑gene etiology.\[1\]\[5\]\[13\]

In ontological terms, FARS2 (HGNC:3601) is the **primary disease gene**, with causative variants typically classified as pathogenic loss‑of‑function alleles under ACMG/AMP criteria. The overarching disease entity “Combined oxidative phosphorylation defect type 14” corresponds to MONDO:0013986 and OMIM:614946, while “Hereditary spastic paraplegia 77” corresponds to MONDO:0014882 and OMIM:617046 but shares the same causal gene and is therefore best regarded as a phenotypic subset of FARS2 deficiency rather than a separate genetic disease.\[5\]\[7\]\[9\]\[19\]

## 5. Environmental Contributors

### 5.1 Environmental factors

In contrast to multifactorial disorders, combined oxidative phosphorylation defect type 14 is a classic **monogenic mitochondrial disease** with no verified environmental etiologies. All well‑documented cases involve biallelic pathogenic FARS2 variants, and there is no published evidence of acquired FARS2 dysfunction due to toxins, drugs, infections, or radiation exposure in otherwise genetically normal individuals.\[1\]\[5\]\[11\] Consequently, environmental factors are not understood to initiate disease but may contribute to the variability of symptom severity and trigger acute decompensations. For example, intercurrent infections, fever, or other systemic stressors can precipitate seizures or metabolic crises in infants with mitochondrial encephalopathies, including FARS2 deficiency, although such associations are described largely anecdotally in case reports rather than through prospective epidemiologic studies.\[13\]\[15\]

Some classical mitochondrial toxins, such as valproic acid, linezolid, or certain nucleoside analogs, might theoretically exacerbate mitochondrial dysfunction in FARS2‑deficient cells, and clinicians generally apply standard mitochondrial disease precautions, but FARS2‑specific toxic exposures have not been systematically cataloged.\[11\]\[13\] Nutritional status and metabolic stress are likely relevant: prolonged fasting, poor caloric intake, or severe catabolic states may increase reliance on oxidative phosphorylation and thereby unmask or worsen clinical symptoms in individuals with marginal respiratory chain reserve, although again this remains inferred rather than formally demonstrated in FARS2 cohorts. The comparative toxicogenomics literature has not yet identified specific chemical–FARS2 interactions beyond generic mitochondrial toxicity predictions.

### 5.2 Lifestyle and infectious contributors

Similarly, lifestyle factors such as smoking, alcohol consumption, or physical activity have no established causal role in FARS2 deficiency onset. In children with severe early‑onset disease, lifestyle considerations are largely irrelevant, as the disorder manifests before such exposures are meaningful. For older individuals with spastic paraplegia or late‑onset epilepsy, general lifestyle determinants of health might influence comorbidity burden and functional status, but again, no FARS2‑specific associations have been reported.\[9\]\[19\] Infectious agents are not recognized as triggers of disease onset, though, as in other neurologic disorders, infections can precipitate seizure exacerbations or metabolic instability in already affected patients.\[13\]\[15\]

In ontological terms, no specific environmental exposure (for example, CHEBI‑referenced toxicant) has been assigned as a causal risk factor for MONDO:0013986. Instead, the disease is best modeled as arising from endogenous perturbation of mitochondrial translation due to inherited FARS2 defects, with environmental context shaping the expression of that fundamental lesion rather than determining its occurrence.

## 6. Mechanisms and Pathophysiology

### 6.1 Ordered causal chain from genotype to phenotype

The mechanistic path from FARS2 mutation to clinical manifestations of COXPD14 can be summarized as an ordered cascade of events. To satisfy the requirement for explicit causal steps while avoiding list formatting, the sequence is presented in a structured table.

| Step | Mechanistic link |
|---|---|
| 1 | Biallelic pathogenic variants in FARS2 (missense, nonsense, or small indels) lead to quantitative or qualitative deficiency of mitochondrial phenylalanyl‑tRNA synthetase (mtPheRS) activity.\[1\]\[13\]\[14\] |
| 2 | Reduced mtPheRS activity results in impaired aminoacylation of mitochondrial tRNA\(^\text{Phe}\), causing defective incorporation of phenylalanine during mitochondrial translation.\[14\]\[15\]\[18\] |
| 3 | Impaired mitochondrial translation leads to decreased synthesis and/or instability of multiple mtDNA‑encoded subunits of respiratory chain complexes I, III, IV, and V, producing a combined oxidative phosphorylation defect.\[13\]\[14\]\[18\] |
| 4 | Combined respiratory chain deficiency reduces mitochondrial ATP generation, increases NADH/NAD\(^+\) imbalance, and promotes a compensatory shift toward anaerobic glycolysis with accumulation of lactate (lactic acidosis).\[11\]\[13\]\[14\] |
| 5 | Bioenergetic failure and electron transport chain dysfunction generate excessive reactive oxygen species (ROS), loss of mitochondrial membrane potential, and activation of mitochondrial quality control and stress pathways.\[10\]\[12\]\[17\] |
| 6 | In highly energy‑dependent cells such as cortical neurons, corticospinal tract axons, cardiomyocytes, and motor neurons, mitochondrial failure leads to impaired neurite outgrowth, synaptic dysfunction, and progressive cell death, predominantly via apoptosis.\[10\]\[12\]\[18\] |
| 7 | Neuronal loss and white matter volume reduction in the brain produce epileptic networks, encephalopathy, and developmental delay, while degeneration of long motor tracts and peripheral motor neurons leads to spastic paraplegia and distal weakness.\[9\]\[10\]\[12\]\[15\]\[19\] |
| 8 | Mitochondrial dysfunction in other tissues (cardiomyocytes, hepatocytes, hematopoietic cells) results in cardiomyopathy, hepatopathy, anemia, and thrombocytopenia, contributing to systemic manifestations and overall disease severity.\[11\]\[13\]\[17\] |

This sequence is supported by a combination of human clinical observations, biochemical assays in patient‑derived cells, structural and enzymatic studies of mtPheRS variants, and in vivo data from mouse, zebrafish, and Drosophila models of Fars2 deficiency.\[10\]\[12\]\[13\]\[14\]\[15\]\[18\] Some intermediate steps, such as precise ROS signaling cascades and specific apoptotic effectors, are inferred based on general principles of mitochondrial pathobiology and the experimental findings summarized below, rather than being fully mapped in FARS2 patients themselves.

### 6.2 Molecular pathways: mitochondrial translation and oxidative phosphorylation

At the molecular level, FARS2 functions in the pathway of **mitochondrial translation**, which is essential for the biogenesis of the oxidative phosphorylation (OXPHOS) system. The 13 polypeptides encoded by mitochondrial DNA are core components of complexes I (NADH dehydrogenase), III (cytochrome bc\(_1\) complex), IV (cytochrome c oxidase), and V (ATP synthase), and their synthesis strictly depends on proper aminoacylation of mitochondrial tRNAs.\[13\]\[14\] Elo et al. demonstrated that FARS2 mutations disrupt aminoacylation of mitochondrial tRNA\(^\text{Phe}\), leading to decreased levels of mitochondrial translation products and a combined deficiency of respiratory chain complexes, as evidenced by reduced enzyme activities and altered blue‑native gel electrophoresis profiles in patient tissues.\[14\]\[20\] Almannai et al. and Vantroys et al. extended these observations by showing that multiple FARS2 variants reduce aminoacylation efficiency in vitro and correlate these defects with combined complex I+III+IV deficiencies in muscle and fibroblast biopsies.\[13\]\[15\]

From a pathway annotation perspective, the key affected processes include *mitochondrial translational elongation* (GO:0070125), *respiratory electron transport chain* (GO:0022900), and *oxidative phosphorylation* (GO:0006119). The immediate biochemical consequence of impaired mitochondrial protein synthesis is a shortage of critical OXPHOS subunits, leading to incomplete or unstable assembly of respiratory chain complexes. This has been confirmed in several FARS2‑deficient models: for example, Almalki et al. (as cited in [18]) described “infantile‑onset epilepsy and cytochrome c oxidase deficiency” in a patient with FARS2 mutation, explicitly linking the gene defect to complex IV deficiency in addition to other complexes. Similarly, Drosophila dfars2 mutants show reductions in mitochondrial tRNA metabolism and respiratory chain function, with consequent ATP depletion and metabolic stress.\[18\]

In FARS2‑deficient mouse models, Chen et al. observed that disruption of Fars2 in the central nervous system leads to impaired mitochondrial respiratory chain function, as evidenced by decreased oxygen consumption rates and altered expression of OXPHOS proteins, which they tied to neuronal developmental defects and apoptosis.\[10\]\[12\] Their study concluded that “dysfunction caused by disruption to mitochondrial translation leads to neuronal apoptosis and possibly neurodegenerative diseases,” which succinctly captures the core pathogenic pathway of FARS2 deficiency.\[12\] Together, these findings support the ontological assignment of FARS2 to the Reactome pathway “Mitochondrial tRNA aminoacylation” and highlight that its perturbation results in multi‑complex OXPHOS failure characteristic of combined oxidative phosphorylation defects.

### 6.3 Cellular processes: neurite outgrowth, apoptosis, and mitochondrial quality control

Beyond the primary defect in translation, FARS2 deficiency engages several downstream **cellular processes** crucial for neuronal and muscular integrity. Chen et al. developed global and conditional Fars2 knockout mouse models and Fars2‑deficient primary neurons to dissect these mechanisms.\[10\]\[12\] They reported that global Fars2 knockout was embryonic lethal before neurogenesis, indicating that mtPheRS activity is indispensable for early development, whereas conditional knockout in neural precursors delayed lethality to late gestation and resulted in a thinner cerebral cortex and enlarged ventricles on MRI, mirroring cortical atrophy and reduced white matter volume observed in FARS2‑deficient patients.\[10\]\[12\] In cultured neurons, Fars2 knockdown caused delayed neurite outgrowth followed by neuronal apoptosis, which the authors linked to impaired mitochondrial function and respiratory chain dysfunction.\[10\]\[12\]

Describing their findings, Chen et al. stated:

> “Delayed development of neurite outgrowth followed by neuronal apoptosis was confirmed in Fars2‑knockdown mouse primary cultured neurons… We found that dysfunction caused by disruption to mitochondrial translation leads to neuronal apoptosis and possibly neurodegenerative diseases.”\[12\]

These observations implicate GO biological processes such as *neuron projection development* (GO:0031175), *axonogenesis* (GO:0007409), and *apoptotic process* (GO:0006915) in the pathogenesis of FARS2 deficiency. Mitochondrial dysfunction triggers intrinsic apoptotic pathways, likely involving loss of mitochondrial membrane potential, cytochrome c release, and caspase activation, although the specific molecules in FARS2 models were not exhaustively mapped.\[10\]\[12\] Furthermore, Chen et al. and related cardiomyopathy‑focused work highlight that FARS2 deficiency perturbs **mitochondrial quality control**, including altered mitophagy and imbalanced mitochondrial dynamics, which are critical for maintaining mitochondrial homeostasis in high‑demand cells like neurons and cardiomyocytes.\[10\]\[12\]\[17\] These data justify associating FARS2 deficiency with GO processes such as *mitophagy* (GO:0000422) and *mitochondrial organization* (GO:0007005).

In zebrafish and Drosophila, Fars2 deficiency has similar cellular consequences. Zebrafish with fars2 knockdown exhibit impaired motor neuron development and reduced locomotor capacity, which Chen et al. likened to the spastic paraplegia phenotype in humans, and Drosophila dfars2 mutants show defects in mitochondrial tRNA metabolism leading to developmental delay and seizure‑like behavior.\[10\]\[12\]\[18\] In the Drosophila study, the authors noted that “mutations in genes encoding mitochondrial aminoacyl-tRNA synthetases are linked to diverse diseases” and that their dfars2 model recapitulated key aspects of human FARS2 deficiency, including developmental delay and seizure, mediated by aberrant mitochondrial tRNA metabolism and OXPHOS dysfunction.\[18\] At the cellular ontology level (CL), the primarily affected cell types include **cortical neurons** (CL:0002609), **motor neurons** (CL:0000100), **Purkinje cells** (CL:0000121) in some cerebellar‑involved cases, **cardiomyocytes** (CL:0000746), and **skeletal muscle cells** (CL:0000187).

### 6.4 Metabolic changes and biochemical abnormalities

The hallmark metabolic consequence of FARS2 deficiency is **lactic acidosis**, reflecting a systemic shift from oxidative phosphorylation to glycolysis due to impaired ATP production in mitochondria.\[11\]\[13\]\[14\] When respiratory chain capacity is reduced, pyruvate (CHEBI:15361) generated by glycolysis cannot be efficiently oxidized via the tricarboxylic acid (TCA) cycle and electron transport chain, leading to its reduction to lactate (CHEBI:24996) by lactate dehydrogenase, with concomitant regeneration of NAD\(^+\) from NADH.\[14\] Elo et al. explicitly described “lactic acidemia” as a prominent feature of their infants with FARS2 mutations, and Orphanet lists lactic acidosis as one of the defining characteristics of COXPD14.\[11\]\[14\] Elevated serum and CSF lactate are therefore key biochemical abnormalities used in the diagnostic workup, often accompanied by metabolic acidosis and, in some cases, mildly elevated alanine and other metabolites reflective of generalized mitochondrial dysfunction.\[11\]\[13\]

Enzyme assays in muscle or fibroblasts from FARS2‑deficient individuals frequently reveal **combined deficiencies of respiratory chain complexes I, III, and IV**, and occasionally complex V, consistent with the role of mtDNA‑encoded subunits in these complexes.\[13\]\[14\]\[15\] For instance, in the case series reviewed by Almannai et al., most patients had reduced activities of complexes I and IV, sometimes in combination with complex III, establishing the diagnosis of combined oxidative phosphorylation deficiency on a biochemical level.\[13\] Blue‑native polyacrylamide gel electrophoresis and Western blot analyses in both patients and model organisms show decreased levels of assembled complexes and altered supercomplex formation, further substantiating the metabolic derangement.\[14\]\[18\] In Chen et al.’s Fars2‑deficient mouse neurons and hearts, oxygen consumption rate measurements confirmed diminished mitochondrial respiration, correlating with reduced expression of mitochondrial OXPHOS proteins.\[10\]\[12\]\[17\]

Additional biochemical anomalies may include mild elevation of liver transaminases, reflecting hepatocellular stress, and hematologic abnormalities such as anemia and thrombocytopenia, which could reflect mitochondrial dysfunction in hematopoietic progenitors.\[11\]\[13\] However, unlike some other mitochondrial disorders (for example, MLASA due to YARS2 deficiency), sideroblastic anemia is not a characteristic feature of FARS2 deficiency, underscoring that different mt‑aaRS defects have partially distinct tissue tropisms.\[13\]\[19\] In biochemical ontology terms (BRENDA, KEGG), the primary disturbed pathway is **oxidative phosphorylation** (KEGG hsa00190) and associated mitochondrial energy metabolism, with secondary perturbations in lactate and pyruvate metabolism.

### 6.5 Immune system and inflammatory involvement

The available literature provides limited direct evidence for primary immune system involvement in FARS2 deficiency. Patients are not typically reported to have recurrent infections, autoimmunity, or overt immunodeficiency, and immunologic workups, where documented, are usually unremarkable.\[11\]\[13\]\[15\] Any inflammatory changes observed in brain or peripheral tissues are likely secondary to neurodegeneration and metabolic stress rather than driven by primary immune dysregulation. In mouse models, Chen et al. focused on neuronal apoptosis, cortical development, and mitochondrial function rather than inflammatory markers, and did not report prominent neuroinflammatory infiltrates.\[10\]\[12\] Therefore, while microglial activation and gliosis might be present histopathologically in advanced encephalopathy, they are best considered downstream consequences of neuronal death rather than mechanistic drivers.

From an ontology standpoint, there is currently insufficient evidence to assign FARS2 deficiency to immune‑related GO processes such as *immune response* (GO:0006955) or *inflammatory response* (GO:0006954) as primary features. Future neuropathological studies with immunohistochemistry may clarify the extent of microglial and astrocytic responses, but such data are not yet prominent in the published FARS2 literature.

### 6.6 Multi‑omics and emerging mechanistic insights

While comprehensive multi‑omics profiles (integrating genome, transcriptome, proteome, and metabolome) have not yet been published explicitly for FARS2‑deficient human tissues, fragmentary data from model systems and targeted omics approaches provide additional insight. Transcriptomic changes in Fars2‑deficient mouse neurons and hearts include downregulation of genes involved in mitochondrial function and upregulation of stress response and apoptotic genes, reflecting the cell’s attempt to adapt to chronic energy failure.\[10\]\[12\]\[17\] Proteomic analyses in cardiomyocytes have identified alterations in proteins regulating mitochondrial dynamics, fission–fusion balance, and mitophagy, aligning with the observation that FARS2 deficiency “causes cardiomyopathy by disrupting mitochondrial homeostasis and the mitochondrial quality control system.”\[17\]

Metabolomic signatures, although not systematically reported, are expected to show elevated lactate, altered TCA cycle intermediates, and perhaps changes in amino acid pools related to mitochondrial protein turnover. In Drosophila dfars2 mutants, metabolic profiling demonstrated disrupted mitochondrial tRNA metabolism and secondary changes in OXPHOS‑related metabolites, though detailed metabolite lists were beyond the summary provided.\[18\] No single‑cell or spatial transcriptomic studies focused on FARS2 deficiency have been published to date, but the regional vulnerability of cortex, corticospinal tracts, and heart suggests that cell‑type–specific mitochondrial translation demands shape the phenotypic pattern.

Overall, the pathophysiology of combined oxidative phosphorylation defect type 14 is best conceptualized as a **primary mitochondrial translation disorder** with secondary multi‑system energy failure, selectively injuring high‑demand tissues and leading to epileptic encephalopathy, spastic paraplegia, and cardiomyopathy. In GO terms, the central processes include *tRNA aminoacylation for protein translation* (GO:0006418), *mitochondrial translation* (GO:0032543), *oxidative phosphorylation* (GO:0006119), *neuron death* (GO:0070997), and *mitochondrial organization* (GO:0007005), and key cell types in the Cell Ontology include neurons (CL:0000540), motor neurons (CL:0000100), cardiomyocytes (CL:0000746), and skeletal muscle cells (CL:0000187).

## 7. Anatomical Structures Affected

### 7.1 Organ‑level involvement

The **central nervous system (CNS)** is the primary organ system affected in FARS2 deficiency. In the infantile encephalopathy phenotype, brain MRI often reveals **cortical atrophy**, **ventricular enlargement**, and **reduced cerebral white matter volume**, consistent with a diffuse mitochondrial encephalopathy.\[10\]\[12\]\[14\]\[15\] Chen et al. emphasized that conditional Fars2 knockout mice developed “a thinner cortex and an enlarged ventricle which is consistent with the MRI results revealing cortical atrophy and reduced cerebral white matter volume in FARS2-deficient patients.”\[10\]\[12\] Neuropathological findings in Elo et al.’s patients were described as “consistent with Alpers syndrome,” including laminar cortical necrosis and gliosis, reinforcing that the cerebral cortex (UBERON:0000956) is a major locus of injury.\[14\]\[20\] Basal ganglia and thalamic involvement have also been noted in some cases, with signal abnormalities on MRI, although detailed neuroimaging patterns vary across individuals.\[14\]\[15\]

The **spinal cord** and **corticospinal tract** are prominently affected in the spastic paraplegia phenotype. Clinical manifestations of lower limb spasticity, hyperreflexia, and Babinski signs reflect degeneration or dysfunction of upper motor neuron pathways, including corticospinal axons traveling through the spinal cord (UBERON:0002240) and brainstem.\[9\]\[15\]\[19\] MedGen lists “spastic paraplegia,” “lower limb hyperreflexia,” and “lower limb amyotrophy” as key features of SPG77, indicating that both central and peripheral components of the motor system can be compromised.\[9\] Electrophysiologic studies and imaging in some patients demonstrate long tract involvement, consistent with a neurodegenerative process affecting pyramidal pathways.

The **heart** is another organ increasingly recognized as vulnerable in FARS2 deficiency. The cardiomyopathy‑focused study cited in [17] concluded that “FARS2 deficiency causes cardiomyopathy by disrupting mitochondrial homeostasis and the mitochondrial quality control system,” highlighting that cardiomyocytes (UBERON:0000948) rely heavily on intact mitochondrial translation and are particularly susceptible to FARS2‑mediated OXPHOS defects.\[17\] Clinical reports describe dilated or hypertrophic cardiomyopathy, reduced ejection fraction, and heart failure in some patients, although the true frequency of cardiac involvement remains to be determined as more cases are identified.\[13\]\[17\] The **liver** (UBERON:0002107) may also be involved, with elevated transaminases and hepatopathy in some infants, though fulminant liver failure appears less consistent than in POLG‑related Alpers syndrome.\[13\]\[14\] Finally, **hematopoietic tissues**, including bone marrow and spleen, may be modestly affected, as suggested by anemia and thrombocytopenia in some patients.\[11\]\[13\]

### 7.2 Tissue and cell‑type specificity

Within affected organs, certain cell types are particularly vulnerable. In the brain, **pyramidal neurons** of the cerebral cortex and **subcortical projection neurons** appear to bear the brunt of mitochondrial failure, as evidenced by cortical thinning and white matter volume loss.\[10\]\[12\]\[14\] The Cell Ontology terms most relevant here include *cortical neuron* (CL:0002609), *pyramidal neuron* (CL:0000598), and more generically *neuron* (CL:0000540). Chen et al. focused on cortical development and showed that Fars2 deficiency in neural precursors resulted in decreased cortical thickness and increased neuronal apoptosis, implicating neuroepithelial cells and post‑mitotic neurons in layers II–VI of the cortex.\[10\]\[12\] In the spinal cord and corticospinal tracts, upper motor neurons (pyramidal cells in layer V of the motor cortex) and their long axons are key targets, explaining the spastic paraplegia phenotype.

**Motor neurons** in the spinal cord and peripheral nervous system (CL:0000100) may also be affected, as indicated by motor neuron dysfunction and reduced locomotor capacity in Fars2‑deficient zebrafish and features of distal weakness and amyotrophy in some human patients.\[9\]\[10\]\[12\] In Drosophila, neuronal populations controlling locomotion demonstrate seizure‑like activity and developmental delay upon dfars2 knockdown, further establishing that motor system neurons are particularly susceptible to mtPheRS dysfunction.\[18\] **Astrocytes** (CL:0000127) and **oligodendrocytes** (CL:0000128) may also experience mitochondrial stress, contributing to white matter changes, though these glial cell types have not yet been specifically profiled in FARS2 models.

In the heart, **cardiomyocytes** (CL:0000746) display altered mitochondrial morphology, impaired respiratory function, and activation of stress and apoptosis pathways in Fars2‑deficient models, supporting the concept that myocardial tissue is another major site of pathology.\[17\] In skeletal muscle, **myofibers** (CL:0000187) show combined respiratory chain deficiency and mild myopathic changes in some patients, although overt myopathy is less conspicuous clinically than in some other mitochondrial disorders.\[13\]\[15\] Finally, **hematopoietic progenitors** and **red blood cell precursors** (CL:0000057) may be functionally affected in those individuals with anemia and thrombocytopenia, but detailed bone marrow studies in FARS2 deficiency are lacking.\[11\]\[13\]

### 7.3 Subcellular localization and mitochondrial compartments

At the subcellular level, FARS2 and the primary pathological processes localize to the **mitochondrial matrix** (GO:0005759), where mtPheRS engages mitochondrial tRNA and the mitochondrial translation machinery. The failure of mtPheRS function disrupts protein synthesis on mitochondrial ribosomes, which are themselves situated in the matrix adjacent to the inner mitochondrial membrane (GO:0005743).\[7\]\[13\]\[14\] The downstream consequences—reduced assembly and function of respiratory chain complexes—occur in the inner mitochondrial membrane, where complexes I, III, IV, and V are embedded and participate in electron transport and ATP synthesis.\[13\]\[14\]\[18\] Blue‑native gels and immunoblotting have confirmed decreased inner mitochondrial membrane OXPHOS components in FARS2‑deficient cells.\[14\]\[18\]

Mitochondrial morphology, including cristae structure and organelle dynamics, is also perturbed, as noted in Chen et al.’s models of Fars2 deficiency, where mitochondrial fragmentation, swelling, and altered distribution were observed in neurons.\[10\]\[12\] These ultrastructural changes implicate additional subcellular compartments and processes, such as the outer mitochondrial membrane (GO:0005741) involved in mitophagy and mitochondrial fission/fusion machinery, endoplasmic reticulum–mitochondria contact sites that regulate calcium and lipid exchange, and cytosolic factors that mediate apoptosis.\[10\]\[12\]\[17\] However, the nucleus (GO:0005634), lysosomes (GO:0005764), and other organelles are not primary sites of injury, though secondary adaptations may occur.

In summary, combined oxidative phosphorylation defect type 14 principally affects the **brain, spinal cord, heart, and, to a lesser degree, liver, muscle, and hematopoietic tissues**, with pathology concentrated in energy‑demanding cells and localized to the mitochondrial matrix and inner membrane compartments. Ontologically, relevant anatomical entities include brain (UBERON:0000955), cerebral cortex (UBERON:0000956), spinal cord (UBERON:0002240), heart (UBERON:0000948), skeletal muscle organ (UBERON:0001134), and liver (UBERON:0002107).

## 8. Temporal Development and Natural History

### 8.1 Onset patterns

The **onset** of FARS2 deficiency is most commonly neonatal or early‑infantile in the classic COXPD14 phenotype. Orphanet explicitly defines combined oxidative phosphorylation defect type 14 as “characterized by neonatal or infancy-onset of seizures that are refractory to treatment, delayed or absent psychomotor development and lactic acidosis,” underscoring that many patients present within the first days or months of life.\[11\] Elo et al.’s original Alpers‑like encephalopathy cases had postnatal onset of catastrophic epilepsy and metabolic acidosis, with clinical deterioration over months.\[14\]\[20\] Almannai et al.’s severe cohort with the p.Tyr144Cys founder variant likewise mostly presented in early infancy with hypotonia, feeding problems, and seizures.\[13\] The Korean EOEE series described FARS2‑positive children whose seizures began in early infancy, consistent with this pattern.\[2\]

In the **spastic paraplegia** phenotype (SPG77), onset typically occurs in early childhood, often in the first few years of life, when gait abnormalities due to lower limb spasticity become clinically apparent.\[9\]\[15\]\[19\] Yang et al. reported that their p.Asp142Tyr‑homozygous siblings developed spasticity and walking difficulties in early childhood, with progression over time but without neonatal catastrophic encephalopathy.\[19\] GeneReviews, via MedGen, summarizes that the later‑onset phenotype is “characterized by spastic paraplegia, less severe neurologic manifestations, and longer survival,” implying that onset is later than infancy even if precise ages vary.\[5\]\[9\]

Recent case descriptions demonstrate that onset can occasionally be **juvenile or adult**, particularly in individuals whose predominant manifestation is refractory epilepsy or cardiomyopathy rather than early developmental arrest. Chen et al. mention juvenile‑onset refractory epilepsy as one of the three age‑defined phenotypic groups in their review, and a 2024 BMC Neurology report referenced by Ville et al. described adult‑onset combined oxidative phosphorylation deficiency type 14 presenting with epileptic status, representing the far end of the onset spectrum.\[4\]\[12\]\[17\] These cases show that while early onset is typical, FARS2 deficiency should not be categorically excluded in older patients with unexplained epileptic encephalopathy or spastic paraplegia, particularly when lactic acidosis or other mitochondrial features are present.

### 8.2 Disease progression and stages

The **progression** of the infantile encephalopathy phenotype is typically rapid and relentlessly deteriorating. Infants who present with hypotonia, feeding difficulties, and early seizures almost invariably develop severe, refractory epilepsy, worsening lactic acidosis, and progressive neurodevelopmental impairment within months to a few years.\[11\]\[13\]\[14\]\[15\] Neuroimaging over time may show increasing cortical atrophy and white matter loss, reflecting ongoing neuronal death and axonal degeneration.\[10\]\[12\]\[14\] Many children in this group experience recurrent status epilepticus, respiratory complications such as aspiration pneumonia, and failure to thrive, culminating in death during infancy or early childhood.\[5\]\[9\]\[13\] In this sense, the disease course resembles that of other catastrophic early‑onset mitochondrial encephalopathies and early‑onset epileptic encephalopathies, with a relatively short window between onset and end‑stage disease.

By contrast, the **spastic paraplegia** phenotype tends to follow a **chronic, slowly progressive course** over many years. Children may initially present with mild gait disturbance and hyperreflexia, which gradually evolves into more pronounced spasticity, weakness, and lower limb contractures.\[9\]\[15\]\[19\] Seizures, if present, are often infrequent and may remit over time, and cognitive impairment is typically mild or moderate rather than severe.\[9\]\[15\] Some patients develop additional complications such as neurogenic bladder, scoliosis, or peripheral neuropathy, reflecting progressive involvement of motor and autonomic pathways.\[9\]\[15\]\[19\] Nonetheless, survival into adulthood is common, and the main disease burden lies in motor disability and its psychosocial consequences rather than life‑threatening metabolic crises.

The **juvenile/adult epilepsy and cardiomyopathy** presentations described more recently occupy an intermediate position, with progression rates that vary from patient to patient. In juvenile‑onset refractory epilepsy, seizures may worsen over time and may be accompanied by cognitive decline, but some individuals maintain functional communication and partial independence for years.\[4\]\[12\] Cardiomyopathy, when present, may progress from asymptomatic left ventricular dysfunction to symptomatic heart failure if not recognized and treated, though the natural history of FARS2‑related cardiomyopathy is still being defined.\[17\] Overall, the temporal development of FARS2 deficiency can be characterized as **rapidly progressive and often fatal** in the infantile‑onset encephalopathy group and **slowly progressive, chronic, and predominantly disabling** in the later‑onset spastic paraplegia and juvenile/adult phenotypes.

### 8.3 Remission patterns and critical periods

In the infantile encephalopathy cohort, **remission of seizures or neurologic symptoms is rare**. While transient improvements may occur with aggressive antiseizure therapy or metabolic stabilization, the underlying mitochondrial defect persists and drives ongoing neurodegeneration.\[11\]\[13\]\[14\] No documented cases demonstrate sustained remission or recovery of developmental milestones in this group; instead, the trajectory is one of plateauing or regression followed by further loss of function. In this context, the **critical period** for intervention is very early in life, ideally before extensive neuronal loss has occurred, though at present no disease‑modifying therapy is available.

In the spastic paraplegia group, some patients experience partial stability of symptoms for periods of time, particularly when supported with physical therapy and spasticity management, but genuine remission (complete disappearance of signs) is not described.\[9\]\[15\]\[19\] Seizures in this group, if they occur, may resolve or become infrequent over time, possibly reflecting maturation of neuronal networks or effective antiseizure medication regimes; MedGen notes that “some have brief seizures that resolve over time,” suggesting that epilepsy in SPG77 can follow a self‑limited course.\[9\] This indicates a **disease window** in early childhood where seizure management may substantially influence quality of life even if it does not alter the underlying spastic paraplegia trajectory.

For cardiomyopathy, early identification and standard heart failure therapy might slow progression and improve outcomes, creating another **window of opportunity** for secondary prevention. The cardiomyopathy study highlighted disrupted mitochondrial quality control as a central mechanism and suggested that interventions targeting mitochondrial homeostasis could theoretically modify disease course, though such therapies remain experimental.\[17\] In summary, while FARS2 deficiency currently lacks curative treatments, the concept of critical periods—early infancy for encephalopathy, early childhood for spastic paraplegia, and early stages of cardiac dysfunction for cardiomyopathy—remains important for optimizing supportive care and potentially incorporating future targeted therapies.

## 9. Inheritance, Epidemiology, and Population Genetics

### 9.1 Inheritance pattern and penetrance

Combined oxidative phosphorylation defect type 14 is inherited in an **autosomal recessive** manner. OMIM, MedGen, Orphanet, and the Genetic Testing Registry all explicitly classify COXPD14 and SPG77 as autosomal recessive conditions caused by biallelic FARS2 variants.\[1\]\[5\]\[7\]\[9\]\[11\] MedGen’s SPG77 entry notes that it is “an autosomal recessive neurologic disorder characterized by early-childhood onset of spasticity affecting the lower limbs,” stressing the recessive mode of inheritance.\[9\] In most families, affected individuals are either homozygous for a pathogenic variant due to parental consanguinity or compound heterozygous for two different pathogenic variants, while parents are asymptomatic heterozygous carriers.\[1\]\[13\]\[15\]\[19\]

Penetrance for biallelic pathogenic FARS2 variants appears to be **complete**, in that all individuals with two clearly pathogenic alleles described in the literature manifest some form of FARS2 deficiency, whether as infantile‑onset encephalopathy, spastic paraplegia, or later‑onset epilepsy.\[5\]\[9\]\[13\]\[15\] There are no reports of asymptomatic individuals with biallelic pathogenic variants, although severity and specific manifestations can vary widely even among siblings sharing the same genotype.\[13\]\[15\]\[19\] This suggests that FARS2 deficiency exhibits **variable expressivity** but near‑complete penetrance when two pathogenic alleles are present. Heterozygous carriers are generally clinically unaffected, in keeping with recessive inheritance, although subtle biochemical changes (for example, mild reductions in mtPheRS activity) have not been systematically studied in carriers.\[13\]\[15\]

### 9.2 Prevalence, incidence, and demographic distribution

The **prevalence** of combined oxidative phosphorylation defect type 14 is very low. Orphanet estimates a prevalence of **less than 1 in 1,000,000**, classifying it as an ultra‑rare disease.\[11\] GeneReviews, summarized in MedGen, stated that “to date FARS2 deficiency has been reported in 37 individuals from 25 families,” although this estimate predates more recent case reports and series.\[5\]\[9\] Almannai et al. added 15 individuals from 12 families, mostly of Arab origin, demonstrating that the known patient pool expanded substantially with improved genetic testing.\[13\] Subsequent reports from Korea, China, Europe, and elsewhere further increased the number of documented cases, and it is likely that dozens to perhaps low hundreds of individuals worldwide now carry a molecular diagnosis of FARS2 deficiency, though comprehensive registries are lacking.\[2\]\[4\]\[15\]\[19\] Incidence data are not available, but given the recessive inheritance, rarity of pathogenic alleles, and the small number of diagnosed patients, incidence is presumed to be well below 1 per 100,000 live births.

**Geographically**, cases have been reported across multiple continents, including Europe (Finland, France, Belgium), the Middle East (Saudi Arabia and neighboring Arab countries), East Asia (Korea, China), and North America.\[2\]\[13\]\[14\]\[15\]\[19\] The clustering of p.Tyr144Cys in Arab families reported by Almannai et al. suggests a **founder effect** in that region, likely contributing to a higher local prevalence of FARS2 deficiency compared to other populations.\[13\] Similarly, the Korean cohort with p.Gly309Ser and the Chinese family with p.Asp142Tyr hint at population‑specific variants, though broader population screening would be required to confirm founder status.\[2\]\[19\] No consistent sex bias has been noted; both males and females are affected, and given the autosomal recessive inheritance, the sex ratio should theoretically approximate 1:1.\[5\]\[9\]\[13\]

**Consanguinity** plays a significant role in the epidemiology of COXPD14. Many reported families, especially in the Arab cohort and certain Asian pedigrees, are consanguineous, increasing the likelihood that both parents carry the same rare pathogenic variant.\[13\]\[19\] GeneReviews and MedGen emphasize parental consanguinity as a common feature in reported cases, reflecting the broader pattern seen in rare recessive mitochondrial disorders.\[5\]\[9\]\[13\] In outbred populations, compound heterozygous variants are more common, identified through exome sequencing or targeted gene panels.\[2\]\[14\]\[15\]

### 9.3 Carrier frequency and population genetics

Formal estimates of **carrier frequency** for FARS2 pathogenic variants are not available in the literature, largely due to the rarity of the disease and the diversity of private mutations. However, extrapolating from gnomAD and similar datasets, which show very low allele frequencies for truncating and functionally significant missense variants in FARS2, it is plausible that global carrier frequency for any given pathogenic allele is well below 1 in 10,000, with higher frequencies in specific founder populations.\[13\]\[18\] For instance, p.Tyr144Cys might have a carrier frequency in certain Arab subpopulations that is significantly above the global average, but quantitative data are lacking.\[13\]

No evidence exists for **genetic anticipation** or **germline mosaicism** in FARS2 deficiency, phenomena more typical of repeat expansion disorders or dominant conditions. All reported families fit standard autosomal recessive inheritance with Mendelian segregation of variants.\[1\]\[5\]\[9\]\[13\] While **modifier genes** may influence expressivity and severity, as evidenced by intrafamilial variability, they have not been systematically identified or validated. As exome and genome sequencing become more common and as larger cohorts are collected, it may become possible to delineate the broader genomic context that shapes FARS2 disease phenotypes.

In summary, combined oxidative phosphorylation defect type 14 is an **ultra‑rare, autosomal recessive mitochondrial disease** with global distribution but notable clustering in certain consanguineous populations. Penetrance for biallelic pathogenic variants appears complete, expressivity is variable, and population frequency of pathogenic alleles is extremely low, with some regional founder effects.

## 10. Diagnostics and Clinical Evaluation

### 10.1 Clinical and laboratory evaluation

Diagnosis of FARS2‑related combined oxidative phosphorylation defect type 14 begins with **clinical suspicion** based on characteristic constellations of symptoms and signs. In infants, the triad of early‑onset refractory seizures, global developmental delay, and lactic acidosis, often associated with hypotonia, microcephaly, and failure to thrive, should raise strong suspicion for a mitochondrial epileptic encephalopathy, including COXPD14.\[11\]\[13\]\[14\] In older children or adults, progressive spastic paraplegia with or without seizures, particularly in the context of consanguinity and subtle metabolic abnormalities, should prompt consideration of SPG77 as part of the FARS2 spectrum.\[9\]\[15\]\[19\]

Routine laboratory testing typically reveals **elevated serum lactate** and metabolic acidosis in the infantile encephalopathy cohort.\[11\]\[13\]\[14\] CSF lactate may also be elevated, and lactate peaks can be seen on proton magnetic resonance spectroscopy of the brain.\[14\]\[15\] Liver function tests may show raised transaminases, and hematologic studies can reveal anemia and thrombocytopenia in some patients.\[11\]\[13\] Additional metabolic workup, including plasma amino acids, urine organic acids, and acylcarnitine profiles, may show nonspecific abnormalities but help exclude other inborn errors of metabolism. From a LOINC perspective, relevant laboratory tests include serum lactate (LOINC:2524‑7), CSF lactate (LOINC:2526‑2), and serum liver enzymes (for example, ALT LOINC:1742‑6, AST LOINC:1920‑8).

**Neuroimaging** with brain MRI is a critical diagnostic tool. In FARS2‑related encephalopathy, MRI often demonstrates cortical atrophy, ventricular enlargement, and reduced white matter volume, as well as occasional basal ganglia or thalamic signal abnormalities.\[10\]\[12\]\[14\]\[15\] These findings are not pathognomonic but support a mitochondrial encephalopathy diagnosis when combined with clinical and biochemical data. In SPG77, spinal cord imaging and brain MRI may show corticospinal tract degeneration, but changes can be subtle, and conventional MRI can be normal.\[9\]\[15\]\[19\] Electroencephalography (EEG) is indispensable in epilepsy evaluation and often reveals multifocal epileptiform discharges, hypsarrhythmia, or EIMFS‑like migrating focal seizures in infants.\[2\]\[4\]\[14\] In HPO terms, imaging features include cerebral atrophy (HP:0002059), white matter abnormalities (HP:0002500), and basal ganglia abnormalities (HP:0002134).

Biochemical **respiratory chain enzyme assays** in muscle or fibroblast biopsies provide important confirmatory evidence. Many FARS2‑deficient patients show decreased activity of complexes I, III, and IV (and sometimes complex V), consistent with a combined oxidative phosphorylation defect.\[13\]\[14\]\[15\] Muscle histology may show nonspecific myopathic changes, ragged‑red fibers, or cytochrome c oxidase (COX)‑deficient fibers, although these findings are variable and not required for diagnosis.\[13\]\[15\] Invasive biopsies are increasingly being replaced by genomic testing but remain valuable in ambiguous cases or where genetic findings are uncertain.

### 10.2 Genetic testing and omics‑based diagnostics

**Genetic testing** is central to the definitive diagnosis of FARS2 deficiency. The Genetic Testing Registry (GTR) lists multiple clinical laboratories offering sequencing of FARS2 as part of panels for mitochondrial disorders, epileptic encephalopathies, or hereditary spastic paraplegias, as well as single‑gene testing.\[7\] MedGen’s COXPD14 and SPG77 entries link to GeneReviews for “FARS2 Deficiency,” which recommends molecular genetic testing of FARS2 to confirm the diagnosis.\[5\]\[9\] In practice, **whole exome sequencing (WES)** or **next‑generation sequencing gene panels** for early‑onset epilepsy or mitochondrial disease often identify FARS2 variants in undiagnosed patients.\[2\]\[4\]\[13\]\[14\]\[15\]\[19\] For example, Elo et al. discovered FARS2 mutations using whole‑exome analysis in their initial Alpers‑like cases, and Ville et al. identified a homozygous FARS2 variant via a 115‑gene panel for monogenic epilepsies.\[4\]\[14\]\[20\]

Single‑gene sequencing of FARS2, including Sanger sequencing or targeted next‑generation sequencing, is appropriate in families with a known pathogenic variant or when clinical suspicion is very high.\[7\]\[13\]\[19\] Chromosomal microarray, karyotyping, and FISH are not diagnostic for COXPD14 because the disease is caused by small intragenic variants rather than large chromosomal rearrangements.\[1\]\[5\]\[13\] Mitochondrial DNA sequencing is likewise not contributory in primary FARS2 deficiency, as the gene resides in the nuclear genome, although dual pathology (nuclear and mitochondrial variants) is theoretically possible.

Omics‑based diagnostics beyond DNA sequencing have limited but emerging roles. RNA sequencing can sometimes clarify the impact of splice‑site variants or assess FARS2 expression, but this has not yet become routine in clinical practice for FARS2 deficiency.\[13\]\[15\] Proteomic profiling of OXPHOS proteins in fibroblasts or muscle may reveal characteristic patterns of combined complex deficiencies but is generally used in research settings.\[14\]\[18\] Metabolomics, particularly targeted mitochondrial metabolite profiling, can provide additional evidence of OXPHOS dysfunction but is incidental rather than primary in diagnosis.\[13\]\[18\] No epigenomic or liquid biopsy‑based diagnostic tools specific to FARS2 deficiency have been reported.

### 10.3 Clinical criteria, differential diagnosis, and screening

There are currently **no formal diagnostic criteria** or consensus guidelines unique to FARS2 deficiency analogous to DSM or disease‑specific scoring systems. Instead, diagnosis rests on a triad of supportive elements: compatible clinical phenotype (early‑onset epileptic encephalopathy or spastic paraplegia with or without lactic acidosis), biochemical evidence of mitochondrial dysfunction (elevated lactate, combined OXPHOS deficiency), and confirmatory molecular findings (biallelic pathogenic FARS2 variants).\[5\]\[9\]\[11\]\[13\] Many centers use general epilepsy or mitochondrial disease guidelines, such as those in UpToDate or national neurology societies, to structure evaluation.

The **differential diagnosis** for infantile‑onset FARS2 encephalopathy includes other early‑onset epileptic encephalopathies and mitochondrial diseases, notably POLG‑related Alpers–Huttenlocher syndrome, SURF1‑related Leigh syndrome, pyruvate dehydrogenase complex deficiency, and mt‑aaRS deficiencies involving other genes (for example, YARS2, RARS2).\[13\]\[14\]\[18\]\[19\] Distinguishing features may include liver failure patterns (more pronounced in POLG), specific MRI findings (for example, Leigh lesions in basal ganglia), and gene‑specific variants on sequencing panels. The differential for later‑onset spastic paraplegia includes numerous hereditary spastic paraplegias (SPG types due to SPAST, ATL1, KIF1A, etc.), as well as acquired causes such as cerebral palsy, vitamin deficiencies, and structural spinal cord lesions.\[9\]\[15\]\[19\] FARS2‑related SPG77 is suggested by autosomal recessive inheritance, consanguinity, presence of additional mitochondrial or epileptic features, and confirmed by FARS2 sequencing.

**Screening** for FARS2 deficiency is not currently part of any population‑based or newborn screening program. Given the rarity of the disease and the diversity of variants, such screening is unlikely to be cost‑effective at a population level under current technologies. However, **cascade testing** of at‑risk relatives of an index case is strongly recommended to identify heterozygous carriers for reproductive counseling and to detect presymptomatic affected siblings where early supportive interventions may be beneficial.\[5\]\[9\]\[13\] Preconception carrier screening panels might in the future include FARS2 in certain high‑risk populations with known founder variants, though this has not yet been widely implemented.

## 11. Outcomes and Prognosis

### 11.1 Survival, mortality, and life expectancy

Prognosis in FARS2 deficiency is **highly dependent on phenotype and age of onset**. In the infantile‑onset epileptic encephalopathy cohort, survival is often poor. MedGen and GeneReviews note that “more than half of affected children die in early childhood,” a statement based on compiled case series in which many infants succumbed before age 5 due to refractory seizures, respiratory complications, or metabolic decompensation.\[5\]\[9\]\[13\] Elo et al.’s initial cases were described as having “fatal infantile Alpers encephalopathy,” with both infants dying in early childhood despite intensive medical care.\[14\]\[20\] Almannai et al. reported multiple deaths in their severe cohort, again highlighting high mortality in early‑onset disease.\[13\] Although precise 5‑year or 10‑year survival rates are not available due to small numbers, the qualitative impression is that **infantile COXPD14 carries a markedly reduced life expectancy** compared to the general population.

In contrast, individuals with the later‑onset spastic paraplegia phenotype (SPG77) typically survive into adulthood. MedGen emphasizes “longer survival” in this group, and case reports describe adults in their third or fourth decades living with chronic spastic paraplegia and variable seizure histories.\[9\]\[15\]\[19\] Mortality in this phenotype is more likely related to secondary complications of chronic disability (for example, infections, falls, cardiovascular disease) rather than the primary mitochondrial defect itself. Similarly, juvenile‑onset or adult‑onset epilepsy phenotypes without catastrophic encephalopathy have more favorable survival, though unremitting seizures and cardiomyopathy can still carry significant morbidity and, in some cases, mortality.\[4\]\[12\]\[17\]

Cardiac involvement introduces additional prognostic complexity. The cardiomyopathy‑focused study on FARS2 deficiency demonstrated that disrupted mitochondrial homeostasis and quality control in cardiomyocytes can lead to clinically significant heart failure, which, if progressive and unresponsive to therapy, may limit life expectancy.\[17\] However, as cardiac involvement has only recently been recognized and described in a small number of patients, long‑term survival statistics for this subset are not yet established. Overall, prognosis must be individualized based on specific genotype, phenotype (encephalopathy vs spastic paraplegia vs cardiomyopathy), response to supportive therapy, and comorbidities.

### 11.2 Morbidity, disability, and quality of life

Morbidity in FARS2 deficiency is considerable across all phenotypes, albeit in different domains. In the **infantile encephalopathy** group, severe global developmental delay, nonverbal status, inability to sit or walk, feeding difficulties often requiring gastrostomy, and continuous or frequent seizures lead to complete dependence on caregivers for all activities of daily living.\[11\]\[13\]\[15\] These children typically remain at the most profound levels of functional impairment on instruments such as the Gross Motor Function Classification System (GMFCS), though disease‑specific scales have not been applied. Quality of life is profoundly affected not only for the child but also for families, who face high caregiving demands, emotional stress, and complex decision‑making around palliative care and life‑sustaining interventions.

In the **spastic paraplegia** phenotype, morbidity is dominated by chronic **motor disability**. Progressive spasticity, weakness, and contractures in the lower limbs can lead to loss of independent ambulation, increased risk of falls, and chronic pain.\[9\]\[15\]\[19\] Neurogenic bladder contributes to urinary urgency, incontinence, and recurrent infections, further impairing quality of life.\[9\]\[15\] However, many individuals in this group retain intact cognition or only mild intellectual disability, allowing engagement in education, employment, and relationships, albeit with accommodations. Rehabilitation, assistive devices, and spasticity‑targeted treatments play major roles in mitigating disability, and quality‑of‑life instruments such as EQ‑5D or SF‑36, though not yet specifically reported in FARS2 cohorts, would likely capture substantial limitations in mobility and self‑care dimensions.

For **juvenile/adult epilepsy and cardiomyopathy** phenotypes, morbidity arises from the unpredictability of seizures, potential injuries during seizures, cognitive decline, medication side effects, and heart failure symptoms such as dyspnea and fatigue.\[4\]\[12\]\[17\] Psychiatric comorbidities, including anxiety and depression, are likely but have not been systematically studied. Overall, FARS2 deficiency imposes a high burden of illness across multiple International Classification of Functioning (ICF) domains, and comprehensive, multidisciplinary care is required to optimize function and quality of life.

### 11.3 Prognostic factors and biomarkers

Given the diversity of presentations, several **prognostic factors** have emerged in the literature, although formal predictive models do not exist. Early age of onset, particularly **neonatal or first‑month presentation** with refractory seizures and lactic acidosis, is associated with a worse prognosis and higher mortality, consistent with a more severe underlying mitochondrial dysfunction.\[11\]\[13\]\[14\] Specific genotypes, such as homozygosity for p.Tyr144Cys, have been linked to particularly severe early‑onset disease, suggesting **allelic severity** as a prognostic factor.\[13\] The degree of lactic acidosis and extent of combined OXPHOS deficiency on enzyme assays may also correlate with severity, though systematic analyses are limited.\[13\]\[15\]

The presentation of **pure or predominant spastic paraplegia** without catastrophic early epilepsy generally portends a better prognosis in terms of survival, though significant motor disability remains likely.\[9\]\[15\]\[19\] The emergence of cardiomyopathy is a worrisome sign and likely indicates more widespread mitochondrial compromise; echocardiographic parameters such as left ventricular ejection fraction and biomarker levels like NT‑proBNP, while not specific to FARS2 deficiency, can serve as standard cardiomyopathy prognostic markers.\[17\] No disease‑specific molecular biomarkers have yet been validated for prognosis, but CSF and serum lactate levels, MRI measures of cortical and white matter volume, and quantitative motor assessments might collectively inform individual trajectories.

In conclusion, while there is no single biomarker that reliably predicts outcomes in FARS2 deficiency, **age of onset, clinical phenotype, specific FARS2 variants, presence of cardiomyopathy, and extent of lactic acidosis** provide important prognostic clues. As more patients are followed longitudinally, it may become possible to develop more refined prognostic tools integrating genetic, biochemical, and imaging data.

## 12. Treatment and Management

### 12.1 Pharmacologic therapy: seizure control and mitochondrial support

At present, there is **no disease‑modifying pharmacologic therapy** for FARS2 deficiency; treatment is primarily symptomatic and supportive. The most pressing therapeutic need in many patients is **seizure control**. Standard antiseizure medications (NCIT concept “Anticonvulsant Therapy”) are employed according to epilepsy type and age, including agents such as levetiracetam, phenobarbital, topiramate, benzodiazepines, and others.\[2\]\[4\]\[13\]\[15\] However, seizures in the infantile encephalopathy phenotype are frequently refractory, and polytherapy is often required. Some clinicians have trialed ketogenic diet, which can be beneficial in certain mitochondrial epilepsies, though FARS2‑specific data are limited and dietary manipulation must be carefully balanced against risks of metabolic stress.\[13\]\[15\] Valproic acid is generally approached with caution in mitochondrial disorders due to hepatotoxicity risk, especially when POLG‑related disease has not been definitively excluded, and may be avoided in FARS2 deficiency unless benefits clearly outweigh risks.\[11\]\[13\]

In addition to antiseizure medications, many providers prescribe so‑called **mitochondrial cocktails**, a combination of supplements thought to support mitochondrial function, including coenzyme Q\(_{10}\), L‑carnitine, riboflavin, thiamine, and antioxidants.\[13\]\[15\] While there is anecdotal evidence of benefit in some mitochondrial diseases, there are no controlled trials demonstrating efficacy in FARS2 deficiency. Almannai et al. and Vantroys et al. mention such supplements as part of standard mitochondrial disease management, but emphasize that they do not prevent progression of the underlying encephalopathy or spastic paraplegia.\[13\]\[15\] Nonetheless, given their relatively benign side‑effect profiles, they are often used empirically, in line with NCIT concepts of “Nutritional Supplementation Therapy.”

Management of **lactic acidosis** involves supportive measures such as optimization of hydration, avoidance of excessive catabolism, and in severe cases, bicarbonate therapy or renal replacement techniques, consistent with standard care for metabolic acidosis.\[11\]\[13\] There are no specific pharmacologic agents that directly correct the mitochondrial translation defect. In cardiomyopathy cases, standard heart failure pharmacotherapy, including ACE inhibitors, beta‑blockers, diuretics, and possibly mineralocorticoid receptor antagonists, are used according to general heart failure guidelines, though FARS2‑specific evidence is lacking.\[17\]

### 12.2 Advanced therapeutics and experimental approaches

To date, **no gene therapy, RNA‑based therapy, or enzyme replacement therapy** targeting FARS2 deficiency has reached clinical trial stage. Theoretically, **gene replacement therapy** using adeno‑associated virus (AAV) vectors encoding functional FARS2 could correct mtPheRS deficiency in affected tissues, but significant challenges exist, including achieving adequate expression in neurons and cardiomyocytes, controlling immune responses, and ensuring long‑term safety. Similarly, **mRNA therapies** or **small molecules** that stabilize mutant mtPheRS or enhance residual activity might be envisioned, akin to read‑through compounds for nonsense mutations or pharmacological chaperones for misfolded enzymes, but such agents have not yet been reported for FARS2.\[10\]\[12\]\[13\]

Animal models developed by Chen et al. and others provide a platform for testing future targeted therapies. For example, conditional Fars2 knockout mice and zebrafish models allow preclinical evaluation of gene therapy vectors, mitochondrial‑targeted antioxidants, or modulators of mitophagy.\[10\]\[12\]\[18\] The cardiomyopathy study underscores mitochondrial quality control disruption as a key mechanism, suggesting that therapies aimed at enhancing mitophagy or mitochondrial biogenesis (for instance, PGC‑1α activators) might ameliorate cardiac manifestations.\[17\] However, these concepts remain speculative and preclinical; no ClinicalTrials.gov entries currently list interventional trials specifically for FARS2 deficiency.

### 12.3 Surgical, supportive, and rehabilitative care

In many patients, **supportive and rehabilitative interventions** have substantial impact on quality of life. Infants with feeding difficulties may require placement of a gastrostomy tube to ensure adequate nutrition and reduce the risk of aspiration, a surgical intervention consistent with NCIT concepts of “Gastrostomy Tube Placement.”\[11\]\[13\] Tracheostomy or noninvasive ventilation may be required in those with recurrent aspiration or respiratory failure, especially in advanced encephalopathic disease.\[13\]\[15\] Orthopedic surgery, such as tendon lengthening or corrective procedures for contractures and scoliosis, can improve posture and ease caregiving in spastic paraplegia patients.\[9\]\[19\]

**Physical therapy**, **occupational therapy**, and **speech therapy** are crucial components of long‑term management. Physical therapy (NCIT concept “Physical Therapy”) helps maintain range of motion, reduce spasticity, and optimize gait in SPG77, while occupational therapy assists with activities of daily living and adaptive equipment.\[9\]\[15\]\[19\] Speech therapy addresses dysarthria and communication support, and in severely affected infants, augmentative and alternative communication strategies may be necessary. Spasticity can be treated with oral medications (for example, baclofen, benzodiazepines), focal botulinum toxin injections, or intrathecal baclofen pumps in selected cases, consistent with NCIT concepts of “Antispasmodic Therapy.”\[9\]\[15\]\[19\]

**Palliative care** (NCIT: “Palliative Care”) should be integrated early, particularly for children with infantile encephalopathy and poor prognosis. Symptom management for pain, dyspnea, agitation, and sleep disturbances, as well as psychosocial and spiritual support for families, are essential aspects of comprehensive care.\[11\]\[13\]\[15\] Decisions regarding the intensity of life‑sustaining treatments, including resuscitation status and mechanical ventilation, require sensitive, multidisciplinary counseling informed by the expected disease trajectory.

### 12.4 Treatment outcomes and personalized medicine considerations

Outcomes of current treatment strategies are **modest**, particularly in the infantile encephalopathy phenotype. Antiseizure medications may reduce seizure frequency or severity but rarely achieve full control, and developmental outcomes remain poor despite maximal therapy.\[2\]\[4\]\[13\]\[14\] In the spastic paraplegia phenotype, physical therapy and spasticity management can maintain or modestly improve mobility and delay secondary complications, though underlying neurodegeneration continues.\[9\]\[15\]\[19\] Cardiomyopathy treatment may stabilize or partially reverse cardiac dysfunction, as in other non‑ischemic cardiomyopathies, but data specific to FARS2 are sparse.\[17\]

**Personalized medicine** in FARS2 deficiency is currently limited to genotype‑informed diagnosis and counseling rather than individualized therapeutic targeting. However, understanding the specific FARS2 variants in a given patient may eventually guide prognostication and therapeutic choices. For example, individuals with milder missense variants retaining partial mtPheRS activity might respond better to therapies that enhance mitochondrial biogenesis or stabilize residual enzyme, whereas those with more severe variants might require earlier and more aggressive supportive interventions.\[13\]\[15\]\[19\] As knowledge of variant‑specific functional effects grows and as targeted therapies emerge, there may be opportunities for **genotype‑guided treatment**, a core tenet of precision medicine.

## 13. Prevention and Genetic Counseling

### 13.1 Primary, secondary, and tertiary prevention

In the context of FARS2 deficiency, **primary prevention** focuses on preventing the birth of affected children in families at risk, as there are no known environmental or lifestyle modifications that can prevent disease in a person who has inherited biallelic pathogenic variants.\[5\]\[9\]\[11\] This is achieved through **genetic counseling** and reproductive options for couples who are known carriers, including **preimplantation genetic testing (PGT)** and **prenatal diagnosis** via chorionic villus sampling or amniocentesis with FARS2 sequencing.\[5\]\[9\]\[13\] GeneReviews (as summarized by MedGen) emphasizes the importance of identifying carrier status in parents and at‑risk relatives to inform reproductive choices.\[5\]\[9\] In communities with high consanguinity and known founder variants (for example, p.Tyr144Cys in Arab populations), broader carrier screening programs might constitute a form of primary prevention, though such programs are not yet widely implemented for FARS2.

**Secondary prevention** involves early detection of disease in presymptomatic or minimally symptomatic individuals to enable timely supportive interventions that may slow functional decline or prevent complications. For example, testing siblings of an affected child can identify presymptomatic FARS2‑deficient infants who may benefit from early seizure surveillance, nutritional support, and developmental therapies, even if disease course cannot be fundamentally altered.\[13\]\[15\] Early cardiac screening in individuals with known FARS2 mutations may detect subclinical cardiomyopathy, allowing prompt institution of cardioprotective therapy.\[17\] However, there are no population‑level screening programs for FARS2 deficiency, and such secondary prevention is currently limited to **cascade screening** within affected families.

**Tertiary prevention** focuses on preventing complications and maximizing function in those who are already symptomatic. In infantile encephalopathy, tertiary prevention includes aggressive management of seizures to prevent status epilepticus and its sequelae, respiratory support to prevent aspiration pneumonia, nutritional interventions to prevent malnutrition, and physical therapy to minimize contractures.\[11\]\[13\]\[15\] In spastic paraplegia, tertiary prevention measures include fall prevention, management of neurogenic bladder to reduce infections, and orthopedic interventions to prevent severe deformities.\[9\]\[19\] These strategies align with general mitochondrial disease management and ICF‑based rehabilitation principles.

### 13.2 Genetic counseling and reproductive options

**Genetic counseling** is essential for families affected by FARS2 deficiency. Counselors must explain autosomal recessive inheritance, recurrence risks (25% risk of an affected child, 50% carrier risk for each pregnancy when both parents are carriers), and the implications for extended family members who may also be carriers.\[5\]\[9\]\[13\] They should also address the variability in clinical presentation—even among individuals with the same variant—and the current limits of prognostication based solely on genotype.\[13\]\[15\]\[19\] Counseling must be culturally sensitive, especially in consanguineous communities where carrier frequencies and social norms around marriage and reproduction may differ.

For couples who carry pathogenic FARS2 variants, **reproductive options** include natural conception with prenatal diagnosis, preimplantation genetic testing (PGT‑M) with in vitro fertilization to select unaffected embryos, use of donor gametes, or adoption. Prenatal testing involves chorionic villus sampling at around 11–13 weeks or amniocentesis at around 15–18 weeks, followed by targeted sequencing of FARS2 to determine fetal genotype.\[5\]\[9\]\[13\] Decisions following prenatal diagnosis are deeply personal and influenced by cultural, religious, and ethical factors; genetic counselors provide information and support but do not direct choices.

Carrier testing of at‑risk relatives, including siblings and cousins of affected individuals, enables informed reproductive planning for the next generation.\[5\]\[9\]\[13\] In founder populations, community‑based carrier screening programs could be considered, though they require robust infrastructure, informed consent processes, and careful ethical oversight. Public health interventions at the population level are not currently in place for FARS2 deficiency but may be considered in regions with demonstrated high carrier frequencies and significant disease burden.

## 14. Cross‑Species Occurrence and Natural Disease

### 14.1 Species and orthologs

FARS2 deficiency is thus far recognized as a **human disease** in the natural setting. The species most directly affected is **Homo sapiens** (NCBI Taxon:9606), in whom combined oxidative phosphorylation defect type 14 and hereditary spastic paraplegia 77 have been described.\[1\]\[5\]\[9\]\[11\] Orthologous genes exist in multiple species, including **Mus musculus** (mouse, NCBI Taxon:10090) with the Fars2 gene, **Danio rerio** (zebrafish, 7955) with fars2, and **Drosophila melanogaster** (fruit fly, 7227) with dfars2, all encoding mitochondrial phenylalanyl‑tRNA synthetases highly conserved at the sequence and functional levels.\[10\]\[12\]\[18\] These orthologs have been exploited to create experimental models but, importantly, no **naturally occurring Fars2‑related disease** has been reported in non‑human species outside of research manipulations.

Online Mendelian Inheritance in Animals (OMIA) and veterinary literature do not list FARS2‑associated disorders in companion animals or livestock, suggesting that if such conditions exist, they are extremely rare or unrecognized.\[18\] It is conceivable that severe embryonic lethality due to Fars2 null mutations, as observed in mice, could limit the detection of liveborn animals with analogous disease.\[10\]\[12\] Alternatively, FARS2‑related disorders in animals may be misclassified under non‑specific labels such as “mitochondrial myopathy” or “epileptic encephalopathy” without molecular diagnosis.

### 14.2 Comparative pathology and evolutionary conservation

Comparative studies of Fars2 in mice, zebrafish, and Drosophila **mirror key aspects of human FARS2 deficiency**, underscoring the evolutionary conservation of disease mechanisms. Chen et al. demonstrated that global Fars2 knockout in mice leads to early gestation lethality, while conditional neural knockout results in cortical thinning, ventricular enlargement, and neuronal apoptosis, phenocopying human cortical atrophy and encephalopathy.\[10\]\[12\] In zebrafish, fars2 knockdown produces **aberrant motor neuron function** and reduced locomotor capacity, which the authors noted “well restored the spastic paraplegia phenotype of FARS2-deficient patients,” indicating that motor system vulnerability is conserved across vertebrates.\[10\]\[12\]

The Drosophila dfars2 model further illustrates this conservation. In their 2021 study, researchers developed a Drosophila model to study the function of dfars2, showing that FARS2 deficiency in flies leads to developmental delay, seizure‑like behavior, and disrupted mitochondrial tRNA metabolism and OXPHOS function.\[18\] They concluded that these phenotypes resemble those of human FARS2 deficiency and therefore that “the Drosophila model provides a valuable platform to study the function of dFARS2 and further characterize human disease-associated FARS2 variants.”\[18\] These cross‑species phenotypic parallels—encephalopathy, seizures, motor deficits, and combined oxidative phosphorylation deficiency—support the use of these models to understand human disease and test therapies.

Evolutionary conservation of FARS2 sequence and function across metazoans implies that the core role of mtPheRS in mitochondrial translation arose early in eukaryotic evolution and has been maintained due to strong purifying selection.\[13\]\[18\] This conservation is reflected in the high degree of amino acid sequence homology and the similar structural organization of mtPheRS across species, justifying the extrapolation of mechanistic findings from animal models to human patients with reasonable confidence.

## 15. Experimental Model Systems

### 15.1 Mouse models

Mouse models are central to dissecting the in vivo consequences of FARS2 deficiency. Chen et al. generated both **global Fars2 knockout** and **conditional central nervous system–specific Fars2 knockout** mice to study neuropathy‑associated Fars2 deficiency.\[10\]\[12\] They reported that global Fars2 knockout caused **early gestation lethality prior to neurogenesis**, indicating that Fars2 is essential for embryonic development, consistent with the absence of complete FARS2 null alleles in humans.\[10\]\[12\] To circumvent embryonic lethality, they created conditional knockout models by deleting Fars2 in neural progenitors using Nestin‑Cre, which delayed lethality to late gestation and recapitulated central nervous system phenotypes observed in patients.

The conditional Fars2 knockout mice displayed a **thinner cortex and enlarged ventricles**, mirroring human MRI findings of cortical atrophy and reduced cerebral white matter volume, and histological analyses showed increased neuronal apoptosis in cortical layers.\[10\]\[12\] Furthermore, primary neurons derived from Fars2‑deficient mice exhibited impaired neurite outgrowth and increased apoptosis, as well as reduced mitochondrial respiration and altered mitochondrial morphology.\[10\]\[12\] These models faithfully reproduce key aspects of human FARS2 encephalopathy—neurodevelopmental delay, cortical atrophy, and neuron loss—making them valuable tools for studying pathogenesis and testing potential interventions.

In addition, cardiac‑specific or systemic Fars2‑deficient mouse models have been used to investigate **cardiomyopathy**, demonstrating that Fars2 deficiency in cardiomyocytes causes dilated cardiomyopathy, decreased ejection fraction, and altered expression of proteins involved in mitochondrial quality control.\[17\] Together, these mouse models provide robust in vivo evidence linking Fars2 deficiency to mitochondrial translation defects, combined oxidative phosphorylation deficiency, neuronal apoptosis, and cardiomyopathy, and they support the translational relevance of mechanistic findings.

### 15.2 Zebrafish models

Zebrafish (Danio rerio) offer a complementary vertebrate model with advantages for **in vivo imaging and high‑throughput drug screening**. In the study by Chen et al., zebrafish with fars2 knockdown produced using morpholinos exhibited **aberrant motor neuron function including reduced locomotor capacity**, which, as the authors noted, “well restored the spastic paraplegia phenotype of FARS2-deficient patients.”\[10\]\[12\] Structural and functional analyses revealed impaired mitochondrial function in motor neurons, consistent with the human SPG77 phenotype. Because zebrafish larvae are transparent and develop rapidly, they allow direct observation of motor neuron development and behavior, facilitating study of corticospinal analog pathways and early motor deficits.

These zebrafish models can be used to screen candidate compounds for their ability to rescue locomotor deficits or improve mitochondrial function, potentially accelerating the identification of therapeutic leads. They also allow assessment of variant‑specific effects by expressing human FARS2 variants in the zebrafish background, contributing to functional classification of novel missense alleles.\[12\]\[18\] Overall, the zebrafish fars2 model recapitulates key aspects of FARS2‑related spastic paraplegia and supports comparative analyses of motor system vulnerability across species.

### 15.3 Drosophila models

Drosophila melanogaster provides a powerful invertebrate model to interrogate basic mitochondrial biology and to conduct genetic screens. The 2021 study on “FARS2 deficiency in Drosophila” developed dfars2 mutant flies to examine the consequences of impaired mitochondrial phenylalanyl‑tRNA synthetase function.\[18\] The authors found that dfars2 deficiency resulted in **developmental delay and seizure**, accompanied by aberrant mitochondrial tRNA metabolism and combined OXPHOS deficiency, paralleling human FARS2 deficiency phenotypes.\[18\] They further used the Drosophila model to functionally characterize human disease‑associated FARS2 variants, demonstrating that some variants produced more severe phenotypes than others, thereby enabling genotype–phenotype mapping.

Drosophila offers several advantages, including short generation time, ease of genetic manipulation, and suitability for large‑scale modifier screens that could identify pathways modulating FARS2 deficiency severity. For example, suppressor or enhancer screens could reveal interacting genes involved in mitochondrial translation, quality control, or stress responses, potentially pointing to novel therapeutic targets. While the fly nervous system and musculature differ from humans, the conservation of mitochondrial function and the presence of seizure‑like behaviors and locomotor assays make Drosophila an invaluable platform for mechanistic and therapeutic discovery in mt‑aaRS disorders.\[18\]

### 15.4 Model limitations and applications

Each model system has **limitations** that must be recognized when extrapolating to human disease. Mouse models, while physiologically closest to humans, can exhibit species‑specific differences in neurological development and seizure thresholds, and embryonic lethality necessitates conditional strategies that may not fully mimic the human temporal pattern of FARS2 deficiency.\[10\]\[12\] Zebrafish lack a fully homologous corticospinal system, and Drosophila, as an invertebrate, has a simpler nervous system and different organ structure, potentially limiting the direct translation of some findings.\[10\]\[12\]\[18\] Nonetheless, the convergence of results across species—neuronal apoptosis, locomotor deficits, seizures, and combined OXPHOS deficiency—strongly supports the centrality of mitochondrial translation failure in FARS2 deficiency.

Applications of these models include **pathway dissection**, variant functional validation, and **preclinical therapy testing**. For instance, testing whether mitochondrial‑targeted antioxidants or mitophagy enhancers can ameliorate neuronal apoptosis or cardiomyopathy in Fars2‑deficient mice and zebrafish could yield candidate therapies for human COXPD14.\[10\]\[12\]\[17\] Similarly, expression of human FARS2 variants in Drosophila or zebrafish provides a rapid readout of pathogenicity that can inform clinical interpretation of VUS in patients.\[18\] As genetic therapeutics advance, these models will be essential for evaluating **gene replacement** or **RNA‑based therapies** in vivo before translation to human trials.

## Conclusion

Combined oxidative phosphorylation defect type 14 (MONDO:0013986, OMIM:614946) is a rare, autosomal recessive mitochondrial disease caused by biallelic pathogenic variants in **FARS2**, encoding the mitochondrial phenylalanyl‑tRNA synthetase (mtPheRS).\[1\]\[5\]\[7\] The disorder exemplifies how a primary defect in mitochondrial translation can produce a broad phenotypic spectrum, from catastrophic infantile‑onset epileptic encephalopathy with lactic acidosis and early death, through later‑onset hereditary spastic paraplegia (SPG77), to juvenile or adult‑onset refractory epilepsy and cardiomyopathy.\[5\]\[9\]\[11\]\[12\]\[17\] At the mechanistic core lies impaired aminoacylation of mitochondrial tRNA\(^\text{Phe}\), leading to deficient synthesis of mtDNA‑encoded respiratory chain subunits, combined oxidative phosphorylation deficiency, bioenergetic failure, and selective vulnerability of high‑energy–demand tissues such as cortex, corticospinal tracts, and myocardium.\[13\]\[14\]\[15\]\[18\]

Clinically, approximately 70% of individuals manifest neonatal or early‑infantile onset of refractory seizures, profound developmental delay, hypotonia, microcephaly, and lactic acidosis, with high mortality in early childhood, while about 30% present in early childhood with progressive spastic paraplegia, milder intellectual disability, and longer survival.\[5\]\[9\]\[13\]\[19\] Additional phenotypes, including juvenile/adult‑onset epileptic encephalopathy and cardiomyopathy, broaden this spectrum and underscore the pleiotropic impact of FARS2 deficiency.\[4\]\[12\]\[17\] Diagnosis relies on recognition of these clinical patterns, biochemical evidence of lactic acidosis and combined OXPHOS deficiency, characteristic neuroimaging features, and, most definitively, molecular identification of biallelic pathogenic FARS2 variants through exome or panel‑based sequencing.\[2\]\[4\]\[11\]\[13\]\[15\]

There is currently no disease‑modifying therapy; management is supportive and multidisciplinary, focusing on seizure control with antiseizure medications, nutritional and respiratory support, spasticity management, orthopedic interventions, and rehabilitative therapies.\[11\]\[13\]\[15\]\[19\] Genetic counseling, carrier testing, and reproductive options, including preimplantation genetic testing and prenatal diagnosis, constitute the main avenues for primary prevention at the family level.\[5\]\[9\]\[13\] Prognosis varies by phenotype, with early‑onset encephalopathy associated with high mortality and late‑onset spastic paraplegia associated with chronic disability but near‑normal life expectancy.\[5\]\[9\]\[13\]\[19\] Age of onset, specific FARS2 variants, presence of cardiomyopathy, and severity of lactic acidosis are key prognostic indicators.\[13\]\[14\]\[17\]

Experimental models in mice, zebrafish, and Drosophila convincingly recapitulate human FARS2 deficiency phenotypes, demonstrating that Fars2 loss causes neuronal apoptosis, cortical atrophy, locomotor deficits, seizures, and cardiomyopathy through disruption of mitochondrial translation and respiratory chain function.\[10\]\[12\]\[17\]\[18\] These models provide powerful platforms for elucidating detailed molecular pathways, validating novel variants, and testing candidate therapies that might enhance mitochondrial function, promote mitophagy, or restore mtPheRS activity. As genomic sequencing becomes more widespread, more patients with FARS2 deficiency will be identified, including milder and atypical cases, offering opportunities to refine genotype–phenotype correlations and to develop evidence‑based management guidelines.

Future directions in research on combined oxidative phosphorylation defect type 14 include comprehensive natural history studies; development of standardized outcome measures and quality‑of‑life assessments; identification of prognostic biomarkers integrating genetic, biochemical, imaging, and functional data; and exploration of targeted therapeutics such as gene replacement or small molecules that rescue residual mtPheRS function. The convergence of insights from human clinical data, cellular assays, and cross‑species models offers a robust foundation for these efforts. Ultimately, advancing our understanding of FARS2 deficiency will not only benefit patients with COXPD14 and SPG77 but also illuminate fundamental principles of mitochondrial translation and its role in neurodevelopmental and neurodegenerative disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 10 |
| Terms whose name was checked | 27 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000057` (1 mention) - the report calls it "red blood cell precursors"; CL calls it **fibroblast**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0002609` (obsolete neuron of cerebral cortex) (2 mentions) - replaced by `CL:0010012`
- `GO:0070997` (obsolete neuron death) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0004826` (1 mention) - the report calls it "phenylalanyl‑tRNA ligase activity"; GO calls it **phenylalanine-tRNA ligase activity**, and lists "phenylalanyl-tRNA ligase activity" among its other names
- `GO:0022900` (1 mention) - the report calls it "respiratory electron transport chain"; GO calls it **electron transport chain**
- `GO:0000422` (1 mention) - the report calls it "mitophagy"; GO calls it **autophagy of mitochondrion**, and lists "mitophagy" among its other names
- `GO:0007005` (2 mentions) - the report calls it "mitochondrial organization"; GO calls it **mitochondrion organization**, and lists "mitochondrial organization" among its other names
- `CL:0002609` (2 mentions) - the report calls it "cortical neurons", "cortical neuron"; CL calls it **obsolete neuron of cerebral cortex**, and lists "cortical neuron" among its other names
- `CL:0000746` (3 mentions) - the report calls it "cardiomyocytes"; CL calls it **cardiac muscle cell**, and lists "cardiomyocyte" among its other names
- `CL:0000187` (3 mentions) - the report calls it "skeletal muscle cells", "myofibers"; CL calls it **muscle cell**, and lists "muscle fiber" among its other names
- `GO:0070997` (1 mention) - the report calls it "neuron death"; GO calls it **obsolete neuron death**, and lists "neuron cell death" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0002609` - called "cortical neurons", "cortical neuron"
- `CL:0000187` - called "skeletal muscle cells", "myofibers"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `LOINC`, `Taxon`.