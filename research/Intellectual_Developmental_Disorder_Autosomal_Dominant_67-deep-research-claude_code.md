---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T19:56:45.754256'
end_time: '2026-12-22T20:05:52.497637'
duration_seconds: 546.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder, Autosomal Dominant 67
  mondo_id: MONDO:0030964
  category: Mendelian
  causal_genes: GRIA1
  omim_id: OMIM:619927
  synonyms: MRD67; mental retardation, autosomal dominant 67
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 30
  total_cost_usd: 1.7837176149999998
  session_id: 1b1b5880-49d5-400b-8ac2-d2bb07e5fd00
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 172
  retrieval_calls: 170
  assistant_text_blocks: 3
citation_count: 28
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 18
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:34211152
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 73
  verified: 69
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 68
  labels_matching: 67
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0030964
    reported_labels:
    - intellectual developmental disorder, autosomal dominant 67
    - Mondo
    ontology_label: intellectual developmental disorder, autosomal dominant 67
  not_configured: 3
  not_configured_terms:
  - DOID:0061040
  - MGI:95808
  - RGD:621531
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder, Autosomal Dominant 67
- **MONDO ID:** MONDO:0030964 (if available)
- **Causal gene(s):** GRIA1
- **OMIM:** OMIM:619927
- **Synonyms:** MRD67; mental retardation, autosomal dominant 67
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder, Autosomal Dominant 67** covering all of the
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

Most sources are in. I'm still collecting the patient-level details from the 2022 cohort paper and the variant function data, then I'll write the report.

## Ismail et al. 2022 (AJHG) GRIA1: report

**Article:** "Identification and functional evaluation of GRIA1 missense and truncation variants in individuals with ID: An emerging neurodevelopmental syndrome." Am J Hum Genet 109(7):1217–1241, doi 10.1016/j.ajhg.2022.05.009.

**URL read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9300760/fullTextXML, at offsets 0, 39914, 79828, 119828 and 139914.

**Coverage and failures:**
- The first call (offset 0, first prompt) returned HTTP 500. That is a permanent failure under the rules, so I did not retry it. Later calls to the same URL at other offsets succeeded.
- Verbatim text covers the whole article body (methods, results, Tables 1–3, discussion) except about 86 characters at offset 119,742 and the reference list.
- Supplements (mmc1.pdf, mmc2.pdf) were not fetched. They hold the individual case stories, Figure S2 (knockout data), Table S1 and Figures S3–S5. Any per-individual or knockout numbers beyond what is below are there.
- Some fetches returned model-extracted summaries. I did not use them for any value. Everything below comes from verbatim text or tables, and I flag where the source is internally inconsistent.

**Quotes (all under 125 characters):**
1. Abstract: "Seven unrelated individuals with rare GRIA1 variants were identified."
2. Abstract: "The homozygous stop-gain variant completely destroys the expression of GluA1-containing AMPARs."
3. Results: "The truncating stop-gain variant was inherited as autosomal recessive homozygous variants from consanguineous parents."
4. Results: "Normal brain MRI was reported for all individuals except individual 7"
5. Results: "Transient motor differences were seen in almost all post-hatching knockout (27 of 30 animals)"

### Per-individual clinical data (Table 2 unless noted)

| Field | Ind 1 | Ind 2 | Ind 3 | Ind 4 | Ind 5 | Ind 6 | Ind 7 |
|---|---|---|---|---|---|---|---|
| Variant | c.1129C>T p.Arg377Ter | c.1906G>A p.Ala636Thr | c.1906G>A p.Ala636Thr | c.1906G>A p.Ala636Thr | c.1880T>C p.Ile627Thr | c.2234G>A p.Gly745Asp | c.1034G>A p.Arg345Gln |
| Zygosity | homozygous | het | het | het | het | het | het |
| Inheritance | autosomal recessive, consanguineous parents (text) | de novo (text) | de novo (text) | de novo (text) | de novo (text) | de novo (text) | not known (text: "information ... lacking") |
| Age (yr) | 10 | 7 | 13 | 26 | N.R. | 21 | N.R. |
| Sex | F | F | M | F | M | F | N.R. |
| ID / severity | yes / severe | yes / severe | yes / severe | yes / moderate | yes / not classified | yes / moderate | yes / not classified |
| Speech | non-verbal | non-verbal | non-verbal | "language difficult to understand" | N.R. | simple verbal language | N.R. |
| Motor | walked 14 mo; tip-toe walking | walked 12 mo; sat 12 mo | walked 18 mo; sat 5 mo | walked 17 mo | N.R. | walked 13 mo; delayed fine motor, coordination; dystonia, catatonia | N.R. |
| Behaviour | self-injurious behaviour | unspecified | ADHD, ASD | ADHD | unspecified | anxiety, anger tantrums, ASD | N.R. |
| Epilepsy | yes (treatment-resistant focal seizures, text) | N.R. | no | no | no | no | no |
| EEG | frequent interictal epileptiform discharges, spikes over posterior regions | N.R. | N.R. | N.R. | N.R. | normal | N.R. |
| MRI | normal | normal | normal | normal | normal | normal | N.R. |
| Sleep | poor, melatonin | N.R. | poor, melatonin | normal | normal | poor (no melatonin listed) | N.R. |
| Dysmorphism | none listed | mild upslanting palpebral fissures | broad forehead, telecanthus | none | flushed cheeks and ears; high arched palate | normal | N.R. |
| Endocrine | precocious puberty from age 6 | N.R. | no | no | no | hypothyroidism; PCOS | N.R. |
| Cardiac | N.R. | N.R. | N.R. | no | bicuspid aortic valve | no | N.R. |
| Vision | intermittent left divergent squint | N.R. | possible squint, undiagnosed | hypermetropia, astigmatism; glasses at 11 mo | N.R. | normal | N.R. |
| OFC (cm) / height (cm) / weight (kg) / age at exam | 49 / 140.5 / 31 / 9.5 | 50 / 118 / 26 / 5.5 | 53 / 107.3 / 21 / 4 | N.R. / 149 / 60 / 26 | N.R. | N.R. / 157.5 / 54 / 19.5 | N.R. |
| Other genetics | normal SLC2A1 and epilepsy/severe-delay panel | normal 250k SNP array; FMR1 normal | N.R. | normal array CGH | N.R. | N.R. (targeted panel per Methods) | not available (Methods) |

