---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T14:54:27.854035'
end_time: '2026-12-03T14:58:41.410597'
duration_seconds: 253.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodegeneration With Brain Iron Accumulation 8
  mondo_id: MONDO:0054764
  category: Genetic
  causal_genes: CRAT
  omim_id: OMIM:617917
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
  - claude-opus-5-5
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 0.9983278549999998
  session_id: 4b17125e-0dcd-4f31-8703-aa6fc98d88ab
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 3
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:31448845
  - PMC:PMC5985451
  - PMID:29325618
  relevance_assessed: 12
  on_topic: 3
  off_topic: 1
  off_topic_references:
  - PMID:7829107
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0054764
    reported_labels:
    - MONDO
    ontology_label: neurodegeneration with brain iron accumulation 8
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodegeneration With Brain Iron Accumulation 8
- **MONDO ID:** MONDO:0054764 (if available)
- **Causal gene(s):** CRAT
- **OMIM:** OMIM:617917
- **Synonyms:** not recorded
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodegeneration With Brain Iron Accumulation 8** covering all of the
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

I'm pulling the details of the CRAT case reports (Drecourt 2018, Laera 2019) before writing the report.

# Research report: Neurodegeneration with Brain Iron Accumulation 8 (NBIA8; MONDO:0054764; OMIM 617917), caused by CRAT

**Scope and interpretation.** This report covers the disease given by MONDO:0054764 / OMIM 617917. Its causal gene is **CRAT** (carnitine O-acetyltransferase; OMIM *600184; NCBI Gene 1384; 9q34.11). It does not cover other numbered NBIA subtypes. The evidence base is very small. The NBIA8 entry rests on **one patient**: a girl homozygous for CRAT p.Arg321His (Drecourt et al., 2018, PMID 29395073). A second CRAT patient, with compound-heterozygous missense variants, was reported as **Leigh syndrome**, not NBIA (Laera et al., 2019/2020, PMID 31448845). I include it because it is the only other human CRAT-deficiency genotype and it shows the range of phenotypes.

**Retrieval limits.** I could not retrieve the clinical vignette for the NBIA8 patient (sex, age, MRI details). It sits in the Drecourt Supplemental Note, which I could not get. Clinical features below therefore come from the OMIM clinical synopsis as reproduced by NCBI MedGen and CISMeF.

**Ontology IDs.** I list HPO, GO, CL, UBERON, CHEBI and NCIT terms **by label only**. Their numeric IDs were not retrieved in this session and must be looked up before entry. The exceptions are the identifiers I did retrieve: MONDO, OMIM, UMLS, NCBI Gene, dbSNP, ClinVar, and one NCIt allele code.

---

## 1. Disease information

