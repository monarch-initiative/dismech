---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T07:56:13.026444'
end_time: '2026-12-05T07:59:26.698712'
duration_seconds: 193.67
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Anterior Segment Dysgenesis 6
  mondo_id: MONDO:0015016
  category: Mendelian
  causal_genes: CYP1B1
  omim_id: OMIM:617315
  synonyms: anterior segment dysgenesis 6, multiple subtypes; anterior segment dysgenesis
    type 6; ASGD6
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
  web_search_requests: 17
  num_turns: 23
  total_cost_usd: 1.0747764149999999
  session_id: cec60ad0-7074-47b2-8492-d37f2746dc50
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 2
citation_count: 31
reference_validation:
  total_references: 23
  verified: 22
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.043
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:16735994
  - PMID:28192799
  relevance_assessed: 22
  on_topic: 16
  unresolved_references:
  - DOI:10.1038/s41436-020-0854-x
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0015016
    reported_labels:
    - if available
    ontology_label: anterior segment dysgenesis 6
  - term_id: UBERON:0000970
    reported_labels:
    - Organ and system:** The eye only
    ontology_label: eye
  - term_id: CHEBI:28939
    reported_labels:
    - Preclinical leads:** NAC, an antioxidant
    ontology_label: N-acetyl-L-cysteine
  labels_variant: 6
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
- **Disease Name:** Anterior Segment Dysgenesis 6
- **MONDO ID:** MONDO:0015016 (if available)
- **Causal gene(s):** CYP1B1
- **OMIM:** OMIM:617315
- **Synonyms:** anterior segment dysgenesis 6, multiple subtypes; anterior segment dysgenesis type 6; ASGD6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 6** covering all of the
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

I'm gathering sources with web search, since the direct page fetches are being blocked. Next I'll look up animal models, epidemiology and treatment.

**Scope note:** This report covers the disease defined by **MONDO:0015016 / OMIM #617315**, anterior segment dysgenesis 6 (ASGD6). It is caused by **biallelic mutations in *CYP1B1***, the gene for cytochrome P450 family 1 subfamily B member 1 (HGNC:2597; NCBI Gene 1545; UniProt Q16678; chromosome 2p22.2). It is not the dominant ASGD forms caused by *PITX3*, *FOXE3*, *PAX6*, *FOXC1* or *PITX2*.

**How the evidence was gathered:** Direct page fetches (OMIM, MGI, GTR, the Arizona Hereditary Ocular Diseases database) and the PubMed E-utilities interface were blocked in this environment. Every claim below therefore comes from web-search abstracts, snippets and database summaries. I did not read full texts. A PMID is given only where one was retrieved; otherwise I give a DOI or PMC ID. The "direct quotes" are short phrases taken from those abstract and summary snippets, so check them against the source abstracts before using them as evidence quotes in the knowledge base. Sections with no retrievable data say so.

---

## 1. Disease Information

