---
provider: claude_code
cached: false
start_time: '2026-12-23T19:49:05.390143'
end_time: '2026-12-23T19:57:34.453955'
duration_seconds: 509.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Constitutional Delay of Growth and Puberty
  mondo_id: MONDO:0700207
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: CDGP; self-limited delayed puberty; constitutional delay of growth and
    maturation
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
  web_search_requests: 12
  num_turns: 29
  total_cost_usd: 2.378367535
  session_id: 6e716c8d-eaa9-45d2-9907-bed1d47a6d90
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 206
  retrieval_calls: 201
  assistant_text_blocks: 9
citation_count: 26
reference_validation:
  total_references: 203
  verified: 190
  not_found: 13
  unverifiable: 0
  confabulation_rate: 0.064
  quotes_checked: 23
  quotes_valid: 19
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:31293522
  - PMID:34617615
  relevance_assessed: 190
  on_topic: 98
  off_topic: 10
  off_topic_references:
  - PMID:40149584
  - PMID:36791020
  - PMID:35140734
  - PMID:33946652
  - PMID:39718394
  - DOI:10.1210/endrev/bnad003
  - DOI:10.3389/fgene.2021.728827
  - DOI:10.3390/ijms22094690
  - PMC:PMC13221471
  - PMC:PMC9553112
  unresolved_references:
  - DOI:10.3390/biomedicines13030607
  - DOI:10.3389/fendo.2022.867001
  - DOI:10.1093/humrep/dew294
  - DOI:10.1007/s40618-022-01858-8
  - DOI:10.1172/jci.insight.99109
  - DOI:10.4274/jcrpe.galenos.2021.2021.0169
  - DOI:10.1016/s2352-4642(18)30377-8
  - DOI:10.22038/ijbms.2022.60962.13499
  - DOI:10.1152/ajpregu.2001.281.5.r1483
  - DOI:10.1186/s12902-026-02253-7
  - DOI:10.1530/ec-18-0043
  - DOI:10.1159/000499712
  - PMC:PMC6555080
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 49
  not_configured: 5
  not_configured_terms:
  - EXT_ID:27137492
  - EXT_ID:38677869
  - EXT_ID:27927844
  - EXT_ID:28562264
  - OMIM:619613
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Constitutional Delay of Growth and Puberty
- **MONDO ID:** MONDO:0700207 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** CDGP; self-limited delayed puberty; constitutional delay of growth and maturation
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Constitutional Delay of Growth and Puberty** covering all of the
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

PubMed and shell access need approval that no one can give in this run, so I'll check whether web search works.

Web search works. I'll use the web-fetch reader, in the foreground, to read the primary pages.

Europe PMC should carry the same records in an openly fetchable form.

Two abstract lookups are still running. In the meantime I'll fill the remaining gaps with searches: diagnostics thresholds, treatment doses, recent genetics and patient registry codes.

All 11 queries returned results. Every page came from the Europe PMC REST API, so I kept quotes at 125 characters or fewer. Where a page's abstract was cut off, the fetch tool supplied a model-written summary instead of the text. Those items are marked **[EXTRACTOR-ONLY]**: the numbers and quotes there are not verified verbatim and should be checked against the paper.

## Query 1: IGSF10 (EXT_ID:27137492)
- **PMID** 27137492 | **DOI** 10.15252/emmm.201606250 | **First author** Howard SR | **Journal** EMBO Mol Med, 8(6):626-642 | **Year** 2016
- Quotes: "we have identified rare mutations in IGSF10 in 6 unrelated families"; "Our evidence strongly suggests that mutations in IGSF10 cause DP in humans"
- Numbers: 6 unrelated families. The abstract names no individual variants.

## Query 2: HS6ST1 AND "delayed puberty" (2 hits)
- **PMID** 29931354 | **DOI** 10.1210/jc.2018-00646 | **First author** Howard SR | **Journal** J Clin Endocrinol Metab, 103(9):3420-3429 | **Year** 2018
  - Quotes: "A potentially pathogenic gene variant segregating with DP was identified in 1 of 28 known HH genes examined."; "This pathogenic variant occurred in HS6ST1 in one pedigree"; "vaginal opening was delayed in Hs6st1+/- mice despite normal postnatal growth"
  - Numbers: 67 probands and 93 relatives; six affected heterozygous members; P = 3.01 × 10-5; the variant reduced sulfotransferase activity in vitro.
- **PMID** 42358159 | PMCID PMC13480955 | **DOI** 10.1242/dev.204788 | **First author** Oleari R | **Journal** Development, 153(16):dev204788 | **Year** 2026 (epub 2026-07-31)
  - Quotes: "HS6ST1 variants are reported in individuals with GnRH deficiency (GD)"; "Our results establish a mechanistic role for HS6ST1 in GD"
  - Mouse study of combined Hs6st1 and Hs6st2 loss. It does not study delayed puberty directly.

## Query 3: EAP1 AND "delayed puberty" (5 hits; the fifth was read from the extractor summary)
- **PMID** 30608578 | PMCID PMC6452208 | **DOI** 10.1093/hmg/ddy451 | **First author** Mancini A | **Journal** Hum Mol Genet, 28(8):1357-1368 | **Year** 2019
  - Quotes: "We identified one in-frame deletion (Ala221del) and one rare missense variant (Asn770His) in EAP1"; "we have identified the first EAP1 mutations leading to reduced GnRH transcriptional activity"
  - Numbers: 67 probands and 93 relatives (same cohort as HS6ST1); two unrelated families; Ala221del reduces protein levels; Asn770His causes mislocalisation.
- **PMID** 17627301 | **DOI** 10.1172/jci31752 | **First author** Heger S | **Journal** J Clin Invest, 117(8):2145-2154 | **Year** 2007
  - Quote: "EAP1 expression increased selectively at puberty in both the nonhuman primate and rodent hypothalamus". Rodent and primate work, not human DP.
- **PMID** 22128022 | **DOI** 10.1210/en.2011-1541 | **First author** Dissen GA | **Journal** Endocrinology, 153(1):350-361 | **Year** 2012
  - Quote: "results in cessation of menstrual cyclicity in female rhesus monkeys". Monkey study.
- **PMID** 19022886 | **DOI** 10.1210/en.2008-0779 | **First author** Matagne V | **Journal** Endocrinology, 150(4):1870-1878 | **Year** 2009
  - Quote: "Eap1 expression increases at puberty driven by ovary-independent, centrally initiated events". Rat study.
- **PMID** 22209758 | **DOI** 10.1016/j.mce.2011.12.004 | **First author** Mueller JK | **Journal** Mol Cell Endocrinol, 351(2):184-198 | **Year** 2012 **[EXTRACTOR-ONLY]**
  - Extractor numbers: 5' flanking fragments of 998 and 2744 bp; TTF1 activates transcription; YY1, CUX1 and EAP1 repress it. The extractor's quotes are not verifiable.

No human DP primary study of EAP1 beyond Mancini 2019 was found.

## Query 4: LGR4 AND "delayed puberty" (8 hits; the last three were read from the extractor summary)
- **PMID** 32493844 | PMCID PMC7308048 | **DOI** 10.1172/jci.insight.133434 | **First author** Mancini A | **Journal** JCI Insight, 5(11):133434 | **Year** 2020
  - Quotes: "LGR4 was the only gene remaining after analysis"; "significantly enriched for potentially pathogenic, rare variants in 6 probands"; "Mice deficient in Lgr4 had significantly delayed onset of puberty and fewer GnRH neurons compared with WT"
  - Numbers: 160 individuals in 67 multigenerational families; 6 probands with rare variants. The abstract names no individual variants.
  - The extractor's "record 1" carries the same DOI as this paper and is a duplicate.
