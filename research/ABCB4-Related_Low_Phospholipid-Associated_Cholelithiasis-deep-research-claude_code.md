---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T10:29:08.260801'
end_time: '2026-12-30T10:37:47.474013'
duration_seconds: 519.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ABCB4-Related Low Phospholipid-Associated Cholelithiasis
  mondo_id: MONDO:0010939
  category: Mendelian
  causal_genes: ABCB4
  omim_id: OMIM:600803
  synonyms: ABCB4 gene mutation-associated cholelithiasis; GBD1; LPAC; cholelithiasis
    with ABCB4 gene mutation; cholelithiasis, low phospholipid-associated; gallbladder
    disease type 1; low phospholipid associated cholelithiasis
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
  web_search_requests: 6
  num_turns: 18
  total_cost_usd: 1.3143796049999998
  session_id: b6122c93-7ca7-490a-a06e-3e52003fbda3
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 125
  retrieval_calls: 122
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 25
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 19
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 13
  not_configured: 2
  not_configured_terms:
  - ORPHA:69663
  - MGI:97569
  service_unreachable: 18
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ABCB4-Related Low Phospholipid-Associated Cholelithiasis
- **MONDO ID:** MONDO:0010939 (if available)
- **Causal gene(s):** ABCB4
- **OMIM:** OMIM:600803
- **Synonyms:** ABCB4 gene mutation-associated cholelithiasis; GBD1; LPAC; cholelithiasis with ABCB4 gene mutation; cholelithiasis, low phospholipid-associated; gallbladder disease type 1; low phospholipid associated cholelithiasis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ABCB4-Related Low Phospholipid-Associated Cholelithiasis** covering all of the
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

Searching literature; now fetching key abstracts and ontology terms.

I have enough material and am writing the report now.

# ABCB4-Related Low Phospholipid-Associated Cholelithiasis (LPAC; Gallbladder Disease 1): Research Report

**Scope and interpretation.** This report covers the disease identified as MONDO:0010939 (gallbladder disease 1) / OMIM #600803. Its causal gene is **ABCB4** (HGNC:45 (ABCB4); NCBI Gene 5244). ABCB4 encodes MDR3, the canalicular phosphatidylcholine floppase. Allelic disorders of ABCB4, namely PFIC3 and intrahepatic cholestasis of pregnancy type 3, come up only where they bear on LPAC.

**Methods and limitations.** PubMed web pages and E-utilities could not be reached because of a cookie gate and tool permissions. Abstracts were retrieved through the Europe PMC REST API, full texts through PMC, and ontology IDs through EBI OLS4. Orphanet pages could not be loaded because of a bot check, so the ORPHA code comes from a web search of secondary aggregators (GARD/MedGen/MGeND). Quotes marked "abstract" are verbatim from Europe PMC records. Quotes marked "full text" come from PMC. A few ontology lookups timed out (UBERON liver, UBERON gallbladder, MONDO PFIC3, GO phospholipid translocation, CHEBI bile acid, HP for intrahepatic cholestasis of pregnancy). Those concepts are given without IDs rather than guessed.

---

## 1. Disease Information

