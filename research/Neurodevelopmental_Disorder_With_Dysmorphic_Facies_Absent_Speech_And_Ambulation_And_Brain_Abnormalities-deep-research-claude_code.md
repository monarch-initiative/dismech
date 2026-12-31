---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T08:55:02.225560'
end_time: '2026-12-26T09:01:14.927886'
duration_seconds: 372.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder With Dysmorphic Facies, Absent Speech
    and Ambulation, and Brain Abnormalities
  mondo_id: MONDO:0975874
  category: Mendelian
  causal_genes: CHASERR
  omim_id: OMIM:621012
  synonyms: CHASERR haploinsufficiency; neurodevelopmental disorder caused by deletion
    of CHASERR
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
  web_search_requests: 2
  num_turns: 13
  total_cost_usd: 1.021814895
  session_id: 6b4d1ebf-ba65-43cb-a9cc-2d46e36bb393
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 139
  retrieval_calls: 138
  assistant_text_blocks: 1
citation_count: 4
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 82
  verified: 79
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 57
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:621012
  - MGI:1916420
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder With Dysmorphic Facies, Absent Speech and Ambulation, and Brain Abnormalities
- **MONDO ID:** MONDO:0975874 (if available)
- **Causal gene(s):** CHASERR
- **OMIM:** OMIM:621012
- **Synonyms:** CHASERR haploinsufficiency; neurodevelopmental disorder caused by deletion of CHASERR
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder With Dysmorphic Facies, Absent Speech and Ambulation, and Brain Abnormalities** covering all of the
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

# Research report: neurodevelopmental disorder with dysmorphic facies, absent speech and ambulation, and brain abnormalities (NEDFSAB), caused by CHASERR deletion

**Scope.** This report covers MONDO:0975874 (neurodevelopmental disorder with dysmorphic facies, absent speech and ambulation, and brain abnormalities), OMIM:621012. The causal gene is **CHASERR** (HGNC:48626), a long non-coding RNA gene at 15q26.1. It sits just upstream of *CHD2*, on the same strand. The disease is new: it was first described in 2024 in three patients (medRxiv preprint PMID 38496558, then NEJM PMID 39442041). Many sections below therefore say that no data exist.

**What I could and could not read:**
- I could not open the OMIM entry text, Orphanet, or ClinVar.
- The full texts of the main papers were cut off partway through the Results. Patient details come from the parts I could read (the abstract, the start of the Results, and Table 1 of the preprint).
- Statements that came only from a machine summary of the unread text are labelled **[unverified]**.
- PubMed and medRxiv pages would not load, so I could not quote the abstracts word for word. Quotes are short excerpts from PMC and Europe PMC copies.

---

## 1. Disease information

