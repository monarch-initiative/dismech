---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T07:56:13.519106'
end_time: '2026-12-05T08:00:41.926860'
duration_seconds: 268.41
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Anterior Segment Dysgenesis 7
  mondo_id: MONDO:0010015
  category: Mendelian
  causal_genes: PXDN
  omim_id: OMIM:269400
  synonyms: anterior segment dysgenesis 7, with sclerocornea; CCMCO; PXDN anterior
    segment dysgenesis; PXDN-related ocular dysgenesis; anterior segment dysgenesis
    caused by mutation in PXDN; sclerocornea with other ocular anomalies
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
  web_search_requests: 14
  num_turns: 3
  total_cost_usd: 1.3490270249999998
  session_id: 73f07edf-2299-463a-9d16-66b3ee42f39b
  stop_reason: end_turn
  tool_calls: 33
  retrieval_calls: 33
  assistant_text_blocks: 7
citation_count: 35
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 29
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0010015
    reported_labels:
    - if available
    - MONDO
    ontology_label: anterior segment dysgenesis 7
  - term_id: DOID:0080612
    reported_labels:
    - Disease Ontology
    ontology_label: anterior segment dysgenesis 7
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anterior Segment Dysgenesis 7
- **MONDO ID:** MONDO:0010015 (if available)
- **Causal gene(s):** PXDN
- **OMIM:** OMIM:269400
- **Synonyms:** anterior segment dysgenesis 7, with sclerocornea; CCMCO; PXDN anterior segment dysgenesis; PXDN-related ocular dysgenesis; anterior segment dysgenesis caused by mutation in PXDN; sclerocornea with other ocular anomalies
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 7** covering all of the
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

I'm collecting the primary papers on PXDN and ASGD7 and will now read the key full texts to get exact quotes, variants and PMIDs.

Two reading agents are pulling the human case reports and the mouse and biochemistry papers; I'll write the report when they return.

Both agents are still running; I'll put the report together once their results arrive.

## Summary

Two of the four PMC articles were readable (PMC4189897 and PMC6941041). PMC4128002 and PMC4571896 returned a reCAPTCHA interstitial, not article text. The McCall 2014 and zebrafish pxdn PubMed searches returned a browser-check page. The Khan 2011 PMID was found. I did not retry any blocked page. Retrying would most likely hit the same check.

Quotes below are verbatim from the fetched text and kept under 125 characters. Parts marked "summary" come from the tool's model-extracted summary of the unread remainder of the page, not from verbatim text.

---

## 1. PMC4189897 (read)

- **Title:** Peroxidasin is essential for eye development in the mouse
- **Journal:** Hum Mol Genet. 2014 Nov 1;23(21):5597-614 (epub 2014 Jun 3; doi 10.1093/hmg/ddu274)
- **Year:** 2014
- **PMID:** 24895407 (shown on the PMC page and confirmed by the PubMed search)
- **Authors:** Yan X, Sabrautzki S, ... Graw J
- **Key abstract quotes:**
  - "Mutations in Peroxidasin (PXDN) cause severe inherited eye disorders in humans, such as congenital cataract"
  - "This mutation causes severe anterior segment dysgenesis and microphthalmia"
  - "Pxdn is involved in the consolidation of the basement membrane and lens epithelium adhesion"
  - "Moreover, Pxdn mutants exhibited an early-onset glaucoma and progressive retinal dysgenesis."
  - "peroxidasin is necessary for cell proliferation and differentiation and for basement membrane consolidation"

**Model and allele:** ENU-induced mouse line KTA048, recessive. The allele is a T3816A (cDNA) nonsense mutation in exon 19 that gives Cys1272X in the peroxidase domain. The line is on a C3H background.

**Phenotypes (verbatim results text, E15.5–E17.5 histology):**
- *Lens:* "the lens size of the mutants is significantly reduced". Lens capsule rupture in 28/28 eyes. Lens tissue in the anterior chamber in 26/28. Lens stalk in 12/28. Lens fibres in the anterior chamber, with γ-crystallin found there.
- *Cornea:* "corneal opacity". The corneal stroma is disorganized, and corneal-lens adhesion is seen.
- *Iris/anterior chamber:* "severe iris bombé (forward-bowing iris) and very shallow or absent anterior chamber".
- *Retina:* ILM defects and retinal folds in 9/28 eyes (32.1%).
- *Glaucoma:* The abstract states "early-onset glaucoma" (verbatim). The summary says IOP could not be measured. I did not confirm that in the verbatim text.
- *Basement membrane:* The abstract attributes a role in "consolidation of the basement membrane and lens epithelium adhesion". Summary only: reduced Col4a2 in lens capsule and corneal epithelium.
- *Other organs:* The results describe a white spot on the belly that co-segregates with the eye phenotype. No other organ phenotype is described in the verbatim text.
- *Inflammation:* TNF-α and IL-1β are up at E15.5 (P<0.01) and at P10.

**Mechanism:**
- Intro (verbatim): "peroxidasin catalyzes the formation of the sulfilimine bonds (S=N) leading in Drosophila peroxidasin mutants to disorganized collagen IV networks". This is the authors' citation of prior work, not their own result.
- Intro (verbatim): "Peroxidasin also can generate hypochlorous acid". Hypobromous acid and bromide are not mentioned.

**Cell types:** lens epithelium, primary and secondary lens fibre cells, corneal keratocytes and stroma, ocular mesenchymal cells, inner limiting membrane. The paper reports Pax6 and Foxe3 changes and proliferation (BrdU) defects in lens epithelium.

---

## 2. PMC6941041 (read after redirect)

- **Redirect:** the requested www.ncbi.nlm.nih.gov/pmc/articles/PMC6941041/ returned 301 to pmc.ncbi.nlm.nih.gov/articles/PMC6941041/. I fetched the redirect target, which is the same article.
- **Title:** Biallelic Deletion of Pxdn in Mice Leads to Anophthalmia and Severe Eye Malformation
- **Journal:** Int J Mol Sci. 2019 Dec 5;20(24):6144 (doi 10.3390/ijms20246144)
- **Year:** 2019
- **PMID:** 31817535
- **Authors:** Kim HK, Ham KA, ... Joe YA
- **Key abstract quotes:**
  - "Peroxidasin (PXDN) is a unique peroxidase containing extracellular matrix motifs and stabilizes collagen IV networks by forming sulfilimine crosslinks."
  - "Loss of both PXDN expression and collagen IV sulfilimine cross-links was detected only in the homozygous mice"
  - "PXDN activity is essential in eye development"
  - "a single allele of Pxdn gene is sufficient for eye-structure formation and normal visual function"

**Model and allele:** CRISPR/Cas9 Pxdn knockout mouse on C57BL/6N. A 760 bp deletion removes exon 1 and its 5′ upstream sequence. Heterozygous and wild-type littermates are controls.

**Phenotypes (verbatim):**
- *Eye, homozygous KO:* "completely or almost closed eyelids" and small eyes. "lenses were completely missing or remained in trace". "retinal folds or rosette-like structures, and retinal dysplasia". "even eyeball formation was absent" in one mouse. "some of them (#9-L, #93-L) had severe cataracts".
- *Eye, heterozygous:* normal. No difference in visual acuity or IOP (tonometry) versus WT. Normal OCT of cornea, lens and retina, and normal ERG.
- *Glaucoma:* not directly assessed in the KO. Only heterozygous IOP was measured, and it was normal.
- *Other organs:* "no changes in size and external morphology in most organs, including the brain, heart, lung, spleen, kidney, and testis, except for the eyes". Hair and tail colour changes and a white spot were noted, as in the KO line from paper 1.
- *Zebrafish (intro, verbatim):* PXDN loss "severely disrupts organogenesis in Drosophila, C. elegans, and zebrafish", with zebrafish showing "cardiac edema, decreased eye size, and gross trunk patterning defects". These cite refs 10–12, which I did not fetch.

