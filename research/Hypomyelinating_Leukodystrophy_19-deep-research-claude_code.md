---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:49:08.211788'
end_time: '2026-12-05T01:53:16.992441'
duration_seconds: 248.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 19
  mondo_id: MONDO:0032871
  category: Mendelian
  causal_genes: TMEM63A
  omim_id: OMIM:618688
  synonyms: HLD19; transient infantile hypomyelinating leukodystrophy 19; infantile-onset
    transient hypomyelination; TMEM63A-related hypomyelinating leukodystrophy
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
  web_search_requests: 22
  num_turns: 31
  total_cost_usd: 1.42196828
  session_id: 000e3863-e490-45bd-9d6e-2fbc3cd55bb0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 45
  retrieval_calls: 43
  assistant_text_blocks: 8
citation_count: 24
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 20
  on_topic: 11
  off_topic: 2
  off_topic_references:
  - PMID:30382938
  - PMID:37543036
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 4
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0032871
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 19, transient infantile
  - term_id: CL:0000129
    reported_labels:
    - expression only
    ontology_label: microglial cell
  - term_id: UBERON:0002336
    reported_labels:
    - mouse
    ontology_label: corpus callosum
  labels_variant: 3
  unresolvable_prefixes:
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 19
- **MONDO ID:** MONDO:0032871 (if available)
- **Causal gene(s):** TMEM63A
- **OMIM:** OMIM:618688
- **Synonyms:** HLD19; transient infantile hypomyelinating leukodystrophy 19; infantile-onset transient hypomyelination; TMEM63A-related hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 19** covering all of the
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

The server redirected to the PMC host for the same article, so I'll fetch that address.

I could not read the article. The PMC address returned a browser verification page instead of the paper.