**Overview.** This is an early-onset syndromic neurodevelopmental disorder. It is caused by heterozygous de novo deletions that remove the promoter and first three exons of CHASERR. The deletions spare *CHD2* but lead to its overexpression in cis (on the same chromosome).
- The NEJM paper describes children with "a de novo deletion in the CHASERR locus" and "a phenotype that is distinct from the phenotypes of patients with CHD2 haploinsufficiency" (Ganesh et al., N Engl J Med 2024;391(16):1511-1518; PMID 39442041; DOI 10.1056/NEJMoa2400718; PMC11826417).
- The core features in all three children were:
  - severe encephalopathy
  - cerebral cortical atrophy
  - hypomyelination
  - inability to speak words or walk on their own

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0975874 (neurodevelopmental disorder with dysmorphic facies, absent speech and ambulation, and brain abnormalities) | OLS4 lookup |
| OMIM (disease) | 621012 | [LOVD](https://databases.lovd.nl/shared/diseases/07128) (search result) |
| OMIM (gene) | 620993 | HGNC REST |
| Orphanet, ICD-10, ICD-11, MeSH | None found / not retrieved | — |

**Synonyms:**
- NEDFSAB (the LOVD abbreviation)
- CHASERR haploinsufficiency
- Neurodevelopmental disorder caused by deletion of CHASERR
- "Novel syndromic neurodevelopmental disorder caused by de novo deletion of CHASERR" (preprint title, PMID 38496558)

**Source of the evidence.** Everything comes from individual patient reports: three unrelated children, found through trio genome sequencing in research programmes that included the Undiagnosed Diseases Network (author list of PMID 38496558). There are no registries or aggregate datasets.

## 2. Etiology

**Cause.** The disease is genetic. It is caused by heterozygous, de novo, Alu-mediated structural deletions at CHASERR:

| Patient | Deletion size | Breakpoint features |
|---|---|---|
| 1 | 22 kb | Between AluSg and AluYb8; 40 bp microhomology |
| 2 | 8.4 kb | Near AluJr/AluSx3; 8 bp microhomology; paternal chromosome |
| 3 | 25 kb | Between AluSx and AluSz; 20 bp microhomology |

- All three deletions overlap the CHASERR promoter and first three exons and do not include *CHD2* (PMID 39442041; PMC10942497).
- The NEJM paper says the Patient 1 deletion was "generated by recombination between two Alu repeats."

**Risk factors.** No environmental or demographic risk factors are known. Because all three cases arose de novo, family history is not a risk factor. Alu-rich sequence around the locus is a structural predisposition to these deletions. The NEJM paper notes the microhomology maps to "a known recombination hotspot within SINE–Alu elements."

**Protective factors and gene–environment interactions.** None reported.

## 3. Phenotypes

Frequencies below are out of the three reported patients (PMID 39442041; Table 1 and text of PMC10942497). Onset is in infancy; Patient 1 had encephalopathy noted within 2 months. Severity is severe in all. The course appears stable or worsening: brain atrophy and head-growth decline appeared over infancy and the toddler years. No deaths were reported in the text I read.

| Phenotype | HPO | Frequency | Notes |
|---|---|---|---|
| Severe global developmental delay | HP:0011344 (Severe global developmental delay) | 3/3 | |
| Severe intellectual disability | HP:0010864 (Severe intellectual disability) | 3/3 (Patients 1 and 2 described) | |
| Absent speech | HP:0001344 (Absent speech) | 3/3 | "None could communicate with words" (NEJM); Patient 3 makes vocalizations only |
| Inability to walk | HP:0002540 (Inability to walk) | 3/3 | Patients 2 and 3 could not sit; no HPO term found for "inability to sit" |
| Encephalopathy | HP:0001298 (Encephalopathy) | 3/3 | |
| Cerebral cortical atrophy | HP:0002120 (Cerebral cortical atrophy) | 3/3 | |
| CNS hypomyelination / dysmyelination | HP:0003429 (CNS hypomyelination); HP:0011400 (Abnormal CNS myelination) | 3/3 | Patient 2's infant MRI was normal; dysmyelination appeared later |
| Thin corpus callosum | HP:0033725 (Thin corpus callosum) | 3/3 | |
| Reduced brainstem volume | HP:0002365 (Hypoplasia of the brainstem) | 2/3 (Patients 1 and 2) | |
| Optic atrophy | HP:0000648 (Optic atrophy) | 3/3 per NEJM | Patient 1 also had hypoplastic optic nerves, chiasm and tracts: HP:0000609 (Optic nerve hypoplasia) |
| Generalized / axial hypotonia | HP:0001290 (Generalized hypotonia); HP:0008936 (Axial hypotonia) | Patient 1 generalized; Patient 2 axial | Patient 3's tone at birth was "Normal" |
| Limb hypertonia, hyperreflexia, dystonia | HP:0002509 (Limb hypertonia); HP:0001347 (Hyperreflexia); HP:0001332 (Dystonia) | 1/3 (Patient 2) | Dystonia treated with trihexyphenidyl |
| Seizures / infantile spasms | HP:0001250 (Seizure); HP:0012469 (Infantile spasms) | 2/3 (Patients 1 and 3) | Patient 1: hypsarrhythmia, HP:0002521 (Hypsarrhythmia), and later a Lennox–Gastaut diagnosis; polyspike-wave discharges, HP:0002392 (EEG with polyspike wave complexes) |
| Diffuse EEG slowing | HP:0010845 (EEG with generalized slow activity) | Patients 1 and 2; posterior slowing in Patient 3 | |
| Hypertelorism | HP:0000316 (Hypertelorism) | 3/3 | |
| Anteverted nares | HP:0000463 (Anteverted nares) | 3/3 | |
| Long philtrum | HP:0000343 (Long philtrum) | 3/3 | |
| Low-set ears | HP:0000369 (Low-set ears) | Listed as a shared feature (NEJM) | |
| Upslanted palpebral fissures; micrognathia | HP:0000582 (Upslanted palpebral fissure); HP:0000347 (Micrognathia) | 1/3 (Patient 1) | |
| Thick eyebrows, hypertrichosis | HP:0000574 (Thick eyebrow); HP:0000998 (Hypertrichosis) | 1/3 (Patient 2) | |
| Adducted thumbs / distal arthrogryposis | HP:0001181 (Adducted thumb); HP:0005684 (Distal arthrogryposis) | Patient 2 adducted thumbs; Patient 3 distal arthrogryposis | |
| Postnatal growth retardation / short stature | HP:0008897 (Postnatal growth retardation); HP:0004322 (Short stature) | 2/3 | Patient 1 height <1st percentile at age 2; Patient 3 height 2nd percentile |
| Acquired microcephaly (falling head circumference) | HP:0000252 (Microcephaly) | 2/3 | Head circumference at the 1st percentile at age 2 in Patients 1 and 3; normal or large at birth |
| Feeding difficulties / poor weight gain | HP:0011968 (Feeding difficulties); HP:0001508 (Failure to thrive) | 1/3 (Patient 2) | |
| Vesicoureteral reflux | HP:0000076 (Vesicoureteral reflux) | 2/3 (Patients 1 and 3) | Patient 3 needed a vesicostomy |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 1/3 (Patient 3) | |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 1/3 (Patient 1) | Possibly explained by a separate CITED2 p.Glu234Ala variant |

**Quality of life.** No formal measures have been reported. Absent speech, inability to walk or sit, and refractory spasms imply complete lifelong dependence on carers. This is an inference from the clinical picture.

## 4. Genetic and molecular information

**Gene record (HGNC REST)**

| Field | Value |
|---|---|
| Symbol and HGNC ID | CHASERR, HGNC:48626 |
| Full name | CHD2 adjacent suppressive regulatory RNA |
| Previous symbol | LINC01578 |
| Alias | TGCB |
| Locus type | RNA, long non-coding |
| Location | 15q26.1 |
| Entrez Gene | 100507217 (not confirmed directly in NCBI Gene) |
| Ensembl | ENSG00000272888 |
| RefSeq | NR_037601 |
| OMIM (gene) | 620993 |
| Mouse orthologue | MGI:1916420 |

**Variant class.** All known pathogenic variants are germline heterozygous deletions (structural variants of 8.4–25 kb) that remove the promoter and exons 1–3. No single-nucleotide variants have been reported. ClinVar and ACMG classifications were not retrieved.
- Patient 1's deletion was missed by chromosomal microarray, exome sequencing and episignature testing. It was found by trio genome sequencing and confirmed by PacBio long-read sequencing (PMC10942497).

**Population frequency.** The preprint calls the deletions "ultra-rare." I did not retrieve gnomAD-SV data. *CHD2* has a pLI of 1.0 (NEJM) and a LOEUF of 0.17 (preprint). The preprint's pTriplo score of 0.986 is **[unverified]**.

**Functional consequence.** The deletions cause loss of function of the CHASERR locus and gain of *CHD2* expression in cis.
- CHASERR RNA in whole blood: 6.95 TPM in Patient 1 vs 23.92 TPM in an unaffected sibling.
- CHD2 RNA in whole blood: 23.9 TPM in the proband vs 18.17 TPM in the sibling.
- CHD2 protein in iPSCs was raised "by a factor of 1.8 and 1.7" in Patients 1 and 2 (NEJM).
- There was "consistent allelic imbalance across all phasable variants" favouring the *CHD2* allele on the same chromosome as the deletion. This was seen in blood, fibroblasts, iPSCs and neural progenitors (NEJM).

**Possible microprotein.** CHASERR also encodes a 41-amino-acid microprotein, TGCB. All pathogenic deletions remove its coding sequence, "raising the possibility that loss of this microprotein contributes." This is a hypothesis (Bonilauri & Yang, Biochimie 2026; PMID 42833609).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. Episignature testing in Patient 1 was normal.

## 5. Environmental information

No environmental, lifestyle or infectious contributors are known or expected. This is a de novo structural genetic disorder.

## 6. Mechanism and pathophysiology

### Causal chain
1. **Alu–Alu recombination** (non-allelic homologous recombination or microhomology-mediated repair) produces a de novo heterozygous deletion of the CHASERR promoter and exons 1–3. This is shown at the breakpoint level (PMID 39442041).
2. **The deletion abolishes transcription of CHASERR from that allele.** This leads to reduced CHASERR RNA, which is demonstrated in patient blood.
3. **Loss of CHASERR transcription removes its repression of *CHD2*, acting only in cis.** This results in raised *CHD2* mRNA from the allele on the same chromosome. It is shown by allele-specific expression in patient cells. The cis-only mechanism was shown in mouse: "Chaserr production represses Chd2 expression solely in cis" (Rom et al., Nat Commun 2019; PMID 31704914; DOI 10.1038/s41467-019-13075-8).
4. **More *CHD2* mRNA leads to about 1.7–1.8-fold more CHD2 protein**, a chromatin remodeller. This is shown in patient iPSCs.
5. **Excess CHD2 causes genome-wide transcriptional interference.** In mice, higher CHD2 inhibits "promoters found downstream of highly expressed genes" (PMID 31704914). In the human disease this step is **inferred from the mouse model**.
6. **Disturbed gene expression during brain development** (cortical development, and possibly oligodendrocyte or myelination programmes) **leads to cortical atrophy, hypomyelination, a thin corpus callosum and optic atrophy.** This step is **inferred**; no human brain tissue or oligodendrocyte data exist.
7. **Brain damage leads to the clinical picture:** encephalopathy, severe developmental delay and intellectual disability, absent speech and walking, and (in a branch seen in 2 of 3 patients) infantile spasms or epileptic encephalopathy.
   - A separate branch outside the brain (growth failure, vesicoureteral reflux, distal arthrogryposis) has no known mechanism.
   - A further branch would apply if loss of the TGCB microprotein contributes. This is hypothetical (PMID 42833609).

**Bidirectional dosage sensitivity.** Too little CHD2 (*CHD2* haploinsufficiency, developmental and epileptic encephalopathy 94, MONDO:0014150) and too much CHD2 (CHASERR deletion) cause different disorders.
- The authors conclude "CHD2 has bidirectional dosage sensitivity in human disease" (PMID 39442041).
- *CHD2* haploinsufficiency features "generalized convulsive epilepsy," "growth retardation is not seen," and MRI is "typically normal." Its developmental delay is "much less severe than those in the children with CHASERR haploinsufficiency" (NEJM).

**Mouse mechanism details (PMID 31704914)**
- Chaserr is "a highly conserved long noncoding RNA transcribed from a region near the transcription start site of Chd2 and on the same strand."
- A dox-induced *Chaserr* cDNA expressed from elsewhere did not repress *Chd2*. Either the RNA made at the locus or the act of transcription is required.
- Changes in chromatin accessibility tracked the distance to an upstream, same-strand gene's transcription end site (Spearman R = 0.2). The effect disappeared when *Chd2* was also mutated.

**Other molecular findings**
- CHASERR and CHD2 are both highly expressed in naive and regulatory T cells. Loss of CHASERR is followed by a transient rise in CHD2, which cyclosporine A dampened in vitro (Budkina et al., Front Immunol 2025; PMID 41306969).
- No metabolic, immune or proteomic profiling has been done in patients.

**Suggested terms**
- GO: GO:0006338 (chromatin remodeling); GO:0010629 (negative regulation of gene expression); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0007420 (brain development); GO:0021987 (cerebral cortex development); GO:0022010 (central nervous system myelination); GO:0048709 (oligodendrocyte differentiation)
- CL: CL:0000540 (neuron); CL:0000128 (oligodendrocyte), inferred; CL:0011020 (neural progenitor cell); CL:0000057 (fibroblast)

## 7. Anatomical structures affected

**Organs and body systems**
- Primary: the brain, UBERON:0000955 (brain), within the central nervous system, UBERON:0001017 (central nervous system):
  - UBERON:0000956 (cerebral cortex), which shows atrophy
  - UBERON:0003544 (brain white matter), which shows hypomyelination
  - UBERON:0002336 (corpus callosum), which is thin
  - UBERON:0002298 (brainstem), which has reduced volume
  - the optic nerve, which shows atrophy (no exact UBERON label match found)
- Secondary:
  - UBERON:0001456 (face): dysmorphic features
  - UBERON:0000056 (ureter): vesicoureteral reflux
  - limbs: distal arthrogryposis
  - possibly UBERON:0000948 (heart): atrial septal defect in one patient, likely from a different gene

**Subcellular level.** GO:0005634 (nucleus) and GO:0000785 (chromatin), where CHD2 acts and CHASERR is transcribed. Brain findings are bilateral and diffuse.

## 8. Temporal development

- **Onset:** congenital or early infantile. Head size at birth was normal, then fell to the 1st percentile by age 2 in two patients. Spasms began in infancy.
- **Progression:** dysmyelination and atrophy became more visible on repeat MRI (Patients 2 and 3), suggesting a worsening course in early childhood.
- **Lifelong course and critical periods:** long-term natural history is unknown. The mouse model points to a postnatal critical window: *Chaserr* is "required for postnatal, but not embryonic, survival" (PMID 31704914).
- **Remission:** none reported.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance). This is inferred from the heterozygous de novo deletions; I did not retrieve OMIM's own field. All 3 cases were de novo, and all parents were non-consanguineous.
- **Prevalence and incidence:** unknown. Only 3 patients are published as of the sources retrieved.
- **Sex:** 1 female and 2 males.
- **Penetrance, anticipation, founder effects, carrier frequency:** not applicable or unknown. Germline mosaicism in a parent has not been reported but cannot be excluded.
- **Mouse heterozygotes:** severe growth retardation and fewer surviving pups than expected (about 25% vs the expected 50% in +/- × +/+ crosses), suggesting high penetrance in mice (PMID 31704914).

