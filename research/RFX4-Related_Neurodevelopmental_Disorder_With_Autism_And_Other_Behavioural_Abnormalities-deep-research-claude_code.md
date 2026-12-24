---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:09.853577'
end_time: '2026-12-24T08:39:10.309005'
duration_seconds: 360.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RFX4-Related Neurodevelopmental Disorder With Autism And Other Behavioural
    Abnormalities
  mondo_id: MONDO:0700362
  category: Mendelian
  causal_genes: RFX4
  omim_id: not recorded
  synonyms: not recorded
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
  - claude-opus-4-8
  web_search_requests: 18
  num_turns: 28
  total_cost_usd: 1.7721259150000002
  session_id: f90692ed-ce36-4ca6-8c6f-a7ecfc7f0c9d
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Read
  tool_calls: 37
  retrieval_calls: 31
  assistant_text_blocks: 9
citation_count: 16
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 6
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 4
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0700362
    reported_labels:
    - Disease
    ontology_label: RFX4-related neurodevelopmental disorder with autism and other
      behavioural abnormalities
  - term_id: GO:0042384
    reported_labels:
    - confirm in current GO
    ontology_label: GO_0042384
  obsolete_terms:
  - term_id: GO:0042384
    ontology_label: GO_0042384
    replaced_by: GO:0060271
  not_configured: 1
  not_configured_terms:
  - MGI:1918387
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RFX4-Related Neurodevelopmental Disorder With Autism And Other Behavioural Abnormalities
- **MONDO ID:** MONDO:0700362 (if available)
- **Causal gene(s):** RFX4
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RFX4-Related Neurodevelopmental Disorder With Autism And Other Behavioural Abnormalities** covering all of the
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

I'll research this disease thoroughly. Let me start by loading my search tools and running initial queries.

Let me fetch the key paper and run more targeted searches in parallel.

Let me check the proxy README and fetch the key paper from alternative sources.

Two open-access mirrors of the key paper surfaced. Let me fetch them.

The WebFetch proxy is refusing connections. Let me check the README for the fix.

Let me try fetching via curl through the proxy.

WebFetch and Bash are both restricted in this environment, but WebSearch returns rich summaries. I'll rely on targeted searches to extract the specific facts I need.

Let me look up the key ontology term IDs and a few remaining specifics before writing.

I now have a solid evidence base from the primary literature. Before writing, a note on method: in this environment direct page-fetching (WebFetch/curl) was blocked by the proxy, so I retrieved the primary-source content through the search engine's indexed summaries and quotations of those sources. I cite the primary papers (with PMIDs/DOIs) and flag where a figure could not be verified against full text. I'm writing the report now.

---

# Research Report: RFX4-Related Neurodevelopmental Disorder With Autism and Other Behavioural Abnormalities

**MONDO:0700362 · Causal gene: RFX4 (HGNC:9985)**

> **Methodological note / confidence caveat.** This is an ultra-rare, recently delineated gene–disease relationship. The entire human clinical literature rests essentially on **one cohort paper** (Harris et al., *Genetics in Medicine* 2021; PMID 33658631) plus a single earlier autism exome study that flagged RFX4 (De Rubeis et al. 2014; PMID 25363760). Most mechanistic understanding is extrapolated from **mouse, zebrafish and Xenopus models** of *Rfx4* and from the better-studied paralogues RFX3/RFX7. Where a statement comes from an animal model or a paralogue rather than from RFX4 patients, I say so. Many template sections (survival statistics, formal prevalence, QoL instruments, treatment trials, pharmacogenomics, prevention programs) **have no disease-specific data** and are marked as such rather than filled from general knowledge. Direct-fetch tools were blocked in this environment; primary-source facts below were obtained via search-engine indexing of those sources and should be verified against full text before clinical use.

---

## 1. Disease Information