**Mechanism:**
- "PXDN is a matrix peroxidase enzyme that crosslinks NC1 domains of Col IV by forming sulfilimine bonds" (verbatim, results section).
- Intro (verbatim): PXDN forms sulfilimine bonds "using hypohalous acids in Col IV". The paper does not name hypobromous acid, and bromide is not mentioned in the verbatim text.
- Col IV α1 and α2 expression is reduced in KO eyes. KO lung lysate shows no NC1 dimers and more monomers.

**Cell types:** "PXDN is expressed in endothelial cells, epithelial cells, and fibroblasts" (verbatim, general). Cell types in the eye were not characterized in the verbatim text.

**Caveat:** The tool's summary of the remaining text says the page "does not report specific findings for lens, cornea, iris, retina, glaucoma". That conflicts with the lens and retina findings in the verbatim text above, so I have not relied on it.

---

## 3. PMC4128002 (not read)

Returned a reCAPTCHA page (HTTP 200, 176 characters, "Checking your browser"). No article content. The fetch is a bot check, so sending the URL again would most likely fail the same way.

## 4. PMC4571896 (not read)

Same reCAPTCHA result as paper 3. No article content.

---

## (a) McCall et al. 2014 Cell, collagen IV bromine (not found)

The PubMed search URL returned HTTP 203 with a browser-cookie check ("Enable cookies for pubmed.ncbi.nlm.nih.gov"). I did not work around it. I have no verified PMID or Drosophila quotes from this paper. For Drosophila context, paper 1 cites prior work (verbatim): "leading in Drosophila peroxidasin mutants to disorganized collagen IV networks". That is a secondhand citation, not McCall's text.

## (b) Zebrafish pxdn study (not found by search)

The zebrafish PubMed search was blocked by the same browser check. The only zebrafish information I have is the secondhand intro of paper 2, quoted in section 2 above. No zebrafish pxdn paper has been identified.

## (c) Khan et al. 2011 AJHG (PMID found)

- **Title (verbatim, search results):** "Homozygous mutations in PXDN cause congenital cataract, corneal opacity, and developmental glaucoma."
- **Citation (verbatim):** "Khan K, et al. Am J Hum Genet. 2011 Sep 9;89(3):464-73. doi: 10.1016/j.ajhg.2011.08.005."
- **PMID:** 21907015
- **Abstract snippet (verbatim, truncated by PubMed):** "Here, we report homozygous mutations in peroxidasin (PXDN) in two consang"
- **Abstract opening (verbatim):** "Anterior segment dysgenesis describes a group of heterogeneous developmental disorders that affect the anterior chamber of the eye"

The PubMed page is the search results view. It shows snippets, not the full abstract.

---

## URLs read
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4189897/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6941041/ (redirect from https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6941041/)
- https://pubmed.ncbi.nlm.nih.gov/?term=PXDN+congenital+cataract+corneal+opacity+developmental+glaucoma

Blocked (no content): https://pmc.ncbi.nlm.nih.gov/articles/PMC4128002/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC4571896/ (reCAPTCHA interstitial); https://pubmed.ncbi.nlm.nih.gov/?term=McCall+bromine+essential+trace+element+collagen+IV+scaffolds and https://pubmed.ncbi.nlm.nih.gov/?term=zebrafish+pxdn (HTTP 203 browser check).

I now have the mouse and biochemistry papers and the PMIDs for Khan 2011, Yan 2014, Kim 2019 and Bhave 2012. I'm still waiting on the agent reading the human case reports.

## Summary

Three of five pages were read in full enough to report (1, 2, 5). Page 3 (Nature) was refused by the proxy and page 4 (PubMed) returned a browser-check page with no article text. Quotes below are kept under 125 characters because the sources are non-preapproved.

---

## 1. https://pmc.ncbi.nlm.nih.gov/articles/PMC3169830/

- **Title:** "Homozygous Mutations in PXDN Cause Congenital Cataract, Corneal Opacity, and Developmental Glaucoma"
- **Journal:** Am J Hum Genet, 2011 Sep 9;89(3):464–473 (doi 10.1016/j.ajhg.2011.08.005). First author Khan K.
- **PMID:** 21907015 (shown on the page)
- **Abstract quotes:**
  - "we report homozygous mutations in peroxidasin (PXDN) in two consanguineous Pakistani families"
  - "in a consanguineous Cambodian family with developmental glaucoma and severe corneal opacification"
  - "we confirmed localization of the protein to the cornea and lens epithelial layers"
  - "peroxidasin is essential for normal development of the anterior chamber of the eye"
  - "These results highlight the diverse ocular phenotypes caused by PXDN mutations"

**PXDN variants (all homozygous, all recessive):**
- **MEP60** (Pakistan, consanguineous): c.2568delC, p.(Cys857Alafs*5), a frameshift in exon 17. Three affected (2316/V.1, 2318/V.7, 2319/V.2). Absent from 340 control chromosomes.
- **MEP59** (Pakistan): c.2638C>T, p.(Arg880Cys), a missense change in exon 17. Four affected (2310/IV.3, 2311/IV.1, 2313/IV.2, 2314/IV.4). Absent from 340 control chromosomes. The text does not explicitly state consanguinity for this family.
- **CA2** (Cambodia, consanguineous): c.1021C>T, p.(Arg341*), a nonsense change in exon 10. Four affected (C/IV.3, H/IV.8, J/IV.10, K/IV.11). Absent from 58 control chromosomes.

**Phenotypes (from Table 1):**
- **MEP60:** Microcornea (corneal diameter 7/7 mm, 7/8 mm, or "small"). Corneal opacity peripheral, more central in some. Cataract present. Microphthalmia absent. No buphthalmos. Nystagmus absent. Vision counting fingers.
- **MEP59:** Small corneas (one measured 5/9 mm, one 8/8 mm). Peripheral corneal opacity. Cataract present (2310 is aphakic in the left eye per the Figure 1 legend). Microphthalmia not determined. Nystagmus absent. Vision ranged from counting fingers to 6/19. The table column alignment for vision is inferred, not explicit.
- **CA2:** Buphthalmos in C, H and K. Severe corneal opacity and vascularization in all four. Intraocular pressure markedly elevated (C 45/37 mm Hg, H 19/8, J 30/19, K 25/10). Cataract could not be assessed. Vision ranged from no perception of light to perception of light.
- **Extraocular:** The authors state that "the patients did not have any systemic problems, or any neurological abnormalities" in any family.

**Expression, localization and mechanism:**
- Quoted from the Discussion: "the corresponding protein has only been shown to localize to the heart and its vascular wall" (prior work).
- Mouse eye immunofluorescence (E18.5 embryos and adult P60 eyes): "At both stages PXDN localized to the corneal epithelial layer" and "for adult eyes there was also localization to the lens epithelium."
- Figure 5 legend: staining was "absent from the ciliary body (h) and iris (c)" in adult eyes.
- Proposed roles: a structural role, "PXDN may be involved in providing adhesive support to these structures," and an antioxidant role, with the authors proposing that "peroxidasin functions as the main extracellular antioxidant enzyme."

