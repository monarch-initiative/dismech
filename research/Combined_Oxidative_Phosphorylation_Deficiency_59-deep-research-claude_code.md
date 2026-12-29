---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-05T09:22:27.303492'
end_time: '2026-12-05T09:29:43.321726'
duration_seconds: 436.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 59
  mondo_id: MONDO:0957992
  category: Mendelian
  causal_genes: MRPL39
  omim_id: OMIM:620646
  synonyms: COXPD59; MRPL39-related mitochondrial disease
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 2.3387384499999997
  session_id: 01458ed2-5a34-48e2-aaaa-b01ebe958073
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 48
  retrieval_calls: 46
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37133451
  relevance_assessed: 12
  on_topic: 4
  off_topic: 1
  off_topic_references:
  - PMID:26425749
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0000741
    reported_labels:
    - label cut off in the verbatim text; "Apathy" comes from the summary
    - Behavioural
    ontology_label: Apathy
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 59
- **MONDO ID:** MONDO:0957992 (if available)
- **Causal gene(s):** MRPL39
- **OMIM:** OMIM:620646
- **Synonyms:** COXPD59; MRPL39-related mitochondrial disease
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 59** covering all of the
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

## Results by URL

**1. Europe PMC, ext_id:37133451: worked (HTTP 200, JSON).** Hum Mol Genet 2023;32(15):2441-2454, doi:10.1093/hmg/ddad069, PMID 37133451, PMCID PMC10360397. Title: "Multi-omics identifies large mitoribosomal subunit instability caused by pathogenic MRPL39 variants as a cause of pediatric onset mitochondrial disease." First author Amarasekera SSC; last author Compton AG. Abstract, in consecutive verbatim quotes:

- "MRPL39 encodes one of 52 proteins comprising the large subunit of the mitochondrial ribosome (mitoribosome)."
- "We used multi-omics and gene matching to identify three unrelated individuals with biallelic variants in MRPL39"
- "presenting with multisystem diseases with severity ranging from lethal, infantile-onset (Leigh syndrome spectrum)"
- "to milder with survival into adulthood."
- "Clinical exome sequencing of known disease genes failed to diagnose these patients"
- "quantitative proteomics identified a specific decrease in the abundance of large but not small mitoribosomal subunits"
- "in fibroblasts from the two patients with severe phenotype."
- "Re-analysis of exome sequencing led to the identification of candidate single heterozygous variants"
- "in mitoribosomal genes MRPL39 (both patients) and MRPL15."
- "Genome sequencing identified a shared deep intronic MRPL39 variant predicted to generate a cryptic exon,"
- "with transcriptomics and targeted studies providing further functional evidence for causation."
- "The patient with the milder disease was homozygous for a missense variant identified through trio exome sequencing."
- "Our study highlights the utility of quantitative proteomics in detecting protein signatures"
- "and in characterizing gene-disease associations in exome-unsolved patients."
- "We describe Relative Complex Abundance analysis of proteomics data, a sensitive method"
- "that can identify defects in OXPHOS disorders to a similar or greater sensitivity to the traditional enzymology."
- "Relative Complex Abundance has potential utility for functional validation or prioritization"
- "in many hundreds of inherited rare diseases where protein complex assembly is disrupted."

**2. Europe PMC, ext_id:39417332: worked.** Ball M, Bouffler SE, Barnett CB, Freckmann ML, Hunter MF, Kamien B, Kassahn KS, Lunke S, Patel CV, Pinner J, Roscioli T, Sandaradura SA, Scott HS, Tan TY, Wallis M, Compton AG, Thorburn DR, Stark Z, Christodoulou J. Genet Med 2025 Jan;27(1):101293 (epub 2024-10-15). DOI 10.1016/j.gim.2024.101293. PMID 39417332. Title: "Critically unwell infants and children with mitochondrial disorders diagnosed by ultrarapid genomic sequencing." Abstract quotes:

- "Ultrarapid genomic sequencing was performed in 454 families"
- "(genome sequencing: n = 290, exome sequencing +/- mitochondrial DNA sequencing: n = 164)."
- "In 91 individuals, MD was considered, prompting analysis using an MD virtual gene panel."
- "A diagnosis was achieved in 47% (43/91) of individuals, 40% (17/43) of whom had an MD."
- "Seven additional individuals in whom an MD was not suspected were diagnosed with an MD after broader analysis."
- "Gene-agnostic analysis led to the discovery of 2 novel disease genes,"
- "with pathogenicity validated through targeted functional studies (CRLS1 and MRPL39)."
- "Functional studies enabled diagnosis in another 4 individuals."
- "Of the 24 individuals ultimately diagnosed with an MD, 79% had a change in management,"
- "which included 53% whose care was redirected to palliation."

The abstract does not say how many MRPL39 patients this cohort contains. That needs the full text, which is not free (isOpenAccess N).

**Europe PMC MRPL39 search: worked, but only page 1 of 6.** hitCount is 286. I read the 50 hits on page 1 and did not follow the nextPageUrl. Lite results carry no abstracts, so I cannot confirm which hits mention MRPL39 in their text. Page 1 hits (PMID, first author, year, journal, title):

