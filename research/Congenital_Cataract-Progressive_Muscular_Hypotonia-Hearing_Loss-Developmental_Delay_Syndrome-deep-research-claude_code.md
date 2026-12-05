---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:01:59.565349'
end_time: '2026-12-04T14:08:17.869218'
duration_seconds: 378.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Cataract-Progressive Muscular Hypotonia-Hearing Loss-Developmental
    Delay Syndrome
  mondo_id: MONDO:0013116
  category: Mendelian
  causal_genes: GFER
  omim_id: OMIM:613076
  synonyms: congenital cataract-progressive muscular hypotonia-deafness-developmental
    delay syndrome; myopathy, mitochondrial progressive, with congenital cataract
    and developmental delay
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 13
  num_turns: 22
  total_cost_usd: 1.220569845
  session_id: d9e1801e-c79c-4911-ab4e-3d3bff0f7793
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 42
  retrieval_calls: 40
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23186364
  relevance_assessed: 22
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 36
  not_found: 0
  obsolete: 1
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 11
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013116
    reported_labels:
    - MONDO
    ontology_label: congenital cataract-progressive muscular hypotonia-hearing loss-developmental
      delay syndrome
  labels_variant: 6
  obsolete_terms:
  - term_id: GO:0000002
    ontology_label: obsolete mitochondrial genome maintenance
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Cataract-Progressive Muscular Hypotonia-Hearing Loss-Developmental Delay Syndrome
- **MONDO ID:** MONDO:0013116 (if available)
- **Causal gene(s):** GFER
- **OMIM:** OMIM:613076
- **Synonyms:** congenital cataract-progressive muscular hypotonia-deafness-developmental delay syndrome; myopathy, mitochondrial progressive, with congenital cataract and developmental delay
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Cataract-Progressive Muscular Hypotonia-Hearing Loss-Developmental Delay Syndrome** covering all of the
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

I can't reach PubMed and OMIM directly through the proxy, so I'm gathering sources with web search instead.

I have enough sources now and am writing the report.

# Congenital cataract-progressive muscular hypotonia-hearing loss-developmental delay syndrome (GFER-related mitochondrial disease): research report

**Scope and limits.** This report covers MONDO:0013116 / OMIM:613076, the autosomal recessive mitochondrial disease caused by biallelic variants in **GFER**. GFER is also called ALR (augmenter of liver regeneration) or Erv1 homolog. Direct access to PubMed, OMIM, PMC, ClinVar and HAL was blocked by the network proxy in this session. Sources were retrieved instead through the Europe PMC REST API, which gave titles, PMIDs and abstract excerpts, and through web search snippets.

- Text inside "quotation marks" is an exact abstract sentence retrieved this session.
- Some mechanistic details (ESC, HSC and R194H biophysics) came only through a summarizing fetch and are marked **[unverified-verbatim]**.
- Items I could not retrieve are marked **not retrieved**.

---

## 1. Disease information

**Overview.** This is an ultra-rare, infantile-onset mitochondrial myopathy and encephalomyopathy. It is caused by biallelic variants in **GFER**, a FAD-dependent sulfhydryl oxidase of the mitochondrial intermembrane space (IMS) disulfide relay. The first description was 3 siblings of a consanguineous Moroccan family with:
- congenital cataract
- progressive muscular hypotonia and myopathy
- sensorineural hearing loss
- developmental delay
- partial combined respiratory-chain deficiency