**Read coverage:** The verbatim text covers the abstract, Table 1, the Results and most of the Discussion. The truncation point is at the Figure 6 legend. The remaining text was summarized by a model, and I have not relied on it for any content above.

---

## 2. https://pmc.ncbi.nlm.nih.gov/articles/PMC4326713/

- **Title:** "Novel mutations in PXDN cause microphthalmia and anterior segment dysgenesis"
- **Journal:** Eur J Hum Genet. Epub 2014 Jun 18; 23(3):337–341; issue date 2015 Mar (doi 10.1038/ejhg.2014.119). First author Choi A, corresponding author Slavotinek A.
- **Year:** 2014 (epub) / 2015 (issue). The page lists both.
- **PMID:** 24939590 (shown on the page)
- **Abstract quotes:**
  - "We used exome sequencing to study a non-consanguineous family with two children who had anterior segment dysgenesis,"
  - "sclerocornea, microphthalmia, hypotonia and developmental delays"
  - "identified two additional PXDN mutations in a sporadic male with bilateral microphthalmia, cataracts"
  - "The gene is expressed in corneal epithelium and is secreted into the extracellular matrix."
  - "Defective peroxidasin has been shown to impair sulfilimine bond formation in collagen IV"
  - "We conclude that PXDN sequencing should be considered in microphthalmia with anterior segment dysgenesis."

**PXDN variants:**
- **Family 1** (non-consanguineous, Caucasian; siblings P and S, both affected). Two different alleles, one inherited from each parent, so compound heterozygous by inference:
  - c.1021C>T, p.(Arg341*), maternally inherited, nonsense.
  - c.2375_2397del23, p.(Leu792His_fs*67), paternally inherited, a 23-bp deletion causing a frameshift.
- **Family 2** (sporadic male, Caucasian, "no known consanguinity"). Compound heterozygous by inference:
  - c.1192delT, p.(Tyr398Thr_fs*40), maternally inherited, frameshift.
  - c.947A>C, p.(Gln316Pro), paternally inherited, missense.
  - Note: Table 1 prints "p.(Tyr398Thr_fs*67)", which conflicts with the text and abstract ("*40").
- Table 1 also summarizes earlier families (Khan 2011) as homozygous.

**Phenotypes:**
- **Family 1, P (older male):** Bilateral microphthalmia and sclerocornea with iridocorneal dysgenesis and glaucoma, right worse than left. Persistent hypotonia from the neonatal period. Mild gross and fine motor delays (rolled over at 5 months, sat at 9, walked at 26). Spoke in phrases at 12 months. Attended mainstream school with visual-impairment support. Table 1 lists cataract as absent for this patient.
- **Family 1, S (younger sister):** Bilateral microphthalmia, sclerocornea and anterior segment dysgenesis (right microphthalmia per the Figure 1b legend). Hypotonia. Fine motor delay and tactile defensiveness. No phrases at 2 years. Development assessed as about 12 months at 24 months.
- **Family 2, P (sporadic male):** Anterior segment dysgenesis with microphthalmia, diagnosed at birth. Moderate cataract in the left eye and small cataract in the right. Left lensectomy and pupilloplasty at 11 days. Normal development at 3 years 4 months. Brain MRI unremarkable. The text describes left microphthalmia, while the abstract says bilateral. This is an internal inconsistency.
- **Extraocular:** Hypotonia and delays in Family 1 only. The authors state that "No patient had neurological abnormalities" in the first family's comparison section is not the case for Family 1, so they note the hypotonia and delays as the distinctive feature of that sibship.

**Expression, localization and mechanism:**
- Abstract: "The gene is expressed in corneal epithelium and is secreted into the extracellular matrix."
- Discussion (murine data cited from Khan 2011): "At embryonic day (E) 18.5, Pxdn is expressed in the corneal endothelium and in adult murine eyes." This conflicts with the abstract's "corneal epithelium."
- "PXDN encodes peroxidasin, a protein that is located in the endoplasmic reticulum and secreted into the extracellular space."
- Mechanism: the authors state "it is most likely that the PXDN mutations in human patients compromise the integrity of the basement membrane of the lens and cornea by disrupting collagen IV formation." This is presented as a likely mechanism, not as demonstrated in these patients.
- On the truncating variants: "both mutations are predicted to cause nonsense-mediated decay" (p.Arg341* and p.Tyr398Thr_fs*40).
- The authors also say "At present, there is no phenotype–genotype correlation."
- On hypotonia and delays, they say it "is still speculative" whether PXDN is responsible.

**Read coverage:** The verbatim text covers the abstract, Results, Table 1 and Discussion. The unread remainder is the reference list.

---

## 3. https://www.nature.com/articles/s10038-020-0726-x

**Not read.** The fetch was refused by the proxy ("proxy refused the connection"). This is a policy-level rejection, so sending the URL again would fail the same way. No content, title, variants or phenotypes are available from this page.

---

## 4. https://pubmed.ncbi.nlm.nih.gov/33985410/

**Not read.** The page returned HTTP 203 with a browser-verification interstitial ("Checking your browser... Enable cookies for pubmed.ncbi.nlm.nih.gov") and no article text. I did not retry. The title, journal, year and variants for this PMID are unknown to me.

---

## 5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4943665/

- **Title:** "Identification of Novel Variants in LTBP2 and PXDN Using Whole-Exome Sequencing in Developmental and Congenital Glaucoma"
- **Journal:** PLoS One. 2016 Jul 13;11(7):e0159259 (doi 10.1371/journal.pone.0159259). First author Micheal S, last author den Hollander AI.
- **PMID:** 27409795 (shown on the page)
- **Abstract quotes:**
  - "Primary congenital glaucoma (PCG) is the most common form of glaucoma in children."
  - "In a third family with developmental glaucoma a novel mutation (c.3496G>A; p.Gly1166Arg) was identified"
  - "We identified three novel mutations in glaucoma families using WES; two in the LTBP2 gene and one in the PXDN gene."

**PXDN variants:**
- Only one PXDN variant: **c.3496G>A, p.(Gly1166Arg)**, a missense change in the haem peroxidase domain. It is described as "homozygous" in the Discussion and as segregating with disease in the Results. It was absent from 150 Pakistani controls. PhyloP 6.10, Grantham 125.
- Family 3 is described as one of the "consanguineous families of Pakistani ancestry" in Methods, but consanguinity is not stated separately for this family.
- For context, the paper also reports two LTBP2 variants (c.4934G>A, p.Arg1645Glu; c.4031_4032insA, p.Asp1345Glyfs*6) in other families. These are not PXDN.

**Phenotypes (Family 3, Pakistan):**
- **Proband IV:2** (9-year-old girl): hazy cornea. Axial lengths 19.7 mm (right) and 17.3 mm (left). Horizontal corneal diameter 11.5 mm (right) and 10 mm (left).
- **Sibling IV:3** (6-month-old girl): severe bilateral corneal haze, so the anterior chamber could not be assessed. Left eye phthisical. Right eye poor vision due to corneal opacity. Right intraocular pressure normal after glaucoma surgery.
- **Discussion:** "Both affected siblings in the current study had corneal opacity, glaucoma, and buphthalmos."
- Microphthalmia, sclerocornea, cataract and developmental delay are not reported for this family. No extraocular findings are reported.

**Expression, localization and mechanism:**
- "Peroxidasin protein (PXDN) is localized to the cornea and in the layers of the lens epithelial."
- "Previous studied identified that it is required for the normal development of the anterior chamber of the eye"
- The authors propose that "it is likely that this variant affects the peroxidase activity of the protein," potentially impairing basement membrane integrity. This is an inference, not a tested result.
- The Discussion also summarizes a Pxdn mutant mouse with anterior segment dysgenesis and microphthalmia. These claims are cited to other papers and I did not verify them.
- The conclusion states that "both LTBP2 and PXDN are essential for eye development."