**Overview.** Anterior segment dysgenesis (ASGD) is a group of developmental disorders of the front of the eye: the cornea, iris, lens, and the drainage tissues in the angle (trabecular meshwork and Schlemm canal). ASGD6 is the autosomal recessive form caused by "homozygous or compound heterozygous mutation in the CYP1B1 gene" ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/617315); [GTR C4310623](https://ncbi.nlm.nih.gov/gtr/conditions/C4310623)). It is called "multiple subtypes" because CYP1B1-related ASGD has been reported as several different clinical pictures:
- Peters anomaly ([PMID 11403040](https://pubmed.ncbi.nlm.nih.gov/11403040/); Edward et al. 2004, DOI 10.1080/13816810490902648)
- Axenfeld–Rieger (Rieger) anomaly ([PMID 16735994](https://pubmed.ncbi.nlm.nih.gov/16735994/); [PMC2934855](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934855))
- Ectropion uveae with partial aniridia, complete aniridia, and sclerocornea ([PMC5070572](https://pmc.ncbi.nlm.nih.gov/articles/PMC5070572))
- Congenital anterior staphyloma ([DOI 10.2147/OPTH.S53200, PMC3938497](https://www.dovepress.com/mutations-of-the-cyp1b1-gene-in-congenital-anterior-staphylomas-peer-reviewed-fulltext-article-OPTH))

The GTR/OMIM summary states that "over 50% of patients develop glaucoma in childhood" ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C4310623)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM | #617315 |
| MONDO | MONDO:0015016 (per the MedGen record, [mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C4310623/index.html)) |
| MedGen / UMLS | C4310623 |
| Disease Ontology | DOID:0080611 ([glycosmos](https://glycosmos.org/diseases/DOID:0080611)) |
| LOVD | Disease #06466 ([LOVD](https://databases.lovd.nl/shared/diseases/06466)) |
| Orphanet | No ASGD6-specific ORPHA code found. ORPHA:88632 belongs to a different, dominant entry (OMIM 107250) and should not be used. Peters anomaly cases may map to the Orphanet Peters anomaly entity, but I did not retrieve its code. |
| ICD-10 | Not retrieved. By convention, Q13.4 (other congenital corneal malformations) or Q13.8 would apply; this is unverified. |
| ICD-11 / MeSH | No disease-specific entry found. |

**Synonyms:** anterior segment dysgenesis 6, multiple subtypes; ASGD6; anterior segment dysgenesis type 6. Historically, CYP1B1-related Peters anomaly cases are also referred to as "CYP1B1-related Peters anomaly" ([MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)).

**Data source type:** The data are aggregated at disease level (OMIM, MedGen, GTR, LOVD) and come from small case reports and series. There are no EHR or registry cohorts.

## 2. Etiology

**Primary cause.** The disease is germline, biallelic loss of CYP1B1 function, inherited as an autosomal recessive trait ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/617315); [MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)). The same gene is the main cause of primary congenital glaucoma (PCG; GLC3A, OMIM 231300):
- Stoilov et al. found homozygous CYP1B1 frameshift mutations in five families linked to 2p21. The mutations were absent from 470 control chromosomes ([PMID 9097971](https://pubmed.ncbi.nlm.nih.gov/9097971/)).
- A follow-up study found 16 mutations in 22 families ([PMID 9497261](https://pubmed.ncbi.nlm.nih.gov/9497261/)).

ASGD6 and PCG are best viewed as one allelic spectrum.

**Genetic risk factors**
- **Consanguinity.** Edward et al. (2004) studied 11 patients with Peters anomaly from 10 **consanguineous Saudi families**. They found **homozygous CYP1B1 mutations in 6 patients from 5 families**: 5 were homozygous for p.Gly61Glu (G61E) and 1 for 143del10. No mutations were found in *FOXC1*, *PITX2*, *PAX6* or *FOXE3* (Ophthalmic Genet 2004;25:257–270, DOI 10.1080/13816810490902648; PMID not retrieved).
- **Founder alleles.** Eight CYP1B1 mutations recurred on shared haplotypes, which "reveal[s] founder effects" ([PMID 16735994](https://pubmed.ncbi.nlm.nih.gov/16735994/)). In Saudi Arabia, three distinctive mutations accounted for 24 of 25 PCG families ([PMID 9463332](https://pubmed.ncbi.nlm.nih.gov/9463332/)), and G61E is by far the most common allele ([PMID 22128238](https://pubmed.ncbi.nlm.nih.gov/22128238/); [PMC4258803](https://pmc.ncbi.nlm.nih.gov/articles/PMC4258803)).
- **Modifiers (human).** Some relatives of affected people carry the same homozygous genotype but were clinically unaffected, had classic PCG, or had Peters anomaly. Edward et al. therefore proposed that "modifiers of the ocular phenotype" exist (OMIM summary of Edward 2004). No human modifier gene has been confirmed.
- **Modifiers (mouse).** **Tyrosinase (*Tyr*)** deficiency increases the severity of drainage-structure dysgenesis in *Cyp1b1*-/- mice ([PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)).

**Environmental risk factors:** None identified.

**Protective factors:** No human data. In mice, L-DOPA, the product of tyrosinase, reduced the dysgenesis in *Cyp1b1*-/-;*Tyr*-/- eyes ([PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)). The antioxidant N-acetylcysteine (NAC) restored trabecular meshwork structure in *Cyp1b1*-/- mice ([PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/)).

**Gene–environment interaction:** Only inferred. Oxidative stress modulates the *Cyp1b1*-null phenotype in mice ([PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/)). No human gene–environment data were found.

## 3. Phenotypes

Frequencies are not established because the case numbers are very small. The table summarises the OMIM/GTR clinical synopsis, Disease Ontology HPO annotations ([glycosmos](https://glycosmos.org/diseases/DOID:0080611)) and the case literature.

| Phenotype | Suggested HPO | Onset | Severity / course | Frequency | Source |
|---|---|---|---|---|---|
| Peters anomaly (central corneal opacity with iridocorneal or lenticulocorneal adhesions) | HP:0000659 Peters anomaly | Congenital | Severe; stable defect | Main reported subtype | PMID 11403040; Edward 2004 |
| Corneal opacity | HP:0007957 Corneal opacity | Congenital | Variable | Frequent | OMIM/DO |
| Developmental / congenital glaucoma | HP:0001087 Developmental glaucoma; HP:0008007 Primary congenital glaucoma | Congenital–childhood | Progressive without treatment | ">50%" | GTR/OMIM |
| Corneal edema | HP:0012040 | Infancy | Variable | Frequent | OMIM synopsis |
| Corneal neovascularization | HP:0011496 | Childhood | Progressive | Occasional | DO HPO list |
| Abnormal Descemet membrane | HP:0011490 Abnormal Descemet membrane morphology | Congenital | — | Frequent in Peters anomaly | DO HPO list |
| Posterior synechiae | HP:0007833 Posterior synechiae of the anterior chamber | Congenital | — | ? | DO HPO list |
| Iris hypoplasia, corectopia, polycoria | HP:0007676; HP:0009918; HP:0011525 (IDs to verify) | Congenital | Stable | Occasional | OMIM synopsis (search summary) |
| Posterior embryotoxon / Axenfeld–Rieger anomaly | HP:0000627; HP:0000481 Abnormal cornea morphology | Congenital | Stable | Rare | PMID 16735994; PMC2934855 |
| Abnormal corneal diameter (megalocornea/buphthalmos or microcornea) | HP:0000485; HP:0000482 | Congenital | — | Occasional | OMIM synopsis |
| Ectropion uveae, aniridia, sclerocornea | HP:0007988; HP:0000526; HP:0000647 | Congenital | — | Rare | PMC5070572 |
| Congenital anterior staphyloma | (no specific HPO term; use HP:0000481) | Congenital | Severe | 2 reported cases | PMC3938497 |
| Severely reduced vision | HP:0000505 Visual impairment | Infancy | Often severe | Frequent | OMIM synopsis |
| Autosomal recessive inheritance | HP:0000007 | — | — | — | OMIM |

**Systemic features:** None. The Arizona HOD summary notes that no systemic abnormalities have been reported in CYP1B1 ASGD. This distinguishes it from Peters-plus syndrome (*B3GLCT*).

**Quality of life:** No ASGD6-specific EQ-5D, SF-36 or vision-related quality-of-life data were found. The impact comes from bilateral visual impairment from early childhood, together with repeated surgery and amblyopia.

## 4. Genetic / Molecular Information

**Gene.** *CYP1B1* is located at 2p22.2 and encodes a 543-amino-acid protein ([NCBI Gene 1545](https://www.ncbi.nlm.nih.gov/gene/1545); [UniProt Q16678](https://uniprot.org/uniprotkb/Q16678)). The gene entry is OMIM *601771.

**Reported ASGD6 variants**

| Variant | Type | Zygosity / phenotype | Source |
|---|---|---|---|
| p.Gly61Glu (c.182G>A; g.3987G>A) | Missense | Homozygous; Peters anomaly (Saudi, 5 patients); congenital anterior staphyloma | Edward 2004; PMC3938497 |
| 143del10 (10-bp deletion, frameshift) | Frameshift | Homozygous; Peters anomaly | Edward 2004 (as summarised in search results) |
| Unnamed pair | Two pathogenic alleles | Compound heterozygous; Peters anomaly with secondary glaucoma (Mohawk/French-Canadian boy, age 6) | PMID 11403040 |
| Various | Missense and truncating | Compound heterozygous; Axenfeld–Rieger anomaly with congenital glaucoma | PMID 16735994; PMC2934855 |
| p.Ala119Ser + p.Leu432Val | Missense | Compound heterozygous; anterior staphyloma | PMC3938497 |

**Caution on p.Ala119Ser + p.Leu432Val:** Both are widely recognised as common *CYP1B1* polymorphisms. This is my own background knowledge and was not verified against gnomAD in this session. Their pathogenicity is therefore doubtful.

- **ClinVar classifications and gnomAD allele frequencies:** Not retrieved. G61E is classified Pathogenic in ClinVar for PCG; this is also unverified here.
- **Origin:** Germline only. There are no somatic data.
- **Functional consequence:** Loss of function. Human CYP1B1 mRNA induced coloboma when expressed in zebrafish, but "clinically relevant mutant forms did not" ([PMID 28192799](https://www.pubmed.gov/28192799/)).
- **Modifier genes:** Proposed but not identified in humans. *Tyr* is a modifier in mice ([PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)).
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** None reported for ASGD6. Large deletions involving 2p22 were not retrieved.

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. This section is not applicable beyond the mouse antioxidant and L-DOPA modifier data in Section 2.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps marked *inferred* are extrapolated from PCG or animal models)

1. Biallelic *CYP1B1* loss-of-function variants (e.g., G61E, frameshifts) **lead to** absent or inactive CYP1B1 monooxygenase. This is shown for zebrafish expression of mutant constructs ([PMID 28192799](https://www.pubmed.gov/28192799/)).
2. Loss of CYP1B1 activity **results in** disturbed metabolism of its endogenous substrates. CYP1B1 converts retinol to retinal and retinoic acid independently of RALDH (Chambers et al. 2007, *Development* 134:1369). *Inferred* link to the eye defect, because zebrafish ocular effects were retinoic-acid-independent ([PMID 28192799](https://www.pubmed.gov/28192799/)).
3. Loss of CYP1B1 **leads to** increased oxidative stress and reduced periostin (Postn) in trabecular meshwork cells ([PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/)). This is shown in mouse.
4. **Branch A.** Altered extracellular matrix and adhesion **results in** "irregular collagen distribution" and dysgenesis of the trabecular meshwork and angle ([PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/); [PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)). This **leads to** reduced aqueous outflow, raised intraocular pressure, and congenital or childhood glaucoma.
   **Branch B.** Altered periocular neural crest migration into the anterior segment, shown in zebrafish as "premature breakdown of laminin in the ventral fissure and altered subsequent neural crest migration" ([PMID 28192799](https://www.pubmed.gov/28192799/)). *Inferred* to **result in** failed separation of the cornea from the iris and lens (Peters anomaly), defective corneal endothelium and Descemet membrane, and iris hypoplasia or Axenfeld–Rieger features.
5. Corneal endothelial and Descemet defects, combined with raised pressure, **lead to** corneal edema, opacity and vascularization. Together with glaucomatous optic neuropathy, these **result in** severe early visual impairment and amblyopia.
6. Genetic background **modifies** steps 3–4. Same-genotype siblings vary in severity ([Edward 2004](https://informahealthcare.com/doi/abs/10.1080/13816810490902648)), and *Tyr* is a modifier in mice ([PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)).

**Pathway and process terms**
- Retinoid metabolism: GO:0001523 retinoid metabolic process; GO:0042574 retinal metabolic process
- Oxidative stress: GO:0006979 response to oxidative stress
- Development: GO:0001654 eye development; GO:0002088 lens development in camera-type eye; GO:0061303 cornea development in camera-type eye; GO:0001755 neural crest cell migration
- Extracellular matrix: GO:0030198 extracellular matrix organization
- Melanin / L-DOPA pathway as modifier: GO:0042438 melanin biosynthetic process; CHEBI:15765 L-DOPA

**Cell types (CL):**
- CL:0000333 neural crest cell (periocular mesenchyme)
- CL:0002367 trabecular meshwork cell
- CL:0000132 corneal endothelial cell
- CL:0000575 corneal epithelial cell
- Iris stromal cells (no specific CL term)

**Protein dysfunction and metabolism:**
- CYP1B1 is a heme-thiolate monooxygenase in the endoplasmic reticulum (CHEBI:30413 heme). The disease mechanism is loss of enzymatic function.
- Substrates include retinol (CHEBI:17336) and estradiol (CHEBI:16469). Estrogen 4-hydroxylation was not verified in this session.

**Immune involvement:** Graft rejection after keratoplasty is a secondary immune process. There is no primary immune mechanism.

**Molecular profiling, single-cell, spatial and CRISPR-screen data specific to ASGD6:** None found.

## 7. Anatomical Structures Affected

- **Organ and system:** The eye only (UBERON:0000970), visual system. It is bilateral in most cases but can be asymmetric (case literature). There is no secondary organ involvement.
- **Structures:**
  - Cornea (UBERON:0000964), including corneal endothelium (UBERON:0001985), Descemet membrane (UBERON:0004367) and corneal stroma (UBERON:0001777)
  - Iris (UBERON:0001769)
  - Trabecular meshwork (UBERON:0005969)
  - Anterior chamber / iridocorneal angle (UBERON:0001766)
  - Lens (UBERON:0000965)
  - Optic nerve head, secondarily through glaucoma (UBERON:0001783)
- **Cells:** Neural-crest-derived periocular mesenchyme. CYP1B1 is expressed in the ocular region in embryos and strongly in the anterior uveal tract ([PMID 9497261](https://pubmed.ncbi.nlm.nih.gov/9497261/)).
- **Subcellular:** Endoplasmic reticulum membrane (GO:0005789); mitochondrion, reported for CYP1B1 in UniProt but not verified here.

## 8. Temporal Development

- **Onset:** Congenital, with structural defects present at birth. Glaucoma may be present at birth or develop in childhood (">50% develop glaucoma in childhood", GTR).
- **Course:** The structural dysgenesis is non-progressive. Secondary glaucoma, corneal decompensation and vascularization, graft failure and amblyopia are progressive and lifelong.
- **Natural history:** Peters anomaly eyes "steadily decline over time" in long-term follow-up ([Review of Optometry](https://www.reviewofoptometry.com/news/article/peters-anomaly-eyes-steadily-decline-over-time); Dolezal 2019 AJO).
- **Critical period:** The first months to years of life are the amblyopia-sensitive period. This drives early clearing of the visual axis. Graft failure correlates with surgery before 6 months of age (keratoplasty series, see Section 12).
- **Remission:** None.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive.
- **Penetrance:** Incomplete and variable. Homozygous relatives can be unaffected (Edward 2004).
- **Expressivity:** Highly variable, even within one family. The same genotype can cause PCG, Peters anomaly, or no disease.
- **Not reported:** Anticipation and germline mosaicism.
- **Consanguinity:** Strongly associated (Saudi cohorts).
- **Founder effects:** G61E in Saudi Arabia and the Middle East; 8 founder haplotypes overall ([PMID 16735994](https://pubmed.ncbi.nlm.nih.gov/16735994/)).
- **Contribution of CYP1B1 to disease:** CYP1B1 explains about 20–30% of PCG in mixed populations and up to about 85% in consanguineous populations ([PMC384919](https://pmc.ncbi.nlm.nih.gov/articles/PMC384919)). Its share of Peters anomaly is substantial in Saudi Arabia (6 of 11 patients) but appears low elsewhere. In a mostly sporadic cohort of 41 anterior segment disorder cases, only isolated CYP1B1 cases were found (Ma et al. 2020, *Genet Med*, [DOI 10.1038/s41436-020-0854-x](https://www.nature.com/articles/s41436-020-0854-x)).
- **Prevalence:** No figure exists for ASGD6. For context, the US incidence of Peters anomaly (all causes) is about 1.5 per 100,000 births, and vision-interfering congenital corneal opacity about 2.2 per 100,000 (Kurilec & Zaidman 2014, *Cornea*, [PMID 24977984](https://www.qxmd.com/r/24977984)).
- **Carrier frequency, sex ratio, age distribution:** Not retrieved. Under recessive inheritance, no sex bias is expected.

## 10. Diagnostics

- **Clinical examination:**
  - Slit-lamp and examination under anaesthesia
  - Intraocular pressure measurement
  - Corneal diameter
  - Gonioscopy
  - Anterior-segment OCT or ultrasound biomicroscopy to define iridocorneal and lenticulocorneal adhesions and Descemet defects
  - Optic disc assessment

  These are standard practice; I did not retrieve a specific guideline document.
- **Genetic testing:**
  - First-tier: a multigene ASD/glaucoma panel or exome sequencing covering *CYP1B1*, *FOXC1*, *PITX2*, *PAX6*, *FOXE3*, *PITX3*, *B3GLCT* and *LTBP2*.
  - Single-gene *CYP1B1* sequencing is reasonable in consanguineous Middle-Eastern families (G61E).
  - Genome sequencing with structural-variant analysis increases yield in ASD (Ma 2020).
  - GTR lists tests for C4310623; I could not retrieve the count.
  - Chromosomal microarray helps with the differential diagnosis (*FOXC1*/*PITX2* deletions).
- **Laboratory, biomarker, imaging and omics tests:** None disease-specific.
- **Differential diagnosis:**
  - Dominant ASGD caused by *FOXC1*/*PITX2* (Axenfeld–Rieger, often with systemic features)
  - *PAX6* (aniridia, Peters anomaly)
  - *FOXE3* (ASGD2)
  - *PITX3*
  - Peters-plus syndrome (*B3GLCT*; short stature, cleft lip, developmental delay)
  - Isolated PCG (*CYP1B1*, *LTBP2*, *TEK*)
  - Birth trauma or forceps injury, congenital infection, sclerocornea, mucopolysaccharidoses
- **Screening:** No newborn screening. Cascade testing and carrier testing of relatives in families with known variants.

## 11. Outcome / Prognosis

- **Survival:** Normal life expectancy. There is no systemic disease.
- **Morbidity:** Lifelong visual impairment, often severe.
- **Prognostic factors:** Glaucoma worsens visual prognosis ("Children with glaucoma have a poorer visual prognosis"). Bilateral involvement, total limbal opacification, stromal vessels and preoperative glaucoma predict graft failure (keratoplasty series, see Section 12).
- **Complications:** Glaucoma, corneal decompensation, graft rejection or failure, amblyopia, cataract, retinal detachment after surgery.
- **Genotype-specific outcome data and quality-of-life data:** None found.

## 12. Treatment

There is no disease-modifying therapy, and management follows Peters anomaly and congenital glaucoma care.

- **Glaucoma surgery** (NCIT terms to verify: trabeculectomy, goniotomy, glaucoma drainage device): angle surgery, trabeculotomy, trabeculectomy, tube shunts, cyclodestruction. Surgical intervention controlled IOP in only about 32% of Peters anomaly eyes with congenital glaucoma in one review ([PMC1722090](https://pmc.ncbi.nlm.nih.gov/articles/PMC1722090)).
- **IOP-lowering medication:** Topical beta-blockers, carbonic anhydrase inhibitors and prostaglandin analogues as bridging or adjunct therapy (standard practice; not retrieved).
- **Penetrating keratoplasty** (NCIT: Corneal Transplantation) for central opacity:
  - Graft survival was 60% at 1 year and 34% at 10 years in 58 eyes (Dolezal 2019 AJO).
  - Another series reported a 52% chance of a clear graft at 6 months, falling to 22% at 2 years.
  - Rejection is the most common cause of failure.
  - Keratoplasty did not increase glaucoma rates.
  - Sources: [PMC1920761](https://pmc.ncbi.nlm.nih.gov/articles/PMC1920761); [PMID 17601429](https://www.pubmed.gov/17601429/); [PMID 11705147](https://pubmed.ncbi.nlm.nih.gov/11705147/).
- **Other options:** Optical iridectomy, lensectomy, and keratoprosthesis in refractory cases (standard practice; not specifically retrieved).
- **Supportive care:** Amblyopia therapy (patching), refractive correction, low-vision rehabilitation.
- **Experimental or advanced therapy:** No gene, cell or RNA therapy and no registered ASGD6 trials were found.
- **Preclinical leads:** NAC, an antioxidant (CHEBI:28939), in *Cyp1b1*-/- mice ([PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/)), and L-DOPA (CHEBI:15765) in *Cyp1b1*/*Tyr* mice ([PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/)).
- **Pharmacogenomics:** None relevant.

## 13. Prevention

- **Primary prevention:** Genetic counselling. The recurrence risk for carrier couples is 25%. Carrier testing is particularly relevant where consanguinity is common.
- **Reproductive options:** Prenatal diagnosis or preimplantation testing once both familial variants are known.
- **Secondary prevention:** Early examination and IOP monitoring of at-risk siblings, because penetrance is incomplete and expressivity variable.
- **Tertiary prevention:** Lifelong IOP surveillance, graft-rejection monitoring, amblyopia management.
- **Not applicable:** Vaccines, environmental measures and prophylaxis.

## 14. Other Species / Natural Disease

- No naturally occurring CYP1B1-related anterior segment dysgenesis was found in OMIA. Note that *CYP1B1*-independent glaucoma occurs in dogs and other species.
- **Orthologs:** Mouse *Cyp1b1* (NCBI Gene 13078) and zebrafish *cyp1b1*. These gene IDs are from my background knowledge and were not verified in this session.
- **Conservation:** CYP1B1 expression is conserved in early embryos during ocular, neural crest and hindbrain development across species. Human wild-type CYP1B1 is functionally active in zebrafish ([PMID 28192799](https://www.pubmed.gov/28192799/)).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

| Model | Phenotype | Recapitulation and limitations | Source |
|---|---|---|---|
| *Cyp1b1*-/- knockout mouse | Drainage-structure abnormalities "resembling those reported in human PCG patients". Marked disruption of the trabecular meshwork from 3 weeks of age; irregular collagen; increased oxidative stress; low periostin | Models the angle and trabecular defects well. Mice usually lack Peters-type corneal adhesions and overt raised IOP. Phenotype depends on genetic background | [PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/); [PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/); [PMID 26005555](https://pubmed.ncbi.nlm.nih.gov/26005555/) |
| *Cyp1b1*-/-;*Tyr*-/- double mutant (albino) | More severe dysgenesis, rescued by L-DOPA | Modifier and therapy studies | [PMID 12624268](https://pubmed.ncbi.nlm.nih.gov/12624268/) |
| *Cyp1b1*-/- trabecular meshwork cells (in vitro) | Altered adhesion, oxidative stress, low Postn; reversed by NAC or by restoring Cyp1b1 | Cell-level mechanism studies | [PMID 23979599](https://pubmed.ncbi.nlm.nih.gov/23979599/) |
| Zebrafish *cyp1b1* knockdown or overexpression | Early laminin breakdown in the ventral fissure, altered neural crest migration, coloboma with overexpression; retinoic-acid-independent | Tests neural crest and anterior segment hypotheses and variant function. Knockdown (morpholino) caveats apply | [PMID 28192799](https://www.pubmed.gov/28192799/) |

**Resources:** MGI (OMIM:617315 disease page), ZFIN (ZDB-PUB-170214-1). No patient iPSC or organoid models of ASGD6 were found.

---

### Key references (retrieved this session)
- Stoilov et al. 1997, PMID 9097971: CYP1B1 identified as the GLC3A gene
- Stoilov et al. 1998, PMID 9497261
- Bejjani et al. 1998, PMID 9463332
- Vincent et al. 2001, *J Med Genet* 38:324, PMID 11403040: Peters anomaly, compound heterozygote
- Libby et al. 2003, *Science* 299:1578, PMID 12624268
- Edward et al. 2004, *Ophthalmic Genet* 25:257, DOI 10.1080/13816810490902648
- Chavarria-Soley et al. 2006, *Mol Vis* 12:523, PMID 16735994
- Chambers et al. 2007, *Development* 134:1369
- Tanwar et al. 2010, PMC2934855
- Zhao et al. 2013, *Mol Cell Biol*, PMID 23979599
- Al Judaibi et al. 2014, PMC3938497
- Kurilec & Zaidman 2014, PMID 24977984
- Zhao et al. 2015 review, PMID 26005555
- CYP1B1 phenotype-expansion study 2016, PMC5070572
- Williams et al. 2017, PMID 28192799
- Dolezal et al. 2019, *AJO*
- Ma et al. 2020, *Genet Med*, DOI 10.1038/s41436-020-0854-x

**Gaps:** OMIM full text, ClinVar/gnomAD variant data, an Orphanet code, ICD codes, verified HPO frequencies, quality-of-life data, and ASGD6-specific prevalence could not be retrieved in this run.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 22 |
| On topic | 16 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41436-020-0854-x` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16735994` *(abstract only)*: "reveal[s] founder effects"
  - Text part not found as substring: 'reveal founder effects' (note: only abstract available for PMID:16735994, full text may contain this excerpt)
- `PMID:28192799`: "clinically relevant mutant forms did not"
  - closest text in source: "The injection of human CYP1B1 mRNA containing clinically relevant g.3976G>C (D, D'), g.4490G>A (E, E'), or g.8168G>A (F, F') mutations did not disrupt eye or neural crest development"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 14 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015016` (3 mentions) - the report calls it "if available"; MONDO calls it **anterior segment dysgenesis 6**
- `UBERON:0000970` (1 mention) - the report calls it "Organ and system:** The eye only"; UBERON calls it **eye**
- `CHEBI:28939` (1 mention) - the report calls it "Preclinical leads:** NAC, an antioxidant"; CHEBI calls it **N-acetyl-L-cysteine**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0012040` (1 mention) - the report calls it "Corneal edema"; HP calls it **Corneal stromal edema**
- `CHEBI:17336` (1 mention) - the report calls it "Substrates include retinol"; CHEBI calls it **all-trans-retinol**, and lists "trans-retinol" among its other names
- `UBERON:0005969` (1 mention) - the report calls it "Trabecular meshwork"; UBERON calls it **eye trabecular meshwork**, and lists "trabecular meshwork" among its other names
- `UBERON:0001766` (1 mention) - the report calls it "Anterior chamber / iridocorneal angle"; UBERON calls it **anterior chamber of eyeball**
- `UBERON:0001783` (1 mention) - the report calls it "Optic nerve head, secondarily through glaucoma"; UBERON calls it **optic disc**, and lists "optic nerve head" among its other names
- `GO:0005789` (1 mention) - the report calls it "Subcellular:** Endoplasmic reticulum membrane"; GO calls it **endoplasmic reticulum membrane**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.
