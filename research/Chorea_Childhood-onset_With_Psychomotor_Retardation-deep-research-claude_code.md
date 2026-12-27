---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:42:11.768051'
end_time: '2026-12-24T08:52:03.000675'
duration_seconds: 591.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Chorea, Childhood-Onset, With Psychomotor Retardation
  mondo_id: MONDO:0014839
  category: Mendelian
  causal_genes: GPR88
  omim_id: OMIM:616939
  synonyms: chorea, childhood-onset, with psychomotor retardation; COCPMR; COCPMR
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
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 1.7911393649999998
  session_id: 2b899695-470f-4d92-b0b0-7d8195e8cf93
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 65
  retrieval_calls: 62
  assistant_text_blocks: 13
citation_count: 24
reference_validation:
  total_references: 22
  verified: 20
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.091
  relevance_assessed: 20
  on_topic: 9
  unresolved_references:
  - DOI:10.1212/NXG.0000000000000064
  - DOI:10.1016/j.biopsych.2015.05.020
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 22
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:10090
    reported_labels:
    - "Principal model \u2014 constitutive `Gpr88` knockout mouse"
    - Mus musculus
    ontology_label: Mus musculus
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - OMIM:616939
  - UMLS:C4310787
  - MGI:1927653
  - MEDGEN:934754
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Chorea, Childhood-Onset, With Psychomotor Retardation
- **MONDO ID:** MONDO:0014839 (if available)
- **Causal gene(s):** GPR88
- **OMIM:** OMIM:616939
- **Synonyms:** chorea, childhood-onset, with psychomotor retardation; COCPMR; COCPMR
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Chorea, Childhood-Onset, With Psychomotor Retardation** covering all of the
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

I'll research this rare disease. Let me start by loading the search tool and running initial searches.

Let me fetch the primary literature and key database entries.

Web pages are bot-blocked. Let me use the NCBI E-utilities API directly, which doesn't hit the HTML interstitial.

Bash curl needs approval I can't get non-interactively. Let me use the WebFetch agent on the E-utilities and PMC URLs, which aren't bot-blocked.

Let me get the full text of the primary paper and key reviews from PMC/EuropePMC.

EuropePMC timed out; let me retry it, fetching one at a time.

I could not retrieve the Alkufri 2016 full text. The retry you asked for also timed out.

**URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4830197/fullTextXML`
- **Attempt 1:** timed out ("No data for 30s. The site or this network isn't answering.")
- **Attempt 2 (single retry):** timed out again with the same message.
- **Attempt 3 (your retry):** timed out again with the same message.

Three timeouts with no response from the server means I should stop here. I have not tried the PMC page fallback for this request, because it already returned a reCAPTCHA interstitial with no article text (see my previous report).

Because of this, I have no sisters' descriptions, seizure, dysmorphism, head circumference, MRI, EEG, acanthocyte, metabolic, variant, zygosity, or control-frequency information to report, and no quotes from the Results or Discussion.

The PMC6326993 review is also still unread. Its EuropePMC endpoint returned a 502 and then a timeout, and its PMC page is behind the same interstitial.

**Next steps:** the network path to ebi.ac.uk may be down, so checking it later may help. Alternatively, a copy of the paper pasted in or saved locally would let me extract the sections you need.

EuropePMC is unreachable through the proxy. Let me check the proxy README and run targeted searches for the remaining gaps in parallel.

I have strong material. Let me get the cross-reference identifiers (MedGen/MONDO/Orphanet) and try the full clinical details once more via alternate routes.

EuropePMC full-text times out (large XML). Let me get the MONDO cross-references and a few more recent/relevant abstracts via APIs that work.

I have the identifiers (MONDO:0014839, OMIM:616939, UMLS:C4310787, MedGen 934754; no Orphanet/ICD). Let me look up the specific ontology term IDs so I can suggest them accurately, rather than from memory.

Let me grab a few final ontology IDs for the model-organism and treatment sections.

I now have enough well-sourced material. Writing the report inline.

---

# Research Report: Chorea, Childhood-Onset, With Psychomotor Retardation (COCPMR)

**Causal gene: `GPR88` (HGNC:4539).** MONDO:0014839 (chorea, childhood-onset, with psychomotor retardation) · OMIM #616939.

> **Interpretation note / scope statement.** This is an extraordinarily rare, provisionally defined autosomal-recessive disorder. The entire human clinical evidence base derives from **a single consanguineous Palestinian family (4 affected sisters)** reported by Alkufri et al., *Neurology: Genetics*, 2016 (PMID 27123486; PMC4830197; DOI 10.1212/NXG.0000000000000064). OMIM flags the phenotype with a "?" (provisional gene–disease relationship). Accordingly, most sections below are necessarily thin on human data, and I have supplemented disease-level facts with `GPR88` gene biology and model-organism literature, clearly labeled as such. I was unable to retrieve the full text of the primary paper verbatim (NCBI/PMC/EuropePMC were bot-blocked or timed out through the available proxy); where I rely on the abstract (retrieved via NCBI E-utilities) versus secondary summaries, I say so, and I avoid stating per-patient details I could not confirm.

---

## 1. Disease Information

**Overview.** COCPMR is a monogenic (Mendelian), autosomal-recessive neurodevelopmental movement disorder. Affected individuals show psychomotor/developmental delay apparent in infancy, marked speech delay and learning disability, and then develop a hyperkinetic movement disorder (chorea) in later childhood (around 8–9 years of age). It was first and (per the sources retrieved) only described in four sisters from a consanguineous Palestinian family, in whom a homozygous truncating variant in `GPR88` was identified by exome sequencing (Alkufri et al. 2016, PMID 27123486). `GPR88` encodes an orphan, striatum-enriched G-protein-coupled receptor, which provides a plausible biological link to a striatal (basal-ganglia) movement disorder.

**Key identifiers** (all retrieved this session):
- **MONDO:** MONDO:0014839 (chorea, childhood-onset, with psychomotor retardation) — label and cross-references confirmed via EBI OLS4.
- **OMIM (phenotype):** #616939 (COCPMR), provisional ("?"), phenotype mapping key 3.
- **OMIM (gene):** *607468 (`GPR88`).
- **UMLS CUI:** C4310787 (cross-referenced by MONDO as equivalentTo).
- **MedGen:** 934754 / concept C4310787.
- **KEGG DISEASE:** H02367 ("Chorea, childhood-onset, with psychomotor retardation") — seen in search index; the KEGG REST entry itself could not be fetched through the proxy.
- **Orphanet / ICD-10 / ICD-11 / MeSH / DOID:** **No cross-reference found.** The MONDO record lists only MEDGEN, OMIM, and UMLS xrefs; it contains no Orphanet, ICD, MeSH, or DOID codes (OLS4 MONDO term record). Treat the absence of an Orphanet/ICD code as "not available" rather than negative evidence.

**Synonyms / alternative names:** COCPMR; "chorea, childhood-onset, with psychomotor retardation." The `GPR88` gene carries the aliases **STRG** and **COCPMR** (NCBI Gene 54112), and the protein is historically called the "striatum-specific G-protein coupled receptor."

**Source type.** Individual-patient-derived (a single consanguineous kindred, EHR/clinical-exam level), subsequently aggregated into disease-level resources (OMIM, MONDO, MedGen, MalaCards, KEGG). This is a clinically small, aggregated entry, not a population dataset.

Sources: [OMIM 616939](https://omim.org/entry/616939) · [Alkufri 2016, PubMed](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [NCBI Gene 54112](https://www.ncbi.nlm.nih.gov/gene/54112) · [MalaCards](https://www.malacards.org/card/chorea_childhood_onset_with_psychomotor_retardation) · [KEGG H02367](https://www.kegg.jp/entry/H02367)

---

## 2. Etiology

**Primary cause — genetic (monogenic, autosomal recessive).** The disorder is attributed to biallelic (homozygous) loss-of-function of `GPR88`. Alkufri et al. identified a homozygous nonsense variant **p.Cys291Ter (p.C291X; c.873C>A; rs875989788)** in `GPR88`, which segregated with disease in the family and was absent from a large control cohort (Alkufri et al. 2016, PMID 27123486; OMIM allelic variant 607468.0001). Because this is a truncating (nonsense) variant in a single-exon-dominant GPCR, the predicted consequence is **loss of function** of the receptor. The authors explicitly note that direct functional characterization in humans was still needed, i.e., the loss-of-function mechanism is strongly inferred but not experimentally demonstrated in patient tissue.

**Risk factors.**
- **Genetic:** The single known causal determinant is homozygosity for a pathogenic `GPR88` variant. The strongest *risk factor* is therefore **consanguinity / autosomal-recessive carrier status** — the index family was consanguineous (Alkufri et al. 2016). No susceptibility loci, modifier genes, or GWAS associations for this specific disease have been reported (none retrieved). (Note: common-variant work implicates `GPR88` as a risk locus for ADHD/impulsivity — Ben Hamida et al. 2022, PMID 36075963 — but that is a separate, non-Mendelian association, not COCPMR.)
- **Environmental:** None identified or implicated. This is a purely genetic disorder as currently understood.

**Protective factors.** None reported (genetic or environmental). Not studied — the cohort is too small.

**Gene–environment interactions.** None reported for this disease. Not applicable at the current evidence level.

Ontology notes: inheritance HP:0000007 (Autosomal recessive inheritance); gene HGNC:4539.

Sources: [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [OMIM 616939](https://omim.org/entry/616939) · [Ben Hamida 2022, Mol Psychiatry](https://www.nature.com/articles/s41380-022-01738-w)

---

## 3. Phenotypes

Human phenotype data derive entirely from the four affected sisters (Alkufri et al. 2016). Frequencies below are qualitative; with n=4 from one family, "present in all" cannot be generalized to the disease. I report the abstract-level and secondary-summary features; I was unable to retrieve a verbatim per-sister clinical table.

| Phenotype | Type | Suggested HPO term | Onset / course | Frequency (this kindred) |
|---|---|---|---|---|
| **Chorea** (involuntary hyperkinetic movements) | Clinical sign (movement disorder) | HP:0002072 (Chorea) | Childhood onset ~8–9 yr; progressive over decades | Core/defining feature |
| **Global developmental delay / psychomotor retardation** | Developmental | HP:0001263 (Global developmental delay) | Apparent in infancy | Core feature |
| **Intellectual disability / learning disability** | Cognitive | HP:0001249 (Intellectual disability) | From childhood | Present |
| **Marked speech delay** | Developmental (language) | HP:0000750 (Delayed speech and language development) | From early childhood; progressing to mutism | Present (marked) |
| **Rigidity (late)** | Clinical sign | HP:0002063 (Rigidity) | Adulthood (late course) | Reported (late stage) |
| **Flexion contractures (late)** | Physical manifestation | HP:0034392 (Joint contracture) | Adulthood | Reported (late stage) |
| **Motor stereotypies (late)** | Behavioral/movement | HP:0000733 (Motor stereotypy) | Late course | Reported ("stereotyped arm movements") |
| **Mutism / loss of purposeful movement (late)** | Clinical | — (consider HP for mutism; not individually verified) | Adulthood | Reported (late stage) |

**Phenotype characteristics.**
- **Age of onset:** Two-phase. (1) Developmental delay apparent in infancy; (2) involuntary movements (chorea) begin at **8–9 years** (Alkufri et al. 2016, abstract; OMIM 616939).
- **Severity:** Severe overall — marked speech delay and learning disability, and a movement disorder that progresses to loss of independent function.
- **Progression:** **Progressive and ultimately disabling.** Secondary summaries quoting the paper describe one sister at **age 32 as bedridden with generalized rigidity and flexion contractures, mute, with no purposeful movements but occasional stereotyped arm movements** — i.e., evolution from a hyperkinetic (choreic) phase toward an akinetic-rigid, contracted end state. (This later-course description comes from a scite excerpt of the paper; I could not confirm it against the full text and flag it as secondary.)
- **Frequency among affected individuals:** All four sisters were affected with the core triad (chorea, speech delay, learning disability) per the report's framing.

**Features apparently NOT reported / not applicable** (absence not retrieved as explicit negatives): acanthocytosis, seizures, dysmorphism, organomegaly, and imaging findings were not available in the retrieved sources — I could not obtain the paper's MRI/EEG/blood-smear results. One search explicitly noted that the striatal T2-hyperintensity MRI pattern belongs to a *different* gene (PDE10A), **not** `GPR88`, so that finding should not be attributed to COCPMR.

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) exist for this ultra-rare disease (none retrieved). Qualitatively, the combination of intellectual disability, absent speech, and a progressive movement disorder culminating in a bedridden, mute, contracted state implies profound, lifelong impairment of daily functioning and dependence on full-time care.

Sources: [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [OMIM 616939](https://omim.org/entry/616939) · HPO term IDs verified via [EBI OLS4](https://www.ebi.ac.uk/ols4/).

---

## 4. Genetic / Molecular Information

**Causal gene.** `GPR88` — G protein-coupled receptor 88 (HGNC:4539; NCBI Gene 54112; Ensembl ENSG00000181656; OMIM *607468). Location **1p21.2** (GRCh38: chr1:100,538,138–100,542,020, plus strand). Aliases: STRG, COCPMR. Official full name "G protein-coupled receptor 88"; the NCBI RefSeq summary (attributed March 2017) describes it as a GPCR expressed almost exclusively in the striatum, a region involved in motor function and cognition, and notes defects linked to chorea, speech delay, and learning difficulties, and to some neuropsychiatric disorders (NCBI Gene 54112).

**Pathogenic variant (the one reported for this disease):**
- **Nomenclature:** c.873C>A, **p.Cys291Ter (p.C291X)**; dbSNP **rs875989788**; OMIM allelic variant **607468.0001**.
- **Variant type/class:** Nonsense (stop-gain) → protein truncation.
- **Zygosity / origin:** Homozygous, **germline**, inherited autosomal recessive; segregated with disease and absent from a large control cohort (Alkufri et al. 2016).
- **ACMG/AMP classification:** The paper predates routine ACMG tier reporting; it is described as "deleterious." A formal ClinVar ACMG classification was not retrieved in this session. Given a null variant in a gene with a plausible disease mechanism plus segregation and absence from controls, it is most consistent with **likely pathogenic/pathogenic**, but I could not confirm a curated ClinVar entry.
- **Population allele frequency:** Reported absent from a large control cohort in 2016; a current gnomAD frequency was not retrieved. Likely extremely rare/private.
- **Functional consequence:** Predicted **loss of function** (truncation at residue 291 of a ~384-aa GPCR removes C-terminal/transmembrane sequence). Functional validation in human cells was not performed (authors stated it was still needed).

**Modifier genes / epigenetics / chromosomal abnormalities.** None reported for COCPMR (not retrieved). No DNA-methylation, histone, or structural/aneuploidy findings are associated with this disease.

Ontology notes: gene HGNC:4539; disease MONDO:0014839.

Sources: [NCBI Gene 54112](https://www.ncbi.nlm.nih.gov/gene/54112) · [OMIM *607468](https://www.omim.org/entry/607468) · [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/)

---

## 5. Environmental Information

No environmental, lifestyle, toxic, or infectious contributors are implicated in COCPMR. It is a monogenic autosomal-recessive disorder; etiology is genetic. **Not applicable** (nothing retrieved to suggest environmental modifiers). The only non-genetic "factor" relevant to occurrence is parental consanguinity (demographic, not environmental-exposure).

---

## 6. Mechanism / Pathophysiology

> **Evidence caveat.** The causal chain below is **largely inferred** from `GPR88` biology and mouse models; the only step demonstrated in humans is "homozygous truncating `GPR88` variant → the COCPMR clinical syndrome" (Alkufri et al. 2016). Intermediate molecular steps are supported by rodent and in-vitro data, not by patient tissue. I mark inference explicitly.

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Homozygous nonsense variant `GPR88` c.873C>A (p.C291X)** → **loss of functional GPR88 receptor** in the striatum. *(Inferred loss-of-function; truncation of a striatum-enriched GPCR. Alkufri 2016.)*
2. Loss of GPR88 → **altered G-protein signaling in striatal medium spiny neurons (MSNs)**. GPR88 is an orphan Gi/o-coupled GPCR enriched in MSNs; its activation inhibits adenylate cyclase / cAMP (2-PCCA and RTI-13951-33 inhibit cAMP in a GPR88-dependent, Gαi-consistent manner; a 2026 study shows GPR88 signals through Gi/Go, abolished by pertussis toxin). *(In-vitro / rodent evidence: Decker/Ye pharmacology; Ün et al. 2026, PMID 41608022.)*
3. In the absence of GPR88, the receptor's normal **"blunting" of other striatal GPCR signals is lost** → disinhibited/altered signaling of opioid receptors (δ/μ/κ) and multiple striatal GPCRs (Laboute et al. 2020, PMID 32003745; Meirsman et al. 2016 showed increased δ- and μ-opioid G-protein coupling in knockout striatum). *(Rodent/in-vitro.)*
4. This → **increased MSN excitability and dysregulated GABAergic/glutamatergic transmission** (via RGS4-dependent mechanisms) and altered dopaminergic/serotonergic tone (changes in striatal dopamine and serotonin content, dendritic morphology). *(Rodent: Quintana et al.; Meirsman et al. 2016.)*
5. Dysfunction spans **both the direct (D1R/substance P) and indirect (D2R/adenosine A2A) striatal output pathways**, in which GPR88 is normally expressed. *(Rodent: Meirsman et al. 2019 eNeuro/Biol Psychiatry, PMID 31346000.)*
6. → **Disordered basal-ganglia motor output** = the hyperkinetic (choreic) movement disorder; concurrent striatal–cortical network dysfunction → cognitive/speech deficits. In knockout mice this manifests as hyperactivity, stereotypies, motor incoordination (rotarod deficit), altered reward behavior, and impulsivity. *(Rodent: Meirsman 2016, PMID 26188600; Ben Hamida 2022, PMID 36075963.)*
7. Over decades (human) → **evolution to an akinetic-rigid, contracted, mute end state** (secondary summary of Alkufri 2016). *(Mechanism of late rigidity not elucidated.)*

**Molecular pathways.** GPCR signaling (GO:0007186, G protein-coupled receptor signaling pathway), specifically **adenylate cyclase-inhibiting / Gi-o signaling** (GO:0007193, adenylate cyclase-inhibiting G protein-coupled receptor signaling pathway) with reduced **cAMP** (CHEBI:17489, 3',5'-cyclic AMP). The disease sits conceptually within the **"postsynaptic / striatal cAMP-pathway movement disorders"** group described by Abela & Kurian 2018 (PMID 29948482), who argue that defects in dopaminergic/cAMP signaling in postsynaptic striatal MSNs underlie a set of newly recognized hyperkinetic disorders (alongside genes such as ADCY5, PDE10A, GNAL, GNAO1). GPR88 is a striatal GPCR feeding into exactly this postsynaptic signaling milieu.

**Cellular processes.** Altered neuronal excitability, synaptic (GABAergic/glutamatergic/dopaminergic) signaling, and dendritic morphology in MSNs. Relevant GO concepts: GO:0098691 (dopaminergic synapse); GO:0007626 (locomotory behavior).

**Protein dysfunction.** Truncation/loss of the GPR88 receptor protein (no gain-of-function or aggregation mechanism reported). Functional loss, not misfolding, is the presumed mechanism.

**Immune / metabolic / tissue-damage mechanisms.** No immune, classic metabolic-enzyme, oxidative-stress, fibrotic, or necrotic mechanism is implicated; this is a signaling/neurodevelopmental disorder, not a storage or neurodegenerative-aggregation disease by current data.

**Molecular profiling (model systems).** Knockout-mouse striatum shows altered gene transcription, changed dopamine/serotonin content, and increased opioid-receptor G-protein coupling (Meirsman 2016). No human transcriptomic/proteomic/metabolomic/lipidomic or single-cell/spatial data for COCPMR were retrieved.

Cell type: CL:1001474 (medium spiny neuron). Anatomy: UBERON:0002435 (striatum).

Sources: [Meirsman 2016, Biol Psychiatry](https://pubmed.ncbi.nlm.nih.gov/26188600/) · [Laboute 2020, PMC7012601](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7012601/) · [Meirsman 2019, PMC6709217](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6709217/) · [Abela & Kurian 2018](https://pubmed.ncbi.nlm.nih.gov/29948482/) · [Ün 2026, Front Pharmacol](https://pubmed.ncbi.nlm.nih.gov/41608022/) · [Ben Hamida 2022](https://www.nature.com/articles/s41380-022-01738-w)

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** Central nervous system — **basal ganglia / striatum** (nervous system). GPR88 is expressed almost exclusively in the striatum (NCBI Gene; Meirsman 2016 reports expression in striatum, nucleus accumbens, and cortical layer IV). UBERON:0002435 (striatum); components UBERON:0001873 (caudate nucleus), UBERON:0001874 (putamen).
- **Secondary involvement:** Musculoskeletal system secondarily (late flexion contractures, rigidity) — a downstream consequence of the chronic movement disorder/immobility, not a primary site.
- **Tissue/cell level:** Nervous tissue; specifically **GABAergic medium spiny projection neurons** — CL:1001474 (medium spiny neuron), spanning both D1R-expressing (direct-pathway) and D2R/A2A-expressing (indirect-pathway) subpopulations.
- **Subcellular level (from rodent GPR88 biology):** GPR88 localizes to somatodendritic compartments and primary cilia of MSNs; it is a plasma-membrane GPCR acting through cytoplasmic G-protein/cAMP machinery. (Model-organism data; no GO cellular-component assertion specific to the human disease retrieved.)
- **Localization / lateralization:** Bilateral (generalized chorea; striatum involved bilaterally). No asymmetry reported.

Sources: [NCBI Gene 54112](https://www.ncbi.nlm.nih.gov/gene/54112) · [Meirsman 2016](https://pubmed.ncbi.nlm.nih.gov/26188600/) · UBERON/CL IDs via [OLS4](https://www.ebi.ac.uk/ols4/).

---

## 8. Temporal Development

- **Onset:** Two stages — developmental delay **apparent in infancy** (congenital/early), then **childhood-onset chorea at ~8–9 years** (Alkufri 2016; OMIM 616939). Onset pattern of the movement disorder is insidious within childhood.
- **Progression:** **Chronic and progressive.** Based on the single family, the course evolves over ~2–3 decades from a hyperkinetic (choreic) phase to a severe akinetic-rigid phase with contractures, mutism, and loss of purposeful movement by the early 30s (secondary summary of Alkufri 2016). Progression rate appears slow but relentless.
- **Course pattern:** Progressive (not relapsing-remitting or episodic as far as reported).
- **Duration:** Lifelong/chronic.
- **Remission:** None reported; no spontaneous or treatment-induced remission documented.
- **Critical periods:** Not formally defined. Infancy (developmental window) and late childhood (chorea onset) are the two clinically pivotal windows; no intervention window has been established.

Sources: [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [OMIM 616939](https://omim.org/entry/616939)

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (HP:0000007), biallelic (homozygous) `GPR88` loss of function (OMIM 616939; Alkufri 2016).
- **Epidemiology:** **No prevalence or incidence figures exist.** The disorder has been reported in exactly one consanguineous Palestinian family (4 affected sisters). It is best described as "ultra-rare / fewer than a handful of reported individuals worldwide." No Orphanet prevalence class is assigned (no Orphanet entry retrieved).
- **Penetrance / expressivity:** In the single family, all four homozygous sisters were affected (apparent complete penetrance within this kindred), but penetrance and expressivity cannot be meaningfully estimated from one family. Not established.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not reported.
- **Founder effect / carrier frequency:** The variant was absent from a large control cohort (Alkufri 2016); no founder effect or carrier frequency established. A current gnomAD frequency was not retrieved.
- **Consanguinity:** Central to occurrence — the index family was consanguineous, consistent with a rare recessive allele made homozygous by inbreeding.
- **Population demographics:** Reported in a **Palestinian** (Middle Eastern) family. Not known to be enriched in any population; geographic distribution unknown.
- **Sex ratio:** All four reported patients were female, but this reflects the sibship, not a sex bias — autosomal recessive inheritance predicts no sex predilection. No true sex ratio can be derived.
- **Age distribution:** Affected from infancy (delay) through adulthood (progressive disability).

Sources: [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [OMIM 616939](https://omim.org/entry/616939)

---

## 10. Diagnostics

**No disease-specific diagnostic criteria, biomarkers, or guidelines exist** for COCPMR given its rarity. Diagnosis is **molecular**, in the context of a compatible phenotype.

- **Clinical recognition:** Childhood-onset chorea + global developmental delay + marked speech delay + learning disability, with autosomal-recessive inheritance (consanguinity), are the clinical clues (Alkufri 2016; echoed in chorea reviews such as Baizabal-Carvallo & Cardoso 2020, PMID 32776155, and Martinez-Ramirez 2020, PMID 32832197, which catalog `GPR88` among rare hereditary choreas).
- **Genetic testing (the definitive test):**
  - **Whole-exome sequencing (WES)** was the discovery method and is the most practical diagnostic route (Alkufri et al. identified the variant by exome sequencing of two affected sisters, with Sanger confirmation and segregation in the family).
  - **Whole-genome sequencing (WGS):** would also detect the variant; not specifically required.
  - **Gene panels:** `GPR88` is included on commercial/clinical **movement-disorder / chorea gene panels** (e.g., it appears on the CMGG "Movement Disorders" gene panel). Targeted panels are a reasonable first-tier test when chorea is the presentation.
  - **Single-gene testing / Sanger:** appropriate for confirmation and family cascade testing of the known familial variant.
  - **Chromosomal microarray, karyotype, FISH, mtDNA, repeat-expansion testing:** not indicated for this single-nucleotide nonsense variant; useful mainly to exclude differential diagnoses.
- **Laboratory / imaging / electrophysiology / biopsy:** No disease-specific lab biomarker, imaging signature, EEG, or histopathology finding has been established (not retrieved). Imaging and ancillary tests serve to exclude mimics. (Note: the striatal T2-hyperintensity MRI pattern seen in some postsynaptic choreas belongs to **PDE10A**, not `GPR88`.)
- **Omics-based diagnostics:** None validated for this disease.
- **Differential diagnosis:** Other genetic childhood-onset choreas and postsynaptic/striatal movement disorders — e.g., **ADCY5, PDE10A, GNAO1, GNAL, PDE8B, NKX2-1 (benign hereditary chorea), FOXG1, chorea-acanthocytosis (VPS13A), Huntington disease / HDL**, and other neurodevelopmental disorders with movement features (Abela & Kurian 2018; Carecchio & Mencacci 2017, PMID 29086067; Saft et al. 2023 German chorea guideline, PMID 37993913). Distinguishing features: autosomal-recessive inheritance, infancy-onset developmental delay preceding chorea, prominent speech/learning deficits, and a `GPR88` biallelic null on sequencing.
- **Screening:** No population or newborn screening. Carrier/cascade testing within affected families is appropriate once the familial variant is known.

Sources: [Alkufri 2016](https://pubmed.ncbi.nlm.nih.gov/27123486/) · [CMGG Movement Disorders panel](https://www.cmgg.be/assets/bestanden/Genpanel-Movement-Disorders_versie-3.pdf) · [Abela & Kurian 2018](https://pubmed.ncbi.nlm.nih.gov/29948482/) · [Baizabal-Carvallo & Cardoso 2020](https://pubmed.ncbi.nlm.nih.gov/32776155/)

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No formal survival, life-expectancy, or mortality data (ultra-rare; none retrieved). The one detailed data point is a patient **alive but bedridden at age 32** (secondary summary), indicating prolonged survival with severe disability rather than early death.
- **Morbidity/function:** **Severe, progressive disability.** Combined intellectual disability, absent speech (mutism in the late stage), and a movement disorder evolving from chorea to rigidity with flexion contractures lead to loss of ambulation and purposeful movement and full care-dependence.
- **Disease course:** Chronic, progressive, no documented recovery or remission.
- **Complications:** Those expected from severe immobility/contractures and mutism (e.g., aspiration, pressure injury, infection) are plausible but **not documented** in the retrieved sources; I flag these as general expectation, not reported fact.
- **Prognostic factors / biomarkers:** None established.

> Prognostic statements rest on description of a single family; individual variability cannot be excluded.

Sources: [Alkufri 2016 / scite excerpt](https://scite.ai/authors/fadi-alkufri-4ZX3ZY) · [OMIM 616939](https://omim.org/entry/616939)

---

## 12. Treatment

**There is no disease-specific or curative therapy; no treatment trials exist for COCPMR.** Management is **symptomatic and supportive**, extrapolated from general chorea and neurodevelopmental-disability care (no COCPMR-specific drug data were retrieved).

- **Pharmacotherapy (symptomatic, by analogy to other choreas — not COCPMR-specific):** Agents used for chorea generally include **VMAT2 inhibitors (e.g., tetrabenazine** — NCIT:C81095) and dopamine-receptor antagonists; antichorea pharmacology is covered in chorea guidelines (Saft et al. 2023, PMID 37993913; Baizabal-Carvallo & Cardoso 2020). Efficacy in `GPR88`-related chorea specifically is **unknown/unreported**.
- **Pharmacogenomics:** None specific.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None clinically available.** No gene therapy, ASO, or cell therapy for COCPMR. Of mechanistic interest, **GPR88 agonists** have been developed preclinically — **2-PCCA**, **RTI-13951-33** (cAMP EC50 ≈ 25 nM, brain-penetrant, selective across 38 targets), and the optimized analog **RTI-122** (cAMP EC50 ≈ 11 nM). However, these are **agonists** studied for addiction/psychiatric indications in rodents; since COCPMR is a **loss-of-function** disorder, a small-molecule agonist would be mechanistically irrelevant once the receptor is truncated/absent. **No GPR88 ligand has entered clinical trials** (Ye et al. 2019, PMID 30540906; Ben Hamida et al. 2022, PMID 36301207; Decker et al. 2023, PMID 36587872).
- **Surgical/interventional:** None established (deep brain stimulation is used in some choreas/dystonias generally, but no COCPMR data).
- **Supportive & rehabilitative (the mainstay):** Multidisciplinary supportive care — NCIT:C15747 (Supportive Care); **physical therapy** (NCIT:C15302) and occupational/speech therapy; contracture prevention, nutrition, communication support, and caregiver support. These follow general principles for severe neurodevelopmental/movement disorders (no COCPMR-specific protocol retrieved).
- **Experimental treatments:** No ClinicalTrials.gov entries for COCPMR were retrieved.
- **Treatment outcomes / adverse events:** No disease-specific response or safety data.

Sources: [Ye 2019](https://pubmed.ncbi.nlm.nih.gov/30540906/) · [Ben Hamida 2022 (RTI-13951-33)](https://pubmed.ncbi.nlm.nih.gov/36301207/) · [Decker 2023](https://pubmed.ncbi.nlm.nih.gov/36587872/) · [Saft 2023 chorea guideline](https://pubmed.ncbi.nlm.nih.gov/37993913/) · NCIT IDs via [OLS4](https://www.ebi.ac.uk/ols4/).

---

## 13. Prevention

- **Primary prevention:** None for an inherited disorder except reproductive/genetic measures. **Genetic counseling** for consanguineous couples and families with an affected child is the principal preventive intervention.
- **Secondary/tertiary prevention:** Early developmental intervention and proactive management of complications (e.g., contracture prevention via physiotherapy) — supportive, not disease-modifying.
- **Genetic screening / reproductive options:** Once the familial `GPR88` variant is known, options include **carrier testing of relatives (cascade screening), prenatal diagnosis, and preimplantation genetic testing (PGT)** for at-risk couples. (General ACMG/ACOG principles; no COCPMR-specific guideline exists.)
- **Immunization / public-health / environmental / prophylaxis:** Not applicable (no infectious or environmental component).

Sources: general genetic-counseling principles; [OMIM 616939](https://omim.org/entry/616939) (autosomal recessive). No COCPMR-specific prevention literature was retrieved.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** `GPR88` is conserved across vertebrates. Orthologs include **mouse** *Gpr88* (NCBITaxon:10090, *Mus musculus*; MGI:1927653) and **zebrafish** *gpr88* (NCBITaxon:7955, *Danio rerio*; ZFIN ZDB-GENE-030131-8265). Human is NCBITaxon:9606 (*Homo sapiens*).
- **Naturally occurring disease in other species:** **None reported.** No spontaneous `GPR88`-associated chorea in companion animals or wildlife was retrieved (no OMIA entry found in this session). The animal evidence is from engineered models, not natural disease.
- **Comparative biology / conservation:** The striatal, MSN-restricted expression of GPR88 and its role in motor behavior are conserved in rodents, where loss produces motor-coordination deficits, hyperactivity, and stereotypies — a phenotype the human discoverers explicitly invoked as biologically concordant with human chorea/learning deficits (Alkufri 2016; Meirsman 2016).
- **Transmission / zoonosis:** Not applicable (genetic disease).

Sources: [NCBI Gene 54112](https://www.ncbi.nlm.nih.gov/gene/54112) · [ZFIN gpr88](https://zfin.org/ZDB-GENE-030131-8265) · [Mouse MGI:1927653 / IMPC](https://www.mousephenotype.org/data/genes/MGI:1927653) · taxon IDs via [OLS4](https://www.ebi.ac.uk/ols4/)

---

## 15. Model Organisms

- **Principal model — constitutive `Gpr88` knockout mouse** (NCBITaxon:10090). This is the best-characterized and most phenotypically relevant model, directly cited by the human discoverers.
  - **Phenotype recapitulation (strong for the motor/cognitive axis):** Knockouts show **hyperactivity, stereotypies, motor incoordination (rotarod deficit)**, deficits in motor skill learning, altered reward-driven behavior, higher **motor impulsivity** and reduced attention — i.e., a striatal hyperkinetic/motor phenotype concordant with the human movement disorder. They also show **improved hippocampus-dependent spatial learning and reduced anxiety** (Meirsman et al. 2016, PMID 26188600; Ben Hamida et al. 2022, PMID 36075963).
  - **Molecular findings in the model:** loss of striatal Gpr88 expression (striatum, nucleus accumbens, cortical layer IV); increased δ- and μ-opioid receptor G-protein coupling; altered striatal gene transcription, dopamine/serotonin content, and dendritic morphology. **Chronic δ-opioid receptor blockade (naltrindole)** partially reversed the motor-coordination deficit and normalized spatial navigation and anxiety — identifying GPR88 as an in-vivo functional antagonist of DOR signaling (Meirsman 2016).
  - **Model limitations:** Mouse knockouts model receptor absence genome-wide and from development, and the headline readouts are behavioral/addiction-relevant; they do **not** reproduce the human late akinetic-rigid, contracted, mute end state, and the human learning deficit contrasts with *improved* spatial learning in mice — so cognitive translation is imperfect. The model captures striatal motor dysfunction better than the full human syndrome.
- **Conditional / cell-type-specific models:** D1R-MSN- vs D2R-MSN-restricted and A2AR-neuron Gpr88 deletions dissect pathway-specific contributions to affective vs motor behavior (Meirsman et al. 2019, PMID 31346000; eNeuro A2AR study). Striatal-region knockdown (associative striatum) models have been used in a rat Parkinson's paradigm (Galet et al. 2021, PMID 32667145).
- **Other systems:** Zebrafish *gpr88* exists (ZFIN) but no disease model was retrieved; in-vitro cell systems (HEK293 expressing GPR88) are used for pharmacology/cAMP assays; DRG sensory-neuron cultures were used for the neurite-outgrowth/Gi-o work (Ün et al. 2026, PMID 41608022).
- **Databases/resources:** MGI (MGI:1927653), IMPC/Mouse Phenotype portal, ZFIN. IMPC/KOMP alleles exist for *Gpr88*.

Sources: [Meirsman 2016](https://pubmed.ncbi.nlm.nih.gov/26188600/) · [Meirsman 2019, PMC6709217](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6709217/) · [Ben Hamida 2022](https://www.nature.com/articles/s41380-022-01738-w) · [Galet 2021](https://pubmed.ncbi.nlm.nih.gov/32667145/) · [MGI/IMPC](https://www.mousephenotype.org/data/genes/MGI:1927653) · [ZFIN](https://zfin.org/ZDB-GENE-030131-8265)

---

## Consolidated Ontology Term Suggestions (all CURIEs verified this session via OLS4/NCBI, not from memory)

- **Disease:** MONDO:0014839 (chorea, childhood-onset, with psychomotor retardation)
- **Gene:** HGNC:4539 (GPR88) [label confirmed via NCBI Gene as "G protein-coupled receptor 88"]
- **Phenotypes (HP):** HP:0002072 (Chorea); HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability); HP:0000750 (Delayed speech and language development); HP:0002063 (Rigidity); HP:0034392 (Joint contracture); HP:0000733 (Motor stereotypy); HP:0000007 (Autosomal recessive inheritance)
- **Anatomy (UBERON):** UBERON:0002435 (striatum); UBERON:0001873 (caudate nucleus); UBERON:0001874 (putamen)
- **Cell type (CL):** CL:1001474 (medium spiny neuron)
- **Biological process (GO):** GO:0007186 (G protein-coupled receptor signaling pathway); GO:0007193 (adenylate cyclase-inhibiting G protein-coupled receptor signaling pathway); GO:0098691 (dopaminergic synapse); GO:0007626 (locomotory behavior)
- **Chemical (CHEBI):** CHEBI:17489 (3',5'-cyclic AMP)
- **Interventions (NCIT):** NCIT:C81095 (Tetrabenazine); NCIT:C15747 (Supportive Care); NCIT:C15302 (Physical Therapy)
- **Taxa (NCBITaxon):** NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus); NCBITaxon:7955 (Danio rerio)

---

## Key References (retrieved this session)

1. **Alkufri F, Shaag A, Abu-Libdeh B, Elpeleg O.** Deleterious mutation in GPR88 is associated with chorea, speech delay, and learning disabilities. *Neurol Genet.* 2016;2(3):e64. **PMID 27123486**; PMC4830197; DOI 10.1212/NXG.0000000000000064. *(Human clinical — the defining report; abstract retrieved via NCBI E-utilities.)*
2. **Meirsman AC, Le Merrer J, Pellissier LP, et al.** Mice Lacking GPR88 Show Motor Deficit, Improved Spatial Learning, and Low Anxiety Reversed by Delta Opioid Antagonist. *Biol Psychiatry.* 2016;79(11):917–927. **PMID 26188600**; DOI 10.1016/j.biopsych.2015.05.020. *(Model organism.)*
3. **Abela L, Kurian MA.** Postsynaptic movement disorders: clinical phenotypes, genotypes, and disease mechanisms. *J Inherit Metab Dis.* 2018;41(6):1077–1091. **PMID 29948482**; PMC6326993. *(Review — mechanism context.)*
4. **Laboute T, et al.** The orphan receptor GPR88 blunts the signaling of opioid receptors and multiple striatal GPCRs. *eLife* 2020. **PMID 32003745**; PMC7012601. *(In vitro / mechanism.)*
5. **Meirsman AC, et al.** GPR88 in D1R-Type and D2R-Type Medium Spiny Neurons Differentially Regulates Affective and Motor Behavior. **PMID 31346000**; PMC6709217. *(Model organism.)*
6. **Ben Hamida S, et al.** The orphan receptor GPR88 controls impulsivity and is a risk factor for ADHD. *Mol Psychiatry* 2022. **PMID 36075963**. *(Model + human genetics, separate association.)*
7. **Ben Hamida S, et al.** The GPR88 agonist RTI-13951-33 reduces alcohol drinking and seeking in mice. 2022. **PMID 36301207**. *(Pharmacology.)*
8. **Ye N, et al.** Orphan Receptor GPR88 as an Emerging Neurotherapeutic Target. 2019. **PMID 30540906**. *(Review — pharmacology.)*
9. **Decker AM, et al.** Synthesis and pharmacological validation of a novel radioligand for the orphan GPR88 receptor. 2023. **PMID 36587872**. *(Pharmacology.)*
10. **Ün D, et al.** GPR88 promotes neurite outgrowth of sensory neurons via activation of Gi/o. *Front Pharmacol.* 2026;16:1730247. **PMID 41608022**; PMC12835199. *(Mechanism — Gi/o coupling.)*
11. **Galet B, et al.** G-protein coupled receptor 88 knockdown in the associative striatum reduces psychiatric symptoms in a rat Parkinson model. 2021. **PMID 32667145**. *(Model organism.)*
12. Database records: **OMIM #616939** and ***607468**; **NCBI Gene 54112** (HGNC:4539, Ensembl ENSG00000181656, 1p21.2); **MONDO:0014839** (xrefs OMIM:616939, UMLS:C4310787, MEDGEN:934754, via EBI OLS4); **KEGG H02367**; **MGI:1927653**; **ZFIN ZDB-GENE-030131-8265**.

---

### Data-availability / reliability notes
- The human evidence base is **one consanguineous family (n=4)**; OMIM classifies the gene–disease link as **provisional (?)**. Every clinical generalization carries this caveat.
- I could **not** retrieve verbatim full text of the primary paper (NCBI/PMC/EuropePMC bot-blocked or timed out via the proxy). Clinical details rest on the NCBI-retrieved **abstract** plus secondary summaries; the late-course ("bedridden at 32, mute, rigid, contractures") detail is from a secondary excerpt and is flagged as unconfirmed against full text.
- No Orphanet, ICD-10/11, MeSH, or DOID code is cross-referenced to this disease in MONDO; I report these as **not available** rather than guessing.
- Mechanism, model-organism, and pharmacology content comes from rodent/in-vitro `GPR88` biology and is explicitly **not** validated in patient tissue; causal-chain steps 2–6 are inferences from that literature.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 20 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1212/NXG.0000000000000064` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.biopsych.2015.05.020` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 24 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:10090` (3 mentions) - the report calls it "Principal model — constitutive `Gpr88` knockout mouse", "Mus musculus"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000007` (3 mentions) - the report calls it "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance pattern:** **Autosomal recessive"; HP calls it **Autosomal recessive inheritance**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance pattern:** **Autosomal recessive"
- `NCIT:C15302` - called "physical therapy", "Physical Therapy"
- `NCBITaxon:10090` - called "Principal model — constitutive `Gpr88` knockout mouse", "Mus musculus"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616939` (2 mentions)
- `UMLS:C4310787` (2 mentions)
- `MGI:1927653` (7 mentions), reported as "Databases/resources:** MGI"
- `MEDGEN:934754` (1 mention)