Infections and GI findings are not reported for any individual.

Walking age is "12 to 17 months" in the text, but Table 2 lists 18 months for individual 3.

### Aggregate counts
- Genotype: 1/7 homozygous (nonsense); 6/7 heterozygous missense. p.Ala636Thr is in 3/7 (individuals 2–4).
- Sex (Table 2): 4 F, 2 M, 1 not reported.
- Age: 7–26 years.
- ID: 7/7 listed. Severity given for 5/7: severe 3/7, moderate 2/7; not classified 2/7.
- Speech: non-verbal 3/7; difficult-to-understand 1/7; simple language 1/7; not reported 2/7.
- Epilepsy: 1/7 (individual 1). EEG reported in 2/7 (individual 1 abnormal, individual 6 normal).
- MRI: normal in 6/6 with data.
- Sleep problems: 3/6 with data (individuals 1, 3, 6). Melatonin: 2/7 (individuals 1, 3).
- ASD: 2/7 in Table 2 (individuals 3, 6). ADHD: 2/7 (individuals 3, 4). Unspecified behaviour problems: 2/7. Self-injury: 1/7.
- Dysmorphic features: 3/7 (individuals 2, 3, 5).
- Endocrine: 2/7 (individuals 1, 6). Cardiac: 1/7 (bicuspid aortic valve).
- Movement: the text says no individual had a movement disorder, but Table 2 lists tip-toe walking (1) and dystonia/catatonia (6).

### Electrophysiology (Table 3, verbatim)
Values are mean (95% CI; n). Stars: * p<0.05, ** p<0.01, *** p<0.001 vs WT. "n.d." means not determined.

**Homomeric GluA1**

| Receptor | Current (nA) | +CTZ (nA) | Glu EC50 (µM) | Fold desens. | KA/Glu (%) |
|---|---|---|---|---|---|
| WT | 104 (81–127; 53) | 4,074 (2,316–5,832; 45) | 23 (21–25; 25) | 62 (51–72; 21) | 21 (18–25; 36) |
| R345Q (printed "R354Q") | 114 (63–164; 20) | 2,081 (524–1,959; 14) | 14 (12–16; 10) | 71 (48–94; 15) | 24 (17–32; 9) |
| I627T | 1*** (0–1; 26) | 12*** (8–17; 31) | 28* with CTZ (26–30; 20) | 52 (35–69; 10) | 5*** (4–7; 10) |
| A636T | 993*** (746–1,246; 43) | 1,105** (729–1,482; 22) | 0.9 (0.8–1.0; 26) | 1.9*** (1.6–2.4; 24) | 52*** (46–56; 25) |
| G745D | 0*** (0–1; 34) | 0*** (0–1; 22) | n.d. | n.d. | n.d. |
| R377X | 0*** (0–0; 10) | 0*** (10) | n.d. | n.d. | n.d. |

Text: WT current rises 61-fold with CTZ. Note the printed R345Q +CTZ CI does not contain its mean.

**Heteromeric (+GluA2R), with and without γ-2**

| Receptor | Current (nA) | +CTZ (nA) | Glu EC50 (µM) | Fold desens. | KA/Glu (%) |
|---|---|---|---|---|---|
| WT | 511 (372–651; 54) | 7,051 (4,631–9,472; 26) | 18 (17–18; 31) | 57 (46–66; 19) | 30 (27–32; 25) |
| WT + γ-2 | 1,474 (1,028–1,919; 53) | 7,930 (4,350–11,509; 23) | 14 (12–17; 11) | 7.2 (5.6–8.7; 46) | 74 (69–78; 27) |
| R345Q | 255 (179–331; 26) | 3,587 (2,187–4,987; 10) | 9.4 (8.4–11; 13) | 38 (26–48; 9) | 30 (27–35; 16) |
| R345Q + γ-2 | 1,001 (720–1,282; 43) | 4,433 (2,637–6,230; 16) | 5.9 (4.7–7.2; 12) | 5.9 (4.3–7.5; 16) | 80 (73–87; 16) |
| I627T | 40*** (28–52; 25) | 2,728** (1,821–3,635; 16) | 15 (13–17; 10) | 72 (47–97; 12) | 9*** (8–11; 17) |
| I627T + γ-2 | 825 (610–1,041; 41) | 13,505* (7,835–19,174; 9) | 11 (9–13; 17) | 14 (12–18; 13) | 66 (61–71; 11) |
| A636T | 2,064** (1,437–2,690; 27) | 2,474** (1,636–3,313; 16) | 4.2 (3.9–4.6; 10) | 1.1*** (1.0–1.3; 16) | 81*** (70–90; 15) |
| A636T + γ-2 | 2,504 (1,151–3,857; 20) | 1,961** (1,650–3,758; 12) | 5.8 (4.8–7.1; 13) | 1.3*** (1.1–1.4; 14) | 65 (55–75; 11) |
| G745D | 83*** (57–109; 29) | 347*** (191–504; 11) | 14 (13–16; 11) | 6.7*** (6.0–7.0; 11) | 58*** (52–63; 11) |
| G745D + γ-2 | 219*** (134–303; 31) | 767*** (354–1,179; 22) | 5.8 (4.3–8.0; 10) | 7.3 (5.8–8.9; 26) | 94*** (89–99; 11) |
| R377X + GluA2R | 0*** (10) | 0*** (10) | n.d. | n.d. | n.d. |
| R377X + GluA2R + γ-2 | 0*** (10) | 22*** (2–40; 10) | n.d. | n.d. | n.d. |