**Overview.** RFX4-related neurodevelopmental disorder is a Mendelian neurodevelopmental condition caused by deleterious variants in **RFX4 (Regulatory Factor X4)**, a gene encoding a **winged-helix (RFX-type) DNA-binding transcription factor** that is a regulator of central-nervous-system development and ciliogenesis. The disorder is characterized by a core neurobehavioural phenotype of **global developmental delay / intellectual disability, autism spectrum disorder (ASD), attention-deficit/hyperactivity disorder (ADHD), and dysregulated behaviour**. It was delineated as part of a broader "RFX transcription factor" neurodevelopmental syndrome spanning RFX3, RFX4 and RFX7, reported by Harris et al. in *Genetics in Medicine* in 2021 ([PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Nature/GIM](https://www.nature.com/articles/s41436-021-01114-z)). The paper's title summarizes the phenotype: *"Disruption of RFX family transcription factors causes autism, attention-deficit/hyperactivity disorder, intellectual disability, and dysregulated behavior."*

**Key identifiers.**
- **MONDO:** MONDO:0700362 (as provided in the request; I was unable to independently retrieve the MONDO record in this session).
- **Causal gene:** RFX4 — **HGNC:9985**, **OMIM gene 603958**, **Ensembl ENSG00000111783**, **NCBI Gene 5992**, cytogenetic location **12q23.3** (Atlas of Genetics and Cytogenetics in Oncology and Haematology, [gene 72602](https://atlasgeneticsoncology.org/gene/72602/); Human Protein Atlas, [ENSG00000111783](https://www.proteinatlas.org/ENSG00000111783-RFX4/summary/gene), Ensembl coordinates chr12:106,583,004–106,762,803).
- **OMIM phenotype number:** Not recorded in the request, and I did not retrieve a dedicated OMIM phenotype MIM for an "RFX4-related" disorder (OMIM 603958 is the **gene** entry). Treat an OMIM phenotype number as **not established**.
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No RFX4-specific disease code was retrievable in this session; none appears to be assigned (the condition is captured generically under neurodevelopmental disorder / ASD / intellectual disability codes). Mark as **not available**.
- **SFARI Gene:** RFX4 is listed in the SFARI autism gene database with (per search indexing) a **"Suggestive Evidence" score (category 3S)** ([SFARI Gene: RFX4](https://gene.sfari.org/database/human-gene/RFX4)).

**Synonyms / alternative names.** None are formally recorded. Descriptive equivalents in use: "RFX4-related neurodevelopmental disorder," "RFX transcription factor–related neurodevelopmental disorder (RFX4)." The gene itself: *Regulatory Factor X4*; the principal brain isoform was historically called **RFX4_v3 / RFX4 transcript variant 3** (now RFX4 transcript variant 1, NM_001024918) in the mouse literature ([Blackshear et al. 2003, *Development*](https://cob.silverchair.com/dev/article/130/19/4539/42078/)).

**Nature of the evidence.** Primarily **individual patient–level data** aggregated into a small case series (clinical exome/genome findings plus phenotyping), supplemented by gene-level functional and model-organism resources. It is **not** derived from population EHR or large disease registries.

---

## 2. Etiology

**Primary cause (genetic).** The disorder is **monogenic**, caused by rare deleterious variants in **RFX4**. Harris et al. concluded that RFX3, RFX4 and RFX7 are causes of monogenic neurodevelopmental disease, with autism, intellectual disability and/or ADHD as the shared presentation ([PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/)). RFX4 is highly intolerant to loss-of-function variation (haploinsufficiency mechanism; see §4), consistent with a dominant, de-novo–predominant model.

**Genetic risk factors.**
- **Causal variants:** heterozygous de novo loss-of-function and missense/in-frame variants in RFX4 (see §4). A biallelic (homozygous) missense was reported in one consanguineous family.
- **Susceptibility/modifier loci:** None established specific to RFX4.

**Environmental risk factors.** **None identified.** No toxin, infectious, occupational, dietary or lifestyle exposure has been linked to RFX4-related disorder. Standard ASD/ID risk modifiers are not disease-specific here.

**Protective factors (genetic or environmental).** **None identified / not applicable.**

**Gene–environment interactions.** **No data.** No GxE interaction has been described for RFX4.

---

## 3. Phenotypes

Source for human frequencies: Harris et al. 2021 ([PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [SFARI RFX4](https://gene.sfari.org/database/human-gene/RFX4)). The RFX4 subgroup comprised **six individuals from four families** (per the SFARI summary of the published paper: *"identified six individuals from four families with variants in the RFX4 gene"*; all six had global developmental delay or intellectual disability, and five also had ASD). Per-phenotype percentages below are small-N and should be read as such.

| Phenotype | Type | Frequency in RFX4 individuals | Suggested HPO term |
|---|---|---|---|
| Global developmental delay / intellectual disability | behavioural/cognitive sign | **6/6** (all) | **HP:0001263 (Global developmental delay)** / **HP:0001249 (Intellectual disability)** |
| Autism spectrum disorder | behavioural | **5/6** | **HP:0000717 (Autism)** |
| ADHD | behavioural | reported in the combined cohort (ADHD part of the core triad); RFX4-specific count not separately verified | HP term for ADHD not verified in-session — leave unlabeled |
| Dysregulated / abnormal behaviour (incl. hypersensitivity to sensory stimuli, sleep problems) | behavioural | common across the RFX3/RFX4/RFX7 cohort ("behavioral phenotypes … strikingly similar") | not assigned |
| Microcephaly | physical/measurement | **1/6** (four normocephalic, one microcephalic per published text) | not assigned (verify HP:0000252) |
| Seizures / neuroimaging anomalies / dysmorphism | variable signs | *"presence of neuroimaging findings, seizures, and dysmorphisms varied between different RFX family members"* — not a fixed RFX4 feature | not assigned |

Key verbatim support (via indexing of the primary paper/SFARI):
- *"the behavioral phenotypes of individuals with RFX3, RFX4, and RFX7 were strikingly similar"* while *"presence of neuroimaging findings, seizures, and dysmorphisms varied between different RFX family members"* (Harris et al. 2021).
- *"hypersensitivity to sensory stimuli and sleep problems were also common"* (Harris et al. 2021).
- Head circumference (RFX4 subgroup): *"Four individuals were normocephalic, and one was microcephalic."* (Note: macrocephaly/microcephaly counts elsewhere in the paper refer to the **whole** RFX3/RFX4/RFX7 cohort, not RFX4 alone.)

**Onset:** congenital/early-childhood neurodevelopmental presentation (delay recognized in infancy/early childhood). **Severity:** variable — intellectual disability ranged from borderline to moderate across the cohort. **Progression:** non-progressive/static developmental disorder (no neurodegeneration reported). **Frequency qualifier:** the defining features (DD/ID, ASD) are near-constant; seizures/dysmorphism/microcephaly are inconstant.

**Quality-of-life impact:** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exist. Impact is inferred from the ID/ASD/ADHD burden (support needs for communication, learning, behaviour, daily functioning). Mark formal QoL metrics as **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene.** RFX4 (HGNC:9985; OMIM 603958; Ensembl ENSG00000111783; NCBI Gene 5992; 12q23.3). Encodes **transcription factor RFX4 (Regulatory Factor X4)**, a member of the RFX family bearing a **highly conserved winged-helix DNA-binding domain** that binds **X-box** promoter motifs ([GeneCards RFX4](https://www.genecards.org/card/RFX4); [Atlas of Genetics, gene 72602](https://atlasgeneticsoncology.org/gene/72602/)). RFX4 has been described as possibly acting more as a transcriptional **repressor** than activator in some contexts ([Wikipedia/UniProt-derived summary](https://wikiwand.com/en/articles/RFX4)). Multiple transcript isoforms exist; the brain-relevant isoform in mouse was historically "RFX4_v3."

**Pathogenic variants reported in RFX4 (human).** From Harris et al. 2021 and SFARI indexing:
- **De novo missense:** **p.(Arg79Ser)** and **p.(Thr362Ala)** (predicted damaging).
- **De novo in-frame deletion:** **p.(Tyr639_Ser643del)**.
- **Biallelic/homozygous missense:** **p.Thr247Met**, segregating in a **consanguineous family** (parents first cousins, each heterozygous and reportedly unaffected). *Note:* sources differ on whether 2 or 3 affected siblings carried this variant — treat the exact count as uncertain.
- **Earlier autism-exome variant:** a de novo missense **c.1508G>A p.(Arg503Gln)** in a simplex ASD proband from the Autism Sequencing Consortium (De Rubeis et al. 2014; [PMID 25363760](https://pubmed.ncbi.nlm.nih.gov/25363760/)). Transcript reference used in reporting: NM_213594.3 appears in ClinVar; canonical brain isoform NM_001024918.

**Variant classification (ACMG/AMP).** No RFX4 variant was retrievable as a formally "Pathogenic" ClinVar entry in this session; several ClinVar records are "not provided"/"benign" (e.g., [RCV000885557, c.44-7466C>G](https://www.ncbi.nlm.nih.gov/clinvar/RCV000885557), benign) and a few are tagged "RFX4-related disorder." The gene–disease relationship is graded **"Suggestive Evidence"** by SFARI. In short: small number of cases, mixed variant classes — overall evidence is **emerging, not definitive**.

**Variant types.** Missense, in-frame deletion, and predicted loss-of-function (LoF). The combined RFX cohort emphasized LoF plus damaging missense.

**Allele frequency / constraint.** RFX4 is reported to be **strongly constrained against loss-of-function** in gnomAD (search summaries indicate high LoF intolerance; one source cited **pLI ≈ 1.00**, i.e., predicted haploinsufficient — I could not directly verify the exact pLI/LOEUF/o-e in the gnomAD browser this session, so treat the precise numeric as **to-be-verified**). This constraint is the main population-genetic support for a haploinsufficiency mechanism.

**Somatic vs germline.** Germline (de novo or, rarely, biallelic inherited). No somatic/cancer role established for this disorder.

**Functional consequence.** Most consistent with **loss of function / haploinsufficiency** of a dosage-sensitive transcription factor; mouse data (§6, §15) show clear **gene-dosage effects**. A dominant-negative contribution for specific missense/in-frame alleles is plausible but not proven.

**Modifier genes:** none defined. **Epigenetic information:** no RFX4-specific methylation/histone data (no established "episignature"). **Chromosomal abnormalities:** disease is driven by point/small variants; no recurrent CNV/translocation described (though RFX4 falls within copy-number-variable regions catalogued generically in DECIPHER).

Suggested gene annotation: **HGNC:9985 (RFX4)**.

---

## 5. Environmental Information

- **Environmental factors:** none implicated.
- **Lifestyle factors:** none implicated.
- **Infectious agents:** none; not an infectious disease.

This is a monogenic disorder with **no known environmental/lifestyle/infectious contribution.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **germline RFX4 variant** (heterozygous de novo LoF/damaging missense/in-frame deletion, or biallelic missense) **leads to** reduced functional RFX4 transcription-factor dosage (haploinsufficiency). *[Supported by human genetics + gnomAD constraint; mechanism of individual missense alleles partly inferred.]*
2. Reduced RFX4 activity **results in** diminished binding of RFX4 to **X-box motifs** in promoters/enhancers of target genes, including **ciliogenesis genes** (e.g., *Ift172*, an intraflagellar-transport gene shown to be a direct Rfx4 target in mouse) and dorsal-midline patterning genes. *[Demonstrated in mouse: Ashique et al. 2009; Zhang et al. 2006.]*
3. Lower expression of IFT/cilia genes **leads to** **region-specific defects in primary cilium formation** in the developing CNS. *[Demonstrated in mouse/Xenopus; inferred for human.]*
4. Because primary cilia transduce **Sonic hedgehog (SHH)/GLI** signaling, defective regional ciliogenesis **results in** **aberrant SHH signaling and altered GLI3 activity**, producing **dorsoventral patterning defects** in telencephalon and spinal cord. *[Demonstrated in mouse: Ashique et al. 2009.]*
5. In parallel, loss of RFX4 **leads to** **failure of dorsal-midline brain structures** (notably the **subcommissural organ** and adjacent cortical hem/cerebral cortex), associated with **reduced Wnt7a/Wnt7b** expression in the cortical hem and dysregulation of **Wnt, BMP and retinoic-acid pathway** target genes. *[Demonstrated in mouse: Blackshear et al. 2003; Zhang et al. 2006.]*
6. Disrupted subcommissural-organ development **results in** impaired CSF flow through the aqueduct of Sylvius and, in mouse, **congenital hydrocephalus** (a dosage-dependent, model-organism phenotype — **not** a consistent reported feature in RFX4 patients). *[Mouse: Blackshear et al. 2003.]*
7. Collectively, abnormal neurodevelopmental patterning and circuit formation **leads to** the human clinical phenotype of **developmental delay/intellectual disability, autism, ADHD and dysregulated behaviour**. *[Human association: Harris et al. 2021; the precise cellular route from transcription-factor loss to these behaviours is inferred.]*

Branch point: step 2 diverges into a **cilia/SHH axis** (steps 3–4, chiefly ventral/dorsal neural-tube patterning) and a **direct dorsal-midline/Wnt–BMP axis** (step 5). Zebrafish work (Sedykh et al. 2018, [DOI 10.1002/dvdy.24613](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.24613)) reports Rfx4 acts in brain morphogenesis **both through and independently of ciliogenesis**, supporting the branch.

### Category detail
- **Molecular pathways:** SHH/GLI signaling (via cilia); Wnt (Wnt7a/Wnt7b); BMP; retinoic acid — the latter three identified as enriched among Rfx4_v3 target genes ([Zhang et al. 2006, *J Neurochem*, PMID 16893423](https://pubmed.ncbi.nlm.nih.gov/16893423/); [Ashique et al. 2009, *Sci Signal* 2(95):ra70](https://www.researchgate.net/publication/38065622_The_Rfx4_Transcription_Factor_Modulates_Shh_Signaling_by_Regional_Control_of_Ciliogenesis)).
- **Cellular processes:** primary **ciliogenesis** (suggested GO term **GO:0060271 (cilium assembly)** — note some ontology sources split this label with GO:0042384; verify in current GO); transcriptional regulation of CNS patterning; cell-fate specification at the dorsal midline.
- **Protein dysfunction:** loss/reduction of winged-helix DNA-binding transcription-factor function; impaired X-box binding.
- **Biochemical abnormality:** reduced transactivation/repression of RFX4 target promoters.
- **Metabolic / immune involvement:** none established for the neurodevelopmental disorder (the RFX family's HLA-class-II/immune role is chiefly RFX5/RFXAP/RFXANK, not RFX4).
- **Tissue:** developing neuroepithelium; dorsal midline (subcommissural organ, cortical hem).

### Molecular profiling
- **Transcriptomics:** microarray of Rfx4_v3-deficient mouse embryos (E10.5) identified target genes enriched in **Wnt, BMP and retinoic-acid** pathways (Zhang et al. 2006). *Ift172* confirmed as a direct target (Ashique et al. 2009).
- **Proteomics / metabolomics / lipidomics / single-cell / spatial / CRISPR screens:** **no RFX4-disease-specific datasets** retrievable.

Suggested ontology terms: **GO:0060271 (cilium assembly)** for the cellular process; **HGNC:9985 (RFX4)** for the gene. (UBERON term for subcommissural organ, CL ciliated-cell terms, and GO smoothened-signaling term were **not verified in-session** and are left unassigned to avoid guessing.)

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** the **brain / central nervous system** (nervous system). Human phenotype localizes to cognition, behaviour and neurodevelopment. Model-organism data implicate the **dorsal midline**, **telencephalon/cerebral cortex**, **cortical hem**, **subcommissural organ**, and **spinal cord/neural tube** (dorsoventral patterning) (Blackshear et al. 2003; Ashique et al. 2009; Sedykh et al. 2018).
- **Secondary involvement:** **ventricular system / CSF dynamics** — congenital hydrocephalus via aqueduct obstruction in mouse models (not a consistent human feature).
- **Tissue level:** neuroepithelium / developing neural tissue; ciliated cell populations.
- **Cell level:** **ciliated neuroepithelial cells** (primary-cilium-bearing); subcommissural-organ ependymal cells. (Specific CL identifiers not verified in-session.)
- **Subcellular level:** the **primary cilium / axoneme / basal body** (the organelle whose formation RFX4 supports) and the **nucleus** (site of RFX4 transcription-factor action). (GO cellular-component CURIEs not verified in-session.)
- **Lateralization:** the disorder is a **bilateral/diffuse** CNS neurodevelopmental process; no lateralization described.

Suggested terms pending verification: UBERON for subcommissural organ / telencephalon / neural tube; CL for ciliated neuroepithelial cell. I did not retrieve these CURIEs and therefore do not assign them.

---

## 8. Temporal Development

- **Onset:** **congenital / early childhood** — a developmental disorder recognized in infancy to early childhood (developmental delay, later ASD/ADHD/ID). Underlying lesion acts during **embryonic/fetal CNS development** (patterning stages, per models).
- **Onset pattern:** chronic/insidious (developmental), not acute.
- **Progression:** **static/non-progressive** neurodevelopmental disorder; no neurodegeneration reported. Severity is variable (borderline-to-moderate ID).
- **Course:** lifelong/chronic.
- **Critical period:** the **prenatal neurodevelopmental window** (neural-tube patterning, dorsal-midline and cilia-dependent morphogenesis) is the biologically critical period per model data; this limits postnatal "correction" of the primary lesion. No remission patterns described.

---

## 9. Inheritance and Population

- **Epidemiology:** **No prevalence or incidence figures exist.** Fewer than ~10 molecularly confirmed RFX4 individuals are in the literature (six in Harris et al. 2021 plus the De Rubeis 2014 proband). This is an **ultra-rare** condition; formal prevalence/incidence are **not available**.
- **Inheritance pattern:** predominantly **autosomal dominant, de novo** (heterozygous). One **autosomal recessive (biallelic)** family (homozygous p.Thr247Met in a consanguineous pedigree) is reported — so both dominant de-novo and, rarely, recessive mechanisms are described ([PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/)).
- **Penetrance / expressivity:** In the consanguineous family, **heterozygous carrier parents were reportedly unaffected** while homozygous children were affected — consistent with recessive action of that allele and/or **incomplete penetrance** of the heterozygous state. Expressivity is **variable** (ID severity, inconstant seizures/dysmorphism). Precise penetrance figures are **not established**.
- **Genetic anticipation:** not applicable (no repeat-expansion mechanism).
- **Germline mosaicism:** not reported.
- **Founder effects / carrier frequency:** none described; carrier frequency not defined (gnomAD shows strong LoF constraint, implying rare LoF carriers).
- **Consanguinity:** relevant in the one biallelic family (first-cousin parents).
- **Population demographics / geographic distribution / variant geography:** no enrichment in any ethnic group or region documented.
- **Sex ratio:** not established (small N). **Age distribution:** pediatric onset by definition.

---

## 10. Diagnostics

- **Diagnostic modality:** diagnosis is **molecular/genetic**, typically via **exome or genome sequencing** in a child presenting with developmental delay/ID ± ASD/ADHD. RFX4 is included in broad neurodevelopmental/ID/ASD gene panels on an emerging basis (given "Suggestive" gene-disease evidence). Single-gene testing is rarely the entry point.
  - **WES/WGS:** the de facto diagnostic route; the reported cases were ascertained through research/clinical exome and GeneMatcher-type cohorts ([PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/)).
  - **Gene panels / CMA / karyotype / FISH / mtDNA / repeat-expansion testing:** no RFX4-specific indication; CMA would only detect a rare CNV spanning RFX4.
- **Laboratory tests / biomarkers:** **none** — there is no biochemical biomarker, enzyme assay, metabolite, or circulating marker for RFX4-related disorder.
- **Imaging:** brain MRI is done to evaluate structural anomalies (midline/ventricular), but findings are **inconsistent** across RFX family cases; there is no pathognomonic imaging signature.
- **Electrophysiology / biopsy / omics diagnostics:** not applicable/not established (no episignature, no RNA/proteomic diagnostic).
- **Clinical criteria:** diagnosis combines a standard clinical assessment (ASD per DSM-5 criteria; ID; ADHD) **plus** a confirmatory RFX4 variant. There are no RFX4-specific consensus diagnostic criteria.
- **Differential diagnosis:** other monogenic ASD/ID disorders, including the paralogous **RFX3** and **RFX7** disorders (clinically similar behavioural phenotype per Harris et al.), and the broad class of transcription-factor/chromatin neurodevelopmental syndromes. Molecular testing distinguishes them.
- **Screening:** no newborn or population screening; **cascade/segregation testing** within a family is appropriate once a variant is found.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** **No disease-specific data.** There is no evidence of reduced survival in reported human cases; the condition is a static developmental disorder rather than a lethal or neurodegenerative one. (Mouse **homozygous nulls** are neonatally lethal, but this does **not** translate to the human heterozygous disorder.)
- **Morbidity / disability:** principal morbidity is **lifelong intellectual disability, autism and behavioural dysregulation**, with associated functional/support needs (communication, learning, adaptive behaviour, sleep). No formal disability/ICF metrics published.
- **Complications:** behavioural comorbidities (sensory hypersensitivity, sleep disturbance); seizures in a subset of the broader cohort.
- **Recovery:** the underlying developmental lesion is not reversible; management is supportive (see §12).
- **Prognostic factors / biomarkers:** none defined; variant type (LoF vs missense) and zygosity may modulate severity but N is too small to establish prognostic rules.
- **QoL measures:** none published.

---

## 12. Treatment

**There is no disease-specific or gene-targeted therapy.** Management is **symptomatic and supportive**, following standard care for ASD, intellectual disability and ADHD.

- **Pharmacotherapy:** no RFX4-specific drug. Symptom-directed options follow general ASD/ADHD practice (e.g., stimulants/non-stimulants for ADHD symptoms; agents for irritability/sleep as clinically indicated) — **not** validated in RFX4-related disorder specifically.
- **Pharmacogenomics:** no RFX4-specific PGx.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none; **no clinical trials** for RFX4-related disorder were identified (ClinicalTrials.gov yielded no RFX4-specific NCT in this session).
- **Surgical/interventional:** not applicable to the core disorder (the hydrocephalus requiring shunting is a **mouse-model** phenotype, not a consistent human feature).
- **Supportive / rehabilitative:** the mainstay — **early intervention, special education, speech-language therapy, occupational therapy, physical therapy, behavioural therapy (e.g., ABA-type)**, and management of sleep and sensory issues. Genetic counselling for the family.
- **Treatment outcomes / response rates / adverse events:** no disease-specific data.
- **Treatment strategy / personalized medicine:** no genotype-guided algorithm exists.

NCIT intervention CURIEs are not assigned here because I did not verify specific NCIT identifiers in-session, and no RFX4-specific intervention exists to annotate.

---

## 13. Prevention

- **Primary prevention:** none possible for a mostly de novo genetic disorder.
- **Secondary prevention / early detection:** early developmental surveillance enables earlier intervention but does not prevent the disorder.
- **Immunization / behavioural / public-health / environmental / prophylaxis:** not applicable (no environmental contribution, not infectious).
- **Genetic screening / reproductive options:** for families with an identified RFX4 variant (particularly the recessive consanguineous scenario or a parent with germline risk), **genetic counselling**, **cascade testing**, and reproductive options such as **prenatal diagnosis or preimplantation genetic testing (PGT)** are theoretically applicable; recurrence risk is low for de novo cases (apart from rare germline mosaicism) and up to 25% for the biallelic recessive scenario.
- **Risk stratification:** not applicable at population level.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologues:** RFX4 is conserved across vertebrates. Orthologues used in disease modelling: **mouse *Rfx4*** (NCBI Gene 71137; **MGI:1918387**, [MGI marker](https://www.informatics.jax.org/marker/MGI:1918387)), **zebrafish *rfx4*** ([Sedykh et al. 2018](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.24613)), and **Xenopus laevis RFX4** (reported essential for ciliogenesis and neural-tube closure).
- **Natural (spontaneous) disease in animals / breeds / veterinary relevance:** **no naturally occurring RFX4 disease** in companion animals or wildlife was identified (no OMIA entry retrieved); animal involvement is limited to **engineered laboratory models**. No VBO breed association.
- **Comparative biology:** mouse *Rfx4* loss causes **subcommissural-organ agenesis and congenital hydrocephalus** plus dorsal-midline/neural-tube patterning defects (a more structural phenotype than the human behavioural one) — illustrating conserved roles in CNS midline/cilia biology but divergent clinical readouts across species.
- **Evolutionary conservation of mechanism:** the RFX→X-box→ciliogenesis/SHH axis is deeply conserved (RFX factors regulate ciliary genes across metazoa), supporting cross-species mechanistic inference.
- **Zoonotic potential / cross-species transmission:** not applicable.

---

## 15. Model Organisms

RFX4-relevant models are well developed and underpin most mechanistic knowledge:

**Mouse (*Mus musculus*; NCBI Gene 71137; MGI:1918387)**
- **Rfx4_v3 transgene-insertion / isoform-deficient model** (Blackshear et al. 2003, *Development* 130(19):4539–4552, [link](https://cob.silverchair.com/dev/article/130/19/4539/42078/)): a transgene inserted into an intron disrupted the brain-specific **Rfx4_v3** isoform. Phenotype is **gene-dosage-graded** — *"Graded phenotypic response to partial and complete deficiency of a brain-specific transcript variant of the winged helix transcription factor RFX4."* **Heterozygotes:** failure of **subcommissural-organ** formation and **congenital (non-communicating) hydrocephalus**. **Homozygotes:** loss of dorsal-midline cortical structures (including the SCO) and **neonatal lethality**; dorsal-midline/cortical hypoplasia at E12.5 with reduced **Wnt7a/Wnt7b** in the cortical hem.
- **Target-gene identification** (Zhang et al. 2006, *J Neurochem*, [PMID 16893423](https://pubmed.ncbi.nlm.nih.gov/16893423/)): microarray of Rfx4_v3-deficient embryos (E10.5); validated targets enriched in **Wnt, BMP and retinoic-acid** pathways; **Foxj1** identified as a direct RFX4 target in a conditional (Sox2-Cre) model, linking RFX4 loss to decreased *Foxj1* and hydrocephalus.
- **Rfx4 L298P point mutant** (Ashique et al. 2009, *Science Signaling* 2(95):ra70, [summary](https://www.researchgate.net/publication/38065622_The_Rfx4_Transcription_Factor_Modulates_Shh_Signaling_by_Regional_Control_of_Ciliogenesis)): **dorsoventral patterning defects** in ventral spinal cord and telencephalon via aberrant **SHH/GLI3** signaling; **Ift172** shown to be a **direct Rfx4 transcriptional target**, establishing RFX4 as a *"regionally specific transcriptional regulator of ciliogenesis and thus … a regionally specific modulator of Shh signaling."*
- **Conditional/dosage models** confirm homozygotes > heterozygotes in severity.

**Zebrafish (*Danio rerio*; *rfx4*)** — Sedykh et al. 2018, *Developmental Dynamics*, [DOI 10.1002/dvdy.24613](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.24613): Rfx4 required for **brain morphogenesis**, acting **both via and independently of ciliogenesis**; zygotic *rfx4* loss did **not** block forebrain development in that context (possible maternal contribution/RFX redundancy).

**Xenopus laevis** — reported requirement of RFX4 for **ciliogenesis and neural-tube closure** (consistent with the mouse cilia role).

**Model characteristics / limitations.**
- **Recapitulation:** models robustly reproduce the **developmental/structural CNS** roles (cilia, SHH, dorsal midline) and demonstrate dosage sensitivity, validating haploinsufficiency.
- **Limitation:** the **behavioural human phenotype (ASD/ADHD/ID/dysregulated behaviour)** is not directly captured; mouse readouts are structural (SCO agenesis, hydrocephalus, patterning), which are **not** consistent human features. Much work centers on a single isoform (Rfx4_v3), so isoform-specific effects may not generalize.

**Resources:** MGI ([MGI:1918387](https://www.informatics.jax.org/marker/MGI:1918387)); ZFIN (zebrafish *rfx4*). Suggested annotations: mouse **NCBI Gene 71137 / MGI:1918387**.

---

## Consolidated Ontology Term Suggestions (verified in-session only)

| Concept | CURIE (label) | Status |
|---|---|---|
| Causal gene | **HGNC:9985 (RFX4)** | verified (Atlas of Genetics) |
| Disease | **MONDO:0700362** | from request (not independently verified in-session) |
| Autism | **HP:0000717 (Autism)** | verified |
| Intellectual disability | **HP:0001249 (Intellectual disability)** | verified |
| Global developmental delay | **HP:0001263 (Global developmental delay)** | verified |
| Ciliogenesis (cellular process) | **GO:0060271 (cilium assembly)** | verified, with noted label/ID ambiguity vs GO:0042384 — confirm in current GO |

Terms intentionally **left unassigned** (not retrievable/verifiable in-session, not guessed): HPO term for ADHD and for microcephaly; GO cellular-component (primary cilium, nucleus) and smoothened-signaling terms; CL ciliated-cell terms; UBERON terms for subcommissural organ, telencephalon, cortical hem, neural tube; NCIT intervention terms; CHEBI terms.

---

## Key References
- **Harris HK, Nakayama T, Lai J, et al.** "Disruption of RFX family transcription factors causes autism, attention-deficit/hyperactivity disorder, intellectual disability, and dysregulated behavior." *Genetics in Medicine* 2021;23(6):1028–1040. **PMID 33658631**; PMC9472083; DOI 10.1038/s41436-021-01114-z. [PubMed](https://pubmed.ncbi.nlm.nih.gov/33658631/) · [GIM/Nature](https://www.nature.com/articles/s41436-021-01114-z) — *core human cohort; RFX4 variants and phenotype.*
- **De Rubeis S, et al.** "Synaptic, transcriptional and chromatin genes disrupted in autism." *Nature* 2014. **PMID 25363760** — [PubMed](https://pubmed.ncbi.nlm.nih.gov/25363768/) — *earlier de novo RFX4 missense (p.Arg503Gln) in an ASD proband.*
- **Blackshear PJ, Graves JP, Stumpo DJ, Cobos I, Rubenstein JL, Zeldin DC.** "Graded phenotypic response to partial and complete deficiency of a brain-specific transcript variant of the winged helix transcription factor RFX4." *Development* 2003;130(19):4539–4552. [link](https://cob.silverchair.com/dev/article/130/19/4539/42078/) — *mouse SCO/hydrocephalus, dosage effect.*
- **Zhang D, et al.** "Identification of potential target genes for RFX4_v3, a transcription factor critical for brain development." *J Neurochem* 2006. **PMID 16893423** — [PubMed](https://pubmed.ncbi.nlm.nih.gov/16893423/) — *Wnt/BMP/RA targets; Foxj1.*
- **Ashique AM, et al.** "The Rfx4 transcription factor modulates Shh signaling by regional control of ciliogenesis." *Science Signaling* 2009;2(95):ra70 — [summary](https://www.researchgate.net/publication/38065622) — *Ift172 target; SHH/cilia mechanism.*
- **Sedykh I, et al.** "Zebrafish Rfx4 controls dorsal and ventral midline formation in the neural tube." *Developmental Dynamics* 2018. [DOI 10.1002/dvdy.24613](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.24613).
- **SFARI Gene: RFX4** — [gene.sfari.org/database/human-gene/RFX4](https://gene.sfari.org/database/human-gene/RFX4) — *gene-disease score (Suggestive/3S), variant list.*
- Gene identifier sources: [Atlas of Genetics (gene 72602)](https://atlasgeneticsoncology.org/gene/72602/); [Human Protein Atlas ENSG00000111783](https://www.proteinatlas.org/ENSG00000111783-RFX4/summary/gene); [MGI:1918387](https://www.informatics.jax.org/marker/MGI:1918387).

---

### Summary of gaps (explicitly not available for this disease)
Formal OMIM phenotype / Orphanet / ICD / MeSH disease codes; prevalence and incidence; sex ratio; penetrance figures; QoL instrument data; survival/mortality; disease-specific biomarkers, imaging signature, or episignature; any approved or trial therapy; pharmacogenomics; prevention programs; naturally occurring animal disease. These reflect the condition's ultra-rare, recently described status rather than omission.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 6 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0700362` (3 mentions) - the report calls it "Disease"; MONDO calls it **RFX4-related neurodevelopmental disorder with autism and other behavioural abnormalities**
- `GO:0042384` (2 mentions) - the report calls it "confirm in current GO"; GO calls it **GO_0042384**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0042384` (GO_0042384) (2 mentions) - replaced by `GO:0060271`

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1918387` (9 mentions)