- Other LGR4 hits, not about DP:
  - PMID 40144372 | DOI 10.18699/vjgb-25-03 | Podvysotskaya VS | Vavilovskii Zhurnal Genet Selektsii, 2025 (iPSCs from Parkinson's patients with LGR4 c.1087G>T).
  - PMID 40149584 | DOI 10.3390/biomedicines13030607 | Lim W | Biomedicines, 2025 (osteoimmunology review).
  - PMID 36791020 | DOI 10.1210/endrev/bnad003 | Zhang N | Endocr Rev, 44(4):647-667, 2023. Quote: "An inactivating mutation p.R126X in LGR4 leads to osteoporosis". Lists hypothalamic-gonadal axis defects among LGR4 roles.
  - PMID 35707461 | DOI 10.3389/fendo.2022.867001 | Filipowska J | Front Endocrinol, 2022 (review).
  - **[EXTRACTOR-ONLY]**: PMID 36538378 | DOI 10.1172/jci164915 | Lucas C | J Clin Invest, 2023 (salt wasting, adrenal). PMID 35140734 | DOI 10.3389/fgene.2021.728827 | Yang L | Front Genet, 2021. PMID 33946652 | DOI 10.3390/ijms22094690 | Ordaz-Ramos A | Int J Mol Sci, 2021.

## Query 5: FTO AND "delayed puberty" (3 hits)
None of the three is a human delayed-puberty study. All are about precocious puberty or animal models.
- **PMID** 41244054 | PMCID PMC12615161 | **DOI** 10.3389/fendo.2025.1665391 | **First author** Zang S | **Journal** Front Endocrinol, 16:1665391 | **Year** 2025. Precocious puberty; rats and girls with CPP.
  - Quotes: "FTO knockdown delayed vaginal opening and suppressed BDNF/PI3K/Akt signaling"; "FTO overexpression activated BDNF/PI3K/Akt signaling in the ARC and accelerated puberty onset"
- **PMID** 34843901 | **DOI** 10.1016/j.mce.2021.111523 | **First author** Yang X | **Journal** Mol Cell Endocrinol, 542:111523 | **Year** 2022. Manganese-induced precocious puberty in rats.
  - Quote: "causing delayed puberty onset"
- **PMID** 38129517 | PMCID PMC10739951 | **DOI** 10.1038/s42003-023-05677-2 | **First author** Zang S | **Journal** Commun Biol, 6:1297 | **Year** 2023. Quote: "we observed advanced puberty onset". Rats.

## Query 6: MC3R AND puberty (12 hits; 10 read, 2 not read)
The two unread hits are on page 2 of the API (nextPageUrl). I did not fetch it.
- **PMID** 42303965 | PMCID PMC13272279 | **DOI** 10.1111/jne.70214 | **First author** Kaur TC | **Journal** J Neuroendocrinol, 38(6):e70214 | **Year** 2026
  - Quotes: "Carriage of the MC3R p.F45S variant was associated with differences in adult stature and the timing of sexual maturation."; "relatively greater subcutaneous fat deposition"
  - Numbers: UK Biobank of 500,000 individuals; rs143321797 (p.F45S).
- **PMID** 41410731 | PMCID PMC13215352 | **DOI** 10.1007/s40618-025-02774-3 | **First author** Durhan ST | **Journal** J Endocrinol Invest, 49(4):921-929 | **Year** 2026. Not puberty-focused.
  - Quote: "This variant is characterized by decreased activity and reduced cAMP signaling capacity."
  - Variant: Thr6Lys/Val81Ile haplotype.
- **PMID** 40247435 | PMCID PMC12703796 | **DOI** 10.1080/15548627.2025.2495224 | **First author** Patel TP | **Journal** Autophagy, 22(1):229-231 | **Year** 2026. Hepatic lipid droplets, not puberty.
  - Quote: "MC3R is important for hepatic autophagy and peripheral metabolism"
- **PMID** 42215442 | PMCID PMC13221471 | **DOI** 10.1038/s41467-026-73372-x | **First author** Seiler JL | **Journal** Nat Commun, 17:4808 | **Year** 2026. Obesity drug in primates, not puberty.
  - Quote: "selective MC3R agonism modulates food intake in a state-dependent manner"
  - Agent: 710GO (MC3R/MC4R dual agonist).
- **[EXTRACTOR-ONLY]** PMID 37339320 | PMCID PMC10655545 | **DOI** 10.1210/clinem/dgad373 | **First author** Duckett K | **Journal** J Clin Endocrinol Metab | **Year** 2023. Extractor numbers: 8/362 CDGP (2.2%), OR 4.17, P = .001; 4/657 nIHH (0.6%), OR 1.15, P = .779; 5774 controls; UK Biobank women OR 1.66, P = 3.90E-07.
- **[EXTRACTOR-ONLY]** PMID 37369769 | **DOI** 10.1038/s41598-023-37344-1 | **First author** Zheng Y | **Journal** Sci Rep | **Year** 2023. Extractor numbers: 185 short-stature, 258 severely obese, 192 lean controls; 11 variants.
- **[EXTRACTOR-ONLY]** PMID 36053086 | **DOI** 10.4274/jcrpe.galenos.2022.2022-5-21 | **First author** Yanik T | **Journal** J Clin Res Pediatr Endocrinol | **Year** 2023. Review.
- **[EXTRACTOR-ONLY]** PMID 39718394 | **DOI** 10.1113/jp286699 | **First author** Possa-Paranhos IC | **Journal** J Physiol | **Year** 2025. Mouse study.
- **[EXTRACTOR-ONLY]** PMID 34819624 | **DOI** 10.1038/s41574-021-00602-1 | **First author** Tysoe O | **Journal** Nat Rev Endocrinol | **Year** 2022. Commentary on Lam et al.; no abstract.
- **[EXTRACTOR-ONLY]** **Lam BYH (Nature 2021)**: PMID 34732894 | **DOI** 10.1038/s41586-021-04088-9 | **Journal** Nature | **Year** 2021. Extractor summary: human MC3R loss-of-function carriers had later puberty, reduced linear growth and lower IGF1; Mc3r-knockout mice had delayed sexual maturation. The extractor's quote "Here we present evidence that MC3R regulates the timing of sexual maturation" is not verbatim.

## Query 7: "constitutional delay" AND GHSR (6 hits, all read verbatim)
- **PMID** 31726455 | **DOI** 10.1159/000504783 | **First author** Barroso PS | **Journal** Neuroendocrinology, 110(11-12):959-966 | **Year** 2020 (epub 2019-11-15)
  - Quotes: "15 rare heterozygous missense variants in 15 patients with CDGP (25%)"; "IGSF10 and GHSR were the most prevalent affected genes in this group."
  - Numbers: 59 patients (48 boys, 11 girls); 36-gene panel; 7 genes with variants.
- **PMCID** PMC6555080 (no PMID or DOI) | **First author** Sales Barroso P | **Journal** J Endocr Soc, Suppl 1 | **Year** 2019. Conference abstract with no abstract text in the record.
- **PMID** 21646290 | **DOI** 10.1530/eje-11-0168 | **First author** Pugliese-Pires PN | **Journal** Eur J Endocrinol, 165(2):233-241 | **Year** 2011. The GHSR-specific paper.
  - Quotes: "This is the first report of GHSR mutations in patients with CDGP."; "Five different heterozygous point variations in GHSR were identified"
  - Variants: c.-6 G>C; p.Ser84Ile; p.Ala169Thr; p.Val182Ala; p.Ala358Thr. None were found in 694 control alleles. Two female patients carried p.Ser84Ile or p.Val182Ala.
  - Numbers: 96 children with idiopathic short stature (31 with CDGP).
- **PMID** 26030606 | **DOI** 10.1371/journal.pone.0128524 | **First author** Cousminer DL | **Journal** PLoS One, 10(6):e0128524 | **Year** 2015. No GHSR involvement.
  - Quote: "One gene, DNAH6, harbored 6 protein-altering low-frequency variants"
  - Numbers: 135 further CDGP subjects; 10 probands carried DNAH6 variants.
- **PMID** 24904855 | **DOI** 10.6065/apem.2013.18.2.71 | **First author** Kang BH | **Journal** Ann Pediatr Endocrinol Metab, 18(2):71-75 | **Year** 2013. ESR1, not GHSR.
  - Quote: "the frequency of G/G genotype at rs827421 in intron 1 of ESR1 was increased in CDGP boys"
  - Numbers: 7 CDGP patients vs 20 controls; P = 0.03.
- **PMID** 21176234 | **DOI** 10.1186/1477-7827-8-153 | **First author** El-Eshmawy MM | **Journal** Reprod Biol Endocrinol, 8:153 | **Year** 2010. Ghrelin and leptin, not GHSR.
  - Quote: "Adolescent boys with CDGP had significantly lower leptin and higher ghrelin than normal controls."
  - Numbers: 23 CDGP boys vs 20 controls.

## Query 8: "delayed puberty" AND "genetic" AND "hypogonadotropic hypogonadism" (8 hits; the last two read from the extractor)
- **PMID** 40101754 | **DOI** 10.1093/humrep/deaf041 | **First author** Castro S | **Journal** Hum Reprod, 40(5):904-918 | **Year** 2025
  - Quote: "absent or arrested puberty in males with CHH was linked to 93 genes, of which 29 were unequivocally disease-causing."
  - Numbers: 775 males from 245 publications; 1001 variants; 497 with bona fide disease-causing variants in 29 genes.
- **PMID** 36726466 | PMCID PMC9884699 | **DOI** 10.3389/fendo.2022.1069741 | **First author** Vezzoli V | **Journal** Front Endocrinol, 13:1069741 | **Year** 2022 (review)
  - Quote: "Distinguishing between self limited delayed puberty (SLDP) and congenital hypogonadotropic hypogonadism (CHH) may be tricky"
- **PMID** 36619551 | **DOI** 10.3389/fendo.2022.1019468 | **First author** Faienza MF | **Journal** Front Endocrinol, 13:1019468 | **Year** 2022 (review)
  - Quote: "the inception of pubertal development can be anticipated or delayed due to genetic and epigenetic changes"
- **PMID** 32508745 | **DOI** 10.3389/fendo.2020.00253 | **First author** Festa A | **Journal** Front Endocrinol, 11:253 | **Year** 2020 (review)
  - Quote: "new genes (i.e., IGSF10, HS6ST1, FTO, and EAP1)" (markup removed)
- **PMID** 31293522 | **DOI** 10.3389/fendo.2019.00423 | **First author** Howard SR | **Journal** Front Endocrinol, 10:423 | **Year** 2019 (review)
  - Quote: "Deleterious variants in FTO have been found in families with delayed puberty" (markup removed)
- **PMID** 34403359 | PMCID PMC8558847 | **DOI** 10.1530/eje-21-0387 | **First author** Saengkaew T | **Journal** Eur J Endocrinol, 185(5):617-627 | **Year** 2021
  - Verbatim abstract was cut off. **[EXTRACTOR-ONLY]** numbers: 46 patients; 54% SLDP and 46% IHH; predicted deleterious variants in 33% of the cohort (15 variants in 12 genes); 3 patients with IHH previously diagnosed as SLDP.
- **[EXTRACTOR-ONLY]** PMID 25636053 | PMCID PMC4399304 | **DOI** 10.1210/jc.2015-1080 | **First author** Zhu J | **Journal** J Clin Endocrinol Metab, 100(4):E646-E654 | **Year** 2015 ("A shared genetic basis for self-limited delayed puberty and idiopathic hypogonadotropic hypogonadism"). Extractor numbers: proband variant in 10/19 (53%) DP relatives vs 4/33 (12%) unaffected relatives, P = .003; 8/56 (14%) DP subjects without family history vs 1907/33855 (5.6%) controls, P = .01; genes IL17RD and TAC3.
- **[EXTRACTOR-ONLY]** PMID 31220230 | PMCID PMC6736054 | **DOI** 10.1210/er.2018-00248 | **First author** Howard SR | **Journal** Endocr Rev, 40(5):1285-1317 | **Year** 2019 (review; no key numbers).
- **Not found**: Cassatella 2018 did not appear among the 8 hits.

## Query 9: EXT_ID:38677869 (1 hit)
- **PMID** 38677869 | **DOI** 10.1016/j.ecl.2024.01.007 | **First author** Harrington J | **Journal** Endocrinol Metab Clin North Am, 53(2):267-278 | **Year** 2024 (review of CDGP)
  - Quote: "new advances in the understanding of the genetics underpinning CDGP"
  - No numbers in the abstract.

## Query 10: "familial" AND "delayed puberty" (4 hits)
- **PMID** 34930920 | PMCID PMC8688425 | **DOI** 10.1038/s41525-021-00274-w | **First author** Saengkaew T | **Journal** NPJ Genom Med, 6:107 | **Year** 2021
  - Quote: "Five rare predicted deleterious variants in Coiled-Coil Domain Containing 141 (CCDC141) were identified"
  - Numbers: 193 individuals from 100 families; 21 individuals from 6 families (6% of the tested cohort).
- **PMID** 25354429 | **DOI** 10.1007/s00431-014-2445-9 | **First author** Joustra SD | **Journal** Eur J Pediatr, 174(5):687-692 | **Year** 2015
  - Quote: "There is insufficient evidence to conclude that the three observed VUCSs in IGSF1 are associated with CDGP"
  - Numbers: 30 patients; 4 families; 3 variants of unknown significance; hyperprolactinaemia in 2 carriers.
- **PMID** 13602833 | **First author** Decourt J (with Doumic JM) | **Journal** Sem Hop, 34(47) | **Year** 1958. Title "[Familial delayed puberty]". French, no abstract, no DOI.
- **PMID** 12987843 | **First author** Decourt J (with Doumic JM) | **Journal** Bull Acad Natl Med, 136(18-19) | **Year** 1952. Title "[The frequency and significance of familial cases of delayed puberty]". French, no abstract, no DOI.

**Wehkalampi, "patterns of inheritance of constitutional delay of growth and puberty"** (1 hit)
- **PMID** 18160460 | **DOI** 10.1210/jc.2007-1786 | **First author** Wehkalampi K | **Journal** J Clin Endocrinol Metab, 93(3):723-728 | **Year** 2008
  - Quotes: "CDGP clusters in families."; "the inheritance pattern of CDGP was consistent with autosomal dominant inheritance"
  - Numbers: 492 subjects screened; 95 male and 29 female probands; 80% of male and 75% of female probands had a first-degree relative with CDGP; 17 of 23 extended unilineal pedigrees (74%) were consistent with autosomal dominant inheritance; male relatives 79/148 (53%) vs female 64/164 (39%), P = 0.01.

## Query 11: "constitutional delay" AND (methylation OR microRNA OR proteomic OR metabolomic)
- **0 hits.** Nothing found. The title-only restriction may be why. A broader query would need a follow-up.

## URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A27137492&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22HS6ST1%22%20AND%20%22delayed%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22EAP1%22%20AND%20%22delayed%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22LGR4%22%20AND%20%22delayed%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22FTO%22%20AND%20%22delayed%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22MC3R%22%20AND%20puberty&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22constitutional%20delay%22%20AND%20GHSR&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22delayed%20puberty%22%20AND%20TITLE%3A%22genetic%22%20AND%20%22hypogonadotropic%20hypogonadism%22&resultType=core&format=json&pageSize=15
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38677869&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22familial%22%20AND%20TITLE%3A%22delayed%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22patterns%20of%20inheritance%20of%20constitutional%20delay%20of%20growth%20and%20puberty%22&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22constitutional%20delay%22%20AND%20%28methylation%20OR%20microRNA%20OR%20proteomic%20OR%20metabolomic%29&resultType=core&format=json&pageSize=10

## Not found or not read
- Cassatella 2018 was not in the Query 8 results.
- Query 5 returned no human FTO delayed-puberty study.
- Query 6: 2 of 12 hits were on page 2 and were not read.
- Query 11 returned 0 hits.

Next I'll verify the records that came back only as summaries, one record at a time.

## Europe PMC report (11 queries)

All 17 Europe PMC pages returned HTTP 200 as JSON, flagged as a non-preapproved source, so quotes are capped at 125 characters and everything else is paraphrased. Some long pages were truncated, and the tool summarized the remainder. Those records are tagged **[S]**: their details come from the tool's summary, not verbatim text, and they are unverified. Records with no abstract in the JSON are noted as such.

### (1) Sedlmeyer 2002 title search: found
- **PMID 11932291** | DOI 10.1210/jcem.87.4.8395 | First author Sedlmeyer IL (Palmert MR second) | J Clin Endocrinol Metab, 2002 Apr
  - n=232 (158 males, 74 females) aged 18 or younger, seen 1/96–7/99. Constitutional delay (CD) 53% (63% of males, 30% of females); functional HH 19%; permanent HH 12%; permanent hypergonadotropic 13%; unclassified 3%.
  - 50 different etiologies. Family history: at least a tendency to delay in 77% of CD and 64% of functional HH families; diagnostic delay in 38% of CD and 44% of functional HH families.
  - 22% of subjects had BMI SD score at or above the 85th percentile.
  - Quotes: "constitutional delay of growth and maturation (CD), which affected 53% of the subjects"; "Family histories of pubertal timing among primary relatives"; "50 different etiologies led to pubertal delay within our case series"

### (2) EXT_ID:27927844: found
- **PMID 27927844** | DOI 10.1093/humrep/dew294 | First author Varimo T | Hum Reprod, 2017 Jan
  - Retrospective, 589 records (2004–2014). 174 boys and 70 girls analysed.
  - Boys with cryptorchidism: OR 17.2 (95% CI 3.4–85.4) for permanent hypogonadism. Boys with growth velocity below 3 cm/yr: 19% vs 4% functional HH.
  - Cut-offs in prepubertal boys (CDGP vs CHH): testicular volume 1.1 ml (sensitivity 100%, specificity 91%); GnRH-induced max LH 4.3 IU/L (100%, 75%); basal inhibin B 61 ng/L (90%, 83%).
  - Quotes: "Thirty etiologies that underlie DP were identified."; "a history of cryptorchidism in the boys was associated with an increase in the risk of permanent hypogonadism"

### (3) Inhibin B, AMH, INSL3
- **Inhibin B query (TITLE:"delayed puberty" AND TITLE:"inhibin B"): hitCount 3**
  - **PMID 35841519** | DOI 10.1007/s40618-022-01858-8 | Chaudhary S | J Endocrinol Invest, 2022. GnRH-stimulated inhibin B cut-offs 113.5 pg/ml (boys) and 72.6 pg/ml (girls), 100% sensitivity and specificity for documenting puberty. Validation accuracy: GnRH-iB 93.75%, basal inhibin B 81.25%, basal LH 68.75%. Quote: "GnRHa-stimulated inhibin B (GnRH-iB) is a convenient and easily employable test"
  - **PMID 34010394** | DOI 10.1210/clinem/dgab357 | Chaudhary S | J Clin Endocrinol Metab, 2021. FSH-stimulated inhibin B cut-offs 116.14 pg/mL (males) and 116.50 pg/mL (females), 100% sensitivity and specificity. Increments after FSH in spontaneous puberty: 188.8 pg/mL (males), 1065 pg/mL (females). Quote: "FSH-iB can be considered a novel and promising investigation for prediction of onset of puberty"
  - **PMID 20826577** | DOI 10.1210/jc.2010-1535 | Coutant R | J Clin Endocrinol Metab, 2010. 82 boys aged 14–18 (16 IHH, 15 CPHD, 51 CDP). Basal inhibin B at or below 35 pg/ml (genital stage 1): sensitivity and specificity 100%. At or below 65 pg/ml (stage 2): sensitivity 86% and 80%, specificity 92% and 88%. Quote: "sensitivity and specificity were 100% for INHB concentration of 35 pg/ml or less"
- **AMH query (TITLE:"delayed puberty" AND TITLE:"AMH"): hitCount 0.** Not found.
- **INSL3 query (TITLE:"delayed puberty" AND TITLE:"INSL3"): hitCount 1**
  - **PMID 36523592** | DOI 10.3389/fendo.2022.1076984 | Abbara A | Front Endocrinol, 2022. Boys with CDGP (51) or CHH (9), plus 44 adult men. Median INSL3 in boys: 0.35 vs 0.15 ng/ml (p=0.0002). Median inhibin B in boys: 182 vs 59 pg/ml. auROC in boys: INSL3 86.7%, inhibin B 98.5%. Quote: "INSL3 better identifies CHH in adult men, whereas INB better identifies CHH in boys with delayed puberty"

### (4) Kisspeptin AND delayed puberty: hitCount 4
- **PMID 29669934** | DOI 10.1172/jci.insight.99109 | Chan YM | JCI Insight, 2018. 15 children with delayed/stalled puberty (11 boys, 4 girls). 6 had a spontaneous LH pulse; 7 had no response to kisspeptin; 1 intermediate. Quote: "Seven subjects had no response to kisspeptin, and one subject exhibited an intermediate response"
- **PMID 31994363** | DOI 10.23736/s0391-1977.20.03101-6 | Nikitina IL | Minerva Endocrinol, 2020. 22 boys with hypogonadotropic DP. Median plasma kisspeptin 45.0 pg/mL (DP) vs 13.8 pg/mL (controls). Cut-off 16.9 pg/mL: sensitivity 72.7%, specificity 92.0%. Quote: "Plasma KP level exceeding 16.9 pg/mL was a reliable predictor of hypoganadotropic DP"
- Non-human, not used: PMID 41893538 (Arteaga-Silva, rats, Toxics 2026); PMID 41953732 (Szysiak N, ewes, J Vet Res 2026).

### (5) Letrozole
- **TITLE:"letrozole" AND TITLE:"constitutional delay": hitCount 6 (all 6 accounted for)**
  - **PMID 34477355** | DOI 10.4274/jcrpe.galenos.2021.2021.0169 | Dutta D | J Clin Res Pediatr Endocrinol, 2022. Meta-analysis of 7 RCTs. Predicted adult height: letrozole vs placebo MD 4.63 cm (3.90–5.36); vs testosterone MD 2.21 cm (−1.71 to 6.16), NS. Testicular volume vs testosterone MD 3.36 mL (0.58–6.75). Quote: "Letrozole was superior to placebo"
  - **PMID 31958337** | DOI 10.1093/humrep/dez231 | Kohva E | Hum Reprod, 2020. 28 boys (letrozole 2.5 mg/day, n=15; testosterone 1 mg/kg/month, n=13) for 6 months. Quote: "AMH levels decreased in both treatment groups during the 12-month follow-up"
  - **PMID 30612946** | DOI 10.1016/s2352-4642(18)30377-8 | Varimo T | Lancet Child Adolesc Health, 2019. 30 boys randomized, 15 per arm. Testicular growth at 6 months: 7.2 mL (letrozole) vs 2.2 mL (testosterone). Quote: "Testicular growth from baseline to 6 months was greater in the letrozole group"
  - **PMID 31819302** | DOI 10.5455/medarh.2019.73.307-310 | Rohani F | Med Arch, 2019. 8 letrozole vs 8 controls. Final height 171 ± 4.5 vs 168.8 ± 4.1 cm. Quote: "The final heights for Lz group were significantly (p=0.04) higher than the control group"
  - **PMID 20628237** | DOI 10.1159/000315482 | Salehpour S | Horm Res Paediatr, 2010. [S] Double-blind, 91 boys with CDGP, 2 years of letrozole, oxandrolone or placebo. Letrozole raised predicted adult height more than the other arms. No verbatim text read.
  - **PMID 16649968** | DOI 10.1111/j.1365-2265.2006.02499.x | Hero M | Clin Endocrinol, 2006. [S] 17 boys; testosterone + letrozole vs testosterone + placebo. Near-final height reported as 175.8 vs 169.1 cm. No verbatim text read.
- **TITLE:"letrozole" AND "delayed puberty": hitCount 10. Only 8 shown; 2 not read.**
  - **DOI 10.1016/s2352-4642(18)30405-x**, **PMID 30612947** | Dattani MT | Lancet Child Adolesc Health, 2019. Comment on the Varimo 2019 trial. No abstract in the record.
  - **PMC13645684** (no PMID or DOI in the record) | Liu P | Front Endocrinol, 2026. Letrozole plus rhGH in boys aged 10 or older with advanced bone age. No abstract in the record.
  - **PMID 35656443** | DOI 10.22038/ijbms.2022.60962.13499 | Shaaban Z | Iran J Basic Med Sci, 2022. [S] Prenatal letrozole in rats (not human).
  - **PMID 34395338** | DOI 10.3389/fped.2021.675934 | Wu H | Front Pediatr, 2021. [S] Case report, Myhre syndrome boy treated with GH plus letrozole.
  - Also repeated: 31958337, 31819302. Not relevant: 40943563 (rat skin), 40427455 (rat PCOS).

### (6) Testosterone AND (constitutional delay OR delayed puberty): hitCount 55; 15 shown
- **PMID 42316341** | DOI 10.3345/cep.2026.00675 | Soliman AT | Clin Exp Pediatr, 2026. Systematic review plus exploratory meta-analysis: 20 original studies, 1,329 boys; 2 controlled studies (46 boys) pooled. Height velocity MD 2.40 cm/yr (1.49–3.32), I²=0%. Quote: "Random-effects pooling showed a statistically significant increase in short-term height velocity"
- **PMID 42299320** | DOI 10.1210/jendso/bvag123 | Raivio T | J Endocr Soc, 2026. 28 boys randomized to letrozole (n=15) or IM testosterone (n=13). Baseline INSL3 1.4 (testosterone) vs 1.9 ng/mL (letrozole), P=.39. Quote: "Exogenous testosterone thus transiently suppresses INSL3 via gonadotropin inhibition in early puberty"
- **PMID 42044871** | DOI 10.1515/jpem-2025-0719 | Österbrand M | J Pediatr Endocrinol Metab, 2026. Randomized to testosterone enanthate or undecanoate. Group sizes appear inconsistently in the abstract (12/12 and 12/15). 26 completed; mean growth 9.3 cm at 12 months. Quote: "Both regimens induced pubertal progression and a mean growth of 9.3 cm 12 months after start of replacement treatment"
- **PMID 41150624** (no DOI in record) | Lhamu U | R I Med J, 2025. Retrospective, 16 boys, testosterone cypionate 50 mg × 6. Testosterone vs growth velocity r=0.74 (p=0.008). Quote: "There was a positive correlation between testosterone and GV (r= 0.74, p-value= 0.008)"
- **PMID 36872942** | DOI 10.2147/ijgm.s396144 | Jabari M | Int J Gen Med, 2023. PRISMA review of transdermal vs IM testosterone. [S] 126 screened, 39 full texts reviewed, 5 included.
- No abstracts: PMID 42767665 (Boltaboeva M, commentary, DOI 10.3345/cep.2026.02159); PMID 42802708 (Soliman AT, reply, DOI 10.3345/cep.2026.02285).
- [S] summaries, unverified:
  - PMID 32610327 | DOI 10.1159/000508290 | Lee SL | Horm Res Paediatr, 2020. Duchenne boys (16), lumbar BMD rise.
  - PMID 28848608 | DOI 10.5812/ijem.42311 | Giri D | Int J Endocrinol Metab, 2017. 23 boys (10 treated). First-year height velocity about 8.4 vs 6.1 cm/yr.
  - PMID 28695484 | DOI 10.1007/s40618-017-0726-7 | Chioma L | J Endocrinol Invest, 2018. 73 boys in 3 groups.
  - PMID 28261833 | DOI 10.1111/cen.13321 | Sukumar SP | Clin Endocrinol, 2017. 30 boys; 4-h LH cut-off 14.7 IU/l.
  - PMID 25594861 | DOI 10.1210/jc.2014-3631 | Lawaetz JG | JCEM, 2015. 451 boys; oral testosterone in 96; height −1.9 to −1.5 SD.
  - PMID 11641119 | DOI 10.1152/ajpregu.2001.281.5.r1483 | Azooz OG | Am J Physiol, 2001. Rat colitis, not human.

### (7) EXT_ID:28562264: found
- **PMID 28562264** | DOI 10.1542/peds.2016-3177 | Zhu J | Pediatrics, 2017 Jun. Review. The abstract gives no numeric values. Quotes: "Most studies on adult outcomes of self-limited delayed puberty have been in small series"; "a history of delayed puberty appears to be protective for breast and endometrial cancer in women"

### (8) Constitutional delay AND (bone OR final height OR adult height OR psychosocial): hitCount 35; first 20 read
- **PMID 41933328** | DOI 10.1186/s12902-026-02253-7 | Wang L | BMC Endocr Disord, 2026. Meta-analysis of 13 retrospective studies, 803 patients. Final height MD 1.78 cm (0.47–3.08), P=0.0076. Testosterone vs oxandrolone MD 2.64 cm. Short vs long course MD 2.70 cm. Quote: "significantly increased measured final adult height"
- **PMID 40094311** | DOI 10.4274/jcrpe.galenos.2025.2024-11-6 | Akın Kağızmanlı G | J Clin Res Pediatr Endocrinol, 2025. 62 boys. Final height SD −0.6 ± 0.9. BoneXpert underestimated final height (p<0.001). Quote: "Almost all patients (n=60, 97%) achieved adult height within the target range"
- **PMID 40784365** | DOI 10.1016/j.jped.2025.101429 | Luciano TM | J Pediatr (Rio J), 2025. 46 untreated boys. 17% still short at final assessment; median spontaneous puberty onset 15 years. Quote: "None of the patients received pharmacological treatment"
- **PMID 41054004** | DOI 10.1111/cen.70039 | Kariola L | Clin Endocrinol (Oxf), 2026. 30 boys randomized to letrozole or IM testosterone. Sociability higher with letrozole at 6 and 12 months. Quote: "did not result in any adverse psychosocial effects on the temperament characteristics assessed"
- Comment, no abstract: PMID 41327630 (Sah SS, DOI 10.1111/cen.70072).
- Repeated: PMID 31819302.
- [S] summaries, unverified:
  - PMID 29459422 | DOI 10.1530/ec-18-0043 | Rohani F | Endocr Connect, 2018. Most CDGP boys' near-final height below predicted.
  - PMID 31048583 | DOI 10.1159/000499712 | Reinehr T | Horm Res Paediatr, 2019. Bayley-Pinneau overestimated predicted height, median +4.1 cm.
  - PMID 15751606 | DOI 10.1515/jpem.2005.18.2.171 | Poyrazoğlu S | JPEM, 2005. 151 children.
  - PMID 15751605 | DOI 10.1515/jpem.2005.18.2.165 | Butenandt O | JPEM, 2005. 33 patients from tall families.
  - PMID 21275115 | no DOI | Doneray H | West Indian Med J, 2010. 90 boys, BMD.
  - PMID 19565936 | no DOI | Doneray H | West Indian Med J, 2008. 90 boys, bone turnover markers.
  - PMID 10559666 | DOI 10.1159/000023375 | Rensonnet C | Horm Res, 1999. 39 boys.
  - PMID 2248500 | DOI 10.1136/adc.65.10.1109 | Crowne EC | Arch Dis Child, 1990. 43 boys; adult SDS −1.6.
  - PMID 17020647 | no DOI | Krajewska-Siuda E | 2006 (Polish, English abstract). 69 boys.
  - PMID 7699531 | DOI 10.1016/s0022-3476(95)70347-0 | Albanese A | J Pediatr, 1995. 78 boys.
  - PMID 15687323 | DOI 10.1210/jc.2005-0086 | Krupa B | JCEM, 2005. 41 boys, bone density.
  - PMID 16649968 (Hero 2006): see (5).

### (9) "puberty timing" AND "UK Biobank" AND Day 2015: hitCount 3
- **PMID 26084728** | DOI 10.1038/srep11208 | Day FR | Sci Rep, 2015. UK Biobank, White ethnicity: 250,037 women and 197,714 men. Outcomes with at least 500 cases, corrected P < 7.48 × 10⁻⁵. Earlier or later puberty linked to higher risk for 48 adverse outcomes. Quotes: "higher risks for 48 adverse outcomes, across a range of cancers"; "earlier puberty timing was associated with higher risks for angina, hypertension and T2D"
- **PMID 31905226** | DOI 10.1371/journal.pmed.1003017 | Cheng TS | PLoS Med, 2020. Not UK Biobank. Earlier menarche vs later: RR 1.39 (1.25–1.55) for type 2 diabetes.
- **PMID 35381915** | DOI 10.1007/s10519-022-10100-3 | Silventoinen K | Behav Genet, 2022. Finnish twins (9,080). Quote: "Early puberty is not an independent risk factor for adult obesity"

### (10) Constitutional delay AND (energy expenditure OR BMI OR ADHD OR celiac OR growth hormone): hitCount 20; first 15 read
- **PMID 33113160** | DOI 10.1111/cen.14358 | Binder G | Clin Endocrinol (Oxf), 2021. 38 German CDGP boys. Height velocity 13.4–14.9 y: 5.2 cm/yr (CDGP) vs 3.5 cm/yr (organic GHD), p<.0001. Quote: "prepubertal adolescents with CDGP grow faster than patients with organic GHD"
- **PMID 32720501** | DOI 10.23736/s0391-1977.20.03228-9 | Galazzi E | Minerva Endocrinol, 2020. Narrative review, no numbers. Quote: "CDGP is by far the most prevalent entity in boys"
- **PMID 25317732** | DOI 10.1038/srep06061 | Gunn KC | Sci Rep, 2014. 70 children treated with GH. First-year GV-SDS −1.9 to +2.7. Predicted adult height SDS +0.94. Quote: "greater bone age delay was associated with greater initial improvement in height"
- **PMID 27513963** | DOI 10.1159/000448283 | Rothermel J | Horm Res Paediatr, 2016. 26 familial short stature, 38 CDG, 14 GHD. Height SDS loss years 0–2 in CDG −0.92 vs −0.11 (years 2–5). Quote: "Children with FSS and CDG showed a decline in height SDS mainly in the first 2 years of life"
- **PMID 15240610** | DOI 10.1210/jc.2003-031948 | Racine MS | JCEM, 2004. 6 boys; testosterone raised nocturnal GH AUC. Quote: "T treatment was associated with a 92.6% increase in mean nocturnal GH secretion area under the curve"
- **PMID 16785149** | DOI 10.1080/14767050600762131 (from full-text link; no doi field) | Błogowska A | Gynecol Endocrinol, 2006. Girls: 11 CDP vs 40 normal puberty. NPY 199.4 vs 56.9 pg/ml. Quote: "CDP girls demonstrated significantly higher NPY concentrations"
- **PMID 2346341** | DOI 10.1136/adc.65.4.448 | Buyukgebiz A | Arch Dis Child, 1990. 26 boys; oxandrolone and r-hGH each doubled growth rate. Quote: "Both regimens increased growth rate twofold, oxandrolone to a greater extent than r-hGH"
- [S] summaries, unverified: PMID 8460065 (Kerrigan JR, Pediatr Res, 1993; 7 boys); PMID 8319371 (Malhotra A, Clin Endocrinol, 1993; 10 boys, oxandrolone); PMID 3195533 (Chalew SA, 1988; 8 adolescents, testosterone); PMID 3772658 (Lanes R, J Pediatr, 1986; 20 vs 10 controls); PMID 3248354 (Clayton PE, Clin Endocrinol, 1988; 13 boys); PMID 6632708 (Bierich JR, Klin Padiatr, 1983; 13 patients); PMID 3453496 (Lanes R, Pediatrician, 1987; review); PMID 3131726 (Martha PM, Pediatr Res, 1988; 8 boys).
- None of the 15 visible records was about energy expenditure, ADHD, or celiac disease.

### (11) Jonsdottir-Lewis OR "etiology of delayed puberty", 2000–2015: hitCount 54; 10 read
- Mostly unrelated (vaccines, GWAS, chemistry, burnout, etc.). Matched "Jonsdottir" authors, not the target paper.
- **PMID 22723321** | DOI 10.1210/jc.2012-1598 | Harrington J (Palmert MR second) | JCEM, 2012. Clinical review of diagnostic tests for CDGP vs IHH. No numeric data in the abstract. Quote: "A single inhibin B level in two recent studies demonstrated good differentiation between groups"
- **Not found:** the "boys 70% / girls 32%" figures, and any Jonsdottir-Lewis paper, in the visible results.

### "First-degree relatives" AND "delayed puberty" AND Palmert: hitCount 0
- Not found. The Sedlmeyer 2002 abstract uses "primary relatives" instead (see (1)).

## Not found or not read
- AMH title search: 0 hits.
- "First-degree relatives" Palmert search: 0 hits.
- Jonsdottir-Lewis "boys 70%, girls 32%": not found.
- Letrozole AND "delayed puberty": 2 of 10 hits not read.
- Testosterone search: 40 of 55 hits not read.
- Bone/height/psychosocial search: about 15 of 35 hits not read.
- Constitutional delay with energy expenditure/ADHD/celiac: 5 of 20 hits not read.

## URLs read
All under `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=…&resultType=core&format=json&pageSize=N`, with queries as in the task (pageSize 5 for (1), (2), (7); 10 for (3), (9), (11); 8 for (4), (5b); 15 for (6), (10); 20 for (8); 8 for (5a) with no pageSize given; 10 for (9) with no pageSize given).

One last batch to cover the remaining gaps: energy metabolism, human FTO evidence, girls' dosing, bone and height outcomes, and quality of life.

# Constitutional Delay of Growth and Puberty (MONDO:0700207): Disease Characteristics Report

**Scope and causal gene.** This report covers MONDO:0700207 (constitutional delay of growth and puberty), abbreviated CDGP and also called self-limited delayed puberty (SLDP). **No single causal gene is established.** CDGP is a clinically defined, genetically heterogeneous, familial trait. Rare variants in *IGSF10*, *HS6ST1*, *LGR4*, *IRF2BPL* (alias EAP1), *FTO*, *MC3R*, *TAC3*, *IL17RD*, *GHSR*, *CCDC141* and *DLG2* have been implicated in subsets of families or patients. None should be entered as "the" gene.

**How the evidence was retrieved**
- Direct PubMed access was unavailable. Abstracts were read through the Europe PMC API using a page-reading tool, and quotes are as that tool returned them.
- Three open-access reviews were read in part as full text (PMID 32508745, 34617615, 31293522). Almost everything else is abstract-level.
- Items marked † come from search-engine summaries or tool-generated summaries. Check them against the source before curation.
- "SLDP" and "CDGP" are treated as synonyms. Some SLDP cohorts did not require short stature or slow childhood growth.

---

## 1. Disease Information

**Overview.** MONDO defines the entity as a "Transient state of hypogonadotropic hypogonadism associated with prolongation of childhood phase of growth, delayed skeletal maturation, delayed and attenuated pubertal growth spurt, and relatively low insulin-like growth factor-1 secretion." The definition is sourced to PMID 23087852 ([OLS record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0700207)).

- **Working definition of delayed puberty:** no breast development by 13 years in girls, or testicular volume below 4 mL by 14 years in boys (PMID 34617615).
- **Working definition of SLDP:** puberty completes spontaneously "by age 18 years" (PMID 37701896).
- **Status:** the Merck Manual calls it a "self-limiting form of normal development" and a diagnosis of exclusion ([Merck Manual](https://www.merckmanuals.com/professional/pediatrics/endocrine-disorders-in-children/delayed-puberty)). Whether it is a disease or a variant of normal is debated.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0700207 (constitutional delay of growth and puberty) |
| Cross-references on that record | SNOMED CT 237813007; UMLS C0342538; MedGen 575091; ICD-11 foundation 1683573263 |
| Related MONDO term | MONDO:0859205 (delayed puberty, self-limited), mapped to OMIM:619613 |
| ICD-10-CM | E30.0 Delayed puberty; listed synonyms include "Constitutional delay of puberty"† ([AAPC](https://www.aapc.com/codes/icd-10-codes/E30.0)) |
| Orphanet, MeSH | Not retrieved |

**Curation alert.** MONDO:0700207 itself lists no OMIM ID. MONDO:0859205 carries OMIM:619613 but is flagged for obsoletion because it "is a not a disease", with no replacement given ([OLS record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0859205)). I would not transfer the OMIM number without review.

**Synonyms:** CDGP; self-limited delayed puberty; constitutional delay of growth and maturation; constitutional delay of puberty.

**Source type:** aggregated literature (clinic cohorts, pedigree studies, trials and reviews), not individual patient records.

---

## 2. Etiology

**Primary cause.** CDGP is a multifactorial, strongly familial delay in reactivating the hypothalamic-pituitary-gonadal (HPG) axis. In most patients the molecular cause is unknown: exome sequencing found a likely causal variant in only 24% of SLDP cases (PMID 34617615).

**Genetic risk factors**
- **Family history:** 80% of male and 75% of female probands had an affected first-degree relative (PMID 18160460). In an earlier pedigree study, relative risk was 4.8 in first-degree and 3.2 in second-degree relatives (reviewed in PMID 32508745).
- **Heritability of pubertal timing:** about 50–80% of variation in the general population (PMID 34617615).
- **Rare variants:** see Section 4.

**Environmental and physiological risk factors**
- **Energy status:** pubertal onset needs a minimum energy availability, and "higher BMI is associated with earlier puberty" (PMID 31293522). In one small study, "Adolescent boys with CDGP had significantly lower leptin and higher ghrelin than normal controls" (23 vs 20 boys; PMID 21176234).
- **Dioxins:** see Section 5. This evidence concerns pubertal timing in general, not diagnosed CDGP.
- **Sex:** boys predominate in clinics, but referral bias probably contributes (Section 9).

**Protective factors.** No validated protective variant or exposure for CDGP was found.

**Gene-environment interaction.** In 392 Russian boys, common glucocorticoid receptor and estrogen receptor-α polymorphisms "may modify" the dioxin–pubertal onset association (PMID 23060366). This is exploratory and not specific to CDGP.

---

## 3. Phenotypes

Onset is in childhood or adolescence, and most features resolve once puberty completes. Reliable frequencies are sparse, so gaps are stated rather than estimated.

| Phenotype | HPO term | Type | Evidence and frequency |
|---|---|---|---|
| Delayed puberty | HP:0000823 (Delayed puberty) | Sign | Defining feature |
| Delayed breast development | HP:0025515 (Delayed thelarche) | Sign | Defining in girls |
| Late menarche | HP:0012569 (Delayed menarche) | Sign | Expected downstream; frequency not retrieved |
| Small testes for age | HP:0008734 (Decreased testicular size) | Sign | Volume below 4 mL at 14 years defines delay in boys |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | Imaging | Often delayed by 2 or more years (Merck Manual) |
| Short stature | HP:0004322 (Short stature) | Sign | Common in clinic cohorts but not universal |
| Slow growth | HP:0001510 (Growth delay) | Sign | Variable; see below |
| Low LH | HP:0030344 (Decreased circulating luteinizing hormone level) | Laboratory | Transient, prepubertal pattern |
| Low testosterone | HP:0040171 (Decreased serum testosterone concentration) | Laboratory | Transient, in boys |
| Low IGF-1 | HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) | Laboratory | "relatively low" (PMID 23087852) |
| Transient hypogonadotropic state | HP:0000044 (Hypogonadotropic hypogonadism) | Laboratory | Functional and self-resolving |
| Reduced bone density | HP:0000938 (Osteopenia) | Imaging | Total-body BMD at least 1 SD low in 56%, and lumbar spine in 66%, of 41 boys (PMID 15687323) |
| Lower self-image | HP:0031469 (Low self-esteem) | Psychosocial | Variable; see below |

**Growth pattern**
- Height SDS loss is concentrated in the first two years of life: −0.92 in years 0–2 vs −0.11 in years 2–5 (38 children with constitutional delay of growth; PMID 27513963).
- At about 13.4–14.9 years, boys with CDGP grew 5.2 cm/yr, vs 3.5 cm/yr in organic growth hormone deficiency (PMID 33113160).
- Not every patient fits: "constitutional features involving short stature or slow growth in early childhood are not seen in all patients" (PMID 31293522).
- In 99 girls and 228 boys, two growth trajectories emerged, one with stable and one with declining height percentiles (PMID 36007499).

**Quality of life**
- In a trial of 22 boys with CDGP, "no HRQoL dimension was inferior compared to the age-matched reference population", although perceived physical appearance was lower at baseline (0.75 vs 0.92, P=0.004; PMID 36518253).
- In a 2026 randomized study of 27 boys, "Low-dose testosterone therapy improves generic quality of life and mood in boys with self-limited delayed puberty" (PMID 42044871). It compared two testosterone regimens, so improvement cannot be separated from time or placebo effects.

**Red flags against CDGP:** HP:0000458 (Anosmia), HP:0000028 (Cryptorchidism) and HP:0000054 (Micropenis). They are not absolute: at least one classic feature occurred in 15.4% of SLDP vs 38.5% of hypogonadotropic hypogonadism (HH) cases (PMID 37701896).

---

## 4. Genetic and Molecular Information

### Candidate genes

| Gene | Human evidence | Functional evidence | Strength (my assessment) |
|---|---|---|---|
| HGNC:26384 (IGSF10) | "rare mutations in IGSF10 in 6 unrelated families" (PMID 27137492) | Mutant protein retained in cells and not secreted†; knockdown reduced GnRH neuron migration in vitro and in zebrafish† | Moderate to strong |
| HGNC:5201 (HS6ST1) | One pedigree with six affected heterozygotes; 1 of 28 HH genes examined (PMID 29931354); p.Arg375His (PMID 32508745) | Reduced sulfotransferase activity; "vaginal opening was delayed in Hs6st1+/- mice" | Moderate, one family |
| HGNC:13299 (LGR4) | Rare-variant enrichment in 6 probands from 67 families (PMID 32493844) | Impaired Wnt signalling in vitro (PMID 34617615); mutant mice had late puberty and fewer GnRH neurons | Moderate to strong |
| HGNC:14282 (IRF2BPL) | Ala221del and Asn770His in two families (PMID 30608578) | Reduced GnRH transcriptional activity; Asn770His mislocalised | Moderate |
| HGNC:24678 (FTO) | Two variants in 14 affected individuals (PMID 29161441) | *Fto*+/− mice had delayed puberty | Moderate |
| HGNC:6931 (MC3R) | Loss-of-function variants in 8/362 CDGP (2.2%), OR 4.17, P=.001 (PMID 37339320) | Carriers have later puberty; knockout mice mature late (PMID 34732894) | Best case-control evidence, but rare |
| HGNC:11521 (TAC3), HGNC:17616 (IL17RD) | Potentially pathogenic variants "in multiple DP subjects" (PMID 25636053) | Biallelic *TAC3* loss causes congenital HH (PMID 19079066); no functional studies for *IL17RD* as of PMID 34617615 | Limited to moderate |
| HGNC:4267 (GHSR) | Five heterozygous variants, absent from 694 control alleles (PMID 21646290) | Details not retrieved | Limited |
| CCDC141 | Five rare variants in 6 of 100 families (PMID 34930920) | Knockdown impaired GnRH neuron migration† | Limited to moderate |
| DLG2 | "a rare missense variant (F900V)" (PMID 32341572) | Reduced GnRH expression in vitro† | Limited, one extended family |

Heterozygous variants in HGNC:4421 (GNRHR), *TAC3* and HGNC:11528 (TACR3) can also give mild self-limited phenotypes. Biallelic variants in these genes cause congenital hypogonadotropic hypogonadism (CHH) (PMID 34617615).

**Reported GHSR variants:** c.-6G>C, p.Ser84Ile, p.Ala169Thr, p.Val182Ala and p.Ala358Thr (PMID 21646290).

**Weaker or negative associations**
- *DNAH6* low-frequency variants in 10 probands (PMID 26030606).
- An *ESR1* intronic genotype in only 7 patients (PMID 24904855).
- *IGSF1*: "insufficient evidence" of association (PMID 25354429).

### Overlap with CHH: the literature conflicts
- **For a shared basis:** in pedigrees, a potentially pathogenic variant was found in 53% of relatives with delayed puberty vs 12% of unaffected relatives. The authors conclude "self-limited DP shares an underlying pathophysiology with IHH" (PMID 25636053).
- **Against:** CHH-gene mutations were found in 51% of CHH vs 7% of CDGP probands and 18% of controls. Oligogenicity was 15% vs 1.4%. "Our data suggest that CDGP and CHH have distinct genetic profiles" (PMID 29419413).
- **Reading:** overlap exists in some families, but most CDGP is not mild CHH. The 18% rate in controls shows why isolated rare variants need caution.

### Other molecular features
- **Origin and class:** the reported variants are inherited germline changes, mostly heterozygous missense, with loss of function or reduced dosage as the usual proposed effect.
- **ACMG classifications and gnomAD frequencies:** not retrieved. Papers mostly use "potentially pathogenic" or "predicted deleterious", which are not ACMG classes.
- **Modifier genes:** none validated.
- **Epigenetics:** no CDGP-specific methylation, microRNA, proteomic or metabolomic study was found in a title-restricted search. In mice, "a multilayered microRNA-operated switch with built-in feedback governs increased GnRH expression" (PMID 27135215).
- **Chromosomal abnormalities:** not a cause. Turner and Klinefelter syndromes are differential diagnoses.

---

## 5. Environmental Information

All evidence here concerns pubertal timing in general cohorts. **None shows that an exposure causes CDGP.**

| Exposure | Finding | Source |
|---|---|---|
| Serum dioxins, 499 Russian boys | Highest vs lowest quartile: HR 0.68 (95% CI 0.49–0.95) for onset by testicular volume | PMID 21527364 |
| Dioxins, longer follow-up | Onset 11.6 months later (95% CI 3.8–19.4) | PMID 27187981 |
| Non-dioxin-like PCBs | May *advance* male puberty | PMID 27187981 |
| Anti-androgenic phthalates, 304 boys | "later pubertal onset by six months to over a year" | PMID 35390299 |
| Monobenzyl phthalate | Slower progression, aOR 1.47 (1.06–2.04); no other phthalate was associated | PMID 37348639 |

The dioxin cohort came from a heavily contaminated town, which limits generalisation†.

- **Lifestyle:** undernutrition, eating disorders and excess physical activity delay puberty (Merck Manual), but these define *functional* HH, a separate diagnosis.
- **Infectious agents:** not applicable.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Inherited variation**, usually polygenic or unknown and occasionally a rare variant, **alters** one of several control points of the GnRH system. *Demonstrated in some families; inferred in most patients.*
2. This **leads to** one or more upstream defects:
   - **2a. Fetal development branch.** *IGSF10*, *LGR4* or *CCDC141* disruption **impairs** GnRH neuron development or migration from the nasal placode, **resulting in** a smaller or mistimed GnRH network. *Shown in cell, zebrafish or mouse models; inferred in patients.*
   - **2b. Transcription and signalling branch.** *IRF2BPL* variants **reduce** GnRH transcription, and *HS6ST1* deficiency **reduces** heparan sulfate 6-O-sulfation. GnRH neuron number was normal in *Hs6st1*+/− mice (PMID 32508745), so the *HS6ST1* effect is probably functional.
   - **2c. Energy-sensing branch.** *MC3R* or *FTO* variants, or a lean, low-leptin state, **weaken** the signal that energy stores suffice for puberty. *MC3R and FTO are supported by human and mouse data; the leptin link in CDGP is associative.*
3. These defects **delay** the release of GnRH neurons from childhood central inhibition and the rise in pulse-generator activity. *Inferred in humans.*
4. Late GnRH pulsatility **results in** prolonged low LH and FSH secretion.
5. Low gonadotropins **lead to** delayed gonadal activation and low testosterone or estradiol.
6. Low sex steroids **cause** two parallel effects:
   - **6a.** Absent or late secondary sexual characteristics.
   - **6b.** A weaker pubertal rise in growth hormone and IGF-1, which **results in** slow growth, delayed bone age and relative short stature.
7. Visible immaturity and short stature **can lead to** psychosocial distress in some adolescents.
8. The axis eventually **activates spontaneously**, which **leads to** late but complete puberty and catch-up growth. What finally triggers activation is unknown.

### Supporting detail

**GnRH neuron development.** GnRH neurons "originate in the nasal placode" and migrate during fetal life (PMID 34617615). *IGSF10* mRNA was strongly expressed in embryonic nasal mesenchyme during this migration†. The authors state: "Our evidence strongly suggests that mutations in IGSF10 cause DP in humans" (PMID 27137492).

**Pulse generator.** At puberty, "central inhibition ... decreases and there is a marked upregulation in the GnRH pulse generator activity" (PMID 34617615). Kisspeptin input to GnRH neurons is well established in rodents, "although this has not been verified in humans" (same review).

**Functional heterogeneity.** In 15 children with delayed or stalled puberty, some had LH responses to kisspeptin, while "Seven subjects had no response to kisspeptin, and one subject exhibited an intermediate response" (PMID 29669934). Similar presentations can therefore reflect different states of the GnRH system.

**Energy sensing.** "Here we present evidence that MC3R regulates the timing of sexual maturation" (PMID 34732894). Leptin acts indirectly, because "GnRH neurons do not express LepR" (PMID 31293522).

**Growth hormone axis.** In six boys, "T treatment was associated with a 92.6% increase in mean nocturnal GH secretion area under the curve" (PMID 15240610). This supports low sex steroids as the reason for the blunted growth axis.

**Not implicated in retrieved sources:** immune mechanisms, tissue damage, protein aggregation or enzyme deficiency beyond *HS6ST1*. No single-cell, spatial or multi-omics study of CDGP was found.

### Ontology suggestions
- **GO biological process:** GO:0021828 (gonadotrophin-releasing hormone neuronal migration to the hypothalamus); GO:0001764 (neuron migration); GO:0032274 (gonadotropin secretion); GO:0030252 (growth hormone secretion); GO:0044321 (response to leptin); GO:0001503 (ossification)
- **Cell types:** CL:0011111 (hypothalamic gonadotropin-releasing hormone neuron); CL:0000437 (gonadtroph) [sic, ontology spelling]; CL:0000178 (Leydig cell); CL:0000216 (Sertoli cell); CL:0000138 (chondrocyte)

---

## 7. Anatomical Structures Affected

| Level | Structure | Role |
|---|---|---|
| Primary | UBERON:0001898 (hypothalamus) | Site of delayed GnRH activation |
| Primary | UBERON:0001932 (arcuate nucleus of hypothalamus) | Kisspeptin and energy-sensing inputs |
| Developmental origin | UBERON:0003050 (olfactory placode) | Source region of migrating GnRH neurons |
| Secondary | UBERON:0000007 (pituitary gland) | Low LH and FSH output |
| Secondary | UBERON:0000473 (testis), UBERON:0000992 (ovary) | Structurally normal but unstimulated |
| Secondary | UBERON:0002516 (epiphyseal plate) | Delayed maturation |

- **Body systems:** endocrine, reproductive, skeletal.
- **Subcellular:** GO:0005576 (extracellular region) is relevant to secreted IGSF10. The compartment retaining mutant IGSF10 was not confirmed.
- **Lateralization:** not applicable; the process is systemic.

---

## 8. Temporal Development

- **Onset:** insidious. Growth deceleration may start in the first two years (PMID 27513963). The pubertal criterion is met at 13 years in girls and 14 in boys.
- **Stages (descriptive, not a formal staging system):** early height-percentile decline; prolonged childhood growth; absent puberty at the age threshold; spontaneous late onset; late growth spurt and completion.
- **Timing of resolution:** in 46 untreated boys, median spontaneous onset was 15 years (PMID 40784365). Completion is expected by 18 years (PMID 37701896).
- **Predictors of timing:** pubertal timing correlated with bone age (p=0.01), childhood height (p=0.004) and midparental target height (p<0.001). It did not correlate with parental pubertal delay or with testosterone treatment in boys (PMID 36007499).
- **Course:** self-limited with spontaneous remission.
- **Critical windows:** fetal GnRH neuron migration is a plausible vulnerability window (inferred). Adolescence is the practical treatment window.

---

## 9. Inheritance and Population

**Prevalence.** Delayed puberty affects about 2% of adolescents (PMID 32508745, 31293522). This is largely a consequence of the statistical definition (2–2.5 SD). No direct population prevalence or incidence for CDGP was found.

**Share of delayed puberty due to CDGP**

| Source | Boys | Girls |
|---|---|---|
| US series, n=232 (PMID 11932291) | 63% | 30% |
| Review range (PMID 34617615) | 63–82% | 30–56% |
| Review (PMID 32508745) | 73% | 43% |
| Review (PMID 31293522) | more than 80% | about one-third |

**Sex ratio.** Clinic cohorts are male-predominant, for example 95 male vs 29 female probands (PMID 18160460). Within families, one review describes "near equal ratios of males and females affected with the trait" and attributes the clinic excess mainly to referral bias (PMID 31293522). The Finnish pedigree study instead found more affected male than female relatives (53% vs 39%, P=0.01; PMID 18160460). The question is unresolved.

**Inheritance**
- "CDGP clusters in families"; 17 of 23 extended unilineal pedigrees (74%) fitted autosomal dominant inheritance (PMID 18160460).
- Autosomal recessive, bilineal, X-linked and sporadic patterns also occur (PMID 31293522).
- Penetrance may be complete or incomplete, and expressivity is variable.
- **Curation suggestion:** record as multifactorial/heterogeneous, with frequent autosomal dominant-like segregation.

**Not found:** anticipation, germline mosaicism, founder effects, a role for consanguinity, carrier frequency, or reliable ethnic and geographic differences. Major pedigree cohorts are Finnish, so generalisability is uncertain.

---

## 10. Diagnostics

CDGP is a diagnosis of exclusion. The main difficulty is separating it from CHH.

### Initial assessment
- Growth chart, pubertal staging, testicular volume, family history, and red flags including sense of smell.
- Morning LH, FSH and testosterone or estradiol, using pediatric assays. "FSH levels > 20 mIU/mL (> 20 units/L) suggest probable gonadal dysfunction" (Merck Manual).
- Bone age radiograph of the left hand.
- Karyotype if gonadotropins are raised; pituitary MRI if HH is suspected (Merck Manual).

### Tests separating CDGP from CHH

| Test | Cut-off | Performance | Source |
|---|---|---|---|
| Testicular volume, prepubertal boys | 1.1 mL | Sensitivity 100%, specificity 91% | PMID 27927844 |
| GnRH-stimulated peak LH | 4.3 IU/L | 100%, 75% | PMID 27927844 |
| Basal inhibin B | 61 ng/L | 90%, 83% | PMID 27927844 |
| Basal inhibin B, genital stage 1 | ≤35 pg/mL | 100%, 100% (82 boys) | PMID 20826577 |
| Inhibin B, meta-analysis of 7 studies, 349 boys | Varied (56–113 pg/mL†) | 92%, 92%; AUC 0.96 | PMID 33464540 |
| FSH × inhibin B | <92 | Sensitivity >93% for CHH | PMID 39930628 |
| INSL3 vs inhibin B in boys | – | auROC 86.7% vs 98.5% | PMID 36523592 |
| Kisspeptin-stimulated LH rise | ≥0.8 mIU/mL | Predicted progression in 8/8; ≤0.4 predicted none in 8/8 | PMID 32232399 |

**Caution.** Performance was weaker in a UK cohort of 78. Mean first LH and inhibin B were lower in HH but "not discriminatory", and bone age delay, AMH, FSH and testosterone did not differ (PMID 37701896). Family history of delay was common in both groups (73.1% SLDP, 43.3% HH), so it does not exclude HH. No single test is definitive, and follow-up remains essential.

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| MONDO:0018555 (hypogonadotropic hypogonadism) | Micropenis, cryptorchidism, very small testes, low inhibin B, no progression by 18 |
| MONDO:0018800 (Kallmann syndrome) | As above plus anosmia |
| Functional HH (e.g. MONDO:0005130 celiac disease, MONDO:0005351 anorexia nervosa) | Underlying illness, undernutrition or excess exercise; growth velocity below 3 cm/yr was more common (19% vs 4%; PMID 27927844) |
| MONDO:0019499 (Turner syndrome) | High FSH, abnormal karyotype |
| MONDO:0006823 (Klinefelter syndrome) | High FSH, abnormal karyotype |
| Growth hormone deficiency | Slower growth velocity (3.5 vs 5.2 cm/yr; PMID 33113160) |

In the US series, 19% had functional HH, 12% permanent HH and 13% hypergonadotropic hypogonadism (PMID 11932291). A history of cryptorchidism in boys raised the odds of permanent hypogonadism (OR 17.2, 95% CI 3.4–85.4; PMID 27927844).

### Genetic testing
- **Not routine for typical CDGP.** One review reserves testing for extreme delay, familial inheritance or red-flag features† (PMID 31293522).
- **Best use is identifying CHH.** In 46 patients, "Panel testing was able to confirm a diagnosis of IHH in patients with pubertal delay", and three previously labelled SLDP were reclassified (PMID 34403359).
- **Method:** exome or targeted next-generation sequencing (PMID 32508745).
- **Karyotype:** for raised gonadotropins.
- **Not indicated on current evidence:** mitochondrial or repeat-expansion testing, liquid biopsy, or diagnostic omics.

**Screening.** No newborn, carrier or population screening is established.

---

## 11. Outcome and Prognosis

**Survival.** No evidence of increased mortality was found, and no survival statistics exist. Normal life expectancy is a reasonable inference from the self-limited course.

**Adult height: usually near target, but results vary**
- "Almost all patients (n=60, 97%) achieved adult height within the target range" (62 boys; PMID 40094311).
- In 43 untreated boys, final height SDS was −1.6, vs a predicted −1.3 (PMID 2248500).
- In 46 untreated boys, 17% remained short at final assessment (PMID 40784365).
- The Bayley-Pinneau method overestimated adult height by a median 4.1 cm (PMID 31048583). Families should be counselled accordingly.

**Bone.** Findings are mixed. Low BMD was common in one cohort during adolescence, although "bone turnover is normal" (PMID 15687323). Areal density can be underestimated in small or immature skeletons, and I found no reliable fracture data.

**Long-term health**
- A review reports height and BMD "compromised in some studies", possible psychosocial and educational effects, and higher metabolic and cardiovascular risk. It also reports lower risk of breast and endometrial cancer in women and testicular cancer in men (PMID 28562264).
- The same authors caution that "Most studies on adult outcomes of self-limited delayed puberty have been in small series."
- In UK Biobank, earlier or later puberty was linked to "higher risks for 48 adverse outcomes" (PMID 26084728). This is recalled timing in the general population, not diagnosed CDGP.

**Fertility.** Normal reproductive function is generally expected, but one review says long-term reproductive outcomes remain to be determined†.

**Prognostic factors.** Favourable: larger testicular volume, higher inhibin B, LH response to stimulation, no red flags. Unfavourable: cryptorchidism, micropenis or anosmia, which point to permanent HH.

---

## 12. Treatment

### Strategy
1. Exclude other causes and assess distress.
2. **Reassurance and observation** is appropriate for most.
3. **Offer a short course of low-dose sex steroid** if delay or distress is significant.
4. **Stop and reassess** for endogenous puberty.
5. **Repeat once or investigate for CHH** if puberty does not progress. Failure of LH and testosterone to rise after one or two courses suggests a permanent form (Merck Manual).

"Evidence-based guidelines on optimal timing and regimen in puberty induction in males are lacking" (PMID 35530907).

### Boys: testosterone
CHEBI:17347 (testosterone); CHEBI:9464 (testosterone enanthate); NCIT:C2299 (Testosterone)

- **Regimens**
  - 4- to 6-month course of monthly low-dose injection (Merck Manual).
  - About 1 mg/kg every 4 weeks for 6 months (trial NCT01797718).
  - 50 mg cypionate × 6 (PMID 41150624).
  - 50 mg IM or 10 mg daily of 2% gel (PMID 28695484).
- **Efficacy**
  - Short-term height velocity rose by 2.40 cm/yr (95% CI 1.49–3.32), but only two controlled studies with 46 boys were pooled (PMID 42316341).
  - Enanthate and undecanoate both induced progression, with mean growth of 9.3 cm over 12 months (PMID 42044871).
  - One 2026 meta-analysis of retrospective studies reported a final height gain of 1.78 cm (0.47–3.08; PMID 41933328). The design makes this low-certainty.
- **Safety:** short-term enanthate or oral undecanoate "is safe and effective", but long-term safety has not been established (PMID 33294762). Three authors of that review were affiliated with a testosterone product manufacturer.

### Boys: letrozole (investigational or off-label)
CHEBI:6413 (letrozole); NCIT:C1527 (Letrozole)

- **Pivotal trial:** 30 boys received letrozole 2.5 mg daily or testosterone for 6 months. Testicular volume rose 7.2 vs 2.2 mL (difference 0.9 mL/month, 95% CI 0.6–1.2). "Letrozole might be a feasible alternative treatment to low-dose testosterone" (PMID 30612946).
- **Mechanism:** aromatase inhibition lowers estrogen feedback, raising LH, FSH and endogenous testosterone. Exogenous testosterone does the opposite, as it "transiently suppresses INSL3 via gonadotropin inhibition" (PMID 42299320).
- **Height:** predicted adult height was 4.63 cm greater than with placebo. The difference from testosterone was not significant (2.21 cm, −1.71 to 6.16; PMID 34477355). Predicted height is a surrogate.
- **Near-final height:** 175.8 vs 169.1 cm with testosterone plus letrozole vs testosterone plus placebo, in only 17 boys (PMID 16649968).
- **Psychosocial safety:** no adverse effects on assessed temperament in 30 boys (PMID 41054004).

### Girls: estrogen
CHEBI:16469 (17beta-estradiol); NCIT:C2295 (Estradiol)

- Low-dose oral or transdermal estrogen is used, with transdermal generally preferred. Merck describes escalation over 18–24 months, with progestin added; that schedule suits permanent hypogonadism better than transient CDGP.
- **Doses borrowed from other indications†:** oral 5 µg/kg/day or transdermal 6.25–12.5 µg/24 h, stepped up every 6 months, from non-CDGP guideline tables ([PMC9553112](https://pmc.ncbi.nlm.nih.gov/articles/PMC9553112/table/t0003), [Endocrine Society](https://eguideline.guidelinecentral.com/i/927900/10)). These are not validated CDGP regimens.
- **Evidence gap:** no randomized trial in girls with CDGP was found.

### Other options
- **Oxandrolone** (CHEBI:7820, oxandrolone): increases growth rate (PMID 2346341) but was inferior to letrozole for predicted height (PMID 20628237).
- **Growth hormone, anabolic steroids and aromatase inhibitors:** a 2012 *NEJM* review did not recommend routine use† (PMID 22296078). It predates the 2019 letrozole trial.
- **Supportive care:** psychological support, adequate nutrition and treatment of coexisting illness.
- **Gene, cell, RNA and immune therapies, surgery and pharmacogenomics:** not applicable or no evidence found.

NCIT:C15599 (Hormone Replacement Therapy) can annotate sex-steroid treatment, although CDGP therapy is temporary rather than replacement.

### Trials (ClinicalTrials.gov)

| ID | Topic | Status when retrieved |
|---|---|---|
| NCT01797718 | Letrozole vs testosterone in CDGP | Completed |
| NCT05417035 | Nebido and Testoviron Depot in boys | Completed |
| NCT01438034 | Kisspeptin in evaluation of delayed puberty | Completed |
| NCT07859787 | INSL3 as a biomarker of pubertal activation | Recruiting |
| NCT06691815 | Triptorelin for early diagnosis of HH | Unknown |

---

## 13. Prevention

- **Primary prevention:** none known; the trait is largely inherited. Reducing endocrine-disruptor exposure is reasonable public health practice but unproven for CDGP.
- **Secondary prevention:** growth monitoring, pubertal assessment at 13 (girls) and 14 (boys), and earlier review if red flags are present.
- **Tertiary prevention:** psychosocial support, timely treatment of distress, attention to nutrition and bone health, and follow-up until puberty is complete so that CHH is not missed.
- **Counselling:** NCIT:C15240 (Genetic Counseling) is mainly useful when CHH is suspected. Families can be told that relatives are often affected and that the outlook is generally good.
- **Immunization, prophylaxis, carrier or prenatal testing:** not applicable.

---

## 14. Other Species and Natural Disease

No exact animal equivalent of CDGP was found. Delayed puberty does occur naturally in pigs.

- **Gilts (young female pigs):** "A critical lack of gonadotropin support and reduced ovarian responsiveness underlie DP in gilts", with reduced hypothalamic *KISS1* and *TAC3* (PMID 37870496). A genome-wide study of 91 cases and 127 controls found its strongest signal near *NHLH2* (PMID 23980905).
- **Relevance:** this parallels reduced kisspeptin–neurokinin B drive in humans, but reduced ovarian responsiveness differs from CDGP, and the problem is not known to be self-limited.
- **Conservation:** hypothalamic EAP1 rises at puberty "in both the nonhuman primate and rodent hypothalamus" (PMID 17627301).
- **Zoonotic potential:** none. OMIA and breed identifiers were not retrieved.

---

## 15. Model Organisms

| Model | Species | Phenotype | Source |
|---|---|---|---|
| *Hs6st1*+/− | NCBITaxon:10090 (Mus musculus) | Delayed vaginal opening, normal postnatal growth; normal later fertility | PMID 29931354, 34617615 |
| *Lgr4*-deficient | NCBITaxon:10090 (Mus musculus) | "significantly delayed onset of puberty and fewer GnRH neurons" | PMID 32493844 |
| *Fto*+/− | NCBITaxon:10090 (Mus musculus) | Delayed puberty | PMID 29161441 |
| *Mc3r* knockout | NCBITaxon:10090 (Mus musculus) | Delayed sexual maturation | PMID 34732894 |
| *Igsf10* knockdown | NCBITaxon:7955 (Danio rerio) | Impaired GnRH neuron migration | PMID 34617615 |
| *EAP1* silencing | Rhesus monkey | "cessation of menstrual cyclicity" | PMID 22128022 |

**Best match to CDGP:** the *Hs6st1*+/− mouse, which combines heterozygosity, delay and normal later fertility. It does not reproduce the growth delay.

**Limitations**
- Rodents lack the long human childhood and distinct pubertal growth spurt.
- Vaginal opening is only a proxy for puberty.
- Monogenic models do not capture a mostly polygenic trait.
- No CDGP patient-derived stem-cell or organoid model was found.

---

## Key Conclusions and Evidence Gaps

**Well supported**
- CDGP is the commonest cause of delayed puberty in boys, clusters strongly in families, and usually resolves spontaneously.
- Inhibin B is the best-studied discriminating test, but no test fully replaces follow-up.
- Short-course testosterone speeds growth and pubertal progression in boys.

**Uncertain**
- How far CDGP and CHH share a genetic basis.
- Whether treatment changes adult height or long-term bone health.
- Long-term safety of letrozole.
- Whether environmental chemicals contribute to clinical CDGP.

**Major gaps:** treatment trials in girls, non-European genetic cohorts, CDGP-specific omics, ACMG-classified variants, and long-term outcome studies.

---

## References

Each PMID resolves at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

**Genetics and mechanism**
- 17627301 Heger 2007 *J Clin Invest* · 18160460 Wehkalampi 2008 *JCEM* · 19079066 Topaloglu 2009 *Nat Genet* · 21646290 Pugliese-Pires 2011 *Eur J Endocrinol* · 22128022 Dissen 2012 *Endocrinology*
- 24904855 Kang 2013 *Ann Pediatr Endocrinol Metab* · 25354429 Joustra 2015 *Eur J Pediatr* · 25636053 Zhu 2015 *JCEM* · 26030606 Cousminer 2015 *PLoS One* · 27135215 Messina 2016 *Nat Neurosci*
- 27137492 Howard 2016 *EMBO Mol Med* · 29161441 Howard 2018 *JCEM* · 29419413 Cassatella 2018 *Eur J Endocrinol* · 29931354 Howard 2018 *JCEM* · 30608578 Mancini 2019 *Hum Mol Genet*
- 32341572 Jee 2020 *Genet Med* · 32493844 Mancini 2020 *JCI Insight* · 34403359 Saengkaew 2021 *Eur J Endocrinol* · 34732894 Lam 2021 *Nature* · 34930920 Saengkaew 2021 *NPJ Genom Med* · 37339320 Duckett 2023 *JCEM*

**Reviews**
- 22296078 Palmert 2012 *NEJM* · 23087852 Soliman 2012 *Indian J Endocrinol Metab* · 28562264 Zhu 2017 *Pediatrics* · 31293522 Howard 2019 *Front Endocrinol* · 32508745 Festa 2020 *Front Endocrinol*
- 33294762 Vogiatzi 2021 *J Endocr Soc* · 34617615 Saengkaew 2021 *Clin Endocrinol* · 35530907 Alenazi 2022 *Cureus*

**Clinical features, diagnostics and outcomes**
- 2248500 Crowne 1990 *Arch Dis Child* · 11932291 Sedlmeyer 2002 *JCEM* · 15240610 Racine 2004 *JCEM* · 15687323 Krupa 2005 *JCEM* · 20826577 Coutant 2010 *JCEM* · 21176234 El-Eshmawy 2010 *Reprod Biol Endocrinol*
- 26084728 Day 2015 *Sci Rep* · 27513963 Rothermel 2016 *Horm Res Paediatr* · 27927844 Varimo 2017 *Hum Reprod* · 29669934 Chan 2018 *JCI Insight* · 31048583 Reinehr 2019 *Horm Res Paediatr*
- 32232399 Chan 2020 *JCEM* · 33113160 Binder 2021 *Clin Endocrinol* · 33464540 Gao 2021 *Endocrine* · 36007499 Zhu 2023 *Horm Res Paediatr* · 36518253 Kariola 2022 *Front Endocrinol*
- 36523592 Abbara 2022 *Front Endocrinol* · 37701896 Aung 2023 *Front Endocrinol* · 39930628 Castro 2025 *JCEM* (an erratum exists: 41504777) · 40094311 Akın Kağızmanlı 2025 *J Clin Res Pediatr Endocrinol* · 40784365 Luciano 2025 *J Pediatr (Rio J)*

**Treatment**
- 2346341 Buyukgebiz 1990 *Arch Dis Child* · 16649968 Hero 2006 *Clin Endocrinol* · 20628237 Salehpour 2010 *Horm Res Paediatr* · 28695484 Chioma 2018 *J Endocrinol Invest* · 30612946 Varimo 2019 *Lancet Child Adolesc Health*
- 34477355 Dutta 2022 *J Clin Res Pediatr Endocrinol* · 41054004 Kariola 2026 *Clin Endocrinol* · 41150624 Lhamu 2025 *R I Med J* · 41933328 Wang 2026 *BMC Endocr Disord* · 42044871 Österbrand 2026 *J Pediatr Endocrinol Metab*
- 42299320 Raivio 2026 *J Endocr Soc* · 42316341 Soliman 2026 *Clin Exp Pediatr*

**Environment and animal studies**
- 21527364 Korrick 2011, 23060366 Humblet 2013 and 27187981 Burns 2016, all *Environ Health Perspect* · 35390299 Burns 2022 and 37348639 Burns 2023, both *Environ Res*
- 23980905 Nonneman 2014 *Anim Genet* · 37870496 Wijesena 2024 *Biol Reprod*

**Web resources**
- [Merck Manual: Delayed Puberty](https://www.merckmanuals.com/professional/pediatrics/endocrine-disorders-in-children/delayed-puberty) (updated Aug 2026)
- [ClinicalTrials.gov NCT01797718](https://clinicaltrials.gov/study/NCT01797718)
- [EBI Ontology Lookup Service](https://www.ebi.ac.uk/ols4/)
- [HGNC](https://www.genenames.org/)
- Search-summary (†) sources for gene function: [IGSF10, PMC4888853](https://pmc.ncbi.nlm.nih.gov/articles/PMC4888853); [CCDC141, PMC8688425](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8688425/); [DLG2, PMC7510947](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510947)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 203 |
| Resolved | 190 |
| Unresolved (possible confabulation) | 13 |
| Unverifiable | 0 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 190 |
| On topic | 98 |
| Off topic | 10 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3390/biomedicines13030607` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fendo.2022.867001` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/humrep/dew294` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s40618-022-01858-8` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1172/jci.insight.99109` (1 mention) - Identifier did not resolve to a record
- `DOI:10.4274/jcrpe.galenos.2021.2021.0169` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/s2352-4642(18)30377-8` (1 mention) - Identifier did not resolve to a record
- `DOI:10.22038/ijbms.2022.60962.13499` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1152/ajpregu.2001.281.5.r1483` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s12902-026-02253-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1530/ec-18-0043` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1159/000499712` (1 mention) - Identifier did not resolve to a record
- `PMC:PMC6555080` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31293522` *(abstract only)*: "higher BMI is associated with earlier puberty"
  - closest text in source: "Deleterious variants in FTO have been found in families with delayed puberty with extremely low BMI and maturational delay in growth in early childhood"
- `PMID:31293522` *(abstract only)*: "constitutional features involving short stature or slow growth in early childhood are not seen in all patients"
  - closest text in source: "Some patients with self-limited delayed puberty have distinct constitutional features of growth and puberty"
- `PMID:34617615` *(abstract only)*: "central inhibition ... decreases and there is a marked upregulation in the GnRH pulse generator activity"
  - Text part not found as substring: 'central inhibition' (note: only abstract available for PMID:34617615, full text may contain this excerpt)
- `PMID:31293522` *(abstract only)*: "GnRH neurons do not express LepR"
  - closest text in source: "IGSF10 disruption represents a fetal origin of delayed puberty, with dysregulation of GnRH neuronal migration during embryonic development presenting for the first time in adolescence as late puberty"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40149584` (1 mention) - LGR4 (GPR48): The Emerging Inter-Bridge in Osteoimmunology.
  - shared terms: none
- `PMID:36791020` (1 mention) - LGR4: A New Receptor Member in Endocrine and Metabolic Diseases.
  - shared terms: none
- `PMID:35140734` (1 mention) - Emerging Roles for LGR4 in Organ Development, Energy Metabolism and Carcinogenesis.
  - shared terms: none
- `PMID:33946652` (1 mention) - The Role of LGR4 (GPR48) in Normal and Cancer Processes.
  - shared terms: none
- `PMID:39718394` (1 mention) - Medial hypothalamic MC3R signalling regulates energy rheostasis in adult mice.
  - shared terms: none
- `DOI:10.1210/endrev/bnad003` (1 mention) - LGR4: A New Receptor Member in Endocrine and Metabolic Diseases
  - shared terms: abstract
- `DOI:10.3389/fgene.2021.728827` (1 mention) - Emerging Roles for LGR4 in Organ Development, Energy Metabolism and Carcinogenesis
  - shared terms: none
- `DOI:10.3390/ijms22094690` (1 mention) - The Role of LGR4 (GPR48) in Normal and Cancer Processes
  - shared terms: none
- `PMC:PMC13221471` (1 mention) - Dual activation of MC3R and MC4R drives weight loss and reduces food intake in male primates with obesity.
  - shared terms: none
- `PMC:PMC9553112` (3 mentions) - Standards of Care for the Health of Transgender and Gender Diverse People, Version 8.
  - shared terms: none

Weighed against this report's own most characteristic terms: `puberty`, `cdgp`, `delayed`, `boys`, `quote`, `growth`, `found`, `delay`, `year`, `endocrinol`, `variant`, `testosterone`, `abstract`, `patient`, `girl`, `familie`, `read`, `clin`, `height`, `pubertal`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 49 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:27137492` (1 mention)
- `EXT_ID:38677869` (1 mention), reported as "1 hit"
- `EXT_ID:27927844` (1 mention)
- `EXT_ID:28562264` (1 mention)
- `OMIM:619613` (2 mentions)

55 of 71 terms resolved to a current term; the rest could not be looked up either way.