---
provider: claude_code
cached: false
start_time: '2026-12-23T19:48:53.346373'
end_time: '2026-12-23T20:01:33.835377'
duration_seconds: 760.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: AARS2-Related Disorder
  mondo_id: MONDO:1060240
  category: Mendelian
  causal_genes: AARS2
  omim_id: not recorded
  synonyms: AARS2-RD; AARS2-related disorders; alanyl-tRNA synthetase 2-related disorder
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
  web_search_requests: 4
  num_turns: 30
  total_cost_usd: 2.713954
  session_id: d94be3c5-aa39-4d9e-aa09-a3fa971aa44c
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 332
  retrieval_calls: 327
  assistant_text_blocks: 7
citation_count: 61
reference_validation:
  total_references: 97
  verified: 91
  not_found: 6
  unverifiable: 0
  confabulation_rate: 0.062
  quotes_checked: 15
  quotes_valid: 14
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25705216
  quotes_not_checkable: 4
  relevance_assessed: 91
  on_topic: 51
  unresolved_references:
  - DOI:10.1093/nar/gkx1231
  - DOI:10.1016/j.ymgmr.2021.100782
  - DOI:10.1002/mdc3.12991
  - DOI:10.1007/s10048-026-00934-y
  - DOI:10.1093/hmg/ddy294
  - DOI:10.3390/genes17080872
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 113
  verified: 108
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 74
  not_configured: 4
  not_configured_terms:
  - EXT_ID:41075682
  - EXT_ID:27749956
  - EXT_ID:24808023
  - MGI:2681839
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** AARS2-Related Disorder
- **MONDO ID:** MONDO:1060240 (if available)
- **Causal gene(s):** AARS2
- **OMIM:** not recorded
- **Synonyms:** AARS2-RD; AARS2-related disorders; alanyl-tRNA synthetase 2-related disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **AARS2-Related Disorder** covering all of the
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

PubMed and piped curl were both refused, so I'm trying the other retrieval routes.

NCBI and OMIM pages block automated reads. Europe PMC has a public API intended for programmatic access, so I'll use that for abstracts and open full texts.

The full-text failures came from a wrong URL pattern I supplied. I'll redo those correctly and read the saved review PDF directly.

## Wade et al. 2026, J Neurol: AARS2-related leukoencephalopathy

**Sources read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13309504/fullTextXML (HTTP 200). The page was cut at about 80k of 122k characters, and the tail was returned as a model summary. Abstract, Methods, Table 1 and Table 2 (per-patient data), the cohort and literature Results, and most of the Discussion and limitations were read verbatim. The conclusion, the case vignettes and the funding and data-availability statements come from the summary. I did not use the fallback abstract or Springer URLs because the primary fetch succeeded. The supplementary file was not accessed.

**Caveat on counts:** The paper reports combined (n=71) percentages without stating denominators. The cohort (n=15) counts below are my own tallies from the flattened Table 1, so a misaligned column is possible.

### Sex ratio
- Cohort: 10 F, 5 M (Table 1).
- Literature (n=56): 29 F (51.8%), so 27 M by subtraction.
- Combined: "near-equal sex distribution overall" (Discussion). No combined counts are given.

### Onset
- Combined (n=71): mean 27.3 years, range 0–57 (abstract).
- Literature (n=56): mean 27.0, range 0–57, SD 13.5.
- Cohort (n=15): mean 28.5, range 0–46, SD 18.6. My mean from Table 1 ages (427/15) agrees.
- Childhood onset: 16/71 (22.5%); 12/71 (16.9%) before age 12.
- Cohort paediatric onset: 4 individuals with global developmental impairment.

### Clinical features
Combined (n=71, percentages as stated; denominators not given):
- Psychiatric (personality change, depression, psychosis): 70%. "Psychiatric and cognitive symptoms predominated early, affecting 70% and 86% of patients."
- Cognitive: 86%, "ultimately becoming nearly ubiquitous."
- Pyramidal: 82%.
- Gait disturbance: 80%.
- Extrapyramidal (tremor, dystonia, parkinsonism, chorea, myoclonus): 45%.
- Urinary incontinence: "over one-third" of patients, often early.
- Seizures: 10%.
- Ovarian failure: 82% of females ("Premature ovarian failure was reported in 82% of females").

Cohort (n=15, my tally from Table 1):
- Cognitive 15/15; psychiatric 13/15; pyramidal 13/15; gait 14/15; sphincter 14/15; extrapyramidal 10/15; seizures 4/15 (patients 7, 9, 12, 13); ovarian failure 7 of 8 females with data.

### Ovarian failure ages
- Not reported. Table 1 records ovarian failure as present or absent only.
- Summary vignettes: Case 2 had primary ovarian failure with "only one menstrual period in her life" and lifelong HRT. Case 10 had premature ovarian failure.

### MRI
- All 15 cases: "All patients in our cohort demonstrated confluent, asymmetric abnormal signal" in the frontoparietal white matter, sparing subcortical U-fibres.
- Frontal-predominant pattern: "Several" patients, number not given. Involves the anterior limb of the internal capsule, the anterior external capsule and the genu of the corpus callosum. One case also had caudate head signal.
- Restricted diffusion: 6 of 11 with DWI available (paper). My tally gave 6 positive and 6 negative of 12 with data, so one column may be misread.
- FLAIR rarefaction: 7 patients. My tally agrees.
- Corpus callosum atrophy: 14/15 in my tally (patient 10 was negative).
- Periventricular calcifications: none. "No patients harboured periventricular calcifications."
- Literature: "Patchy white matter rarefaction and multifocal areas of restricted diffusion are often but not universally present."

### Genetics
- Cohort: 19 unique variants in 15 patients, 7 novel. Compound heterozygous in 13/15, homozygous in 2 (patients 3 and 15). Two sibling pairs (5/6 and 9/10).
- Literature (n=56): 60 unique variants. 49/56 (87.5%) compound heterozygous, 7/56 (12.5%) homozygous.
- Combined: 72 unique variants, 7 novel. "Missense variants predominated."
- Most frequent variants, combined (patient level): p.Arg199Cys (c.595C>T) 28.2%; p.Met151Thr (c.452T>C) 18.3%; p.Pro60His (c.179C>A) 5.6%; p.Trp624* 4.2%. Allele level: 15.5% and 11.3% for the first two.
- Most frequent in cohort: p.Arg199Cys in 4 (patients 1, 2, 11, 15); p.Ser361Phe in 3 (patients 7, 8, 12).

### Genotype–phenotype
- Missense variants predominate, "consistent with a mechanism of partial loss of mt-AlaRS function." Truncating, frameshift and splice variants are less frequent and usually in trans with a missense allele.
- "Definitive genotype–phenotype correlations remain uncertain." p.Phe50Cys has so far been reported only in childhood-onset cases.
- Variants previously linked only to cardiomyopathy, now seen with leukodystrophy: p.Arg592Trp (patients 5 and 6), p.Ser361Phe (7, 8, 12), p.Arg322Cys (9 and 10), p.Val264Met and c.2487+1G>C (patient 14).
- Authors: the separation "is more porous than previously recognised."

### Progression, disability and survival
Cohort, time from symptom onset (Results):
- Wheelchair dependence: mean 2.6 years, median 2.5, range 0–4 (n=8). This excludes one outlier stable for "nearly 25 years." My subtraction from Table 1 suggests that is patient 9 (onset age 1, wheelchair age 27).
- Urinary incontinence: mean 1.25, median 1, range 0–4 (n=12).
- Loss of ADL independence: mean 1.2, median 0.5, range 0–4 (n=10).
- I reproduced all three from Table 1 ages minus onset, with patient 9 excluded.
- The Discussion gives different incontinence figures (mean 1.0, median 0, n=15) and does not explain the change.

Literature and combined:
- Wheelchair dependence (n=28): mean 2.1, median 1.5, range 0–8.
- Deaths (n=7): median age 28 (mean 29.4, range 7–46). Median 4 years after onset (mean 3.8, range 1–6.8).
- "Where follow-up data were available, disease progression was typically rapid." Some children were stable for years before deteriorating.

### Treatments
- HRT: Case 2 had "lifelong hormone replacement therapy" (summary vignette only).
- Amino acid supplementation: not mentioned in the text I read.
- No disease-modifying or symptomatic treatment data.

### Limitations (authors)
- Retrospective design; variable imaging and longitudinal data.
- Literature review constrained by "inconsistent reporting across publications." It searched PubMed only.
- Heterogeneous genetic testing platforms; functional validation of novel variants not universally feasible.
- Progression estimates from small numbers, "should therefore be interpreted cautiously."
- Prospective follow-up needed to define natural history.

### Other points
- Case 1 (summary): routine testing found one heterozygous variant. RNA studies and WGS then identified a ~4.1 kb intragenic deletion.
- Differentials discussed: CSF1R-related disease (autosomal dominant, no ovarian failure, punctate DWI foci) and vanishing white matter disease (usually childhood onset, spares the corpus callosum, no restricted diffusion).
- Data are available from the corresponding author on request (summary).

## Europe PMC extracts: seven AARS2 papers

**Read-out key:** [V] = verbatim page text. [S] = model-written summary of text I did not see verbatim, so treat those values as unverified. Each paper's full text was only partly returned verbatim (about 40k of 100k+ characters), so most details below come from the summaries and the verbatim sections are marked.

