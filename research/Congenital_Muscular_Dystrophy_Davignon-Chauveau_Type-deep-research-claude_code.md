---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T23:08:50.203092'
end_time: '2026-12-02T23:14:26.714473'
duration_seconds: 336.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Muscular Dystrophy, Davignon-Chauveau Type
  mondo_id: MONDO:0014896
  category: Mendelian
  causal_genes: TRIP4
  omim_id: OMIM:617066
  synonyms: MDCDC; muscular dystrophy, congenital, Davignon-Chauveau type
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
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 0.9667570449999999
  session_id: 91fbcfd1-c8cf-414e-96ce-47e4b6190c33
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 35
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 13
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014896
    reported_labels:
    - MONDO
    ontology_label: congenital muscular dystrophy-respiratory failure-skin abnormalities-joint
      hyperlaxity syndrome
  unresolvable_prefixes:
  - EXT_ID
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Muscular Dystrophy, Davignon-Chauveau Type
- **MONDO ID:** MONDO:0014896 (if available)
- **Causal gene(s):** TRIP4
- **OMIM:** OMIM:617066
- **Synonyms:** MDCDC; muscular dystrophy, congenital, Davignon-Chauveau type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Muscular Dystrophy, Davignon-Chauveau Type** covering all of the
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

I've confirmed the four key TRIP4 papers. Now I'm checking the remaining PMIDs, the later case reports, and the database identifiers.

Quotes below are from the abstracts already fetched. None of the abstracts gives an HGVS variant name, so none is reported.

**PMID 27008887** (Davignon et al., Hum Mol Genet 2016)
- Phenotype: "neonatal-onset muscle weakness predominantly involving axial muscles, life-threatening respiratory failure"
- Mutation: "identified a homozygous nonsense mutation in TRIP4 encoding Activating Signal Cointegrator-1 (ASC-1)"
- mRNA and protein: "This mutation resulted in TRIP4 mRNA decay to around 10% of control levels"
- Myotube size: "led to a significant reduction in myotube diameter ex vivo and in vitro"
- Conclusion (not included, to stay within five quotes): "suggest defects in myotube growth as a novel myopathic mechanism." The same abstract also says "absence of detectable protein in patient cells."

**PMID 26924529** (Knierim et al., Am J Hum Genet 2016)
- Variants: "We identified homozygous and compound-heterozygous nonsense and frameshift TRIP4 and ASCC1 mutations"
- Patient count: "to search for pathogenic mutations in four families"
- Phenotype: "Affected individuals presented with prenatal-onset spinal muscular atrophy (SMA), multiple congenital contractures"
- Interaction partner: "Immunoprecipitation of the ASC-1 complex consistently copurified cysteine and glycine rich protein 1 (CSRP1)"
- Conclusion: "can result in a clinical syndrome affecting the neuromuscular system."
- Individual variant names and per-patient counts are not in the abstract.

**PMID 35690317** (Marais et al., Eur J Med Genet 2022)
- Variants and genes: "Bi-allelic variants in TRIP4 and ASCC1, two genes that encode members of the tetrameric coregulator ASC-1"
- Phenotype and cohort: "associated with congenital bone fractures, hypotonia, and muscular dystrophy in a total of 22 unrelated families"
- New patients: "we identified six new patients with pathogenic homozygous variants in either TRIP4 (n = 4, two novel variants)"
- Comparison: "ASCC1-related disease has a more severe phenotype compared to TRIP4-related disorder"
- Survival and fractures: "higher incidence of perinatal bone fractures and shorter survival"
- No mechanistic findings are reported in this abstract.

**PMID 34075209** (Töpf et al., Eur J Hum Genet 2021)
- Phenotype: "Recessive variants in the TRIP4 gene have been associated with spinal muscular atrophy with bone fractures"
- Case: "Here we present the diagnostic journey of a patient with cerebellar hypoplasia and spinal muscular atrophy (PCH1)"
- Mutation: "resulted in the identification of a homozygous stop-gain variant in the TRIP4 gene"
- Mechanism: "Proteomic profile of the patient's fibroblasts showed altered RNA-processing and impaired exosome activity"
- Conclusion: "further strengthening the link of this characteristic phenotype with altered RNA metabolism."

