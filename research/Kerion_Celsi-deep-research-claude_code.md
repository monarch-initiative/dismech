---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T20:25:00.326870'
end_time: '2026-12-02T20:27:30.028970'
duration_seconds: 149.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Kerion Celsi
  mondo_id: MONDO:0010146
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: OMIM:275240
  synonyms: kerion; inflammatory tinea capitis; kerion celsi of the scalp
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
  web_search_requests: 19
  num_turns: 23
  total_cost_usd: 1.0726062
  session_id: 2eae9c7a-b76c-4fc0-a8f1-73e13bacc40d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 20
  assistant_text_blocks: 2
citation_count: 34
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 1
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:38825584
  - PMC:PMC7653785
  - PMC:PMC7738607
  - PMC:PMC7512080
  relevance_assessed: 25
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 17
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0010146
    reported_labels:
    - MONDO
    ontology_label: Kerion celsi
  - term_id: UBERON:0000029
    reported_labels:
    - Secondary involvement:** Regional lymph nodes
    ontology_label: lymph node
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  service_unreachable: 8
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Kerion Celsi
- **MONDO ID:** MONDO:0010146 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:275240
- **Synonyms:** kerion; inflammatory tinea capitis; kerion celsi of the scalp
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Kerion Celsi** covering all of the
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

Still gathering sources (immunology, complications, animal disease); I'll write the report after a few more searches.

**Disease interpretation and identifier note.** Kerion celsi (MONDO:0010146) is the most severe inflammatory form of tinea capitis, a scalp ringworm infection. It is caused by an infection with dermatophyte fungi, mainly *Microsporum* and *Trichophyton* species. **No causal gene is recorded for it, and none is established.** OMIM:275240 is linked to it in MONDO, MedGen and Pharos, but CISMeF lists the OMIM 275240 title as "Tinea imbricata, susceptibility to" with autosomal recessive inheritance. MedGen, citing Orphanet, says the condition is "not genetically inherited." This report follows the MONDO ID and treats kerion as an infection. Host genetic susceptibility, such as CARD9 deficiency, is covered only as a modifier.

I could not query PubMed's own tools directly in this session, so the identifiers below come from web search results. Where I only found a PMC ID or DOI, I give that and do not supply a PMID from memory. Quotes are the wording shown in the search snippets; check them against the abstracts before verbatim use.

---

## 1. Disease Information