1. 42295138, Li H, 2026, OMICS, IBD immune microenvironment multiomics
2. 41932932, Boschann F, 2026, NPJ Genom Med, biallelic MRPL42 variant (different gene)
3. 26425749, Rahman S, 1993 (Europe PMC pubYear), GeneReviews, "Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview"
4. 42653344, D'Angiolini S, 2026, Int J Mol Sci, multiple sclerosis PBMC
5. 37133451, Amarasekera SSC, 2023, Hum Mol Genet, MRPL39 (the known paper)
6. 40164634, Zhao T, 2025, NPJ Genom Med, mass spectrometry review
7. 41317176, Tayani Pour F, 2025, Cell Mol Neurobiol, Alzheimer hippocampus
8. 39354291, Bacon JM, 2024, Cancer Metastasis Rev, mitoribosomal proteins in metastasis
9. 40371222, Zhu J, 2025, Front Oncol, mitoribosomal proteins in cancer
10. 37148394, Bakhshalizadeh S, 2023, Hum Genet, MRPL50 premature ovarian insufficiency
11. 42343115, Welland MJ, 2026, Nat Med, automated reanalysis for rare disease
12. 42079835, Patel S, 2026, Front Neurol, tics/Tourette transcriptomics
13. 38577417, Fan Q, 2024, 3 Biotech, lncRNA MRPL39 in lung cancer
14. 42711551, Van Hove JLK, 2026, EMBO Mol Med, fibroblast functional testing for mitochondrial disease
15. 40751083, Kremitzki C, 2025, Npj Imaging, mitochondrial gene perturbation imaging
16. 43089069, Chang CC, 2026, Antioxidants, AMD retinal models
17. 39408732, Chen W, 2024, Int J Mol Sci, sinoatrial node transcripts
18. 42791743, Li J, 2026, Animals, goat mammary cells
19. 37859837, Mori A, 2023, R Soc Open Sci, fission yeast mitochondrial proteins
20. 42908274, Druseikis M, 2026, G3, yeast RTG/TOR
21. 42501327, Raza MA, 2026, STAR Protoc, Down syndrome models
22. 39417332, Ball M, 2025, Genet Med (see above)
23. 41961897, Beckett L, 2026, PLoS One, high-fat diet mice
24. 41342252, Sato T, 2025, Biol Open, Down syndrome placenta
25. 40234289, Ayeldeen G, 2025, Mol Neurobiol, multiple sclerosis genetics
26. 36186470, Li J, 2022, Front Genet, diabetic retinopathy miRNA
27. 33238645, Huang G, 2020, Int J Mol Sci, mitoribosomal proteins review
28. 39323309, Ge H, 2024, Mol Pain, neuropathic pain
29. 39396039, Liu L, 2024, J Hematol Oncol, mitochondrial translation in hematopoiesis
30. 42158861, Chen H, 2026, Front Immunol, nasopharyngeal carcinoma
31. 39849058, Ehn E, 2025, Sci Rep, chromosome 21 APP triplication
32. 41981464, Wang FC, 2026, BMC Genomics, E4F1 in mice
33. 40527793, Yang Q, 2025, Medicine, adenomyosis Mendelian randomization
34. 40868270, Klein AK, 2025, Biomedicines, high-fat diet embryos
35. 40806433, D'Angiolini S, 2025, Int J Mol Sci, Alzheimer transcriptomics
36. 33151299, Hock DH, 2020, Biochem J, "Blackout in the powerhouse: clinical phenotypes associated with defects in the assembly of OXPHOS complexes and the mitoribosome." Possibly lists MRPL39 cases; not verified.
37. 41982212, Piacentini K, 2026, Exp Biol Med, genetics of epilepsy
38. 41680608, Yu X, 2026, Int J Emerg Med, phosphine poisoning case
39. 41911287, Neupane S, 2026, FEBS Open Bio, alpha-synuclein screens
40. 36899781, Min Q, 2023, Animals, yak reference genes
41. 39478651, Zhu T, 2025, World J Mens Health, FIS1 erectile dysfunction
42. 40464660, Liu Y, 2025, Aging, primate cardiac metabolism
43. 43066112, Viola V, 2026, iScience, Eml1 radial glia
44. 36465357, Bin T, 2022, Front Oncol, AML risk model
45. 37237858, Kisty EA, 2023, Antioxidants, redox cysteines in mitochondria
46. 39019985, Kusza S, 2024, Sci Rep, sheep genomics
47. 41249943, Jiménez-Montenegro L, 2025, BMC Genomics, beta-casein splicing
48. PPR1246051, Forny P, 2026, preprint (medRxiv), mitochondrial proteome homeostasis
49. 41146342, Kara B, 2025, Acta Neuropathol Commun, tau oligomer neurons
50. 39605035, Alldred MJ, 2024, Acta Neuropathol Commun, Down syndrome cortex

Apart from 37133451 and 39417332, the only clinical MRPL39 variant paper on page 1 is none. Hit 13 (lncRNA MRPL39 in lung cancer) is a gene expression study, not a patient report. Hits 36, 14 and 2 are candidates for more patients but are unverified. Hits 2 and 10 concern other genes.

**3. Monarch association API: worked, but partly from a model summary.** The response reports total 27 associations for MONDO:0957992 (combined oxidative phosphorylation deficiency 59; OMIM:620646). I read 12 records verbatim and 15 from a model-extracted summary of the middle of the response. The count matches: 7 + 15 + 5 = 27. Every frequency_qualifier and onset_qualifier I could read verbatim is null. Every association cites PMID:37133451. The summary's labels for the middle records are unverified.

Verbatim (HP ID, label):
- HP:0001508 Failure to thrive
- HP:0011968 Feeding difficulties
- HP:0002151 Increased circulating lactate concentration
- HP:0012734 Ketotic hypoglycemia
- HP:0001635 Congestive heart failure
- HP:0008347 Decreased activity of mitochondrial complex IV
- HP:0000741 (label cut off in the verbatim text; "Apathy" comes from the summary)
- HP:0001081 Cholelithiasis
- HP:0011923 Decreased activity of mitochondrial complex I
- HP:0000546 Retinal degeneration
- HP:0002104 Apnea
- HP:0003215 Elevated urinary dicarboxylic acid level

From summary (unverified labels): HP:0000486 Strabismus; HP:0001252 Hypotonia; HP:0007305 CNS demyelination; HP:0003348 Hyperalaninemia; HP:0002013 Vomiting; HP:0002376 Developmental regression; HP:0002928 Decreased activity of the pyruvate dehydrogenase complex; HP:0001639 Hypertrophic cardiomyopathy; HP:0007018 Attention deficit hyperactivity disorder; HP:0012707 Elevated brain lactate level by MRS; HP:0002181 Cerebral edema; HP:0012666 Severely reduced left ventricular ejection fraction; HP:0012751 Abnormal basal ganglia MRI signal intensity; HP:0002076 Migraine; HP:0001263 Global developmental delay.

The has_count and has_total fields are evidence counts, not frequencies. I have not treated them as frequencies.