**PMID 38143368** (Frongia et al., J Neuromuscul Dis 2024)
- Variant: "We present a novel pathogenic TRIP4 variant in two siblings with severe phenotype and mixed sensory-motor polyneuropathy." The record gives no HGVS name for the variant.
- Siblings: two siblings with a severe phenotype and mixed sensory-motor polyneuropathy. The abstract does not describe anything else about them.
- Background: "Pathogenic variants in the TRIP4 and ASCC1 genes, encoding the ASC-1 and ASCC1 subunits"
- Novelty: "sensory-motor polyneuropathy is so-far unreported"
- The record's keywords include "Hypotonia," but the abstract does not mention it. The record has no mechanistic findings.
- The HGVS name and detailed sibling features are probably in the full text at PMC10789366, which I did not fetch.

**Pages read:** https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38143368%20AND%20SRC:MED&resultType=core&format=json

**Interpretation:** This report covers MONDO:0014896 / OMIM 617066, the congenital muscular dystrophy (or congenital myopathy) caused by biallelic **TRIP4** variants. The allelic spinal muscular atrophy (SMA)-like disorder, SMABF1 (OMIM 616866), is discussed only where it bears on the spectrum of TRIP4 disease.

**Limits on evidence:** PubMed, PMC, HAL and the publisher pages blocked automated access. Most primary data therefore come from two sources: the full text of Villar-Quiles et al. 2019/2020 (PMC6980348), and Europe PMC abstract records. Abstract quotes are capped at about 125 characters. I could not retrieve an Orphanet code, ICD-10/11 code, MeSH term or HGNC ID, so none are given. Under the no-unretrieved-identifiers rule, HPO, GO, CL, UBERON and NCIT terms are given as **labels only**. Their IDs must be looked up before the knowledge-base entry is filled in.

---

# Congenital Muscular Dystrophy, Davignon-Chauveau Type (MDCDC; TRIP4-related / "ASC-1-related" myopathy)

## 1. Disease Information

**Overview.** MDCDC is an autosomal recessive congenital muscle disease. It is caused by biallelic loss-of-function variants in ***TRIP4***, which encodes ASC-1 (Activating Signal Cointegrator-1). ASC-1 is a subunit of the nuclear ASC-1 transcriptional co-regulator complex.