**Read coverage:** The verbatim text covers the abstract, Results and Discussion. The unread remainder is the reference list.

---

## Cross-paper notes

- Choi 2015 Table 1 and text disagree on the Family 2 allele (fs*67 vs fs*40) and on whether the Family 2 microphthalmia is unilateral or bilateral.
- Choi 2015 places PXDN expression in the corneal epithelium (abstract) but the corneal endothelium (Discussion).

**URLs actually read:**
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3169830/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4326713/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4943665/

# Anterior Segment Dysgenesis 7 (ASGD7; OMIM 269400; MONDO:0010015): a PXDN-related disorder

**How the request was read:** This report covers anterior segment dysgenesis 7 (ASGD7), MONDO:0010015, OMIM 269400. It is caused by **biallelic loss-of-function variants in *PXDN***, the gene for peroxidasin, on chromosome 2p25.3. Other numbered "anterior segment dysgenesis" entries involve other genes (PITX3, FOXC1, PITX2, CPAMD8, and others) and are out of scope.

**How it was sourced:** All sources were found and read during this session. Full text was read for Khan 2011 (AJHG), Choi 2015 (EJHG), Micheal 2016 (PLoS One), Yan 2014 (HMG) and Kim 2019 (IJMS). The remaining papers are cited from abstracts or search snippets only, and are marked as such.

**Ontology IDs:** The task asks for HPO, GO, CL, UBERON and NCIT terms. I could not query those ontologies here (direct PubMed and ontology API calls were blocked), and I have not stated any identifier I did not retrieve. Ontology suggestions below are therefore **term labels only**. Numeric IDs should be looked up before database entry.

---

## 1. Disease Information

**Overview.** ASGD7 is a rare, autosomal recessive developmental disorder of the anterior segment of the eye. It shows up as one or more of:
- congenital corneal opacity or sclerocornea
- microcornea or microphthalmia
- congenital cataract
- developmental (congenital) glaucoma, sometimes with buphthalmos

Some affected siblings also have hypotonia and developmental delay.