**4. IMPC Solr queries: worked, both returned zero documents.** The statistical-result query for Mrpl39 with parameter_name *iability* gave numFound 0. The genotype-phenotype query for mp_term_name *lethal* gave numFound 0. Zero hits do not establish viability or lethality.

**4b. mousephenotype.org gene page: worked (HTTP 200).** Mrpl39, MGI:1351620, synonyms MRP-L5 and Rpml5. It reports "17 / 24 physiological systems tested", "2 Significantly impacted by the knock-out: Homeostasis/metabolism Cardiovascular system", and "8 Significant phenotypes". The phenotype table in the fetched text is empty ("Significant Phenotypes (0)"), and the page shows "Viability data" only as a heading with no category. **Conclusion: homozygous Mrpl39 knockout viability or lethality is not determined from these sources.** The page's "8 Significant phenotypes" also conflicts with the zero-hit Solr result, which suggests the Solr filters did not match.

**5. Europe PMC, ext_id:24206665: worked.** De Silva D, Fontanesi F, Barrientos A. Cell Metab 2013 Nov;18(5):712-725. DOI 10.1016/j.cmet.2013.10.007. PMID 24206665. Title: "The DEAD box protein Mrh4 functions in the assembly of the mitochondrial large ribosomal subunit." Abstract quotes:
- "Here, we have identified the Saccharomyces cerevisiae mitochondrial DEAD box protein Mrh4"
- "as essential for large mitoribosome subunit biogenesis."
- "In the absence of Mrh4, the 21S rRNA is matured and forms part of a large on-pathway assembly intermediate"
- "missing proteins Mrpl16 and Mrpl39."

Yes, Mrpl39 here is the yeast (S. cerevisiae) protein. The abstract does not label Mrpl39 as yeast in those words, but the study is about S. cerevisiae Mrh4, and the Mrpl naming is the yeast mitoribosomal convention. It is not the human MRPL39. The record also shows a 2024 erratum (PMID 38171336).

**6. NCBI Bookshelf NBK320989: failed.** The page returned HTTP 200 but only a reCAPTCHA interstitial ("Checking your browser - reCAPTCHA"). I did not work around it. I could not check whether GeneReviews lists MRPL39, cannot quote from it, and cannot give its last-update date or management or valproate guidance. From the Europe PMC search metadata only: authors Rahman S, Thorburn DR, Ball M; title "Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview"; bookid NBK320989; Europe PMC firstPublicationDate 2025-05-01. That is not the last-update date. Retrying the NCBI URL would likely hit the same challenge.

## Summary for your MRPL39 question
- Beyond PMID 37133451, the one new source is PMID 39417332 (Ball 2025). It reports MRPL39 as a validated disease gene, but the abstract does not give the number of MRPL39 patients.
- Unverified possible sources from the search: PMIDs 33151299 and 42711551, and 40164634 (review).
- Page 2 onward of the MRPL39 search (hitCount 286) was not read.

# Combined Oxidative Phosphorylation Deficiency 59 (COXPD59; MRPL39-related mitochondrial disease)

**Scope and interpretation.** This report covers MONDO:0957992 / OMIM:620646, the autosomal recessive mitochondrial disease caused by biallelic variants in **MRPL39** (HGNC:14027; gene MIM 611845; 21q21.3), which encodes large mitoribosomal subunit protein mL39.

**How to read the evidence.**
- Essentially all disease-specific knowledge comes from one primary paper describing three patients (Amarasekera et al. 2023, PMID 37133451), plus database curations of it.
- The supplementary case reports of that paper (detailed lactate values, MRI, treatment) could not be retrieved, and neither could the OMIM entry, the GeneReviews chapter or PMC full text (bot-blocked).
- Ontology IDs are given only where retrieved this session. Where only a label appears, the ID still needs lookup.
- Quotes marked "abstract" are verbatim from the Europe PMC abstract record. Quotes marked "main text" are from the Oxford Academic full text.

---

## 1. Disease Information

**Overview.** COXPD59 is an ultra-rare, autosomal recessive, paediatric-onset multisystem mitochondrial disease caused by biallelic MRPL39 variants. Loss of mL39 destabilises the large mitoribosomal subunit (mt-LSU), impairing synthesis of mtDNA-encoded OXPHOS subunits and producing combined deficiency of complexes I, III, IV (± V). Severity ranges from lethal infantile Leigh syndrome spectrum to a milder disorder with hypertrophic cardiomyopathy and survival into adulthood.