The key sentence from that paper is: "Using homozygosity mapping, we discovered that a mutation in the GFER gene causes an infantile mitochondrial disorder." (Di Fonzo et al., *Am J Hum Genet* 2009;84:594–604, **PMID 19409522**). Orphanet describes it as a rare genetic mitochondrial myopathy with early cataracts, muscle weakness and hypotonia mainly of the lower limbs, sensorineural hearing loss, global developmental delay and lactic acidosis, with reduced complex I, II and IV activity on muscle biopsy (Orphanet ORPHA:330054, via search snippet, https://www.orpha.net).

**Identifiers**

| System | ID | Status |
|---|---|---|
| MONDO | MONDO:0013116 | given |
| OMIM | 613076, "Myopathy, mitochondrial progressive, with congenital cataract and developmental delay" (MPMCD) | confirmed via KEGG/search |
| Orphanet | ORPHA:330054 | search snippet |
| KEGG Disease | H02684 (https://www.kegg.jp/entry/H02684) | retrieved |
| MedGen | C2751320 | search result URL |
| Gene | GFER (OMIM 600924 / HGNC:4236) | from memory, **not verified this session** |
| ICD-10 / ICD-11 / MeSH | No disease-specific code retrieved. Probably falls under mitochondrial-disorder codes such as ICD-10-CM E88.4x | **not verified** |

**Synonyms:** MPMCD; myopathy, mitochondrial progressive, with congenital cataract and developmental delay; mitochondrial complex deficiency and myopathy with cataract (a ClinVar condition name); GFER-related mitochondrial encephalomyopathy; "GFER syndrome" (Wikipedia, https://en.wikipedia.org/wiki/GFER_syndrome).

**Source of data:** The knowledge is aggregated from individual case reports. There are about 4 families and 8 patients up to 2017 (PMID 28155230), plus later single cases. There are no registries or EHR cohorts.

---

## 2. Etiology

- **Cause:** Germline biallelic (homozygous or compound heterozygous) GFER loss-of-function or hypomorphic variants. The effect is a defect in oxidative folding and import of IMS proteins, which leads to combined OXPHOS deficiency (PMID 19409522; PMID 23186364).
- **Genetic risk factors:**
  - Parental consanguinity (the index family was "born to consanguineous Moroccan parents", PMID 28155230 abstract via search).
  - Carrier status of both parents.
  - There are no susceptibility loci or GWAS signals, and no modifier genes have been identified.
- **Environmental risk factors:** None known. The disease is fully genetic.
- **Protective factors:** None reported, genetic or environmental.
- **Gene–environment interactions:** None described for patients.
  - In rats, bisphenol-A was reported to impair GFER-mediated mitochondrial protein import in the hippocampus (PMID 33878312, title only) and the DRP1–GFER axis (PMID 35612786, title only). This is model-organism evidence with no established relevance to the human disease.

---

## 3. Phenotypes

The frequencies below are qualitative and come from about 8 to 10 reported patients (PMIDs 19409522, 26018198, 28155230; the Sanchez-Marco 2022 case).

| Phenotype | HPO (suggested) | Onset | Course | Frequency / notes |
|---|---|---|---|---|
| Congenital or early bilateral cataract | HP:0000519 Congenital cataract | Congenital to infancy; bilateral cataract at 4 months in the 2022 case | Static; surgical | Near-universal (core feature in all series) |
| Muscular hypotonia, progressive, lower-limb predominant | HP:0001252; HP:0003323 Progressive muscle weakness | Infancy | Progressive | Core feature |
| Mitochondrial myopathy | HP:0003737 | Infancy | Progressive | Core feature (PMID 19409522) |
| Sensorineural hearing loss | HP:0000407 | Childhood | Variable | Frequent but not universal ("sometimes hearing loss", Wikipedia) |
| Global developmental delay / regression | HP:0001263; HP:0002376 | Infancy | Progressive; "profound and rapid global regression" in the 2022 case | Frequent |
| Lactic acidosis | HP:0003128 | Infancy | Episodic or persistent | Frequent (PMID 28155230; PMID 26018198) |
| Combined respiratory chain deficiency (complexes I, II, IV) | HP:0200125 Mitochondrial respiratory chain defects | — | — | Muscle and fibroblasts (PMID 19409522) |
| Multiple mtDNA deletions in muscle | HP:0003689 (Multiple mitochondrial DNA deletions) | Accumulate with age | Progressive | PMID 19409522 |
| Respiratory insufficiency | HP:0002093 | Childhood to adolescence | Progressive | PMID 26018198 |
| Adrenal insufficiency | HP:0000846 | Childhood to adolescence | Chronic | 1 patient (PMID 26018198) |
| Peripheral neuropathy (myelinated and unmyelinated fiber loss) | HP:0009830 | Childhood | Progressive | 1 patient (Sanchez-Marco 2022) |
| Encephalopathy | HP:0001298 | Infancy | Progressive | "encephalomyopathy" (PMID 28155230) |

**Quality of life:** No EQ-5D, SF-36 or PROMIS data exist. The impact is inferred to be severe, from visual impairment, motor disability, hearing loss, intellectual disability, ventilatory support needs and early death.

---

## 4. Genetic and molecular information

**Causal gene.** GFER (growth factor, augmenter of liver regeneration; Erv1-like) is on chromosome 16p13.3. Its product is a homodimeric FAD-dependent thiol oxidase in the IMS that reoxidizes MIA40 (CHCHD4) and passes electrons to cytochrome c (PMID 21383138; Banci et al., PNAS 2011, summary). Human ALR "controls mitochondrial biogenesis of human MIA40" (PMID 23186364, title), and "the sulfhydryl oxidases ALR/Erv1 were found to be involved in the mitochondrial localization of human MIA40" (PMID 23186364).

**Reported and classified variants** (ClinVar via search snippets; ClinVar Miner lists about 10 GFER variants for this condition, https://clinvarminer.genetics.utah.edu):

| Variant | Type | Class / evidence |
|---|---|---|
| c.581G>A, p.Arg194His | Missense | Pathogenic (3 ClinVar submissions). Homozygous in the Moroccan family (PMID 19409522). In trans with Q125X (PMID 26018198). Yeast equivalent erv1 R182H |
| c.373C>T, p.Gln125Ter | Nonsense | Compound heterozygous with R194H: "Compound heterozygous GFER mutations c.373C>T (Q125X) and c.581G>A (R194 H) were recently discovered in this patient." (PMID 26018198) |
| c.566C>G, p.Ser189Ter | Nonsense, last exon (NMD not predicted) | Pathogenic (LabCorp submission) |
| c.575A>G, p.Asp192Gly | Missense | Pathogenic (Genomics England pilot, no assertion criteria) |
| c.199del, p.Arg67fs | Frameshift | Likely pathogenic |
| c.258+1G>A | Canonical splice | Likely pathogenic, needs RNA confirmation |
| p.Arg196Cys, p.Arg194Cys, p.Asp94Asn | Missense | Listed in ClinVar Miner; classifications not retrieved |

The specific compound heterozygous variants of the 2 new Nambot patients (PMID 28155230) were **not retrieved**. Neither was the novel variant in the 2022 case.

- **Allele frequency:** gnomAD data were **not retrieved**. All pathogenic alleles are presumed very rare.
- **Origin:** Germline. There is no somatic relevance.
- **Functional consequence:** Partial loss of function or hypomorphism.
  - R194H "has minimal effect on the enzyme activity using model and physiological substrates". It instead reduces protein stability, increases conformational flexibility (TROSY-HSQC NMR) and speeds FAD loss (Daithankar et al., *Biochemistry* 2010, **PMID 20593814** [unverified-verbatim, numbers unverified]).
  - In cells, the disease substitution reduces MIA40 accumulation in mitochondria (PMID 23186364, paraphrase).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. One study describes MALAT1/EZH2-mediated repression of the GFER promoter in hepatocytes (PMID 36406327, title only), but this is not linked to the disease.

---

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious triggers have been reported. Intercurrent illness as a trigger of decompensation is plausible, as in other mitochondrial diseases, but has not been documented for GFER.

---

## 6. Mechanism and pathophysiology

**Ordered causal chain**

1. Biallelic GFER variants (missense such as R194H, or truncating) **lead to** reduced levels or stability of ALR protein in the IMS. This is demonstrated biophysically for R194H (PMID 20593814) and through impaired import and stability (PMID 23186364).
2. Reduced ALR **results in** impaired reoxidation of MIA40/CHCHD4. It also reduces MIA40 accumulation in mitochondria. This is demonstrated in cells (PMID 23186364), and the mechanistic basis is PMID 21383138.
3. A weaker MIA40–ALR disulfide relay **leads to** reduced import and oxidative folding of cysteine-rich IMS proteins. These include the twin CX9C and CX3C proteins, COX assembly factors and small TIMs. Patient cells showed reduced cysteine-rich protein content and an enlarged IMS (PMID 19409522, via search summary).
   - **Branch A:** Defective COX biogenesis **results in** complex IV deficiency. This is reproduced by yeast erv1(R182H): "the Saccharomyces cerevisiae erv1(R182H) mutant strain reproduced the complex IV activity defect" (PMID 19409522).
   - **Branch B:** IMS proteostasis failure **leads to** mtDNA instability, with accumulating multiple mtDNA deletions. This was seen in patient muscle and yeast (PMID 19409522). The exact link is **inferred**: it is not known which IMS client affects mtDNA maintenance.
   - **Branch C (inferred, from models):** ALR also stabilizes CPOX (heme biosynthesis): "We show that ALR-mediated disulfide bond formation is crucial for maintaining CPOX stability in the IMS." (Racho et al., *Sci Adv* 2026, **PMID 42467788**). ALR also regulates mitochondrial dynamics through Drp1 (PMID 20581476 [unverified-verbatim]) and iron/ABCB8 transport (PMID 33835027, title). The relevance of each to patient pathology is unproven.
4. Combined OXPHOS deficiency (complexes I, II and IV) **results in** an energy deficit and lactic acidosis, demonstrated in muscle and fibroblasts (PMID 19409522).
5. The energy deficit in high-demand post-mitotic tissues **leads to**:
   - progressive mitochondrial myopathy and hypotonia, then respiratory insufficiency;
   - neurodegeneration: encephalopathy, developmental delay and regression, peripheral neuropathy;
   - cochlear dysfunction causing sensorineural hearing loss (inferred);
   - lens defects causing congenital cataract (mechanism unknown; redox and oxidative-stress involvement inferred);
   - adrenal insufficiency in one case (mechanism inferred: steroidogenesis is mitochondria-dependent).

**Checklist of categories**
- **Pathways:** Mitochondrial protein import into the IMS (MIA pathway); oxidative protein folding; respiratory electron transport. GFER is annotated in Reactome under "Mitochondrial protein import" (not verified this session).
- **Suggested GO terms:**
  - Processes: GO:0045041 protein import into mitochondrial intermembrane space; GO:0016972 thiol oxidase activity (MF); GO:0033108 mitochondrial respiratory chain complex assembly; GO:0008535 respiratory chain complex IV assembly; GO:0006119 oxidative phosphorylation; GO:0000002 mitochondrial genome maintenance; GO:0071949 FAD binding (MF).
  - Cellular component: GO:0005758 mitochondrial intermembrane space.
- **Protein dysfunction:** Destabilization and loss of FAD rather than loss of catalysis (R194H). Truncation for nonsense alleles.
- **Metabolic:** Lactic acidosis; reduced ATP. Heme biosynthesis effects are possible (model data only).
- **Immune:** None described.
- **Tissue damage:** Muscle fiber atrophy with relative sparing of type 1 fibers; depletion of myelinated and unmyelinated nerve fibers (2022 neuropathology case, via search snippet). Mitochondrial ultrastructural changes in muscle (PMID 19409522).
- **Omics, single-cell, spatial and CRISPR screens:** No patient datasets retrieved.
- **Cell types (CL):** CL:0000188 skeletal muscle cell; CL:0000540 neuron; CL:0011020 lens fiber cell / CL:0002224 lens epithelial cell (inferred); CL:0000589 cochlear hair cell (inferred); CL:0000057 fibroblast (diagnostic tissue).

---

## 7. Anatomical structures affected

- **Primary:**
  - skeletal muscle (UBERON:0001134)
  - eye lens (UBERON:0000965), bilateral
  - brain/CNS (UBERON:0000955)
  - inner ear/cochlea (UBERON:0001844)
- **Secondary:**
  - peripheral nerve (UBERON:0001021)
  - adrenal gland (UBERON:0002369), 1 case
  - respiratory muscles/diaphragm (UBERON:0001103), causing respiratory failure
- **Subcellular:**
  - mitochondrial intermembrane space (GO:0005758)
  - mitochondrial inner membrane and respiratory chain complexes (GO:0005743)
  - mitochondrial nucleoid / mtDNA
- **Lateralization:** Bilateral and symmetric (cataracts, hearing loss, myopathy).

---

## 8. Temporal development

- **Onset:** Congenital or neonatal to early infancy (Orphanet: neonatal/infancy). Cataracts are congenital or present by about 4 months.
- **Pattern:** Insidious, chronic and progressive. A "profound and rapid global regression" occurred in the 2022 case.
- **Stages:** No formal staging exists. The observed sequence is congenital cataract and hypotonia, then motor delay and regression, then respiratory and bulbar failure in severe cases.
- **Duration:** Lifelong. There is no remission.
- **Course and variability:** One patient lived to at least 19 years (PMID 26018198). The 2022 patient died at 10 years.
- **Critical periods:** Early cataract surgery is needed to prevent amblyopia, a general pediatric-ophthalmology principle not GFER-specific evidence. Hearing amplification should start early.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (OMIM 613076; Orphanet; PanelApp "BIALLELIC").
- **Penetrance:** Presumed complete for biallelic pathogenic genotypes. Expressivity is variable: hearing loss is inconsistent, and adrenal insufficiency and neuropathy appear in single cases.
- **Anticipation and germline mosaicism:** None reported.
- **Founder effect:** None established. R194H recurs, homozygous in the Moroccan family and heterozygous in a US patient, which may suggest a recurrent allele.
- **Consanguinity:** Present in the index family.
- **Epidemiology:** Prevalence is unknown (Orphanet: "not available"). Fewer than about 12 patients have been published: 8 cases from 4 families by 2017 (PMID 28155230), plus the 2022 case. Families are Moroccan, North American and European (French and international data sharing; UK). The sex ratio is not determinable from the data.
- **Carrier frequency:** Not retrieved from gnomAD.

---

## 10. Diagnostics

- **Laboratory:** Elevated blood and CSF lactate and lactate/pyruvate ratio. Urine organic acids and plasma amino acids (alanine) as mitochondrial screens. Adrenal axis testing (ACTH, cortisol) given the reported adrenal insufficiency (PMID 26018198).
- **Muscle biopsy:**
  - reduced complex I, II and IV activity (PMID 19409522; Orphanet);
  - fiber atrophy with type 1 sparing (2022 case);
  - COX histochemistry and electron microscopy (enlarged IMS was reported in patient cells);
  - long-range PCR or NGS for **multiple mtDNA deletions** (PMID 19409522).
- **Fibroblasts:** Respiratory chain enzymology; reduced cysteine-rich IMS proteins.
- **Other tests:** Slit-lamp exam; audiology (ABR/OAE); brain MRI and MR spectroscopy (lactate peak), though specific GFER MRI findings were **not retrieved**; EMG/NCS for neuropathy; respiratory function.
- **Genetic testing:**
  - **WES or WGS is the practical first-tier test.** All post-2009 diagnoses came from exome or genome sequencing: "Whole exome sequencing was performed as part of a 'diagnostic odyssey'" (PMID 28155230, via search), and WGS solved the 2022 case.
  - GFER is on Genomics England PanelApp panels "Possible mitochondrial disorder – nuclear genes" and "Congenital muscular dystrophy and congenital myopathy" (https://panelapp.genomicsengland.co.uk/panels/539/gene/GFER/).
  - mtDNA testing shows secondary multiple deletions, which point to a nuclear mtDNA-maintenance or IMS defect.
  - CMA and karyotype are not informative unless deletions are suspected.
  - Reverse phenotyping and data sharing (GeneMatcher-type) were key in PMID 28155230.
- **Clinical criteria:** No standardized criteria. General mitochondrial disease criteria (e.g., Bernier or Nijmegen scores) may apply (not retrieved).
- **Differential diagnosis:**
  - Sengers syndrome (AGK): congenital cataract with mitochondrial myopathy, but with hypertrophic cardiomyopathy.
  - Other mtDNA-maintenance disorders with multiple deletions (POLG, TWNK).
  - CHCHD4 deficiency: same pathway, with biallelic variants and combined OXPHOS defect (PMID 41981912, 2026).
  - Marinesco–Sjögren syndrome (SIL1): cataract, myopathy, ataxia.
  - Congenital cataract-facial dysmorphism-neuropathy (CTDP1).
  - Congenital myopathies.
- **Screening:** No newborn screening. Cascade carrier testing is possible in families.

---

## 11. Outcome and prognosis

- **Survival:** No survival statistics exist. Outcomes include death at 10 years from rapid regression (Sanchez-Marco 2022) and survival to at least 19 years with respiratory insufficiency (PMID 26018198). Orphanet and KEGG give no life expectancy.
- **Morbidity:** Severe motor disability, visual impairment despite surgery, hearing impairment, intellectual disability, ventilatory dependence, and endocrine failure (adrenal).
- **Complications:** Respiratory failure; lactic acidosis crises; adrenal crisis; feeding problems (inferred).
- **Prognostic factors and biomarkers:** None established. Accumulation of mtDNA deletions over time (PMID 19409522) is consistent with progression.

---

## 12. Treatment

There is no disease-specific or curative therapy (Wikipedia, uncited; no trials found). Management is supportive and follows general mitochondrial-disease standards.

| Intervention | NCIT (suggested) | Notes |
|---|---|---|
| Cataract extraction ± IOL | NCIT: Cataract Extraction (C51702, ID not verified) | Standard for congenital cataract |
| Hearing aids / cochlear implant | Hearing aid; Cochlear implantation | For SNHL |
| Physical, occupational and speech therapy | NCIT: Physical Therapy (C15722, not verified) | Supportive |
| Respiratory support (NIV, tracheostomy) | Non-invasive ventilation | For respiratory insufficiency (PMID 26018198 case) |
| Glucocorticoid replacement (hydrocortisone) | Hydrocortisone | When adrenal insufficiency is present (PMID 26018198) |
| "Mitochondrial cocktail" (CoQ10, riboflavin, L-carnitine, antioxidants) | Coenzyme Q10; Riboflavin; Levocarnitine | Empirical; **no GFER-specific efficacy data** |

- **Lactic acidosis:** Bicarbonate or citrate in crises. Avoid mitochondrially toxic drugs such as valproate (general mitochondrial guidance, not GFER-specific evidence retrieved).
- **Pharmacogenomics:** None.
- **Gene, cell and RNA therapies:** None reported. No ClinicalTrials.gov entries were found for GFER.
- **Experimental compounds:** Small-molecule MitoBlock inhibitors of ALR exist as tool compounds (PMID 38256258, title), but they inhibit rather than restore ALR.

---

## 13. Prevention

- **Primary:** Genetic counseling. The recurrence risk is 25% for carrier parents. Carrier testing of relatives, prenatal diagnosis and PGT-M are possible once familial variants are known.
- **Secondary:** Early ophthalmology and audiology review in at-risk siblings, and early molecular diagnosis by WES/WGS.
- **Tertiary:** Surveillance for respiratory insufficiency and adrenal insufficiency (PMID 26018198 explicitly recommends awareness of adrenal insufficiency in mitochondrial disease). Avoid metabolic stressors and keep up standard immunizations.
- **Public health and environmental:** Not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** No GFER disease has been reported in animals (OMIA not searched successfully: **not retrieved**).
- **Orthologs:**
  - mouse *Gfer* (NCBI Gene 11692; Taxon 10090)
  - rat *Gfer* (RGD 62137; Taxon 10116)
  - zebrafish *alr/gfer* (Taxon 7955)
  - yeast *ERV1* (Taxon 4932)
- **Conservation:** Human ALR complements yeast Erv1 in IMS protein biogenesis (PMID 23186364). The disease residue is conserved (human R194 corresponds to yeast R182; PMID 19409522).
- **Zoonotic potential:** None.

---

## 15. Model organisms

| Model | Findings | Recapitulation |
|---|---|---|
| *S. cerevisiae* erv1(R182H) | Reproduces the complex IV defect and mtDNA instability (PMID 19409522) | Good for the core biochemical defect |
| Human cell lines (ALR depletion or disease mutant) | Reduced MIA40 mitochondrial localization (PMID 23186364) | Mechanistic |
| Mouse *Gfer* null (Gfer<tm1(KOMP)Mbp>, MGI:4456605) | Database summary lists embryonic lethality (QIAGEN/MGI summary, not a primary paper) | Too severe; shows the gene is essential |
| Mouse ESC knockdown | Gfer is needed for ESC survival and pluripotency and for mitochondrial morphology via Drp1 (Todd et al., *Autophagy* 2010, PMID 20581476 [unverified-verbatim]) | Cellular |
| Mouse HSCs | Gfer restricts HSC proliferation via p27kip1/Jab1 (PMID 21346186; PMID 21636978 [unverified-verbatim]) | Not disease-relevant |
| Liver-specific ALR knockout mouse (Gandhi lab) | At 2 weeks: low ATP, reduced respiration, oxidative stress, steatosis, swollen mitochondria with abnormal cristae. Later fibrosis and HCC (PMC4802363; PMID 30540918; PMID 32031683, title) | Shows tissue mitochondrial dysfunction; no muscle, lens or ear phenotype |
| Rat Gfer knockdown | "reduced the compensatory hepatocellular proliferation triggered by surgery" (PMID 24880092) | Liver only |
| Zebrafish *alr* morphants | "Knockdown of alr through morpholino antisense oligonucleotide (MO) leads to suppression of liver outgrowth." (PMID 22292055) | No myopathy or cataract data |

**Limitations:**
- No mouse model carries a patient allele.
- No muscle-, lens- or cochlea-specific knockout has been reported.
- Patient-derived iPSC models were **not retrieved**.

**Useful resources:** MGI, IMPC/KOMP, ZFIN, SGD, RGD.

---

## Key references (retrieved this session)
- Di Fonzo A et al. *Am J Hum Genet* 2009;84(5):594–604. **PMID 19409522**
- Calderwood L et al. *J Child Neurol* 2016;31(2):190–194. **PMID 26018198**
- Nambot S et al. *Clin Genet* 2017;92(2):188–198. **PMID 28155230**
- Sanchez-Marco et al. Severe congenital myopathy and neuropathy with congenital cataracts due to GFER variant: a neuropathological study. *J Pediatr Neurol* (online 2022; print 2024;22:50–55). DOI 10.1055/s-0042-1749671. PMID not retrieved.
- Daithankar VN et al. *Biochemistry* 2010. **PMID 20593814**
- Banci L et al. *PNAS* 2011. **PMID 21383138**
- Sztolsztener ME et al. *Traffic* 2013. **PMID 23186364**
- Todd LR et al. *Autophagy* 2010. **PMID 20581476**
- Teng EC et al. *Mol Biol Cell* 2011. **PMID 21346186**
- Sankar U, Means AR. *Cell Cycle* 2011. **PMID 21636978**
- Li Y et al. *PLoS One* 2012. **PMID 22292055**
- Francavilla A et al. *Int J Biochem Cell Biol* 2014. **PMID 24880092**
- Racho J et al. *Sci Adv* 2026. **PMID 42467788**
- Liver ALR knockout mouse: PMC4802363 (PMID not retrieved); PMID 30540918; PMID 32031683
- KEGG H02684: https://www.kegg.jp/entry/H02684
- ClinVar Miner (GFER): https://clinvarminer.genetics.utah.edu/variants-by-condition/Congenital%20cataract-progressive%20muscular%20hypotonia-hearing%20loss-developmental%20delay%20syndrome/gene/GFER
- PanelApp GFER: https://panelapp.genomicsengland.co.uk/panels/539/gene/GFER/
- Wikipedia "GFER syndrome", used only as a weak secondary source: https://en.wikipedia.org/wiki/GFER_syndrome

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23186364` *(abstract only)*: "controls mitochondrial biogenesis of human MIA40"
  - closest text in source: "In addition, the sulfhydryl oxidases ALR/Erv1 were found to be involved in the mitochondrial localization of human MIA40"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 4 |
| Terms whose name was checked | 18 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013116` (2 mentions) - the report calls it "MONDO"; MONDO calls it **congenital cataract-progressive muscular hypotonia-hearing loss-developmental delay syndrome**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0000002` (obsolete mitochondrial genome maintenance) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0009830` (1 mention) - the report calls it "Peripheral neuropathy (myelinated and unmyelinated fiber loss)"; HP calls it **Peripheral neuropathy**
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `UBERON:0000955` (1 mention) - the report calls it "brain/CNS"; UBERON calls it **brain**
- `UBERON:0001844` (1 mention) - the report calls it "inner ear/cochlea"; UBERON calls it **cochlea**
- `UBERON:0001103` (1 mention) - the report calls it "respiratory muscles/diaphragm"; UBERON calls it **diaphragm**, and lists "diaphragm muscle" among its other names
- `GO:0005743` (1 mention) - the report calls it "mitochondrial inner membrane and respiratory chain complexes"; GO calls it **mitochondrial inner membrane**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.