## 10. Diagnostics

- **Genetic testing:**
  - Trio **genome sequencing** (NCIT:C101294 (Whole Genome Sequencing)) is the method of choice.
  - Exome sequencing, gene panels and standard microarray can miss these small non-coding deletions. In Patient 1, microarray, trio exome and episignature tests were all normal (PMC10942497).
  - Northwestern notes that detection "can be achieved through whole genome sequencing, as protein-coding and exon-only tests may miss the region" ([Northwestern](https://www.feinberg.northwestern.edu/sites/autism-neurodevelopment/disease-genes/CHASERR.html)).
  - Long-read sequencing can define breakpoints.
- **Functional support:** RNA-seq from blood or fibroblasts shows reduced CHASERR and allele-skewed CHD2 expression, a possible confirmatory test (PMID 39442041).
- **Imaging:** brain MRI showing cortical atrophy, hypomyelination or dysmyelination, a thin corpus callosum, small brainstem and optic pathway hypoplasia.
- **EEG:** hypsarrhythmia, polyspike-wave discharges, diffuse slowing.
- **Differential diagnosis:**
  - *CHD2* haploinsufficiency (MONDO:0014150): milder delay, normal MRI, no growth failure
  - hypomyelinating leukodystrophies
  - other developmental and epileptic encephalopathies
- **Clinical criteria and screening:** none exist. Newborn or carrier screening is not applicable.

## 11. Outcome and prognosis

- **Survival and life expectancy:** no data. No deaths were reported in the text I read; patients were described up to about age 2.
- **Morbidity:** profound. Patients do not speak, walk or (in 2 of 3) sit. They have refractory spasms in 2 of 3, optic atrophy, and growth failure.
- **Complications:** renal complications of vesicoureteral reflux (one patient needed a vesicostomy), feeding difficulty, and drug-resistant epilepsy. Patient 3's spasms did not respond to levetiracetam or vigabatrin.
- **Prognostic factors:** unknown. Mouse heterozygotes show neonatal lethality and growth retardation (PMID 31704914).

## 12. Treatment

**Current care is supportive and symptom-based only.**
- **Anti-seizure drugs** (NCIT:C264 (Anticonvulsant Agent)): CHEBI:6437 (levetiracetam), CHEBI:31413 (clobazam) and CHEBI:63638 (vigabatrin). Patient 1's spasms partly improved; Patient 3 did not respond (PMC10942497).
- **Dystonia:** CHEBI:9720 (Trihexyphenidyl), with incomplete response (Patient 2).
- **Surgery:** vesicostomy for vesicoureteral reflux (Patient 3).
- **Rehabilitation:** physiotherapy, occupational therapy and speech or communication therapy would be standard. These are not specifically reported for this disease. Suggested terms: NCIT:C15302 (Physical Therapy) and NCIT:C121351 (Occupational Therapy). Gastrostomy (NCIT:C52006 (Gastrostomy)) may be relevant for feeding difficulty; this is inferred.

**Targeted therapy ideas (preclinical only)**
- The logical approach would be to lower CHD2. The authors warn that CHD2 dosage must be kept within a narrow range **[unverified summary]**.
- Cyclosporine A reduced the CHD2 rise after CHASERR knockdown in T cells in vitro. The authors propose this as a "potential therapeutic strategy for conditions involving CHASERR deficiency" (PMID 41306969). There is no clinical evidence.
- Pharmacogenomics, gene therapy and cell therapy: none.
- Clinical trials: none. Northwestern notes there are no trials ([Northwestern](https://www.feinberg.northwestern.edu/sites/autism-neurodevelopment/disease-genes/CHASERR.html)).

**Related work aimed at the opposite condition (*CHD2* haploinsufficiency).** These approaches inhibit CHASERR to raise CHD2. They are not treatments for NEDFSAB.
- Antisense oligonucleotides (NCIT:C1291 (Antisense Oligonucleotides)) targeting motifs in CHASERR's last exon produce a CHASERR–CHD2 fusion transcript that raises CHD2 protein. Perinatal dosing improved behaviour in *Chd2*+/- mice (Ross et al., bioRxiv 2025, DOI 10.1101/2025.05.28.656657).
- A patient-advocacy roadmap describes CHASERR as "a potential therapeutic target" for CHD2 disorders (Prince et al., Ther Adv Rare Dis 2024; PMID 39391213).
- These studies matter because they show CHD2 dosage can be adjusted by acting on CHASERR.

## 13. Prevention

- **Primary prevention:** not possible; the deletions arise de novo.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)): recurrence risk for parents is low but not zero because of possible germline mosaicism. An affected person's offspring would have a 50% risk, though reproduction is unlikely. Prenatal or preimplantation testing is possible once the familial deletion is known.
- **Early detection:** early genome sequencing in infants with unexplained encephalopathy and hypomyelination.
- **Tertiary prevention:** seizure control, renal and urological follow-up for reflux, ophthalmology review, nutritional support.

## 14. Other species and natural disease

- **Species:** NCBITaxon:9606 (Homo sapiens). No naturally occurring animal disease is recorded; OMIA was not searched successfully.
- **Conservation:** *Chaserr*'s position next to *Chd2*, its exon–intron structure and parts of its sequence "are conserved throughout vertebrates," which "makes it one of the most conserved mammalian lncRNAs" (PMID 31704914).
- **Orthologues:** mouse *Chaserr* (MGI:1916420), NCBITaxon:10090 (Mus musculus). Conservation in fish such as NCBITaxon:7955 (Danio rerio) is suggested by the "throughout vertebrates" statement but was not checked directly.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Mouse *Chaserr* knockout** (Rom et al. 2019; PMID 31704914)
- Made by CRISPR deletion of the promoter and first exon (1,032 and 1,142 bp alleles in two strains).
- **Homozygous −/−:** no surviving −/− pups out of 38 from het × het crosses. Embryos appear in Mendelian ratios, so death is postnatal.
- **Heterozygous +/−:** "severe growth retardation," occasional malocclusion and neonatal death. Fat depletion, kyphosis and thymic depletion were seen but were not highly penetrant.
- *Chd2* mRNA was raised about 1.5-fold in heterozygous tissues and more than 2-fold in −/− fibroblasts, with "strong upregulation" of protein.
- **Rescue:** adding a *Chd2* frameshift allele (Chd2^m) brought survival back to Mendelian ratios (38 of 137 double mutants, P = 0.2) and normalised weight. This shows the phenotype is driven by excess CHD2.
- **Match to the human disease:** the model reproduces CHD2 overexpression in cis, growth failure and early lethality. Brain imaging, myelination and seizure studies were not reported in the text read. The model is a full-locus deletion rather than a copy of the human 8–25 kb deletions.

**Cell models**
- Patient-derived iPSCs, iPSC-derived neural progenitors and fibroblasts from Patients 1 and 2 (PMID 39442041).
- Mouse embryonic stem cells and neurons derived from them, mouse embryonic fibroblasts, and Neuro2a cells. In Neuro2a cells, LNA gapmer knockdown of *Chaserr* (about 75%) raised CHD2 (PMID 31704914).

**Uses and resources.** These models are used to study cis regulation by lncRNAs, CHD2 dosage effects, and CHASERR-targeting antisense oligonucleotides. The mouse gene record is at MGI (MGI:1916420). Repository holdings in IMSR or MMRRC were not checked.

---

## Key references
- Ganesh VS, Riquin K, Chatron N, … Ulitsky I, Carvill GL, O'Donnell-Luria A. Neurodevelopmental Disorder Caused by Deletion of CHASERR, a lncRNA Gene. *N Engl J Med* 2024;391:1511-1518. PMID 39442041; PMC11826417; https://pubmed.ncbi.nlm.nih.gov/39442041/
- Ganesh VS et al. Novel syndromic neurodevelopmental disorder caused by de novo deletion of CHASERR, a long noncoding RNA. *medRxiv* 2024. PMID 38496558; PMC10942497; DOI 10.1101/2024.01.31.24301497
- Rom A, Melamed L, Gil N, … Ulitsky I. Regulation of CHD2 expression by the Chaserr long noncoding RNA gene is essential for viability. *Nat Commun* 2019;10:5092. PMID 31704914; https://pmc.ncbi.nlm.nih.gov/articles/PMC6841665/
- Ross CJ et al. Inducible formation of fusion transcripts upregulates haploinsufficient CHD2 gene expression. *bioRxiv* 2025. DOI 10.1101/2025.05.28.656657
- Prince S et al. A roadmap to cure CHD2-related disorders. *Ther Adv Rare Dis* 2024. PMID 39391213
- Budkina A et al. CHASERR-CHD2 dynamics in T cell quiescence and its modulation by cyclosporine. *Front Immunol* 2025. PMID 41306969
- Bonilauri B, Yang X. Discovery of the TGCB microprotein translated from the lncRNA CHASERR. *Biochimie* 2026. PMID 42833609
- Deletions in the Chaserr Gene Linked to Neurodevelopmental Disorder. *Am J Med Genet A* 2025;197:e63736. PMID 39935044 (no abstract available; content not reviewed)
- Northwestern CHASERR gene page: https://www.feinberg.northwestern.edu/sites/autism-neurodevelopment/disease-genes/CHASERR.html
- LOVD disease entry: https://databases.lovd.nl/shared/diseases/07128

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 10 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1056/NEJMoa2400718`: "a phenotype that is distinct from the phenotypes of patients with CHD2 haploinsufficiency"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 82 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 58 |
| Terms named correctly | 57 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0014150` (2 mentions) - the report calls it "CHD2* haploinsufficiency"; MONDO calls it **developmental and epileptic encephalopathy 94**, and lists "CHD2 myoclonic encephalopathy" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1916420` - called "Mouse orthologue", "Chaserr", "Orthologues:** mouse *Chaserr"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621012` (1 mention)
- `MGI:1916420` (3 mentions), reported as "Mouse orthologue", "Chaserr", "Orthologues:** mouse *Chaserr"

79 of 82 terms resolved to a current term; the rest could not be looked up either way.