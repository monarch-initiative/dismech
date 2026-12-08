---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T06:04:46.366699'
end_time: '2026-12-05T06:10:43.046642'
duration_seconds: 356.68
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 26
  mondo_id: MONDO:0976129
  category: Mendelian
  causal_genes: MGA
  omim_id: OMIM:621065
  synonyms: POF26; MGA-related premature ovarian insufficiency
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
  web_search_requests: 8
  num_turns: 15
  total_cost_usd: 0.8388534200000002
  session_id: 7ea19f54-4ed1-449f-b35c-f567000236dc
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 1
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:29381691
  - PMC:PMC8195999
  - PMC:PMC8102552
  relevance_assessed: 12
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 19
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 7
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0011969
    reported_labels:
    - suggested
    ontology_label: Elevated circulating luteinizing hormone level
  - term_id: CL:0000023
    reported_labels:
    - Suggested CL terms:** oocyte
    ontology_label: oocyte
  - term_id: UBERON:0000992
    reported_labels:
    - Primary organ:** ovary, bilateral
    ontology_label: ovary
  labels_variant: 3
  obsolete_terms:
  - term_id: GO:0035518
    ontology_label: obsolete histone H2A monoubiquitination
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 26
- **MONDO ID:** MONDO:0976129 (if available)
- **Causal gene(s):** MGA
- **OMIM:** OMIM:621065
- **Synonyms:** POF26; MGA-related premature ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 26** covering all of the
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

I have the main paper, Tang et al. 2024. Now I'm confirming the PubMed IDs for the MGA/PRC1.6 mechanism papers and the Mga knockout mouse papers, and looking for any later human reports.

**Interpretation note:** This report covers **Premature Ovarian Failure 26 (POF26), OMIM #621065**, caused by **heterozygous loss-of-function (LoF) variants in *MGA*** (MAX dimerization protein; OMIM *616061; band 15q15.1). One single study defines the disease: Tang et al., *J Clin Invest* 2024 (PMID **39545409**, PMC11563689, DOI 10.1172/JCI183758). I could not read some sources directly, so read the evidence as follows:
- **OMIM, PubMed, Orphanet, ClinVar and gnomAD:** NCBI blocked or refused my direct access.
- **Tang et al. 2024 full text:** read through the Europe PMC REST full-text XML. The front matter, abstract, Introduction and most of the Results were read word for word. The later Results, Discussion and Methods came to me only as a machine summary, and every claim from that part is marked **[unverified-summary]**.
- **Ontology IDs (HPO, GO, CL, UBERON, NCIT):** suggested from general knowledge, not looked up this session. Check them before loading.
- **Identifiers I did not retrieve:** MONDO:0976129 (as supplied), HGNC/NCBI Gene IDs, Orphanet and ICD codes.

---

## 1. Disease information