**Fetch status:**
- Götz 2011 (PMC3146718) and Dallabona 2014 (PMC4118500): full text returned HTTP 500. HTTP 500 is not on the retry list, so I did not retry. Sending these URLs again would fail the same way. I used the search-endpoint fallback.
- Götz abstract: returned verbatim.
- Dallabona abstract: returned only as a model summary, so I have no verbatim abstract text for it.
- The Zhang and Lu read-on chunks were fetched at offset 139913. For Lu, the final ~22k characters (after ~280k) were not read.

**Cross-paper correction:** The summaries said some ages were absent. The verbatim text gives them. Sommerville's Patient 1 was weaned at 6 weeks and died a week later. Patient 2 died at 7 months. Beutner's patient died on day of life 51.

---

### 1. Sommerville 2019, Hum Mol Genet 28(2):258–268 (PMC6321959; PMID 30285085)
- **Title [V]:** "Instability of the mitochondrial alanyl-tRNA synthetase underlies fatal infantile-onset cardiomyopathy."
- **Patients [V]:**
  - P1: male, term, birth weight 3.11 kg. Compound heterozygous c.1008dupT (p.Asp337*) and c.1738C>T (p.Arg580Trp).
  - P2: male dizygotic twin, born at 33 weeks, birth weight 1.595 kg. c.1738C>T (paternal) plus a maternally inherited 4.1 kb intragenic deletion of exons 5–7.
  - Neither patient carries p.Arg592Trp [V].
- **Ages [V]:** P1 was weaned off ventilation at 6 weeks and died 1 week later, about 7 weeks (derived). P2 died at 7 months.
- **Heart [V]:**
  - P1: no cardiomyopathy on early echo. Mild biventricular hypertrophy by 5 weeks, with electrical inactivity of 6–7 s, later up to 30 s.
  - P2: severe concentric LVH, dilation and systolic dysfunction. Post-mortem heart markedly enlarged with myocyte vacuolization.
- **Brain [V]:** P2 had a thin corpus callosum on MRI and a left MCA stroke at 6 months. Neurological exam was normal at first.
- **Lung [V]:** P2 presented with RSV bronchiolitis and respiratory failure. A sibling was said to have pulmonary hypoplasia. No lung histology for the probands.
- **Muscle [V]:** P1 COX-absent in about 50% of skeletal fibres. P2 global COX deficiency in skeletal and cardiac muscle.
- **Respiratory chain [V, qualitative]:** Markedly decreased CI and CIV with low CIII in skeletal muscle of both patients. P2 cardiac: severe CI and CIV deficiency with low CIII. Values are only in Fig. 1C.
- **mt-AlaRS protein [V abstract]:** "markedly decreased mt-AlaRS protein levels in patient fibroblasts, skeletal and cardiac muscle." [S] Cardiac level undetectable (n=2). Skeletal significant decrease (n=3). AARS2 mRNA about 50% lower in cardiac muscle, "data not shown."
- **Aminoacylation [V abstract]:** "minimal effect on activation, aminoacylation or misaminoacylation activities relative to wild-type mt-AlaRS." [V body] Charged Ala-tRNA present, no uncharged species, in patient and control fibroblasts. [S] No numeric values.
- **Population [V]:** gnomAD c.1738C>T (p.Arg580Trp): 9/246174 alleles, MAF 3.656×10⁻⁵. c.1008dupT: 3/245814. No p.Arg592Trp frequency is given.
- **Founder [V abstract]:** AARS2-related fatal infantile cardiomyopathy cases are "united by either a homozygous or compound heterozygous c.1774C>T (p.Arg592Trp) missense founder mutation."
- **Structure [V]:** "Arg580 is one of the solvent exposed residues on the surface of the β-barrel subdomain (530–621 aa) of the mt-AlaRS editing domain." Zinc-binding residues His632, His636, His753, Cys749 (Fig. 3 legend). [S] Arg592–Glu567 salt bridge.
- **Yeast / mouse:** Not covered.
- **Tissue specificity [V abstract]:** mitochondrial protein synthesis defects "confined to skeletal and cardiac muscle." [S] Authors hypothesise high early-life heart demand.
- **Limits [V]:** No cultured fibroblasts from P2. [S] mtDNA copy number result not reported; in-silico modelling only.
- **Quotes:** Abstract [V]: "had a minimal effect on activation, aminoacylation or misaminoacylation activities." Body [V]: "Arg580 is one of the solvent exposed residues on the surface of the β-barrel subdomain."

### 2. Euro 2015, Front Genet 6:21 (PMC4319469; PMID 25705216)
- **Title [V]:** "Structural modeling of tissue-specific mitochondrial alanyl-tRNA synthetase (AARS2) defects predicts differential effects on aminoacylation."
- **Patients [V Table 1]:**
  - Homozygous R592W: Finnish, 10 months, cardiomyopathy/muscle/CNS (Götz). German twins, 4–5 months. Swedish boy, 7 weeks. German, 2 months. British, 11 months.
  - Compound heterozygous: R592W+L155R (Finnish, 3 days; sibling died in utero). R592W+R329H (Australian, stillborn). R592W+A961V (British, 1.5 months). R592W+C218Lfs*6 (British, 3 months). R592W+Y539C (German, 1 month).
  - The text says eleven patients, six homozygous and five compound. The table lists five homozygous and five compound rows. This discrepancy is unresolved.
- **Clinical [V]:** Swedish boy: birth weight 3990 g, hypertrophic CM of both ventricles, lactic acidosis, heart weight 60 g at autopsy. Ragged red fibres and decreased CI–IV in isolated skeletal muscle mitochondria. German twin 1: LV-predominant hypertrophic CM, COX-negative fibres, reduced coenzyme Q, reduced CI–IV, died at 16 weeks.
- **Brain / lung:** [S] OXPHOS defects in brain, no quantitative data. Lung not covered.
- **Respiratory chain:** Qualitative only, as above. No numbers.
- **mt-AlaRS protein:** Not covered.
- **Aminoacylation [V abstract]:** "the cardiomyopathy mutations severely compromise aminoacylation." [S] Qualitative groups only.
- **Population [V Table 2]:** 1000 Genomes 1/5008 (0.0002). SISU 4/6646 (0.0006). EVS 3/13006 (0.0002). ExAC 35/126272 (0.0003). Highest MAF in Finland.
- **Founder [V]:** Section heading: R592W "carried by every patient with the cardiomyopathy phenotype." Swedish haplotype shows recombination 165 kb upstream (Fig. 1).
- **Structure [V Fig. 4 legend, Methods]:** aminoacylation domain 24–312; tRNA-recognition 313–477; linker 478–529; β-barrel 530–621; editing core 622–783; C-terminal 784–985. R480 and R482 stabilise tRNA. Template: *A. fulgidus* AlaRS PDB 3WQY.
- **Yeast [S]:** L155R reduced growth; F50C partial charging defect at high temperature. Not verified.
- **Mouse:** Not covered.
- **Tissue specificity [V intro]:** "the tissue-specificity of the phenotypes caused by mutations in the different mtARS genes has been unexpected." [S] Proposed mechanisms are hypotheses.
- **Limits [S]:** homology model only; R592W effect on editing "cannot be ruled out."
- **Quotes:** Intro [V]: "Our patients died within the first 10 months of life with severe cardiomyopathy." Abstract [V]: "the cardiomyopathy mutations severely compromise aminoacylation."

### 3. Götz 2011, Am J Hum Genet 88(5):635–642 (PMC3146718; PMID 21549344) — abstract only
- **Source:** Full text HTTP 500. Abstract via search endpoint [V].
- **Title [V]:** "Exome sequencing identifies mitochondrial alanyl-tRNA synthetase mutations in infantile mitochondrial cardiomyopathy."
- **Patient [V abstract]:** died at 10 months of hypertrophic mitochondrial cardiomyopathy with combined cardiac CI and CIV deficiency. Homozygous missense AARS2 variant.
- **Siblings [V abstract]:** two from another family, "both of whom died perinatally of hypertrophic cardiomyopathy," compound heterozygous with another missense variant.
- **Mechanism [V abstract]:** one mutation affected a tRNA-recognition site in the editing domain, causing incorrect aminoacylation. The other severely disturbed catalysis, preventing aminoacylation.
- **Variant identities:** Not in the abstract. Euro 2015 Table 1 attributes homozygous R592W (10 months) and R592W+L155R (3 days) to this paper.
- **Not covered by the abstract:** muscle, brain, lung details; population frequencies; mt-AlaRS protein levels; yeast; mouse.
- **Quotes:** [V] "mutations in AARS2 cause perinatal or infantile cardiomyopathy." [V] "near-total combined mitochondrial respiratory chain deficiency in the heart."

### 4. Dallabona 2014, Neurology 82(23):2063–2071 (PMC4118500; PMID 24808023; DOI 10.1212/WNL.0000000000000497) — metadata only
- **Source:** Full text HTTP 500. Search endpoint returned metadata [V] but the abstract only as a model summary, so no verbatim abstract text.
- **Title [V]:** "Novel (ovario) leukodystrophy related to AARS2 mutations."
- **[S] Summary (unverified):** two unrelated patients with compound heterozygous AARS2 variants, plus four more among 11 screened. Six patients had ataxia, spasticity and cognitive decline with leukoencephalopathy. All affected women had ovarian failure. No cardiomyopathy.
- **[V via Euro 2015 intro]:** the paper reported "leukoencephalopathy and ovarian failure, with onset from childhood to adulthood, and no signs of a cardiomyopathy."
- **Not available:** variant identities, ages, numbers, respiratory chain, mt-AlaRS levels, aminoacylation, population, structure, yeast, mouse.

