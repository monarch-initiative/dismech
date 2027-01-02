---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:24.012748'
end_time: '2026-12-23T19:57:33.514630'
duration_seconds: 549.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex I Deficiency, Nuclear Type 25
  mondo_id: MONDO:0032629
  category: Mendelian
  causal_genes: NDUFB3
  omim_id: OMIM:618246
  synonyms: MC1DN25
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
  web_search_requests: 3
  num_turns: 23
  total_cost_usd: 1.7371977650000003
  session_id: f59cefea-6d89-46ae-b6e5-23399d237090
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 81
  retrieval_calls: 77
  assistant_text_blocks: 10
citation_count: 7
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 9
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 25
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: GO:0042776
    reported_labels:
    - reduced oxidative-phosphorylation ATP output
    - proton motive force-driven mitochondrial ATP synthesis
    - Proton motive force-driven mitochondrial ATP synthesis
    ontology_label: proton motive force-driven mitochondrial ATP synthesis
  - term_id: CL:0000057
    reported_labels:
    - fibroblasts
    - Patient-derived fibroblast and other mutant cell lines
    - Fibroblast
    ontology_label: fibroblast
  labels_variant: 5
  not_configured: 3
  not_configured_terms:
  - OMIM:618246
  - DOID:0112067
  - NC_000002.12:201078945
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex I Deficiency, Nuclear Type 25
- **MONDO ID:** MONDO:0032629 (if available)
- **Causal gene(s):** NDUFB3
- **OMIM:** OMIM:618246
- **Synonyms:** MC1DN25
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex I Deficiency, Nuclear Type 25** covering all of the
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

I'll research this disease now, starting with the key databases. Let me run several searches in parallel.

Let me fetch the key primary sources in parallel.

Many sources are blocked. Let me check the proxy README and try NCBI E-utilities / Europe PMC which usually work.

Let me try Europe PMC and NCBI E-utilities APIs directly via curl, which are designed for programmatic access.

Let me try Europe PMC (programmatic, usually not bot-blocked) and other accessible mirrors via the fetch agent.

Europe PMC full text works. Let me get the Calvo 2012 paper (correct ID) and gene reference data via Europe PMC/Ensembl endpoints.

Let me retry the two papers (500s are often transient) and get gene/protein IDs from the EBI proteins API (same host that worked).

The EBI proteins API works per-accession. Let me verify the NDUFB3 UniProt record and fetch the Haack paper PDF for patient details.

Now let me retrieve ontology term IDs (HPO, UBERON, CL, CHEBI, MONDO) via the EBI OLS API, which is on the reachable host, plus current gnomAD data.

I now have sufficient primary-source material. Writing the report.

---

# Research Report: Mitochondrial Complex I Deficiency, Nuclear Type 25 (MC1DN25)

**Interpretation note:** This report covers the autosomal recessive disorder caused by biallelic variants in the nuclear gene **NDUFB3** (NADH:ubiquinone oxidoreductase subunit B3, a complex I accessory/supernumerary subunit), cataloged as **OMIM:618246 / MONDO:0032629**. The disease is defined almost entirely by a single recurrent variant, **NDUFB3 c.64T>C (p.Trp22Arg)**. Nearly all human clinical knowledge derives from three primary reports: Calvo et al. 2012 (first case), Haack et al. 2012 (second case), and Alston et al. 2016 (the defining 10-patient cohort). Because the entity is so new and rare, several template sections (e.g., model organisms, epigenetics, detailed epidemiology, prognostic biomarkers) have little or no published data; these are flagged explicitly rather than filled from memory.

**Evidence-access caveat:** OMIM, gnomAD, MedlinePlus, and NCBI Gene web pages were not retrievable in this session (bot-challenge/proxy blocks). The findings below are built from the Alston 2016 full text (via Europe PMC), the Calvo and Haack abstracts (via Europe PMC), the UniProt record O43676, the ClinVar record VCV000252575, and the EBI Ontology Lookup Service. Claims are cited to what was actually retrieved.

