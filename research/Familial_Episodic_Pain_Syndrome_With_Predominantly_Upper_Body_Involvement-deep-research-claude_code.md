---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T07:03:42.381375'
end_time: '2026-12-06T07:11:23.729345'
duration_seconds: 461.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement
  mondo_id: MONDO:0014021
  category: Mendelian
  causal_genes: TRPA1
  omim_id: OMIM:615040
  synonyms: episodic pain syndrome, familial, type 1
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
  - claude-opus-5-5
  web_search_requests: 7
  num_turns: 19
  total_cost_usd: 1.3928838099999998
  session_id: c1f68c9f-fb5d-4f0a-92e0-b126569619d1
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 46
  retrieval_calls: 43
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 20
  verified: 18
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 15
  relevance_assessed: 18
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014021
    reported_labels:
    - EBI OLS
    ontology_label: familial episodic pain syndrome with predominantly upper body
      involvement
  unresolvable_prefixes:
  - OMIM
  - OMIMPS
  - Orphanet
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement
- **MONDO ID:** MONDO:0014021 (if available)
- **Causal gene(s):** TRPA1
- **OMIM:** OMIM:615040
- **Synonyms:** episodic pain syndrome, familial, type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement** covering all of the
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

Bash is unavailable; I'll use web search.

# Familial Episodic Pain Syndrome with Predominantly Upper Body Involvement (FEPS1; TRPA1-related): research report

**Scope and how the sources were gathered.** This report covers MONDO:0014021 / OMIM:615040, which is caused by the gene **TRPA1** (transient receptor potential cation channel subfamily A member 1). It is not about FEPS2 (*SCN10A*), FEPS3 (*SCN11A*, MONDO:0014247) or FEPS4 (*SCN9A*). The sources were retrieved during this session from Europe PMC (abstracts and the open-access full text of the original paper), EBI OLS (MONDO), NCBI Gene and related pages, and GeneBe/UniProt variant pages. Direct PubMed, KEGG, HGNC, MGI and Orphanet pages were blocked by the network proxy, so some fields are filled from indirect sources and are marked as such.

**Note on ontology identifiers.** Database identifiers I did not retrieve in this session are left out. For HPO, GO, CL, UBERON, ChEBI and NCIT, the report suggests term *labels* that need to be mapped to IDs before entry.

---

## 1. Disease information

**Overview.** FEPS1 is an autosomal dominant episodic pain disorder. It was described in a single Colombian family carrying a gain-of-function missense variant, p.Asn855Ser (N855S), in **TRPA1**. The original paper (Kremeyer et al., *Neuron* 2010;66:671–680, **PMID 20547126**, DOI 10.1016/j.neuron.2010.04.030) describes "an autosomal-dominant familial episodic pain syndrome characterized by episodes of debilitating upper body pain, triggered by fasting and physical stress." In the abstract, "Candidate gene sequencing identified a point mutation (N855S) in the S4 transmembrane segment of TRPA1."

**Identifiers** (from MONDO via EBI OLS4, retrieved this session):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014021 "familial episodic pain syndrome with predominantly upper body involvement" (no definition in MONDO) |
| Parent term | MONDO:0018319 "familial episodic pain syndrome" (FEPS); xrefs OMIMPS:615040, Orphanet:391384, DOID:0111728 |
| OMIM | 615040 (gene entry *TRPA1* 604775) |
| Orphanet | ORPHA:391389 |
| UMLS / MedGen | C3808667 / 814997 |
| DOID | 0111729 |
| GARD | 0017618 |
| ICD-10/ICD-11, MeSH | MONDO lists no cross-reference to either. There is no disease-specific MeSH heading. |
| KEGG Disease | H01391 "Familial episodic pain syndrome", seen in search results only; the page itself was blocked |

