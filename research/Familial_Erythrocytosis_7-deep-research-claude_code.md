---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T17:32:19.251729'
end_time: '2026-12-06T17:36:28.413342'
duration_seconds: 249.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Erythrocytosis 7
  mondo_id: MONDO:0054802
  category: Mendelian
  causal_genes: HBA1, HBA2
  omim_id: OMIM:617981
  synonyms: erythrocytosis 7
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
  web_search_requests: 10
  num_turns: 21
  total_cost_usd: 1.14232129
  session_id: fb064f48-1742-48b9-bb69-c301c9fdecb2
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 34
  retrieval_calls: 31
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:15921161
  relevance_assessed: 15
  on_topic: 9
  off_topic: 1
  off_topic_references:
  - PMID:10676771
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0054802
    reported_labels:
    - MONDO
    ontology_label: erythrocytosis, familial, 7
  - term_id: DOID:0111631
    reported_labels:
    - appeared in search results; content not opened
    ontology_label: familial erythrocytosis 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Erythrocytosis 7
- **MONDO ID:** MONDO:0054802 (if available)
- **Causal gene(s):** HBA1, HBA2
- **OMIM:** OMIM:617981
- **Synonyms:** erythrocytosis 7
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Erythrocytosis 7** covering all of the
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

Gathering sources: fetching the OMIM entry and key reviews now.

# Familial Erythrocytosis 7 (ECYT7; MONDO:0054802; OMIM #617981): research report

**Scope and how to read this:** This report covers the disease defined by OMIM #617981 and MONDO:0054802. It is erythrocytosis caused by heterozygous variants in the **α-globin genes HBA1 or HBA2** that produce a hemoglobin with high oxygen affinity. It is a different entry from ECYT6 (OMIM 617980), which is caused by variants in the β-globin gene HBB.

**Tool limits:** I could not reach PubMed directly; searches and page fetches worked, but some fetches were blocked or cut short. Every claim below comes from a source retrieved in this session. Sources I could not read in full are marked as such.

**Ontology terms:** I give HPO, GO, CL, UBERON, CHEBI and NCIT terms as **labels only**. Their numeric IDs were not retrieved in this session and need to be looked up before entry into the knowledge base.

**Evidence base:** The literature is small and mostly case reports. α-chain variants are much rarer than β-chain variants, so many clinical statements come from mixed α/β cohorts of high-oxygen-affinity hemoglobin (abbreviated HOAH below).

---

## 1. Disease information

**Definition.** OMIM: "autosomal dominant erythrocytosis-7 (ECYT7) is caused by heterozygous mutations in the alpha-globin genes (HBA1, 141800 or HBA2, 141850) that result in a high oxygen affinity hemoglobin."
- The hemoglobin holds oxygen more tightly, so less oxygen reaches peripheral tissues. The body compensates by making more red cells (compensatory polycythemia).
- OMIM states: "Patients are generally asymptomatic, as compensatory polycythemia assures normal oxygen tissue delivery."
- Source: OMIM #617981, read via a mirror at https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/617981 (entry created 2018-05-14, edited 2021-02-09).

**Identifiers**

| System | ID | Source |
|---|---|---|
| OMIM | #617981 (ECYT7). Gene entries: HBA1 *141800, HBA2 *141850. Location 16p13.3 | OMIM mirror above |
| MONDO | MONDO:0054802 | https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0054802/ |
| MedGen / UMLS | MedGen 1642594 / C4693823 | https://drugmap.idrblab.net/data/disease/details/DISJ0LQ0 ; MedGen mirror |
| Disease Ontology | DOID:0111631 (appeared in search results; content not opened) | https://disease-ontology.org/term/DOID:0111631 |
| Orphanet, ICD-10/11, MeSH (disease-level) | Not retrieved. No Orphanet page specific to this disease was found | — |