Key sources:
- Alston CL, Howard C, Oláhová M, et al. "A recurrent mitochondrial p.Trp22Arg NDUFB3 variant causes a distinctive facial appearance, short stature and a mild biochemical and clinical phenotype." *J Med Genet* 2016;53(9):634–641. PMID 27091925; DOI [10.1136/jmedgenet-2015-103576](https://www.doi.org/10.1136/jmedgenet-2015-103576); [PMC5013090](https://pmc.ncbi.nlm.nih.gov/articles/PMC5013090). **(human clinical — defining cohort, full text read)**
- Calvo SE, Compton AG, Hershman SG, et al. "Molecular diagnosis of infantile mitochondrial disease with targeted next-generation sequencing." *Sci Transl Med* 2012;4(118):118ra10. PMID [22277967](https://pubmed.ncbi.nlm.nih.gov/22277967/); DOI 10.1126/scitranslmed.3003310. **(human clinical + in vitro — first case; abstract read)**
- Haack TB, Haberberger B, Frisch EM, et al. "Molecular diagnosis in mitochondrial complex I deficiency using exome sequencing." *J Med Genet* 2012;49(4):277–283. PMID [22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/); DOI 10.1136/jmedgenet-2012-100846. **(human clinical + in vitro — second case; abstract read)**
- UniProt entry [O43676 (NDUB3_HUMAN)](https://www.ebi.ac.uk/proteins/api/proteins/O43676). **(curated protein record)**
- ClinVar [VCV000252575](https://www.ncbi.nlm.nih.gov/clinvar/variation/252575/). **(variant classification)**

---

## 1. Disease Information

**Overview.** MC1DN25 is an autosomal recessive form of isolated mitochondrial respiratory chain complex I (NADH:ubiquinone oxidoreductase) deficiency caused by biallelic loss-of-function/missense variants in *NDUFB3*, which encodes an accessory subunit of complex I (UniProt O43676; disease annotation "Mitochondrial complex I deficiency, nuclear type 25 (MC1DN25), MIM 618246," per the [UniProt record](https://www.ebi.ac.uk/proteins/api/proteins/O43676)). Isolated complex I deficiency is the single most common biochemical signature of paediatric mitochondrial disease; the Alston 2016 abstract opens: *"Isolated Complex I deficiency is the most common paediatric mitochondrial disease presentation"* (PMID 27091925). The NDUFB3 subtype is notable for being, in most reported patients, **milder than typical complex I deficiency** — characterized by short stature, a distinctive facial gestalt, intrauterine growth restriction, and episodic metabolic crises with generally good long-term survival.

**Key identifiers:**
- OMIM phenotype: **618246** (MITOCHONDRIAL COMPLEX I DEFICIENCY, NUCLEAR TYPE 25; MC1DN25)
- OMIM gene: **603839** (NDUFB3)
- MONDO: **MONDO:0032629** (mitochondrial complex I deficiency, nuclear type 25) — confirmed via EBI OLS; parent term MONDO:0100133 (mitochondrial complex I deficiency)
- ClinVar conditions list this under "Mitochondrial complex I deficiency nuclear type 25 (OMIM 618246)" and "Nicotinamide adenine dinucleotide coenzyme Q reductase deficiency" ([VCV000252575](https://www.ncbi.nlm.nih.gov/clinvar/variation/252575/))
- A Disease Ontology entry exists ([DOID:0112067](https://disease-ontology.org/term/DOID:0112067)); MedGen concept C4748806
- ICD-10/ICD-11, MeSH: no NDUFB3-specific code retrieved. The general category maps to mitochondrial metabolic/respiratory-chain disorders (not specific to type 25); I did not retrieve a verified specific code and do not assert one.

**Synonyms / alternative names:** MC1DN25; NDUFB3-related NADH dehydrogenase (ubiquinone) 1 beta subcomplex subunit 3 deficiency (IEMbase term "0702"); NDUFB3-related complex I deficiency.

**Data provenance:** Information is derived from **aggregated disease-level case reports and a small case series** (individual patient descriptions pooled across families), not from population EHR datasets.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic and recessive: biallelic pathogenic variants in *NDUFB3* (HGNC:7698; the UniProt record notes "autosomal recessive transmission"). The overwhelmingly dominant allele is the recurrent **c.64T>C (p.Trp22Arg)** missense change. In the Alston 2016 cohort, **all 10 patients from 8 families were homozygous** for c.64T>C (PMID 27091925). The first patient (Calvo 2012) was homozygous; the second (Haack 2012) was compound heterozygous, carrying p.Trp22Arg plus a second truncating allele (UniProt annotates a second MC1DN25 variant VAR_078940, a deletion of residues 70–98, consistent with a truncating/nonsense allele; O43676).

**Genetic risk factors.** The only established causal determinant is *NDUFB3* genotype. Haplotype analysis in Alston 2016 indicated **multiple independent occurrences** of c.64T>C plus a founder haplotype ("a"), heterozygous in 8/10 and homozygous in 1/10 cases. No modifier genes or susceptibility loci have been established.

**Environmental / triggering factors.** There is no environmental cause of the disease; however, **intercurrent illness (especially viral infection) precipitates acute metabolic decompensation.** In Alston 2016, patient 1 collapsed with RSV-positive respiratory failure and hypoglycaemia at 8 weeks; patient 10 collapsed with rhinovirus bronchiolitis and severe pulmonary hypertension at 5.5 months; patient 4 had ketotic hypoglycaemia during a vomiting illness (PMID 27091925). Catabolic stress (fasting, vomiting, febrile illness) is the practical trigger for crises.

**Protective factors.** The authors propose a molecular basis for the unusually mild course: on BN-PAGE, **some fully assembled complex I persists** in patient muscle, "in stark contrast" to many structural complex I defects, which "could provide an explanation for the milder clinical phenotypes" (PMID 27091925). No dietary/genetic protective factors are established.

**Gene–environment interaction.** The practical interaction is clear: a fixed enzymatic deficit (reduced but non-zero complex I activity) is clinically silent or mild at baseline but is unmasked as life-threatening crisis by the increased energy demand/catabolism of infection or fasting (PMID 27091925). No formal GxE studies exist.

---

## 3. Phenotypes

All frequencies below are from the Alston 2016 cohort of 10 patients unless otherwise noted. Note the abstract's framing: patients have *"short stature (<9th centile)"* and *"similar facial features"*, and the paper states *"There were no seizures, ataxia or other neurological deficit noted"* (PMID 27091925).

| Phenotype | Type | Frequency (cohort) | Onset / course | HPO term |
|---|---|---|---|---|
| Short stature (<9th centile) | physical/growth | 10/10 (100%) | congenital/early; persistent | HP:0004322 (Short stature) |
| Prominent forehead | dysmorphism | 10/10 | congenital | HP:0011220 (Prominent forehead) |
| Abnormal philtrum (smooth/"poorly defined"/long-thin) | dysmorphism | 10/10 | congenital | HP:0000319 (Smooth philtrum) |
| Deep-set eyes | dysmorphism | reported in all photographed | congenital | HP:0000490 (Deeply set eye) |
| Low-set ears | dysmorphism | reported (Fig 1/Discussion) | congenital | HP:0000369 (Low-set ears) |
| Intrauterine growth restriction / low birth weight | growth | 7–8/10 IUGR; 8/10 <2nd centile birthweight (80%) | prenatal | HP:0001511 (Fetal growth restriction) |
| Lactic acidosis / transient hyperlactataemia | lab abnormality | episodic (no fixed count; patient 1 max lactate 14 mmol/L; patients 8–9 normal) | episodic, illness-linked | HP:0003128 (Lactic acidosis) |
| Feeding difficulties | sign | ~3/10 | neonatal/infancy | HP:0011968 (Feeding difficulties) |
| Failure to thrive / weight faltering | sign | ~3/10 | infancy | HP:0001508 (Failure to thrive) |
| Hypoglycaemia (often ketotic) | lab abnormality | ≥2/10 | infancy, with illness | HP:0001943 (Hypoglycemia) |
| Hypertrophic cardiomyopathy (often resolving) | sign | ≥2/10 (patients 2, 3) | infancy; "resolved with time" | HP:0001639 (Hypertrophic cardiomyopathy) |
| Wolff–Parkinson–White | sign | 1/10 (patient 8) | childhood (found on screening) | HP:0001716 (Wolff-Parkinson-White syndrome) |
| Pulmonary hypertension | sign | 2/10 (patients 1, 10) | infancy, with crisis | HP:0002092 (Pulmonary arterial hypertension) |
| Developmental delay / learning difficulty | behavioral/neuro | 1/10 (patient 5) | childhood | HP:0001263 (Global developmental delay) |
| Ragged-red fibres / mitochondrial proliferation on muscle biopsy | histopathology | present in available biopsies | — | HP:0003200 (Ragged-red muscle fibers) |
| Decreased complex I enzyme activity | lab abnormality | all with muscle tested (24–36%) | congenital | HP:0011923 (Decreased activity of mitochondrial complex I) |

**Severe end of the spectrum (literature cases, not the cohort):**
- Calvo 2012 patient: severe infantile presentation; the gene-level summaries indicate hypotonia, poor feeding and significant lactic acidosis, with **death at ~4 months** (PMID 22277967; corroborated by the Alston 2016 literature comparison, PMID 27091925). HPO: HP:0001252 (Hypotonia).
- Haack 2012 patient: encephalopathy, myopathy, hypotonia, developmental delay and lactic acidosis, with complex I fibroblast activity ~17% of normal (PMID 22499348). A deceased sib of cohort patients 6/7 "died on day 2 of life with profound lactic acidosis and multiorgan failure" (no DNA available; PMID 27091925).

**Phenotype characteristics (summary):** Onset ranges from **neonatal/prenatal** (growth restriction, dysmorphism, rare lethal neonatal crisis) to **recognition in childhood** for short stature alone (sibs 8–9). Severity is **variable** — from lethal (Calvo case, neonatal sib death) to mild/good outcome (most of the cohort). Course is characteristically **episodic/relapsing** (crises during illness) on a background of stable, non-progressive mild disease: *"The majority of patients presented following a life-threatening metabolic crisis early in life followed by a period of sustained improvement"* (PMID 27091925).

**Quality-of-life impact:** Not formally measured (no EQ-5D/SF-36 data). Qualitatively, most cohort patients are *"well, with good levels of energy, attaining developmental milestones and making good progress at school"* (PMID 27091925); short stature and crisis-prone infancy are the main burdens.

---

## 4. Genetic / Molecular Information

**Causal gene.** *NDUFB3* — NADH:ubiquinone oxidoreductase subunit B3 (alt: NADH dehydrogenase [ubiquinone] 1 beta subcomplex subunit 3; "Complex I-B12 / CI-B12 / NADH-ubiquinone oxidoreductase B12 subunit").
- HGNC: **HGNC:7698**; NCBI GeneID: **4709**; Ensembl gene: **ENSG00000119013**; UniProt: **O43676**; MANE-Select transcript **ENST00000237889.9** / protein ENSP00000237889.4; RefSeq protein NP_002482.1 (all from UniProt O43676).
- Cytogenetic location: chromosome **2** (UniProt Proteomes component "Chromosome 2"; ClinVar maps to chr2). The literature/clinical databases place NDUFB3 at 2q33.1; I confirmed chromosome 2 but did not independently retrieve the band from a primary record.
- Genomic coordinates of the variant: **GRCh38 chr2:201,078,946 (NC_000002.12:201078945:T:C); GRCh37 chr2:201,943,669** (ClinVar VCV000252575; Alston 2016 reports chr2(hg38):g.201078946T>C).
- Gene OMIM allelic variant: OMIM **603839.0001** (ClinVar cross-reference).

**Pathogenic variants.**
- **c.64T>C, p.Trp22Arg** — RefSeq nomenclature **NM_002491.3(NDUFB3):c.64T>C (p.Trp22Arg)**; dbSNP **rs142609245**; ClinGen allele **CA2052282**; UniProt variant **VAR_078939** ("in MC1DN25; dbSNP:rs142609245").
  - Variant type: **missense** (ClinVar "molecular consequence: missense variant").
  - ACMG/clinical classification: **Pathogenic/Likely pathogenic**, review status "criteria provided, multiple submitters, no conflicts," 21 SCVs / 7 RCVs, last evaluated 2026-08-19 (ClinVar VCV000252575).
  - Functional consequence: destabilizes complex I assembly (loss-of-function–type effect with residual partial assembly); see §6.
- **Second allele (truncating), compound-het in Haack 2012 patient** — UniProt **VAR_078940**, annotated as a deletion of residues 70–98 (MC1DN25), consistent with the p.Gly70*-type truncating allele referenced by Alston 2016 (O43676; PMID 22499348; PMID 27091925).

**Allele frequency (population databases).** The variant is rare. From Alston 2016 (access date 23 Feb 2016): ExAC non-Finnish European 69/66,604 (0.1%), African 2/10,390 (0.02%), Latino 1/11,568 (0.01%), South Asian 9/16,484 (0.05%); ExAC global "0/81/121,214 (hom/het/alleles); MAF = 6.6×10⁻⁴"; ESP6500 European 14/8,586 (0.16%), African-American 2/4,404 (0.05%); **"no homozygous cases recorded on either ESP6500 or ExAC"** (PMID 27091925). ClinVar aggregates several frequency values (ExAC 0.00067; gnomAD exomes 0.00085–0.00169; gnomAD 0.00113–0.00116; TOPMed 0.00111; NHLBI ESP 0.00123; 1000 Genomes minor allele C 0.00040; VCV000252575). A single authoritative current gnomAD global frequency and homozygote count could not be retrieved (gnomAD was inaccessible this session).

**Somatic vs germline:** Germline, inherited (recessive). No somatic/cancer role established for this disease (though *NDUFB3* expression has been studied in unrelated cancer/ischemia contexts, not relevant here).

**Modifier genes / epigenetics / chromosomal abnormalities:** None established. No DNA-methylation or histone-modification data specific to MC1DN25 were retrieved. One post-translational regulatory note of mechanistic interest: NDUFB3 undergoes **histidine methylation by METTL9 (His5/His7/His9) that enhances complex I-mediated respiration** (UniProt O43676, citing PMID 33563959) — relevant to protein biology but not shown to modify disease. No large structural/chromosomal abnormalities are associated.

---

## 5. Environmental Information

- **Environmental toxins/radiation/occupational:** None causal. No CTD/EPA associations apply to this monogenic disorder.
- **Infectious agents:** Not causal, but **intercurrent viral infections are the principal precipitants of acute decompensation** — documented RSV and rhinovirus triggers in cohort patients (PMID 27091925). NCBI Taxonomy: Human respiratory syncytial virus and Rhinovirus (specific taxon IDs not retrieved).
- **Lifestyle factors:** In affected infants/children, catabolic stress (fasting, vomiting, intercurrent illness) precipitates crises; avoidance of prolonged fasting is the practical corollary. No adult lifestyle-risk data exist.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A biallelic *NDUFB3* variant (most often homozygous **c.64T>C / p.Trp22Arg**) alters the NDUFB3 accessory subunit protein → **results in** a destabilized/dysfunctional subunit. *(demonstrated: rescue by wild-type cDNA, below)*
2. Loss of functional NDUFB3 **leads to** impaired assembly/stability of mitochondrial respiratory chain **complex I** (NADH:ubiquinone oxidoreductase). On BN-PAGE, fully assembled complex I is reduced with accumulation of partially assembled intermediates (~650 kDa); immunoblot shows decreased complex I subunits NDUFB8 and NDUFA9 while complexes II–V are normal (PMID 27091925). *(demonstrated in patient muscle)*
3. Reduced complex I **results in** decreased NADH:ubiquinone oxidoreductase activity — residual **~24–36% of control in cohort muscle**, ~17% in the Haack fibroblast case — i.e., **isolated complex I deficiency** (HP:0011923) (PMID 27091925; PMID 22499348).
4. Impaired complex I **leads to** reduced electron transfer from NADH to ubiquinone (GO:0006120), diminished proton-motive force and **reduced oxidative-phosphorylation ATP output** (GO:0042776); the branch here is that NADH cannot be efficiently reoxidized. *(inferred from enzymology)*
5. Accumulating NADH/redox imbalance **results in** a shift to anaerobic glycolysis and **lactate accumulation → lactic acidosis** (HP:0003128), especially when energy demand rises during illness (PMID 27091925). *(inferred mechanism, consistent with observed episodic lactataemia)*
6. Cellular energy deficit, most acutely under catabolic/infectious stress, **leads to** the organ manifestations — growth restriction, feeding/weight faltering, episodic cardiomyopathy, pulmonary hypertension, and life-threatening metabolic crises (PMID 27091925).
7. **Branch (severity):** because some fully assembled complex I persists (unlike null structural defects), residual capacity is often sufficient between crises → **leads to** the characteristically mild/good-outcome course in most patients (PMID 27091925).

**Molecular pathways / biochemistry:** Mitochondrial electron transport chain, complex I (Reactome "Complex I biogenesis," R-HSA-6799198, per UniProt O43676). Core biochemical defect: deficient NADH dehydrogenase (ubiquinone) activity (GO:0008137).

**Cellular/subcellular processes:** Localized to the **mitochondrial inner membrane** (GO:0005743); NDUFB3 is a single-pass inner-membrane protein (TM helix residues 66–88), matrix-oriented (UniProt O43676). Relevant GO: GO:0045271 (respiratory chain complex I), GO:0006120 (mitochondrial electron transport, NADH to ubiquinone), GO:0009060 (aerobic respiration), GO:0042776 (proton motive force-driven mitochondrial ATP synthesis).

**Protein dysfunction:** NDUFB3 is an **accessory (supernumerary) subunit "believed not to be involved in catalysis"** (UniProt O43676, citing PMID 27626371); it contributes to complex assembly/stability. The p.Trp22Arg substitution and truncating alleles compromise this role. Pathogenicity was proven by **complementation/rescue**: *"Expression of wild-type cDNA in mutant cell lines rescued complex I activity and assembly, thus providing a functional validation of their pathogenicity"* (Haack 2012, PMID 22499348); Calvo 2012 similarly validated NDUFB3 by complementation (PMID 22277967).

**Metabolic changes:** Energy-metabolism failure (OXPHOS), secondary lactic acidosis and ketotic hypoglycaemia during catabolic stress (PMID 27091925). CHEBI entities: lactic acid (CHEBI:749277), NADH (CHEBI:16908), ubiquinones (CHEBI:16389).

**Immune involvement / fibrosis / autoimmunity:** None; disease is metabolic, not inflammatory.

**Complex composition note (source discrepancy):** UniProt states "Complex I is composed of 45 different subunits" (O43676); the Alston 2016 abstract states complex I "comprises 44 structural subunits with at least 10 ancillary proteins" (PMID 27091925). Both are reported here as cited.

**Molecular profiling (omics):** No disease-specific transcriptomic/proteomic/metabolomic/single-cell datasets for MC1DN25 were retrieved. (A related modality note: Kremer et al. 2017, *Nat Commun*, PMID 28604674, applied RNA-seq to Mendelian mitochondrial diagnosis generally — not NDUFB3-specific here.)

---

## 7. Anatomical Structures Affected

- **Organ/system level — primary:** skeletal muscle and the systemic energy-metabolism apparatus; CNS variably (one patient with developmental delay; MRI white-matter/dentate and globus pallidus signal changes in individual patients — periventricular white matter and dentate nuclei in patient 4, globus pallidus in patient 8; partial corpus callosum agenesis in patient 10) (PMID 27091925). Body systems: **musculoskeletal, cardiovascular (hypertrophic cardiomyopathy, WPW, pulmonary hypertension), nervous, endocrine (short stature; one congenital hypothyroidism), and metabolic.**
- **Tissue/cell level:** skeletal muscle tissue (UBERON:0001134) with ragged-red fibres and mitochondrial proliferation; patient-derived **fibroblasts** (CL:0000057) used for biochemistry/rescue; skeletal muscle fibers (CL:0008002). Brain (UBERON:0000955) affected in a minority.
- **Subcellular level:** **mitochondrion**, specifically the **mitochondrial inner membrane** housing complex I (GO:0005743; GO:0045271) (UniProt O43676).
- **Localization/lateralization:** Systemic/bilateral; brain imaging changes are bilateral/symmetric where reported (periventricular, dentate, globus pallidus). No lateralized pattern.

---

## 8. Temporal Development

- **Onset:** Prenatal/congenital for growth restriction and dysmorphism (IUGR in most); clinical crises typically **neonatal to infancy**; at the mild end, detection in **early childhood** for isolated short stature (sibs 8–9) (PMID 27091925).
- **Onset pattern:** Baseline disease is chronic/stable; superimposed **acute** crises triggered by illness.
- **Progression/course:** Characteristically **episodic/relapsing with sustained improvement between events**; the phrase from the paper: presentation "following a life-threatening metabolic crisis early in life followed by a period of sustained improvement" (PMID 27091925). Some features actively regress — hypertrophic cardiomyopathy "resolved with time."
- **Stages:** No formal staging exists.
- **Critical period:** Infancy/early childhood during intercurrent infections is the window of greatest vulnerability — and the window where supportive intervention is most consequential (PMID 27091925).
- **Remission:** Not a remitting disease per se, but crises resolve and the biochemical defect is lifelong. The severe end (Calvo case; neonatal sib) can be rapidly fatal.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (HP:0000007); confirmed by parental carrier testing in Alston 2016 and the UniProt disease annotation (PMID 27091925; O43676).
- **Penetrance/expressivity:** Among biallelic patients the biochemical defect appears fully penetrant, but **clinical expressivity is highly variable** — from neonatal death to mild short stature with good outcome (PMID 27091925; PMID 22277967).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effect / ancestry:** Strong **Irish ancestry signal** — 9/10 cohort patients were of Irish ancestry (patient 1 English); abstract: "7 families are of unrelated Irish ancestry." Haplotype analysis supports **both a founder haplotype and multiple independent occurrences** of c.64T>C (PMID 27091925). Families were non-consanguineous.
- **Carrier/allele frequency:** Heterozygous carriers are rare globally (ExAC global MAF ≈ 6.6×10⁻⁴; higher in European/Irish backgrounds); no homozygotes in ExAC/ESP6500 at time of report (PMID 27091925). See §4 for population breakdown.
- **Epidemiology (prevalence/incidence):** No formal prevalence or incidence figures exist — the entity is defined by ~a dozen reported patients. It is classified as very rare. The broader category "isolated complex I deficiency is the most common paediatric mitochondrial disease presentation" (PMID 27091925), but NDUFB3-specific rates were not retrieved.
- **Sex ratio / age distribution:** No sex predilection reported; a recessive disorder expected ~1:1. Reported patients are infants/children (cohort ages at last review 10 months–10 years).
- **Geographic distribution:** Reported predominantly in Ireland/UK; wider distribution unknown.

---

## 10. Diagnostics

**Biochemical / laboratory:**
- Blood **lactate** — often normal at baseline, with transient elevations during illness (patient 1 peak 14 mmol/L) (PMID 27091925). (LOINC term not retrieved.)
- Blood glucose (ketotic hypoglycaemia during catabolic stress).
- **Respiratory chain enzymology** on muscle: isolated **complex I deficiency, ~24–36% residual activity** (normalized to citrate synthase), with **elevated citrate synthase** indicating mitochondrial proliferation (PMID 27091925). HP:0011923 (Decreased activity of mitochondrial complex I).

**Histopathology (muscle biopsy):** mitochondrial proliferation with **ragged-red fibres** (HP:0003200) (PMID 27091925).

**Protein/assembly studies (research/specialist):** BN-PAGE showing reduced fully assembled complex I with ~650 kDa subassemblies; immunoblot reduction of NDUFB8 and NDUFA9 (PMID 27091925).

**Imaging:** Brain MRI findings are variable and non-diagnostic — periventricular white-matter and dentate-nucleus high signal, globus pallidus signal change, partial corpus callosum agenesis in individual patients (PMID 27091925). Echocardiography detects hypertrophic cardiomyopathy/pulmonary hypertension. ECG screening is relevant given WPW (see below).

**Genetic testing (the key diagnostic modality):**
- The gene was identified historically via **targeted mitochondrial exome / "MitoExome" NGS** (Calvo 2012 targeted ~1,000 mitochondrial-protein genes; PMID 22277967) and **whole-exome sequencing** (Haack 2012; PMID 22499348).
- Alston 2016 used a **targeted NGS panel of 49 complex I genes** and **WES filtered for homozygous variants**, with **Sanger confirmation** and parental/sibling carrier testing (PMID 27091925).
- **Targeted single-variant testing for c.64T>C** is explicitly recommended for suspected cases, especially with the facial gestalt and/or Irish ancestry: screening "to establish a genetic diagnosis, circumventing the requirement of muscle biopsy" (PMID 27091925). This is the practical frontline test today.
- Chromosomal microarray, karyotyping, FISH, mtDNA testing, repeat-expansion testing: **not indicated/not applicable** (nuclear single-gene, point-variant disease).

**Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential includes other causes of isolated complex I deficiency (other NDUF-subunit and assembly-factor genes), Leigh syndrome, and other mitochondrial encephalomyopathies; the **distinctive facial appearance + short stature + Irish ancestry** is the discriminating clinical clue pointing to NDUFB3 (PMID 27091925).

**Screening:** Cascade/targeted variant screening of relatives and of phenotypically similar patients is recommended (identified 5 further diagnoses in the cohort via screening). **Cardiac screening (ECG/echo) is advised** once the genotype is known, because WPW — which "can be [associated with] sudden death" — was detected on screening and diagnosis "might facilitate" risk stratification/ablation (PMID 27091925). No newborn-screening program exists.

---

## 11. Outcome / Prognosis

- **Survival:** Generally **good** in the recurrent-variant (p.Trp22Arg) phenotype. In the Alston cohort, **no deaths among the 10 patients**; all "well, with good levels of energy, attaining developmental milestones and making good progress at school"; oldest patient 10 years (PMID 27091925). The paper's central message: "the p.Trp22Arg NDUFB3 mutation can also be associated with good long-term survival."
- **Severe tail:** The first homozygous case **died at ~4 months** (Calvo 2012, PMID 22277967), and a neonatal sib "died on day 2 of life with profound lactic acidosis and multiorgan failure" (PMID 27091925) — so lethal neonatal/infantile outcomes do occur.
- **Morbidity/function:** Chief ongoing morbidities are short stature, feeding/growth problems in infancy, and crisis-prone early childhood; neurodevelopment is usually preserved (one patient with learning difficulty). Cardiac features (HCM) may resolve; WPW carries an arrhythmia/sudden-death consideration (PMID 27091925).
- **Quality-of-life measures:** None formally administered.
- **Complications:** Acute metabolic crises with respiratory failure, severe pulmonary hypertension, hypoglycaemia; arrhythmia (WPW) (PMID 27091925).
- **Prognostic factors:** Genotype/biochemical reserve (retention of some assembled complex I predicts milder course); severity/frequency of early crises; adequacy of supportive/intensive care. The authors state "effective life support measures are most likely to contribute to the survival rate" (PMID 27091925). No validated molecular prognostic biomarkers.

---

## 12. Treatment

**No disease-modifying or variant-specific therapy exists.** Management is **supportive**, centered on crisis prevention and treatment (PMID 27091925).

- **Acute/supportive care:** aggressive management of intercurrent illness, avoidance of catabolism/prolonged fasting, intensive-care support (several cohort patients required intubation during crises); the paper credits "therapeutic intervention … and effective life support measures" for survival (specific protocols are in the supplementary material, not retrieved here) (PMID 27091925).
- **Growth hormone:** given to 3 patients (4, 8, 9) for short stature "with variable response" (PMID 27091925). (NCIT term for growth-hormone therapy not confirmed via OLS in this session.)
- **Cardiac:** monitoring/management of hypertrophic cardiomyopathy and pulmonary hypertension; for WPW, catheter ablation is discussed as a possible option (PMID 27091925).
- **Pharmacotherapy / mitochondrial "cocktails":** No NDUFB3-specific pharmacological regimen was reported in the retrieved sources. (General mitochondrial supportive agents are used empirically in complex I deficiency but were not documented for this cohort; not asserted here.)
- **Gene/cell/RNA therapy, targeted therapy, immunotherapy:** None developed; proof-of-concept only insofar as wild-type *NDUFB3* cDNA rescues the defect **in vitro** (PMID 22499348; PMID 22277967) — a conceptual basis for future gene-replacement research, not a clinical therapy.
- **Experimental/clinical trials:** No NDUFB3-specific trials retrieved.
- **Pharmacogenomics / adverse-event / treatment-response data:** None specific to this disease.

---

## 13. Prevention

- **Primary prevention:** Not possible (genetic). At the population level, **genetic counselling and carrier/cascade testing** in affected families (recessive, 25% recurrence risk) is the main preventive measure; **prenatal/preimplantation genetic testing** for the known familial variant is feasible given a defined point variant (general principle; specific programs not retrieved).
- **Secondary prevention (early detection):** **Targeted c.64T>C screening** in patients with the characteristic facial gestalt/short stature and in relatives enables early diagnosis and pre-emptive crisis management and cardiac surveillance (PMID 27091925).
- **Tertiary prevention (complication avoidance):** proactive sick-day management (avoid fasting, early treatment of infections), cardiac surveillance for WPW/HCM, nutritional support for growth (PMID 27091925).
- **Immunization:** No specific vaccine; however, preventing the infections that trigger crises (routine childhood immunization, RSV prophylaxis considerations) is a logical supportive measure (inferred from the infection-triggered crises documented; PMID 27091925).
- **Newborn screening:** None established.

---

## 14. Other Species / Natural Disease

- **Orthology:** *NDUFB3* is an evolutionarily conserved complex I accessory subunit. UniProt lists a *Drosophila* GO annotation source (FlyBase) for the orthologue context, and the subunit is part of the deeply conserved respiratory complex I (O43676). Specific ortholog NCBI Gene IDs (mouse *Ndufb3*, etc.) were not retrieved in this session and are not asserted.
- **Natural disease in other species (OMIA), breeds (VBO), zoonosis, cross-species susceptibility:** No naturally occurring NDUFB3-specific animal disease was retrieved. Not applicable/zoonosis irrelevant (inherited metabolic disease).
- **Comparative biology:** Complex I biology is highly conserved across eukaryotes, making the enzyme mechanism broadly translatable, but no NDUFB3 comparative-pathology data were retrieved.

*(This section is data-limited; absence of retrieved data is noted rather than filled.)*

---

## 15. Model Organisms

**No validated animal model of MC1DN25 was retrieved in this session.** The functional evidence base is **cellular/in vitro**:
- **Patient-derived fibroblast and other mutant cell lines** (CL:0000057) were used to demonstrate the biochemical defect and, critically, **rescue of complex I activity and assembly by wild-type *NDUFB3* cDNA** — the pivotal experiments establishing pathogenicity (Haack 2012, PMID 22499348; Calvo 2012 complementation, PMID 22277967).
- Immortalized mutant cell lines (e.g., the "RC1"-type cell line referenced for the Haack compound-heterozygous patient) served as the complementation platform (PMID 22499348; variant corroborated by UniProt VAR_078940, O43676).

**Model gaps:** No knockout/knock-in/transgenic mouse, zebrafish, *Drosophila*, or *C. elegans* model of NDUFB3 deficiency recapitulating the human phenotype was retrieved. Consequently, aspects such as the natural history of crises, cardiac involvement, and candidate therapy testing have no reported in-vivo disease model. (I did not retrieve MGI/IMPC/ZFIN records and therefore do not assert their contents.)

---

## Summary of Ontology Term Suggestions

| Concept | Term |
|---|---|
| Disease | MONDO:0032629 (mitochondrial complex I deficiency, nuclear type 25); parent MONDO:0100133 (mitochondrial complex I deficiency) |
| Gene | HGNC:7698 (NDUFB3) |
| Lactic acidosis | HP:0003128 |
| Short stature | HP:0004322 |
| Fetal growth restriction (IUGR) | HP:0001511 |
| Failure to thrive | HP:0001508 |
| Feeding difficulties | HP:0011968 |
| Global developmental delay | HP:0001263 |
| Hypotonia | HP:0001252 |
| Hypertrophic cardiomyopathy | HP:0001639 |
| Wolff-Parkinson-White syndrome | HP:0001716 |
| Pulmonary arterial hypertension | HP:0002092 |
| Prominent forehead | HP:0011220 |
| Deeply set eye | HP:0000490 |
| Low-set ears | HP:0000369 |
| Smooth philtrum | HP:0000319 |
| Hypoglycemia | HP:0001943 |
| Ragged-red muscle fibers | HP:0003200 |
| Decreased activity of mitochondrial complex I | HP:0011923 |
| Autosomal recessive inheritance | HP:0000007 |
| Mitochondrial inner membrane | GO:0005743 |
| Respiratory chain complex I | GO:0045271 |
| Mitochondrial electron transport, NADH to ubiquinone | GO:0006120 |
| Proton motive force-driven mitochondrial ATP synthesis | GO:0042776 |
| NADH dehydrogenase (ubiquinone) activity | GO:0008137 |
| Skeletal muscle tissue | UBERON:0001134 |
| Brain | UBERON:0000955 |
| Fibroblast | CL:0000057 |
| Skeletal muscle fiber | CL:0008002 |
| Lactic acid | CHEBI:749277 |
| NADH | CHEBI:16908 |
| Ubiquinones | CHEBI:16389 |

**Notes / limitations:** The Calvo (2012) and Haack (2012) clinical details are drawn from their abstracts plus the Alston 2016 literature comparison (their full texts were not retrievable this session); the richest clinical data are from the Alston 2016 full text. OMIM, gnomAD, NCBI Gene, and MedlinePlus pages could not be accessed directly, so their contents are reflected only where corroborated by UniProt, ClinVar, Europe PMC, or EBI OLS. An NCIT term for growth-hormone therapy, ICD-10/11/MeSH codes, mouse/other model-organism records, formal epidemiology, and a single authoritative current gnomAD frequency were not retrieved and are left unstated rather than guessed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 32 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0042776` (3 mentions) - the report calls it "reduced oxidative-phosphorylation ATP output", "proton motive force-driven mitochondrial ATP synthesis", "Proton motive force-driven mitochondrial ATP synthesis"; GO calls it **proton motive force-driven mitochondrial ATP synthesis**
- `CL:0000057` (3 mentions) - the report calls it "fibroblasts", "Patient-derived fibroblast and other mutant cell lines", "Fibroblast"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001511` (2 mentions) - the report calls it "Fetal growth restriction", "Fetal growth restriction (IUGR)"; HP calls it **Fetal growth restriction**
- `HP:0003128` (3 mentions) - the report calls it "Lactic acidosis", "lactate accumulation → lactic acidosis"; HP calls it **Lactic acidosis**
- `HP:0011923` (4 mentions) - the report calls it "Decreased activity of mitochondrial complex I", "isolated complex I deficiency"; HP calls it **Decreased activity of mitochondrial complex I**, and lists "Respiratory complex I deficiency" among its other names
- `UBERON:0001134` (2 mentions) - the report calls it "Tissue/cell level:** skeletal muscle tissue", "Skeletal muscle tissue"; UBERON calls it **skeletal muscle tissue**
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive", "Inheritance:** **Autosomal recessive", "Autosomal recessive inheritance"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001511` - called "Fetal growth restriction", "Fetal growth restriction (IUGR)"
- `HP:0003128` - called "Lactic acidosis", "lactate accumulation → lactic acidosis"
- `HP:0003200` - called "Ragged-red muscle fibers", "ragged-red fibres"
- `HP:0011923` - called "Decreased activity of mitochondrial complex I", "isolated complex I deficiency"
- `GO:0006120` - called "mitochondrial electron transport, NADH to ubiquinone", "Mitochondrial electron transport, NADH to ubiquinone"
- `GO:0042776` - called "reduced oxidative-phosphorylation ATP output", "proton motive force-driven mitochondrial ATP synthesis", "Proton motive force-driven mitochondrial ATP synthesis"
- `GO:0005743` - called "mitochondrial inner membrane", "Mitochondrial inner membrane"
- `GO:0045271` - called "respiratory chain complex I", "Respiratory chain complex I"
- `UBERON:0001134` - called "Tissue/cell level:** skeletal muscle tissue", "Skeletal muscle tissue"
- `CL:0000057` - called "fibroblasts", "Patient-derived fibroblast and other mutant cell lines", "Fibroblast"
- `HP:0000007` - called "Autosomal recessive", "Inheritance:** **Autosomal recessive", "Autosomal recessive inheritance"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618246` (1 mention)
- `DOID:0112067` (3 mentions)
- `NC_000002.12:201078945` (1 mention)