### 5. Beutner 2025, J Cardiovasc Dev Dis 12(8):318 (PMC12386341; PMID 40863384; DOI 10.3390/jcdd12080318)
- **Title [V]:** "Dysfunctional Electron Transport Chain Assembly in COXPD8."
- **Patient [V §2.2]:** male, born at 38 5/7 weeks by C-section, birth weight 3.6 kg, APGAR 1/1/5/5. Died on day of life 51. Comfort care from day 46. Early pulmonary hypertension and biventricular dysfunction. Two muscular VSDs and PFO on day 12.
- **Variants [V §2.2]:** c.2872C>T (p.Arg958Ter), maternal, likely pathogenic. c.1738C>G (p.Arg580Gly), paternal, uncertain significance. p.Arg592Trp is not mentioned.
- **Heart [V Table 3]:** heart weight 73.4 g (above 95th percentile; expected 28 g, range 20–38).
- **Lung [V]:** RAC 3.5 vs expected 5–6. "Immature for age" with pulmonary hypoplasia.
- **Brain [V]:** EEG moderate-to-severe HIE, head ultrasounds normal. MRI not described.
- **Muscle / brain pathology:** Not covered.
- **Respiratory chain [V abstract, qualitative]:** "affect not only the assembly of functional monomeric complexes (Cx) I and IV." Heart-only data. [S] CI and CIV decreased; CII, CV, citrate synthase not different; LDH increased. No numbers in text.
- **Comparison infants [V Table 1]:** five. One (D216) had an undiagnosed CIV deficiency [V abstract].
- **mt-AlaRS protein, aminoacylation, population, structure, yeast, mouse:** Not covered.
- **Limits [S]:** single patient, small non-age-matched controls, unexplained control defect.
- **Quotes:** [V abstract] "affect not only the assembly of functional monomeric complexes (Cx) I and IV."

### 6. Zhang 2025 eLife RP99670 (PMC12080999; PMID 40371904; DOI 10.7554/eLife.99670)
- **Title [V]:** "AARS2 ameliorates myocardial ischemia via fine-tuning PKM2-mediated metabolism." Mouse and neonatal rat cardiomyocyte study.
- **Human patients:** None.
- **Mouse cKO [V]:** α-MHC-MerCreMer; tamoxifen 5 days. "At day 28 after induction, 50% of Aars2 cKO mice died, while all Aars2fl/fl mice survived." Severe fibrosis (Masson) and hypertrophy (WGA). Fig. 1G n=10–11.
- **Mouse EF/FS values:** Figure only. The text reports a fall.
- **Tissue comparison [V]:** AARS2 "comparable in the liver, lung, and skeletal muscle" between cKO and control. This is the paper's only non-cardiac tissue comparison.
- **Respiratory [S]:** Seahorse: baseline OCR/ECAR similar; maximal OCR and ECAR fall (n=4). No per-complex activities.
- **mt-AlaRS [V]:** AARS2 protein and mRNA fall in the heart 3 days after MI (Fig. 1A–B, n=3).
- **Aminoacylation, population, structure, yeast:** Not covered.
- **Other [S]:** Tg/+ mice improve after MI. TEPP-46 reverses apoptosis and fibrosis in cKO. No numeric values in text.
- **Tissue specificity [S]:** no mechanism given; authors state the study is "limited to mouse and rat models."
- **Quotes:** Abstract [V]: "cardiomyocyte-specific deletion of mouse AARS2 exhibited evident cardiomyopathy with impaired cardiac function." Abstract [V]: "increased pyruvate kinase M2 (PKM2) protein translation." Intro [V]: "preferentially affect tissues with high energy requirements."

### 7. Lu 2026, Nat Cardiovasc Res 5(4):328–350 (PMC13095664; PMID 42010330; DOI 10.1038/s44161-026-00798-3)
- **Title [V]:** "PCBP1 regulates alternative splicing of AARS2 in congenital cardiomyopathy."
- **Abstract [V]:** "Mutations in the AARS2 gene are linked to infantile cardiomyopathy." "Cardiomyocyte-specific deletion of Pcbp1 in mice impairs normal splicing and causes premature termination of Aars2."
- **Human patient [S]:** one COXPD8 patient, compound heterozygous. No age, clinical or tissue data in text.
- **Variants [V]:** two intronic AARS2 variants flanking exon 16: c.2255+1 G>A (donor) and c.2146-2 A>G (acceptor). Both predicted to cause exon-16 skipping.
- **Mouse cKO [V]:** Pcbp1-cKO^Ctnt: over 50% died within 2 days of birth. Mendelian ratios at E12.5, E16.5, P1, underrepresented at P28. E16.5: bifurcated apex, thinner ventricular wall. 542 alternative splicing events, 62.92% skipped exons [V Fig. 2i legend].
- **Mouse numbers [S, unverified]:** AARS2 protein 13.7% of control in E16.5 Pcbp1-cKO hearts. Aars2 mRNA down 46% (E12.5) and 59% (E16.5). Aars2-cKO^Myh6 median survival 50 days, %FS 7.10 ± 3.80 at P42 vs about 42.9.
- **Respiratory / OXPHOS [V abstract]:** "Loss of cardiac PCBP1 or AARS2 impairs oxidative phosphorylation." [S] Severe decrease in active supercomplexes (figures only). hiPSC-CM maximal respiration down (n=3).
- **Aminoacylation, population, structure, yeast:** Not covered.
- **Editing-domain context [V intro]:** "the knock-in mice harboring Aars2 editing domain mutations cause early embryonic lethality before heart formation."
- **Tissue specificity [S]:** Ctnt-Cre deletes earlier, which the authors link to severity. Myh6-Cre is late-gestation. No non-cardiac data.
- **Limits [S]:** mouse-only with small n (3–6), hiPSC-CM n=3, one human sample. Splicing inferred from eCLIP, RIP and minigene data.
- **Quotes:** [V] "Mutations in the AARS2 gene are linked to infantile cardiomyopathy." [V] "Cardiomyocyte-specific deletion of Pcbp1 in mice impairs normal splicing and causes premature termination of Aars2."

## Summary

Four of the five requested items are verified from the text I read. Item 4's second sentence check (24808023) could not be verified verbatim. Two gaps remain in item 2 (ISR and the Discussion were only summarized) and item 3 (the aminoacylation and beta-alanine dosing details were only summarized). Quotes are kept under 125 characters, and text outside quotes is paraphrased.

## 1. Hilander et al., mitochondrial AlaRS editing (Aars2 editing mice)

- Title: "Editing activity for eliminating mischarged tRNAs is essential in mammalian mitochondria."
- Authors: Hilander T, Zhou XL, ... Tyynismaa H (10 authors).
- Journal: Nucleic Acids Res, 2018 Jan; 46(2):849-860.
- PMID 29228266; DOI 10.1093/nar/gkx1231; PMC5778596 (open access).
- Findings (abstract): human mitochondrial AlaRS edits mischarged tRNAs in vitro, and loss of that proofreading causes embryonic lethality in mice.
- Verbatim quotes:
  - "We demonstrate here that the human mitochondrial AlaRS is capable of editing mischarged tRNAs in vitro"
  - "loss of the proofreading activity causes embryonic lethality in mice"
- Only the abstract was read. Mouse details and dosing are not in the record I read.

## 2. Podmanicky et al. 2024 (PMC10877469)

- Title: "Mitochondrial aminoacyl-tRNA synthetases trigger unique compensatory mechanisms in neurons."
- Hum Mol Genet 2024; 33(5):435-447. PMID 37975900; DOI 10.1093/hmg/ddad196.
- Coverage: the verbatim text covered Introduction, Results, and Fig. 1-6 legends. The ISR details and Discussion were read only as a model summary, and that part is marked below.

**AARS2 patient variants (Table 1, verbatim):** c.1709delG (p.G570Afs*21) and c.1188G>A, described as "splicing variant resulting in exclusion of exon 8." The patient was a 27-year-old male with rapidly progressing leukoencephalopathy.

**OXPHOS subunits (Fig. 1, verbatim):**
- mtDNA-encoded subunit levels were not significantly altered in any mutant iNPC line.
- In AARS2 mutant neurons there was "a significant reduction of subunits for complex I (NDUFB8), complex III (UQCRC2), and complex IV (MT-CO2)."
- Complex II (SDHD) and complex V (ATP5A) are in the Fig. 1 legend, but the results text I read does not report them.

**Respiration and ATP (Fig. 3, verbatim):**
- AARS2 and EARS2 iNPCs showed decreased basal and maximal respiration, with "a reduction in ATP production and lower spare respiratory capacity."
- Decreased OCR/ECAR ratios indicate greater glycolytic reliance in AARS2 and EARS2 iNPCs.
- RARS2 iNPCs showed reduced spare and maximal respiration and increased proton leak, with no change in the OCR/ECAR ratio.
- No separate ATP assay appears in the text I read. The ATP statement comes from the Seahorse OCR analysis.

**mtDNA copy number (Fig. 2, verbatim):** AARS2 iNPCs showed elevated copy number. In AARS2 and EARS2 neurons, copy number did not rise during differentiation.

**ISR (summary only, not verified verbatim):**
- The Fig. 5 legend is verbatim: "Mt-ARS defect alter protein translation rate and activate ISR in iNPCs."
- The model summary says HRI signalling was increased in AARS2 iNPCs, that GCN2 phosphorylation increased only in RARS2, and that cytosolic translation was reduced in AARS2 and EARS2.
- The summary also says the Discussion states "only AARS2 mutations led to complex I, III and IV defects in postmitotic neurons." I could not confirm this text.