Text-versus-table conflicts:
- The text gives I627T heteromer KA/Glu as 9% (and 6% in one place). The text also gives G745D as 9% against WT 30%, but the table gives G745D as 58% and WT as 30%.
- The text says the R377X γ-2 currents were 10–20 nA in some oocytes. The table gives 22 nA (2–40) with CTZ.

### Surface expression and controls
- β-lactamase assay: all mutants except R377X were "similar to WT". No numbers are given for the other mutants. R377X gave 0.002 vs 0.001 OD/h in un-injected oocytes (p = 0.72).
- Confocal (HEK293): WT GFP-GluA1 localised to the membrane; GFP-R377X was intracellular.
- Immunoblot: WT gave a 100 kDa band with N- and C-terminal antibodies. R377X gave a 43 kDa band with the N-terminal antibody only; no C-terminal signal. The authors state that read-through "does not occur".
- Controls: un-injected oocytes gave no Glu response with or without CTZ. Methods list a tyrosinase crispant as a control.

### gnomAD, ACMG and constraint
- Table 1 gnomAD frequency: 0 for R377X, I627T, A636T and G745D; R345Q is 1.24 × 10⁻⁵.
- CADD (Table 1): R377X 36.0, A636T 29.3, G745D 28.1, I627T 28.5, R345Q 21.8. SIFT and PolyPhen-2 call R345Q tolerated or benign and the other four deleterious or damaging.
- Text: "Except for Arg345, no other missense variants affecting the residues exist in" gnomAD, which "may indicate sensitivity to missense variation".
- MTR: I627 0.41, A636 0.33 (lower 5th percentile); G745 0.66 (local minimum).
- Classification: the paper says GRIA1 variants are "classified as variants of uncertain significance" under ACGS guidelines.
- No gene-level constraint metrics (pLI, LOEUF) and no per-variant ACMG criteria appear in the verbatim text.

### Xenopus model (CRISPR-Cas9 F0 mosaics, X. tropicalis)
- Knockout (em1): exon 2 target. Predominantly a 7 bp deletion; >75% indels (Figure S2A, supplement).
- Crispant (em2): exon 8, targeting the genomic DNA encoding 18 amino acids upstream of Arg377. Eight subcloned amplicons (Figure 2A): none were wild type, and four clones were frameshift-truncating (text: "half").
- Development and morphology: brain length 1.33 ± 0.1 mm (control, n = 36) vs 1.31 ± 0.1 mm (crispant, n = 36), p = 0.537. No consistent craniofacial abnormality.
- Motor: 27/30 knockouts and 23/30 crispants showed post-hatching motor differences. Both mutants hatched later and showed abnormal tactile escape responses.
- Seizure-like behaviour: episodic "manic" bouts with C-shaped contractions, then immobility, in 5 of 50 animals. Counts are not given by genotype.
- Working memory (FMP Y-maze, 1 h): WT vs crispant, 60 vs 60 tadpoles; ANCOVA F(2,176) = 10.3, p < 0.001. Knockout results are in Figure S2 (supplement). Pilot sample was 16 vs 16.
- Turns: t(116.364) = −0.564, p = 0.574.
- MK-801 (0.75 mg/L, 2 h) abolished alternation and produced repetitive patterns.
- Hyperactivity: none found in either mutant, but measured by zone entries, not total distance.

### Transcript and NMD
- Transcript NM_000827.3 for all individuals. Methods say GRCh37/hg19; Table 1 gives GRCh38 coordinates. The individual 4 entry in Table 2 has a typo ("N GenBank: M_000827.3").
- The verbatim text makes no NMD claim.
- R377X is the penultimate residue of exon 8. The authors targeted upstream of it "to avoid altered splicing outcomes" in the crispant.

### Treatment
- The discussion says uncertainties about GRIA1 "have limited diagnosis and potential AMPAR-targeted drug treatment options."
- No specific drug, including perampanel, is named. No patient treatment is described beyond melatonin in Table 2 and anti-seizure therapy for individual 1 (drug not named).

### Mouse knockout comparison
- Gria1−/− mice have normal development and life expectancy.
- Reported inconsistencies include hyperactivity, impaired spatial working memory, prepulse-inhibition deficits and sleep EEG changes resembling schizophrenia.
- The tadpole working-memory deficit "agree[s] with" the knockout mouse. Unlike the mouse, there was "no evidence to support hyperactivity" in tadpoles, with the caveat above.

### Discrepancies in the source
1. Table 1 assigns p.Gly745Asp to individual 5 and p.Ile627Thr to individual 6, and its footnote agrees. Table 2 and the Results text (individuals 5 and 6 "respectively") assign the reverse. I used Table 2.
2. Sex: the text says "an equal number of males and females", but Table 2 gives 4 F and 2 M.
3. Movement disorder: the text says none, but Table 2 lists tip-toe walking and dystonia/catatonia.
4. Sleep and ASD: the text says individuals 1, 3 and 4 needed melatonin and individuals 3, 4 and 6 had ASD. Table 2 gives melatonin for 1 and 3 only, ASD for 3 and 6, and ADHD for 4.
5. Individual 7: Methods say no genetic data were available, but Table 1 and Table 2 give p.Arg345Gln.
6. The R345Q label is "R354Q" in Table 3 and "Arg345Gln" in the text.
7. The walking range is 12–17 months in the text but 12–18 in Table 2.

# Intellectual Developmental Disorder, Autosomal Dominant 67 (MRD67): Disease Characteristics Report