Khan et al. defined the entity (PMID 21907015, Am J Hum Genet 2011;89:464–473, https://pmc.ncbi.nlm.nih.gov/articles/PMC3169830/):
- Context: *"Anterior segment dysgenesis describes a group of heterogeneous developmental disorders that affect the anterior chamber of the eye."*
- Finding: *"we report homozygous mutations in peroxidasin (PXDN) in two consanguineous Pakistani families"* with congenital cataract–microcornea and corneal opacity, *"and in a consanguineous Cambodian family with developmental glaucoma and severe corneal opacification."*

**Identifiers**

| Resource | ID | Source / status |
|---|---|---|
| OMIM (phenotype) | 269400 | user-supplied; confirmed in LOVD (https://databases.lovd.nl/shared/diseases/02066) |
| OMIM (gene PXDN) | 605158 | https://en.wikipedia.org/wiki/PXDN |
| MONDO | MONDO:0010015 | user-supplied; MedGen/Monarch map it to OMIM 269400 (search snippet) |
| MedGen | C3151617 | https://www.ncbi.nlm.nih.gov/medgen/C3151617 (mirror) |
| Disease Ontology | DOID:0080612 | https://disease-ontology.org/term/DOID:0080612 |
| Orphanet | ORPHA:289499 (ASGD7); ORPHA:91490 (sclerocornea) | from a MedGen mirror; **confirm on orpha.net** |
| KEGG Disease | H01159 (anterior segment dysgenesis group) | https://www.kegg.jp/entry/H01159 |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Probable fits are the general codes for congenital corneal malformation, sclerocornea or anterior segment anomaly. None is specific to ASGD7. |

**Synonyms:** ASGD7; anterior segment dysgenesis 7, with sclerocornea; sclerocornea with other ocular anomalies (older OMIM title); PXDN-related ocular dysgenesis; CCMCO (congenital cataract–microcornea with corneal opacity). Sources: NORD/GARD listing (https://rarediseases.org/?p=262622) and LOVD.

**Nature of the evidence:** Everything comes from individual families and case reports. There are fewer than about 20 published families, and no registry or EHR cohort exists.

---

## 2. Etiology

**Cause.** ASGD7 is a monogenic disorder caused by biallelic (homozygous or compound heterozygous) pathogenic variants in *PXDN*. Disease Ontology states it arises from homozygous or compound heterozygous *PXDN* mutations at 2p25 (DOID:0080612).

**Genetic risk factors**
- **Consanguinity.** Homozygous variants were found in consanguineous Pakistani and Cambodian families (PMID 21907015). A homozygous p.Gly1166Arg variant was found in a Pakistani family from a consanguineous cohort (PMID 27409795).
- **Compound heterozygosity** in non-consanguineous families:
  - Caucasian families (PMID 24939590, https://pmc.ncbi.nlm.nih.gov/articles/PMC4326713/)
  - monozygotic twins (Zhu et al., Ophthalmic Genet 2021, PMID 33985410, doi 10.1080/13816810.2021.1925929)
- **Modifier genes:** none identified.
- **Non-genetic variability:** the monozygotic twins carried identical compound heterozygous variants but had different ASD phenotypes. The search-abstract snippet suggests *"a potential role for stochastic developmental and/or epigenetic factors"* (PMID 33985410; abstract only).

**Environmental risk factors:** none described. This is a germline Mendelian disorder.

**Protective factors:** none known. In mice, one functional allele is enough for normal eyes: *"a single allele of Pxdn gene is sufficient for eye-structure formation and normal visual function"* (Kim et al. 2019, PMID 31817535). This fits the observation that heterozygous carrier parents are unaffected.

**Gene–environment interactions:** none described in humans. A theoretical link is that peroxidasin needs bromide to form collagen IV sulfilimine crosslinks (McCall et al., Cell 2014;157:1380–1392, doi 10.1016/j.cell.2014.05.009; Drosophila data). No human bromide-deficiency effect on eye development has been reported.

---

## 3. Phenotypes

The phenotype data come from 4 papers that were read in full or in part, describing about 8 families and roughly 17 affected individuals. The **frequencies below are approximate counts over that small published series**, not population estimates.

| Phenotype | Type | Onset | Severity / course | Approx. frequency in published cases | Suggested HPO label | Evidence |
|---|---|---|---|---|---|---|
| Corneal opacity (peripheral to total; sclerocornea) | Sign | Congenital | Mild to severe; stable, may vascularize | Nearly universal (all 3 Khan families; both Choi families; Micheal family) | Corneal opacity; Sclerocornea | PMIDs 21907015, 24939590, 27409795 |
| Microcornea | Sign | Congenital | Corneal diameter ~5–8 mm in MEP59/MEP60 | 2 of 3 Khan families | Microcornea | PMID 21907015 (Table 1) |
| Microphthalmia | Sign | Congenital | Bilateral or unilateral | All Choi cases; 4 families in Zazo-Seco 2020; absent in MEP60 | Microphthalmia | PMIDs 24939590, 32015378 |
| Congenital cataract | Sign | Congenital | Moderate; may need lensectomy in infancy | Pakistani families; Choi Family 2 | Congenital cataract | PMIDs 21907015, 24939590 |
| Developmental / congenital glaucoma, raised IOP | Sign | Congenital / infancy | Severe (IOP up to 45 mm Hg in CA2) | Cambodian family; Micheal family; Choi Family 1 patient P | Congenital glaucoma; Elevated intraocular pressure | PMIDs 21907015, 27409795, 24939590 |
| Buphthalmos | Sign | Infancy | Secondary to glaucoma | 3/4 CA2 patients; Micheal sibs | Buphthalmos | PMIDs 21907015, 27409795 |
| Corneal vascularization | Sign | Childhood | Progressive / secondary | CA2 (all 4) | Corneal neovascularization | PMID 21907015 |
| Iridocorneal dysgenesis / anterior segment dysgenesis | Sign | Congenital | — | Choi Family 1 | Anterior segment dysgenesis | PMID 24939590 |
| Phthisis bulbi | Sign | Infancy | End stage | 1 eye (Micheal IV:3) | Phthisis bulbi | PMID 27409795 |
| Reduced vision / blindness | Symptom | Congenital | From 6/19 to no light perception | Universal | Visual impairment; Blindness | PMIDs 21907015, 27409795 |
| Hypotonia | Sign | Neonatal | Persistent | 2 sibs (Choi Family 1) only | Generalized hypotonia | PMID 24939590 |
| Motor and speech developmental delay | Behavioral / developmental | Infancy | Mild to moderate | 2 sibs (Choi Family 1) only | Global developmental delay; Delayed speech and language development | PMID 24939590 |

**Extraocular involvement is inconsistent.** Khan et al. state that *"the patients did not have any systemic problems, or any neurological abnormalities"* (PMID 21907015). Choi et al. call a causal link to the hypotonia and delay in their sibship *"still speculative"* (PMID 24939590). In Choi Family 2, the child had normal development at 3 years 4 months and an unremarkable brain MRI.

**Quality of life:** no EQ-5D, SF-36 or other validated QoL data exist for ASGD7. The main impact is lifelong low vision or blindness. In Choi Family 1, patient P attended mainstream school with visual-impairment support (PMID 24939590).

---

## 4. Genetic / Molecular Information

**Gene.** *PXDN* (peroxidasin):
- HGNC:14966
- NCBI Gene 7837
- OMIM 605158
- Ensembl ENSG00000130508
- Location 2p25.3

Sources: https://www.ncbi.nlm.nih.gov/gene/7837 and https://geneglobe.qiagen.com/us/knowledge/gene/ENSG00000130508. Do not confuse it with the paralog *PXDNL* (HGNC:26359, MIM 615904).

**Protein.** Peroxidasin is a secreted, basement-membrane-associated haem peroxidase with extracellular-matrix motifs. Kim et al. describe it as *"a unique peroxidase containing extracellular matrix motifs and stabilizes collagen IV networks by forming sulfilimine crosslinks"* (PMID 31817535). Choi et al. state that it *"is located in the endoplasmic reticulum and secreted into the extracellular space"* (PMID 24939590). Efficient crosslinking needs both the catalytic domain and the Ig domains (Ero-Tolliver et al. 2015, PMID 26178375; abstract snippet).

**Reported pathogenic variants (human).** Legacy nomenclature as published, on transcript NM_012293.

| Variant | Protein | Class | Zygosity | Population | Phenotype | Ref |
|---|---|---|---|---|---|---|
| c.2568delC | p.(Cys857Alafs*5) | Frameshift | Homozygous | Pakistan (MEP60, consanguineous) | Cataract, microcornea, corneal opacity | PMID 21907015 |
| c.2638C>T | p.(Arg880Cys) | Missense | Homozygous | Pakistan (MEP59) | Cataract, small cornea, peripheral opacity | PMID 21907015 |
| c.1021C>T | p.(Arg341*) | Nonsense | Homozygous; also compound heterozygous in Choi Family 1 | Cambodia (CA2, consanguineous); Caucasian | Glaucoma, buphthalmos, severe opacity; microphthalmia and sclerocornea | PMIDs 21907015, 24939590 |
| c.2375_2397del23 | p.(Leu792Hisfs*67) | Frameshift | Compound heterozygous with p.Arg341* | Caucasian, non-consanguineous | Microphthalmia, sclerocornea, glaucoma, hypotonia, developmental delay | PMID 24939590 |
| c.1192delT | p.(Tyr398Thrfs*40); the table prints *67 | Frameshift | Compound heterozygous | Caucasian, sporadic | Microphthalmia, cataract, ASD | PMID 24939590 |
| c.947A>C | p.(Gln316Pro) | Missense | Compound heterozygous with the above | Caucasian | Same patient | PMID 24939590 |
| c.3496G>A | p.(Gly1166Arg) | Missense (peroxidase domain) | Homozygous | Pakistan | Corneal opacity, glaucoma, buphthalmos | PMID 27409795 |
| c.1569_1570insT | p.(Thr524TyrfsTer53) | Frameshift | In trans with p.Ala1069Asp | Monozygotic twins | Discordant ASD phenotypes | PMID 33985410 (abstract snippet) |
| c.3206C>A | p.(Ala1069Asp) | Missense | In trans | Same twins | — | PMID 33985410 |
| 6 biallelic variants, 5 of them novel | not retrieved | — | Biallelic | 4 families | Microphthalmia + ASD | Zazo-Seco et al., J Hum Genet 2020;65:487–491, PMID 32015378 (abstract only) |
| c.3742A>G | p.(Arg1248Gly) | Missense | Not confirmed | Pakistani consanguineous family | Microphthalmia | https://pmc.ncbi.nlm.nih.gov/articles/PMC13688408 (snippet only, not verified) |

Notes on the variant data:
- **Counts.** Zazo-Seco et al. (2020) reported that 11 different mutations in 11 families had been described up to that point (search snippet).
- **Classification.** ClinVar lists at least one pathogenic frameshift and several VUS (summarized on GeneCards, https://www.genecards.org/card/PXDN). I did not retrieve ACMG classifications for individual variants.
- **Unconvincing reports.** Two heterozygous *synonymous* variants (c.3165C>T, c.2640C>G) were reported in a Chinese microphthalmos/coloboma family (PMID 36939803). These do not fit recessive loss of function and should not be counted as ASGD7-causing without further evidence.
- **VUS in cohorts.** Heterozygous PXDN VUS have turned up in other cohorts: South Africa (PMID 39870121) and Latvia (p.Pro1453Thr, doi 10.3390/biomedicines13051222).

**Allele frequency:** the founding variants were absent from 340 Pakistani and 58 Cambodian control chromosomes (PMID 21907015), and p.Gly1166Arg was absent from 150 Pakistani controls (PMID 27409795). I did not retrieve gnomAD frequencies.

**Origin:** germline only. Variants were inherited from heterozygous parents, as segregation analysis in PMID 24939590 showed.

**Functional consequence:** loss of function. Choi et al. state that p.Arg341* and p.Tyr398Thrfs*40 *"are predicted to cause nonsense-mediated decay"* (PMID 24939590). They also found that *"At present, there is no phenotype–genotype correlation."*

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported. Monozygotic-twin discordance points to stochastic or epigenetic contributions, but these have not been characterized (PMID 33985410). No 2p25.3 CNV cases were retrieved.

---

## 5. Environmental Information

- **Environmental, lifestyle and infectious factors:** none described. This section does not apply to a Mendelian developmental disorder.
- **Bromide** is a required cofactor for peroxidasin-mediated collagen IV crosslinking. Drosophila on a bromine-free diet failed to survive and supplementation restored viability (McCall et al. 2014; Vanderbilt summary, https://news.vumc.org/2014/06/05/investigators-confirm-bromine-critical-role-in-tissue-development/). Dietary bromide has no demonstrated relevance to human ASGD7.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic *PXDN* loss-of-function variants** (nonsense, frameshift, missense in the peroxidase or other domains) **lead to** absent or catalytically defective peroxidasin. NMD is predicted for the truncating alleles, not shown in patient cells (PMID 24939590).
2. **Loss of peroxidasin activity in the basement membrane results in** failure to make hypohalous acid (HOBr/HOCl), the intermediate it needs. Bhave et al. showed that *"peroxidasin catalyzes sulfilimine bonds directly within basement membranes using hypohalous acid intermediates"* (PMID 22842973). Bromide is the preferred cofactor (McCall 2014; Drosophila / in vitro).
3. **Hypohalous acid deficiency leads to** loss of **sulfilimine (S=N) crosslinks** between Met93 and Hyl211 of the collagen IV NC1 domains. In mice, *"Loss of both PXDN expression and collagen IV sulfilimine cross-links was detected only in the homozygous mice"*, and lung NC1 hexamers were present only as monomers, with no dimers (PMID 31817535).
4. **Missing crosslinks result in** a destabilized collagen IV network and a mechanically weakened basement membrane, with less Col4a1 and Col4a2 in eye tissues. Evidence comes from mice (PMIDs 24895407, 31817535) and from reduced tubular basement membrane stiffness in Pxdn-KO kidney (search snippet, https://pmc.ncbi.nlm.nih.gov/articles/PMC5625101).
5. **The weakened basement membrane leads to** structural failure of the lens capsule and corneal epithelial basement membrane during development. Mutant mice showed lens capsule rupture in 28/28 eyes and lens material extruding into the anterior chamber (PMID 24895407). The authors conclude that *"Pxdn is involved in the consolidation of the basement membrane and lens epithelium adhesion."*
6. **The mechanism then branches:**
   - **6a. Lens:** impaired lens epithelial proliferation and differentiation (BrdU, Pax6 and Foxe3 changes) **result in** a small lens, cataract, aphakia or a trace lens (mouse, PMIDs 24895407, 31817535). In humans this corresponds to congenital cataract.
   - **6b. Cornea / anterior chamber:** extruded lens material and keratolenticular adhesion **lead to** a disorganized corneal stroma, corneal opacity (sclerocornea), iris bombé and a shallow or absent anterior chamber (mouse). In humans this corresponds to corneal opacity, microcornea and iridocorneal dysgenesis.
   - **6c. Outflow pathway:** anterior segment malformation **leads to** blocked aqueous outflow, raised IOP and early-onset glaucoma, then buphthalmos and phthisis. The mouse shows *"early-onset glaucoma"*; the human link is inferred.
   - **6d. Whole globe / retina:** retinal inner limiting membrane defects (a basement membrane) **result in** retinal folds and dysplasia, and growth failure gives microphthalmia or anophthalmia. In mice, *"progressive retinal dysgenesis"* (PMID 24895407) and anophthalmia (PMID 31817535) were seen. The human retinal phenotype is poorly documented because opaque corneas block the view.
7. **Secondary inflammation** in mutant mouse eyes (raised TNF-α and IL-1β at E15.5 and P10; PMID 24895407) may worsen tissue damage. Whether it is primary or a reaction to lens rupture is not established.
8. **Alternative / additional hypothesis.** Khan et al. proposed an extracellular antioxidant role: *"peroxidasin functions as the main extracellular antioxidant enzyme"* (PMID 21907015). This has not been demonstrated in eye tissue.

### Mechanism checklist

- **Pathways:** basement membrane assembly; collagen IV network crosslinking; extracellular matrix organization. No signaling cascade (Wnt, MAPK and so on) has been directly implicated.
- **Protein dysfunction:** loss of function through NMD or catalytic inactivation. Missense variants in the haem peroxidase domain (p.Gly1166Arg, p.Ala1069Asp) are predicted to impair peroxidase activity (PMID 27409795, inference).
- **Biochemical abnormality:** loss of enzymatic activity (peroxidase, hypobromous acid formation) and missing collagen IV sulfilimine crosslinks.
- **Metabolomics, lipidomics, single-cell, spatial and CRISPR screens:** none retrieved for ASGD7.
- **Suggested GO BP labels:** basement membrane organization; collagen fibril organization / extracellular matrix organization; camera-type eye development; lens development in camera-type eye; anterior chamber development (if available); hydrogen peroxide catabolic process.
- **Suggested GO MF labels:** peroxidase activity; heme binding; extracellular matrix structural constituent / collagen binding.
- **Suggested CL labels:** lens epithelial cell; lens fiber cell; corneal epithelial cell; keratocyte (corneal stromal cell); trabecular meshwork cell; neural crest–derived periocular mesenchymal cell.

---

## 7. Anatomical Structures Affected

- **Primary organ:** the eye, specifically the anterior segment (cornea, lens, iris, iridocorneal angle). The globe as a whole is affected in microphthalmia, and in mice the retina also.
- **Secondary:** possibly the neuromuscular / developmental domain (hypotonia, delay) in one sibship, with causality uncertain. No other organs are involved in humans. Mouse KO organs were otherwise normal: *"no changes in size and external morphology in most organs, including the brain, heart, lung, spleen, kidney, and testis, except for the eyes"* (PMID 31817535).
- **Tissues:**
  - lens capsule (basement membrane) and lens epithelium
  - corneal epithelium and its basement membrane
  - corneal stroma
  - retinal inner limiting membrane (mouse)
  
  Mouse PXDN immunostaining *"localized to the corneal epithelial layer"* and, in adults, *"to the lens epithelium"*, but was *"absent from the ciliary body ... and iris"* (PMID 21907015).
- **Subcellular (GO CC labels):** basement membrane; extracellular matrix; extracellular space; endoplasmic reticulum (the biosynthetic route).
- **Suggested UBERON labels:** cornea; corneal epithelium; substantia propria of cornea; lens of camera-type eye; lens capsule; lens epithelium; iris; anterior chamber of eyeball; trabecular meshwork; retina; eyeball of camera-type eye.
- **Laterality:** usually bilateral, often asymmetric. Examples are right > left in Choi Family 1 patient P, and axial lengths of 19.7 vs 17.3 mm in Micheal IV:2. Choi Family 2 is described as unilateral (left) microphthalmia in the text but bilateral in the abstract (PMIDs 24939590, 27409795).

---

## 8. Temporal Development

- **Onset:** congenital. Signs are present at birth (Choi Family 2 was diagnosed at birth and had lensectomy at 11 days, PMID 24939590).
- **Course:** the malformations are static. Secondary complications develop over time: glaucoma progressing to buphthalmos, corneal vascularization and phthisis. These are documented in CA2 and the Micheal family (PMIDs 21907015, 27409795). Retinal dysgenesis in the mouse was progressive (PMID 24895407).
- **Stages, remission:** no formal staging exists, and there is no remission.
- **Critical period:** during embryogenesis, lens vesicle separation and anterior segment formation (mouse E15.5–E17.5, PMID 24895407). Clinically, the window for intervention is early infancy: cataract or corneal clearance to prevent deprivation amblyopia, and IOP control. This is inferred from general pediatric ophthalmology practice; no ASGD7-specific data exist.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM / DOID:0080612; PMIDs 21907015, 24939590, 32015378).
- **Penetrance:** apparently complete for biallelic loss of function. No unaffected biallelic individuals have been reported. Heterozygotes are unaffected, which fits the mouse data (PMID 31817535).
- **Expressivity:** highly variable, both within and between families. It ranges from isolated peripheral corneal opacity with cataract to microphthalmia, glaucoma and blindness. It differs even between monozygotic twins (PMID 33985410).
- **Anticipation, germline mosaicism:** none reported.
- **Founder effects:** none established. p.Arg341* recurs in a Cambodian family and in a Caucasian family (PMIDs 21907015, 24939590). Whether this is a mutational hotspot (a CpG transition) or a shared haplotype has not been studied.
- **Consanguinity:** important. The Pakistani and Cambodian families were consanguineous.
- **Prevalence / incidence:** unknown and extremely rare (likely under 1/1,000,000). About 11 families had been reported by 2020 (search snippet, PMID 32015378). Context only: anophthalmia/microphthalmia as a group has an estimated prevalence of 0.6–3.2 per 10,000 births (Verma & FitzPatrick, OJRD 2007, https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-47).
- **Carrier frequency:** not retrieved.
- **Populations:** Pakistani, Cambodian, European/Caucasian (US), Canadian twins, and 4 further families (Zazo-Seco 2020; origin not retrieved).
- **Sex ratio:** both sexes affected; no bias reported.

---

## 10. Diagnostics

- **Clinical examination:**
  - slit-lamp and EUA (corneal opacity, sclerocornea, microcornea, cataract)
  - corneal diameter
  - axial length by A/B-scan ultrasound (microphthalmia)
  - tonometry (IOP)
  - anterior-segment OCT or ultrasound biomicroscopy to see behind opaque corneas
  
  Corneal diameters, axial lengths and IOP were the key metrics in PMIDs 21907015 and 27409795.
- **Imaging:** brain MRI if there are neurodevelopmental features (it was normal in Choi Family 2).
- **Laboratory / biomarkers:** no specific biochemical test exists. Research assays include collagen IV NC1 dimer/monomer ratio and bromotyrosine, which are used in mice (PMID 31817535; search snippet PMC7476726) but are not clinical.
- **Genetic testing:**
  - The recommended first-line test is a **multigene panel or exome/genome sequencing** for ASD, microphthalmia/anophthalmia or congenital glaucoma that includes *PXDN*. Choi et al.: *"We conclude that PXDN sequencing should be considered in microphthalmia with anterior segment dysgenesis"* (PMID 24939590). Zazo-Seco et al. likewise support screening *PXDN* in ASD *"with or without microphthalmia"* (PMID 32015378, abstract).
  - **WES/WGS** found all the post-2011 cases (PMIDs 24939590, 27409795, 32015378, 33985410). WGS also catches intronic and structural variants.
  - **Single-gene testing** is reasonable when there is a known familial variant.
  - **CMA** is mainly useful for excluding other causes (syndromic microphthalmia). No PXDN deletions were retrieved.
  - **Karyotype, FISH, mtDNA, repeat-expansion testing:** not applicable.
  - **GTR:** https://www.ncbi.nlm.nih.gov/gtr/genes/7837
- **Differential diagnosis** (named in the cohort literature; distinguishing features follow general knowledge and are not ASGD7-specific citations):
  - *PAX6* aniridia / Peters anomaly
  - *FOXC1/PITX2* Axenfeld–Rieger spectrum
  - *CYP1B1* and *LTBP2* congenital glaucoma (LTBP2 sits alongside PXDN in PMID 27409795)
  - *FOXE3*, *PITX3*, *B3GLCT* (Peters plus)
  - *GJA8*, *BCOR* microphthalmia/cataract (PMID 39870121)
  - congenital hereditary endothelial dystrophy
  - infectious or traumatic corneal opacity
  - isolated vs complex sclerocornea: MedGen notes that in complex sclerocornea, opacification is associated with *"microphthalmia, cataract, and/or infantile glaucoma"* (search snippet, https://www.ncbi.nlm.nih.gov/medgen/344000)
- **Screening:** no newborn screening. Cascade carrier testing for siblings and relatives is possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** no disease-related mortality has been reported. Life expectancy is presumed normal (no systemic disease in most cases, PMID 21907015). No formal data exist.
- **Morbidity:** severe, lifelong visual impairment. Reported acuity ranges from 6/19 (best) through counting fingers to no light perception in the Cambodian glaucoma family (PMID 21907015).
- **Complications:** glaucoma, buphthalmos, corneal vascularization, phthisis bulbi (PMIDs 21907015, 27409795), amblyopia (inferred), and postoperative aphakia.
- **Prognostic factors (inferred from case descriptions):** worse outcomes come with glaucoma or buphthalmos and with central or total corneal opacity. Peripheral opacity with cataract alone had better vision (MEP59/MEP60). No validated biomarkers exist.
- **QoL / disability:** no instrument-based data.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists. Management is supportive and surgical. Only individual surgical procedures are documented in ASGD7 papers.

| Intervention | Notes | Evidence | Suggested NCIT label |
|---|---|---|---|
| Lensectomy / cataract extraction ± pupilloplasty | Done at 11 days in Choi Family 2; aphakia in MEP59 patient 2310 | PMIDs 24939590, 21907015 | Cataract extraction |
| Glaucoma surgery (e.g., trabeculotomy/trabeculectomy, drainage device) | IOP normalized after surgery in Micheal IV:3 | PMID 27409795 | Glaucoma surgery / Trabeculectomy |
| IOP-lowering medication (β-blockers, carbonic anhydrase inhibitors, prostaglandin analogues) | Standard pediatric glaucoma care; no ASGD7-specific data | none retrieved | Antiglaucoma agent |
| Penetrating keratoplasty / keratoprosthesis | Option for dense opacity; graft prognosis in sclerocornea with glaucoma is generally guarded (no ASGD7 data) | none retrieved | Penetrating keratoplasty |
| Aphakic optical correction, amblyopia therapy, low-vision rehabilitation, educational vision support | Mainstream schooling with vision support documented | PMID 24939590 | Low vision rehabilitation |
| Developmental therapies (PT/OT/speech) for hypotonia/delay | Choi Family 1 | PMID 24939590 | Physical therapy |

- **Pharmacogenomics:** none.
- **Gene, cell or RNA therapy:** none. No ClinicalTrials.gov entries were found for PXDN or ASGD7 (search did not surface any). Because the disease is set up during embryonic development, postnatal gene therapy would be unlikely to reverse structural defects.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for at-risk couples (25% recurrence risk with each pregnancy for carrier parents), especially in consanguineous families. Carrier testing of relatives; prenatal diagnosis or PGT-M once familial variants are known (standard AR counseling; no ASGD7-specific guideline).
- **Secondary prevention:** prompt neonatal eye examination and early genetic diagnosis, allowing early cataract surgery and IOP monitoring.
- **Tertiary prevention:** lifelong IOP surveillance to prevent buphthalmos and phthisis, plus amblyopia management.
- **Not applicable:** vaccination, public-health, environmental and prophylactic-drug measures.

---

## 14. Other Species / Natural Disease

- No naturally occurring PXDN-related eye disease in animals was found. An OMIA search was not possible in this session.
- **Orthologs:** mouse *Pxdn*, Drosophila *Pxn*, *C. elegans pxn-1/pxn-2*, zebrafish *pxdn*. Ortholog gene IDs were not retrieved.
- **Conservation:**
  - Peroxidasin-catalysed sulfilimine crosslinking of collagen IV is conserved across animals (Bhave 2012, PMID 22842973).
  - Loss of PXDN *"severely disrupts organogenesis in Drosophila, C. elegans, and zebrafish"*, and zebrafish morphants show *"cardiac edema, decreased eye size, and gross trunk patterning defects"*. This is quoted secondhand from the intro of PMID 31817535; the primary zebrafish paper was not retrieved.
  - PXDN knockout in *C. elegans* and Drosophila is lethal at embryonic or larval stages (search snippet).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

**Mouse, ENU allele (KTA048; Pxdn c.T3816A, p.Cys1272X; C3H background, recessive).** Yan et al., HMG 2014;23:5597–5614, PMID 24895407, https://pmc.ncbi.nlm.nih.gov/articles/PMC4189897/.
- Overall: *"This mutation causes severe anterior segment dysgenesis and microphthalmia resembling the manifestations in patients with PXDN mutations."*
- Lens: lens capsule rupture (28/28 eyes); lens tissue in the anterior chamber (26/28); persistent lens stalk (12/28).
- Cornea and anterior chamber: corneal opacity; iris bombé; shallow or absent anterior chamber.
- Retina: ILM defects and retinal folds (9/28).
- Other: reduced Col IV; raised TNF-α and IL-1β.
- *"Pxdn mutants exhibited an early-onset glaucoma and progressive retinal dysgenesis."*
- Authors' conclusion: *"peroxidasin is necessary for cell proliferation and differentiation and for basement membrane consolidation during eye development."*
- A ventral white belly spot co-segregates with the eye phenotype.

**Mouse, CRISPR/Cas9 KO (760-bp deletion of exon 1 and promoter; C57BL/6N).** Kim et al., IJMS 2019;20:6144, PMID 31817535, https://pmc.ncbi.nlm.nih.gov/articles/PMC6941041/.
- Homozygous phenotype: closed eyelids; anophthalmia or severe microphthalmia; absent or trace lenses; severe cataract; retinal folds/rosettes and dysplasia.
- No collagen IV sulfilimine crosslinks in homozygotes.
- Heterozygotes are normal on OCT, ERG, visual acuity and IOP.
- Other organs are grossly normal.
- Proposed use: *"Pxdn knockout mice can be used as a novel mouse model for anophthalmia and severely malformed microphthalmia."*

**Other Pxdn-KO mouse studies (snippets only):**
- reduced renal tubular basement membrane stiffness (https://pmc.ncbi.nlm.nih.gov/articles/PMC5625101)
- about 85% less basement membrane bromine and over 90% less Tyr1485 bromination in kidney (PNAS 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7476726)

**Drosophila / cell lines:**
- Drosophila *Pxn* mutants have disorganized collagen IV networks.
- Bromine-deficient flies show basement membrane defects and lethality (McCall 2014, doi 10.1016/j.cell.2014.05.009).
- PFHR-9 mouse endodermal cells were used for the sulfilimine biochemistry (PMID 22842973).

**How well the models match human disease:**
- The ENU mouse closely reproduces human ASD, corneal opacity, microphthalmia, cataract and glaucoma.
- The null KO is more severe (anophthalmia) than most human cases. This may reflect the allele (an exon-1/promoter deletion vs the C-terminal truncation in the ENU line), background, or species differences.
- Neither mouse model reproduces the human neurodevelopmental features.
- Research uses: basement membrane biology; lens–cornea separation; testing whether bromide or matrix stabilization can rescue the phenotype.

**Resources:** MGI (Pxdn), IMPC, ZFIN and FlyBase records were not queried in this session.

---

## Key evidence quotes

| PMID | Quote |
|---|---|
| 21907015 | "Peroxidasin is an extracellular matrix-associated protein with peroxidase catalytic activity, and we confirmed localization of the protein to the cornea and lens epithelial layers." |
| 21907015 | "peroxidasin is essential for normal development of the anterior chamber of the eye" |
| 24939590 | "Defective peroxidasin has been shown to impair sulfilimine bond formation in collagen IV" |
| 24939590 | "it is most likely that the PXDN mutations in human patients compromise the integrity of the basement membrane of the lens and cornea by disrupting collagen IV formation." |
| 27409795 | "In a third family with developmental glaucoma a novel mutation (c.3496G>A; p.Gly1166Arg) was identified" |
| 22842973 | "These findings represent the first known function for peroxidasin and highlight a biosynthetic role for conventionally toxic hypohalous oxidants." |
| 24895407 | "Pxdn is involved in the consolidation of the basement membrane and lens epithelium adhesion" |
| 31817535 | "PXDN activity is essential in eye development" |

## Gaps and caveats

- No ICD or MeSH codes, gnomAD frequencies, ClinVar classifications, Orphanet prevalence, or numeric ontology IDs were retrieved.
- The variant list for Zazo-Seco 2020 (PMID 32015378) was not retrieved; the article page was blocked.
- The details for Zhu 2021 (PMID 33985410) come only from a search-abstract snippet.
- The primary zebrafish paper and the PMID for McCall 2014 were not retrieved.
- Choi 2015 contradicts itself on two points: p.Tyr398Thrfs*40 vs *67, and unilateral vs bilateral microphthalmia in Family 2.

## Sources
- Khan 2011, AJHG: https://pmc.ncbi.nlm.nih.gov/articles/PMC3169830/
- Choi 2015, EJHG: https://pmc.ncbi.nlm.nih.gov/articles/PMC4326713/
- Micheal 2016, PLoS One: https://pmc.ncbi.nlm.nih.gov/articles/PMC4943665/
- Zazo-Seco 2020, J Hum Genet: https://www.nature.com/articles/s10038-020-0726-x · https://www.pubmed.gov/32015378/
- Zhu 2021, Ophthalmic Genet: https://pubmed.ncbi.nlm.nih.gov/33985410/
- Yan 2014, HMG: https://pmc.ncbi.nlm.nih.gov/articles/PMC4189897/
- Kim 2019, IJMS: https://pmc.ncbi.nlm.nih.gov/articles/PMC6941041/
- Bhave 2012, Nat Chem Biol: https://www.nature.com/articles/nchembio.1038 · https://pmc.ncbi.nlm.nih.gov/articles/PMC4128002
- McCall 2014, Cell: https://news.vumc.org/2014/06/05/investigators-confirm-bromine-critical-role-in-tissue-development/
- Pxdn KO kidney studies: https://pmc.ncbi.nlm.nih.gov/articles/PMC5625101 · https://pmc.ncbi.nlm.nih.gov/articles/PMC7476726
- Gene and disease databases: https://www.ncbi.nlm.nih.gov/gene/7837 · https://www.genecards.org/card/PXDN · https://en.wikipedia.org/wiki/PXDN · https://databases.lovd.nl/shared/diseases/02066 · https://disease-ontology.org/term/DOID:0080612 · https://www.kegg.jp/entry/H01159 · https://www.ncbi.nlm.nih.gov/medgen/C3151617 · https://www.ncbi.nlm.nih.gov/medgen/344000 · https://rarediseases.org/?p=262622 · https://www.ncbi.nlm.nih.gov/gtr/genes/7837
- Cohort studies: https://pubmed.ncbi.nlm.nih.gov/39870121 · https://doi.org/10.3390/biomedicines13051222 · https://pubmed.ncbi.nlm.nih.gov/36939803/ · https://pmc.ncbi.nlm.nih.gov/articles/PMC13688408
- Microphthalmia/anophthalmia prevalence: https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-47

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 29 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010015` (4 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **anterior segment dysgenesis 7**
- `DOID:0080612` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **anterior segment dysgenesis 7**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0010015` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.