**Overview.** NCBI MedGen defines NBIA8 as a disorder "characterized by iron accumulation in the basal ganglia" that presents as "a progressive extrapyramidal syndrome with dystonia, rigidity, and choreoathetosis", citing Drecourt et al. 2018 ([MedGen 1645224](https://ncbi.nlm.nih.gov/medgen/1645224)). That wording mirrors the general NBIA description in the Drecourt abstract. The OMIM clinical synopsis, as listed by MedGen and CISMeF, instead stresses cerebellar and sensory features: ataxia, dysmetria, tremor, sensory neuropathy and cerebellar atrophy ([CISMeF MIM_PH_617917](https://www.cismef.org/page/detail/en/MIM_PH_617917)). A curator should reconcile these two descriptions.

**Identifiers** (retrieved from [MedGen](https://ncbi.nlm.nih.gov/medgen/1645224) and [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617917)):

| Resource | ID |
|---|---|
| MONDO | MONDO:0054764 |
| OMIM (phenotype) | 617917 |
| OMIM (gene) | 600184 (allelic variant .0001) |
| UMLS | C4693587 |
| NCBI Gene (CRAT) | 1384 |
| NCIt | C215813 ("CRAT wt Allele", the gene allele concept, not the disease) |
| Orphanet | No subtype-specific code found. The parent group "Neurodegeneration with brain iron accumulation" is ORPHA:385 per mirror databases ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5576)) |
| ICD-10 / ICD-11 / MeSH | Not found for this subtype. CISMeF shows none. |

**Synonyms.** NBIA8; "Neurodegeneration with brain iron accumulation 8" ([MedGen](https://ncbi.nlm.nih.gov/medgen/1645224)). Related: "carnitine acetyltransferase deficiency" (MIM 606175). This is a biochemically defined entity from older, genetically untested cases, cited in Laera et al. (PMID 31448845).

**Data source type.** All information comes from individual patient reports (n = 1 for NBIA8) plus aggregated curation (OMIM, MedGen, Genomics England PanelApp). There are no EHR cohorts or registries.

---

## 2. Etiology

- **Cause.** Biallelic loss-of-function variants in CRAT, inherited autosomal recessively ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617917)). Drecourt et al. studied "fibroblast cell lines from subjects carrying both known and unreported biallelic mutations in CRAT and REPS1" (PMID 29395073, [PMC5985451](https://pmc.ncbi.nlm.nih.gov/articles/PMC5985451)).
- **Genetic risk factors.**
  - Homozygous CRAT c.962G>A, p.Arg321His (rs138665095), in a girl born to consanguineous Turkish parents. This comes from OMIM 600184.0001 via the [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/600184); the sex and ancestry details came from a page summary and were not read verbatim.
  - Parental consanguinity is the main identified risk factor.
- **Gene-disease validity.** Genomics England PanelApp rates CRAT–NBIA8 as **Amber (moderate evidence)** and lists a separate Leigh syndrome association ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/CRAT/)).
- **Environmental risk factors, protective factors, and gene–environment interactions.** None reported. Not applicable to a monogenic recessive disease on current evidence.

---

## 3. Phenotypes

These are the OMIM clinical synopsis features, as listed by [MedGen](https://ncbi.nlm.nih.gov/medgen/1645224) and [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617917). All derive from one patient, so no frequencies can be calculated. Each feature was present in that patient (1/1).

| Phenotype (HPO label) | Type | Notes |
|---|---|---|
| Motor delay | Sign | Childhood onset |
| Delayed speech and language development | Sign | — |
| Hypotonia | Sign | — |
| Ataxia; Unsteady gait | Sign | Progressive |
| Dysmetria | Sign | Cerebellar sign |
| Tremor | Sign | — |
| Hyperreflexia | Sign | Pyramidal involvement |
| Sensory neuropathy | Sign | Peripheral nervous system |
| Loss of ambulation | Functional outcome | Shows a progressive course; major impact on quality of life |
| Cerebellar atrophy | Imaging | MRI |
| Iron accumulation in brain | Imaging | Basal ganglia, per MedGen definition |
| Increased circulating lactate concentration | Laboratory | Suggests mitochondrial energy failure |
| Dystonia, rigidity, choreoathetosis | Sign | Stated in the MedGen definition but **absent** from the synopsis HPO list. Needs verification. |

Further notes:
- **Onset, severity and course.** CISMeF lists the HPO modifiers "Childhood onset" and "Progressive". The exact age at onset was not retrieved.
- **Iron distribution.** A secondary source describes iron in the globus pallidus and substantia nigra with "slowly progressive spinocerebellar degeneration". This appeared only in a search-engine summary of a review and could not be verified.
- **Quality of life.** No formal measures (EQ-5D, SF-36 or similar) exist. Loss of ambulation and speech delay imply severe disability.
- **Comparator CRAT phenotype (Leigh syndrome case, PMID 31448845).** The proband was "a 9-year-old only child of unrelated healthy parents". From the first months of life she had "a subacute psychomotor regression showing a typical clinical and neurological presentation of Leigh syndrome, also associated with high levels of serum lactate". Other findings were respiratory-chain defects in muscle (partial complex I and IV, or major complex I deficiency) and "a moderate increase in the level of plasma short-chain acylcarnitines … which depends on acetylcarnitine" ([accepted manuscript](https://ricerca.uniba.it/handle/11586/243398)).

---

## 4. Genetic and molecular information

**Gene.** CRAT, carnitine O-acetyltransferase, at 9q34.11. FISH mapping to 9q34.1 was done by Corti et al. 1994 (PMID 7829107, per the OMIM summary).

CRAT catalyses the reversible transfer of acyl groups between CoA and carnitine. Laera et al. describe it as "the only member of the carnitine acyltransferase family to be active toward short-chain acyl groups ranging from two to four carbon atoms (C2 to C4)" (PMID 31448845). The structure of murine Crat was solved by Jogl & Tong 2003 (PMID 12526798, per the OMIM summary).

**Variants.**

| Variant (NM_000755.4) | Protein | dbSNP | Allele frequency | Zygosity / phenotype | Evidence |
|---|---|---|---|---|---|
| c.962G>A | p.Arg321His | rs138665095 | ExAC 0.0042% (from page summary); absent from 200 control and 110 NBIA chromosomes | Homozygous; NBIA8 | No CRAT protein detected by immunoblot in fibroblasts; reduced palmitate β-oxidation; rescued by wild-type CRAT (PMID 29395073; OMIM .0001) |
| c.329A>G | p.Tyr110Cys | rs141970897 | ExAC 0.0011 | Paternal allele; Leigh syndrome | ClinVar 617562. Vmax 32% (C2-CoA), 45% (C3) and 61% (C8) of wild type (PMID 31448845) |
| c.1705G>A | p.Val569Met | rs762425351 | ExAC 0.0001 | Maternal allele; Leigh syndrome | ClinVar 617561. Vmax 24% (C2-CoA), 29% (C3) and 27% (C8) of wild type (PMID 31448845) |

- **Origin.** All variants are germline. No somatic involvement has been reported.
- **Functional consequence.** Loss of function in both cases, by different routes:
  - p.Arg321His "is in the periphery of the CRAT protein structure and was proposed to affect CRAT protein stability". Arg321 starts an α-helix; the hydrogen-bond and helix details come from a page summary only.
  - p.Tyr110Cys and p.Val569Met "are located in the substrate binding area" and act catalytically. Protein levels were normal, but fibroblast CRAT activity was "10.3% of the activity in control fibroblasts" (PMID 31448845).
- **ACMG classification.** The ClinVar classifications for these entries were not retrieved.
- **Modifier genes, epigenetic changes, chromosomal abnormalities.** None reported.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributors are reported. The disorder is not applicable to these categories.

---

## 6. Mechanism and pathophysiology

**Causal chain.** "Demonstrated" means shown in patient fibroblasts or cell lines; "Inferred" means a hypothesis.

1. Biallelic CRAT variants **lead to** loss of CRAT protein (p.Arg321His; demonstrated in fibroblasts by immunoblot) or loss of catalytic activity (p.Tyr110Cys/p.Val569Met; demonstrated in recombinant enzyme and fibroblasts) (PMIDs 29395073, 31448845).
2. Loss of CRAT **results in** impaired buffering of mitochondrial short-chain acyl-CoA/CoA. Palmitate β-oxidation was reduced in patient cells and in HeLa CRAT-siRNA cells, and rescued by wild-type CRAT (demonstrated; OMIM summary of PMID 29395073). Acetylcarnitine also rose in plasma (demonstrated in the Leigh case).
3. **Branch A, iron:** the altered CoA/acyl-CoA pool is proposed to **reduce** TfR1 S-palmitoylation (inferred link; summarized from Drecourt). Reduced TfR1 palmitoylation is demonstrated in NBIA fibroblasts.
4. Reduced TfR1 palmitoylation **leads to** abnormal TfR1 recycling and failure of TfR1 to be downregulated and degraded. In NBIA fibroblasts "TfR1 levels failed to decrease" under high iron, with signs of "deficient targeting of TfR1 to lysosomes" (demonstrated across NBIA lines; PMC5985451).
5. Abnormal recycling **results in** cellular iron overload. With ferric ammonium citrate, NBIA fibroblasts showed a "10- to 30-fold" rise in iron, versus 8-fold in controls; the CRAT line rose about 10-fold (demonstrated). The authors "ascribe iron overload to the abnormal recycling of transferrin receptor (TfR1)".
6. **Branch B, energy:** CRAT deficiency **leads to** mitochondrial acetyl-CoA overload, which inhibits pyruvate dehydrogenase (PDH) and causes protein hyperacetylation and lower oxygen consumption. This is demonstrated in Crat knockout mouse muscle (PMIDs 22560225, 26154055). In patients it is inferred from raised lactate and respiratory-chain defects (PMID 31448845).
7. Branches A and B together are **inferred to result in** basal ganglia iron deposition and neuronal and cerebellar degeneration, producing ataxia, extrapyramidal signs, neuropathy and loss of ambulation. No human neuropathology is available.

**Checklist coverage.**
- **Pathways:** carnitine shuttle and fatty-acid β-oxidation; acetyl-CoA metabolism and PDH regulation; transferrin endocytosis and recycling; protein S-palmitoylation.
  - Suggested GO biological process terms: "fatty acid beta-oxidation", "acetyl-CoA metabolic process", "carnitine metabolic process", "transferrin transport", "receptor recycling", "protein palmitoylation", "cellular iron ion homeostasis".
  - Suggested GO molecular function: "carnitine O-acetyltransferase activity".
- **Protein dysfunction:** instability (Arg321His) or catalytic impairment in the active-site tunnel (Tyr110Cys, Val569Met). Val569Met corresponds to CPT2 p.Val605, a residue whose variation causes CPT2 deficiency (PMID 31448845).
- **Metabolites** (CHEBI labels): acetyl-CoA, acetylcarnitine, L-carnitine, coenzyme A, palmitoyl-CoA, iron(3+), lactate.
- **Therapeutic-relevant finding:** artesunate "rescued abnormal TfR1 palmitoylation in cultured fibroblasts of NBIA subjects" (PMID 29395073). CoA supplementation also reportedly increased TfR1 palmitoylation in CRAT- and PANK2-deficient fibroblasts; this comes from a page summary only.
- **Cell types** (CL labels): fibroblast (the only cell type studied), neuron, Purkinje cell (inferred from cerebellar atrophy), and skeletal muscle fiber (Leigh case and mouse data).
- **Immune involvement, epigenetics, and omics** (transcriptomics, proteomics, single-cell, CRISPR): none reported.

---

## 7. Anatomical structures affected

- **Body systems:** central nervous system as the primary site; peripheral nervous system (sensory neuropathy).
- **Brain regions** (UBERON labels; [MedGen](https://ncbi.nlm.nih.gov/medgen/1645224), OMIM synopsis):
  - basal ganglia (iron accumulation)
  - cerebellum (atrophy)
  - possibly globus pallidus and substantia nigra (unverified secondary source)
- **Muscle:** skeletal muscle shows respiratory-chain defects in the Leigh CRAT case (PMID 31448845).
- **Subcellular compartments** (GO cellular component labels): CRAT acts in mitochondria, peroxisomes and the ER (OMIM summary), so "mitochondrial matrix", "peroxisome" and "endoplasmic reticulum". Also "recycling endosome" and "lysosome" for TfR1 trafficking.
- **Lateralization:** not reported. Bilateral and symmetric involvement would be expected for NBIA, but this is not documented for this patient.

---

## 8. Temporal development

- **Onset:** childhood, insidious ("Childhood onset" HPO modifier; [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617917)). In the Leigh case, regression began "from the first months of age" and was subacute.
- **Progression:** progressive, ending in loss of ambulation. The rate, stages and duration are not documented.
- **Remission:** none reported.
- **Critical periods:** unknown.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617917)).
- **Prevalence:** ultra-rare, with one NBIA8 patient published to date in the retrieved literature. Searches for new CRAT patients reported in 2022–2025 found none.
- **Consanguinity:** present in the NBIA8 family (Turkish). The Leigh case had unrelated parents.
- **Penetrance, expressivity, anticipation, mosaicism, founder effects, carrier frequency:** no data. Expressivity may be variable: CRAT deficiency gave an NBIA picture in one case and Leigh syndrome in the other, though with different alleles.
- **Sex ratio:** both known CRAT patients are female, which is not informative at n = 2.

---

## 10. Diagnostics

- **Imaging:** brain MRI looking for basal ganglia iron, using iron-sensitive sequences, and for cerebellar atrophy. NBIA in general is "often suspected based on brain MRI evidence for increased basal ganglia iron" (Hayflick et al., Handb Clin Neurol 2018, PMID 29325618).
- **Laboratory tests:**
  - plasma lactate (raised)
  - plasma acylcarnitine profile (raised acetylcarnitine / short-chain acylcarnitines; Leigh case)
  - CRAT enzyme activity in fibroblasts (10.3% of control in the Leigh case)
  - CRAT immunoblot (absent protein with p.Arg321His)
  - muscle respiratory-chain enzyme assays
- **Research assays:** TfR1 palmitoylation (acyl-biotin exchange) and iron loading in fibroblasts (PMID 29395073).
- **Genetic testing:** exome sequencing identified both patients. CRAT is on the Genomics England NBIA panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/CRAT/)). mtDNA sequencing was used to exclude mitochondrial genome causes in the Leigh case. CMA, karyotype, FISH and repeat-expansion testing are not relevant except to exclude other diagnoses.
- **Differential diagnosis:** other NBIA genes (PANK2, PLA2G6, C19orf12, WDR45, FA2H, ATP13A2, COASY, FTL, CP, REPS1 and others), Leigh syndrome, and spinocerebellar ataxias. The clue that points to CRAT is the combination of brain iron, lactic acidosis and acylcarnitine abnormalities.
- **Diagnostic criteria and screening:** no standardized criteria exist, and there is no newborn screening.

---

## 11. Outcome and prognosis

There are no survival, mortality, quality-of-life or prognostic-biomarker data. The disease is progressive with loss of ambulation (OMIM synopsis). The Leigh-phenotype CRAT patient was alive at age 9 (PMID 31448845).

---

## 12. Treatment

- **Approved or disease-specific therapy:** none.
- **Preclinical:**
  - **Artesunate** (an antimalarial; NCIT label "Artesunate") restored TfR1 palmitoylation in NBIA fibroblasts in vitro (PMID 29395073). A patent by INSERM and partners covers TfR1-palmitoylation-enhancing drugs for NBIA ([USPTO 10874637](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10874637)). There is no clinical data.
  - **CoA supplementation** in fibroblasts (page summary only).
- **Rationale only (untested in NBIA8):**
  - L-carnitine or acetylcarnitine. In mice, acetylcarnitine improved exercise tolerance in a CrAT-dependent way, so it may not help when CRAT is absent (PMID 26154055).
  - Iron chelation (deferiprone), by analogy with other NBIA subtypes.
- **Supportive care:** physiotherapy, occupational therapy and speech therapy; management of dystonia, ataxia and tremor; mobility aids. NCIT labels: "Physical Therapy", "Occupational Therapy", "Speech Therapy".
- **Clinical trials:** none found for NBIA8 or CRAT.
- **Gene, cell, RNA, targeted or immune therapies; pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling:** autosomal recessive, so there is a 25% recurrence risk for carrier parents. Carrier testing of relatives, prenatal diagnosis or preimplantation genetic testing become possible once the familial variants are known. This is standard recessive counseling, not CRAT-specific guidance.
- **Screening, vaccination, public-health measures:** none applicable.

---

## 14. Other species

- No naturally occurring CRAT disease in animals was found. OMIA was not searched successfully.
- Orthologs exist across vertebrates, and NCBI lists CRAT orthologs ([NCBI Gene 1384 orthologs](https://ncbi.nlm.nih.gov/gene/1384/ortholog/)). Rat Crat is in RGD ([RGD 1303031](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=1303031)).
- Tyr110 and Val569 are "conserved throughout vertebrate evolution" (PMID 31448845).
- Zoonotic potential: not applicable.

---

## 15. Model organisms

**No model recapitulates NBIA8.** No germline Crat model with brain iron phenotyping was found. The available models are tissue-specific mouse knockouts:

| Model | Phenotype | Relevance |
|---|---|---|
| Skeletal-muscle Crat knockout mouse (Muoio et al., Cell Metab 2012, PMID 22560225) | Impaired glucose tolerance and metabolic flexibility; CrAT deficiency disrupts nutrient control of PDH | Supports the acetyl-CoA buffering and PDH inhibition mechanism (Branch B) |
| Same model, exercise (Seiler et al., Cell Metab 2015, PMID 26154055) | Reduced exercise tolerance. Contraction switches acetylcarnitine from "net production and efflux at rest to net uptake and consumption during exercise" | Energy-buffering role |
| AgRP-neuron Crat knockout (Reichenbach et al., FASEB J 2018, PMID 29932868; plus a 2018 Cell Reports paper whose PMID was not retrieved) | Altered fatty-acid use and adaptation to calorie restriction | Only neuronal Crat model; no neurodegeneration or iron phenotype reported |
| Patient fibroblasts and HeLa CRAT-siRNA cells (PMID 29395073) | Iron overload, reduced TfR1 palmitoylation, reduced β-oxidation | Cellular model of Branch A; used for drug testing (artesunate) |

- **Limitations:** no model shows brain iron, cerebellar atrophy or movement disorder. A germline or brain-specific Crat knockout with neuropathology is a gap.
- **Resources:** MGI, IMPC, ZFIN, FlyBase and WormBase are linked from OMIM 600184. Their specific allele contents were not retrieved.

---

## Key evidence quotes

- PMID 29395073 (Drecourt et al., AJHG 2018;102:266–277): "we ascribe iron overload to the abnormal recycling of transferrin receptor (TfR1)"; "artesunate, rescued abnormal TfR1 palmitoylation in cultured fibroblasts of NBIA subjects."
- PMID 31448845 (Laera et al., Hum Mutat, doi:10.1002/humu.23901): "Although a single recessive variant in CRAT has been recently associated with neurodegeneration with brain iron accumulation, our study reports the first kinetic analysis of naturally occurring CRAT variants and demonstrates the genetic basis of carnitine acetyltransferase deficiency in a case of mitochondrial encephalopathy."
- PMID 22560225 (Muoio et al., Cell Metab 2012): muscle-specific CrAT deletion "compromises glucose tolerance and metabolic flexibility" (title).

## Main gaps

- The NBIA8 patient's age at onset, sex confirmation, MRI pattern and disease course need the Drecourt Supplemental Note.
- There is no Orphanet subtype code, ICD code or MeSH term.
- ClinVar classifications for the three variants were not retrieved.
- No natural history, treatment or animal model of the brain disease exists.

## Sources
- [Drecourt et al. 2018, PMC5985451](https://pmc.ncbi.nlm.nih.gov/articles/PMC5985451)
- [Laera et al., Hum Mutat, accepted manuscript](https://ricerca.uniba.it/handle/11586/243398) · [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/humu.23901)
- [MedGen 1645224](https://ncbi.nlm.nih.gov/medgen/1645224)
- [CISMeF MIM_PH_617917](https://www.cismef.org/page/detail/en/MIM_PH_617917)
- [OMIM 600184 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/600184)
- [PanelApp CRAT](https://panelapp.genomicsengland.co.uk/panels/112/gene/CRAT/)
- [GeneCards CRAT](https://www.genecards.org/card/CRAT)
- [Muoio 2012, PubMed 22560225](https://pubmed.ncbi.nlm.nih.gov/22560225/)
- [Seiler 2015, PMC4754082](https://pmc.ncbi.nlm.nih.gov/articles/PMC4754082)
- [Reichenbach 2018, PubMed 29932868](https://pubmed.ncbi.nlm.nih.gov/29932868/)
- [Hayflick et al. 2018, PMC8235601](https://pmc.ncbi.nlm.nih.gov/articles/PMC8235601)
- [PhenoDis NBIA](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5576)
- [USPTO 10874637](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10874637)
- [NCBI Gene 1384 orthologs](https://ncbi.nlm.nih.gov/gene/1384/ortholog/)
- [RGD Crat](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=1303031)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 12 |
| On topic | 3 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31448845` *(abstract only)*: "the only member of the carnitine acyltransferase family to be active toward short-chain acyl groups ranging from two to four carbon atoms (C2 to C4)"
  - closest text in source: "By performing whole-exome sequencing in a girl affected by Leigh syndrome and her parents, we identified two heterozygous missense variants (p.Tyr110Cys and p.Val569Met) in the carnitine acetyltransferase (CRAT) gene, encoding an enzyme involved in the control of mitochondrial short-chain acyl-CoA concentrations"
- `PMID:31448845` *(abstract only)*: "10.3% of the activity in control fibroblasts"
  - closest text in source: "Biochemical assays revealed carnitine acetyltransferase deficiency in the proband-derived fibroblasts"
- `PMC:PMC5985451` *(abstract only)*: "deficient targeting of TfR1 to lysosomes"
  - closest text in source: "These observations suggest therapeutic strategies aimed at targeting impaired TfR1 recycling and palmitoylation in NBIA."
- `PMID:29325618` *(abstract only)*: "often suspected based on brain MRI evidence for increased basal ganglia iron"
  - closest text in source: "These rare disorders are often first suspected when increased basal ganglia iron is observed on brain magnetic resonance imaging"
- `PMID:31448845` *(abstract only)*: "conserved throughout vertebrate evolution"
  - Text part not found as substring: 'conserved throughout vertebrate evolution' (note: only abstract available for PMID:31448845, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:7829107` (1 mention) - Molecular cloning of cDNAs encoding human carnitine acetyltransferase and mapping of the corresponding gene to chromosome 9q34.1.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `crat`, `nbia`, `patient`, `iron`, `leigh`, `nbia8`, `gene`, `brain`, `variant`, `drecourt`, `fibroblast`, `cismef`, `syndrome`, `tfr1`, `disease`, `deficiency`, `atrophy`, `laera`, `cell`, `medgen`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0054764` (3 mentions) - the report calls it "MONDO"; MONDO calls it **neurodegeneration with brain iron accumulation 8**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.