## 3. Zhang et al. 2025 POI paper (PMC12041370)

- Title: "AARS2-catalyzed lactylation induces follicle development and premature ovarian insufficiency."
- Cell Death Discov 2025; 11:209. PMID 40301335; DOI 10.1038/s41420-025-02501-0.

**POI-associated variants with increased lactyltransferase activity (verbatim):**
- "POI-causing AARS2 mutants gained lactyltransferase activities."
- R199C is described as "the most frequently reported" POI mutation. It showed higher lactylation of PDHA1 K336 and CPT2 K457/8 (Fig. 3A-D).
- F50C, T382K and A77V also had higher lactylation than wild-type AARS2 (Fig. 3E-F).
- Inconsistency: the Results text names "F50C, T382K, and A77V," while the Fig. 3 legend names "F50C, T328K, or A77V."
- Catalytically dead AARS2 N104Y was used as a control (Fig. 5C).

**Aminoacylation status:**
- The text I read contains no aminoacylation assay.
- The paper says R199C "has no impact in alanyl tRNA charging activities," citing reference 46 (Dallabona 2014, PMID 24808023). This is a literature citation, not new data.

**Mouse models (Methods, verbatim):**
- AARS2 GOE: human AARS2 overexpressed in granulosa cells (Amhr2-Cre; Rosa26 knock-in).
- AARS2 ZOE: human AARS2 overexpressed in oocytes (ZP3-Cre).
- Aars2 GKO: granulosa-cell knockout (Amhr2-Cre; Aars2 loxP/loxP).
- Aars2 CKO: flox mice with loxP sites "flanking exons 1-5."
- The Methods section I read covers these models. The model summary's statement that these were not described is wrong.

**Beta-alanine rescue:**
- In vitro (verbatim): "β-alanine inactivated lactyltransferase activities of both AARS2 and R199C."
- In AARS2 GOE mice (verbatim): extended estrus, increased litter size, increased primordial follicles with decreased primary and Type 4-7 follicles.
- Signalling (verbatim): β-alanine reversed mTORC1 and FOXL2 signalling in GC/ovary of GOE mice. The effect was seen in C57 but not in Aars2 GKO mice.
- The Discussion says clinical use requires study of "the dosage, long-term effects on the reproductive system." Dose and schedule are not verified: the model summary gave 20 mg/kg i.p. and an every-other-day schedule, and I could not confirm these in the text.

## 4. Europe PMC lookups

**EXT_ID:41075682 (Catania et al. 2025)**
- Title: "Amino acid supplementation in patients affected by leukoencephalopathies associated with mitochondrial aminoacyl tRNA synthetase pathogenic variants: Pilot clinical trial in adults and review of literature."
- Mol Genet Metab 2025 Nov; 146(3):109259. PMID 41075682; DOI 10.1016/j.ymgme.2025.109259. Not open access, and no full text in Europe PMC.
- Design: pilot trial, 6 adults (AARS2 n=2, DARS2 n=4), oral alanine (AARS2) or aspartate (DARS2) for 2 years.
- Dosing: not in the record. I cannot report a dose.
- Quotes:
  - "Overall, the treatment was safe and well tolerated by all patients"
  - "efficacy endpoints were not met as no significant improvements were observed in global, cognitive, or motor scores"

**EXT_ID:27749956 (Lynch et al. 2016)**
- Title: "Analysis of Mutations in AARS2 in a Series of CSF1R-Negative Patients With Adult-Onset Leukoencephalopathy With Axonal Spheroids and Pigmented Glia."
- JAMA Neurol 2016; 73(12):1433-1439. PMID 27749956; DOI 10.1001/jamaneurol.2016.2229.
- Design: case series of 5 patients from 4 families. Biallelic AARS2 mutations in all 5; frameshift or splice mutations in 4 of 5.
- Neuropathology: quote "In 1 patient, brain biopsy demonstrated axonal spheroids and pigmented microglia" (truncated from the full sentence in the record).
- Dosing: not applicable. This is a genetic case series with no treatment.