- MeSH has substance-level records for individual variants, for example Hb Columbia-Missouri (https://meshb.nlm.nih.gov/record/ui?ui=C066860).

**Synonyms**
- Erythrocytosis 7; ECYT7.
- "Erythrocytosis, alpha-globin type"; "polycythemia, alpha-globin type" (OMIM alternative titles, as returned in search).
- Broader groupings: familial erythrocytosis due to high-oxygen-affinity hemoglobin; secondary congenital erythrocytosis.

**Source type.** All information here is aggregated at the disease level (OMIM, reviews, cohorts) or comes from published case and family reports. None of it is from EHR data.

---

## 2. Etiology

**Primary cause (genetic).** Heterozygous germline missense variants in HBA1 or HBA2 that raise hemoglobin's oxygen affinity (OMIM #617981).
- The first family was described by Charache, Weatherall & Clegg, *J Clin Invest* 1966;45:813–822, **PMID 5913291**: Hb Chesapeake, with 16 affected relatives.

**Genetic risk and modifiers**
- **Chain and expression level.** α-chain variants are "usually milder than beta-chain variants" (OMIM).
  - Gonzalez Fernandez et al. counted 89 high-affinity variants (18 α, 71 β), *Ann Hematol* 2009;88:235–238, **PMID 18818920** (cited via OMIM).
  - In that series, two-thirds of high-affinity variants did not cause erythrocytosis. Reasons given: the affinity change is slight, the variant is unstable and causes hemolysis, or it is expressed at a low level "(as with alpha variants…)".
- **Why α variants are expressed at a lower level.** Four α-globin genes (2× HBA1, 2× HBA2) share the α-chain output, so one mutant gene gives only part of the total.
  - Hb Chesapeake: 20–35% of total Hb in heterozygotes.
  - Hb Dallas: 22–23%.
  - Source: HbVar, https://globin.bx.psu.edu/html/huisman/variants/alpha/Chesapeake.html and …/Dallas.html.
- **Co-inherited thalassemia.** Thalassemia can change the proportion of variant Hb and worsen the phenotype. This was shown for β-chain HOAH: Komninaka et al., *J Clin Med* 2024;13:458, **PMID 38256595**. A specific effect of α-thalassemia on α-chain HOAH was not retrieved.
- **Thrombosis modifiers.** Thrombotic complications occur mainly "in older patients or when another thrombotic risk exists" (Wajcman & Galactéros, *Hemoglobin* 2005;29:91–106, **PMID 15921161**, via OMIM).
  - Example: Hb Milledgeville (a β-chain variant) occurring with factor V Leiden (Hanss et al., *Hemoglobin* 2002, **PMID 12403493**, cited in PMID 38256595).

**Environmental risk factors.** None cause the disease. Factors that may add to hyperviscosity or thrombosis are discussed in Section 5.

**Protective factors.** None reported. In practice, lower variant expression and small affinity shifts act as attenuating factors (OMIM / PMID 18818920).

**Gene–environment interactions.** No formal data. Smoking or carbon monoxide exposure, dehydration and altitude could in principle worsen erythrocytosis, but this is inferred, not demonstrated for ECYT7.

---

## 3. Phenotypes

| Phenotype (suggested HPO label) | Type | Onset / course | Frequency and severity | Evidence |
|---|---|---|---|---|
| Erythrocytosis / Polycythemia; Increased hemoglobin; Increased hematocrit; Increased red blood cell mass | Laboratory | Congenital/lifelong; stable | Defining feature (~100% in index cases); usually mild for α variants | OMIM; HbVar: "(Mild) erythrocytosis in the heterozygote" (Chesapeake), "Mild erythrocytosis in the heterozygote" (Dallas) |
| Increased hemoglobin–oxygen affinity / decreased P50; left-shifted oxygen dissociation curve | Laboratory | Congenital | Defining. OMIM synopsis gives P50 19.3–24 mmHg (from an unverified summary of the synopsis) | OMIM; Charache 1966 PMID 5913291 |
| Normal or inappropriately normal serum erythropoietin | Laboratory | — | Mixed α/β Mayo cohort: median 10.4 mIU (4–36.3) | Gangat 2021, PMID 34633117 |
| Abnormal hemoglobin electrophoresis/IEF (variable; often silent) | Laboratory | — | Variant-dependent | OMIM; HbVar |
| Reduced MCV (some patients) | Laboratory | — | Occasional | OMIM synopsis (unverified summary) |
| Headache, dizziness/vertigo, tinnitus, paresthesia, mucosal erythema (hyperviscosity-type symptoms) | Symptoms | Any age; fluctuating | Mixed α/β cohort: 56% reported ≥1 hematocrit-related symptom | PMID 34633117; PMID 38256595 |
| Angina pectoris | Symptom | Adult | Index patient (age 81) in the 1966 family | OMIM / PMID 5913291 |
| Thrombosis (arterial or venous) | Complication | Mainly older adults | Mixed α/β cohort: 24% over a median 10-year follow-up; "rarely" in reviews | PMID 34633117; PMID 38256595 |
| Splenomegaly, hepatomegaly, abdominal pain | Signs | — | Rare | OMIM synopsis (unverified summary); Komninaka case 6 |

**Gaps**
- Quality-of-life data (EQ-5D, SF-36) were not found. Most carriers are asymptomatic.
- No frequencies specific to α-chain carriers were retrieved. The Gangat abstract does not split outcomes by chain.

---

## 4. Genetic and molecular information

**Causal genes**
- **HBA1** (OMIM *141800) and **HBA2** (OMIM *141850), at 16p13.3.
- Both encode identical 141-amino-acid α-globin chains, so the protein change alone does not show which gene carries the variant.
- HGNC IDs were not retrieved.

**Representative variants** (retrieved; legacy numbering, which excludes the initiator Met)

| Variant | Change | Gene | Notes | Source |
|---|---|---|---|---|
| Hb Chesapeake | α92(FG4) Arg→Leu | α2 or α1 (DNA "presumed CGG→CTG"; a 2001 case report states the α2 gene) | At the α1β2 contact. Increased O₂ affinity, decreased cooperativity, normal Bohr effect, slightly unstable, 20–35% Hb X. Families: German-Irish, Japanese | HbVar; OMIM 141800.0018; PMID 5913291 |
| Hb Dallas | α97(G4) Asn→Lys; HBA2 c.294C>A (p.Asn98Lys in HGVS numbering) | HBA2 (AAC→AAA) | Heme contact. Stable, 22–23%. Mid-West US Caucasian families | HbVar Dallas; ClinVar RCV001801079 |
| Hb Columbia-Missouri | α88(F9) Ala→Val | HBA2 (OMIM 141850.0016) | Silent on electrophoresis and IEF; detected by reversed-phase HPLC | HbVar; MeSH C066860; Perry et al., *Mayo Clin Proc* 1991;66:5–10 (PMID not retrieved) |
| Hb Nonobiki, Hb Sassari | — | HBA1 (141800.0109, .0126) | Erythrocytosis is a listed feature | OMIM |
| Hb Inkster, Hb Hanamaki | — | HBA2 (141850.0015, .0023) | Erythrocytosis is a listed feature | OMIM |
| (no name given in ClinVar) | NM_000558.3(HBA1):c.278G>A, p.Arg93Gln | HBA1 | ClinVar: Pathogenic (single submitter, no assertion criteria) | ClinVar RCV000641166 |
| Hb Jackson, Hb Wayne | — | α-chain | Present in the Mayo cohort | PMID 34633117 |

**Variant counts and evidence curation**
- ClinVar Miner lists about 34 HBA1/HBA2 variants submitted for MONDO:0054802, mostly classified pathogenic or likely pathogenic (https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/54802).
- Genomics England PanelApp rates both HBA1 and HBA2 "green" on its Hereditary Erythrocytosis panel (https://panelapp.genomicsengland.co.uk/panels/157/gene/HBA1).

**Variant properties**
- **Type:** almost all are missense.
- **Origin:** germline.
- **Functional effect:** gain of function (higher O₂ affinity / stabilized R state). Not loss of function.
- **Population frequency:** gnomAD frequencies were not retrieved. These variants are expected to be extremely rare.

**Other genetic features**
- **Modifier genes:** co-inherited thalassemia alleles; thrombophilia alleles such as factor V Leiden (for thrombosis).
- **Epigenetic features and chromosomal abnormalities:** none reported and not applicable. The disease is caused by point variants.

---

## 5. Environmental information

- No environmental, infectious or toxic cause exists.
- Reviews recommend stopping smoking and encourage physical activity (PMID 38256595).
- Carbon monoxide exposure and cardiopulmonary hypoxia are **differential diagnoses** (Section 10), not causes.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous missense variant in HBA1 or HBA2 **leads to** a mutant α-globin that assembles into a variant α₂β₂ tetramer, making up about 20–35% of total Hb (HbVar).
2. The substitution sits at the **α1β2 interface** (for example Chesapeake α92), the **heme pocket** (for example Dallas α97), or near the C-terminus or 2,3-BPG-related regions. This **results in** a shift of the R/T allosteric equilibrium toward the high-affinity R (relaxed) state and/or reduced cooperativity (OMIM; HbVar: "Increased oxygen affinity; decreased cooperativity").
   - **Branch:** some variants are also unstable (Chesapeake "slightly unstable"). Instability can cause hemolysis instead of erythrocytosis (PMID 18818920 via OMIM).
3. Higher affinity **leads to** a left-shifted oxygen dissociation curve and **low P50** (PMID 5913291; OMIM).
4. Less oxygen is unloaded in peripheral tissues, including the renal peritubular interstitium. This **results in** relative tissue hypoxia, which is sensed through the HIF pathway. *(The HIF step is inferred from general physiology; it was not shown for ECYT7 in the retrieved sources.)*
5. Hypoxia sensing **leads to** increased renal **erythropoietin (EPO)**, so EPO is normal or inappropriately high relative to the hemoglobin level (Komninaka 2024; Gangat 2021).
6. EPO **drives** expansion of erythroid progenitors in bone marrow, which **results in** raised red-cell mass, hemoglobin and hematocrit (compensatory erythrocytosis). A new steady state restores tissue oxygen delivery, which is why most carriers have no symptoms (OMIM).
7. The higher hematocrit **may lead to** increased blood viscosity, with headache and dizziness in some patients. In older people or those with added risk factors it may contribute to thrombosis (PMID 15921161).
   - Whether hemoglobin/hematocrit level drives morbidity is **not established**. The Mayo cohort found no correlation (PMID 34633117).

### Checklist detail

- **Pathways:** oxygen transport; HIF/EPO hypoxia response (downstream, physiological); EPO-receptor/JAK2 signalling in erythroid progenitors (normal, not mutated).
- **Suggested GO terms (labels):** oxygen transport; oxygen binding; heme binding; erythrocyte differentiation; response to hypoxia; hemoglobin complex (cellular component).
- **Suggested CL terms (labels):** erythrocyte; erythroid progenitor cell; renal interstitial (EPO-producing) cell.
- **Suggested CHEBI labels:** oxygen; heme; 2,3-bisphosphoglycerate.
- **Biochemistry:**
  - Effects on 2,3-BPG and the Bohr effect vary by variant: normal for Dallas; normal Bohr effect for Chesapeake, where 2,3-DPG and IHP partially restore cooperativity.
  - A separate report found reduced cooperativity (Hill coefficient 1.7) and a Bohr effect reduced by about 50% for Hb Dallas, attributed to a more relaxed T state (search summary of a 1992 functional study; full citation not retrieved).
- **Immune involvement, epigenetic changes, omics, single-cell data and CRISPR screens:** none reported for ECYT7.

---

## 7. Anatomical structures affected (suggested UBERON / CL labels)

- **Primary:** blood (erythrocytes); bone marrow (erythropoiesis); kidney (EPO production, physiological response).
- **Secondary:** vascular system (thrombosis, hyperviscosity); spleen and liver (occasional enlargement); heart (angina in the index case).
- **Subcellular:** cytosol of the erythrocyte (hemoglobin complex).
- **Laterality:** not applicable; the disease is systemic.

---

## 8. Temporal development

- **Onset:** congenital and lifelong. The phenotype is present from infancy, once adult hemoglobin replaces fetal hemoglobin. α variants also affect fetal Hb (α₂γ₂), but no data on this were retrieved.
  - Diagnosis is often made in adulthood. The index patient was 81. Median age in the Mayo cohort was 39 (range 1–81) (PMID 34633117).
- **Course:** stable, non-progressive, chronic. There are no stages and no remission, because the cause is constitutional.
- **Critical periods:** older age and added thrombotic risk factors (PMID 15921161). Pregnancy has not been associated with excess maternal morbidity (PMID 38256595).

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant ("inherited in an autosomal dominant manner", OMIM citing PMID 15921161).
- **Penetrance:** high for the laboratory phenotype (erythrocytosis and low P50). Expressivity varies and is milder for α variants. Formal penetrance estimates were not retrieved.
- **Anticipation and germline mosaicism:** not reported. De novo variants are possible but were not documented in the retrieved sources.
- **Founder effects:** Hb Dallas is clustered in US Midwest Caucasian families (HbVar). Hb Chesapeake has been found in German-Irish and Japanese families.
- **Consanguinity:** not relevant for a dominant disease.

**Prevalence**
- No prevalence figure specific to ECYT7 was found.
- Familial erythrocytosis overall: "<1:100 000" (Hussein, Percy & McMullin, *Eur J Hum Genet* 2012, **PMID 22274579**). That gene card states: "HBA1 and HBA2 are rarely mutated hemoglobin subunits."
- **Yield in erythrocytosis cohorts:**
  - UK/Ireland registry of 205 people with erythrocytosis: HOAH variants in 6 families (~3%), all β-chain (Percy et al., *Haematologica* 2009, **PMID 19734427**).
  - French cohort of 75 people with idiopathic erythrocytosis: 3 HOAH cases, all β-chain, none α (Filser et al., *Genes* 2022, **PMID 35052472**).
  - Mayo cohort: 7 of 41 HOAH patients (17%) carried α-chain variants (4 Hb Dallas; 1 each Columbia-Missouri, Jackson, Wayne) (PMID 34633117).
- **Variant counts:** HbVar lists about 224 high-affinity variants, about one-third of which cause erythrocytosis (PMID 38256595).
- **Sex ratio:** no sex bias is expected for an autosomal disorder. The Mayo cohort was 54% male.

---

## 10. Diagnostics

**Workup**
1. Exclude other causes: JAK2 testing (exons 12 and 14) for polycythemia vera; serum EPO; arterial blood gases and pulse oximetry for cardiopulmonary hypoxia; carboxyhemoglobin; imaging for EPO-secreting tumors (PMID 35052472; PMID 38256595).
2. **P50** (oxygen dissociation curve). OMIM calls this the best initial screen because some variants are electrophoretically silent.
   - Venous P50 can be calculated on a blood gas analyzer using fresh blood (PMID 19734427).
   - Normal venous P50 is about 27 ± 1 mmHg. In the large series cited by Filser (Oliveira et al.), P50 was <24 mmHg in almost 99% of HOAH patients. Venous O₂ saturation should be 30–55% for the sample to be valid (PMID 35052472).
   - A low P50 can also come from **2,3-BPG deficiency** caused by BPGM variants (OMIM).
3. **Hb HPLC / electrophoresis / IEF.** These can miss variants.
   - Hb Columbia-Missouri showed no separation on electrophoresis or IEF; reversed-phase HPLC revealed it.
   - Percy 2009: "Not all high affinity Hb variants are detected by routine Hb electrophoresis and isoelectric focusing."
   - An unexplained high HbA1c can be a clue (PMID 38256595).
   - Mass spectrometry can also confirm a variant (PMID 19734427).
4. **Genetic testing.** Sanger sequencing or an NGS panel of **HBB, HBA1 and HBA2**.
   - Filser 2022 recommends "the systematic sequencing of the HBB, HBA1 and HBA2 genes in the exploration of idiopathic erythrocytosis," even when P50 is normal, because pre-analytical errors can mask a low P50.
   - Erythrocytosis gene panels typically also include EPOR, VHL, EGLN1, EPAS1 and BPGM (PMID 22274579; PanelApp).
   - Whole exome or genome sequencing can detect these variants. Because HBA1 and HBA2 are near-identical paralogues, short-read alignment needs care (*inferred, not retrieved*).
   - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.

**Differential diagnosis**
- Polycythemia vera: JAK2 positive, low EPO.
- Other familial erythrocytosis types: ECYT1 (EPOR) has low EPO; ECYT2–5 involve the VHL/EGLN1/EPAS1 oxygen-sensing pathway; ECYT6 is the HBB form; ECYT8 is the BPGM form.
- Secondary acquired causes: smoking/CO, hypoxemia, renal lesions.
- Case series document misdiagnosis as a myeloproliferative neoplasm, with years of hydroxyurea treatment (PMID 38256595).

**Screening**
- No newborn or population screening exists.
- Cascade testing of relatives is appropriate once a familial variant is known (PMID 22274579 lists family risk assessment as a use of genetic testing).

---

## 11. Outcome and prognosis

- **Survival:** no reduction in life expectancy has been documented. Most carriers are asymptomatic (OMIM). No formal survival data are available.
- **Morbidity (mixed α/β cohort, PMID 34633117):**
  - Thrombosis in 24% at a median 10-year follow-up.
  - Symptoms in 56%.
  - Neither hemoglobin/hematocrit level nor phlebotomy correlated with symptoms or thrombosis (p > 0.1).
  - Pregnancies: 78% of 23 resulted in live births, with no fetal loss attributed to erythrocytosis.
- **Comparison with polycythemia vera:** HOAH appears to have fewer hyperviscosity and thrombotic complications at a similar degree of erythrocytosis (2001 *Haematologica* Hb Chesapeake case report, as summarized in search results; the full text could not be read).
- **Prognostic factors:** older age and added thrombotic risk factors (PMID 15921161). α-chain variants tend to be milder than β-chain variants (OMIM).

---

## 12. Treatment

No disease-specific or approved therapy exists. Management is individualized (Yudin & Verhovsek, *Am J Hematol* 2019;94:597–603, **PMID 30690774**; PMID 38256595).

| Intervention (NCIT label suggestion) | Use | Evidence |
|---|---|---|
| Therapeutic phlebotomy | Only for symptomatic hyperviscosity. Pre-emptive phlebotomy in asymptomatic patients "lacks evidence-based support" | PMID 38256595. Mayo: "limited therapeutic value for phlebotomy" (PMID 34633117) |
| Low-dose aspirin (antiplatelet agent) | Based on individual thrombotic risk | PMID 38256595; 21 of 41 Mayo patients received it |
| Anticoagulation | Acute thrombosis, per standard guidelines | PMID 38256595 |
| Lifestyle | Stop smoking; physical activity | PMID 38256595 |
| Avoid cytoreduction (e.g., hydroxyurea) | Inappropriate; it was used only after misdiagnosis as MPN | PMID 38256595 |

- **Gene, cell or RNA therapy, pharmacogenomics, clinical trials:** none found for ECYT7.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond genetic counseling (50% recurrence risk per child under dominant inheritance).
- **Prenatal or preimplantation testing:** technically possible but rarely indicated given the mild phenotype. No guidance was retrieved.
- **Tertiary prevention:**
  - Avoid unnecessary phlebotomy or cytoreduction.
  - Reduce thrombotic risk: stop smoking; consider aspirin when risk factors are present.
  - Accurate diagnosis prevents misdiagnosis as a myeloproliferative neoplasm.
- **Vaccination, public-health or environmental measures:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring α-globin high-oxygen-affinity erythrocytosis in domestic animals was found. OMIA was not searched successfully.
- **Comparative biology:** natural α-globin variation in high-altitude deer mice changes Hb–O₂ affinity and breathing (bioRxiv preprint, "Genetic variation in haemoglobin alters breathing in high-altitude deer mice", https://www.biorxiv.org/content/10.1101/2021.02.23.432531.full.pdf). This shows the α-globin–affinity link is conserved, but it is adaptive, not disease.
- **Zoonotic potential:** none.
- Orthologue Gene IDs were not retrieved.

---

## 15. Model organisms

- **No dedicated ECYT7 model** (for example an α-globin high-affinity knock-in mouse) was found.
- **Related models:**
  - Transgenic mice expressing human α- and βS-globin have high O₂ affinity, raised hemoglobin (up to 36.3 g/dL after mouse α-globin deletion) and increased red-cell density. These are sickle-cell models (https://pmc.ncbi.nlm.nih.gov/articles/PMC50716).
  - Hif2a and Phd2 knock-in mice model the oxygen-sensing forms of erythrocytosis (ECYT3/4), not hemoglobin affinity (search results; PMC3682519/PMC3837105).
- **Limitations:** the human α-globin locus has duplicated genes, and mouse and human Hb–O₂ physiology differ.
- **Usual research systems:** biochemical oxygen-binding studies of purified variant hemoglobins (in vitro), such as the Hb Dallas functional characterization.

---

## Key references

| Reference | Identifier | Status |
|---|---|---|
| Charache S, Weatherall DJ, Clegg JB. *J Clin Invest* 1966 | PMID 5913291 | Via OMIM |
| Wajcman H, Galactéros F. *Hemoglobin* 2005 | PMID 15921161 | Via OMIM |
| Gonzalez Fernandez FA et al. *Ann Hematol* 2009 | PMID 18818920 | Via OMIM |
| Kralovics R, Prchal JT. *Curr Opin Pediatr* 2000 | PMID 10676771 | Via OMIM |
| Percy MJ et al. *Haematologica* 2009 | PMID 19734427 | Read in PMC (PMC2738729) |
| Hussein K, Percy M, McMullin MF. *Eur J Hum Genet* 2012 | PMID 22274579 | Read in PMC |
| Yudin J, Verhovsek M. *Am J Hematol* 2019 | PMID 30690774 | Abstract only |
| Gangat N et al. *Am J Hematol* 2021 | PMID 34633117 | Abstract only |
| Filser M et al. *Genes* 2022 | PMID 35052472 | Read in PMC |
| Komninaka V et al. *J Clin Med* 2024 | PMID 38256595 | Read in PMC |
| HbVar entries: Hb Chesapeake, Hb Dallas, Hb Columbia-Missouri | globin.bx.psu.edu | Read |
| ClinVar: RCV000641166; RCV001801079 | — | Search results only |
| ClinVar Miner (MONDO 54802) | — | Search results only |
| PanelApp Hereditary Erythrocytosis | — | Search results only |

**Still missing:** Orphanet, ICD and MeSH disease codes; HGNC and ontology numeric IDs; gnomAD allele frequencies; full text of the 2001 Hb Chesapeake case report.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 15 |
| On topic | 9 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15921161` *(abstract only)*: "in older patients or when another thrombotic risk exists"
  - closest text in source: "Homozygous cases, and patients who are compound heterozygotes for a high oxygen affinity Hb and a thalassemia (thal), are discussed"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10676771` (1 mention) - Congenital and inherited polycythemia.
  - shared terms: hemoglobin

Weighed against this report's own most characteristic terms: `variant`, `erythrocytosis`, `hemoglobin`, `gene`, `affinity`, `cohort`, `dallas`, `disease`, `chesapeake`, `ecyt7`, `patient`, `chain`, `found`, `hba2`, `oxygen`, `hba1`, `globin`, `risk`, `thrombosis`, `cause`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0054802` (6 mentions) - the report calls it "MONDO"; MONDO calls it **erythrocytosis, familial, 7**
- `DOID:0111631` (3 mentions) - the report calls it "appeared in search results; content not opened"; DOID calls it **familial erythrocytosis 7**