**Synonyms.** Episodic pain syndrome, familial, 1; episodic pain syndrome, familial, type 1; FEPS1. NCBI Gene also lists "FEPS" and "FEPS1" as aliases of *TRPA1* ([NCBI Gene 8989](https://www.ncbi.nlm.nih.gov/gene/8989)).

**Source of the data.** All of it comes from published family and pedigree data on one kindred, collected through clinical interview, quantitative sensory testing and genetics (PMID 20547126), plus aggregated resources (OMIM, MONDO, Orphanet). There is no EHR-based cohort.

**Related disorders.** Shen et al. 2022 (*J Pain Res*, **PMID 36051609**) describe FEPS as four subtypes, FEPS1–4 (TRPA1, SCN10A, SCN11A, SCN9A), and state that "all missense mutations in these genes are closely associated with the gain-of-function of cation channels."

## 2. Etiology

- **Cause.** A germline monoallelic gain-of-function missense variant in *TRPA1*, c.2564A>G (p.Asn855Ser), in exon 22. It "was observed in all affected individuals but not in unaffected family members," and "Sequencing of 139 ethnically matched unaffected controls failed to detect the c.A2564G mutation" (PMID 20547126, full text).
- **Genetic risk factors.** The causal variant above is the only one. Other *TRPA1* variants have been linked to related episodic pain phenotypes but are **not** classified as FEPS1:
  - **p.Ala172Val**, found by whole-genome sequencing in a UK extreme-pain cohort: "p.Ala172Val variant identified in participants with episodic somatic pain disorder demonstrated gain-of-channel function" (Themistocleous et al., *Brain Commun* 2023, **PMID 36895957**).
  - **p.Arg919\*** (truncating), in a father and son with CRAMPT syndrome. It "hyperactivates channels by enhancing agonist sensitivity and calcium permeability" and co-assembles with wild-type subunits (Bali et al., *Nat Commun* 2023, **PMID 37208332**).
  - Rare *TRPA1* variants in chronic neuropathic and nociplastic pain (Marchi et al., *Pain* 2023, **PMID 37079850**; no abstract could be retrieved).
- **Environmental and physiological triggers (episode precipitants, not causes).** The episodes are "usually triggered by fasting or fatigue (illness, cold temperature, and physical exertion being contributory factors)," and "often a combination of factors are needed" (PMID 20547126). The 2026 mouse study lists triggers "such as cold, stress, or fasting" (Marini et al., *J Clin Invest* 2026;136(22):e206667, **PMID 42821339**).
- **Protective factors.** In patients, the prodrome "can sometimes be aborted, mainly by resting and eating" (PMID 20547126). No protective genetic variants are known.
- **Gene–environment interaction.** This is central to the disease. The mutant channel is constitutively more active at resting potentials, but pain attacks need an environmental or physiological stressor. In mice, attacks were reproduced by fasting, cold and restraint stress. These attacks were associated with increased reactive oxygen species (ROS) and 4-hydroxynonenal (4-HNE) in sciatic nerve and were "attenuated by antioxidant treatment" (PMID 42821339). Cold strongly shifted the voltage dependence of mutant, but not wild-type, channels (see §6). There are no CTD or GxE database entries specific to FEPS1.

## 3. Phenotypes

All the data come from one Colombian kindred (21 affected individuals across 4 generations; PMID 20547126). Per-feature frequencies were not given in the retrieved text; they are in Supplementary Tables S1–S4, which were not retrieved.

| Phenotype | Type | Details and evidence | Suggested HPO label |
|---|---|---|---|
| Episodic debilitating pain in the upper body | Symptom | Onset "in infancy"; episodes typically last "∼1.5 hr"; prodrome, then intense pain, then "exhaustion and deep sleep" (PMID 20547126). Reported in all affected individuals (defining feature) | Episodic pain; Pain (upper body / chest / arm) |
| Dyspnea / breathing difficulty during attacks | Sign | Listed among attack features (PMID 20547126) | Dyspnea |
| Tachycardia during attacks | Sign | PMID 20547126; also in the OMIM clinical synopsis (via MedGen/MalaCards search results) | Tachycardia (episodic) |
| Sweating | Autonomic sign | PMID 20547126 | Hyperhidrosis (episodic) |
| Generalized pallor | Sign | PMID 20547126 | Pallor |
| Peribuccal (perioral) cyanosis | Sign | PMID 20547126 | Perioral cyanosis |
| Abdominal wall stiffness | Sign | PMID 20547126 | Abdominal rigidity (to be mapped) |
| Post-attack exhaustion and deep sleep | Symptom | PMID 20547126 | Fatigue / postictal-type somnolence (to be mapped) |
| Normal pain sensitivity between attacks; normal neurological exam | Negative finding | "Affected individuals reported no altered pain sensitivity outside the episodes"; light touch, pinprick, vibration and joint position were normal (PMID 20547126) | — |
| Enhanced secondary punctate hyperalgesia after topical mustard oil (QST) | Laboratory/test finding | Punctate hyperalgesia area significantly increased at 10 and 60 min (p<0.05) in 9 patients vs 8 relatives. Flare area was larger but not significantly (7.2 ± 4.6 vs 3.9 ± 2.4 cm², p=0.1) (PMID 20547126) | Hyperalgesia (secondary/mechanical) |

- **Severity.** Described as "debilitating."
- **Course.** Episodic. The pain is fully reversible between attacks.
- **Quality of life.** No EQ-5D or SF-36 data exist. Attacks are incapacitating and end in exhaustion.
- **Change with age.** For FEPS in general, Shen 2022 says symptoms tend to "attenuate or diminish with age" (PMID 36051609). This was not confirmed specifically for FEPS1 in the retrieved text.

## 4. Genetic and molecular information

- **Gene.** *TRPA1*, HGNC:497, NCBI Gene 8989, MIM 604775, UniProt O75762, Ensembl ENSG00000104321. Cytoband 8q21.11 per NCBI and GeneCards; Wikipedia lists 8q13. Aliases include ANKTM1 and p120 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/8989), [Protein Atlas](https://proteinatlas.org/ENSG00000104321-TRPA1/summary/gene)).
- **Linkage.** About 550 microsatellites were tested in 13 affected and 10 unaffected members. The maximum two-point LOD was 4.18 at D8S512; the maximum multipoint LOD was 5.36 at 79 cM on 8q13. The critical region was about 25 cM, spanning 8q13.2–8q22.2 (PMID 20547126).
- **Variant.** NM c.2564A>G, p.Asn855Ser, in exon 22, in the S4 transmembrane segment.
  - dbSNP rs398123010; hg38 chr8:72034369 T>C
  - ClinVar Variation ID 39602, classified **Pathogenic** from a single literature-based (OMIM) submission with "no assertion criteria provided" (0 stars). GeneBe's automated ACMG call is VUS ([GeneBe](https://genebe.net/variant/hg38/rs398123010)).
  - UniProt variant VAR_069737 ([Expasy](https://web.expasy.org/variant_pages/VAR_069737.html)).
  - A formal ACMG/ClinGen curation has not been located.
- **Variant class.** Missense, germline, heterozygous. Gnomad allele frequency was not retrieved; the variant was absent from the 139 controls.
- **Functional consequence.** Gain of function: an increased inward current at negative potentials and a leftward shift in voltage dependence. The channel's response to ligands is unchanged (see §6).
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental information

- **Exposures that precipitate attacks.** Fasting, cold, physical exertion, fatigue and illness (PMID 20547126). Restraint stress precipitates attacks in mice (PMID 42821339).
- **TRPA1 agonists as experimental triggers.** TRPA1 is the receptor for electrophilic irritants such as mustard oil (allyl isothiocyanate), garlic compounds and acrolein. TRPA1 is "the sole target through which mustard oil and garlic activate primary afferent nociceptors" (Bautista et al., *Cell* 2006, **PMID 16564016**). In FEPS1 mice, subthreshold TRPA1 agonists caused mechanical allodynia (PMID 42821339). In patients, 50% mustard oil was used experimentally in QST (PMID 20547126).
- **Infectious agents.** Not applicable. Illness is listed only as a contributing trigger.
- **Suggested ChEBI labels:** allyl isothiocyanate; cinnamaldehyde; 4-hydroxynonenal; acrolein; HC-030031.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous germline *TRPA1* c.2564A>G (p.N855S) variant in the S4 segment **leads to** a channel that does not change ligand binding but **results in** about a 5-fold larger inward current at negative potentials. The current was 5.4-fold larger at −100 mV and more than 4-fold larger at −70 mV, while current at +100 mV was unchanged. The half-activation voltage (V½) shifted from +58.0 to +1.7 mV (PMID 20547126; demonstrated in HEK293 cells).
   - *Structural basis (in vitro and computational):* inter-subunit salt bridges in the S4–S5 region (E854–K868) "stabiliz[e] the conformations" of the gating machinery. N855S is proposed to stabilize the open state (Zíma et al., *Neuropharmacology* 2015, **PMID 25724085**).
   - *Discrepant finding:* Boukalova 2014 says N855S "increases chemical sensitivity of TRPA1, but leaves the voltage sensitivity unchanged" (PMID 24564660). This conflicts with the original finding and should be noted as an unresolved point.
2. Cooling **amplifies** the gain of function. At 12 °C the mutant V½ moved to +4.0 mV, compared with +62.7 mV for wild type (PMID 20547126). This **is thought to make** cold a trigger (inferred).
3. Fasting, cold or stress **lead to** more ROS and 4-HNE (an endogenous TRPA1 agonist) in peripheral nerve, shown in mice (PMID 42821339). Whether this happens in human attacks is inferred.
4. The branch point:
   - **4a. Neuronal arm.** Mutant TRPA1 in nociceptive sensory neurons **mediates acute nociceptive responses** (mouse; PMID 42821339).
   - **4b. Schwann cell arm.** Mutant TRPA1 in Schwann cells "drives mechanical allodynia induced by subthreshold TRPA1 agonists," and by fasting, cold and stress, through ROS/4-HNE signalling (mouse; PMID 42821339).
5. Nociceptor activation **leads to** neurogenic inflammation, inferred from the larger mustard-oil flare in patients. It also **leads to** central sensitization, seen as larger areas of secondary punctate hyperalgesia (human QST; the authors' interpretation in PMID 20547126).
6. These changes **result in** episodic, debilitating upper-body pain with autonomic features (tachycardia, sweating, pallor, perioral cyanosis, dyspnea). How the pain becomes autonomic and why it localizes to the upper body is **not explained** (the authors call the initial trigger "unknown").

**Checklist items**

- **Protein dysfunction.** Gain-of-function ion channel defect (a channelopathy). Mutant and wild-type channels are both blocked by HC-030031 (PMID 20547126).
- **Molecular pathways.** TRP-channel-mediated cation and Ca²⁺ influx; oxidative stress and lipid peroxidation (4-HNE) signalling; neuropeptide release in neurogenic inflammation (inferred).
- **Immune involvement.** Limited to neurogenic inflammation. There is no evidence of autoimmunity.
- **Tissue damage.** None documented. The condition is a functional disorder.
- **Molecular profiling, omics, single-cell, CRISPR screens.** No FEPS1-specific datasets were found.
- **Suggested GO biological process labels:** detection of chemical stimulus involved in sensory perception of pain; sensory perception of pain; response to cold; calcium ion transmembrane transport; cellular response to reactive oxygen species; neurogenic inflammatory response.
- **Suggested CL labels:** nociceptor / peripheral sensory neuron (DRG neuron); Schwann cell.

## 7. Anatomical structures affected

- **Organ level.** Peripheral nervous system (primary). The cardiovascular and respiratory systems show secondary autonomic signs during attacks.
- **Tissue and cell level.**
  - Dorsal root ganglion nociceptors (peptidergic C-fibres; inferred from TRPA1 biology).
  - Schwann cells of the sciatic nerve in mice (PMID 42821339).
  - Skin, as the site of the QST flare.
- **Subcellular level.** Plasma membrane, as an ion channel complex (homotetramer). Suggested GO cellular component labels: plasma membrane; cation channel complex.
- **Localization.** Upper body: chest, arms and shoulders (UBERON labels: upper body region / thoracic region / upper limb). Body-site detail beyond "upper body" comes from the supplement and was not retrieved. Laterality has not been reported; the description implies bilateral or diffuse pain.

## 8. Temporal development

- **Onset.** Infancy (PMID 20547126). Each attack starts acutely after a prodrome.
- **Course.** Episodic and lifelong. Attacks last about 1.5 h, with full recovery between them. No disease stages are defined.
- **Remission.** Spontaneous after each attack. Eating and rest can abort the prodrome. FEPS in general may lessen with age (PMID 36051609); this is not confirmed for FEPS1.
- **Critical periods.** Possibly the prodrome, when rest and eating can abort an attack.

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant.
- **Penetrance.** "This mutation is highly penetrant," with "complete segregation of the mutation with the clinical syndrome" (PMID 20547126).
- **Expressivity, anticipation, mosaicism, consanguinity.** Not reported.
- **Epidemiology.** Ultra-rare: one published family of 21 affected individuals. The authors were not aware of other reports of the syndrome. No prevalence or incidence estimate exists; Orphanet was not reachable.
- **Population.** Colombia (Antioquia region per the author affiliations). A founder effect is plausible but not demonstrated. Sex ratio and carrier frequency have not been reported.

## 10. Diagnostics

- **Genetic testing.** Targeted *TRPA1* sequencing in a family with a known variant. Otherwise a pain-syndrome or channelopathy gene panel with *TRPA1*, *SCN9A*, *SCN10A* and *SCN11A* (Genomics England PanelApp "Pain syndromes" includes *TRPA1*), or exome or genome sequencing. Genome sequencing in the UK extreme-pain cohort found medically actionable variants in 12% of participants (PMID 36895957). Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant.
- **Clinical tests.** No laboratory biomarker exists. The neurological exam is normal between attacks. Research QST may show enhanced secondary punctate hyperalgesia after mustard oil (PMID 20547126).
- **Diagnostic criteria.** None are specific to FEPS1. Noguchi et al. 2024 (*Int J Mol Sci*, **PMID 38999942**) proposed clinical diagnostic criteria for FEPS based on Japanese *SCN11A/SCN10A/SCN9A* cases (64 of 212 patients carried P/LP variants). These criteria were not developed for *TRPA1*.
- **Differential diagnosis:**
  - FEPS2–4, where pain is mostly in the lower limbs or distal extremities (PMID 36051609)
  - Inherited erythromelalgia and paroxysmal extreme pain disorder (*SCN9A*)
  - CRAMPT syndrome (*TRPA1* R919\*, PMID 37208332)
  - Fabry disease, which also features episodic pain through an HSP–TRPA1 axis (Enders et al., *Pain* 2026, PMID 41037435)
  - Cardiac causes of chest pain and autonomic symptoms
  - Acute porphyrias
  - Small-fiber neuropathy
- **Screening.** Cascade testing of relatives is the only screening approach. There is no newborn or population screening.

## 11. Outcome and prognosis

There are no mortality or survival data. Nothing suggests reduced life expectancy, but this has not been studied. Morbidity comes from recurrent incapacitating attacks and post-attack exhaustion. No QoL instruments or prognostic biomarkers have been studied.

## 12. Treatment

- **No proven therapy.** The authors proposed that "TRPA1 antagonists inhibit the mutant channel, promising a useful therapy for this disorder" (PMID 20547126). This is based on HC-030031 blocking the channel in vitro; no patient has been studied.
- **Behavioural management.** Avoid fasting, cold and overexertion. Eat and rest at the prodrome (PMID 20547126). NCIT labels: Lifestyle modification; Dietary intervention.
- **TRPA1 antagonists in clinical development (not tested in FEPS):**
  - **GRC 17536** in painful diabetic neuropathy (NCT01726413). It showed efficacy only in an exploratory subgroup.
  - **LY3526318** (Lilly). "Adverse events were transient and mild across all phase 1 studies" (Broad et al., *Pain* 2025, PMID 40258136). In the phase 2 proof-of-concept study in 3 chronic pain states there was no significant difference from placebo at week 4, and there was "a potential drug-induced hepatotoxic effect posing a risk for clinical development" (Mellado Lagarde et al., *Pain* 2024, PMID 39679712). The drug blocked the cinnamaldehyde-evoked increase in dermal blood flow in humans (Bamps et al., *Clin Pharmacol Ther* 2023, PMID 37562824).
  - A 2026 meta-analysis found that TRPA1 antagonist effects in painful diabetic neuropathy "did not differ significantly from those of the control" (PMID 42417183).
- **Antioxidants.** These were effective in FEPS1 mice (PMID 42821339; the agent is not named in the abstract). They are preclinical only.
- **Gene, cell, RNA and immune therapies, and pharmacogenomics.** None exist for FEPS1.
- **Suggested NCIT labels:** TRPA1 antagonist (investigational); Analgesic agent; Antioxidant; Genetic counseling.

## 13. Prevention

- **Primary prevention.** Not applicable beyond reproductive options.
- **Secondary and tertiary prevention.** Avoid triggers (fasting, cold, exertion) and intervene early at the prodrome.
- **Genetic counseling.** Each child of an affected person has a 50% risk, and penetrance is high. Prenatal or preimplantation testing is technically possible once the familial variant is known. There are no vaccines, prophylactic drugs or public-health measures.

## 14. Other species and natural disease

- No naturally occurring TRPA1-linked episodic pain disease has been reported in animals; OMIA was not queried successfully.
- *TRPA1* is conserved across vertebrates and invertebrates. Its electrophile-sensing function is conserved (PMID 16564016). Human and mouse channels differ in voltage and temperature tuning ("Human and mouse TRPA1 are heat and cold sensors differentially tuned by voltage," Sinica et al., *Cells* 2019, PMID 31878344), and species-specific pharmacology underlies HC-030031 binding (Gupta et al., *Sci Rep* 2016, PM

Continuing from where the report was cut off:

## 14. Other species and natural disease (continued)

- **Orthologs.** *TRPA1* is conserved across vertebrates and invertebrates; the mouse ortholog is *Trpa1*. Human and mouse channels are tuned differently for voltage and temperature (Sinica et al., *Cells* 2019, PMID 31878344).
- **Natural disease.** No naturally occurring TRPA1-linked episodic pain disorder in companion animals or wildlife was retrieved (OMIA could not be queried this session).
- **Zoonotic potential.** Not applicable — this is a Mendelian channelopathy.

## 15. Model organisms

- **FEPS1-specific mouse models.** Marini et al. 2026 (*J Clin Invest*, PMID 42821339) built mice expressing mutant TRPA1 selectively in Schwann cells or in sensory neurons, "using CRISPR-based and Cre-loxP strategies." The abstract does not name whether N855S was knocked in, nor the specific Cre drivers or antioxidant agent; the open-access full text (PMC13767637) would confirm these. **Phenotype recapitulation:** attacks were reproduced by fasting, cold and restraint stress, with mechanical allodynia, and were linked to raised ROS and 4-HNE in sciatic nerve and "attenuated by antioxidant treatment." This is the closest model of the human disease and dissects the neuronal vs Schwann-cell contributions.
- **General *Trpa1* knockout mice** (not FEPS models): Kwan et al. 2006 (*Neuron*, PMID 16630838) — "Knockout mice display behavioral deficits in response to mustard oil, to cold"; Bautista et al. 2006 (*Cell*, PMID 16564016) — TRPA1 is "the sole target through which mustard oil and garlic activate primary afferent nociceptors." These establish TRPA1's role in nociception but do not model the gain-of-function disease.
- **Heterologous expression.** HEK293 cells were used for the defining electrophysiology (PMID 20547126) and for structural/patch-clamp work (PMID 25724085).
- **Resources.** MGI (OMIM:615040) and IMPC were not reachable this session, so specific allele/strain IDs are not listed.

---

## Key evidence summary

| Claim | Evidence | Type |
|---|---|---|
| N855S in TRPA1 S4 causes AD FEPS1 | Kremeyer, *Neuron* 2010, PMID 20547126 | Human clinical + in vitro |
| ~5-fold increased inward current at negative potentials, V½ shift | PMID 20547126 | In vitro |
| Cold amplifies the gain of function | PMID 20547126 | In vitro |
| Inter-subunit salt bridges stabilize open state | Zíma, *Neuropharmacology* 2015, PMID 25724085 | Computational + in vitro |
| N855S increases chemical but not voltage sensitivity (conflicting) | Boukalova, *Physiol Res* 2014, PMID 24564660 | Review/in vitro |
| Neuronal vs Schwann-cell TRPA1; ROS/4-HNE; antioxidant rescue | Marini, *J Clin Invest* 2026, PMID 42821339 | Mouse |
| Four FEPS subtypes, all GoF cation channels | Shen, *J Pain Res* 2022, PMID 36051609 | Review |
| TRPA1 p.Ala172Val in episodic somatic pain, GoF | Themistocleous, *Brain Commun* 2023, PMID 36895957 | Human |
| R919* truncation (CRAMPT), hyperactivation | Bali, *Nat Commun* 2023, PMID 37208332 | Human + in vitro |
| LY3526318 phase 2: no benefit vs placebo, hepatotoxicity signal | Mellado Lagarde, *Pain* 2024, PMID 39679712 | Clinical trial |

## Gaps / not available

- No verified gnomAD allele frequency, carrier frequency, prevalence/incidence, or sex ratio for FEPS1.
- Supplementary per-phenotype frequencies (Tables S1–S4 of PMID 20547126) were not retrieved.
- No formal ACMG/ClinGen curation of N855S located; ClinVar 39602 is a single 0-star literature submission, and automated tools call it VUS.
- KEGG H01391, HGNC, MGI, and Orphanet pages were blocked by the proxy; identifiers from those were taken from MONDO cross-references and NCBI Gene instead.
- The 2026 mouse paper's construction details (knock-in status, Cre drivers, antioxidant agent, NOX involvement) are in the full text, not the abstract.

**Primary sources:** [Kremeyer 2010 PMC4769261](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4769261/) · [PMID 20547126](https://www.pubmed.gov/20547126/) · [MONDO:0014021 (EBI OLS)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014021) · [NCBI Gene 8989](https://www.ncbi.nlm.nih.gov/gene/8989) · [GeneBe rs398123010](https://genebe.net/variant/hg38/rs398123010) · [UniProt VAR_069737](https://web.expasy.org/variant_pages/VAR_069737.html) · [KEGG H01391](https://www.kegg.jp/entry/H01391) · [Bali 2023 Nat Commun](https://www.nature.com/articles/s41467-023-38542-1).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 16 |
| Off topic | 0 |

18 of 20 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014021` (5 mentions) - the report calls it "EBI OLS"; MONDO calls it **familial episodic pain syndrome with predominantly upper body involvement**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `OMIMPS`, `Orphanet`, `ORPHA`.