- Abstract quote: "We used multi-omics and gene matching to identify three unrelated individuals with biallelic variants in MRPL39" … "presenting with multisystem diseases with severity ranging from lethal, infantile-onset (Leigh syndrome spectrum)" … "to milder with survival into adulthood." (PMID 37133451; https://academic.oup.com/hmg/article/32/15/2441/7150722)
- MedGen (OMIM-derived) states the disorder "may present as a lethal infantile form of Leigh syndrome" or as a milder disorder with hypertrophic cardiomyopathy, lactic acidosis, ADHD and adult survival (https://www.ncbi.nlm.nih.gov/medgen/1845781).
- UniProt describes it as "An autosomal recessive mitochondrial disease presenting with multisystem manifestations of variable severity." (UniProt Q9NYK5).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0957992 (parent MONDO:0000732, combined oxidative phosphorylation deficiency) |
| OMIM phenotype | 620646 |
| OMIM gene | 611845 |
| MedGen | UID 1845781; UMLS CUI C5882730 |
| GARD | 0026903 |
| UniProt disease | DI-06810 |
| Gene | HGNC:14027; NCBI Gene 54148; ENSG00000154719; UniProt Q9NYK5; MANE Select NM_017446.4 / ENST00000352957.9 |
| Orphanet | No ID found on MedGen or Monarch |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved; would be coded under generic mitochondrial/OXPHOS disorder categories (codes not retrieved) |

Sources: Monarch (https://api.monarchinitiative.org/v3/api/entity/MONDO:0957992), MedGen, HGNC (https://rest.genenames.org/fetch/symbol/MRPL39).

**Synonyms.** COXPD59; MRPL39-related mitochondrial disease. Gene aliases: mL39, L39mt, MRP-L5, RPML5, C21orf92, PRED22, PRED66 (HGNC).

**Data provenance.** Information is from individual patient case descriptions (n = 3 unrelated individuals in one paper) and their aggregation by OMIM, MedGen/HPO, Monarch, UniProt and PanelApp. No registry, EHR-cohort or natural-history dataset exists.

---

## 2. Etiology

**Causal factor.** Biallelic germline loss-of-function or hypomorphic variants in MRPL39. Conclusion from the main text: "biallelic, deleterious variants in MRPL39 cause clinically heterogenous pediatric onset mitochondrial disease via destabilization of mtLSU proteins" (PMID 37133451).

**Genetic risk factors**
- The only established risk is carrying two pathogenic MRPL39 alleles.
- Parental consanguinity was present in 1 of 3 families (P3, first-cousin parents).
- No susceptibility loci, GWAS signals or modifier genes are reported.
- P1 also carried a heterozygous MRPL15 variant (NM_014175.4:c.602C>T, p.Pro201Leu) that was not validated as causal.

**Environmental risk factors.** None established. P3 presented with repeated episodes of ketotic hypoglycaemia with vomiting requiring hospital treatment, and P1's course included sepsis, which is consistent with catabolic or infectious stress acting as a decompensation trigger. This is an inference from general mitochondrial disease, not demonstrated for MRPL39.

**Protective factors.** None known, genetic or environmental. The authors infer that residual MRPL39 function is required for viability, stating "At least one of the two splice-site variants identified in this study acts as a hypomorph" and presuming biallelic null genotypes to be embryonic lethal. Residual function is therefore the only (inferred) severity modifier.

**Gene–environment interactions.** No data retrieved from CTD or the literature.

---

## 3. Phenotypes

Frequencies are counts among the three published patients, taken from Table 1 and the main text of PMID 37133451. HP IDs are from the Monarch HPO annotations for MONDO:0957992, all of which cite PMID 37133451. Monarch gives no frequency or onset qualifiers.

| Phenotype | Type | HPO term | Patients | Onset / severity / course |
|---|---|---|---|---|
| Leigh syndrome spectrum / basal ganglia lesions | Imaging sign | Abnormal basal ganglia MRI signal intensity HP:0012751 | Leigh spectrum P1, P2; "bilateral basal ganglia involvement" P3 (3/3) | Infantile in severe form; progressive, lethal in 2 |
| Cardiac involvement | Sign | Hypertrophic cardiomyopathy HP:0001639; Congestive heart failure HP:0001635; Severely reduced left ventricular ejection fraction HP:0012666 | Congestive cardiac failure P1; left ventricular dysfunction and cardiac arrest P2; hypertrophic cardiomyopathy P3 (3/3) | Severe; contributes to death |
| Lactic acidosis / raised lactate | Laboratory | Increased circulating lactate concentration HP:0002151; Elevated brain lactate level by MRS HP:0012707 | Blood lactate raised in P1, P3; "mild lactate peak in MRI" P2 | Persistent or episodic |
| Hyperalaninaemia | Laboratory | Hyperalaninemia HP:0003348 | P2 (blood and CSF), P3 | — |
| Hypotonia | Sign | Hypotonia HP:0001252 | P1, P2; P3 per main text | From infancy. Table 1 lists "hypertonia" for P3, so the source is internally inconsistent |
| Global developmental delay / learning disability | Sign | Global developmental delay HP:0001263; Developmental regression HP:0002376 | Delay in P1, P2; learning disabilities in P3 | Severe in infantile form, mild in P3 |
| Failure to thrive / feeding difficulty | Sign | Failure to thrive HP:0001508; Feeding difficulties HP:0011968 | Failure to thrive P1, P2; feeding difficulties and reflux P2 | Infancy |
| Vomiting | Symptom | Vomiting HP:0002013 | P1, P3 | Episodic |
| Seizures | Sign | Seizure (ID not retrieved) | P1, P2 | Infancy |
| Apnoea | Sign | Apnea HP:0002104 | P1 (recurrent), P2 | Life-threatening |
| Ketotic hypoglycaemia | Laboratory | Ketotic hypoglycemia HP:0012734 | P3 (repeated episodes from 15 months) | Episodic |
| Apathy | Behavioural | HP:0000741 | P3 | Episodic with decompensation |
| ADHD | Behavioural | Attention deficit hyperactivity disorder HP:0007018 | P3 | Childhood |
| Migraine-like headache | Symptom | Migraine HP:0002076 | P3 | Episodic |
| Hepatomegaly | Sign | Hepatomegaly (ID not retrieved) | P1 | — |
| Bulbar palsy, irritability, dysautonomia | Signs | IDs not retrieved | P2 | — |
| Bradycardia, hypernatraemia with depressed CNS function, sepsis | Signs / complications | IDs not retrieved | P1 | Terminal course |
| Reduced complex I and IV activity | Laboratory | Decreased activity of mitochondrial complex I HP:0011923; Decreased activity of mitochondrial complex IV HP:0008347 | Fibroblasts P1; muscle P3 | See section 10 |

**Additional HPO-annotated features.** The HPO/OMIM annotation also lists features that I could not assign to individual patients because the supplementary case reports were inaccessible:
- Retinal degeneration HP:0000546
- Strabismus HP:0000486
- Cholelithiasis HP:0001081
- Elevated urinary dicarboxylic acid level HP:0003215
- Cerebral edema HP:0002181
- CNS demyelination HP:0007305
- Decreased activity of the pyruvate dehydrogenase complex HP:0002928

**Quality of life.** No formal QoL data (EQ-5D, SF-36, PedsQL) exist. The infantile form is life-limiting, with profound dependency and death at 7 and 11 months. The milder form carries chronic cardiac disease, learning disability, ADHD and recurrent metabolic hospitalisations, with survival to at least 19 years.

---

## 4. Genetic / Molecular Information

**Causal gene.** MRPL39 (HGNC:14027; MIM 611845; 21q21.3) encodes a 338-residue protein with a TGS domain at residues 63–129. UniProt describes it as a "Component of the mitochondrial large ribosomal subunit (mt-LSU)". Main text: "The specific role of MRPL39 in mitoribosomal function is uncertain, but it has homology to the C-terminal domain of threonyl-tRNA synthetase."

**Published pathogenic variants** (transcript NM_017446.4; PMID 37133451)

| Variant | Patient(s) | Type and consequence | Population frequency (as reported) |
|---|---|---|---|
| c.589-924G>A, p.(Gln197Argfs*9) | P1 (paternal), P2 (maternal) | Deep intronic; creates a cryptic donor and a 94-bp cryptic exon from intron 5; transcript undergoes NMD. SpliceAI donor gain 0.34 | rs1209423257; gnomAD v3.1.2 8/151,500; v2.1.1 4/31,106; no homozygotes |
| c.921+5G>A, p.(Ile257Hisfs*17) | P1 (maternal) | Splice region; exon 8 skipping; predicted to escape NMD; hypomorphic. SpliceAI donor loss 0.69 | rs375392547; 2/240,488 (v2.1.1), 2/152,186 (v3.1.2); no homozygotes |
| c.526delT, p.(Ser176Leufs*8) | P2 (paternal) | Frameshift; NMD | rs746607851; 30/282,102 (v2.1.1), 19/152,156 (v3.1.2); no homozygotes |
| c.896G>T, p.(Gly299Val) | P3 (homozygous) | Missense in a buried β-sheet; Gly299 conserved to zebrafish; Grantham 109; no splicing effect on cDNA | Absent from gnomAD and dbSNP |

- Abstract quote: "Genome sequencing identified a shared deep intronic MRPL39 variant predicted to generate a cryptic exon," … "The patient with the milder disease was homozygous for a missense variant identified through trio exome sequencing."
- RNA evidence: MRPL39 expression was "markedly reduced" in P2. In P1, "Most transcripts in P1 skipped exon 8, with only a small proportion of wild-type transcripts expressed."

**Classification.**
- ACMG classes were not stated in the article text I could read.
- A ClinVar record (RCV002051599) reportedly lists p.(Gly299Val) as likely pathogenic for primary mitochondrial disease. This comes from a search snippet; the record itself was bot-blocked.
- UniProt annotates the Gly299Val variant as "uncertain significance".
- The article deposited variants in ClinVar (e.g., VCV001676672 for c.921+5G>A, per a summary of the Methods; unverified).
- Other ClinVar entries seen: c.119T>A (p.Leu40Ter), likely pathogenic, "Mitochondrial disease" (VCV003376758; read from a summarised record); c.705C>A (p.Tyr235Ter) and c.16A>C (p.Met6Leu), both uncertain significance (2026).
- Large chromosome 21 copy-number gains that overlap MRPL39 appear in ClinVar but are not relevant to COXPD59.
- Genomics England PanelApp (Mitochondrial disorders panel 112) rates MRPL39 Green, biallelic, promoted from Amber on 25 Feb 2025 (https://panelapp.genomicsengland.co.uk/panels/112/gene/MRPL39/).

**Origin and functional consequence.** All variants are germline and inherited from heterozygous carrier parents. The mechanism is loss of function or hypomorphic, with no evidence of gain of function or dominant-negative effect.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. Not applicable to this disorder on current evidence.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause exists; this is a monogenic disease. Intercurrent illness, fasting and catabolism plausibly trigger decompensation, as suggested by ketotic hypoglycaemia with vomiting in P3 and sepsis in P1. This is extrapolated from general mitochondrial disease and is not specifically studied here.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic MRPL39 variants (frameshift, cryptic-exon, exon-skipping or buried missense) **lead to** reduced or unstable MRPL39 mRNA and mL39 protein. *Demonstrated*: RNA-seq, cDNA studies and immunoblot; MRPL39 protein was reduced about 4.5-fold in P1 fibroblasts.
2. Loss of mL39 **results in** selective instability of the whole mt-LSU, with the small subunit spared. *Demonstrated*: "Decreased abundance of MRPLs, but not MRPSs, was detected for both P1 and P2 fibroblasts relative to controls." Immunoblot: "Expression levels of all MRPL proteins analyzed (MRPL39, 9, 28, 44 and 45) were decreased in all three individuals while the MRPS proteins were expressed at levels either comparable to or elevated."
   - Causality was shown by rescue: the defect "was able to be corrected using lentiviral-mediated expression of wild-type MRPL39 in all three patients."
   - The upstream reason is hypothesised only: mL39 "may facilitate early mtLSU assembly or stabilize the interaction between MRPL45 and the IMM."
3. A reduced pool of assembled 55S mitoribosomes **leads to** impaired translation of the 13 mtDNA-encoded OXPHOS subunits. *Inferred*: no translation assay was found in the text I read.
4. Shortage of mtDNA-encoded subunits **results in** reduced assembled complexes I, III and IV (and V in P2), with nuclear-only complex II spared. *Demonstrated* by Relative Complex Abundance proteomics, and by reduced CI and CIV enzyme activity in P1 fibroblasts and P3 muscle.
5. Combined OXPHOS deficiency **leads to** reduced ATP synthesis and NADH reoxidation, shifting pyruvate to lactate and alanine. This is *inferred* biochemically and is consistent with the observed lactic acidosis and hyperalaninaemia. HPO also records reduced pyruvate dehydrogenase complex activity.
6. Energy failure in high-demand tissues **results in** branch-specific organ disease (*inferred* tissue mechanisms):
   - **6a. Brain:** basal ganglia and brainstem neurons → Leigh-spectrum lesions, hypotonia, seizures, apnoea, bulbar palsy, developmental delay or regression.
   - **6b. Heart:** cardiomyocytes → hypertrophic cardiomyopathy, left ventricular dysfunction, heart failure, cardiac arrest.
   - **6c. Liver and systemic metabolism:** hepatomegaly, ketotic hypoglycaemia, failure to thrive.
7. The degree of residual mL39 function **determines** severity (*inferred* genotype–phenotype correlation from n = 3). Two truncating or splice alleles gave lethal infantile disease; a homozygous missense allele gave the milder adult-surviving form.

**Checklist detail**
- **Pathways:** mitochondrial translation and mitoribosome large-subunit biogenesis, then OXPHOS assembly. No classical signalling cascade is implicated.
- **Protein dysfunction:** loss of abundance or stability. For Gly299Val, modelling suggests the valine "could disrupt these interactions and alter the backbone conformation" of a buried β-sheet, where Gly299 hydrogen-bonds with Phe179.
- **Structural context:** cryo-EM work on the human mitoribosome shows that mL45 anchors the mt-LSU to the inner membrane and to the OXA1L insertase at the polypeptide exit (PMID 33602856, "Mechanism of membrane-tethered mitochondrial protein synthesis"). This supports the plausibility of the authors' mL39–mL45 hypothesis but is not direct evidence about mL39.
- **Transcriptomics:** MRPL39 was an expression outlier in P2 and showed aberrant splicing in P1; other MRPL transcripts were normal. The mt-LSU loss is therefore post-transcriptional.
- **Proteomics:** the mt-LSU-specific signature was the diagnostic lead. Abstract quote: "quantitative proteomics identified a specific decrease in the abundance of large but not small mitoribosomal subunits".
- **Overexpression caveat:** "Lentiviral-mediated expression of MRPL39 in control cells caused a significant decrease in MRPL28 protein levels", suggesting stoichiometry matters. This is relevant to any future gene-replacement approach.
- **Not available:** immune involvement, epigenetic changes, metabolomics, lipidomics, single-cell, spatial and CRISPR-screen data.

**Suggested ontology terms**
- GO (from the UniProt record via an automated summary; verify before use): mitochondrial translation GO:0032543; mitochondrial large ribosomal subunit GO:0005762; mitochondrial inner membrane GO:0005743; mitochondrion GO:0005739.
- GO labels without retrieved IDs: mitochondrial large ribosomal subunit assembly; mitochondrial respiratory chain complex I assembly; mitochondrial respiratory chain complex IV assembly; oxidative phosphorylation.
- CL labels (IDs not retrieved): cardiac muscle cell; neuron; hepatocyte; skeletal muscle fibre; fibroblast (the experimental cell type).
- CHEBI labels (IDs not retrieved): lactate; L-alanine; ATP.

---

## 7. Anatomical Structures Affected

- **Primary organs:** brain (basal ganglia bilaterally, with brainstem implied by apnoea and bulbar palsy) and heart (left ventricle).
- **Secondary or variable:** liver (hepatomegaly), skeletal muscle (hypotonia; CI/CIV deficiency in P3 muscle), gastrointestinal tract (reflux, feeding difficulty), eye (retinal degeneration and strabismus per HPO annotation), biliary system (cholelithiasis per HPO annotation).
- **Systems:** nervous, cardiovascular, metabolic/hepatic, musculoskeletal, digestive.
- **Subcellular:** mitochondrial matrix and inner membrane; large mitoribosomal subunit.
- **Lateralisation:** basal ganglia involvement is bilateral (P3).
- **UBERON labels** (IDs not retrieved): basal ganglia, brainstem, heart left ventricle, liver, skeletal muscle tissue, retina.

---

## 8. Temporal Development

- **Onset:** neonatal to early childhood, at 2 days (P2), 6 weeks (P1) and 15 months (P3).
- **Pattern:** the infantile form is subacute and rapidly progressive, with death at 7 and 11 months. The milder form begins with episodic metabolic decompensations and follows a chronic course with cardiomyopathy and neurodevelopmental features; P3 was alive at 19 years.
- **Duration:** lifelong; no remission reported.
- **Critical periods:** infancy, and periods of catabolic stress (inferred).
- **Staging:** no staging system exists.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (Monarch HP:0000007; PanelApp "BIALLELIC").
- **Penetrance:** apparently complete in the three biallelic individuals; heterozygous parents were unaffected.
- **Expressivity:** highly variable between families, from lethal infantile disease to adult survival.
- **Anticipation, germline mosaicism:** not applicable; none reported.
- **Epidemiology:** three published patients worldwide. No prevalence or incidence figures exist (far below 1 per 1,000,000).
- **Further patients:** a later Australian ultrarapid-sequencing study names MRPL39 as one of "2 novel disease genes, with pathogenicity validated through targeted functional studies (CRLS1 and MRPL39)" (Ball et al., Genet Med 2025;27:101293, PMID 39417332). The author groups overlap, and I could not determine whether this is a new patient or one of the 2023 patients.
- **Carrier frequency:** summing the reported gnomAD frequencies of the three known alleles gives roughly 1.7 × 10⁻⁴, or about 1 carrier in 3,000. This is my own lower-bound calculation and implies a birth incidence on the order of 1 in tens of millions.
- **Founder effects:** none proven. The deep intronic c.589-924G>A allele was shared by two unrelated European-Australian families, so it is a recurrent allele that exome sequencing will miss.
- **Consanguinity:** 1 of 3 families.
- **Populations and geography:** European ancestry only so far (Australia ×2, Denmark ×1), likely reflecting ascertainment.
- **Sex ratio:** 2 female, 1 male; uninformative.

---

## 10. Diagnostics

**Laboratory and biomarkers**
- Blood lactate and alanine, CSF alanine, and urine organic acids (dicarboxylic aciduria per HPO annotation).
- Glucose and ketones during episodes (ketotic hypoglycaemia in P3).

**Respiratory chain enzymology (RCE): results can be falsely reassuring**
- P1 and P2: muscle and liver normal. P1 fibroblasts showed reduced CI and CIV, described as "substantial but not definitive".
- P3: combined CI and CIV deficiency in muscle; fibroblast activities normal.
- The authors conclude: "Additionally, it highlights that normal muscle or liver OXPHOS RCE does not exclude the presence of a mitochondrial defect."

**Imaging and electrophysiology**
- Brain MRI: Leigh-spectrum or bilateral basal ganglia lesions. MR spectroscopy: lactate peak (P2).
- Echocardiography and ECG: hypertrophic cardiomyopathy, left ventricular dysfunction.
- EEG where seizures are present. No disease-specific EEG or EMG findings were retrieved.

**Genetic testing**
- **Genome sequencing is preferred.** The recurrent deep intronic c.589-924G>A allele is invisible to exome and panel testing. Abstract quote: "Clinical exome sequencing of known disease genes failed to diagnose these patients".
- **Trio exome** detects coding and canonical splice-region alleles (it solved P3) and may reveal a single heterozygous hit that should prompt genome or RNA follow-up.
- **Gene panels:** MRPL39 is Green on the Genomics England Mitochondrial disorders panel and is listed on PanelApp Australia's Mitochondrial disease panel (that page could not be read).
- **mtDNA sequencing and deletion testing:** used to exclude mtDNA disease.
- **CMA, karyotype, FISH, repeat-expansion testing:** not informative.
- **Ultrarapid genomics** in critically ill children with suspected mitochondrial disease: "A diagnosis was achieved in 47% (43/91) of individuals, 40% (17/43) of whom had an MD." and "Of the 24 individuals ultimately diagnosed with an MD, 79% had a change in management," (PMID 39417332).

**Omics-based diagnostics**
- **RNA-seq** detects expression outliers and aberrant splicing (cryptic exon, exon 8 skipping).
- **Quantitative fibroblast proteomics** shows the mt-LSU-specific signature and Relative Complex Abundance, described as "a sensitive method" … "that can identify defects in OXPHOS disorders to a similar or greater sensitivity to the traditional enzymology."
- **Complementation:** lentiviral wild-type MRPL39 rescue confirms pathogenicity.

**Criteria and differential diagnosis**
- No disease-specific criteria exist. Diagnosis is molecular (biallelic pathogenic MRPL39 variants) with supportive biochemistry or proteomics.
- Differential: other mitoribosomal and translation COXPDs, other nuclear and mtDNA Leigh syndrome spectrum disorders, and other infantile mitochondrial cardiomyopathies. An mt-LSU-selective proteomic signature with normal small-subunit proteins points to an MRPL-gene defect.

**Screening**
- No newborn screening exists.
- Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Mortality:** 2 of 3 published patients died in infancy (7 and 11 months). Terminal events included congestive cardiac failure, recurrent apnoea and sepsis (P1), and left ventricular dysfunction, apnoeic episodes, dysautonomia and cardiac arrest (P2). One patient was alive at 19 years.
- **Survival statistics:** no survival curves or life-expectancy estimates are possible from n = 3.
- **Morbidity:** developmental delay and seizures in the infantile form; cardiomyopathy, learning disability, ADHD, migraine-like headaches and recurrent metabolic crises in the milder form.
- **Prognostic factors (tentative):** genotype (biallelic truncating or splice alleles versus homozygous missense) and age at onset (days to weeks versus after 1 year).
- **Prognostic biomarkers:** none validated.
- **Recovery:** none reported; the disease is chronic or progressive.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists. No MRPL39 studies are registered on ClinicalTrials.gov (query returned zero). Treatments given to the published patients were in supplementary material I could not retrieve; the main text notes only that P3's hypoglycaemic episodes "required hospital treatment".

Management follows general primary mitochondrial disease standards (Parikh et al., Genet Med 2017;19:1380–1397, doi:10.1038/gim.2017.107; https://www.nature.com/articles/gim2017164.pdf). The items below are generic, not MRPL39-specific evidence.

- **Supportive care:** management of metabolic decompensation and avoidance of fasting, nutritional and feeding support, seizure management, and standard heart-failure and cardiomyopathy care with cardiology surveillance.
- **Rehabilitation:** physiotherapy, occupational and speech therapy, and educational and behavioural support (ADHD, learning disability) in the milder form.
- **Palliative care:** often central in the infantile form. In the ultrarapid-sequencing cohort, management changed after diagnosis in 79%, "which included 53% whose care was redirected to palliation." (PMID 39417332).
- **Vitamin and cofactor "cocktails":** no evidence of efficacy in COXPD59.
- **Gene, RNA and cell therapy:** none developed. Fibroblast rescue by wild-type MRPL39 gives in vitro proof of concept for gene replacement, but the MRPL28 reduction seen on overexpression in control cells is a caution about dosage. A splice-switching oligonucleotide against the c.589-924G>A cryptic exon is a theoretical approach only (my inference; no published work).
- **Pharmacogenomics, immunotherapy, surgery:** not applicable. Cardiac transplantation is not reported.
- **Suggested NCIT labels** (IDs not retrieved): Supportive Care; Palliative Therapy; Nutritional Support; Anticonvulsant Therapy; Physical Therapy; Genetic Counseling.

---

## 13. Prevention

- **Primary prevention:** genetic counselling (25% recurrence risk for carrier couples), carrier testing of relatives, and prenatal or preimplantation genetic testing once both familial variants are identified. For families carrying the deep intronic allele, targeted testing must cover c.589-924G>A.
- **Secondary prevention:** early genomic diagnosis (genome and RNA or proteomics) in infants with lactic acidosis, Leigh-like imaging or cardiomyopathy; early testing of at-risk siblings.
- **Tertiary prevention:** cardiac and neurological surveillance, sick-day and fasting-avoidance plans, and routine immunisation per general mitochondrial-disease care standards.
- **Not applicable:** population screening, behavioural or environmental interventions, and prophylactic drugs.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring MRPL39 disease in animals was retrieved. PubMed hits in livestock (yak, cattle, sheep, pig) use MRPL39 only as a qPCR reference gene. There is no zoonotic or transmission relevance.
- **Orthologs** (Alliance of Genome Resources):

| Species | Gene ID |
|---|---|
| Mouse | *Mrpl39*, MGI:1351620 |
| Rat | RGD:1591507 |
| Zebrafish | *mrpl39*, ZDB-GENE-030131-6520 |
| *Drosophila* | *mRpL39*, FBgn0036462 |
| *C. elegans* | *mrpl-39*, WBGene00044344 |
| *Xenopus tropicalis* | XB-GENE-953160 |

- **Yeast:** no *S. cerevisiae* ortholog was returned. The yeast protein named "Mrpl39" in studies of mt-LSU assembly (e.g., De Silva et al., PMID 24206665, where an Mrh4-deficient intermediate is "missing proteins Mrpl16 and Mrpl39") should therefore not be assumed equivalent to human mL39.
- **Conservation:** Gly299 is conserved from human to *Danio rerio* (PMID 37133451).

---

## 15. Model Organisms

- **Patient-derived fibroblasts** (P1–P3) are the only disease model. They reproduce the mt-LSU proteomic defect and reduced OXPHOS complexes and are rescued by lentiviral wild-type MRPL39 (PMID 37133451).
  - Limitations: fibroblast enzymology was normal in P3, and no translation-rate data were found.
- **Mouse:** an IMPC CRISPR null allele exists, *Mrpl39*^em1(IMPC)J (MGI:7408163; 600-bp exon deletion, C57BL/6NJ, JAX; https://www.informatics.jax.org/allele/MGI:7408163).
  - IMPC lists significant calls in heterozygous early adults only: increased circulating glucose (males, MP:0005559), decreased creatinine (MP:0005554) and bilirubin (MP:0005635) in females, and prolonged PR interval (females, MP:0003896) (https://www.mousephenotype.org/data/genes/MGI:1351620).
  - Homozygous viability was not determinable from the records I retrieved. The absence of homozygous data is consistent with, but does not prove, the embryonic lethality the human authors presume for null genotypes.
  - No mouse model of the human hypomorphic or missense alleles exists.
- **Zebrafish, fly, worm:** orthologs exist but no published disease models were found.
- **Resources:** MGI, IMPC, IMSR (24 strains or lines for any *Mrpl39* mutation), ZFIN, FlyBase, WormBase.

---

## Key evidence items

| Claim | Source | Evidence type |
|---|---|---|
| Three unrelated individuals with biallelic MRPL39 variants; lethal infantile Leigh spectrum to adult survival | PMID 37133451 (abstract) | Human clinical |
| Selective mt-LSU protein loss in patient fibroblasts | PMID 37133451 (abstract and main text) | In vitro, patient cells |
| Rescue by wild-type MRPL39 in all three patients | PMID 37133451 (main text) | In vitro |
| Shared deep intronic cryptic-exon variant; exome-negative | PMID 37133451 (abstract) | Human genomic and RNA |
| Normal muscle or liver enzymology does not exclude disease | PMID 37133451 (main text) | Human clinical |
| MRPL39 validated as a novel disease gene in an ultrarapid-sequencing cohort | PMID 39417332 (abstract) | Human clinical |
| Gene–disease validity Green, biallelic | Genomics England PanelApp | Expert curation |
| Heterozygous knockout mouse phenotypes | IMPC / MGI:7408163 | Model organism |

## Sources
- Amarasekera SSC, Hock DH, et al., Compton AG. Hum Mol Genet 2023;32(15):2441–2454. doi:10.1093/hmg/ddad069. PMID 37133451. https://academic.oup.com/hmg/article/32/15/2441/7150722 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10360397
- Ball M, et al., Christodoulou J. Genet Med 2025;27(1):101293. doi:10.1016/j.gim.2024.101293. PMID 39417332.
- MedGen 1845781: https://www.ncbi.nlm.nih.gov/medgen/1845781
- Monarch MONDO:0957992: https://api.monarchinitiative.org/v3/api/entity/MONDO:0957992
- Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/panels/112/gene/MRPL39/ ; PanelApp Australia: https://panelapp-aus.org/panels/203/gene/MRPL39/
- UniProt Q9NYK5: https://rest.uniprot.org/uniprotkb/search?query=gene_exact:MRPL39+AND+organism_id:9606+AND+reviewed:true&format=json
- HGNC: https://rest.genenames.org/fetch/symbol/MRPL39
- ClinVar: https://www.ncbi.nlm.nih.gov/clinvar/RCV002051599.3 (not directly readable) and E-utilities esummary for MRPL39
- IMPC: https://www.mousephenotype.org/data/genes/MGI:1351620 ; MGI allele: https://www.informatics.jax.org/allele/MGI:7408163
- Alliance of Genome Resources orthology for HGNC:14027
- ClinicalTrials.gov API query "MRPL39" (0 studies)
- De Silva D, Fontanesi F, Barrientos A. Cell Metab 2013;18(5):712–725. PMID 24206665.
- "Mechanism of membrane-tethered mitochondrial protein synthesis". PMID 33602856. https://pubmed.ncbi.nlm.nih.gov/33602856/
- Parikh S, et al. Genet Med 2017;19(12):1380–1397. doi:10.1038/gim.2017.107. https://www.nature.com/articles/gim2017164.pdf
- Rahman S, Thorburn DR, Ball M. Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview. GeneReviews, NBK320989, PMID 26425749 (indexed under MRPL39 in PubMed; content not retrievable).
- Background review, not directly read: "Molecular pathways in mitochondrial disorders due to a defective mitochondrial protein synthesis". Front Cell Dev Biol 2024. doi:10.3389/fcell.2024.1410245

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 4 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37133451` *(abstract only)*: "biallelic, deleterious variants in MRPL39 cause clinically heterogenous pediatric onset mitochondrial disease via destabilization of mtLSU proteins"
  - closest text in source: "We used multi-omics and gene matching to identify three unrelated individuals with biallelic variants in MRPL39 presenting with multisystem diseases with severity ranging from lethal, infantile-onset (Leigh syndrome spectrum) to milder with survival into adulthood"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:26425749` (1 mention) - Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview.
  - shared terms: individual

Weighed against this report's own most characteristic terms: `disease`, `mrpl39`, `mitochondrial`, `patient`, `gene`, `biallelic`, `protein`, `variant`, `infantile`, `cardiomyopathy`, `abstract`, `allele`, `exist`, `milder`, `individual`, `fibroblast`, `form`, `mitoribosomal`, `lethal`, `read`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000741` (2 mentions) - the report calls it "label cut off in the verbatim text; "Apathy" comes from the summary", "Behavioural"; HP calls it **Apathy**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000741` - called "label cut off in the verbatim text; "Apathy" comes from the summary", "Behavioural"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`.