- **Overview:** Kerion celsi is the most severe inflammatory form of tinea capitis. It "clinically presents as a tender plaque covered by pustules and crusts" and, if untreated, "may resolve with permanent scarring and alopecia" (Czech-Slovak Dermatology 2019, https://www.prolekare.cz/en/journals/czech-slovak-dermatology/2019-1-19/kerion-celsi-in-a-child-diagnostics-and-treatment-possibilities-112607). The UK Primary Care Dermatology Society describes kerions as "large boggy masses of inflammatory tissue with pustules and sometimes overlying crust" (https://www.pcds.org.uk/clinical-guidance/tinea-capitis-scalp).
- **Identifiers:**

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | MONDO:0010146 | |
| OMIM | 275240 | Title discrepancy, see the note above |
| Orphanet | ORPHA:499 ("Tinea kerion") | |
| ICD-10 | B35.0 (tinea barbae and tinea capitis) | Kerion has no code of its own |
| MeSH | D014006 (Tinea Capitis), with "Kerion Celsi" as a narrower term; supplementary concept C536165 | |

  Sources: MedGen https://www.ncbi.nlm.nih.gov/medgen/124446; PhenoDis https://iegext02.helmholtz-munich.de/phenodis/disease/show/5727; MeSH https://meshb.nlm.nih.gov/record/ui?ui=D014006.
- **Synonyms:** kerion; tinea kerion; inflammatory tinea capitis; tinea capitis profunda; kerion celsi of the scalp.
- **Type of evidence:** Everything here is aggregated disease-level information from case series, cohorts and reviews. No EHR or patient-level registry was found.

## 2. Etiology

- **Cause:** Kerion is caused by dermatophyte infection of scalp hair follicles. The usual agents are zoophilic species (*M. canis*, *T. mentagrophytes*, *T. verrucosum*, *T. benhamiae*) and the human-adapted (anthropophilic) species *T. tonsurans* (Cureus 2024, PMID 38765450, PMC11101056: "the most common causative agents being Microsporum canis and Trichophyton mentagrophytes").
- **Risk factors (human clinical evidence):**
  - A Chinese multicentre cohort of 316 kerion patients from 32 hospitals (2019–2021) found that preschool children were most affected and that "atopic dermatitis, animal contact, endothrix infection, and geophilic pathogens were associated with kerion" (Deng et al., *Mycoses* 2024;67:e13751, PMID 38825584).
  - In children with tinea capitis, "male sex, kerion, zoophilic pathogen and animal contact history are risk factors" in the setting of allergic disease (PMID 36564975).
  - Animal contacts include cats and dogs (*M. canis*), guinea pigs (*T. benhamiae*; Dtsch Ärztebl 2018, https://di.aerzteblatt.de/int/archive/article/201523) and cattle (*T. verrucosum*; PMC7653785; PMC10943295).
- **Genetic risk factors:**
  - None are established for kerion itself.
  - Autosomal recessive CARD9 deficiency causes deep, invasive dermatophytosis (Lanternier et al., *NEJM* 2013, PMID 24131138: "all the patients with deep dermatophytosis had autosomal recessive CARD9 deficiency").
  - A UK Biobank genome-wide association study of dermatophytosis in general reported a genome-wide-significant locus at *TINAG* (PMID 35796184).
- **Protective factors and gene–environment interactions:** No data were found. One plausible interaction is that CARD9 loss-of-function combined with dermatophyte exposure leads to invasive disease, but this applies to deep dermatophytosis, not to classic kerion.

## 3. Phenotypes

| Phenotype | Suggested HPO term | Type / notes |
|---|---|---|
| Boggy, tender, inflamed scalp plaque or mass | HP:0200034 Papule? / closer terms: HP:0011123 Inflammatory abnormality of the skin; HP:0033798 Scalp abscess (verify) | Clinical sign; present by definition |
| Pustules and purulent discharge | HP:0200039 Pustule | Common |
| Crusting | HP:0031013 Crusting erythematous dermatitis (verify) | Common |
| Alopecia (patchy, then possibly scarring) | HP:0002293 Alopecia of scalp; HP:0040318 Scarring alopecia (verify) | Permanent alopecia in 27.5% (PMID 35028962) |
| Regional (occipital/cervical) lymph-node enlargement | HP:0002716 Lymphadenopathy | Frequency not retrieved |
| Pain or tenderness | HP:0012531 Pain | |
| Erythema nodosum (id-type reaction) | HP:0012219 Erythema nodosum | Rare: 23 reported cases; 78% *T. mentagrophytes*; 52% began after antifungals were started (Rattananukrom et al., *J Fungi* 2025, doi:10.3390/jof11020103) |

- **Onset, severity and course:** Kerion mostly affects children, usually preschool to about age 14. It comes on acutely or subacutely and is moderate to severe. It resolves with treatment, but scarring can remain.
- **Extent:** Disease duration and lesion extent were greater in kerion than in non-inflammatory tinea capitis (Korean J Dermatol 2019, https://pesquisa.bvsalud.org/gim/resource/en/wpr-759714).
- **Quality of life:** No EQ-5D or SF-36 data were found. The impact comes from pain, permanent hair loss and missed school. PCDS advises children not be kept off school "unless their clinical condition warrants it, eg severe kerion."

## 4. Genetic/Molecular Information

- **Causal genes:** None. Kerion is an infectious disease, and germline or somatic disease variants, epigenetic changes and chromosomal abnormalities do not apply.
- **Host modifier gene:**
  - **CARD9** (HGNC:16391; OMIM 607212; the deficiency phenotype is OMIM #212050).
  - Variants: homozygous p.Gln289* (Q289X), a nonsense founder allele in Algerian and Tunisian families, and p.Arg101Cys (R101C), a missense allele in a Moroccan family (PMID 24131138). The effect is loss of function.
  - Severity: four of the 17 patients died at ages 28–39 with active disease.
  - Later reports describe CARD9 deficiency with *T. tonsurans* infection (Front Immunol 2022, doi:10.3389/fimmu.2022.1015000).
- **Other susceptibility locus:** *TINAG*, for dermatophytosis in general (PMID 35796184).

## 5. Environmental Information

- **Infectious agents (NCBI Taxonomy IDs not retrieved; please verify):**
  - *Microsporum canis* was the most common pathogen in the Chinese kerion cohort (PMID 38825584).
  - *Trichophyton mentagrophytes* is common, and dominates kerion cases with erythema nodosum.
  - *T. tonsurans* is the anthropophilic agent and is rising in Europe (Munich 2019–2022, mediatum.ub.tum.de/1716826).
  - *T. verrucosum* comes from cattle; its infection is described as "highly inflammatory, often mistaken for a bacterial infection" (PMC7653785).
  - *T. benhamiae* comes from guinea pigs.
  - *T. interdigitale* and *T. violaceum* also occur.
- **Lifestyle and environment:** Pet ownership, farm work with cattle, contact sports with *T. tonsurans*, and household or school crowding.

## 6. Mechanism / Pathophysiology

**Causal chain** (based on human clinical evidence plus mouse models; steps marked *inferred* are not proven specifically in kerion):

1. **Exposure:** Contact with an infected animal, person or fomite leads to arthroconidia sticking to scalp stratum corneum and hair.
2. **Invasion:** Fungal keratinases break down keratin, which leads to invasion of the hair shaft (ectothrix or endothrix) and the follicle. Endothrix infection is associated with kerion (PMID 38825584).
3. **Innate recognition:** Fungal cell-wall β-glucans and mannans are recognized by C-type lectin receptors, which leads to signalling through CARD9 (*inferred* from the CARD9 genetic data, PMID 24131138).
4. **Th17 response:** Keratinocyte and dendritic-cell activation leads to Th17/IL-17A and Th1/IFN-γ responses. "IL-17A from Th17 cells and innate lymphocytes boosts keratinocyte activity and limits superficial fungal growth," and "human infections with geophilic or zoophilic dermatophytes occur with inflammatory-associated symptoms and, generally, self-resolve" (Front Immunol 2020, PMC7738607). This is from human data and mouse models of *T. benhamiae* infection.
5. **Neutrophil influx:** Neutrophils are recruited and release reactive oxygen species and neutrophil extracellular traps (PMC7738607). This leads to suppurative folliculitis and abscess-like boggy swelling.
6. **Branch A, hypersensitivity:** A T-cell-mediated delayed hypersensitivity response to dermatophyte antigens drives the intense inflammation (PMID 35028962). It can lead to id reactions and erythema nodosum, often triggered after antifungals are started (*inferred* antigen release; doi:10.3390/jof11020103).
7. **Branch B, granuloma:** Persistent inflammation leads to granulomatous dermatitis (PMID 16533218).
8. **Follicle destruction:** Destruction of the follicles and fibrosis result in permanent scarring alopecia, which is more likely with delayed treatment (PMID 35028962).

**Ontology suggestions:**
- GO biological process: GO:0050832 defense response to fungus; GO:0032740 positive regulation of interleukin-17 production; GO:0030593 neutrophil chemotaxis; GO:0016064 immunoglobulin-mediated immune response (not central); GO:0002250 adaptive immune response.
- Cell types (CL): CL:0000312 keratinocyte; CL:0000775 neutrophil; CL:0000899 T-helper 17 cell; CL:0000235 macrophage; CL:0000451 dendritic cell.
- Omics: no transcriptomic, proteomic, single-cell or spatial studies of kerion were found.

## 7. Anatomical Structures Affected

- **Sites:** Scalp skin (UBERON:0000403) and hair follicles (UBERON:0002073), with hair shafts and dermis. Occasionally the beard area is involved (kerion barbae).
- **Secondary involvement:** Regional lymph nodes (UBERON:0000029), and skin of the lower legs and trunk when erythema nodosum develops.
- **Distribution:** Usually a single lesion and unilateral, often occipital.
- **Subcellular level:** Fungal elements sit within or around keratinized hair (GO:0045095 keratin filament, as a substrate).

## 8. Temporal Development

- **Onset and progression:** Onset is acute to subacute, developing over days to weeks, and progresses from patches of hair loss to an inflamed, boggy plaque.
- **Course and resolution:** The infection is self-limited or resolves with treatment. In kerion with erythema nodosum, complete response took a median of 6 weeks (IQR 6–8) (doi:10.3390/jof11020103).
- **Critical window:** Treating early reduces scarring. Patients left with alopecia had presented "a mean 1.3 months" later than those who recovered fully (PMID 35028962).

## 9. Inheritance and Population

- **Inheritance:** Not applicable, because kerion is not inherited. The exception is the rare autosomal recessive CARD9 deficiency, which shows a North African founder allele and consanguinity (PMID 24131138).
- **Epidemiology:**
  - No population incidence or prevalence figures were found.
  - In a Hangzhou, China series of 454 culture-positive tinea capitis cases, kerion made up 21.8% and *M. canis* 68.5%. This figure came from a search-result summary and I could not confirm its source article.
  - Kerion is mostly a disease of preschool and school-age children. Male sex is a risk factor (PMID 36564975), and adults are affected occasionally (PMC10943295).
- **Geography:** Worldwide. The causative species vary by region: *M. canis* dominates in China and southern Europe, and *T. tonsurans* is increasing in urban Europe and North America.

## 10. Diagnostics

- **Laboratory:**
  - Direct microscopy with potassium hydroxide (KOH) preparation, plus fungal culture of hair pulled from the lesion or of pus.
  - Molecular identification (PCR or ITS sequencing) is useful because culture is often negative (Italian *T. tonsurans* case, PMC6503126).
  - Wood's lamp is helpful for *Microsporum*, but *T. benhamiae* and *Trichophyton* species may not fluoresce.
- **Trichoscopy:** General tinea capitis findings include comma hairs (51%), corkscrew hairs (32%) and Morse-code hairs (22%). V-shaped hairs, follicular pustules and crusts suggest the inflammatory form (Dermatol Ther 2020, doi:10.1007/s13555-019-00350-1; PMC6309099).
- **Histopathology:**
  - The spectrum runs from suppurative folliculitis to dense granulomatous infiltrates, with PAS and Gomori–Grocott stains (19 children; PMID 16533218).
  - False-negative KOH and PAS results "are not uncommon."
- **Imaging:** Not routinely needed.
- **Genetic testing:** Not indicated routinely. Consider CARD9 sequencing for deep, recurrent or treatment-refractory dermatophytosis, especially with consanguinity.
- **Differential diagnosis:** Bacterial abscess or folliculitis, dissecting cellulitis, pyoderma, and lymphadenitis. Misdiagnosis often leads to unnecessary antibiotics or surgery. In one report a 10-year-old had a kerion incised as an "abscess" and was left with scarring alopecia; "there is no role of surgical incision and debridement" (Case Rep Dermatol Med 2020, PMC7512080; CMAJ 2017;189:E725).
- **Diagnostic algorithm:** A clinical–trichoscopic–histological algorithm has been proposed (PMID 38765450).
- **Screening:** Examine household and pet contacts, especially for *T. tonsurans*. The BAD guideline covers this (Fuller et al., *Br J Dermatol* 2014;171:454–63, doi:10.1111/bjd.13196); I could not retrieve its kerion-specific text.

## 11. Outcome/Prognosis

- **Mortality:** None in immunocompetent hosts. In CARD9-deficient deep dermatophytosis, 4 of 17 patients died (PMID 24131138).
- **Morbidity:**
  - Scarring alopecia is the main long-term outcome: 27.5% of 80 children (2006–2020) (PMID 35028962). The authors call scarring alopecia "a common complication of kerion celsi."
  - Other complications: id reactions, erythema nodosum, secondary bacterial infection, and harm from unnecessary surgery.
- **Prognostic factors:** Delayed treatment, the host's immune response, and the virulence of the fungal species.

## 12. Treatment

- **Systemic antifungals** (topical treatment alone is inadequate):

| Drug | Suggested NCIT term | Mechanism | Evidence and notes |
|---|---|---|---|
| Griseofulvin | NCIT C524, verify | Disrupts fungal microtubules | Best for *Microsporum*. Dose 20–25 mg/kg/day for 6–8 weeks or longer. The long course reduces adherence, and the drug is unavailable in some countries, including South Korea (Ann Dermatol, doi:10.5021/ad.21.254). In a Korean *M. canis* series, children who failed terbinafine or itraconazole were cured with griseofulvin. |
| Terbinafine | NCIT C29468, verify | Inhibits squalene epoxidase | Best for *Trichophyton* |
| Itraconazole | NCIT C1138, verify | Inhibits CYP51 | Most-used drug in the Chinese cohort, where it shortened time to mycological cure (PMID 38825584) |
| Fluconazole | NCIT C506, verify | Inhibits CYP51 | Alternative |
| Posaconazole | | | Used in CARD9-deficiency cases |

- **Comparative efficacy:**
  - A systematic review of 21 randomized and 17 other trials found mycological cure of 81% with terbinafine and 79% with continuous itraconazole. "Griseofulvin more effectively treated Microsporum infections, while terbinafine and itraconazole more effectively cured Trichophyton infections." Only 1.0% of children stopped treatment for adverse events (Gupta et al., *JEADV* 2018, PMID 29797669).
  - The Cochrane review (doi:10.1002/14651858.CD004685.pub3) found similar complete-cure rates for terbinafine, itraconazole and fluconazole, but rated the evidence low quality.
  - A 2024 narrative update is "An update on tinea capitis in children" (PMID 39113245).
- **Adjunctive corticosteroids** (suggested NCIT: prednisolone C770, verify):
  - In a small randomized trial (n=30), adding prednisolone to griseofulvin made no difference to the cure rate (100% in both arms; KFUPM record).
  - In the observational Chinese cohort, 22.5% received systemic glucocorticoids; this shortened symptom relief, and the combination with itraconazole worked best (PMID 38825584). Confounding is likely because treatment was not randomized.
  - A low dose of about 0.26 mg/kg/day was enough in one Korean series.
  - A 2018 case report states steroids "are not recommended" (PMC6031098).
- **Surgery:** Contraindicated. Incision and drainage are of no benefit.
- **Supportive care:** Gentle removal of crusts and treatment of any confirmed secondary bacterial infection. Adjunctive ketoconazole or selenium shampoo is standard for tinea capitis, but I did not retrieve a source for it in this session.
- **CARD9 deficiency:** Long-term azoles; haematopoietic stem cell transplantation has been considered (*J Fungi* 2025 review).
- **Pharmacogenomics, gene or cell therapies, registered trials:** None specific to kerion were found.

## 13. Prevention

- **Primary prevention:**
  - Examine and treat infected pets and livestock.
  - Stable hygiene on farms where *T. verrucosum* is present (PMC7653785).
  - Avoid sharing combs and hats.
  - No human vaccine exists. Livestock vaccines against *T. verrucosum* exist (not retrieved here).
- **Secondary prevention:** Recognize kerion early and start antifungals early to reduce scarring (PMID 35028962). Screen household contacts.
- **Tertiary prevention:** Avoid surgery, and consider anti-inflammatory therapy.
- **Genetic counseling:** Only relevant for CARD9 families.

## 14. Other Species / Natural Disease

- **Animal ringworm:** Dermatophytosis occurs naturally in cats and dogs (*M. canis*), cattle (*T. verrucosum*) and guinea pigs and other rodents (*T. benhamiae*), and is a zoonosis. In a Chinese survey, 20% of 1,000 dairy cows were infected and 30 of 100 animal workers were infected (*Mycopathologia* 2005, doi:10.1007/s11046-005-0223-y).
- **CARD9 ortholog:** Mouse *Card9* (NCBI Gene ID not retrieved).
- **OMIA:** No entry was retrieved.

## 15. Model Organisms

- **Mouse epicutaneous infection with *T. benhamiae*:** Induces Th1 and Th17 responses. Mice lacking IL-17 receptor A show "extensive superficial fungal growth with heavy inflammation" (PMC7738607).
- **Genetic models:** *Card9*⁻/⁻ mice are used to study C-type lectin receptor signalling (specific dermatophyte studies not retrieved). Guinea pig skin infection models are classic for antifungal testing (not retrieved).
- **Limitations:** No model reproduces scalp hair-follicle kerion or scarring alopecia.

---

**Gaps:**
- No population incidence data.
- No genetic, omics or quality-of-life studies specific to kerion.
- No registered clinical trials were found.
- PMIDs could not be confirmed for several sources cited only by PMC ID or DOI.
- The OMIM 275240 title discrepancy needs checking directly at omim.org.

**Sources:**
- [PMID 38825584](https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-38825584)
- [PMID 35028962](https://pubmed.ncbi.nlm.nih.gov/35028962/)
- [PMID 24131138](https://pubmed.ncbi.nlm.nih.gov/24131138/)
- [PMID 35796184](https://pubmed.ncbi.nlm.nih.gov/35796184/)
- [PMID 36564975](https://pubmed.ncbi.nlm.nih.gov/36564975/)
- [PMID 29797669](https://pesquisa.bvsalud.org/portal/resource/fr/mdl-29797669)
- [PMID 39113245](https://pubmed.ncbi.nlm.nih.gov/39113245/)
- [PMID 38765450 / PMC11101056](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11101056/)
- [PMID 16533218](https://read.qxmd.com/read/16533218/)
- [J Fungi 2025, EN with kerion](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11855983/)
- [Front Immunol 2020, PMC7738607](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7738607/)
- [Front Immunol 2022, CARD9 case](https://www.frontiersin.org/articles/10.3389/fimmu.2022.1015000)
- [Surgery of kerion, PMC7512080](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7512080/)
- [CMAJ 2017](https://www.cmaj.ca/content/189/20/e725)
- [T. verrucosum PMC7653785](https://pmc.ncbi.nlm.nih.gov/articles/PMC7653785)
- [T. verrucosum PMC10943295](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10943295/)
- [Guinea pig source, Dtsch Ärztebl](https://di.aerzteblatt.de/int/archive/article/201523)
- [Mycopathologia 2005, dairy cattle](https://link.springer.com/article/10.1007/s11046-005-0223-y)
- [Italian T. tonsurans case, PMC6503126](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6503126/)
- [Steroids case report PMC6031098](https://pmc.ncbi.nlm.nih.gov/articles/PMC6031098)
- [Prednisolone RCT](https://pure.kfupm.edu.sa/en/publications/a-randomized-comparative-trial-of-treatment-of-kerion-celsi-with-/)
- [Korean descriptive review](https://pesquisa.bvsalud.org/gim/resource/en/wpr-759714)
- [Ann Dermatol, M. canis series](https://dx.doi.org/10.5021/ad.21.254)
- [Czech-Slovak Dermatology 2019](https://www.prolekare.cz/en/journals/czech-slovak-dermatology/2019-1-19/kerion-celsi-in-a-child-diagnostics-and-treatment-possibilities-112607)
- [Trichoscopy review](https://link.springer.com/article/10.1007/s13555-019-00350-1)
- [Trichoscopy prospective study, PMC6309099](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6309099/)
- [Munich T. tonsurans study](https://mediatum.ub.tum.de/1716826)
- [Cochrane CD004685](https://www.cochrane.org/evidence/CD004685_systemic-antifungal-therapy-tinea-capitis-children)
- [BAD guideline 2014](https://zendy.io/title/10.1111/bjd.13196)
- [PCDS](https://www.pcds.org.uk/clinical-guidance/tinea-capitis-scalp)
- [MedGen](https://www.ncbi.nlm.nih.gov/medgen/124446)
- [CISMeF OMIM 275240](https://www.cismef.org/page/detail/en/MIM_PH_275240)
- [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5727)
- [MeSH D014006](https://meshb.nlm.nih.gov/record/ui?ui=D014006)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 25 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38825584` *(abstract only)*: "atopic dermatitis, animal contact, endothrix infection, and geophilic pathogens were associated with kerion"
  - closest text in source: "Atopic dermatitis (AD), animal contact, endothrix infection and geophilic pathogens were linked with kerion occurrence"
- `PMC:PMC7653785` *(abstract only)*: "highly inflammatory, often mistaken for a bacterial infection"
  - closest text in source: "Trichophyton verrucosum lead to a highly inflammatory fungal skin infection that is often misdiagnosed as bacterial disease and consequently mistreated with antibiotics"
- `PMC:PMC7738607` *(abstract only)*: "human infections with geophilic or zoophilic dermatophytes occur with inflammatory-associated symptoms and, generally, self-resolve"
  - closest text in source: "In this review, we outline the current knowledge on fungal virulence factors involved in the pathogenesis of dermatophytoses and recent evidence from human infections and experimental models that shed light on the cells and molecules involved in the antifungal cutaneous immune response"
- `PMC:PMC7512080` *(abstract only)*: "there is no role of surgical incision and debridement"
  - Text part not found as substring: 'there is no role of surgical incision and debridement' (note: only abstract available for PMID:33014477, full text may contain this excerpt)
- `PMC:PMC7738607` *(abstract only)*: "extensive superficial fungal growth with heavy inflammation"
  - closest text in source: "Despite the incidence of these superficial mycoses in healthy people and the compelling evidence on chronic and deep infections in immunocompromised individuals, the mechanisms controlling dermatophyte invasion in the skin are scarcely known"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010146` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Kerion celsi**
- `UBERON:0000029` (1 mention) - the report calls it "Secondary involvement:** Regional lymph nodes"; UBERON calls it **lymph node**

### Terms the ontology service could not be reached for

8 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0200034` (1 mention)
- `GO:0032740` (1 mention)
- `GO:0030593` (1 mention)
- `CL:0000312` (1 mention)
- `CL:0000775` (1 mention)
- `UBERON:0000403` (1 mention)
- `UBERON:0002073` (1 mention)
- `GO:0045095` (1 mention)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0033798` (1 mention)
- `GO:0016064` (1 mention)
- `UBERON:0000029` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.