**Result for https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11120763/**
- The server returned a 301 redirect to https://pmc.ncbi.nlm.nih.gov/articles/PMC11120763/.
- The redirect target returned HTTP 200, but the body was only a "Checking your browser - reCAPTCHA" interstitial (about 176 characters). It contained no article text.

**Not reported, because the page was not read:**
- Title, PMID, DOI, authors, and abstract
- Patient clinical details (age, sex, signs, MRI, outcome)
- Variant HGVS notation and inheritance
- Summary or table of previously reported TMEM63A/HLD19 patients
- Haploinsufficiency vs dominant-negative discussion and gnomAD pLI/LOEUF values
- Reference list entries on TMEM63A patients

The challenge is a bot check, and I did not try to get around it. Retrying the same URL would most likely return the same page. If you can open the article in a browser, or send its abstract or full text, I can analyze that. The Genes 2024 article's DOI or PMID would also let you check the paper through another route.

Final URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC11120763/

Still collecting sources. PMC blocked the bot, so I'm finding the 2024 case report on the publisher's site.

I could read two of the four sources in full. The Springer article redirected to a login page, and bioRxiv returned HTTP 403, so items 1 and 3 are unanswered.

**1) Neuroscience Bulletin 2024, Tmem63a knockout mice: not retrieved**
- https://link.springer.com/article/10.1007/s12264-024-01338-4 redirected (HTTP 303) to https://idp.springer.com/authorize?response_type=cookie&client_id=springerlink&redirect_uri=https%3A%2F%2Flink.springer.com%2Farticle%2F10.1007%2Fs12264-024-01338-4. That is a Springer login page, so I did not follow it.
- Nothing about the article's authors, abstract, allele, timing, regions, behavior, rescue, or variants is available to me from this URL.
- Sending the same URL again would most likely hit the same redirect.

**2) Halford et al., PNAS 2025: details from ZFIN (https://zfin.org/ZDB-PUB-250724-3)**
- **Title:** "TMEM63A, associated with hypomyelinating leukodystrophies, is an evolutionarily conserved regulator of myelination"
- **Authors:** Halford, J., Senatore, A.J., Berryman, S., Muñoz, A., Semidey, D., Doan, R.A., Coombs, A.M., Noimany, B., Emberley, K., Emery, B., Monk, K.R., Murthy, S.E.
- **Journal:** Proceedings of the National Academy of Sciences of the United States of America, 122: e2507354122
- **Year:** 2025
- **PMID:** 40694323
- **DOI:** 10.1073/pnas.2507354122 (from the ZFIN full-text link)
- **Keywords:** TMEM63A, leukodystrophies, mechanosensitive ion channels, myelin, oligodendrocytes
- **Abstract (ZFIN copy, verbatim in part):** The paper reports that TMEM63A is a major regulator of oligodendrocyte-dependent myelination. It says that "In mouse and zebrafish, Tmem63a inactivation led to early deficits in myelination, recapitulating the HLD19 phenotype." It adds that "OL-specific conditional mouse knockouts of Tmem63a exhibited transient reductions in myelin." The abstract states that "TMEM63A is present at the plasma membrane and on lysosomes and modulates myelin production in the presence of mechanical cues." It also reports that "HLD19-associated TMEM63A variants from patients blocked trafficking to cell membrane."
- **Mouse and zebrafish details:** The abstract does not give the alleles, exact timepoints such as P14 or P28, brain regions, behavioral tests, or rescue experiments. The A632T variant is not mentioned in the abstract. The full text is needed for those details, and I did not fetch it.
- **Lysosome localization:** The abstract says TMEM63A is present on lysosomes as well as the plasma membrane.
- **Note:** The abstract's wording on patient variants is "blocked trafficking to cell membrane." I could not confirm which specific variants were tested.

**3) bioRxiv 10.1101/2024.12.27.630433: not retrieved**
- https://www.biorxiv.org/content/10.1101/2024.12.27.630433v1 returned HTTP 403 Forbidden. The PDF URL was not attempted, since the instructions say not to retry or try variants after a permanent error.
- Nothing about this preprint is available to me. It may be the same work as item 2, but I cannot confirm that.

**4) Neuron paper on TMEM63A in oligodendrocytes: partial, from a secondary article**
- The Transmitter article (https://www.thetransmitter.org/myelin/oligodendrocytes-need-mechanical-cues-to-myelinate-axons-correctly/), by Calli McMurray, was published 11 February 2026. It covers the paper, which it describes as published in Neuron "last month."
- **Primary paper:** First author Dereddi et al. (the article gives only this name). The article links the DOI 10.1016/j.neuron.2025.11.009. The Neuron paper's full title and full author list are not in what I read. The DKFZ record was not fetched.
- **Year:** The DOI suggests 2025, but the article's figure caption says "Neuron 2026." The year is unclear.
- **Lab:** Amit Agarwal's group at Heidelberg University, per the article.
- **Key findings, as reported by The Transmitter:**
  - TMEM63A is the most abundant mechanosensor in mature oligodendrocytes.
  - Knocking out TMEM63A delays and alters myelination. Knockout mice have less myelin in the motor cortex and corpus callosum during the first few weeks of life. Myelin levels catch up by 5 weeks of age.
  - Knockout cells deposit a uniform amount of myelin rather than scaling sheath thickness and length to axon size. Agarwal's quote: "The geometry is completely messed up."
  - Knockout oligodendrocytes also myelinate axons smaller than 0.2 microns, which normally go unsheathed.
  - Poking cultured oligodendrocytes triggers calcium influx that does not occur without TMEM63A. In developing zebrafish, calcium activity within the myelin sheath is reduced in knockouts.
  - The authors hypothesize that larger axons stretch the cell processes more, opening TMEM63A channels and increasing calcium signaling.
- **Mouse model details:** Allele, exact timing beyond the "first few weeks" description, rescue experiments, behavior, and patient variants (such as A632T) are not reported in the article. Lysosome localization is not mentioned.
- The Transmitter article itself links the PNAS paper (item 2) as related work.

**Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC6848986/ (HTTP 200). The page was cut at about 40,000 of 76,000 characters. The rest came back only as a model-extracted summary, so sections 3 to 7 below rest on that summary, not on verbatim text. Where the summary conflicts with verbatim text, I say so.

**Reporting limit:** The source is non-preapproved, so I cannot reproduce the full abstract verbatim. Quotes are capped at 125 characters. Key sentences are quoted below and the rest is paraphrased. The full abstract is at the DOI.

**1. Citation and abstract**
- DOI: 10.1016/j.ajhg.2019.09.011. PMID 31587869, PMCID PMC6848986. Am J Hum Genet. 2019 Oct 3;105(5):996–1004. Received 2019 Jul 4, accepted 2019 Sep 9.
- Key abstract sentences, verbatim:
  - "Four unrelated individuals presented with congenital nystagmus, motor delay, and deficient myelination on serial scans in infancy"
  - "These variants were confirmed to have arisen de novo in three of the four individuals."
  - "Using patch clamp electrophysiology, we demonstrated that each of the modeled variants result in strongly attenuated stretch-activated currents"
  - "Unexpectedly, the clinical evolution of all four individuals has been surprisingly favorable"
  - "In the three individuals with follow-up scans after 4 years of age, the myelin deficit had almost completely resolved."
  - "Our results suggest a previously unappreciated role for mechanosensitive ion channels in myelin development."
- Paraphrase of the rest: the abstract introduces MA channels, says their role in human disease is poorly understood, and reports heterozygous missense TMEM63A variants causing an infantile disorder resembling a hypomyelinating leukodystrophy. The four patients were initially thought to have Pelizaeus-Merzbacher-like disease. All four variants lie in the pore-forming domain. TMEM63A is highly expressed in oligodendrocytes.

**2. The four patients (verbatim text and Table 1)**

| | Ind. 1 | Ind. 2 | Ind. 3 | Ind. 4 |
|---|---|---|---|---|
| Sex | Male | Male | Female | Male |
| Current age | 21 y | 18 y (text says 17 y) | 5 y | 4 y |
| Nystagmus onset | 14 days | 1 day | 10 days | 1 day |
| Nystagmus resolved | 5 y | 7 y | 12 mo | 14 mo |
| Walking without support | 20 mo | 17 mo | 26 mo | 36 mo |
| Language | Normal | Slightly delayed | Normal | Delayed |
| Myelin deficit on MRI | 9.5 mo | 21 d and 14 mo | 3 mo and 31 mo | 5 mo and 13 mo |
| Myelin normalized | 12 y | 8 y | Not available | 4 y |
| Myopia | Yes | Yes | No | Yes |

- **Variants (NM_014698.2):**
  - Ind. 1: c.1699G>A (p.Gly567Ser), de novo.
  - Ind. 2: c.1699G>A (p.Gly567Ser), paternally inherited. The father died; his childhood records are unavailable, and he is not known to have had nystagmus or delay. The text also notes the other family members who declined testing.
  - Ind. 3: c.1385T>A (p.Ile462Asn), de novo.
  - Ind. 4: c.503G>A (p.Gly168Glu), de novo.
  - Ind. 2 also had compound heterozygous SLC6A9 variants. These were tested in HEK293 glycine uptake assays and judged not pathogenic.
  - Ind. 4 also had a de novo GRIA1 variant, which the authors suspect may contribute to his more delayed milestones.
- **Inheritance:** Three of four de novo; the abstract confirms this. Ind. 2 inherited it from his father.
- **Presentation and course:**
  - Ind. 1: Pendular nystagmus at 2 weeks, later fast. Could not sit well at 8 months. Mild ataxia at 5 years. Optic atrophy by 16 years. Vertigo episode at 7 years, with normal CT and CSF. Crohn disease. Attends university without cognitive problems.
  - Ind. 2: Neonatal seizures on day 2 needing ventilation. Pendular nystagmus, hypotonia, and titubation at first clinic visit at 4 months. Mild gait and appendicular ataxia at 7 years. IQ 87 at 7 years with mild learning difficulties. Abnormal brainstem auditory evoked potentials (BAEP). Patent ductus arteriosus and hypospadia, both corrected.
  - Ind. 3: Head control delayed at 7 months. Developmental quotient 71 on Gesell at 7 months. Cognition relatively spared, attends regular preschool. Falls easily. Mild hypotonia at 7 months.
  - Ind. 4: Head control at 10 months, sitting at 16 months, standing at 24 months, walking at 36 months. Vision reduced at 6 months with myopia. Delayed visual evoked potentials and BAEP showing raised hearing thresholds. Gesell impairment in all domains at 6, 17, and 50 months, with later gains.
- **Cognition:** Ind. 1 has none. Ind. 2 has mild learning difficulties. Ind. 3 is relatively spared. Ind. 4 showed variable delay with improvement.
- **Serial MRI (verbatim):**
  - All four had absent myelin signal in the posterior limb of the internal capsule early on, and diffuse T2 hyperintensity of supra- and infratentorial white matter in infancy. The text says this was "indistinguishable from PMD" at the infantile stage.
  - Ind. 2 had his earliest scan at 3 weeks.
  - Myelination normalized in three of four individuals. The earliest was Ind. 4, by 4 years.
  - Ind. 3 had no follow-up imaging after 31 months.
  - Ind. 1 at 12 years still had mild T2 hyperintensity of the cerebellar white matter and middle cerebellar peduncles, which the authors call permanent.
- **Outcome at last follow-up:** Substantial improvement in all four. Nystagmus resolved in all four by 7 years, with optic atrophy in Ind. 1 at 16 years. Ind. 1 has mild residual ataxia. Ind. 2 has mild ataxia. Ind. 3 has unclear pronunciation. Ind. 4 has unclear pronunciation and bilateral Babinski signs.

**3. Functional assays (summary only, unverified)**
- Per the summary: HEK293T cells with PIEZO1 knockout, transfected with the variants in an IRES-mCherry vector. Patch clamp with negative pressure applied through the pipette.
- Wild-type TMEM63A gave stretch-activated currents. All three modeled variants gave strongly attenuated currents.
- Sample sizes per the summary: Gly168Glu n=7, Ile462Asn n=9, Gly567Ser n=7.
- Localization was not directly measured. The summary says the authors could not tell whether the defect was gating or trafficking.
- The abstract confirms the patch clamp result in general terms.

**4. gnomAD (verbatim, conflicts with summary)**
- The main text says the variants "are not present in the 1000 Genomes or gnomAD human population databases." The summary claimed gnomAD was not mentioned. The verbatim text overrides that.
- All variants were predicted damaging by SIFT, PolyPhen-2, MutationTaster, M-CAP, Condel and PROVEAN. The three residues are conserved across vertebrates.

**5. Differential diagnosis**
- Verbatim: PLP1 dosage was normal. Targeted NGS of 115 leukodystrophy genes (including GJC2) was normal. POLR3A and POLR3B were sequenced in Ind. 2 and were normal. Routine and metabolic tests were normal. PMD was suspected clinically.
- Summary only: the authors argue the later course was not compatible with PMD or AHDS (MCT8). They also mention CSF1R, TUBB4A, and TMEM106B as other heterozygous leukodystrophy genes.

**6. Mechanism**
- Summary only: the authors favor loss of function, with no dominant-negative testing. They note TMEM63A is more highly expressed in oligodendrocytes and microglia, and that TMEM63B and TMEM63C could compensate, which is untested. They say how the defect causes a transient myelin deficit is unclear.
- Verbatim: TMEM63A is a member of the OSCA/TMEM63 mechanically activated channel family. Neither it nor its two paralogs had been linked to human disease before this report.

**7. Animal data**
- Summary only: no animal experiments were done. The IMPC database reports gait abnormalities in a small proportion of Tmem63a-null mice.

**Discrepancies noted in the source**
- GRIA1 variant: text says c.1936G>A, Table 1 says c.936G>A.
- Figure 3 legend says Gly576, text says Gly567.
- Ind. 2 age: 17 y in text, 18 y in Table 1.
- The summary says two patients had intellectual disability. The verbatim text does not support that; it describes only mild learning difficulties in Ind. 2.

Final URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC6848986/

Waiting for the last batch of case-report fetches before I write the report.

## Results: only the WJGNet page (item 4) could be read

Items 1, 2, 3 and 5 failed, and item 4 was only partly usable. Retrying the failed URLs would fail the same way.

**Item 1, MDPI (https://www.mdpi.com/2073-4425/15/5/525):** HTTP 403 Forbidden. Permanent failure, so I did not retry. Nothing from this paper was obtained, including the patient, father, gnomAD and conclusion details.

**Item 2, bvsalud (https://pesquisa.bvsalud.org/portal/resource/fr/mdl-38951194):** HTTP 403 Forbidden. Permanent failure. No abstract, PMID or family data obtained. The WJGNet table does not list Gly553Asp; it lists Gly553Val only.

**Item 3, bvsalud (https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-34598833):** HTTP 403 Forbidden. Permanent failure. No abstract obtained. A secondary source (the WJGNet reference list, which came from the tool's summary portion and is unverified) gives:
- Title: "A novel de novo TMEM63A variant in a patient with severe hypomyelination and global developmental delay"
- Fukumura S, Hiraide T, Yamamoto A, et al. (7 authors), Brain Dev 2022;44:178-183
- DOI 10.1016/j.braindev.2021.09.006, PMID 34598833

**Item 5, Nature (https://www.nature.com/articles/s10038-021-00921-1):** The server returned a 303 redirect to an identity-provider login page (https://idp.nature.com/authorize?...). That is a different host, so I did not follow it. The DOI matches the WJGNet reference list entry for Tonduti S et al. (J Hum Genet 2021;66:1035-1037), titled "Spinal cord involvement and paroxysmal events in 'Infantile Onset Transient Hypomyelination' due to TMEM63A mutation", PMID 33785861. That is from the unverified summary portion, not from the Nature page itself.

**Item 4, WJGNet (https://www.wjgnet.com/2219-2808/full/v15/i2/117629.htm), read successfully:**

- **Citation (verbatim section):** Chanvanichtrakool M, Kulsirichawaroj P, Jaito W, Pho-Iam T, Kamolvisit W, Likasitwattanakul S. "Novel TMEM63A mutation associated with transient hypomyelination of infancy - lessons from a previously negative whole-exome sequencing case: Three case reports." World J Clin Pediatr 2026; 15(2): 117629. Published online June 9, 2026. PMID 42220953. DOI 10.5409/wjcp.v15.i2.117629.
- **Variant:** c.146G>T, p.Gly49Val (NM_014698.3), novel, heterozygous. Classified as likely pathogenic under ACMG: PM2 (absent from population databases), PP1_moderate (segregation), PP3 (SIFT deleterious, AlphaMissense 0.96), PP4.
- **Abstract (verbatim parts):** 3 related individuals with early-infancy nystagmus, hypotonia and delayed motor milestones. Brain MRI showed diffuse hypomyelination, then progressive improvement and normalization of myelination on serial imaging. Initial trio WES was nondiagnostic. Reanalysis, prompted by new affected relatives and broader HPO terms, found the variant, which segregated in multiple affected members. Conclusion: the series "expands the clinical and genetic spectrum of TMEM63A-related HLD-19" and supports incomplete penetrance.
- **Affected children:**
  - III-2 (girl): nystagmus from 2 weeks, hypotonia, head control at 5 months. Nystagmus resolved by 24 months. Walked at 17 months. Persistent esotropia. Follow-up MRI at 17 and 40 months showed age-appropriate myelination.
  - III-3 (girl, cousin of III-2): nystagmus and head titubation from 20 days. Nystagmus resolved by 15 months. Walked at 16 months. Esotropia. MRI at 4 months showed hypomyelination; at 15 months, normalized.
  - III-4 (boy, brother of III-3): nystagmus at 2 months, hypotonia, poor head control. Nystagmus resolved by 8 months. Walked at 14 months. No MRI.
- **Maternal relatives:** The maternal grandmother (I-2) and mother (II-2) had nystagmus and hypotonia in infancy. The mother of III-3 (II-3) carries the variant but was unaffected, which the authors cite as evidence of incomplete penetrance. All three adults completed higher education with normal intellect.
- **Literature count:** The text says "only 8 cases of HLD-19 have been reported in the literature." With the 3 present-series patients, Table 1 lists 11 individuals.
- **Table 1 (verbatim, but the flattened markdown makes column alignment inferred, so verify against the paper):** The 8 literature cases are listed below by variant. Study attribution is only clear for some columns.

| Lit. # | Variant | Sex | Inheritance | Onset | Nystagmus resolved | Development | Other features |
|---|---|---|---|---|---|---|---|
| 1 | c.1699G>A p.Gly567Ser | M | De novo | 2 wk | 5 yr | Age-appropriate; walked 20 mo | Optic atrophy, myopia, Crohn disease |
| 2 | c.1699G>A p.Gly567Ser | M | Paternal | 1 d | 7 yr | Slight language delay; walked 17 mo | Seizure, learning disability, mild myopia, PDA, hypospadias |
| 3 | c.1385T>A p.Ile462Asn | F | De novo | 10 d | 12 mo | Age-appropriate; walked 26 mo | None listed |
| 4 | c.503G>A p.Gly168Glu | M | De novo | 1 d | 14 mo | Language delay; walked 36 mo | Myopia |
| 5 | c.1675T>C p.Tyr559His | F | De novo | 1 d | Not available | Delay at 13 mo | Paroxysmal eyelid twitching, spinal cord involvement |
| 6 | c.1658G>T p.Gly553Val | F | De novo | 1 d | Not available | Severe delay; not walking | Seizure |
| 7 | c.33-2A>G (p.?) | F | Paternal | Not available | Not available | Delay | Dysmorphic facial features |
| 8 | c.220A>T p.Arg74* | M | Paternal | Not available | Not available | Delay; walked 18 mo | Dysmorphic facial features |

- The columns are headed Yan 2019, Tonduti 2021, Fukumura 2022, Gerik-Celebi 2023 and Siori 2024. The Gly553Val row appears to be Fukumura 2022 and the Arg74* row appears to be Siori 2024, consistent with the secondary reference list. Attribution of the other rows is unclear.
- Present-series variant (all 3 children and 2 of the 3 adults, with the mother of III-3 carrying it without disease): c.146G>T p.Gly49Val, maternal inheritance.
- **Reference-list caveat:** The tool's summary portion says the verbatim text stopped partway through the reference list. That summary also says the page lacked the title, abstract and case details. That is wrong; those sections are in the verbatim text I read above. Its PMIDs and DOIs for references 6-10 come only from the summary and are unverified.

**Not obtained:** Items 1, 2, 3 and 5 are unread, so the gnomAD frequency, the MDPI case table and conclusion, the Japanese family details, and the Nature paper's abstract are all unknown to me. The Siori 2024 paper's details (Genes 2024;15:525, DOI 10.3390/genes15050525, PMID 38790154) come only from the unverified summary portion.

# Hypomyelinating Leukodystrophy 19 (HLD19; MONDO:0032871; OMIM #618688): research report

**Scope:** This report covers transient infantile hypomyelinating leukodystrophy 19, caused by heterozygous variants in **TMEM63A** (HGNC:29118; NCBI Gene 9725; OMIM gene *618685; chromosome 1q42.12). TMEM63A encodes a stretch- or mechanically-activated cation channel in the OSCA/TMEM63 family. All findings below follow that MONDO ID and gene. Disorders in other genes with similar names, and the TMEM63B epileptic encephalopathy, are not covered except as context.

**Evidence limits:**
- I read the full text only for Yan et al. 2019 (PMID 31587869) and Chanvanichtrakool et al. 2026 (PMID 42220953).
- Other papers come from abstracts, database records or secondary summaries. PMC, MDPI, Springer, bioRxiv and Nature pages blocked automated access, so details from those papers are marked where they rest on secondary text.
- I had no PubMed API access. Some PMIDs could not be retrieved and are marked "PMID not retrieved".
- HPO, GO, CL, UBERON and NCIT term IDs are **suggested mappings that I did not check against the ontologies in this session**. Verify them before loading.

---

## 1. Disease information

**Overview.** MedGen record 1684698 (which takes its text from OMIM) defines the disease as follows: *"Transient infantile hypomyelinating leukodystrophy-19 (HLD19) is a disorder characterized by onset of transient neurologic abnormalities in early infancy"* (https://www.ncbi.nlm.nih.gov/medgen/1684698). The record then says, in paraphrase:
- Symptoms resolve within the first or second decade.
- Patients present in the newborn period or early infancy with nystagmus and motor deficits, plus marked hypomyelination on brain imaging.
- Both the neurologic and the imaging abnormalities resolve during childhood.
- Most patients have normal cognition. Some keep gait ataxia, unclear speech or mild cognitive impairment.

The founding paper is Yan et al., *Am J Hum Genet* 2019;105:996–1004 (PMID 31587869; DOI 10.1016/j.ajhg.2019.09.011). Quotes from its abstract:
- *"Four unrelated individuals presented with congenital nystagmus, motor delay, and deficient myelination on serial scans in infancy"*
- *"Unexpectedly, the clinical evolution of all four individuals has been surprisingly favorable"*
- *"In the three individuals with follow-up scans after 4 years of age, the myelin deficit had almost completely resolved."*

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0032871 | MedGen 1684698 |
| OMIM | #618688 (phenotype); *618685 (gene) | MedGen; Atlas of Genetics and Cytogenetics in Oncology (gene) |
| UMLS CUI | C5231463 | MedGen |
| MedGen | 1684698 | — |
| LOVD disease | #06061 | https://databases.lovd.nl/shared/diseases/06061 |
| Orphanet | **Not found.** MedGen lists no ORPHA code. HLD19 may sit under a broader Orphanet hypomyelinating leukodystrophy grouping, but I could not confirm this. | — |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. Generic leukodystrophy codes (ICD-10 E75.2x range) would apply. I did not verify them here. | — |

**Synonyms:** HLD19; "Leukodystrophy, hypomyelinating, 19, transient infantile" (MedGen); "infantile onset transient hypomyelination" (Tonduti et al. 2021, PMID 33785861); "transient hypomyelination of infancy" (Chanvanichtrakool et al. 2026, PMID 42220953); TMEM63A-related hypomyelinating leukodystrophy.

**Type of evidence:** All knowledge comes from individual case reports and small family series, about 12–15 published individuals. No registries or EHR cohorts exist.

---

## 2. Etiology

**Cause.** The disease is caused by heterozygous (monoallelic) germline variants in TMEM63A:
- Mostly missense variants in the pore-forming transmembrane region, usually de novo (PMID 31587869).
- Some variants are inherited, including familial cases with incomplete penetrance (PMID 38951194; PMID 42220953).
- One inherited nonsense variant has been proposed as causal, but the link is tentative (Siori et al., *Genes* 2024;15:525).

**Genetic risk factors.** Only the TMEM63A variants themselves (see §4). No GWAS loci, susceptibility alleles or modifier genes are known.
- In Yan et al., Individual 4 also carried a de novo *GRIA1* variant. The authors suspected it might add to his more delayed milestones. This is a possible case-specific modifier and is unproven (PMID 31587869).
- Individual 2 had compound heterozygous *SLC6A9* variants. These were tested and judged not pathogenic (PMID 31587869).

**Environmental risk factors, protective factors and gene–environment interactions:** none reported. Penetrance is incomplete in the Thai and Japanese families. No factor explaining non-penetrance has been identified (PMID 42220953).

---

## 3. Phenotypes

The table pools data from:
- Yan 2019: n=4 (PMID 31587869)
- Tonduti 2021: n=1 (PMID 33785861)
- Fukumura 2022: n=1 (PMID 34598833)
- The Neuroscience Bulletin 2024 Chinese case: n=1 (DOI 10.1007/s12264-024-01338-4)
- The Japanese three-generation family, 2024 (PMID 38951194)
- Siori 2024: n=1
- Chanvanichtrakool 2026: 3 affected children plus 2 affected adults (PMID 42220953)

Chanvanichtrakool et al. counted *"only 8 cases of HLD-19"* in the literature before their series. Frequencies below are approximate counts across reported cases. Suggested HPO IDs are unverified.

| Phenotype | Suggested HPO | Type | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|---|
| Congenital/early nystagmus, often pendular | HP:0000639 Nystagmus; HP:0012043 Pendular nystagmus | Sign | Day 1 to 2 months | Resolves at 8 months to 7 years | Nearly all; 4/4 in Yan; 3/3 children in the Thai family | 31587869; 42220953 |
| CNS hypomyelination / delayed myelination | HP:0003429 CNS hypomyelination; HP:0002188 Delayed CNS myelination; HP:0002415 Leukodystrophy | Imaging | Infancy (first scan at 3 weeks) | Normalizes, by 4 years at the earliest; severe in Fukumura | All imaged cases | 31587869; 42220953; 34598833 |
| Hypotonia | HP:0001290 Generalized hypotonia | Sign | Infancy | Improves | Most | 31587869; 42220953; 38951194 |
| Poor head control / delayed motor milestones | HP:0002421 Poor head control; HP:0031936 Delayed ability to walk | Sign | Infancy | Walking at 14–36 months; one child never walked (Fukumura) | Most | 31587869; 42220953 |
| Head titubation | HP:0002599 | Sign | Infancy | Transient | Several (Yan Ind. 2; Thai III-3) | 31587869; 42220953 |
| Ataxia (gait/appendicular), dysmetria, intention tremor | HP:0001251; HP:0001310; HP:0002080 | Sign | Childhood | Mild and may persist | ~2/4 in Yan | 31587869; MedGen |
| Speech/language delay, unclear pronunciation | HP:0000750 Delayed speech and language development | Sign | Childhood | Mild | ~2/4 in Yan | 31587869 |
| Mild learning difficulty / mild cognitive impairment | HP:0001328 Specific learning disability | Behavioral/cognitive | Childhood | Mild (IQ 87 in one case) | Minority | 31587869 |
| Severe global developmental delay, absent speech | HP:0001263 Global developmental delay | Sign | Infancy | Severe and non-resolving | 1 case (p.Gly553Val) | 34598833 |
| Seizures (neonatal; daily autonomic seizures) | HP:0001250 Seizure | Sign | Neonatal / infancy | Variable | 2 cases | 31587869; 34598833 |
| Paroxysmal unilateral eyelid twitching | (no exact term) | Sign | Infancy | Episodic | 1 case | 33785861 |
| Spinal cord signal abnormality on MRI | HP:0002143 Abnormality of the spinal cord | Imaging | Infancy | Unknown | 1 case | 33785861 |
| Myopia | HP:0000545 | Sign | Childhood | Persistent | 3/4 in Yan | 31587869 |
| Optic atrophy | HP:0000648 | Sign | Adolescence (age 16) | Persistent | 1 case | 31587869 |
| Esotropia | HP:0000565 | Sign | Childhood | Persistent | 2/3 Thai children | 42220953 |
| Extensor plantar response (Babinski) | HP:0003487 | Sign | Childhood | Persistent | 1 case | 31587869 |
| Abnormal BAEP/VEP | HP:0011925 Abnormal brainstem auditory evoked potentials (suggested) | Laboratory/electrophysiology | Infancy | — | 2/4 in Yan | 31587869 |
| Swallowing difficulty | HP:0002015 Dysphagia | Sign | From birth | — | Japanese proband | 38951194 |
| Dysmorphic facial features | HP:0001999 | Sign | — | — | 2 cases (splice and nonsense variants; uncertain) | 42220953 Table 1 |

Incidental findings, possibly unrelated: hypospadias and patent ductus arteriosus (Yan Ind. 2, both on MedGen's feature list), and Crohn disease (Yan Ind. 1).

**Quality of life:** No EQ-5D, SF-36 or other formal QoL data exist. Function in the reported cases:
- Yan Ind. 1 attends university.
- In the Thai family, all three affected adults *"completed higher education with normal intellect"* (PMID 42220953).
- At the severe end, the Fukumura patient had severe disability (PMID 34598833).

---

## 4. Genetic and molecular information

**Gene:** *TMEM63A*, transmembrane protein 63A.
- Identifiers: HGNC:29118; NCBI Gene 9725; Ensembl ENSG00000196187.
- Location: 1q42.12, minus strand, GRCh38 chr1:225,840,556–225,882,380 (NCBI Gene; MGI).
- Alias: KIAA0792.
- Protein: 11 transmembrane domains (NCBI Gene summary).
- Function: a member of the OSCA/TMEM63 family of mechanically activated channels (Murthy et al., *eLife* 2018;7:e41844, PMID 30382938). Mammalian TMEM63 proteins are *"monomeric high-threshold mechanosensitive ion channels"* (Zheng et al., *Neuron* 2023, PMID 37543036). In a cryo-EM structure of hTMEM63A (Zhang et al., *Nat Commun* 2023;14:3943; PDB 8GRS), a lipid-like density plugs the cytosolic side of the pore (PMID not retrieved).

**Reported variants** (NM_014698; all germline and heterozygous):

| Variant | Type | Inheritance | Phenotype / notes | Ref |
|---|---|---|---|---|
| c.503G>A p.Gly168Glu | Missense | De novo | Classic transient; slowest milestones (walked at 36 months) | 31587869 |
| c.1385T>A p.Ile462Asn | Missense | De novo | Classic | 31587869 |
| c.1699G>A p.Gly567Ser | Missense, recurrent | De novo (Ind. 1); paternal (Ind. 2; father deceased, phenotype unknown) | Classic; mild residual ataxia | 31587869 |
| c.1675T>C p.Tyr559His | Missense | De novo | Paroxysmal eyelid twitching; spinal cord involvement | 33785861 (via the Table 1 of PMID 42220953) |
| c.1658G>T p.Gly553Val | Missense; conserved pore-lining glycine | De novo | **Severe**: hypomyelination unchanged at 4 years, absent speech, seizures | 34598833 |
| c.1658G>A p.Gly553Asp | Missense | Familial, three generations | Severe infantile hypomyelination with a favorable adult outcome | 38951194 |
| c.1894G>A p.Ala632Thr | Missense | De novo | 7-year-old boy with hypomyelination; loss of function in a Ca²⁺ influx assay | Neurosci Bull 2024, DOI 10.1007/s12264-024-01338-4 (PMID not retrieved) |
| c.146G>T p.Gly49Val | Missense | Maternal; incomplete penetrance | Classic transient. Likely pathogenic under ACMG: PM2, PP1_moderate, PP3 (AlphaMissense 0.96), PP4 | 42220953 |
| c.33-2A>G | Canonical splice-acceptor | Paternal | Developmental delay, dysmorphic features. Listed in the Table 1 of PMID 42220953, attributed to "Gerik-Celebi 2023". **I could not find the primary paper.** | 42220953 (secondary) |
| c.220A>T p.Arg74* | Nonsense | Paternal | 8.5-year-old boy; no early MRI. The authors framed the causal link as a question. | Siori et al., *Genes* 2024;15:525 (DOI 10.3390/genes15050525; PMID 38790154 from secondary text only, not verified) |

**Variant classification and frequency.**
- Yan et al. state that the variants *"are not present in the 1000 Genomes or gnomAD"*. All were predicted damaging by SIFT, PolyPhen-2, MutationTaster, M-CAP, Condel and PROVEAN, and the affected residues are conserved across vertebrates (PMID 31587869).
- UniProt lists p.Gly553Val (VAR_090279) as pathogenic/likely pathogenic for HLD19 (https://web.expasy.org/variant_pages/VAR_090279.html).
- I could not retrieve ClinVar or ClinVar Miner listings (proxy refusal) or gnomAD constraint values (pLI/LOEUF).

**Functional consequence.** The evidence points to **loss of function**. Whether missense variants also act as dominant negatives has not been tested.
- **Electrophysiology:** In PIEZO1-knockout HEK293T cells, the three modeled patient variants gave *"strongly attenuated stretch-activated currents"* (PMID 31587869).
- **Ca²⁺ influx:** p.Ala632Thr was loss of function in a Ca²⁺ influx assay and failed to rescue knockout OPCs (Neurosci Bull 2024).
- **Trafficking:** *"HLD19-associated TMEM63A variants from patients blocked trafficking to cell membrane"* (Halford et al., *PNAS* 2025;122:e2507354122, PMID 40694323).
- **Open question:** The inherited nonsense and splice variants, together with incomplete penetrance, suggest haploinsufficiency may be enough in some cases. This conflicts with the lack of an obvious phenotype in heterozygous knockout mice (not reported) and needs resolution. *(This is an inference.)*

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported. I found no DECIPHER or CNV data specific to HLD19.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributors are reported. The disease is purely genetic. Not applicable.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous *TMEM63A* variant, usually a de novo missense change in the pore-forming transmembrane domain (PMID 31587869), **results in** a TMEM63A channel that conducts poorly or traffics poorly to the plasma membrane. Shown in cells: attenuated stretch-activated currents (PMID 31587869) and blocked surface trafficking (PMID 40694323).
2. Loss of surface TMEM63A in oligodendrocyte-lineage cells **leads to** loss of mechanically and osmotically evoked Ca²⁺ influx.
   - Shown in cultured oligodendrocytes: loss of hypo-osmolarity-induced Ca²⁺ influx (Neurosci Bull 2024) and loss of poke- or stretch-evoked Ca²⁺ influx.
   - Shown in zebrafish: reduced Ca²⁺ activity in myelin sheaths (Dereddi et al., *Neuron* 2026;114:699–723, DOI 10.1016/j.neuron.2025.11.009; PMID not retrieved).
3. Reduced Ca²⁺ signaling **leads to** two parallel effects:
   - **3a. Delayed OPC-to-oligodendrocyte differentiation.** Shown: *Tmem63a⁻/⁻* OPCs differentiate slowly in culture, and wild-type TMEM63A rescues them but the A632T variant does not (Neurosci Bull 2024).
   - **3b. Failure to scale sheath growth to axon calibre.** Shown in mouse and zebrafish: Ca²⁺ signals *"calibrate myelin sheath growth via MYO5A-dependent Mbp mRNA targeting"*. The result is shorter, thinner sheaths on large axons, ectopic myelination of axons under 0.2 µm, and more sheath retraction (Dereddi et al., Neuron 2026). Whether this applies in human patients is **inferred**.
4. Steps 3a and 3b **result in** a global early deficit of CNS myelin. In patients this shows as diffuse T2 white-matter hyperintensity and absent myelin signal in the posterior limb of the internal capsule, *"indistinguishable from PMD"* in infancy (PMID 31587869). In mice it shows as hypomyelination at P14 (Neurosci Bull 2024) and transient myelin reduction in oligodendrocyte-specific conditional knockouts (PMID 40694323).
5. Hypomyelination of visual, cerebellar and motor pathways **leads to** nystagmus, hypotonia, titubation, ataxia and motor delay. This link is **inferred**, by analogy with other hypomyelinating leukodystrophies.
6. Myelination later recovers, by P28 in mice and by about 5 weeks for gross myelin (Neurosci Bull 2024; Dereddi 2026), and by roughly 4–12 years in humans (PMID 31587869). This **leads to** clinical improvement.
   - Why recovery happens is **unknown**. Proposals include compensation by the paralogs TMEM63B/C (raised by Yan et al., untested) or TMEM63A-independent differentiation cues.
   - **Branch:** Some cases are severe and do not resolve, notably p.Gly553Val (PMID 34598833). This suggests that some variants have more damaging effects, possibly dominant-negative or channel-altering. That is **speculative**.
   - **Residual branch:** Some sheath-geometry abnormalities persist after gross myelin recovers in mice (Dereddi thesis). This may underlie the persistent mild ataxia, optic atrophy and residual cerebellar white-matter T2 signal in some patients. That link is **inferred**.
7. **Separate lysosomal branch**, whose relevance to HLD19 is not established:
   - TMEM63A also sits on lysosomes (PMID 40694323; NCBI Gene).
   - Drosophila TMEM63 and mouse TMEM63A are *"lysosomal mechanosensory ion channels"* (Li et al., *Nat Cell Biol* 2024;26:393–403, PMID 38388853).
   - A 2026 *J Cell Biol* study describes TMEM63A as protecting lysosomes against mechanical rupture ("mechanoresilience"; PMID not retrieved).
   - How much lysosomal dysfunction contributes to the myelin phenotype is unknown.

### Checklist categories

- **Biochemical defect:** an ion channel defect, specifically loss of a stretch- or mechano-gated non-selective cation channel. **No enzyme deficiency and no metabolic biomarker** has been identified.
- **Immune involvement:** none described. Yan et al. noted high expression in microglia (PMID 31587869), but no role has been studied.
- **Tissue damage:** this is primarily hypomyelination, meaning delayed formation. Demyelination or degeneration has not been shown.
- **Omics:** Dereddi et al. used transcriptomics and found Tmem63a to be the most abundant mechanosensor in mature oligodendrocytes (The Transmitter, 11 Feb 2026). I found no patient-derived omics, single-cell or spatial data, and no CRISPR screens.

**Suggested GO terms (unverified):** central nervous system myelination GO:0022010; oligodendrocyte differentiation GO:0048709; mechanosensitive monoatomic cation channel activity GO:0008381; detection of mechanical stimulus GO:0050982; calcium ion transmembrane transport GO:0070588; mRNA localization (to the myelin sheath); lysosomal membrane GO:0005765; plasma membrane GO:0005886.

**Suggested CL terms (unverified):** oligodendrocyte CL:0000128; oligodendrocyte precursor cell CL:0002453; microglial cell CL:0000129 (expression only).

---

## 7. Anatomical structures affected

- **Organ and system:** the brain is the primary organ, within the central nervous system. The eye is affected secondarily (myopia, optic atrophy, esotropia). The spinal cord was involved in one case (PMID 33785861).
- **Tissue:** CNS white matter, both supratentorial and infratentorial (PMID 31587869).
- **Cells:** oligodendrocytes and OPCs, as above.
- **Subcellular:** plasma membrane and lysosomal membrane (PMID 40694323), and the nascent myelin sheath (Dereddi 2026).
- **Specific sites, with suggested and unverified UBERON terms:**
  - cerebral white matter UBERON:0002316
  - posterior limb of the internal capsule (within UBERON:0001887, internal capsule)
  - cerebellar white matter
  - middle cerebellar peduncle UBERON:0002152
  - corpus callosum UBERON:0002336 (mouse)
  - motor cortex (mouse)
  - optic nerve (optic atrophy)
  - spinal cord UBERON:0002240
- **Lateralization:** diffuse and bilateral, symmetric white-matter involvement. The eyelid twitching in the Tonduti case was unilateral.

---

## 8. Temporal development

- **Onset:** congenital or neonatal. Nystagmus appears between day 1 and 2 months (PMID 31587869; 42220953). Onset is insidious, with no acute events apart from neonatal seizures in one case.
- **Course:** improvement over time, which is the reverse of most leukodystrophies.
  - Nystagmus resolved by 12 months to 7 years in Yan et al., and by 8–24 months in the Thai children.
  - Independent walking came at 14–36 months.
  - MRI myelination normalized by 4 years (earliest) to 12 years (Yan). In the Thai children it was normal by 15–40 months.
  - Yan Ind. 1 had permanent mild cerebellar white-matter T2 signal (PMID 31587869).
- **Duration:** for most patients the disease is self-limited in childhood, with mild residual deficits in some. For the severe minority it is chronic and non-resolving (PMID 34598833).
- **Critical period:** infancy, while myelination is actively forming. In mice the deficit is greatest around P14 and recovers by P28 to 5 weeks.
- **Remission:** spontaneous. No treatment is involved.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (LOVD; PMID 42220953). Most cases are de novo. Inherited cases come through a parent with a mild or resolved phenotype.
- **Penetrance:** incomplete. In the Thai family, a carrier mother (II-3) had no symptoms (PMID 42220953). The Japanese family spanned three generations (PMID 38951194).
- **Expressivity:** highly variable. It ranges from asymptomatic carriers, through transient nystagmus only, to severe non-resolving hypomyelination with epilepsy.
- **Anticipation and mosaicism:** none reported. Germline mosaicism has not been documented. Parental testing should still consider it, which is a general principle for de novo dominant disorders.
- **Consanguinity:** not relevant to a dominant disorder.
- **Founder effects:** none known. p.Gly567Ser recurred in two unrelated individuals (PMID 31587869).
- **Epidemiology:** no prevalence or incidence data. Around 15 individuals are reported worldwide.
- **Populations:** European/Dutch-Chinese cohort (Yan), Italian (Tonduti), Japanese (Fukumura; 2024 family), Chinese (Neurosci Bull 2024), Thai (2026).
- **Sex ratio:** roughly equal among reported cases.

---

## 10. Diagnostics

- **Imaging, the key test:**
  - Brain MRI in infancy shows diffuse T2 hyperintensity of supra- and infratentorial white matter, with absent myelin in the posterior limb of the internal capsule, mimicking Pelizaeus–Merzbacher disease (PMID 31587869).
  - Serial MRI showing myelin catching up is a key distinguishing feature.
  - Spinal cord MRI may be abnormal (PMID 33785861).
- **Electrophysiology:** BAEP and VEP may be abnormal (PMID 31587869). EEG is needed when seizures are present.
- **Laboratory:** routine and metabolic tests are normal (PMID 31587869). There are no biomarkers.
- **Genetic testing:**
  - Use exome or genome sequencing, or a leukodystrophy panel that includes *TMEM63A*.
  - Exclude *PLP1* duplication first by MLPA or CMA. Yan et al. found normal PLP1 dosage and a normal 115-gene panel (PMID 31587869).
  - Reanalysis matters: the Thai diagnosis came only after re-reading a negative trio exome, prompted by newly recognized affected relatives and refined HPO terms (PMID 42220953). Older panels may not include TMEM63A.
- **Differential diagnosis:**
  - PMD (*PLP1*), the main mimic early on.
  - Pelizaeus–Merzbacher-like disease (*GJC2*).
  - *POLR3A/POLR3B* leukodystrophy, which Siori et al. note is the most frequent cause of infantile transient hypomyelination.
  - Allan–Herndon–Dudley syndrome (*SLC16A2*).
  - *TUBB4A*-related hypomyelination.
  - Other HLDs.
  - The features that point to HLD19 are the favorable course with improving nystagmus and myelin, and possibly eyelid twitching or spinal cord involvement (PMID 33785861).
- **Standardized criteria and screening:** none exist. There is no newborn or carrier screening.

---

## 11. Outcome and prognosis

- **Survival:** No deaths attributable to the disease have been reported. Adult carriers in the Japanese and Thai families have normal adult lives (PMID 38951194; 42220953).
- **Morbidity:** Most patients make a near-complete recovery. Possible long-term problems are:
  - mild ataxia
  - unclear speech
  - myopia or optic atrophy
  - esotropia
  - mild learning difficulty (PMID 31587869)
- **Severe outlier:** p.Gly553Val caused severe global delay and seizures, with MRI unchanged at 4 years (PMID 34598833).
- **Prognostic factors:** There are no established prognostic factors. The variant may matter, since a different substitution at the same residue (Gly553Asp) gave a favorable outcome (PMID 38951194). Additional variants elsewhere in the genome may also play a role (e.g., *GRIA1*, PMID 31587869).
- **QoL instruments:** none have been used.

---

## 12. Treatment

- **No disease-specific pharmacotherapy, gene therapy, or clinical trials.** I found no NCT entries for TMEM63A or HLD19.
- **Supportive care:** physiotherapy, occupational therapy and speech therapy; ophthalmologic care (refraction, strabismus); antiseizure medication when needed. This is standard leukodystrophy care inferred for HLD19; there are no HLD19-specific studies.
- **Suggested NCIT terms (unverified):** Physical Therapy; Occupational Therapy; Speech Therapy; Anticonvulsant.
- **Experimental direction, preclinical only:** lentiviral re-expression of wild-type TMEM63A rescued myelination in *Tmem63a⁻/⁻* mice (Neurosci Bull 2024). There is no clinical translation, and the self-resolving course reduces the need for one.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- Primary prevention is not applicable. There are no vaccines and no environmental measures.
- **Genetic counseling:**
  - Recurrence risk is low for de novo cases, but germline mosaicism cannot be excluded.
  - Recurrence risk is 50% for each child of a carrier parent, with incomplete penetrance and variable expressivity (PMID 42220953).
  - Cascade testing of relatives is reasonable.
  - Prenatal testing or PGT is technically possible for a known familial variant. Counseling should reflect the usually favorable prognosis.
- **Tertiary prevention:** monitor vision, refraction and seizures, and give developmental support.

---

## 14. Other species and natural disease

- No naturally occurring animal disease has been reported. I found no OMIA entry.
- **Orthologs:**
  - mouse *Tmem63a*, MGI:2384789 (Mus musculus, NCBITaxon:10090)
  - zebrafish *tmem63a*, ZFIN (Danio rerio, NCBITaxon:7955)
  - Drosophila *Tmem63*, FlyBase (NCBITaxon:7227)
- **Conservation:** the OSCA/TMEM63 family is conserved from plants (OSCA) through flies to mammals and confers mechanosensitivity across these species (PMID 30382938). Halford et al. call TMEM63A *"an evolutionarily conserved regulator of myelination"* (PMID 40694323).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Allele | Key phenotype | Recapitulation | Ref |
|---|---|---|---|---|
| Mouse global KO | 452-bp deletion causing a frameshift | Hypomyelination at P14 caused by impaired OPC differentiation; *"transient, returning to normal levels by P28"*; loss of hypo-osmolarity Ca²⁺ influx; wild-type but not A632T lentivirus rescues | Good: transient hypomyelination | Neurosci Bull 2024 (DOI 10.1007/s12264-024-01338-4) |
| Mouse oligodendrocyte-specific conditional KO; zebrafish mutant | — | *"Tmem63a inactivation led to early deficits in myelination, recapitulating the HLD19 phenotype"*; conditional KO shows *"transient reductions in myelin"* | Good | Halford et al. PNAS 2025, PMID 40694323 |
| Mouse KO (exons 15–17 deletion; ZFIN figure data) + zebrafish | — | Less myelin in motor cortex and corpus callosum in the first weeks, recovering by ~5 weeks; short, thin sheaths on large axons; ectopic myelin on axons <0.2 µm; more sheath retraction; Myo5a downregulated | Good, and adds a residual sheath-geometry defect | Dereddi et al. Neuron 2026 (DOI 10.1016/j.neuron.2025.11.009) |
| IMPC KO, Tmem63a^tm1(KOMP)Vlcg (27.8-kb deletion) | — | Abnormal gait in homozygotes (p = 3.46×10⁻⁶); no other significant hits across the physiological systems tested | Partial (motor) | https://mousephenotype.org/data/genes/MGI:2384789 |
| Drosophila Tmem63 mutant | — | Lysosomal dysfunction, synapse loss, progressive motor deficits, early death | Mechanistic insight into lysosomal function, not myelin | Li et al., Nat Cell Biol 2024, PMID 38388853 |
| Cell models | — | PIEZO1-KO HEK293T for patch clamp (PMID 31587869); Neuro-2a for lysosomal mechanosensitivity (PMID 38388853); primary mouse OPCs (Neurosci Bull 2024) | — | — |

**Limitations of the models:**
- All mouse models are homozygous knockouts. Patients are heterozygous, and published heterozygous-mouse data were not found.
- No knock-in of a patient missense variant was found.
- The severe non-resolving human phenotype (Gly553Val) has not been modeled.
- Mouse myelin recovers within weeks, whereas human recovery takes years.

---

## Key sources

- Yan H et al. *Am J Hum Genet* 2019;105:996–1004. PMID 31587869. https://pmc.ncbi.nlm.nih.gov/articles/PMC6848986/
- Tonduti D et al. *J Hum Genet* 2021;66:1035–1037. PMID 33785861. https://www.nature.com/articles/s10038-021-00921-1
- Fukumura S et al. *Brain Dev* 2022;44:178–183. PMID 34598833. https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-34598833
- Japanese three-generation family (p.Gly553Asp). *J Hum Genet* 2024;69:607–611. DOI 10.1038/s10038-024-01268-z. PMID 38951194. https://pure.fujita-hu.ac.jp/en/publications/a-novel-heterozygous-tmem63a-variant-in-a-familial-case-with-earl/
- Siori et al. *Genes* 2024;15:525. https://www.mdpi.com/2073-4425/15/5/525
- Tmem63a KO / A632T study. *Neurosci Bull* 2024. https://link.springer.com/article/10.1007/s12264-024-01338-4
- Halford J et al. *PNAS* 2025;122:e2507354122. PMID 40694323. https://zfin.org/ZDB-PUB-250724-3
- Dereddi et al. *Neuron* 2026;114:699–723. DOI 10.1016/j.neuron.2025.11.009. https://www.zfin.org/ZDB-PUB-260104-4 ; https://www.thetransmitter.org/myelin/oligodendrocytes-need-mechanical-cues-to-myelinate-axons-correctly/
- Chanvanichtrakool M et al. *World J Clin Pediatr* 2026;15(2):117629. PMID 42220953. https://www.wjgnet.com/2219-2808/full/v15/i2/117629.htm
- Murthy SE et al. *eLife* 2018;7:e41844. PMID 30382938. https://elifesciences.org/articles/41844
- Zheng W et al. *Neuron* 2023. PMID 37543036 (per the EMDB EMD-28153 record; I did not open the paper). Zhang et al. *Nat Commun* 2023;14:3943. https://www.nature.com/articles/s41467-023-39688-8
- Li et al. *Nat Cell Biol* 2024;26:393–403. PMID 38388853. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10940159/
- MedGen 1684698: https://www.ncbi.nlm.nih.gov/medgen/1684698
- LOVD #06061: https://databases.lovd.nl/shared/diseases/06061
- NCBI Gene 9725: https://www.ncbi.nlm.nih.gov/gene/9725
- IMPC: https://mousephenotype.org/data/genes/MGI:2384789
- UniProt variant VAR_090279: https://web.expasy.org/variant_pages/VAR_090279.html

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 11 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:30382938` (3 mentions) - OSCA/TMEM63 are an Evolutionarily Conserved Family of Mechanically Activated Ion Channels.
  - shared terms: family
- `PMID:37543036` (2 mentions) - TMEM63 proteins function as monomeric high-threshold mechanosensitive ion channels.
  - shared terms: tmem63a

Weighed against this report's own most characteristic terms: `tmem63a`, `variant`, `yan`, `gene`, `myelination`, `transient`, `disease`, `patient`, `mild`, `hypomyelination`, `family`, `nystagmus`, `year`, `normal`, `myelin`, `severe`, `hld19`, `novo`, `found`, `seizure`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 10 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032871` (2 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 19, transient infantile**
- `CL:0000129` (1 mention) - the report calls it "expression only"; CL calls it **microglial cell**
- `UBERON:0002336` (1 mention) - the report calls it "mouse"; UBERON calls it **corpus callosum**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003487` (1 mention) - the report calls it "Extensor plantar response (Babinski)"; HP calls it **Babinski sign**, and lists "Extensor plantar responses" among its other names
- `HP:0001999` (1 mention) - the report calls it "Dysmorphic facial features"; HP calls it **Abnormal facial shape**, and lists "Dysmorphic facial features" among its other names
- `NCBITaxon:7227` (1 mention) - the report calls it "Drosophila *Tmem63*, FlyBase"; NCBITaxon calls it **Drosophila melanogaster**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.