- **First description** (Davignon et al., 2016, Hum Mol Genet, PMID 27008887, doi:10.1093/hmg/ddw033): a consanguineous family with "neonatal-onset muscle weakness predominantly involving axial muscles, life-threatening respiratory failure." The family carried "a homozygous nonsense mutation in TRIP4 encoding Activating Signal Cointegrator-1 (ASC-1)."
- **Expanded spectrum** (Villar-Quiles et al., Ann Neurol 2020;87(2):217–232, PMID 31794073, PMC6980348): "The clinical phenotype was purely myopathic, ranging from lethal neonatal to mild ambulatory adult patients."

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| OMIM (phenotype) | 617066, "Muscular dystrophy, congenital, Davignon-Chauveau type" | Confirmed via Genomics England PanelApp ([link](https://panelapp.genomicsengland.co.uk/panels/225/gene/TRIP4)), where one entry flags the association with "?" |
| OMIM (gene, TRIP4) | 604501 | Confirmed via PanelApp |
| MONDO | MONDO:0014896 | Given in the template; not independently re-verified |
| Allelic disorder | SMABF1, OMIM 616866 (TRIP4); SMABF2, OMIM 616867 (ASCC1, OMIM 614215) | Confirmed via MedGen / GARD ([GARD](https://rarediseases.info.nih.gov/diseases/4947/spinal-muscular-atrophy-with-congenital-bone-fractures-1)) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved | — |

**Synonyms:** MDCDC; muscular dystrophy, congenital, Davignon-Chauveau type; TRIP4-related congenital myopathy; "ASC-1-related myopathy" (Frongia et al. 2024, PMID 38143368).

- Despite the "muscular dystrophy" label, later histology is mostly congenital-myopathy-like (Section 10).

**Source of evidence:** Aggregated case reports and small case series, about 20 families in total for TRIP4 and ASCC1 combined. There are no registries and no data derived from electronic health records.

## 2. Etiology

**Causal factor.** The cause is genetic: biallelic germline TRIP4 loss-of-function variants.

- In the Villar-Quiles series, "All mutations caused ASC-1 protein depletion."
- In the index family, the variant "resulted in TRIP4 mRNA decay to around 10% of control levels," with "absence of detectable protein in patient cells" (PMID 27008887).

**Genetic risk factors**
- Homozygosity or compound heterozygosity for TRIP4 null alleles.
- Consanguinity: present in 3 of 5 new families (A, C, E) in Villar-Quiles 2020 and in the original family.

**Modifier genes**
- None established.
- One mildly affected adult with cardiomyopathy (patient E-II.4) also carried a heterozygous *TTN* frameshift, c.6379_6380del. An asymptomatic sister carried the same variant. Its modifying role is unproven, and this detail comes from an extracted summary of PMC6980348 rather than a verbatim quote, so it should be verified.

**Environmental and protective factors and gene–environment interactions:** None reported. CTD and GWAS sources were not applicable or not found.

## 3. Phenotypes

Frequencies below come from the Villar-Quiles 2020 series: 10 patients (6 new and 4 from the original family F, the 4th not re-examined for every feature), ages 7–63 years, unless stated otherwise.

| Phenotype | Suggested HPO label | Onset | Frequency / detail | Source |
|---|---|---|---|---|
| Neonatal hypotonia and/or delayed motor milestones | Neonatal hypotonia; Delayed gross motor development | Neonatal or infantile | Most patients. Family B presented instead with late walking and a waddling gait; E-II.4 had difficulty running in adolescence | PMC6980348 |
| Axial and proximal weakness and amyotrophy | Axial muscle weakness; Proximal muscle weakness; Skeletal muscle atrophy | Congenital | "predominantly axial and proximal (3–4/5, MRC)"; distal strength relatively spared; stable or slowly progressive | PMC6980348 |
| Respiratory failure / restrictive lung disease | Respiratory insufficiency; Restrictive ventilatory defect | Childhood | "present in 9 of the 10 patients since childhood"; 5 needed chronic ventilation; FVC 35–80% | PMC6980348 |
| Early-onset progressive scoliosis | Scoliosis | Childhood | In all survivors beyond childhood except the mildest patient | PMC6980348 |
| Rigid spine | Rigid spine | Childhood | 5 patients | PMC6980348 |
| Thoracic deformity | Pectus excavatum; Flat thorax (verify HPO label) | — | 5 patients | PMC6980348 |
| Joint contractures (Achilles, elbows), without arthrogryposis | Achilles tendon contracture; Elbow flexion contracture | — | 5 patients | PMC6980348 |
| Generalized joint hyperlaxity | Joint hypermobility | — | 5 patients | PMC6980348 |
| Skin involvement | Hyperextensible skin; Follicular hyperkeratosis; Xerosis | — | 7 patients; no keloids | PMC6980348 |
| Facial dysmorphism | Flat face; Retrognathia; Short neck / thick neck | — | Several patients | PMC6980348 |
| Hyporeflexia / areflexia | Hyporeflexia; Areflexia | — | "universally diminished or absent" | PMC6980348 |
| Ophthalmoparesis / ophthalmoplegia | Ophthalmoparesis | Infancy | 1–2 patients (ophthalmoplegia in the most severe case); no ptosis | PMC6980348 |
| Dilated cardiomyopathy | Dilated cardiomyopathy | Adult (3rd–5th decade) | 2/10. E-II.4 had LVEF 25% and an ICD; no childhood cardiomyopathy | PMC6980348 |
| Normal or mildly raised CK | Elevated circulating creatine kinase concentration | — | "normal or mildly elevated (<3xN) in all patients" | PMC6980348 |
| Myopathic EMG | EMG: myopathic abnormalities | — | No denervation | PMC6980348 |
| Mixed sensory-motor polyneuropathy (novel) | Sensorimotor neuropathy (verify HPO label) | — | 2 siblings: "sensory-motor polyneuropathy is so-far unreported" | PMID 38143368 |
| Allelic SMABF1-type features: prenatal SMA, arthrogryposis, congenital fractures, respiratory distress; cerebellar hypoplasia in one case | Arthrogryposis multiplex congenita; Congenital bone fractures (verify HPO label); Cerebellar hypoplasia; Decreased fetal movement | Prenatal | 3 families in Knierim 2016; 1 PCH1-like case in Töpf 2021 | PMID 26924529; PMID 34075209 |

**Additional notes**
- Cognition was normal. There was "No intellectual disability or CNS signs" in the novel myopathic patients (PMC6980348).
- A 2017 Neuropediatrics abstract described a 15-month-old boy with homozygous p.Glu423* (as given in the source abstract). He had severe congenital weakness, ventilator dependency, cardiomyopathy and normal cognition ([Thieme](https://thieme-connect.com/products/ejournals/abstract/10.1055/s-0037-1602929)). This is conference-abstract evidence only; no PMID was retrieved.

**Quality of life:** No EQ-5D, SF-36 or other quality-of-life studies were found. The main impact comes from ventilator dependence, scoliosis and loss of ambulation in severe cases. All adult patients in the series "can walk outdoors without support at ages 23–63 years."

## 4. Genetic / Molecular Information

**Gene.** *TRIP4* (thyroid hormone receptor interactor 4), also called ASC-1. Location 15q22.31; NCBI Gene 9325; OMIM 604501 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/9325)). HGNC ID was not retrieved.

**Variants reported (germline; all biallelic)**

| Variant (as published) | Type | Phenotype | Source |
|---|---|---|---|
| c.890G>A p.Trp297*, homozygous (Family F) | Nonsense; NMD (mRNA about 10%) | Severe congenital MDCDC | PMID 27008887; PMC6980348 |
| c.141_142delAT p.Tyr48fs*3, homozygous | Frameshift | Myopathy | PMC6980348 |
| c.534C>G p.His178Gln + c.1544_1547delACTG p.Asp515fs*34 | Missense + frameshift | Mild ambulatory | PMC6980348 |
| c.1065delC p.Ile356fs*6, homozygous | Frameshift | Lethal neonatal (died at 8 months) | PMC6980348 |
| c.55_56insCT p.Gln19fs*47 + c.1197delA p.Ser399fs*12 | Frameshift ×2 | Adult myopathy | PMC6980348 |
| Homozygous deletion of exons 8–9 | Intragenic deletion (structural) | Mild adult with DCM | PMC6980348 |
| TRIP4 intragenic deletion (details not retrieved) | Structural | Congenital myopathy | Decio et al., Neurol Sci 2024;45:819–823, PMID 37792112 |
| p.(Arg254*), homozygous | Nonsense | SMABF1 (Knierim families); PCH1-like phenotype | PMID 34075209 |
| Novel TRIP4 variant (HGVS not retrieved) | — | Myopathy + polyneuropathy | PMID 38143368 |
| 2 novel TRIP4 variants among 4 TRIP4 patients | — | Neuromuscular disease | PMID 35690317 |

**Classification and frequency data:** ClinVar classifications and gnomAD frequencies were not retrieved.

**Functional consequence:** Loss of function in every case. All mutations led to ASC-1 protein depletion, with no evidence of gain of function or dominant-negative effects.

**Somatic, epigenetic and chromosomal data:** All variants are germline. No epigenetic data were found. No chromosomal abnormalities are reported apart from the intragenic deletions above.

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are known. These categories do not apply to this monogenic disease.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic TRIP4 truncating variants or intragenic deletions **lead to** nonsense-mediated mRNA decay or truncated transcripts. Shown in patient cells: mRNA about 10% of control (PMID 27008887).
2. This **results in** absence of ASC-1 protein in fibroblasts and muscle ("All mutations caused ASC-1 protein depletion," PMC6980348).
3. Loss of ASC-1 **leads to** a defective ASC-1 transcriptional co-regulator complex.
   - The complex consists of TRIP4 with ASCC1, ASCC2 and ASCC3; TRIP4 docks on ASCC3 through a zinc finger (Nat Commun 2023, [s41467-023-37528-3](https://www.nature.com/articles/s41467-023-37528-3); PMID not retrieved).
   - ASC-1 binds SRF and other transcription factors (Villar-Quiles introduction, PMC6980348).
   - The complex "consistently copurified cysteine and glycine rich protein 1 (CSRP1)" (PMID 26924529).
   - Which specific downstream genes are altered in muscle is *inferred*, not fully demonstrated.
4. **Branch A, myogenic cells (demonstrated in vitro and ex vivo).**
   - ASC-1 deficiency causes "accelerated proliferation, altered expression of cell cycle proteins and/or shortening of the G0/G1 cell cycle phase leading to cell size reduction" (PMC6980348).
   - This was shown by C2C12 knockdown, in patient fibroblasts and in patient muscle. Changes included cyclin D1, cyclin D3 and p21, with rescue by wild-type TRIP4; these specifics come from the extracted summary.
   - In parallel, ASC-1 loss "led to a significant reduction in myotube diameter ex vivo and in vitro" (PMID 27008887). The authors propose "defects in myotube growth as a novel myopathic mechanism."
5. **Branch B, motor neurons and RNA metabolism (allelic SMA-like spectrum).**
   - Zebrafish trip4 knockdown disrupts α-motoneuron outgrowth, myotome and neuromuscular-junction formation (PMID 26924529).
   - Patient fibroblasts show "altered RNA-processing and impaired exosome activity" (PMID 34075209).
   - The ASCC complex's role in RNA quality control is linked to this phenotype; its role in the purely myopathic form is *inferred*.
6. Small, hypotrophic fibers with congenital-myopathy lesions (minicores, rods, caps, central nuclei) and mild endomysial fibrosis **lead to** congenital axial and proximal weakness.
7. Weakness of axial and respiratory muscles **results in**:
   - restrictive respiratory failure;
   - progressive scoliosis and rigid spine;
   - in some adults, dilated cardiomyopathy (mechanism not studied).

**Checklist summary**
- **Pathways:** Transcriptional co-regulation (nuclear receptors, SRF); G1/S cell-cycle control (cyclin D–p21–pRb); RNA processing / exosome-associated quality control.
- **Not observed or not studied:** immune involvement, primary metabolic defects, transcriptomics, single-cell and multi-omics data.

**Suggested GO labels (IDs to be looked up)**
- Biological process: skeletal muscle cell differentiation; myotube differentiation; regulation of G1/S transition of mitotic cell cycle; regulation of transcription by RNA polymerase II; motor neuron axon guidance.
- Cellular component: nucleus; transcription regulator complex.

**Suggested CL labels:** myoblast; skeletal muscle myotube / skeletal muscle fiber; fibroblast; motor neuron.

## 7. Anatomical Structures Affected

- **Primary organ/tissue:** Skeletal muscle, with axial, proximal limb and respiratory muscles predominating, including the diaphragm.
  - MRI pattern: posterior thigh, glutei, iliopsoas and adductor longus involved; gracilis, sartorius and semitendinosus relatively spared; paravertebral fatty infiltration (PMC6980348).
- **Secondary involvement:**
  - Spine (scoliosis, rigid spine) and thoracic cage.
  - Heart (adult dilated cardiomyopathy).
  - Skin (hyperelasticity, follicular hyperkeratosis, xerosis).
  - Joints (hyperlaxity and contractures).
  - Peripheral nerve (one sibling pair).
  - In the allelic SMA-like spectrum: spinal cord anterior horn, cerebellum and bone (fractures).
- **Tissue:** Skeletal muscle tissue and endomysium (fibrosis).
- **Subcellular:** Nucleus, where the ASC-1 complex acts as a transcriptional coactivator.
- **Laterality:** Bilateral and symmetric.
- **Suggested UBERON labels:** skeletal muscle tissue; diaphragm; paravertebral muscles (verify label); gluteus maximus; adductor longus; vertebral column; heart; skin of body.

## 8. Temporal Development

- **Onset:** Congenital or neonatal in most patients. Some present in childhood with delayed walking, and one patient in adolescence (PMC6980348). The allelic SMABF1 form begins prenatally (PMID 26924529).
- **Progression:** Weakness is stable or slowly progressive. Scoliosis and respiratory insufficiency progress in childhood, and cardiomyopathy appears in the 3rd–5th decade.
- **Course:** Lifelong. There are no remissions and no formal staging.
- **Critical periods:** Infancy, when respiratory failure caused deaths at 8 and 16 months, and the childhood growth period, when scoliosis develops.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive ("BIALLELIC" per PanelApp; all pedigrees recessive in PMC6980348).
- **Expressivity:** Highly variable, from lethal neonatal disease to an ambulant 63-year-old. Heterozygous carriers are asymptomatic.
- **Penetrance, anticipation, mosaicism:** Penetrance data are not available. No anticipation or germline mosaicism has been reported.
- **Founder effect:** Possible for p.Arg254*. It was found in Knierim families from Kosovo and Albania (PanelApp summary of PMID 26924529) and again in Töpf 2021. This is not formally established.
- **Consanguinity:** A frequent feature of affected families.
- **Prevalence:** Unknown; ultra-rare.
  - Marais 2022 counted ASC-1 complex disease (TRIP4 plus ASCC1) "in a total of 22 unrelated families" (PMID 35690317).
  - Frongia 2024 cited 12 families with ASC-1-related myopathy and 4 with an SMA-like phenotype.
- **Sex ratio:** About equal. In Villar-Quiles, 2 females and 4 males among the new patients.
- **Carrier frequency:** Not retrieved.

## 10. Diagnostics

**Laboratory tests:** CK normal or under 3× the upper limit.

**Electrophysiology:**
- EMG is myopathic without denervation.
- Nerve conduction is normal in most patients, but polyneuropathy has been described (PMID 38143368).

**Muscle biopsy:** "multiminicores, nemaline rods, cytoplasmic bodies, caps, central nuclei, rimmed fibers and/or mild endomysial fibrosis" (PMC6980348).
- Type 1 fiber predominance was marked: 95–99% in individual patients (summary-derived).
- ASC-1 immunoblotting of muscle or fibroblasts shows absent protein, which supports diagnosis.

**Imaging:** Muscle MRI pattern as described in Section 7.

**Functional and cardiac monitoring:** Pulmonary function tests (FVC, sleep studies) and echocardiography or ECG.

**Genetic testing:**
- *TRIP4* is a Green-rated gene on the Genomics England "Congenital myopathy" and "Paediatric motor neuronopathies" panels.
- Recommended approach: exome or genome sequencing, or a neuromuscular panel, including CNV analysis, because intragenic deletions occur (exons 8–9; PMID 37792112).
- Reanalysis matters. In Töpf 2021 the initial exome was negative and Solve-RD reanalysis found the variant (PMID 34075209).
- Karyotype, FISH, mtDNA and repeat-expansion tests have no role.

**Omics-based diagnostics:** Fibroblast proteomics supported pathogenicity in Töpf 2021.

**Differential diagnosis**
- SEPN1/SELENON-related rigid spine myopathy: overlaps on rigid spine, scoliosis, early respiratory failure and minicores.
- RYR1 and other core myopathies.
- Nemaline myopathies.
- Collagen VI–related dystrophy (overlap on skin changes and hyperlaxity).
- LMNA congenital muscular dystrophy (overlap on cardiomyopathy).
- SMA (SMN1) and ASCC1-related SMABF2, which has more fractures and shorter survival (PMID 35690317).

**Screening and criteria:** No formal diagnostic criteria exist. There is no newborn screening. Cascade carrier testing is possible within families.

## 11. Outcome / Prognosis

- **Mortality:** Driven by respiratory failure in infancy.
  - Deaths at 8 months (patient C-III.7) and 16 months (patient F-II.5).
  - Further sibling deaths in the first year of life and at 5 years were not genetically confirmed (PMC6980348).
- **Survival into adulthood:** Patients have survived to ages 23–63. Survival rates and life expectancy have not been quantified.
- **Morbidity:** Chronic ventilation in 5 of 10 patients, progressive scoliosis, failure to walk in the most severe family, and late dilated cardiomyopathy (LVEF 25% with an ICD in one patient).
- **Prognostic factors:** Neonatal respiratory failure and ophthalmoplegia occurred in the lethal cases. No genotype–phenotype correlation has been established, though the missense-containing compound heterozygote (family B) was milder.
- **Allelic comparison:** ASCC1 disease is more severe than TRIP4 disease (PMID 35690317).

## 12. Treatment

No disease-specific therapy, gene therapy or clinical trial exists. No NCT entries were found. Care is supportive and extrapolated from general congenital myopathy care rather than TRIP4-specific evidence.

| Intervention | Suggested NCIT-style label | Notes |
|---|---|---|
| Non-invasive or invasive mechanical ventilation, tracheostomy | Mechanical Ventilation; Tracheostomy | Used in 5 of 10 patients; CPAP in the mildest patient (PMC6980348) |
| Spinal fusion / scoliosis management | Spinal Fusion | Progressive early-onset scoliosis |
| Cardiac surveillance; heart-failure drugs; ICD | Implantable Cardioverter-Defibrillator | ICD in patient E-II.4 |
| Physiotherapy, orthoses, contracture management | Physical Therapy | — |
| Nutritional and respiratory physiotherapy support | Supportive Care | — |

Pharmacogenomics is not applicable.

## 13. Prevention

- **Primary prevention:** Genetic counseling (25% recurrence risk for carrier couples). Prenatal diagnosis and preimplantation genetic testing are possible once familial variants are known. These are relevant particularly in consanguineous families.
- **Secondary prevention:** Early molecular diagnosis enables anticipatory respiratory care.
- **Tertiary prevention:** Regular pulmonary function and sleep studies, spinal surveillance, and lifelong cardiac screening into adulthood, because cardiomyopathy is late-onset.
- **Not applicable:** Vaccines specific to the disease, environmental measures and public-health interventions.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found (OMIA not searched successfully).
- **Orthologs:**
  - Mouse *Trip4*: NCBI Gene 56404; MGI:1928469 ([MGI](https://www.informatics.jax.org/marker/MGI:1928469)).
  - Zebrafish *trip4*: studied in ZFIN publication ZDB-PUB-160301-4 (Knierim 2016).
- **Conservation:** The ASC-1/ASCC complex architecture is conserved (Nat Commun 2023).
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

| Model | Type | Findings | Recapitulation and limits |
|---|---|---|---|
| Zebrafish *trip4* / *ascc1* morpholino knockdown | Knockdown | Disrupted α-motoneuron outgrowth, myotome and neuromuscular-junction formation, and larval swimming defect (PMID 26924529) | Models the SMA-like spectrum. Morpholino knockdown is not a stable mutant |
| Mouse *Trip4* knockout (IMPC) | Knockout | "0 Significant phenotypes"; 16 of 24 systems showed no impact and 8 were untested ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1928469)) | Does not recapitulate the disease. Muscle histology was probably not examined in detail |
| Mouse embryo expression | Expression | Trip4 and Ascc1 highly expressed in spinal cord, brain, paraspinal ganglia and other tissues at E17.5 (PMID 26924529) | — |
| C2C12 myoblasts, *Trip4* siRNA ± human TRIP4 rescue | In vitro | Accelerated proliferation, shortened G0/G1, smaller cells (PMC6980348); reduced myotube diameter (PMID 27008887) | Best mechanistic model for the myopathy |
| Patient fibroblasts and muscle | Ex vivo | Protein loss, cell-cycle changes; proteomics shows altered RNA processing (PMIDs 31794073, 34075209) | — |

No published disease-specific mouse model recapitulates MDCDC.

---

## Key references

- Davignon L, Chauveau C, …, Ferreiro A. *Hum Mol Genet* 2016;25(8):1559–73. PMID 27008887.
- Knierim E, Hirata H, Wolf NI, …, Schuelke M. *Am J Hum Genet* 2016;98(3):473–89. PMID 26924529 (PMC4800037).
- Villar-Quiles RN, …, Ferreiro A. *Ann Neurol* 2020;87(2):217–232. PMID 31794073 (PMC6980348).
- Töpf A, …, Horvath R. *Eur J Hum Genet* 2021;29(9):1348–53. PMID 34075209 (PMC8440675).
- Meunier J, et al. Inherited Defects of the ASC-1 Complex in Congenital Neuromuscular Diseases (review). *Int J Mol Sci* 2021. PMID 34204919. Not read in full.
- Marais A, …, Bauer P. *Eur J Med Genet* 2022;65(8):104537. PMID 35690317.
- Decio A, et al. *Neurol Sci* 2024;45(2):819–23. PMID 37792112.
- Frongia I, et al. *J Neuromuscul Dis* 2024;11(1):213–19. PMID 38143368 (PMC10789366).
- Other online sources: [Genomics England PanelApp – TRIP4](https://panelapp.genomicsengland.co.uk/panels/225/gene/TRIP4); [GARD SMABF1](https://rarediseases.info.nih.gov/diseases/4947/spinal-muscular-atrophy-with-congenital-bone-fractures-1); [NCBI Gene 9325](https://www.ncbi.nlm.nih.gov/gene/9325); [IMPC Trip4](https://www.mousephenotype.org/data/genes/MGI:1928469); [phenomegene.org TRIP4 clinical page](https://humandiseasegenes.nl/trip4/professionals/clinical-characteristics); [Nat Commun 2023 ASCC structure](https://www.nature.com/articles/s41467-023-37528-3).

**Gaps:**
- Orphanet, ICD and MeSH codes; HGNC ID; ClinVar classifications; gnomAD frequencies.
- Ontology term IDs; full variant details for PMIDs 35690317, 37792112 and 38143368.
- Prevalence data.

None of these could be retrieved in this session.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014896` (2 mentions) - the report calls it "MONDO"; MONDO calls it **congenital muscular dystrophy-respiratory failure-skin abnormalities-joint hyperlaxity syndrome**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `MGI`.