**Overview.** LPAC is a rare monogenic form of cholesterol gallstone disease. It is caused by variants in ABCB4, which lower the phosphatidylcholine content of bile.
- Rosmorduc & Poupon, Orphanet J Rare Dis 2007, PMID 17562004, full text [PMC1910597](https://pmc.ncbi.nlm.nih.gov/articles/PMC1910597/): *"Low phospholipid-associated cholelithiasis (LPAC) is characterized by the association of ABCB4 mutations with symptomatic and recurring cholelithiasis in young adults (e.g. <40 years)."*
- Same abstract: *"This syndrome is infrequent and corresponds to a peculiar small subgroup of patients with symptomatic gallstone disease."*

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0010939 (gallbladder disease 1) | OLS4. Exact synonyms include "low phospholipid associated cholelithiasis" and "LPAC" |
| OMIM (phenotype) | #600803 | Gallbladder disease 1 ([cismef](https://www.cismef.org/page/detail/en/MIM_PH_600803); [LOVD](https://databases.lovd.nl/shared/diseases/02316)) |
| OMIM (gene) | 171060 (ABCB4) | via search result summary |
| Orphanet | ORPHA:69663 | From a web search of GARD/MedGen/MGeND ([GARD JSON](https://rarediseases.info.nih.gov/assets/singles/16683.json), [MGeND](https://mgend.ncgm.go.jp/disease/info/f06967c6a1cae526cb17e5ec07d8b281)). Not confirmed on orpha.net |
| MedGen | UID 488946 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/488946) |
| HGNC | HGNC:45 (ABCB4) | Alias symbols include GBD1 and MDR3 (genenames REST) |
| ICD-10/ICD-11, MeSH | Not retrieved | No disease-specific code was confirmed. Cholelithiasis codes (ICD-10 K80.x) probably apply, but this was not verified |

**Synonyms.** LPAC; LPAC syndrome; gallbladder disease 1 (GBD1); low phospholipid-associated cholelithiasis; ABCB4 gene mutation-associated cholelithiasis; cholelithiasis with ABCB4 gene mutation; MDR3-related cholelithiasis.

**Data provenance.** The knowledge comes from aggregated disease-level resources (OMIM, Orphanet, MONDO) and from case series and cohorts:
- a 6-patient index series (PMID 11313316);
- a 32-patient series (PMID 12891548);
- 156 consecutive patients (PMID 23533021);
- a multicentre French cohort with 308 cases and 206 controls (PMID 33554096);
- an MRI cohort of 125 people (PMID 36277956).

No EHR-scale studies were found.

---

## 2. Etiology

### Causal factors

The disease is caused by germline ABCB4 variants. Most patients carry one variant (monoallelic); some carry two (biallelic).
- **Index description.** Rosmorduc, Hermelin & Poupon, Gastroenterology 2001;120:1459-67, PMID 11313316 (PMID via [DrugBank/QxMD](https://read.qxmd.com/read/11313316/mdr3-gene-defect-in-adults-with-symptomatic-intrahepatic-and-gallbladder-cholesterol-cholelithiasis)). The authors studied 6 adults and found MDR3 mutations in all of them, involving a conserved amino-acid region.
- **Series of 32 patients.** Rosmorduc et al., Gastroenterology 2003, PMID 12891548:
  - *"We identified both heterozygous and homozygous ABCB4 gene point mutations in 18 of 32 (56%) patients"*
  - *"ABCB4 gene point mutations were detected exclusively in the patients who showed 2 or 3 of these clinical features."*
  - *"ABCB4 gene mutations represent a major genetic risk factor in a symptomatic and recurring form of cholelithiasis"*
- **Genetic heterogeneity.** An ABCB4 variant is found in only about 45–56% of clinically defined cases (PMIDs 12891548, 23533021, 33554096, 36277956). Many patients with the clinical syndrome have no ABCB4 variant. One recent case raised DHCR7 as an alternative candidate in an ABCB4-negative patient (PMID 42339348, ACG Case Rep J 2026): *"We present a middle-aged woman who was ATP binding cassette subfamily B member 4 negative"*.

### Risk factors

**Genetic**
- *Variant class.* Truncating variants are linked to earlier onset (PMID 23533021): *"Truncating variations were associated with an earlier onset of symptoms both in women and men."*
- *Common MDR3 polymorphisms and ICP.* A 2023 meta-analysis found MDR3 rs2109505 and rs1202283 associated with susceptibility to intrahepatic cholestasis of pregnancy (PMID 37212775). This bears on the pregnancy phenotype, not directly on gallstones.
- *Population-level gallstone GWAS.* A 2026 trans-ancestry meta-analysis identified *"116 (59 novel) risk loci"* (PMID 43206400). Its abstract did not mention ABCB4, so whether ABCB4 is one of those loci was not confirmed in this session.

**Environmental and physiological**
- *Female sex and pregnancy.* The male:female ratio is *"estimated at approximately 1:3"* (PMC1910597).
  - Symptoms can begin *"at the end of or following pregnancy"* (PMC1910597).
  - *"Half of the women who had pregnancy developed ICP"* (PMID 23533021).
- *Family history.* A family history of cholelithiasis is present in 61% of index cases, or 48% when only first-degree relatives are counted (Dong 2021, PMC7848766).
- *Oral contraceptives and other hormones.* The retrieved sources do not address these. No evidence was retrieved.

### Protective factors

- No genetic protective variants were found.
- Ursodeoxycholic acid (UDCA) therapy works as a tertiary-preventive factor (see §12).
- No dietary or lifestyle protective data specific to LPAC were retrieved.

### Gene–environment interactions

- The main interaction is between ABCB4 genotype and the hormonal or metabolic load of pregnancy. ICP occurs in 42% of LPAC women who have been pregnant, against 2.5% of controls (PMC7848766).
- In mice, the gallstone phenotype is sex-dependent: stones form in the ducts of adult female Mdr2−/− mice (PMID 14752830).
- No CTD or other GxE database entries were retrieved.

---

## 3. Phenotypes

The main sources are Dong 2021 (PMID 33554096; full text PMC7848766; n=308 cases), Poupon 2013 (PMID 23533021; n=156), and Rosmorduc 2007 (PMID 17562004).

| Phenotype | HPO | Type | Frequency / characteristics | Source |
|---|---|---|---|---|
| Cholelithiasis, symptomatic and recurrent | HP:0001081 (Cholelithiasis) | sign | Defining feature (100%). Median age at first symptoms 27 y (range 6–76) | PMC7848766 |
| Intrahepatic micro/macrolithiasis (hyperechoic foci, comet-tail artefacts) | HP:6000063 (Hepatolithiasis) | imaging sign | 91% (271/299); microlithiasis alone 76% | PMC7848766 |
| Recurrence of biliary symptoms after cholecystectomy | — (no specific HPO term) | clinical course | Major diagnostic criterion | PMC1910597 |
| Biliary colic / biliary pain | Nearest term retrieved was HP:0012396 (Biliary dyskinesia), which is **not** an exact match. No exact term found | symptom | Common; episodic | PMC1910597 |
| Choledocholithiasis (CBD stones) | HP:6001269 (Choledocholithiasis) | sign | Associated with ABCB4 variants | PMID 33554096 |
| Acute cholangitis | HP:0030151 (Cholangitis) | sign | 24.3% (73/301) vs 6.8% of controls | PMC7848766 |
| Acute pancreatitis | HP:0001735 (Acute pancreatitis) | sign | 14.1% (42/299) vs 13.6% of controls | PMC7848766 |
| Cholecystitis | HP:0001082 (Cholecystitis) | sign | Reported, frequency not given | PMC1910597 |
| Intrahepatic cholestasis of pregnancy | HP term lookup failed. Disease term: MONDO:0100429 (intrahepatic cholestasis of pregnancy) | sign | 42% of LPAC women who had been pregnant; 56% of women with early onset and ABCB4 mutations | PMC7848766; PMC1910597 |
| Intrahepatic cholestasis | HP:0001406 (Intrahepatic cholestasis) | sign | Occasional | PMC1910597 |
| Elevated GGT | HP:0030948 (Elevated gamma-glutamyltransferase level) | laboratory | Frequency not quantified in retrieved texts | — |
| Intrahepatic bile duct abnormalities on MRI (dilatations, strictures) | HP:0011040 (Abnormal intrahepatic bile duct morphology) | imaging | 49% overall (61/125); 67% (40/60) of ABCB4-variant carriers | PMID 36277956 |
| Jaundice | HP:0000952 (Jaundice) | sign | With obstruction or cholangitis; frequency not given | — |
| Biliary cirrhosis (rare, severe) | HP:0002613 (Biliary cirrhosis) | sign | Rare. "No case of cirrhosis was observed" in Dong's cohort | PMC1910597; PMC7848766 |
| Intrahepatic cholangiocarcinoma (rare) | HP:0030153 (Cholangiocarcinoma) | sign | Personal or family history of hepatobiliary cancer in 4.9% (14/284); 5 index cases with iCCA, all over 50 years old | PMC7848766 |

**Inheritance HPO term.** HP:0000006 (Autosomal dominant inheritance). See §9 for caveats.

**Severity and progression.** Severity varies. The course is episodic, with recurrent colic, cholangitis and pancreatitis. A minority progress to macrolithiasis cholangiopathy or biliary cirrhosis.

**Quality of life.** No EQ-5D, SF-36 or other validated QoL data specific to LPAC were found. The impact is inferred from recurrent pain, hospital admissions and repeated endoscopic procedures.

---

## 4. Genetic / Molecular Information

**Gene and protein**
- Gene: ABCB4, HGNC:45 (ABCB4); NCBI Gene 5244.
- Protein: MDR3 / ABCB4, an ATP-binding cassette transporter in the canalicular membrane of hepatocytes that translocates (flops) phosphatidylcholine into bile.
- GO terms:
  - GO:0090554 (phosphatidylcholine floppase activity)
  - GO:0016324 (apical plasma membrane)
  - GO:0015722 (canalicular bile acid transport). This is a related process, not ABCB4's own direct function.

**Variant spectrum**
- About 158 distinct LPAC-associated ABCB4 variants have been reported (Wang 2022 review, PMID 35741809): *"To date, approximately 158 distinct LPAC-causing ABCB4 mutations and variants in humans have been reported in the literature"*. The same review calls ABCB4 *"a monogenic risk factor for LPAC."*
- Variant types (PMID 23533021): *"A variant was detected in 79 (61 missense and 18 truncating sequence variants), 63 being monoallelic."* Missense variants therefore dominate, and most carriers are heterozygous.
- Example of a novel frameshift: c.715_716insTT; p.Ser239PhefsTer9, found in a mother and son (PMID 42829525, 2026).

**Classification difficulty**
- Many missense variants are hard to classify (VUS). PMID 42069732 (Sci Rep 2026) assessed rare ABCB4 missense variants with ACMG in-silico tools, AlphaMissense and Vasor: *"Only 44% (4/9) of variants had consistent classification across all tools."*
- ClinVar, gnomAD allele frequencies and ClinGen curation were **not retrieved** in this session.

**Origin.** Germline. There is no somatic role in LPAC.

**Functional consequences**
- Loss of function: either reduced floppase activity, or defective trafficking with the protein retained inside the cell.
- PMID 39048674 (Commun Biol 2024) found correctors that *"correct the maturation and canalicular localization of two distinct intracellularly-retained ABCB4 variants"*. This supports a trafficking-defect class of variants.
- Half-normal phospholipid output in heterozygous mice supports haploinsufficiency, which explains why monoallelic variants are enough to cause disease (PMID 8106172).

**Allelic series.** Biallelic, severe variants cause PFIC3. Heterozygous variants are found in ICP; for example, Dixon 2017 (PMID 28924228) reported *"Twelve ABCB4 mutations"* among damaging variants in 147 ICP patients. LPAC sits in the intermediate part of this spectrum.

**Modifier genes, epigenetics, chromosomal abnormalities.** None were identified in the retrieved literature.

---

## 5. Environmental Information

- **Toxins, occupational exposures, infectious agents:** none are implicated.
- **Hormonal and physiological factors:** pregnancy (see §2) and female sex.
- **Infection:** in the mouse model, Fickert 2004 (PMID 15236191) found *"Bacterial translocation was not increased and H. bilis was not detectable in Mdr2(-/-)."* This argues against an infectious trigger for the duct injury.
- **Diet, smoking, alcohol, obesity:** no LPAC-specific data were retrieved.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. Germline loss-of-function ABCB4 variant (missense, truncating, or a trafficking-defective protein) → **leads to** reduced MDR3 phosphatidylcholine floppase activity at the hepatocyte canalicular membrane. Demonstrated in vitro (PMID 39048674) and in mice (PMID 8106172).
2. Reduced floppase activity → **results in** low phosphatidylcholine (PC) secretion into bile. Demonstrated in mice: heterozygotes have *"half the level of phospholipid in bile"*, and *"the mdr2 P-glycoprotein has an essential role in the secretion of phosphatidylcholine into bile"* (PMID 8106172). In humans, low biliary phospholipid is a defining feature (PMID 35741809).
3. Low bile PC branches into two arms:
   - **3a. Lithogenic arm.** Too little PC to form mixed micelles and vesicles with cholesterol → cholesterol supersaturation → crystal nucleation. Mice show *"needle-like cholesterol crystals at 12 weeks"* (PMID 14752830). → **Leads to** gallbladder stones and intrahepatic microlithiasis and sludge: *"more than 50% of Mdr2(-/-) mice develop gallbladder stones"*, and *"more than 40% of adult female Mdr2(-/-) mice show intra- and extrahepatic bile duct stones"* (PMID 14752830).
   - **3b. Toxic-bile arm.** Free bile-acid micelles that lack PC have high detergent activity: *"bile with low phospholipid content, increased lithogenicity and high detergent properties"* (PMC1910597). → **Leads to** injury of the cholangiocyte membrane.
4. Stones in the bile duct (3a) → **cause** biliary colic, obstruction, acute cholangitis and acute pancreatitis. This is clinical inference supported by cohort frequencies (PMC7848766).
5. Detergent injury (3b) → **leads to** disrupted tight junctions and leaky bile ducts, with bile acids regurgitating into the portal tracts. This was shown only in homozygous knockout mice (PMID 15236191): *"Bile ducts of Mdr2(-/-) showed disrupted tight junctions and basement membranes, bile acid leakage into portal tracts"*.
6. Bile-acid leakage → **leads to** periductal inflammation and fibrosis, that is, sclerosing cholangitis-like cholangiopathy (mouse: PMID 15236191). In humans, this step is **inferred** from the MRI bile-duct abnormalities seen in 49% of patients (PMID 36277956).
7. Chronic cholangiopathy and recurrent stones → **may progress to** macrolithiasis cholangiopathy, secondary biliary cirrhosis (rare; PMC1910597) and intrahepatic cholangiocarcinoma (rare; 5 cases over age 50; PMC7848766).
   - In mice, Abcb4−/− animals are highly susceptible to cholangiocarcinoma (PMID 39089631) and also used as a hepatocellular carcinoma model (PMID 29643204).
   - Whether this carcinogenic pathway applies to heterozygous humans is **inferred**, not proven.
8. Branch for pregnancy: the bile-acid and hormonal load of pregnancy on top of reduced MDR3 reserve → **leads to** intrahepatic cholestasis of pregnancy (PMC7848766; PMID 28924228).

### Ontology terms for the mechanism

- **GO:**
  - GO:0090554 (phosphatidylcholine floppase activity)
  - GO:0015722 (canalicular bile acid transport)
  - GO:0016324 (apical plasma membrane)
  - Lookups for "phospholipid translocation" and "bile acid secretion" timed out, so no IDs are given for them.
- **CL:** CL:0000182 (hepatocyte) is the primary defective cell. CL:1000488 (cholangiocyte) is the secondarily injured cell.
- **CHEBI:** CHEBI:64482 (phosphatidylcholine), CHEBI:16113 (cholesterol), CHEBI:9907 (ursodeoxycholic acid).
- **Pathways, immunology, epigenomics, omics, single-cell, CRISPR:** no LPAC-specific transcriptomic, proteomic, lipidomic or single-cell datasets were retrieved.

---

## 7. Anatomical Structures Affected

- **Primary site:** the liver (hepatocyte canalicular membrane) and the biliary tree. Organ-level UBERON lookups for liver and gallbladder timed out.
  - UBERON:0001283 (bile canaliculus), where the defect is located
  - UBERON:0003704 (intrahepatic bile duct), where microlithiasis forms and duct abnormalities appear
  - UBERON:0001174 (common bile duct), site of choledocholithiasis
  - The gallbladder, site of cholelithiasis (no ID retrieved)
- **Secondary site:** the pancreas, through biliary pancreatitis.
- **Body system:** the digestive (hepatobiliary) system.
- **Cells:** CL:0000182 (hepatocyte) and CL:1000488 (cholangiocyte).
- **Subcellular:** GO:0016324 (apical plasma membrane), i.e. the canalicular domain.
- **Lateralization:** not applicable. Intrahepatic lesions can be diffuse or segmental; on MRI, abnormalities were *"more frequent and severe"* in ABCB4 variant carriers (PMID 36277956).

---

## 8. Temporal Development

- **Onset:** young adulthood.
  - Median age at first symptoms is 27 years and median age at diagnosis is 36 years (PMC7848766).
  - The defining criterion is onset before 40 years (PMC1910597).
  - Cases occur from age 6 to 76, so paediatric onset is possible.
  - Truncating variants bring onset earlier (PMID 23533021).
- **Onset pattern:** acute and episodic attacks (colic, cholangitis) on top of a chronic lithogenic state.
- **Course:**
  - Typical: a chronic, lifelong, relapsing course, often with recurrence after cholecystectomy.
  - Severe minority: progression to intrahepatic macrolithiasis or cholangiopathy, and very rarely cirrhosis or cholangiocarcinoma after age 50.
  - No formal staging system exists.
- **Remission:** induced by treatment with UDCA (§12).
- **Critical periods:**
  - Pregnancy, because of the risk of ICP.
  - Young adulthood, when early diagnosis allows UDCA to be started before complications.

---

## 9. Inheritance and Population

**Inheritance**
- Most patients are heterozygous: 63 of 79 variant carriers were monoallelic (PMID 23533021). This is consistent with autosomal dominant transmission with incomplete penetrance, or with a haploinsufficiency risk-factor model.
- Sources disagree. LOVD lists both AD and AR, and MedGen lists AR ([LOVD](https://databases.lovd.nl/shared/diseases/02316)).
- Biallelic carriers also exist (PMID 12891548).
- **Penetrance:** incomplete; women are affected more often. Quantitative penetrance estimates were not retrieved.
- **Expressivity:** variable, ranging from isolated gallstones to cholangiopathy.
- **Anticipation and mosaicism:** none reported.
- **Founder effects and carrier frequency:** not retrieved. gnomAD was not queried.

**Epidemiology**
- LPAC *"accounted for 0.5-1.9% of all patients admitted with symptomatic gallstone disease"* (PMID 33554096), about 1% of adult symptomatic cholelithiasis.
- *"The exact prevalence of LPAC remains unknown"* (PMC1910597).

**Demographics**
- Female predominance: 77% female (PMC7848766); male:female ratio about 1:3 (PMC1910597).
- In the MRI cohort, 66% were female and mean age was 40.8 years (PMID 36277956).
- Most published data come from French cohorts. Geographic distribution worldwide has not been established.

---

## 10. Diagnostics

**Clinical criteria**
- Rosmorduc 2007: consider LPAC when there is symptomatic cholelithiasis with ≥1 of the following (PMC1910597):
  - age under 40 at onset;
  - recurrence after cholecystectomy;
  - intrahepatic hyperechoic foci, sludge or microlithiasis;
  - first-degree family history of cholelithiasis;
  - history of ICP.
- Commonly applied version: ≥2 of the following (Dong 2021, PMC7848766):
  - age under 40;
  - recurrence after cholecystectomy;
  - intrahepatic microlithiasis on ultrasound.
- The 2016 EASL Clinical Practice Guidelines on gallstones (PMID 27085810) cover gallstone management. Their LPAC-specific recommendations were not retrieved.

**Imaging**
- Ultrasound is first line. It shows intrahepatic hyperechoic foci and comet-tail artefacts.
  - In primary intrahepatic lithiasis, comet-tail artefacts were seen *"in 82/112 (73%)"* and stones in 46%.
  - That study concluded: *"US, and not MRCP, should be the primary diagnostic tool in suspected primary-IHL patients."* (PMID 40359291, 2025)
- MRI/MRCP shows bile-duct abnormalities in 49%, more often in ABCB4 carriers (PMID 36277956).

**Laboratory and bile analysis**
- Liver tests (GGT, ALP) are used, but their sensitivity was not quantified in the retrieved sources.
- Hepatic bile composition, sampled by duodenoscopy or T-tube aspiration, shows low phospholipid content (PMC1910597). This is a research or specialist test.

**Genetic testing**
- Approach: targeted ABCB4 sequencing, or a cholestasis gene panel covering ABCB4, ABCB11, ATP8B1, TJP2 and related genes.
- Yield is about 45–56% (PMIDs 12891548, 33554096). A negative result does not exclude LPAC.
- Missense VUS are common (PMID 42069732).
- Exome sequencing may be useful for ABCB4-negative cases (for example, DHCR7 was considered in PMID 42339348).
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.

**Differential diagnosis**
- Ordinary cholesterol gallstones (later onset, no intrahepatic stones).
- Caroli disease, primary sclerosing cholangitis and other inflammatory bile-duct diseases (PMC1910597).
- PFIC3 (biallelic, paediatric, severe).
- Recurrent pyogenic (oriental) cholangitis and other primary intrahepatic lithiasis.

**Screening**
- Cascade testing of relatives is reasonable given that 48–61% of patients have a family history. No formal guideline was retrieved.
- Newborn and population screening are not applicable.

---

## 11. Outcome / Prognosis

- **Survival:** no survival or life-expectancy data were retrieved. With treatment, prognosis is generally good: *"The majority of patients with LPAC syndrome described in the literature do not develop recurrence or end-stage liver disease under medical treatment"* (PMC1910597).
- **Complications:**
  - cholangitis (24%) and pancreatitis (14%) (PMC7848766);
  - intrahepatic macrolithiasis requiring endoscopic or surgical procedures (PMID 42339348: *"delayed diagnosis can lead to severe complications requiring endoscopic and surgical intervention"*);
  - biliary cirrhosis (rare);
  - intrahepatic cholangiocarcinoma (rare, after age 50).
- **Prognostic factors:**
  - truncating variants (earlier onset; PMID 23533021);
  - carrying an ABCB4 variant at all (more frequent and severe MRI abnormalities, CBD stones, and hepatobiliary cancer history; PMIDs 36277956, 33554096);
  - delayed diagnosis.
- **Quality of life:** no validated QoL data were found.

---

## 12. Treatment

- **Ursodeoxycholic acid (ursodiol)** is first-line, long-term and prophylactic. NCIT:C1818 (Ursodiol); CHEBI:9907 (ursodeoxycholic acid).
  - It is a hydrophilic bile acid. The proposed mechanism is that it lowers biliary cholesterol saturation and bile toxicity; this mechanism was not verified for LPAC in the retrieved texts.
  - Recommendation: *"long-term curative or prophylactic therapy with UDCA should be initiated early"* once the diagnosis is confirmed (PMC1910597).
  - Response: Dong 2021 states that *"dramatic reduction in symptoms and complications has been widely observed in response to ursodeoxycholic acid (UDCA) therapy"* (PMC7848766). Response rates have not been quantified in an RCT.
  - Dose: no dose was stated in the retrieved texts.
- **Cholecystectomy**, NCIT:C51676 (Cholecystectomy).
  - *"Cholecystectomy is indicated in the case of symptomatic gallstones"* (PMID 17562004).
  - However, Dong 2021 notes that *"cholecystectomy as a first strategy is not rational"*, because symptoms recur afterwards.
- **Endoscopic and surgical treatment of intrahepatic or CBD stones:** ERCP or segmental hepatectomy for macrolithiasis (inferred from PMID 42339348). No NCIT IDs were retrieved.
- **Liver transplantation**, NCIT:C15271 (Liver Transplantation): *"Patients with end-stage liver disease may be candidates for liver transplantation"* (PMID 17562004).
- **Experimental and targeted:** small-molecule correctors of ABCB4 trafficking (preclinical; *"six hits were identified by high-content screening"*, PMID 39048674). No LPAC-specific clinical trials with NCT numbers were found.
- **Gene, cell or RNA therapy:** none for LPAC.
- **Pharmacogenomics:** none established.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond genetic counselling.
- **Secondary prevention:** recognise the clinical criteria early, especially gallstones before 40, recurrence after cholecystectomy, or ICP. Confirm with ultrasound and ABCB4 testing, then start UDCA.
- **Tertiary prevention:** lifelong UDCA to prevent recurrence and cholangiopathy (PMC1910597). Monitor during pregnancy for ICP; the higher ICP risk *"may call for specific monitoring"* (Dong 2021).
- **Counselling:** inheritance is mainly heterozygous with incomplete penetrance. Testing first-degree relatives is reasonable (inferred).
- **Vaccination, public health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs (NCBI Gene):**
  - mouse *Abcb4* 18670 (MGI:97569), NCBITaxon:10090 (Mus musculus);
  - rat *Abcb4* 24891;
  - dog *ABCB4* 482284.
  - The mouse gene is historically called *Mdr2*.
- **Naturally occurring disease in animals:** none was found; OMIA was not queried successfully.
- **Zoonotic or transmissible potential:** not applicable.

---

## 15. Model Organisms

**Abcb4 (Mdr2)−/− knockout mouse** (NCBITaxon:10090 (Mus musculus))
- Smit 1993, Cell, PMID 8106172: *"Homozygous disruption of the murine mdr2 P-glycoprotein gene leads to a complete absence of phospholipid from bile and to liver disease."*
  - Heterozygotes have *"half the level of phospholipid in bile"* and no liver pathology.
- Lammert 2004, Hepatology, PMID 14752830, titled *"a model for low phospholipid-associated cholelithiasis"*: over 50% develop gallbladder stones by 15 weeks, and over 40% of adult females have intra- or extrahepatic duct stones.
- Fickert 2004, Gastroenterology, PMID 15236191: sclerosing cholangitis caused by bile-acid regurgitation from leaky ducts.
- Cancer models:
  - hepatocellular carcinoma (PMID 29643204);
  - cholangiocarcinoma with transposon oncogene integration, where *"Tumors phenotypically resembled human CCA"* (PMID 39089631).

**Recapitulation and limitations**
- Mice reproduce well the low biliary PC, cholesterol crystals, gallbladder and duct stones, female bias of duct stones, and cholangiopathy.
- The main limitation is that homozygous null mice resemble PFIC3/sclerosing cholangitis more than the mostly heterozygous human LPAC. Heterozygous mice have no liver pathology.

**In vitro models**
- Cell-based ABCB4 trafficking and function assays, used for corrector screening (PMID 39048674).

**Resources:** MGI (MGI:97569), IMSR.

---

## Key references (retrieved this session)

- PMID 11313316 – Rosmorduc O et al. Gastroenterology 2001 (index description)
- PMID 12891548 – Rosmorduc O et al. Gastroenterology 2003
- PMID 17562004 – Rosmorduc O, Poupon R. Orphanet J Rare Dis 2007 ([PMC1910597](https://pmc.ncbi.nlm.nih.gov/articles/PMC1910597/))
- PMID 23533021 – Poupon R et al. Hepatology 2013 (156 patients, genotype–phenotype)
- PMID 33554096 – Dong C et al. JHEP Rep 2021 ([PMC7848766](https://pmc.ncbi.nlm.nih.gov/articles/PMC7848766/))
- PMID 36277956 – ABCB4 variant and MRI abnormalities, JHEP Rep 2022 ([PMC9582794](https://pmc.ncbi.nlm.nih.gov/articles/PMC9582794))
- PMID 35741809 – Genetic analysis review, Genes 2022 ([PMC9222727](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9222727/))
- PMID 8106172 – Smit JJ et al. Cell 1993
- PMID 14752830 – Lammert F et al. Hepatology 2004
- PMID 15236191 – Fickert P et al. Gastroenterology 2004
- PMID 28924228 – Dixon PH et al. Sci Rep 2017 (ICP)
- PMID 37212775 – MDR3 SNPs and ICP meta-analysis, 2023
- PMID 39048674 – ABCB4 correctors, Commun Biol 2024
- PMID 39089631 – Abcb4−/− cholangiocarcinoma model, J Hepatol 2025
- PMID 42069732 – ABCB4 missense interpretation, Sci Rep 2026
- PMID 40359291 – Ultrasound in primary intrahepatic lithiasis, 2025
- PMID 42339348, PMID 42829525 – case reports, 2026
- PMID 27085810 – EASL gallstone guidelines 2016 (abstract not available)

**Secondary aggregators:** [GARD](https://rarediseases.info.nih.gov/assets/singles/16683.json), [MedGen](https://https.ncbi.nlm.nih.gov/medgen/488946), [LOVD](https://databases.lovd.nl/shared/diseases/02316), [MedlinePlus ABCB4](https://medlineplus.gov/download/genetics/gene/abcb4.pdf), [NORD/MONDO](https://rarediseases.org/mondo-disease/low-phospholipid-associated-cholelithiasis/), [DOAJ Dong 2021](https://doaj.org/article/f08f48e1c420440a8d56583fcc1a87bc).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 25 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 19 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 13 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:69663` (1 mention), reported as "Orphanet"
- `MGI:97569` (2 mentions), reported as "mouse *Abcb4* 18670"

### Terms the ontology service could not be reached for

18 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0010939` (2 mentions)
- `HP:6000063` (1 mention)
- `HP:0012396` (1 mention)
- `HP:6001269` (1 mention)
- `GO:0016324` (3 mentions)
- `GO:0015722` (2 mentions)
- `CL:0000182` (2 mentions)
- `CL:1000488` (2 mentions)
- `CHEBI:64482` (1 mention)
- `CHEBI:16113` (1 mention)
- `CHEBI:9907` (2 mentions)
- `UBERON:0001283` (1 mention)
- `UBERON:0003704` (1 mention)
- `UBERON:0001174` (1 mention)
- `NCIT:C1818` (1 mention)
- `NCIT:C51676` (1 mention)
- `NCIT:C15271` (1 mention)
- `NCBITaxon:10090` (2 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001081` (1 mention)

13 of 34 terms resolved to a current term; the rest could not be looked up either way.