**Scope.** This report covers MONDO:0030964 (intellectual developmental disorder, autosomal dominant 67), OMIM 619927. The disease is caused by heterozygous variants in **GRIA1**, HGNC:4571 (GRIA1), which encodes the GluA1 subunit of AMPA-type glutamate receptors. Homozygous GRIA1 loss is a separate entity, MONDO:0030968 (intellectual developmental disorder, autosomal recessive 76), OMIM 619931. It is used here only for comparison.

**Limits of retrieval**
- OMIM entries and PubMed pages blocked access. The full texts of Tvergaard 2024, XiangWei 2023, Geisheker 2017, Chen 2026 (*Neuron*) and Xu 2026 could not be opened. For these I used abstracts, the preprint, or secondary pages, as marked.
- Items marked † come from an automated summary of a partly read full text, or from a search summary. Check them against the paper before curation.
- Quotes were captured through a page-fetching tool. Re-verify them character by character before using them as evidence snippets.

**Key points**
- About 31 patients with 15 variants had been reported by 2025. One recurrent de novo variant, p.Ala636Thr, accounts for 17 of them ([PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)).
- Both gain-of-function (GoF) and loss-of-function (LoF) missense variants occur ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)). Drug choice therefore depends on testing the variant's function.
- Human treatment evidence is limited to single cases. An allele-specific antisense oligonucleotide (ASO) works in mice only ([PMID 43014310](https://pubmed.ncbi.nlm.nih.gov/43014310/)).

---

## 1. Disease Information

**Overview.** MRD67 is a rare monogenic neurodevelopmental disorder. Its main features are developmental delay, mild to severe intellectual disability, speech impairment and behavioural or psychiatric comorbidity, with epilepsy in a minority ([PMID 38890806](https://pubmed.ncbi.nlm.nih.gov/38890806/), 2024; [PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML), 2025).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0030964 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030964) |
| OMIM | 619927 (gene: 138248) | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/GRIA1) |
| Disease Ontology | DOID:0061040 | OLS |
| UMLS / MedGen | C5677006 / 1805690 | OLS |
| Orphanet | No MRD67-specific code found | [OLS ORDO search](https://www.ebi.ac.uk/ols4/api/search?q=619927&ontology=ordo&rows=5) |
| ICD-10/11, MeSH | None in the Mondo cross-references; not searched further | OLS |

- **Synonyms:** MRD67; "mental retardation, autosomal dominant 67", which Mondo flags as historic and discouraged ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030964)). Simons Searchlight uses "GRIA1-related syndrome" ([gene guide](https://www.simonssearchlight.org/gene-guide/gria1/), 2024).
- **Data type:** The evidence is aggregated from published case reports and small cohorts, not from electronic health records.

## 2. Etiology

- **Cause:** Germline heterozygous GRIA1 variants. Of 31 reviewed probands, 30 had de novo variants and one was inherited ([PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)).
- **Strength of the gene–disease link:** ClinGen rates the autosomal dominant relationship **Moderate** and the autosomal recessive one **Limited**. Both were curated on 8 February 2024 under "complex neurodevelopmental disorder" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:4571)).
- **Risk factors:** The causal variant is the only established one. I found no evidence for modifier genes, environmental risks, protective factors or gene–environment interactions.

## 3. Phenotypes

### Cohort-level frequencies

| Feature | HPO term | Frequency | Source |
|---|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability) | All reviewed patients, mild to severe | [41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML) |
| Autism | HP:0000717 (Autism) | 16/31 (51.6%) | 41018689 |
| Epilepsy | HP:0001250 (Seizure) | 8/31 (25.8%), all variants; 3/8 (38%) for p.Ala636Thr | 41018689; [CureGRIN summary of 38890806](https://curegrin.org/lessons-learned-gria1/) |
| Early developmental concerns | HP:0001263 (Global developmental delay) | 8/8 before age 2 (p.Ala636Thr) | CureGRIN summary |
| Normal brain MRI | – | 6/6 with data | [35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/) |

These denominators need care:
- The 31-patient review includes the homozygous p.Arg377Ter patient, who belongs to MRT76, and p.Arg345Gln, which behaves normally in functional tests.
- It also includes several autism-cohort variants that were never functionally tested. This probably inflates the autism figure.
- The table rows suggest that the "8 with epilepsy" includes the newly reported girl, although the denominator of 31 appears to exclude her.

### Heterozygous individuals only (Ismail 2022)

These are my recounts from the paper's Table 2, leaving out the homozygote ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)).

| Feature | HPO term | Count |
|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability) | 6/6 |
| – severe | HP:0010864 (Severe intellectual disability) | 2 of 4 graded (other 2 moderate) |
| Absent speech | HP:0001344 (Absent speech) | 2/4 with data |
| Autism | HP:0000717 (Autism) | 2/6 |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | 2/6 |
| Sleep disturbance | HP:0002360 (Sleep disturbance) | 2/4 with data |
| Seizures | HP:0001250 (Seizure) | 0/5 with data |
| Hypothyroidism | HP:0000821 (Hypothyroidism) | 1 individual |
| Telecanthus | HP:0000506 (Telecanthus) | 1 individual |
| Astigmatism | HP:0000483 (Astigmatism) | 1 individual |

Other single findings were dystonia and catatonia, polycystic ovary syndrome, and bicuspid aortic valve. Whether GRIA1 causes these is unknown. No consistent facial pattern emerges.

### Other annotated features
Monarch/OMIM also lists the following, all without frequencies ([Monarch](https://api.monarchinitiative.org/v3/api/association?subject=MONDO:0030964&category=biolink:DiseaseToPhenotypicFeatureAssociation&limit=100)):
- **Motor and speech:** HP:0001270 (Motor delay), HP:0002194 (Delayed gross motor development), HP:0010862 (Delayed fine motor development), HP:0000750 (Delayed speech and language development), HP:0001260 (Dysarthria), HP:0100034 (Motor tics)
- **Behaviour:** HP:0000729 (Autistic behavior), HP:0000752 (Hyperactivity), HP:0000722 (Compulsive behaviors), HP:0007302 (Bipolar affective disorder)
- **Other:** HP:0002020 (Gastroesophageal reflux), HP:0002205 (Recurrent respiratory infections), HP:0011327 (Posterior plagiocephaly), HP:0012471 (Thick vermilion border)

HP:0001252 (Hypotonia) is a recurrent feature of the p.Ala636Thr cohort ([PMID 38890806](https://pubmed.ncbi.nlm.nih.gov/38890806/)).

### Seizure and EEG phenotype
The best-described case is a girl with p.Leu844Val ([PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)):
- HP:0007359 (Focal-onset seizure) from age 5
- HP:0007334 (Bilateral tonic-clonic seizure with focal onset) at 5.6 years
- HP:0007270 (Atypical absence seizure) later
- Frontally predominant spike-polyspike-wave discharges on EEG, provoked by hyperventilation
- She also had HP:0001319 (Neonatal hypotonia), left clubfoot, corresponding to HP:0001762 (Talipes equinovarus), and HP:0001256 (Mild intellectual disability)

### Impact on daily life
In the p.Ala636Thr cohort, all eight walked, but many needed support over longer distances. Few could manage buttons or zips ([CureGRIN](https://curegrin.org/lessons-learned-gria1/)). The paper also reports difficulties with autonomy, living and work situations ([PMID 38890806](https://pubmed.ncbi.nlm.nih.gov/38890806/)). I found no EQ-5D or SF-36 data.

## 4. Genetic/Molecular Information

**Gene.** GRIA1 lies at 5q33.2: Entrez 2890, Ensembl ENSG00000155511, UniProt P42261, MANE transcript NM_000827.4 ([HGNC](https://rest.genenames.org/fetch/symbol/GRIA1)).

**Constraint.** gnomAD v4 gives pLI 0.99998, LoF observed/expected 0.313 (upper bound 0.422) and missense Z 4.71 ([gnomAD API](https://gnomad.broadinstitute.org/api/?query=%7Bgene(gene_symbol%3A%22GRIA1%22%2Creference_genome%3AGRCh38)%7Bgnomad_constraint%7Bpli%20oe_lof%20oe_lof_upper%20mis_z%7D%7D%7D)). The gene is strongly intolerant of both variant classes.

### Key variants
Functional and gnomAD v2.1.1 data are from [PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/). ClinVar data are from [E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=5048896,1693467,585059,39966).

| Variant | gnomAD | Functional effect | Classification |
|---|---|---|---|
| c.1906G>A, p.Ala636Thr | 0 | **GoF** | ClinVar Pathogenic/Likely pathogenic; multiple submitters, no conflicts (VCV000039966) |
| c.1880T>C, p.Ile627Thr | 0 | **LoF** | UniProt: MRD67, decreased activity |
| c.2234G>A, p.Gly745Asp | 0 | **LoF**, dominant effect in heteromers | ClinVar Pathogenic/Likely pathogenic; no assertion criteria (VCV000585059) |
| c.1034G>A, p.Arg345Gln | 1.24 × 10⁻⁵ | No significant change | [UniProt](https://rest.uniprot.org/uniprotkb/P42261.json): uncertain significance |
| c.2530T>G, p.Leu844Val | Absent | **Not tested**; GoF presumed from drug response | Likely pathogenic per authors ([41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)) |
| c.1129C>T, p.Arg377Ter (homozygous) | 0 | Null | MRT76, not MRD67 |

- **p.Arg345Gln should not be curated as an established cause of MRD67.** Its currents were normal, prediction tools call it benign or tolerated, and its inheritance is unknown.
- The Ismail paper is inconsistent about who carries p.Ile627Thr and p.Gly745Asp. Table 2 and the Results text assign individual 5 (male) p.Ile627Thr and individual 6 (female) p.Gly745Asp. The variant rows of Table 1 reverse this.
- XiangWei et al. tested 52 missense variants across GRIA1–4 and found "changes in agonist EC50, response time course, desensitization, and/or receptor surface expression" ([PMID 37921875](https://pubmed.ncbi.nlm.nih.gov/37921875/), 2023). I could not retrieve the GRIA1-specific results.

**Origin.** Germline. One variant was de novo at a recurrent hotspot in a large screen: targeted sequencing of 20 recurrent sites in 17,688 patients identified further carriers of recurrent mutations. GRIA1 p.A636T was one such site, and five carriers had learning disabilities and autism ([PMID 28628100](https://pubmed.ncbi.nlm.nih.gov/28628100/), 2017).

**Not found:** modifier genes, disease-specific epigenetic changes, or recurrent chromosomal abnormalities.

## 5. Environmental Information

I found no evidence for environmental, lifestyle or infectious contributions. For a de novo monogenic disorder, this section is effectively not applicable.

## 6. Mechanism / Pathophysiology

### Causal chain

1. A heterozygous GRIA1 missense variant **leads to** an altered GluA1 subunit in GO:0032281 (AMPA glutamate receptor complex). *Demonstrated.*
2. The altered subunit **results in** abnormal channel gating, which branches by variant.

**Branch A: gain of function (p.Ala636Thr)**

3. The variant **causes** larger currents, higher glutamate sensitivity and near-loss of desensitization. *Demonstrated in vitro.*
4. This **leads to** failure of the normal developmental switch from calcium-permeable to calcium-impermeable AMPA receptors. *Demonstrated in mice.*
5. Persistent calcium entry **results in** excitotoxic stress. *Supported in mice and cultured neurons.*
6. Excitotoxicity **leads to** progressive dendritic atrophy and neuronal loss, mainly in the hippocampus. *Demonstrated in mice.*
7. Hippocampal damage **results in** learning, memory and social deficits. *Demonstrated in mice; inferred in humans.*
8. Network hyperexcitability **leads to** seizures in some patients. *Inferred.*

**Branch B: loss of function (p.Ile627Thr, p.Gly745Asp)**

3. The variant **causes** reduced AMPA receptor current despite near-normal surface expression. *Demonstrated in vitro.*
4. This **leads to** weaker excitatory transmission and plasticity. *Inferred from Gria1 knockout mice.*
5. Weaker plasticity **results in** impaired cognition and speech. *Inferred.*

### Evidence for channel dysfunction
All values are from oocyte recordings ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)).

| Receptor | Current, homomer (nA) | Glutamate EC50 (µM) | Fold desensitization | Current with GluA2 (nA) |
|---|---|---|---|---|
| Wild type | 104 | 23 | 62 | 511 |
| p.Ala636Thr | 993 | 0.9 | 1.9 | 2,064 |
| p.Ile627Thr | 1 | 28 (with CTZ) | 52 | 40 |
| p.Gly745Asp | 0 | not determined | not determined | 83 |

- "three of the four missense variants profoundly perturb receptor function" (PMID 35675825).
- The auxiliary subunit γ-2 largely rescued p.Ile627Thr heteromers (825 vs 1,474 nA for wild type). It did not rescue p.Gly745Asp (219 nA). Effects may therefore differ between cell types with different auxiliary subunits; this is my inference.

### Evidence from the A636T knock-in mouse
- Synapses "fail to transition from calcium-permeable to calcium-impermeable AMPARs during development" ([PMID 43014310](https://pubmed.ncbi.nlm.nih.gov/43014310/), *Neuron*, November 2026).
- The preprint of that study ([PMC12776281](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776281), December 2025) reports:
  - a calcium-permeable receptor blocker (NASPM) cut evoked currents by about 56% in mutant neurons, with minimal effect in wild type
  - CA1 dendritic length fell by about 20% at P14, 23% at P21 and 33% at 2 months
  - hippocampal volume fell by about 21% at P21 and 45% at 2 months, with cortex spared
  - hippocampal GluA1 protein fell by 45–50%
  - cell death, astrocyte reactivity and microglial changes in CA1 and CA3†
- An independent study of the same mutation found age-dependent proteomic and RNA-seq remodelling. Oxidative stress markers rose in juveniles and adults, and mitochondrial shape changed only in adults ([PMID 42896893](https://pubmed.ncbi.nlm.nih.gov/42896893/), *J Neurosci*, November 2026).

**An unresolved conflict.** Chen et al. report enhanced excitatory currents in juvenile mutants. Xu et al. report "reduced basal excitatory transmission", persistent silent synapses and exaggerated potentiation. Differences in age, assay or loss of synapses might explain this, but I found no direct reconciliation. Curators should record both.

### Suggested ontology terms
- **GO process/function:** GO:0004971 (AMPA glutamate receptor activity); GO:0035249 (synaptic transmission, glutamatergic); GO:0060291 (long-term synaptic potentiation); GO:2000311 (regulation of AMPA receptor activity); GO:0070588 (calcium ion transmembrane transport); GO:0048813 (dendrite morphogenesis); GO:0001774 (microglial cell activation); GO:0007611 (learning or memory)
- **Cell types:** CL:1001571 (hippocampal pyramidal neuron); CL:0000679 (glutamatergic neuron); CL:0000129 (microglial cell)
- **Chemical:** CHEBI:29108 (calcium(2+))

GABAergic cells may also matter. In mice lacking the GluA1 tail, AMPA currents onto dentate gyrus interneurons fell ([PMID 41275019](https://pubmed.ncbi.nlm.nih.gov/41275019/)); the relevant term is CL:0011005 (GABAergic interneuron). That is not a patient variant.

**Not found:** patient-derived transcriptomic, proteomic, metabolomic, single-cell or spatial data, or a primary immune or metabolic defect.

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0000955 (brain). The nervous system is the primary system affected.
- **Region (mouse evidence):** UBERON:0002421 (hippocampal formation), especially UBERON:0003881 (CA1 field of hippocampus). UBERON:0000956 (cerebral cortex) was spared ([PMC12776281](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776281)).
- **Human imaging differs from mouse.** MRI was normal in all six individuals with data ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)). I found no quantitative hippocampal volume study in patients, so subtle loss has not been excluded.
- **Subcellular:** GO:0098839 (postsynaptic density membrane) and GO:0043197 (dendritic spine) are suggested. UniProt places GluA1 at the cell and postsynaptic membranes, endosomes and ER, in the somatodendritic compartment ([UniProt](https://rest.uniprot.org/uniprotkb/P42261.json)).
- **Lateralization:** None reported as characteristic.

## 8. Temporal Development

- **Onset:** Early childhood. All eight p.Ala636Thr individuals had concerns before age 2, with first words at about 28 months ([CureGRIN](https://curegrin.org/lessons-learned-gria1/)). Walking was achieved at 12–18 months in Ismail's cohort ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)).
- **Seizure onset:** Mean of 6 years in the p.Ala636Thr cohort (CureGRIN).
- **Course:** Chronic and lifelong. No regression was observed in that cohort (CureGRIN). Progressive hippocampal loss in mice raises the question of slow progression in humans, which is untested.
- **Critical period:** Neonatal ASO dosing prevented pathology in mice ([PMID 43014310](https://pubmed.ncbi.nlm.nih.gov/43014310/)). This suggests an early window. I found no evidence on later dosing.

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance), mostly de novo.
- **Prevalence and incidence:** No estimate found. Only 31 patients had been reviewed by 2025.
- **Penetrance:** No formal estimate. The predominance of de novo variants fits high penetrance but does not prove it.
- **Expressivity:** Variable, even for one variant. p.Ala636Thr ranges from mild to severe disability, with or without epilepsy ([PMID 38890806](https://pubmed.ncbi.nlm.nih.gov/38890806/)).
- **Recurrence risk:** About 1% if neither parent carries the variant, reflecting possible germline mosaicism, and 50% if a parent does ([Simons Searchlight](https://www.simonssearchlight.org/gene-guide/gria1/)). The mosaicism explanation is my interpretation.
- **Sex ratio:** No reliable skew. The heterozygous cases in Ismail were 3 female, 2 male and 1 unreported. Tvergaard's cohort was 2 female and 6 male, aged 3 to 34†.
- **Anticipation, founder effects and ethnic enrichment:** None reported. Consanguinity is relevant to MRT76, not MRD67.

## 10. Diagnostics

- **First-line test:** Exome or genome sequencing. ACMG states, "We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID" ([PMID 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/), 2021). NCIT:C101295 (Whole Exome Sequencing).
- **Gene panels:** Check that GRIA1 is included. The 2022 authors noted it was missing from most panels ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)).
- **Microarray, karyotype, FMR1:** These do not detect the missense variants that cause MRD67. SNP array and FMR1 testing were normal in one p.Ala636Thr patient, and array CGH in another (PMID 35675825).
- **Trio testing:** Useful, because de novo status is strong evidence (my recommendation).
- **Functional testing:** Electrophysiology separates GoF from LoF. It is a research assay, but it matters for treatment choice.
- **EEG:** Appropriate when seizures are suspected. **MRI:** Usually normal.
- **Biomarkers and diagnostic criteria:** No fluid biomarker, omics test or formal clinical criteria were found. Diagnosis is molecular.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| MRT76 (biallelic GRIA1) | Consanguinity, severe disability, absent speech, drug-resistant focal epilepsy ([35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)) |
| GRIA3 disorder | X-linked. GoF: seizures at a median of 1 month and hypertonia. LoF: median 16 months, hypotonia ([38038360](https://pubmed.ncbi.nlm.nih.gov/38038360/)) |
| GRIA2 disorder | One GoF infant had epilepsy, developmental delay and failure to thrive ([36161652](https://pubmed.ncbi.nlm.nih.gov/36161652/)) |

**Screening:** No newborn or carrier screening programme was found. Test parents once a variant is identified.

## 11. Outcome/Prognosis

- **Survival:** No human survival, life-expectancy or mortality data found. The oldest reported individuals are 26 ([PMID 35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)) and 34†.
- **Function:** All children in the p.Ala636Thr cohort attended educational programmes with varying support. The one adult described on the CureGRIN page was fully institutionalized ([CureGRIN](https://curegrin.org/lessons-learned-gria1/)). One person is too few to predict adult outcome.
- **Epilepsy:** Two of three affected individuals in that cohort became seizure-free on medication (CureGRIN).
- **Prognostic factors:** None validated. The idea that GoF variants cause seizures and LoF variants cause disability without epilepsy is not supported by current data, according to the 2025 review ([PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)).

## 12. Treatment

No approved disease-specific therapy exists: "At this point, there are no medicines designed to treat the syndrome" ([Simons Searchlight](https://www.simonssearchlight.org/gene-guide/gria1/), 2024).

### Pharmacotherapy
**Perampanel**, CHEBI:71013 (perampanel), NCIT:C75029 (Perampanel), is an AMPA receptor negative allosteric modulator.

- **Human evidence (one detailed case).** An 8-year-old girl with p.Leu844Val received 4 mg daily ([PMID 41018689](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462425/fullTextXML)):
  - Seizure control and EEG improvement were reported.
  - Full-scale IQ was 64 at 6.9 years (WPPSI-III) and 69 at 8.3 years (WISC-IV).
  - No adverse effects were reported.
- **Why caution is needed:** This was uncontrolled. The two IQ scores come from different tests, and a five-point change is small. The variant's function was never measured. The abstract says "seizure control" while the discussion describes a reduction.
- The same review notes one earlier GRIA1 GoF patient treated with perampanel. A search summary describes that patient as improved and as carrying p.Ala636Thr†.
- **Supporting evidence from GRIA2:** Perampanel fully blocked a GoF mutant receptor in vitro, and the infant's seizures fell markedly ([PMID 36161652](https://pubmed.ncbi.nlm.nih.gov/36161652/)).
- **Contrary mouse evidence:** In A636T mice it reduced cell death only partly, did not restore CA1 thickness, and caused severe motor side effects at the effective dose†.
- **LoF variants:** An AMPA receptor inhibitor could in principle worsen the deficit. This is my mechanistic inference, and I found no clinical data.

**Other antiseizure drugs,** NCIT:C264 (Anticonvulsant Agent). In the p.Leu844Val case, CHEBI:3387 (carbamazepine) was stopped because the EEG worsened. CHEBI:6367 (lamotrigine) gave more than a year of seizure freedom before relapse (PMID 41018689).

### Experimental: antisense oligonucleotide
NCIT:C1291 (Antisense Oligonucleotides). "A single neonatal ASO dose prevents hippocampal pathology and rescues behavioral deficits" in A636T mice ([PMID 43014310](https://pubmed.ncbi.nlm.nih.gov/43014310/)). Coverage of the study describes synaptic function as only partly restored, and the senior author calls it "proof of principle" ([Medical Xpress](https://medicalxpress.com/news/2026-11-precision-rna-therapy-brain-receptor.html), 13 November 2026). One early ASO version was toxic, with survival below 50%, until it was chemically modified†.

**Clinical trials:** ClinicalTrials.gov returned no studies for "GRIA1" or "GRIA related disorder" ([query](https://clinicaltrials.gov/api/v2/studies?query.term=GRIA1&pageSize=20)).

### Supportive care
Simons Searchlight advises starting physical, occupational, speech or behavioural therapy as early as possible, and neurology referral for seizures ([gene guide](https://www.simonssearchlight.org/gene-guide/gria1/)). Suggested terms:
- NCIT:C159273 (Speech Language Therapy)
- NCIT:C15302 (Physical Therapy)
- NCIT:C121351 (Occupational Therapy)
- NCIT:C15184 (Behavioral Intervention)

Melatonin was used for sleep in one heterozygous individual, per Table 2 of PMID 35675825.

**Suggested approach (my synthesis, not a guideline):** confirm the variant, establish GoF or LoF where possible, begin therapies early, and consider perampanel only for epilepsy with a demonstrated or strongly suspected GoF variant. Surgery, cell therapy and immunotherapy have no evidence here.

## 13. Prevention

- **Primary:** De novo variants cannot be prevented. If a parent carries the variant or is mosaic, prenatal or preimplantation testing are options in principle. I found no GRIA1-specific guidance.
- **Secondary:** Early sequencing in children with developmental delay allows earlier therapy.
- **Tertiary:** Seizure management and monitoring of sleep, behaviour and mental health.
- **Counselling:** NCIT:C15240 (Genetic Counseling), using the recurrence risks in Section 9.
- **Immunization, environmental and public health measures:** Not applicable to disease prevention.

## 14. Other Species / Natural Disease

- **Orthologues:** Mouse MGI:95808 and rat RGD:621531 ([HGNC](https://rest.genenames.org/fetch/symbol/GRIA1)). NCBI Gene IDs for these were not retrieved.
- **Natural disease:** I did not find a naturally occurring veterinary equivalent, but OMIA was not searched directly.
- **Conservation:** The equivalent substitution in mouse *Grid2* causes the Lurcher ataxia phenotype ([PMID 28628100](https://pubmed.ncbi.nlm.nih.gov/28628100/)). This indicates that the position is functionally critical across glutamate receptors.
- **Transmission:** Not applicable, because the disease is genetic.

## 15. Model Organisms

| Model | Findings | Fit to MRD67 |
|---|---|---|
| **Gria1 A636T knock-in mouse**, NCBITaxon:10090 (Mus musculus) ([43014310](https://pubmed.ncbi.nlm.nih.gov/43014310/); [PMC12776281](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776281); [42896893](https://pubmed.ncbi.nlm.nih.gov/42896893/)) | Social, learning and working-memory deficits; hippocampal degeneration. Homozygotes die. | **Best available.** Same variant and heterozygous state. Marked hippocampal loss has not been shown in patients. Seizures were not found in the text I could read. |
| **Gria1 knockout mouse** ([10364547](https://pubmed.ncbi.nlm.nih.gov/10364547/); [15723058](https://pubmed.ncbi.nlm.nih.gov/15723058/); [35722188](https://pubmed.ncbi.nlm.nih.gov/35722188/)) | "associative long-term potentiation (LTP) was absent in CA3 to CA1 synapses"; spatial learning intact; working memory impaired and rescued by forebrain re-expression; hyperlocomotion in adolescence | Closer to MRT76. Useful for LoF biology, but does not model heterozygous missense variants. |
| **gria1 CRISPR F0 tadpoles**, NCBITaxon:8364 (Xenopus tropicalis) ([35675825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9300760/)) | Transient motor differences in 27/30 knockouts and 23/30 exon 8 crispants; seizure-like bouts in 5/50; impaired working memory (F(2,176)=10.3, p<0.001) | Models LoF/MRT76. Animals are mosaic. |
| **Oocytes and HEK293 cells** (35675825) | Channel function and protein expression | Good for classifying variants; no circuit information. |

**Gaps:** I found no knock-in model of the LoF missense variants and no published patient-derived stem-cell model. The ASO team lists human stem-cell work as a next step ([Medical Xpress](https://medicalxpress.com/news/2026-11-precision-rna-therapy-brain-receptor.html)).

---

## Curation Notes

1. **Keep MRD67 and MRT76 separate.** Drug-resistant epilepsy, precocious puberty and self-injury in Ismail's cohort belong to the homozygous p.Arg377Ter patient.
2. **Record both mechanisms.** GoF has the strongest support, through p.Ala636Thr. LoF rests on two variants, each reported in one patient.
3. **Treat frequencies as provisional.** Cohorts are small, overlap between publications and are dominated by one variant.
4. **Mark human hippocampal degeneration as unproven.** It is a mouse finding, and reported patient MRIs are normal.
5. **Priority full texts to check:** Tvergaard 2024 for individual phenotypes and adult outcomes, and XiangWei 2023 for GRIA1 variant function.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 11 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:34211152` (3 mentions) - Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual disability: an evidence-based clinical guideline of the American College of Medical Genetics and Genomics (ACMG).
  - shared terms: patient

Weighed against this report's own most characteristic terms: `variant`, `found`, `gria1`, `ala636thr`, `individual`, `seizure`, `patient`, `normal`, `disorder`, `missense`, `function`, `epilepsy`, `lof`, `receptor`, `novo`, `cohort`, `hippocampal`, `severe`, `speech`, `heterozygous`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 73 |
| Resolved | 69 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 68 |
| Terms named correctly | 67 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030964` (7 mentions) - the report calls it "intellectual developmental disorder, autosomal dominant 67", "Mondo"; MONDO calls it **intellectual developmental disorder, autosomal dominant 67**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0030964` - called "intellectual developmental disorder, autosomal dominant 67", "Mondo"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061040` (1 mention), reported as "Disease Ontology"
- `MGI:95808` (1 mention)
- `RGD:621531` (1 mention)