**Overview.** POF26 is an autosomal dominant, non-syndromic form of premature ovarian insufficiency (POI). It is caused by heterozygous *MGA* LoF variants. OMIM-derived tables list "15q15.1 Premature ovarian failure 26 AD 3 621065 MGA 616061" ([search result citing OMIM-derived table](https://jci.org/articles/view/183758/files/pdf); KEGG H00627 lists *MGA* under POF26: https://www.kegg.jp/entry/H00627).

**Key quotes (Tang et al. 2024, PMID 39545409):**
- "heterozygous loss-of-function (LoF) variants of MAX dimerization protein (MGA) were significantly enriched … accounting for 2.6% of POI cases"
- "Overall, a total of 37 distinct heterozygous MGA LoF variants were discovered in 38 POI cases, accounting for approximately 2.0% of the total 1,910 POI cases."
- From the paper's summary: "MGA could explain 1.0%-2.6% POI cases, representing as the TOP 1 among the genes whose coding variants can cause POI."

| Identifier | Value |
|---|---|
| OMIM phenotype | #621065 (POF26) |
| OMIM gene | *616061 (*MGA*) |
| MONDO | MONDO:0976129 (as supplied; not verified) |
| Parent concept | POI (MeSH "Primary Ovarian Insufficiency" is listed in the paper's MeSH terms) |
| Orphanet / ICD-10 / ICD-11 | Not retrieved. A gene-specific code is unlikely. The general POI codes apply (ICD-10 E28.3 family; not verified this session). |
| KEGG | H00627 (premature ovarian failure group) |

**Synonyms:** POF26; MGA-related premature ovarian insufficiency; MGA-related POI.

**Data source type:** aggregated, research-cohort data. These are exome case-control studies plus pedigrees, not EHR data.

## 2. Etiology

**Causal factor.** Germline heterozygous *MGA* LoF variants: frameshift, nonsense and canonical splice-site variants.
- **Discovery association:** Fisher's exact test P = 4.7 × 10⁻¹⁶ (27/1,027 cases vs 0/2,733 controls), against an exome-wide Bonferroni threshold of 2.6 × 10⁻⁶. "MGA was the only gene that achieved exome-wide significance under Bonferroni's correction" (PMID 39545409).
- **Haploinsufficiency evidence:** *MGA* pLI = 1.0.

**Genetic risk factors / possible modifiers.**
- 4 of 27 discovery carriers also carried a pathogenic variant in *HFM1*, *RECQL4*, *SPIDR* or *ERCC6* **[unverified-summary]**.
- One proband with both an *MGA* and an *ERCC6* variant had primary amenorrhea **[unverified-summary]**. This raises the possibility of oligogenic modification. It is not proven.

**Environmental risk factors.** None are specific to POF26. General POI causes (iatrogenic chemo- or radiotherapy, autoimmune disease, FMR1 premutation) are differential causes, not modifiers. All 37 carriers tested had normal FMR1 CGG repeats (<55).

**Protective factors and gene–environment interactions.** None reported. No data.

## 3. Phenotypes

The ovary is the only affected organ reported. Extra-ovarian features were not described in the verified text; the authors frame the disorder as non-syndromic POI.

| Phenotype | Suggested HPO | Type | Onset / frequency (PMID 39545409) |
|---|---|---|---|
| Premature ovarian insufficiency | HP:0008209 | Clinical sign / endocrine | All probands (inclusion criterion). Onset before age 40. |
| Secondary amenorrhea | HP:0000869 | Symptom | 31/37 (~84%). Onset at ages 13–33. |
| Primary amenorrhea | HP:0000786 | Symptom | Minority, at most 6/37. The exact split is in Supplemental Table 3, which I could not access. Includes the *MGA*+*ERCC6* proband **[unverified-summary]**. |
| Early menopause in carrier relatives | HP:0008209 / Premature menopause | Symptom | Carrier mothers at age 30 (family 4) and 31 (family 3); an aunt at 35. "all of these female family members… experienced idiopathic secondary amenorrhea before the age of 40" |
| Elevated FSH | HP:0011969 (suggested) | Laboratory | Implied by the POI diagnostic criteria. Individual values were not retrieved. |
| Infertility / reduced fertility | HP:0000789 / HP:0008222 (suggested) | Clinical | Expected consequence of POI. Not quantified. |
| Hypoestrogenism (vasomotor symptoms, bone loss risk) | — | Secondary | General POI sequelae (ESHRE 2024 guideline, PMID 39660328 / 39647506). Not specifically reported for POF26. |

- **Severity:** variable, ranging from primary amenorrhea to secondary amenorrhea in the third or fourth decade.
- **Progression:** progressive depletion of the follicle reserve. This is supported by the mouse model.
- **Quality of life:** no POF26-specific data. POI in general affects fertility, psychological wellbeing, bone and cardiovascular health (ESHRE 2024 guideline).

## 4. Genetic / molecular information

- **Gene:** *MGA* (MAX gene-associated / MAX dimerization protein), 15q15.1, OMIM *616061. HGNC ID was not retrieved.
- **Protein:** a large dual-specificity transcription factor with a T-box domain and a bHLHzip domain. It heterodimerizes with MAX. "The bona fide T-box and bHLH DNA-binding domains of MGA mediate binding to a subset of loci but are dispensable for others" (Stielow et al. 2018, PLoS Genet, PMID 29381691).

**Variants (Tang et al. 2024).**
- **Transcript:** NM_001164273.2.
- **Number and classes:** 37 distinct heterozygous LoF variants in 38 cases: frameshift, nonsense and canonical splice. Examples:
  - c.1673del (p.Asp558Alafs*42), frameshift
  - c.350C>G (p.Ser117*), nonsense
  - c.5504-2A>G, splice; minigene assay shows exon 17 skipping and a new premature stop in exon 18
  - c.7139+1G>A, splice; retains 83 bp of intron 18 and creates a premature stop codon
  - c.7008+1G>A, splice; also tested **[unverified-summary]**
- **Predicted consequence:** all have premature termination codons before the 3′-most exon, so they are predicted to undergo nonsense-mediated decay (NMD). The authors applied the ACMG PVS1 criterion. NMD was not measured experimentally.
- **ACMG classification:** the authors applied PVS1. ClinVar submissions were not retrieved.
- **Population frequency:**
  - Only 5 of the 37 variants appear in gnomAD/BRAVO, each at <0.00001.
  - Aggregate *MGA* LoF carrier frequency is 0.014% in gnomAD v4.1.0, or 0.013% (95% CI 0.011–0.016%) across public databases.
  - No LoF variants among 606 Hubei and 1,304 Guangdong PGG.HAN2 controls.
- **Origin:** germline.
  - Of 10 families with relatives' DNA available: 4 variants arose de novo (families 1, 7, 9, 10) and 4 were paternally inherited (families 2, 5, 6, 8).
  - Carrier sex balance in gnomAD was 44.2% male vs 55.8% female (P = 0.26) **[unverified-summary]**, consistent with no male fitness cost.
- **Functional class:** haploinsufficiency (LoF). The evidence is pLI = 1.0, exclusively truncating variants, and a heterozygous mouse phenocopy.
- **Somatic context (not POF26):** *MGA* is a recurrent somatic tumor-suppressor gene in cancers. Not reviewed here.
- **Epigenetics:** MGA scaffolds the PRC1.6 complex, which mediates H2AK119ub1 repressive chromatin (Endoh et al. 2017, eLife 6:e21064, PMC5375644; PMID not retrieved). No patient epigenomic data exist.
- **Chromosomal abnormalities:** none described for POF26. 15q15 deletions spanning *MGA* would be expected to act the same way (inference).

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors to POF26. Not applicable.

## 6. Mechanism / pathophysiology

**Causal chain**
1. A heterozygous germline *MGA* truncating variant **leads to** a premature stop codon. This is predicted to cause NMD and haploinsufficiency (PVS1 reasoning; splice variants shown by minigene assay; NMD itself inferred, not demonstrated). PMID 39545409.
2. Reduced MGA dosage **results in** reduced PRC1.6 recruitment to chromatin. In a human cell line, "Ablation of MGA … resulted in complete loss of PRC1.6 binding" (PMID 29381691). That is null-cell evidence; the dosage effect in the ovary is **inferred**.
3. Weaker PRC1.6 / MGA–MAX–E2F6 repression **leads to** derepression of germline and meiosis genes.
   - "Deletion of Mga, Max, or E2f6 leads to derepression of an overlapping set of germline genes" (ESC/somatic cell studies; PMC8195999, PMC8102552).
   - In Mga+/− ovaries, RNA-seq showed mostly upregulated DEGs enriched for meiosis genes such as *Stag3* and *Syce1* **[unverified-summary]**.
4. Branch A (oocyte): MGA is highly expressed in germ cells. Mis-timed germline and meiotic gene programs are **hypothesized** to impair the maintenance of oocytes and primordial follicles (inferred).
   Branch B (granulosa cells): MGA is also highly expressed in granulosa cells. Single-cell RNA-seq of 6-month Mga+/− ovaries showed steroidogenesis changes in granulosa cells **[unverified-summary]**.
5. These changes **result in** a smaller and faster-depleting follicle pool. Mga+/− mice show significantly fewer primordial and growing follicles and oocytes at 8 months but normal counts at P0 (demonstrated in mice). This points to accelerated loss rather than a smaller initial endowment. Apoptotic genes were not significantly upregulated **[unverified-summary]**.
6. Follicle exhaustion **leads to** loss of ovarian estrogen and inhibin, raised FSH, amenorrhea (mostly secondary), infertility and early menopause (human clinical).

The authors state that the precise downstream mechanism is unclear **[unverified-summary]**.

**Checklist detail**
- **Pathways:** PRC1.6 non-canonical Polycomb repression. Endoh et al. 2017: "PCGF6-PRC1 plays a role in repressing a subset of PRC1 target genes by recruiting RING1B and mediating downstream mono-ubiquitination of histone H2A". Caveat from the same paper: MAX was not found in large amounts in PCGF6 complexes, and peer reviewers judged the MAX-recruitment claim overstated.
- **Germ-cell regulation of PRC1.6:** germ cells reduce MAX levels and express a germ-cell-specific *Mga* variant mRNA, which relieves PRC1.6 repression around meiotic entry (PMC8102552). Physiological MGA/PRC1.6 dosage therefore appears tuned in germ cells, which may explain why haploinsufficiency matters (inference).
- **Pluripotent cell survival:** Mga is required for survival of peri-implantation pluripotent cells, through *Odc1* and polyamines. Putrescine rescued mutant cells (Washkowitz et al. 2015, Development, PMID 25516968). This is relevant to the embryonic lethality of Mga−/−.
- **Suggested GO terms:**
  - negative regulation of transcription by RNA polymerase II (GO:0000122)
  - negative regulation of meiotic cell cycle (GO:0045835)
  - ovarian follicle development (GO:0001541)
  - oocyte development (GO:0048599)
  - histone H2A monoubiquitination (GO:0035518)
  - PcG protein complex (GO:0031519)
- **Suggested CL terms:** oocyte (CL:0000023), primary oocyte (CL:0000654), granulosa cell (CL:0000501).
- **Omics:**
  - Mouse ovarian bulk RNA-seq at P1, P5, 1 month and 5 months gave 0, 35, 21 and 17 DEGs.
  - Mouse ovarian scRNA-seq profiled about 95,169 cells.
  - Both are **[unverified-summary]**. No human omics data exist.

## 7. Anatomical structures

- **Primary organ:** ovary, bilateral (UBERON:0000992). Body system: female reproductive and endocrine.
- **Tissue:** ovarian follicle (UBERON:0001305) and primordial follicle.
- **Cells:** oocytes and granulosa cells.
- **Subcellular:** nucleus / chromatin (GO:0005634; GO:0000785), the site of the PRC1.6 complex.
- **Secondary effects** of hypoestrogenism (from general POI): bone (osteoporosis risk) and the cardiovascular system.
- **Male reproductive system:** not affected. Mga+/− male mice had no sperm or fertility abnormalities, and heterozygous fathers transmitted the variants.

## 8. Temporal development

- **Onset:** adolescence to adulthood. Secondary amenorrhea began at ages 13–33. Primary amenorrhea cases present at puberty.
- **Course:** insidious, chronic and progressive follicle depletion. It is lifelong and irreversible in the reported data.
- **Remission:** none reported. Spontaneous intermittent ovarian activity is a general POI phenomenon not studied for POF26.
- **Critical window:** before follicle exhaustion. This is the period for fertility preservation in known carriers (inference from the mouse data and general POI practice).

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (OMIM). The phenotype appears only in females (female-limited expression).
- **Penetrance:** incomplete and not quantified.
  - Variants are found in gnomAD at about 0.013–0.014%.
  - Unaffected heterozygous fathers transmit them.
  - Female penetrance has not been estimated.
- **Expressivity:** variable (primary amenorrhea vs menopause at 30–35).
- **De novo:** common. 4 of the 8 families with determined origin were de novo.
- **Founder effects, anticipation, mosaicism:** none reported.
- **Consanguinity:** not relevant (dominant).
- **Contribution to POI:**
  - Discovery cohort: 2.6% of 1,027 Chinese POI cases.
  - Replication cohorts: Guangdong 1.0% (2 cases); Hubei 1.4% (7 cases); Pittsburgh 1/104; NIH 1/98.
  - Overall: about 2.0% of 1,910 cases.
- **Prevalence:** POI affects 1–3.5% of women (PMID 39545409). Assuming ~2% of POI is *MGA*-related gives a rough upper bound of about 2–7 per 10,000 women. This is an inference, not a measured figure.
- **Populations:** cases mainly from Han Chinese cohorts, with replication in US cohorts.

## 10. Diagnostics

- **Clinical criteria (ESHRE/ASRM/CREWHIRL/IMS 2024 guideline; PMIDs 39660328, 39647506; PMC11631070):** oligo/amenorrhea before age 40 plus one elevated FSH >25 IU/L. Repeat FSH and/or AMH testing may be used when the diagnosis is uncertain.
- **Workup:** karyotype (including Y material), FMR1 premutation testing and autosomal genetic testing are part of the guideline workup.
- **Genetic testing for POF26:**
  - Exome or POI gene panel including *MGA*.
  - Diagnostic yield of about 1–2.6% of POI.
  - Report heterozygous truncating variants as a PVS1 LoF.
  - Segregation analysis and parental testing are useful (de novo or paternal origin).
  - Missense variants are of uncertain significance; their effect is functionally unverified.
- **Not applicable:** CMA (except for deletions), mitochondrial DNA testing, repeat-expansion testing (apart from ruling out FMR1).
- **Biomarkers:** FSH, estradiol, AMH and antral follicle count (general POI practice).
- **Differential diagnosis:** FMR1 premutation (POF1-type), Turner syndrome and X chromosome abnormalities, autoimmune or iatrogenic POI, and other monogenic POI genes (e.g., *HFM1*, *SPIDR*, *ZAR1*, which ranked second in the Tang exome analysis). Syndromic DNA-repair disorders such as *RECQL4* and *ERCC6* have extra-ovarian features.
- **Screening:** no population or newborn screening. Cascade testing of female relatives of probands is reasonable (inference).

## 11. Outcome / prognosis

- **Mortality:** no evidence of excess mortality. There are no specific data.
- **Morbidity:**
  - Infertility. In mice, cumulative pups were reduced and breeding stopped about 4 months earlier, at roughly 6.3 months. Litter size and age at first litter were normal.
  - Hypoestrogenic sequelae from general POI: osteoporosis, cardiovascular risk, vasomotor and psychological effects.
- **Prognostic factors:** none established. Carriers are expected to have a shortened reproductive lifespan.
- **QoL instruments:** no POF26-specific data.

## 12. Treatment

There is no gene-specific therapy. Management follows the 2024 POI guideline (PMIDs 39660328 / 39647506):
- **Hormone replacement therapy** until the usual age of natural menopause. Suggested NCIT terms: Hormone Replacement Therapy; Estradiol; Progestin. The combined oral contraceptive is an alternative. The guideline also gives updated recommendations on estrogen dosing and testosterone.
- **Fertility:** oocyte donation IVF (NCIT: In Vitro Fertilization; Oocyte Donation). Oocyte or embryo cryopreservation for at-risk carriers diagnosed before depletion is an inference.
- **Bone, cardiovascular and psychological support** follows the guideline.
- **Pharmacogenomics, gene, cell and RNA therapies:** none.
- **POF26-specific clinical trials:** none identified. The ClinicalTrials.gov connector was unavailable.
- **Experimental idea:** the polyamine/putrescine rescue of Mga-null ESCs (PMID 25516968) is a hypothesis only. It has not been tested in the ovary.

## 13. Prevention

- **Primary prevention:** not possible. Preimplantation or prenatal testing is available once the familial variant is known.
- **Secondary prevention:** test female relatives of carriers. Discuss early family planning or fertility preservation.
- **Tertiary prevention:** HRT to prevent bone and cardiovascular complications (ESHRE 2024).
- **Genetic counseling:**
  - 50% transmission risk to each child.
  - Sons and fathers can be unaffected carriers.
  - Penetrance in female carriers is uncertain.
- **Vaccination and public-health measures:** not applicable.

## 14. Other species

- No naturally occurring animal disease was found. OMIA was not searched successfully.
- *MGA* is conserved in vertebrates. The mouse ortholog *Mga* is functionally conserved in PRC1.6 (PMID 29381691; Endoh 2017).
- No zoonotic relevance.

## 15. Model organisms

**Mouse *Mga* knockout (Tang et al. 2024, PMID 39545409).**
- **Construction:** CRISPR/Cas9 targeting exon 3, producing c.1344delinsGTA (p.Ser448Argfs*13).
- **Mga−/−:** embryonic lethal. This agrees with the peri-implantation lethality reported for Mga loss (PMID 25516968).
- **Mga+/− females:** "subfertile, exhibiting shorter reproductive lifespan and decreased follicle number compared with WT."
  - Breeding trial: n = 8 per genotype, over 1 year. Carriers had fewer cumulative pups and stopped breeding at about 6.3 months.
  - 3D-cleared ovary counts: normal at P0. At 8 months, total, primordial and growing oocytes were all significantly reduced. H&E follicle counts confirmed this.
- **Mga+/− males:** normal fertility.
- **How well the model matches human disease:** good. It reproduces haploinsufficiency, female-only effect, and progressive reserve loss.
- **Limitations:**
  - No conditional or oocyte-specific (Cre) model has been reported; the authors say one is needed **[unverified-summary]**.
  - The cell-autonomous site of action (oocyte vs granulosa cell) is unresolved.
  - The mouse has a shorter reproductive timescale.

**Cellular models.**
- Mouse ESCs with Mga, Max or E2f6 deletion show germline gene derepression (PMC8195999; Endoh 2017).
- MGA-knockout human cell lines show loss of PRC1.6 binding (PMID 29381691).
- 293T/HeLa minigene assays were used for the splice variants (PMID 39545409).

---

## Key evidence summary

| Claim | Evidence type | Source |
|---|---|---|
| *MGA* LoF enriched in POI, P = 4.7×10⁻¹⁶, 2.6% discovery / ~2.0% overall | Human case-control | PMID 39545409 |
| Autosomal dominant; de novo and paternally inherited variants | Human pedigrees | PMID 39545409 |
| Mga+/− female subfertility and follicle depletion; Mga−/− lethal | Mouse | PMID 39545409; PMID 25516968 |
| MGA required for PRC1.6 genomic binding | In vitro (human cells) | PMID 29381691 |
| PCGF6–PRC1 represses germ-cell genes; MGA/MAX recruit it | Mouse ESC | eLife 2017;6:e21064 (PMC5375644) |
| Germline gene derepression after Mga/Max/E2f6 loss | Mouse ESC/embryo | PMC8195999, PMC8102552 |
| POI diagnosis and management | Guideline | PMIDs 39660328, 39647506 |

## Gaps
- Only one primary human study exists. No independent replication by another group was found (search through late 2026 returned nothing new).
- Not retrieved: Orphanet, ICD, ClinVar and HGNC entries; per-patient FSH/AMH values; the primary/secondary amenorrhea split from Supplemental Table 3.

Sources:
- [Tang et al. 2024 JCI, PMC11563689](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11563689/), [JCI PDF](https://jci.org/articles/view/183758/files/pdf)
- [KEGG H00627](https://www.kegg.jp/entry/H00627)
- [Stielow et al. 2018 PLoS Genet, PMC5806899](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5806899/)
- [Endoh et al. 2017 eLife](https://elifesciences.org/articles/21064)
- [Washkowitz et al. 2015 Development](https://portal.fis.tum.de/en/publications/mga-is-essential-for-the-survival-of-pluripotent-cells-during-per/)
- [Germ cell-specific Mga variant, PMC8102552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8102552/)
- [E2F6 and MGA, PMC8195999](https://pmc.ncbi.nlm.nih.gov/articles/PMC8195999)
- [ESHRE 2024 POI guideline, PMID 39647506](https://pubmed.ncbi.nlm.nih.gov/39647506/), [PMID 39660328](https://pubmed.ncbi.nlm.nih.gov/39660328/), [PMC11631070](https://pmc.ncbi.nlm.nih.gov/articles/11631070)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 12 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29381691` *(abstract only)*: "The bona fide T-box and bHLH DNA-binding domains of MGA mediate binding to a subset of loci but are dispensable for others"
  - closest text in source: "Rescue experiments revealed that MGA recruits PRC1.6 to specific loci both by DNA binding-dependent and by DNA binding-independent mechanisms"
- `PMID:29381691` *(abstract only)*: "Ablation of MGA … resulted in complete loss of PRC1.6 binding"
  - closest text in source: "Ablation of MGA in a human cell line by CRISPR/Cas resulted in complete loss of PRC1.6 binding"
- `PMC:PMC8195999` *(abstract only)*: "Deletion of Mga, Max, or E2f6 leads to derepression of an overlapping set of germline genes"
  - closest text in source: "E2F6 cooperates with MGA to silence a subgroup of germline genes in mouse embryonic stem cells and in embryos, a function that critically depends on the E2F6 marked box domain"
- `PMC:PMC8102552`: "Deletion of Mga, Max, or E2f6 leads to derepression of an overlapping set of germline genes"
  - closest text in source: "Moreover, our recent study demonstrated that deletion of bHLHZ domain of MGA in ESCs is accompanied by derepression of numerous meiosis-related genes that play pivotal roles in meiotic progression, such as Meiosin and Sycp3"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 13 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0011969` (1 mention) - the report calls it "suggested"; HP calls it **Elevated circulating luteinizing hormone level**
- `CL:0000023` (1 mention) - the report calls it "Suggested CL terms:** oocyte"; CL calls it **oocyte**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary, bilateral"; UBERON calls it **ovary**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0035518` (obsolete histone H2A monoubiquitination) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0045835` (1 mention) - the report calls it "negative regulation of meiotic cell cycle"; GO calls it **negative regulation of meiotic nuclear division**, and lists "negative regulation of meiosis" among its other names
- `GO:0035518` (1 mention) - the report calls it "histone H2A monoubiquitination"; GO calls it **obsolete histone H2A monoubiquitination**
- `UBERON:0001305` (1 mention) - the report calls it "Tissue:** ovarian follicle"; UBERON calls it **ovarian follicle**