**EXT_ID:24808023 (Dallabona et al. 2014)**
- Title: "Novel (ovario) leukodystrophy related to AARS2 mutations."
- Authors (from the record's authorString): Dallabona C, Diodato D, ... van der Knaap MS.
- Neurology 2014; 82:2063-71 (per the reference list in PMC12041370). PMID 24808023; DOI 10.1212/WNL.0000000000000497; PMC4118500.
- Findings (model summary only): exome sequencing in 2 unrelated patients, then Sanger sequencing in 11 more, giving 6 AARS2-affected patients. The summary describes ataxia, spasticity, and cognitive decline, and says the phenotype spectrum is broader than cardiomyopathy alone.
- **Sentence check: not verified.** The verbatim text stopped before the abstract. The model summary says both sentences appear verbatim, but its citation block lists authors that do not match the record, so I cannot rely on it. Please check the abstract directly at the DOI or PMC4118500.

## 5. OLS exact lookups

I ran 32 OLS queries: 20 HP, 10 NCIT, 2 ChEBI. Each returned one exact label match unless noted.

| Term | ID | Note |
|---|---|---|
| Gait disturbance | HP:0001288 | |
| Parkinsonism | HP:0001300 | |
| Psychosis | HP:0000709 | |
| Urinary incontinence | HP:0000020 | |
| Global developmental delay | HP:0001263 | |
| Cardiomegaly | HP:0001640 | |
| Congestive heart failure | HP:0001635 | |
| Personality changes | HP:0000751 | |
| Downbeat nystagmus | HP:0010545 | |
| Hypoplasia of the uterus | HP:0000013 | |
| Abnormal pyramidal sign | HP:0007256 | |
| CNS demyelination | HP:0007305 | |
| Polyhydramnios | HP:0001561 | |
| Peripheral neuropathy | HP:0009830 | |
| Elevated brain lactate level by MRS | HP:0012707 | |
| Ragged-red muscle fibers | HP:0003200 | |
| Infertility | HP:0000789 | |
| Cerebral calcification | HP:0002514 | |
| Myopathy | HP:0003198 | |
| Dysphagia | HP:0002015 | |
| Levodopa | NCIT:C611 | |
| Enteral Nutrition | none | No match returned |
| Exome Sequencing | none exact | Query returned NCIT:C101295 labelled "Whole Exome Sequencing" despite exact=true (likely a synonym match) |
| Whole Exome Sequencing | NCIT:C101295 | Use this one for the "(or Whole Exome Sequencing)" term |
| Magnetic Resonance Imaging | NCIT:C16809 | |
| Echocardiography | NCIT:C16525 | Label is "Echocardiography Test," not an exact match, so check before using |
| Cognitive Behavioral Therapy | none | No match returned |
| Coenzyme Q10 | NCIT:C916 | Also returned NCIT:C147321 "Ubiquinone 10 Measurement," which is not the same term |
| Propranolol | NCIT:C62073 | |
| Alanine | NCIT:C29605 | Also returned NCIT:C122091 "Alanine Measurement," which is not the same term |
| L-dopa | CHEBI:15765 | Also returned CHEBI:57504 "L-dopa zwitterion" |
| beta-alanine | CHEBI:16958 | Also returned CHEBI:57966 "beta-alanine zwitterion" |

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Editing%20activity%20for%20eliminating%20mischarged%20tRNAs%22&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10877469/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12041370/fullTextXML (offsets 0, 39913, and 139913)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41075682%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27749956%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24808023%20AND%20SRC:MED&resultType=core&format=json
- 32 OLS queries of the form https://www.ebi.ac.uk/ols4/api/search?q=TERM&ontology=ONT&rows=3&fieldList=obo_id,label&exact=true

# AARS2-Related Disorder (MONDO:1060240): Disease Characteristics Report

**Scope.** This report covers disease caused by biallelic variants in ***AARS2*** (HGNC:21022, mitochondrial alanyl-tRNA synthetase). It does not cover *AARS1*, the cytosolic paralogue, or *CSF1R*. I treat MONDO:1060240 as the umbrella term for its two MONDO children: the cardiac form (COXPD8) and the neurological/ovarian form (LKENP).

**Source limits**
- The OMIM, Orphanet and full GeneReviews pages could not be opened. GeneReviews content comes from its abstract, and OMIM/Orphanet numbers come from MONDO, HGNC and UniProt cross-references.
- Most papers were read as Europe PMC abstracts or partial full text.
- Text in quotation marks was copied from the source. Items known only from a title or a secondary summary are labelled.

## Key points

- This is an ultra-rare autosomal recessive mitochondrial translation disorder with a spectrum of severity.
- **Cardiac form:** usually lethal in the perinatal period or infancy, and strongly linked to the European founder variant p.Arg592Trp.
- **Neurological form:** mean onset is 27.3 years across 71 people. Cognitive features occur in 86%, pyramidal signs in 82%, and ovarian failure in 82% of females ([Wade 2026, PMID 42362900](https://doi.org/10.1007/s00415-026-13964-1)).
- **The boundary between forms is not strict.** Variants once tied only to cardiomyopathy, including p.Arg592Trp, are now reported with leukodystrophy (PMID 42362900).
- **Treatment:** there is no disease-modifying therapy. A two-year amino acid supplementation pilot missed its efficacy endpoints ([Catania 2025, PMID 41075682](https://doi.org/10.1016/j.ymgme.2025.109259)).

---

## 1. Disease information

**Overview.** GeneReviews describes two phenotypes ([Chmiela & Wszolek, 2024-10-31, PMID 39480987](https://www.ncbi.nlm.nih.gov/books/NBK608563/)):
- **Infantile-onset cardiomyopathy:** hypertrophic cardiomyopathy, hypotonia, skeletal myopathy and often lung hypoplasia. "Some individuals have nonimmune hydrops and/or seizures."
- **Neurodegeneration with or without leukoencephalopathy:** movement disorders, cognitive decline, psychiatric manifestations, and ovarian failure in females.

ClinGen classified the link between *AARS2* and mitochondrial disease as **Definitive** on 18 April 2022 ([GenCC/ClinGen](https://thegencc.org/submissions/GENCC_000102-HGNC_21022-MONDO_0044970-HP_0000007-GENCC_100001)).

| Entity | MONDO | OMIM | Orphanet |
|---|---|---|---|
| Umbrella | MONDO:1060240 (AARS2-related disorder) | None listed | None listed |
| Cardiac form | MONDO:0013570 (combined oxidative phosphorylation defect type 8) | 614096 | 319504 |
| Neuro-ovarian form | MONDO:0014387 (leukoencephalopathy, progressive, with ovarian failure) | 615889 | 99853 (ovarioleukodystrophy, per UniProt) |
| Gene | HGNC:21022 (AARS2) | 612035 | 269639 |

Sources: [OLS4/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:1060240), [HGNC](https://rest.genenames.org/fetch/symbol/AARS2), [UniProt Q5JTZ9](https://rest.uniprot.org/uniprotkb/Q5JTZ9.txt).

- **ICD-10, ICD-11 and MeSH codes:** not retrieved.
- **Synonyms:**
  - Umbrella: AARS2-RD; AARS2-related disorders; alanyl-tRNA synthetase 2-related disorder.
  - Cardiac: COXPD8; "cardiomyopathy, hypertrophic mitochondrial, fatal infantile".
  - Neurological: LKENP; AARS2-related leukodystrophy or leukoencephalopathy (AARS2-L); ovarioleukodystrophy.
- **Type of information:** aggregated from published case reports, small series and curated resources. No EHR or population-registry dataset was found.

---

## 2. Etiology

**Cause.** Biallelic germline pathogenic variants in *AARS2* (PMID 39480987).

**Genetic risk factors**
- Two carrier parents.
- Consanguinity in some families, for example the first-cousin parents in [Axelsen 2021, PMID 34285876](https://doi.org/10.1016/j.ymgmr.2021.100782).
- European ancestry for p.Arg592Trp (Section 4).

**Modifier genes.** No validated human modifier was found. In mice, loss of the splicing regulator *Pcbp1* disrupts *Aars2* splicing ([Lu 2026, PMID 42010330](https://doi.org/10.1038/s44161-026-00798-3)). This suggests a possible regulator, not a proven human modifier.

**Environmental risk factors.** None is established.

**Gene–environment interactions.** Not established. Some neurological cases came to attention after head injury:
- Behavioural problems after mild head injury at age 13 ([Parra 2021, PMID 34784527](https://doi.org/10.1016/j.parkreldis.2021.10.031)).
- Gait change after a fall in the early teens (PMID 34285876).
- Head trauma at 19, before symptoms ([Fernandes 2024, PMID 39539319](https://doi.org/10.1016/j.ymgmr.2024.101157)).

These are anecdotes and may reflect recall or coincidence.

**Protective factors.** No genetic or environmental protective factor was found in humans. Residual enzyme activity from a milder allele is a plausible but inferred determinant of later onset.

---

## 3. Phenotypes

### 3a. Neurological/ovarian form

Main dataset: 15 new cases plus 56 from the literature (n = 71; PMID 42362900). The paper gives percentages without denominators.

| Feature | Frequency | Suggested HPO term |
|---|---|---|
| Cognitive symptoms | 86% | HP:0100543 (Cognitive impairment); HP:0000726 (Dementia) |
| Pyramidal signs | 82% | HP:0007256 (Abnormal pyramidal sign); HP:0001257 (Spasticity); HP:0001347 (Hyperreflexia) |
| Ovarian failure | 82% of females | HP:0008209 (Premature ovarian insufficiency) |
| Gait disturbance | 80% | HP:0001288 (Gait disturbance) |
| Psychiatric symptoms (personality change, depression, psychosis) | 70% | HP:0000751 (Personality changes); HP:0000716 (Depression); HP:0000709 (Psychosis) |
| Extrapyramidal signs | 45% | HP:0001337 (Tremor); HP:0001332 (Dystonia); HP:0001300 (Parkinsonism) |
| Urinary incontinence | Over one-third | HP:0000020 (Urinary incontinence) |
| Seizures | 10% | HP:0001250 (Seizure) |
| Ocular signs | 34% of 47 cases (PMID 34784527) | HP:0000639 (Nystagmus); HP:0000648 (Optic atrophy); HP:0000488 (Retinopathy) |
| Ataxia | Common; no pooled figure found | HP:0001251 (Ataxia) |
| Leukoencephalopathy | Typical but not universal | HP:0002352 (Leukoencephalopathy) |

An earlier 47-case review gave a similar picture: "The most common clinical problems include movement disorders (71%), cognitive impairment (67%), corticospinal signs (64%)" (PMID 34784527).

**Less common or expanding features**
- **Ataxia without leukoencephalopathy.** In one sibling pair, "Neither shows evidence of leukoencephalopathy on MRI imaging" ([Kuo 2020, PMID 31705293](https://doi.org/10.1007/s12311-019-01080-y)).
- **Tremor, HP:0010545 (Downbeat nystagmus) and HP:0000786 (Primary amenorrhea)** in two siblings, described as a benign phenotype ([De Michele 2020, PMID 32775515](https://doi.org/10.1002/mdc3.12991); title only).
- **Retinopathy and optic atrophy** in an 18-month-old boy ([Peragallo 2018, PMID 28820624](https://doi.org/10.1080/13816810.2017.1350723)).
- **HP:0000013 (Hypoplasia of the uterus)** with primary ovarian failure and early dementia ([Kazakova 2023, PMID 37456626](https://doi.org/10.3389/fneur.2023.878446)).
- **HP:0002133 (Status epilepticus)**, non-convulsive, as a treatable cause of acute decline ([Sönmez 2026, PMID 42696077](https://doi.org/10.1007/s10048-026-00934-y)).
- **HP:0001263 (Global developmental delay)** with HP:0001290 (Generalized hypotonia) at 17 months ([Helali 2025, PMID 40688999](https://doi.org/10.7759/cureus.86330)).
- **HP:0002186 (Apraxia)** of gait at 55 years ([Chakraborty 2022, PMID 35975211](https://doi.org/10.5334/tohm.705)).

**Conflicting evidence on ovarian failure.** A smaller imaging review found it "present in all known female cases" ([Lakshmanan 2017, PMID 28243630](https://doi.org/10.1212/nxg.0000000000000135)). The larger 2026 figure is 82%, and a 2026 report describes its absence ([Yang 2026, PMID 43049106](https://doi.org/10.5603/pjnns.115316); title only). Normal ovarian function therefore does not exclude the diagnosis.

### 3b. Cardiac/perinatal form

No robust pooled frequencies were found.

| Feature | Evidence | Suggested HPO term |
|---|---|---|
| Hypertrophic cardiomyopathy | Defining feature, with rare exceptions | HP:0001639 (Hypertrophic cardiomyopathy); HP:0001640 (Cardiomegaly) |
| Heart failure | Onset within 12 hours of birth in one infant ([Mazurova 2017, PMID 27839525](https://doi.org/10.1017/s1047951116001876)) | HP:0001635 (Congestive heart failure) |
| Lactic acidosis | Always present in the p.Arg592Trp cases tabulated by [Kiraly-Borri 2019, PMID 30819764](https://doi.org/10.1101/mcs.a003699) | HP:0003128 (Lactic acidosis) |
| Hypotonia and myopathy | Core features (PMID 39480987) | HP:0001290 (Generalized hypotonia); HP:0003756 (Skeletal myopathy) |
| Lung hypoplasia | "Often" (PMID 39480987) | HP:0002089 (Pulmonary hypoplasia) |
| Hydrops, polyhydramnios | Some cases | HP:0001789 (Hydrops fetalis); HP:0001561 (Polyhydramnios) |
| Respiratory failure | Reported ([Sommerville 2019, PMID 30285085](https://doi.org/10.1093/hmg/ddy294)) | HP:0002878 (Respiratory failure) |

- **Lung disease without heart disease.** Two siblings died within about 90 minutes of birth with severe lung hypoplasia "without evidence of cardiomyopathy" (PMID 30819764).
- **Late-onset cardiac disease.** One letter links a recessive *AARS2* variant to late-onset HP:0001644 (Dilated cardiomyopathy) ([Nielsen 2020, PMID 32938192](https://doi.org/10.1161/circgen.120.003086); title only).

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. Loss of independence in daily activities occurred a mean of 1.2 years after onset in evaluable cohort patients (PMID 42362900).

---

## 4. Genetic and molecular information

**Gene and protein.** *AARS2* lies at 6p21.1 (NCBI Gene 57505; Ensembl ENSG00000124608; MANE ENST00000244571.5; UniProt Q5JTZ9). It encodes a 985-residue zinc-binding enzyme, EC 6.1.1.7 ([HGNC](https://rest.genenames.org/fetch/symbol/AARS2), [UniProt](https://rest.uniprot.org/uniprotkb/Q5JTZ9.txt)). Domains by residue ([Euro 2015, PMID 25705216](https://doi.org/10.3389/fgene.2015.00021)):
- Aminoacylation: 24–312
- tRNA recognition: 313–477
- Editing: β-barrel 530–621 and core 622–783
- C-terminal: 784–985

**Variant spectrum**
- The 71-person neurological dataset contains 72 unique variants, seven of them novel. "Missense variants predominated" (PMID 42362900).
- In its literature subset, 49/56 (87.5%) were compound heterozygous and 7/56 (12.5%) homozygous.
- Truncating, frameshift and splice variants are usually in trans with a missense allele (PMID 42362900).
- Variants are germline. No somatic disease role was found.

| Variant | Association | Frequency and classification |
|---|---|---|
| c.1774C>T, p.Arg592Trp (rs138119149) | Cardiac founder allele; now also seen in leukodystrophy | Pathogenic/likely pathogenic (VCV000030940). gnomAD exomes 0.000248 overall, 0.000290 non-Finnish European, 0.000449 Finnish; no East Asian or Admixed American alleles ([Ensembl](https://rest.ensembl.org/variation/human/rs138119149?content-type=application/json;pops=1)) |
| c.595C>T, p.Arg199Cys (rs200105202) | Most frequent neurological variant: 28.2% of patients, 15.5% of alleles | Pathogenic/likely pathogenic (VCV000213963). gnomAD exomes 0.000111 ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000244571:c.595C>T?content-type=application/json)) |
| c.452T>C, p.Met151Thr | Neurological: 18.3% of patients, 11.3% of alleles | Frequency not retrieved |
| c.179C>A, p.Pro60His | Neurological: 5.6% of patients | Frequency not retrieved |
| c.1871G>A, p.Trp624* | Neurological: 4.2% of patients | Frequency not retrieved |
| c.149T>G, p.Phe50Cys (rs587777590) | So far only childhood-onset neurological cases (PMID 42362900) | Pathogenic (VCV000143045). gnomAD exomes 1.37×10⁻⁶ ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/ENST00000244571:c.149T>G?content-type=application/json)) |
| c.1738C>T, p.Arg580Trp | Fatal infantile cardiomyopathy, in trans with a null allele | gnomAD 9/246,174 alleles (PMID 30285085) |
| c.647dup, p.Cys218Leufs*6 | Lung hypoplasia (with p.Arg592Trp); neurological disease (with p.Arg199Cys) | gnomAD 7.2×10⁻⁵ (PMID 30819764) |

Patient and allele percentages are from PMID 42362900.

**Structural variants.** Intragenic deletions occur, including a 4.1 kb deletion of exons 5–7 (PMID 30285085). No recurrent aneuploidy or translocation was found.

**Genotype–phenotype relationship**
- In 2015, p.Arg592Trp was "carried by every patient with the cardiomyopathy phenotype" (PMID 25705216). Later cardiac cases lacked it (PMID 30285085).
- Structural modelling predicted that "the cardiomyopathy mutations severely compromise aminoacylation" (PMID 25705216). Milder loss is thought to underlie neurological disease.
- "Definitive genotype–phenotype correlations remain uncertain" (PMID 42362900).

**Functional consequence.** Mainly partial or severe loss of function. A variant-specific gain of lactyltransferase activity has been proposed for ovarian disease (Section 6).

**Epigenetics.** No disease-specific DNA methylation or chromatin signature was found.

---

## 5. Environmental information

- **Toxins, radiation, occupation:** no evidence of a causal role was found.
- **Diet, smoking, exercise, alcohol:** no disease-specific evidence was found.
- **Infection:** not a cause. One affected infant presented with RSV bronchiolitis and respiratory failure (PMID 30285085), so infection may unmask limited reserve. That is an inference.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Biallelic *AARS2* variants** lead to reduced mt-AlaRS function through lower stability, catalysis or proofreading, depending on the variant. *Demonstrated for selected variants.*
2. **Reduced mt-AlaRS function** results in insufficient or inaccurate charging of mitochondrial tRNA-Ala. *Supported in vitro and by modelling. Not detected in p.Arg580Trp patient fibroblasts, so tissue context matters.*
3. **Faulty charging** leads to impaired GO:0032543 (mitochondrial translation). *Demonstrated in patient tissue and neurons.*
4. **Impaired translation** results in poor assembly of respiratory complexes that contain mtDNA-encoded subunits, mainly I and IV and sometimes III. *Demonstrated.*
5. **Complex deficiency** leads to reduced GO:0006119 (oxidative phosphorylation), more glycolysis and raised lactate. *Demonstrated.*
6. **Energy failure then branches by tissue:**
   - **6a. Heart and muscle.** Severe loss leads to hypertrophy, failure and early death. *Demonstrated in patients and mouse knockouts.*
   - **6b. Brain.** Partial loss leads to neuronal and white matter dysfunction, then axonal spheroids, gliosis and myelin loss, resulting in cognitive, motor and psychiatric decline. *The link from energy failure to white matter loss is inferred.*
   - **6c. Ovary, canonical route.** Reduced ATP production in ovarian cells leads to follicle loss. *Cell and fly evidence; inferred in patients.*
   - **6d. Ovary, non-canonical route.** Excess lactyltransferase activity inactivates CPT2 and PDHA1, which leads to accelerated follicle activation and depletion. *Shown in cells and mice; not confirmed in patient ovaries.*
   - **6e. Lung.** Prenatal dysfunction leads to lung hypoplasia. *Association only; mechanism unknown.*

### Evidence by step

**Protein dysfunction (human tissue, in vitro)**
- p.Arg580Trp had a "minimal effect on activation, aminoacylation or misaminoacylation activities", yet mt-AlaRS protein was markedly reduced in patient tissue. The authors concluded that "instability of mt-AlaRS is the biological mechanism underlying the fatal cardiomyopathy phenotype" (PMID 30285085).
- In the original families, one variant affected an editing-domain site and caused incorrect aminoacylation. The other severely disturbed catalysis ([Götz 2011, PMID 21549344](https://doi.org/10.1016/j.ajhg.2011.04.006)).
- In yeast, "p.Phe131del AARS2 dramatically impairs gene function", while p.Ile328Met is hypomorphic (PMID 31705293).

**Proofreading (model organism, in vitro).** Human mt-AlaRS edits mischarged tRNA, and "loss of the proofreading activity causes embryonic lethality in mice" ([Hilander 2018, PMID 29228266](https://doi.org/10.1093/nar/gkx1231)). Relevant term: GO:0106074 (aminoacyl-tRNA metabolism involved in translational fidelity).

**Respiratory chain assembly (human tissue)**
- Skeletal muscle showed markedly decreased complexes I and IV with low complex III (PMID 30285085).
- In one infant's heart, two *AARS2* variants were "associated with failed assembly of Cx I and Cx IV" and limited supercomplex formation ([Beutner 2025, PMID 40863384](https://doi.org/10.3390/jcdd12080318)).
- Relevant term: GO:0033108 (mitochondrial respiratory chain complex assembly).

**Neurons (patient-derived cells).** Cells came from one 27-year-old man with rapidly progressing leukoencephalopathy ([Podmanicky 2024, PMID 37975900](https://doi.org/10.1093/hmg/ddad196)):
- Neurons showed "a significant reduction of subunits for complex I (NDUFB8), complex III (UQCRC2), and complex IV (MT-CO2)".
- Progenitors compensated for subunit levels but still had lower respiration and ATP production, and relied more on glycolysis.
- Signals related to the integrated stress response were enriched, but increased eIF2α phosphorylation was not detected ([Yang 2026 review, PMID 42650065](https://doi.org/10.3390/genes17080872)). Relevant term: GO:0140467 (integrated stress response signaling).

**Lactylation (cells, mice)**
- AARS2 "is a protein lysine lactyltransferase", and its modification of PDHA1 and CPT2 limits oxidative phosphorylation in hypoxia ([Mao 2024, PMID 38163844](https://doi.org/10.1038/s41422-023-00864-6)).
- "POI-causing AARS2 mutants gained lactyltransferase activities." These included R199C, F50C and A77V ([Zhang 2025, PMID 40301335](https://doi.org/10.1038/s41420-025-02501-0)).
- A mouse equivalent of p.Arg199Cys "alone is sufficient to induce POI" ([Zhang 2026, PMID 41832996](https://doi.org/10.1093/reprod/xaag035)).
- No direct evidence links lactylation to the white matter disease (PMID 42650065).

**Immune involvement.** AARS2 can lactylate and inactivate cGAS, suppressing innate DNA sensing ([Li 2024, PMID 39322678](https://doi.org/10.1038/s41586-024-07992-y)). Relevance to patients is unproven. The microglia and macrophages seen in lesions may be secondary (inference).

**Why some tissues and not others?** This is unresolved. High energy demand is the usual explanation, but it does not account for the range of phenotypes.

**Cell types**
- CL:0000746 (cardiac muscle cell)
- CL:0008002 (skeletal muscle fiber)
- CL:0000540 (neuron)
- CL:0000128 (oligodendrocyte), CL:0000127 (astrocyte) and CL:0000129 (microglial cell)
- CL:0000501 (granulosa cell) and CL:0000023 (oocyte)

**Chemical entities**
- CHEBI:16977 (L-alanine)
- CHEBI:15422 (ATP)
- CHEBI:16651 ((S)-lactate)
- CHEBI:16958 (beta-alanine)

**Omics.** Transcriptomic data exist for patient neural progenitors (PMID 37975900). I found no patient single-cell, spatial, lipidomic or metabolomic studies.

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Heart | UBERON:0000948 (heart); UBERON:0002349 (myocardium) |
| Brain | UBERON:0000955 (brain); UBERON:0002316 (white matter), mainly frontoparietal; UBERON:0002336 (corpus callosum); UBERON:0002707 (corticospinal tract); UBERON:0002037 (cerebellum) |
| Reproductive | UBERON:0000992 (ovary); UBERON:0000995 (uterus), rare |
| Other | UBERON:0001134 (skeletal muscle tissue); UBERON:0002048 (lung); UBERON:0000966 (retina), rare |
| Subcellular | GO:0005739 (mitochondrion); GO:0005759 (mitochondrial matrix) |

- **Laterality:** white matter lesions are bilateral but often asymmetric. All 15 patients in the 2026 cohort had "confluent, asymmetric abnormal signal" with sparing of subcortical U-fibres (PMID 42362900). One case was symmetric (PMID 34285876).
- **Heart:** involvement can be biventricular (PMID 30285085).
- **Liver:** UniProt describes it as unaffected in COXPD8 ([UniProt](https://rest.uniprot.org/uniprotkb/Q5JTZ9.txt)).

---

## 8. Temporal development

**Onset**
- **Cardiac form:** antenatal to 6 months in tabulated p.Arg592Trp patients (PMID 30819764).
- **Neurological form:** mean 27.3 years, range 0–57. "Sixteen individuals (22.5%) had childhood onset" (PMID 42362900).

**Course of the neurological form.** Psychiatric and cognitive symptoms predominate early. Progression after onset is usually rapid (PMID 42362900):

| Milestone | Mean time from onset | Range |
|---|---|---|
| Loss of independence in daily activities (n = 10) | 1.2 years | 0–4 |
| Urinary incontinence (n = 12) | 1.25 years | 0–4 |
| Wheelchair dependence, cohort (n = 8) | 2.6 years | 0–4 |
| Wheelchair dependence, literature (n = 28) | 2.1 years | 0–8 |

**Exceptions**
- One cohort patient was stable for nearly 25 years and was excluded from the wheelchair figure.
- A 40-year-old man had "Nine years… without clear clinical progression", although MRI worsened (PMID 39539319).

**Staging, remission, critical periods.** No formal staging system exists. Spontaneous remission was not documented. No intervention window has been defined.

---

## 9. Inheritance and population

**Inheritance.** HP:0000007 (Autosomal recessive inheritance). Each sibling of an affected person has a 25% risk (PMID 39480987).

**Prevalence and incidence.** No estimate was found. Counts vary by date and inclusion criteria:

| Source | Count |
|---|---|
| NORD, updated April 2025 | "fewer than 100 cases have been reported worldwide" ([NORD](https://rarediseases.org/rare-diseases/alanyl-transfer-rna-trna-synthetase-2-aars2-related-disorder-aars2-rd/)) |
| Wade 2026 | 71 with leukoencephalopathy (PMID 42362900) |
| Yang 2026 review | 55 with leukodystrophy (PMID 42650065) |

**Penetrance and expressivity**
- Penetrance has not been measured formally. An asymptomatic brother with MRI changes (PMID 35975211) suggests it is age-dependent.
- Expressivity is highly variable.
- Anticipation and germline mosaicism: no reports found.

**Founder effect.** c.1774C>T is a founder variant in European populations (ClinGen/GenCC), with its highest frequency in Finland (PMID 25705216).

**Carrier frequency.** I estimated carriers of p.Arg592Trp alone from the gnomAD figures above, assuming Hardy–Weinberg proportions: about 1 in 2,000 overall, 1 in 1,700 non-Finnish Europeans and 1 in 1,100 Finns. No published gene-wide carrier frequency was found.

**Population patterns**
- p.Met151Thr, p.Pro60His and p.Trp624* were all reported in a series of four Chinese families ([Wang 2019, PMID 31920941](https://doi.org/10.3389/fneur.2019.01321)).
- In a single-centre series of 12 hydrops pregnancies, 7 of 9 diagnosed cases were metabolic disorders, and 5 of those 7 carried one homozygous *AARS2* variant ([Bruwer 2018, PMID 28822227](https://doi.org/10.1515/jpm-2017-0124)). This suggests local clustering.

**Sex ratio.** Near equal: 51.8% female among 56 literature cases (PMID 42362900). Ovarian failure may make females easier to recognise (inference).

---

## 10. Diagnostics

**Criteria.** No formal clinical diagnostic criteria exist ([NORD](https://rarediseases.org/rare-diseases/alanyl-transfer-rna-trna-synthetase-2-aars2-related-disorder-aars2-rd/)). Diagnosis requires "biallelic pathogenic variants in AARS2" in a person with suggestive findings (PMID 39480987).

**When to suspect it**
- Infantile hypertrophic cardiomyopathy with lactic acidosis.
- Non-immune hydrops or unexplained lethal lung hypoplasia.
- Leukoencephalopathy with ovarian failure or infertility.
- *CSF1R*-negative leukoencephalopathy with axonal spheroids.

**Laboratory tests**
- **Lactate** is raised in the cardiac form. It can be normal in the neurological form, as in PMID 34285876.
- **MRS:** two of three women in one series had HP:0012707 (Elevated brain lactate level by MRS) ([Taglia 2018, PMID 29749055](https://doi.org/10.1111/ane.12954)).
- **Serum FGF21** was high in six patients with mitochondrial synthetase defects, two of whom had *AARS2* variants ([Tekin Neijmann 2025, PMID 41096790](https://doi.org/10.3390/ijms26199525)). The reported 100% sensitivity and specificity should not be relied on. The study compared six patients with 12 healthy controls, and its tabulated values do not match its group mean.

**MRI**

| Feature | AARS2-related | CSF1R-related (ALSP) |
|---|---|---|
| Mean onset | 26 years | 42 years |
| Ovarian failure | Yes | No |
| White matter rarefaction on FLAIR | 4/7 | None |
| U-fibre involvement | None | 9/30 |
| Corpus callosum | Mild thinning in 6/7 | Generalized thinning in 36/58 |
| Pyramidal tract signal | 5/7 | 13/28 |
| Calcification | None in 2 with CT | 8 literature patients |

Source: PMID 28243630.

- Restricted diffusion was present in 6 of 11 patients imaged in the 2026 cohort, so its absence does not exclude disease (PMID 42362900).
- HP:0001272 (Cerebellar atrophy) and calcifications have been reported in early-onset *AARS2* disease ([Roux 2021, PMID 33972171](https://doi.org/10.1016/j.ymgme.2021.04.004)). This contrasts with the absence of periventricular calcification in the 2026 leukoencephalopathy cohort.

**Cardiac tests.** ECG and echocardiography. An early echocardiogram can be normal: one infant developed hypertrophy only by 5 weeks (PMID 30285085).

**EEG.** Consider it for sudden decline. Rhythmic frontal delta activity with sharp waves was seen in non-convulsive status epilepticus (PMID 42696077).

**Biopsy and pathology**
- **Muscle:** COX-deficient fibres and combined complex deficiency. HP:0003200 (Ragged-red muscle fibers) has been reported ([Tang 2019, PMID 30706699](https://doi.org/10.1002/mgg3.582)).
- **Brain:** "In 1 patient, brain biopsy demonstrated axonal spheroids and pigmented microglia" ([Lynch 2016, PMID 27749956](https://doi.org/10.1001/jamaneurol.2016.2229)).

**Genetic testing**
- **First line (my recommendation):** exome or genome sequencing (NCIT:C101295 (Whole Exome Sequencing)), or a leukodystrophy, mitochondrial, cardiomyopathy or ovarian-insufficiency panel that includes *AARS2*.
- **If only one variant is found:** look for deletions and splice defects. RNA studies and genome sequencing revealed a ~4.1 kb intragenic deletion in one such patient (PMID 42362900).
- **If negative:** consider reanalysis. Novel *AARS2* variants were found on exome reanalysis after muscle biopsy ([Pickup 2024, PMID 38788280](https://doi.org/10.1016/j.pediatrneurol.2024.04.007)).
- **mtDNA testing** helps exclude primary mtDNA disease.
- **Karyotype, FISH and repeat-expansion tests** do not detect this disorder, but may address alternatives.

**Differential diagnosis**
- **Neurological:**
  - MONDO:0100632 (CSF1R-related disorder): dominant, without ovarian failure.
  - MONDO:0800448 (leukoencephalopathy with vanishing white matter): usually childhood onset, spares the corpus callosum and lacks restricted diffusion (PMID 42362900).
  - *AARS1*-related leukoencephalopathy, multiple sclerosis and frontotemporal degeneration (NORD).
- **Cardiac:** Pompe, Fabry and Danon diseases and Barth syndrome (NORD); other combined respiratory chain defects such as *MTO1* ([Taylor 2014, PMID 25058219](https://doi.org/10.1001/jama.2014.7184)).

**Screening.** I found no newborn screening programme that includes *AARS2*. Cascade testing is possible once the family variants are known (PMID 39480987).

---

## 11. Outcome and prognosis

**Cardiac form**
- Usually fatal in infancy. Reported ages at death include 3 days and 10 months (PMID 25705216), 9 weeks (PMID 27839525), 51 days (PMID 40863384) and 7 months (PMID 30285085).
- All tabulated p.Arg592Trp cardiac/perinatal patients died (PMID 30819764).
- Selective reporting of severe cases is likely.

**Neurological form**
- Seven deaths were recorded, at a median age of 28 (range 7–46) and a median of 4 years after onset (range 1–6.8) (PMID 42362900). These describe only patients who died. They are **not** survival estimates for all patients.
- Five- and ten-year survival rates are not available.

**Complications.** Dependence, incontinence, HP:0002015 (Dysphagia), seizures, infertility and the effects of low oestrogen.

**Prognostic factors**
- Biallelic severe alleles and heart involvement predict early death.
- Hypomorphic missense alleles may allow slower disease.
- No validated prognostic biomarker or model was found.

**Recovery.** Sustained recovery has not been shown.

---

## 12. Treatment

No disease-modifying treatment exists. Care is NCIT:C15747 (Supportive Care).

| Intervention | Use and evidence | NCIT term |
|---|---|---|
| Standard cardiac and respiratory care, tube feeding | Infantile form (PMID 39480987) | NCIT:C70909 (Mechanical Ventilation) |
| Dopaminergic therapy | Parkinsonism (PMID 39480987) | NCIT:C611 (Levodopa) |
| Botulinum toxin | Spasticity (PMID 39480987) | NCIT:C163032 (Botulinum Toxin) |
| Antiseizure drugs | Seizures; helped one patient with non-convulsive status (PMID 42696077) | NCIT:C264 (Anticonvulsant Agent) |
| Hormone replacement | Hypogonadism, under endocrine or gynaecology care | NCIT:C15599 (Hormone Replacement Therapy) |
| Rehabilitation | Motor function and daily living | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Psychological support | Cognitive behavioural and psychoeducational therapy (PMID 39480987) | No exact term found |
| Coenzyme supplements | Gradual improvement in one patient (PMID 30706699); benefit usually transient (PMID 42650065) | NCIT:C916 (Coenzyme Q10) |

**Use with caution.** Sedatives, antipsychotics and other drugs that may reduce alertness (PMID 39480987).

**Tried or experimental**
- **Alanine supplementation (NCIT:C1505 (Dietary Supplement)).**
  - Six adults (two with *AARS2*, four with *DARS2*) took alanine or aspartate for two years.
  - It was "safe and well tolerated by all patients", but "efficacy endpoints were not met" (PMID 41075682).
  - One of the two *AARS2* patients withdrew because of rapid cognitive deterioration; no causal link to alanine was established (PMID 42650065).
  - Raising substrate also cannot be assumed to help when the main defect is protein instability (inference).
- **Glucocorticoids and immunosuppression.** Limited, transient or no benefit (PMID 42650065).
- **Haematopoietic stem cell transplant.** It has a rationale in *CSF1R* disease, but no *AARS2* patients have been reported (PMID 42650065).
- **Heart transplantation.** No *AARS2* outcome data were retrieved.
- **β-alanine.** It inhibited AARS2 lactyltransferase activity and improved ovarian features in mice (PMID 40301335). This is preclinical only.
- **Gene, RNA and enzyme replacement therapy.** No *AARS2* clinical programme was found.

**Trials.** [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=AARS2&pageSize=20) searches found only observational studies; one results page was truncated.
- NCT04880356: ultra-rare neurological disease natural history, Milan. It lists AARS2-related LKENP as a keyword and is recruiting.
- NCT01793168: the CoRDS rare disease registry, which includes mitochondrial synthetase disorders and is recruiting.

**Pharmacogenomics.** No *AARS2*-specific guidance was found.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling), carrier testing of relatives, and prenatal or preimplantation testing once family variants are known (PMID 39480987).
- **Secondary:** early testing of siblings. This can inform cardiac monitoring and fertility planning, although earlier treatment has not been shown to change the course.
- **Tertiary:** EKG and echocardiography for cardiac disease; neurological, cognitive and psychiatric review every 6 to 12 months; ovarian assessment as needed (PMID 39480987).
- **Fertility:** early discussion of ovarian reserve and fertility options is reasonable for affected females. I found no outcome data.
- **Immunization, lifestyle, public health and drug prophylaxis:** no disease-specific measures exist. Routine vaccination is sensible general care.

---

## 14. Other species and natural disease

- **Natural disease:** none was found in companion animals, livestock or wildlife. OMIA was not searched directly.
- **Transmission:** not applicable. This is a genetic disorder with no zoonotic potential.
- **Orthologues ([Ensembl](https://rest.ensembl.org/homology/id/human/ENSG00000124608?content-type=application/json;type=orthologues;target_taxon=10090;format=condensed)), all one-to-one:**

| Species | Orthologue |
|---|---|
| NCBITaxon:9606 (Homo sapiens) | *AARS2*, NCBI Gene 57505 |
| NCBITaxon:10090 (Mus musculus) | *Aars2*, NCBI Gene 224805, MGI:2681839 |
| NCBITaxon:7955 (Danio rerio) | ENSDARG00000107385 |
| NCBITaxon:7227 (Drosophila melanogaster) | *AlaRS-m*, FBgn0028962 |

**Conservation.** Loss of function harms mouse survival and heart, and mouse and fly ovaries, which supports conserved mechanisms.

---

## 15. Model organisms

| Model | Key result | Match to human disease |
|---|---|---|
| Mouse knockout (IMPC) | Homozygotes: "preweaning lethality, complete penetrance" ([IMPC](https://www.mousephenotype.org/data/genes/MGI:2681839)) | Shows the gene is essential; too severe for later study |
| Mouse editing-domain knock-in | Embryonic lethality (PMID 29228266) | Shows proofreading is essential; no postnatal disease |
| Mouse adult cardiac knockout | "At day 28 after induction, 50% of Aars2 cKO mice died", with fibrosis and hypertrophy ([Zhang 2025, PMID 40371904](https://doi.org/10.7554/elife.99670)) | Good for the heart; complete loss in one cell type |
| Mouse cardiac *Pcbp1* knockout | Premature termination of *Aars2*, heart defects, postnatal lethality (PMID 42010330) | Models splice defects; *Pcbp1* loss also alters many other transcripts |
| Mouse R194C knock-in (human R199C) | Irregular cycles, reduced fecundity, faster primordial follicle loss (PMID 41832996) | Good for ovary; white matter disease not reported in the abstract |
| Mouse granulosa-cell overexpression | Accelerated follicle depletion (PMID 40301335) | Ovary only; artificial overexpression |
| *Drosophila AlaRS-m* knockdown | "decreased female fertility and a reduction in ovary size", with apoptosis ([Ma 2025, PMID 39853375](https://doi.org/10.1007/s00109-025-02516-1)) | Ovary; useful for screening |
| Yeast complementation | Separates null from hypomorphic alleles (PMID 31705293) | Variant testing only |
| Patient iPSCs (COXPD8) | Three lines from two patients and a related control ([van Helden 2021, PMID 34088003](https://doi.org/10.1016/j.scr.2021.102374)) | A resource; limited functional data |
| Patient-derived neural progenitors and neurons | Complex I, III and IV loss in neurons (PMID 37975900) | One patient; no isogenic control or myelin model |

**Main gap.** No existing model reproduces the white matter pathology, and no *AARS2* brain organoid has been reported (PMID 42650065).

---

## Evidence gaps and cautions for curation

1. **Small numbers and reporting bias.** Nearly all frequencies come from case reports and small series.
2. **Two datasets, one gene.** The neurological percentages should not be applied to MONDO:1060240 as a whole, because the 71-person dataset covers leukoencephalopathy cases.
3. **Ovarian failure:** use 82% of females rather than 100%.
4. **p.Arg592Trp:** do not label it as cardiac-only.
5. **Lactylation:** record it as an emerging hypothesis for ovarian disease, not as an established cause of leukodystrophy.
6. **Unavailable data:** prevalence, survival rates, quality-of-life scores, ICD and MeSH codes, and controlled treatment evidence.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 97 |
| Resolved | 91 |
| Unresolved (possible confabulation) | 6 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 91 |
| On topic | 51 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/nar/gkx1231` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.ymgmr.2021.100782` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1002/mdc3.12991` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1007/s10048-026-00934-y` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1093/hmg/ddy294` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.3390/genes17080872` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:25705216`: "carried by every patient with the cardiomyopathy phenotype"
  - closest text in source: "Furthermore, we show that the AARS2 cardiomyopathy mutation (R592W) is a common founder mutation and carried by all the identified patients with the severe infantile-onset phenotype"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s12311-019-01080-y`: "Neither shows evidence of leukoencephalopathy on MRI imaging"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1212/nxg.0000000000000135`: "present in all known female cases"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1093/nar/gkx1231`: "loss of the proofreading activity causes embryonic lethality in mice"
  - Reference did not resolve, so the quote could not be checked
- `DOI:10.1001/jamaneurol.2016.2229`: "In 1 patient, brain biopsy demonstrated axonal spheroids and pigmented microglia"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 113 |
| Resolved | 108 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 74 |
| Terms named correctly | 74 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:41075682` (3 mentions), reported as "Catania et al. 2025"
- `EXT_ID:27749956` (3 mentions), reported as "Lynch et al. 2016"
- `EXT_ID:24808023` (3 mentions), reported as "Dallabona et al. 2014"
- `MGI:2681839` (3 mentions)

108 of 113 terms resolved to a current term; the rest could not be looked up either way.