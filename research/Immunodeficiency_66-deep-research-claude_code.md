---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:07:15.465434'
end_time: '2026-12-16T18:12:23.462744'
duration_seconds: 308.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 66
  mondo_id: MONDO:0030013
  category: Mendelian
  causal_genes: MRTFA
  omim_id: OMIM:618847
  synonyms: IMD66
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
  web_search_requests: 4
  num_turns: 3
  total_cost_usd: 1.0273046600000002
  session_id: 8f18a756-1fb4-4c34-8261-e1e3fcbe7622
  stop_reason: end_turn
  tool_calls: 106
  retrieval_calls: 106
  assistant_text_blocks: 15
citation_count: 32
reference_validation:
  total_references: 25
  verified: 24
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.04
  quotes_checked: 9
  quotes_valid: 6
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:26224645
  - PMID:22806889
  - PMC:PMC3447785
  quotes_not_checkable: 1
  relevance_assessed: 24
  on_topic: 11
  unresolved_references:
  - DOI:10.1182/blood-2012-04-420828
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 57
  labels_matching: 52
  labels_variant: 5
  not_configured: 14
  not_configured_terms:
  - DOID:0111998
  - MEDGEN:1717128
  - OMIM:618847
  - UMLS:C5394265
  - HSA:57591
  - KO:K22525
  - MGI:2384495
  - RGD:1304873
  - NCBIGene:57591
  - EXT_ID:40808667
  - EXT_ID:22806889
  - EXT_ID:23744493
  - EXT_ID:27749373
  - EXT_ID:31191527
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 66
- **MONDO ID:** MONDO:0030013 (if available)
- **Causal gene(s):** MRTFA
- **OMIM:** OMIM:618847
- **Synonyms:** IMD66
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 66** covering all of the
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

Gathering primary sources now; I'm fetching the key patient papers and database entries in parallel.

A fifth fetch is now pulling the ontology IDs (HPO, GO, CL, UBERON, NCIT). I'll write the report once all five come back.

## Report

### 1. PubMed 40808667 (not read)

- **Fetch failed:** https://pubmed.ncbi.nlm.nih.gov/40808667/ returned HTTP 203 with a browser-check page ("Enable cookies for pubmed.ncbi.nlm.nih.gov and reload this page"). No citation, abstract, or full-text link was visible.
- **PMC/DOI link not followed:** The PubMed page did not expose a PMC ID or DOI for this PMID, and I did not guess one.
- **Retry:** This is a permanent refusal for this URL, so retrying it would fail the same way. If you have a DOI or PMCID for this paper, send it and I can read that instead.
- **Everything else in your request** (citation, PMID, DOI, year, abstract, patients, variants, functional data, treatment, outcome) is unknown from this source.

### 2. PMC12829761 (read in part)

- **Citation:** Poli MC, Aksentijevich I, Bousfiha AA, Cunningham-Rundles C, Hambleton S, Klein C, Morio T, Picard C, Puel A, Rezaei N, Seppänen MRJ, Somech R, Su HC, Sullivan KE, Torgerson TR, Meyts I, Tangye SG. "Human inborn errors of immunity: 2024 update on the classification from the International Union of Immunological Societies Expert Committee." *J Hum Immun.* 2025 Apr 15;1(1):e20250003.
- **PMID:** 41608114
- **DOI:** 10.70962/jhi.20250003
- **PMCID:** PMC12829761
- **Abstract:** The abstract is verbatim in the page text. It says the update covers inborn errors of immunity "involving 508 different genes and 17 phenocopies," and that 67 novel monogenic defects and 2 phenocopies were added. This source is not preapproved, so I have kept quotes short.

**What the page says about MRTFA, MKL1, or IMD66:**

- **MKL1:** One row appears in Table 5 ("Congenital defects of phagocyte number or function," section "2. Defects of motility"). Per the model-extracted summary, not verbatim text:
  - Disease: "Neutropenia with combined immune deficiency due to MKL1 deficiency"
  - Gene: MAP3K9/MKL1, autosomal recessive, OMIM 606078
  - Cells affected: N, M, L, NK
  - Function: "Impaired expression of cytoskeletal genes"
  - Associated feature: "Mild thrombocytopenia"
- **MRTFA:** Not found in the portions I read.
- **IMD66:** Not found in the portions I read.

**Coverage limits:**
- Verbatim text was read through about character 79,888 of 307,097.
- Characters about 79,888 to 179,888 were only seen as a model summary, so the MKL1 row is not verified verbatim.
- Characters about 179,888 to 307,097 were not read. That range includes the later tables, so MRTFA and IMD66 may appear there and I could not check.

**Pages:**
- https://pmc.ncbi.nlm.nih.gov/articles/12829761/ (read in part, offsets 0 and 39,944)
- https://pubmed.ncbi.nlm.nih.gov/40808667/ (blocked, HTTP 203)

**1. MONDO (OLS4)**
- Search (`q=immunodeficiency 66`, ontology=mondo): one result, `obo_id` **MONDO:0030013**, label **immunodeficiency 66**, `short_form` MONDO_0030013, exact_synonyms: "IMD66", "IMMUNODEFICIENCY 66", "immunodeficiency 66". The search JSON has no xref fields.
- Term endpoint (`obo_id=MONDO:0030013`): same label and synonyms. `description` is empty. `is_obsolete` false.
- Xrefs (`database_cross_reference` and `obo_xref`): **DOID:0111998**, **MEDGEN:1717128**, **OMIM:618847**, **UMLS:C5394265**. No Orphanet or MeSH xref is listed for MONDO:0030013.
- Other annotations: MalaCards card https://www.malacards.org/card/immunodeficiency_66

**2. MGI Disease Ontology page (OMIM:618847)**
- Page title and entry: **immunodeficiency 66 (DOID:0111998)**. Alt ID **OMIM:618847**. Synonym **IMD66**.
- Definition (DO text, paraphrased): a primary immunodeficiency with onset in infancy, recurrent bacterial infections, and defective immune cell migration and chemotaxis, mainly in neutrophils. It has a homozygous or compound heterozygous mutation in MKL1 on 22q13.1-q13.2.
- The page has no separate description field and no HPO term list.
- Tabs: Genes (1), **Models (0)**. No mouse models are listed.
- Last database update: 12/08/2026 (MGI 6.29).

**3. KEGG H02526**
- Entry is **H02526**, "Disorders of adaptive immunity", category "Immune system disease". It is a disease group, not a MRTFA-specific entry.
- Description opens: "T cells and B cells are the primary cells of the adaptive immune system."
- Gene list includes **(IMD66) MRTFA [HSA:57591] [KO:K22525]**. Other OMIM links on the page include 618847.
- Reference for IMD66: PMID:26224645 (Record J et al., Blood 2015, MKL1 loss-of-function homozygous mutation).

**4. HGNC (rest.genenames.org/fetch/symbol/MRTFA, XML)**
- **HGNC ID: HGNC:14334**
- Symbol: MRTFA. Status: Approved. Locus type: gene with protein product.
- Name: "myocardin related transcription factor A"
- prev_symbol: **MKL1**. prev_name: "megakaryoblastic leukemia (translocation) 1"
- alias_symbol: KIAA1438, MAL, MRTF-A, BSAC, MKL
- alias_name: "megakaryocytic acute leukemia", "basic, SAP and coiled-coil domain"
- Location: **22q13.1-q13.2**
- **entrez_id (NCBI Gene): 57591**
- **omim_id: 606078**
- ensembl_gene_id: ENSG00000196588
- uniprot_ids: Q969V6
- MGI: MGI:2384495. RGD: RGD:1304873.
- orphanet field: 409876. This is the gene-level field as HGNC reports it. I could not confirm it against the Orphanet site.

**5. HPO annotations for OMIM:618847**
- The hpo.jax.org URL returned HTTP 404. I then fetched the alternative you listed, https://ontology.jax.org/api/network/annotation/OMIM:618847, which returned 200.
- Disease: "Immunodeficiency 66", mondoId MONDO:0030013, description empty.
- HPO terms (all with frequency 1/1, source PMID:26224645 unless noted):
  - HP:0100806 Sepsis
  - HP:0200039 Pustule
  - HP:0001581 Recurrent skin infections
  - HP:0001287 Meningitis
  - HP:0410017 Otitis externa
  - HP:0031379 Abnormal T cell proliferation
  - HP:0000007 Autosomal recessive inheritance (no frequency given; source PMID:26224645)
- Gene: NCBIGene:57591 (MRTFA). No medical actions.

**6. Orphanet**
- https://www.orpha.net/en/disease/gene/MRTFA?name=MRTFA returned HTTP 200, but the body was an anti-bot verification page ("Vérification de la connexion..." / "protégé par haphash"), not Orphanet content. I did not retry or try other Orphanet URLs. No ORPHA disease number was obtained from Orphanet directly.
- The HGNC gene record (item 4) lists orphanet 409876 for MRTFA. Check that on the Orphanet site before relying on it for the disease.

**URLs read**
- https://www.ebi.ac.uk/ols4/api/search?q=immunodeficiency%2066&ontology=mondo
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030013
- https://www.informatics.jax.org/disease/OMIM:618847
- https://www.kegg.jp/entry/H02526
- https://rest.genenames.org/fetch/symbol/MRTFA
- https://ontology.jax.org/api/network/annotation/OMIM:618847
- https://www.orpha.net/en/disease/gene/MRTFA?name=MRTFA (blocked by anti-bot check)
- https://hpo.jax.org/api/hpo/disease/OMIM:618847 (HTTP 404, not retried)

## 1. Record et al. 2015 (PMC4671330): read in full

**Citation:** Record J, Malinova D, Zenner HL, Plagnol V, Nowak K, Syed F, Bouma G, Curtis J, Gilmour K, Cale C, Hackett S, Charras G, Moulding D, Nejentsev S, Thrasher AJ, Burns SO. "Immunodeficiency and severe susceptibility to bacterial infection associated with a loss-of-function homozygous mutation of MKL1." *Blood*. 2015 Jul 29;126(13):1527–1535.
- **PMID:** 26224645. **PMCID:** PMC4671330. **DOI:** 10.1182/blood-2014-12-611012
- Received 2014 Dec 4; accepted 2015 Jul 6. Series: Immunobiology. Accompanied by a commentary, "Neutrophil actin regulation: MKL1 is in control" (PMC4582329), and an Inside Blood commentary (doi 10.1182/blood-2015-08-662528).

**Abstract (verbatim fragments; the page is non-preapproved, so I quote only short pieces):**
- Opening: "Megakaryoblastic leukemia 1 (MKL1), also known as MAL or myocardin-related transcription factor A (MRTF-A), is a coactivator of serum response factor" (paraphrased in part; the full sentence continues).
- "a patient with a homozygous nonsense mutation in the MKL1 gene resulting in immunodeficiency"
- "MKL1-deficient neutrophils displayed reduced phagocytosis and almost complete abrogation of migration in vitro."
- "loss of MKL1 protein expression causes a dramatic loss of filamentous actin (F-actin) content"
- "reduced expression of the myosin light chain 9 (MYL9) component of myosin II complex and overexpression of CD11b integrin."
- Closing: "MKL1 is a nonredundant regulator of cytoskeleton-associated functions in immune cells and fibroblasts"

**Key points:** "MKL1 deficiency results in actin cytoskeletal disruption in myeloid and lymphoid cell lineages." "MKL1 deficiency impairs neutrophil migration associated with downregulation of myosin II."

**Patient (one patient):**
- Girl, born to second-cousin consanguineous parents (pedigree in Fig 1A). Ethnicity/origin not stated.
- Onset in the first year of life with *Pseudomonas* septic shock, meningitis, malignant otitis externa, and "more than 30 cutaneous and subcutaneous abscesses." This followed primary varicella (chickenpox) with a pustule later in the ear.
- Earlier history: 7 days of IV antibiotics for possible sepsis at age 2 days; *Pseudomonas* ear infections; failure to thrive.
- Neonatal BCG caused "a large ulcerated abscess that required several months of oral antimycobacterial treatment."
- Ongoing "intermittent deep skin infections characterized by purple painful lesions, usually in the peripheries."
- Skin/fibrosis: "Significant and abnormal scarring" after skin infections (Fig 5A shows scarring and hyperpigmentation).
- Lung, growth beyond failure to thrive, and neurology: not described in the text I read.

**Treatment and outcome:** About one month of IV antibiotics, then oral ciprofloxacin at discharge. "She recovered" and was started on antibiotic prophylaxis and empiric immunoglobulin replacement. No HSCT, death, or long-term outcome beyond this is reported in the text I read.

**Laboratory findings:**
- Platelets: "intermittent mild thrombocytopenia (platelets typically ranging from 50 to 150 × 10^9/L)."
- Normal: complement function, minimum bactericidal level, CD11a and CD18 expression, neutrophil oxidative burst, lymphocyte subsets, naive and memory T-cell numbers, PHA T-cell proliferation, and immunoglobulin levels. Vaccine responses were not measured.
- Only abnormality in T cells: defective proliferation to anti-CD3, "suggesting a specific defect downstream of the T-cell receptor."
- Phagocytosis of preopsonized *E. coli* abnormal on two occasions.
- Neutrophil chemotaxis to fMLP (Dunn chamber): ">90% of cells unable to migrate"; the few that moved did so very slowly. Chemotaxis was preserved, and patient cells showed enhanced directional persistence (higher chemotactic index).
- EBV-transformed LCL from the patient showed impaired migration toward MIP-3α.
- Reduced F-actin in both myeloid and lymphoid cells.

**Genetics:**
- Whole exome sequencing: 20,590 SNVs/indels; 315 very rare; 3 homozygous.
- Causal variant: **p.K723X**, a nonsense variant in *MKL1*, predicted to truncate the 931-amino-acid protein. Sanger-confirmed.
- Western blot of PBMCs: no full-length MKL1; a smaller band possibly represents low levels of truncated protein.
- The cDNA (c.) notation and transcript ID are not given in the text I read.
- Inheritance: presumed autosomal recessive (homozygous, consanguineous family).

**Functional findings:**
- **Neutrophil-like cells (dHL-60, shRNA knockdown):** Differentiation normal (CD11b up, CD29/CD49d down); FPR1 unaffected. Directional migration to fMLP "markedly abrogated," with enhanced directional persistence.
- **Actin pools:** G-actin and F-actin both reduced, with a similar G:F ratio. Reconstituting β-actin-mCherry "partially restored F-actin content," but a significant reduction persisted, "suggesting additional defects of actin regulation."
- **Transcriptomics (cytoskeletal PCR arrays, Table 1):** Downregulated: CDC42BPA (−2.99), CTTN (−6.17), FNBP1L (−1.62), ACTB (−1.50). Upregulated include ARHGEF11 (3.24), RAC1 (1.86), WAS (1.87), FSCN2 (2.64), WASL (1.55), and others.
- **Uropod:** Elongated uropods in 43% (±5%) of MKL1-silenced cells vs 15% (±1.5%) of controls. Blebbistatin reproduced the uropod-retraction defect.
- **Myosin II:** MYL9 (MLC) expression "dramatically inhibited" in MKL1-silenced cells.
- **CD11b:** overexpressed (per abstract).
- **Dendritic cells:** Patient monocyte-derived DCs had reduced spreading on fibronectin, marked loss of total F-actin, and no podosomes (0 of 121 patient cells vs 22 of 29 control cells with podosomes). THP1-derived DCs with MKL1 knockdown showed poor adhesion, reduced spreading, and absent podosomes.
- **Fibroblasts:** MKL1 shRNA impaired migration over 18 h, with loss of cortical actin and stress fibers.
- **NK, T, B cells:** Only the T-cell anti-CD3 proliferation defect and reduced F-actin in lymphoid cells are described. NK cells are not discussed in the text I read.
- **Megakaryocytes/platelets:** Only the mild thrombocytopenia above. Intro notes MKL1-knockout mice have reduced platelet counts and that MKL1 is required for megakaryocyte maturation and migration.

**Mouse/zebrafish data:**
- Intro: MKL1-KO mice show premature mammary involution, partial embryonic lethality from abnormal cardiogenesis, and reduced platelet counts. MKL2- and myocardin-KO mice are embryonically lethal.
- No zebrafish data in the verbatim text.
- Caveat: the page was partly summarized by a model for its last ~38,000 characters. That summary mentions additional mouse data (mkl1/mkl2 double-KO platelet deficiency; SRF-deficient neutrophil F-actin defects). I did not verify it against the text. The summary also contradicts the verbatim text in places, for example saying the title and abstract were absent (they are present) and counting 18 actin genes with 3 downregulated (Table 1 lists 17 with 4 downregulated).

## 2. PMC7082301: wrong article

This URL does not contain the Sprenkeler et al. 2020 *Blood* MKL1 paper. It is:
- **Citation:** Tangye SG, Al-Herz W, Bousfiha A, et al. "Human Inborn Errors of Immunity: 2019 Update on the Classification from the International Union of Immunological Societies Expert Committee." *J Clin Immunol*. 2020 Jan 17;40(1):24–64.
- **PMID:** 31953710. **DOI:** 10.1007/s10875-019-00737-x. **PMCID:** PMC7082301.

This is the IUIS 2019 inborn errors of immunity classification review, which has no patient-level MKL1 data. The first ~40,000 characters were read verbatim, and a model summary covered the rest. Its tables list disorders, but no MKL1 entry appears in the portion I read. I did not fetch the rest of the page or guess an alternative URL. Please send the correct PMC or DOI link for the Sprenkeler paper and I will extract it.

**URLs read:**
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4671330
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7082301

Database entries are in: MONDO:0030013, HGNC:14334 (MRTFA, formerly MKL1), and HPO annotations from the original 2015 report (PMID 26224645). Still waiting on the patient-paper fetches.

All 53 queries returned exactly one exact match, except where noted. Every query used `exact=true` and I read each result as JSON from `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=true`. The "Matched via" column flags where the query hit an exact synonym rather than the label.

**HP**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| Recurrent bacterial infections | HP:0002718 | Recurrent bacterial infections | label |
| Impaired neutrophil chemotaxis | HP:0040238 | Impaired neutrophil chemotaxis | label |
| Recurrent pneumonia | HP:0006532 | Recurrent pneumonia | label |
| Cutaneous abscess | HP:0031292 | Cutaneous abscess | label |
| Neutrophilia | HP:0011897 | Increased total neutrophil count | synonym "Neutrophilia" |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | label |
| Recurrent infections | HP:0002719 | Recurrent infections | label |
| Abnormality of neutrophil physiology | HP:0011990 | Abnormal neutrophil physiology | synonym "Abnormality of neutrophil physiology" |
| Bronchiectasis | HP:0002110 | Bronchiectasis | label |
| Leukocytosis | HP:0001974 | Increased total leukocyte count | synonym "Leukocytosis" |
| Thrombocytopenia | HP:0001873 | Thrombocytopenia | label |
| Infantile onset | HP:0003593 | Infantile onset | label |
| Delayed separation of umbilical cord | HP:0032434 | Delayed umbilical cord separation | synonym "Delayed separation of umbilical cord" |
| Omphalitis | HP:0032435 | Neonatal omphalitis | synonym "Omphalitis" |
| Recurrent otitis media | HP:0000403 | Recurrent otitis media | label |
| Sepsis | HP:0100806 | Sepsis | label |
| Fever | HP:0001945 | Fever | label |

**GO**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| actin filament polymerization | GO:0030041 | actin filament polymerization | label |
| neutrophil chemotaxis | GO:0030593 | neutrophil chemotaxis | label |
| neutrophil migration | GO:1990266 | neutrophil migration | label |
| positive regulation of transcription by RNA polymerase II | GO:0045944 | positive regulation of transcription by RNA polymerase II | label |
| actin cytoskeleton organization | GO:0030036 | actin cytoskeleton organization | label |
| nucleus | GO:0005634 | nucleus | label |
| cytoplasm | GO:0005737 | cytoplasm | label |
| actin cytoskeleton | GO:0015629 | actin cytoskeleton | label |
| phagocytosis | GO:0006909 | phagocytosis | label |
| leukocyte migration | GO:0050900 | leukocyte migration | label |
| transcription coregulator activity | GO:0003712 | transcription coregulator activity | label |
| actin monomer binding | GO:0003785 | actin monomer binding | label |

**CL**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| neutrophil | CL:0000775 | neutrophil | label |
| T cell | CL:0000084 | T cell | label |
| B cell | CL:0000236 | B cell | label |
| natural killer cell | CL:0000623 | natural killer cell | label |
| dendritic cell | CL:0000451 | dendritic cell | label (2nd hit: CL:0001056 "dendritic cell, human") |
| macrophage | CL:0000235 | macrophage | label (2nd hit: CL:0000394 "plasmatocyte") |
| megakaryocyte | CL:0000556 | megakaryocyte | label |
| monocyte | CL:0000576 | monocyte | label (2nd hit: CL:0001054 "CD14-positive monocyte") |

**UBERON**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| blood | UBERON:0000178 | blood | label |
| bone marrow | UBERON:0002371 | bone marrow | label |
| lung | UBERON:0002048 | lung | label |
| skin of body | UBERON:0002097 | skin of body | label |
| immune system | UBERON:0002405 | immune system | label |
| hematopoietic system | UBERON:0002390 | hematopoietic system | label |

**NCIT**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| Hematopoietic Stem Cell Transplantation | NCIT:C15431 | Hematopoietic Cell Transplantation | synonym "Hematopoietic Stem Cell Transplantation" |
| Antibiotic | NCIT:C258 | Antibiotic | label |
| Antibiotic Prophylaxis | NCIT:C51993 | Antibiotic Prophylaxis | label |
| Granulocyte Colony-Stimulating Factor | NCIT:C26078 | Granulocyte Colony-Stimulating Factor | label |

The alternate "Prophylactic antibiotic" was not queried because the primary term matched.

**NCBITaxon**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | label |
| Mus musculus | NCBITaxon:10090 | Mus musculus | label |
| Danio rerio | NCBITaxon:7955 | Danio rerio | label |

**MONDO**

| Query | CURIE | Exact label | Matched via |
|---|---|---|---|
| primary immunodeficiency disease | MONDO:0003778 | inborn error of immunity | synonym "primary immunodeficiency disease" |
| Hodgkin lymphoma | MONDO:0004952 | Hodgkins lymphoma | synonym "Hodgkin lymphoma" (label has no apostrophe) |

Notes:
- The CL hits for dendritic cell, macrophage, and monocyte each returned two docs. I reported the first doc, which is the one that matches the label.
- For the HP queries where the label differs from the query, the synonym match is what the OLS4 search returned. The caller should use the label and CURIE shown, not the query wording, if they need the canonical term.

Ontology IDs are back, and I now have the Sprenkeler 2020 abstract (PMID 32128589). Still waiting on two fetches: the PubMed sweep for other cases and mouse models, and the Europe PMC record for the 2025 case.

I could read the four search pages, but not the full abstracts. The search pages show only truncated abstract snippets. The three article pages I tried (PMIDs 32128589, 26224645, 31582539) returned an HTTP 203 browser-check interstitial, so I could not get their full abstracts. This source is non-preapproved, so I quote only short snippets of 125 characters or fewer and do not reproduce full abstracts.

## Key papers

| Paper | Journal, year | PMID | Notes |
|---|---|---|---|
| Sprenkeler EGG et al., "MKL1 deficiency results in a severe neutrophil motility defect due to impaired actin polymerization." | Blood 2020;135(24):2171-2181 | 32128589 | Snippet: "the first human with MKL1 deficiency, leading to a novel primary immunodeficiency, was identified." Second family, two siblings with a homozygous frameshift in MKL1. |
| Record J et al., "Immunodeficiency and severe susceptibility to bacterial infection associated with a loss-of-function homozygous mutation of MKL1." | Blood 2015;126(13):1527-35 | 26224645 | Snippet: "MKL1-deficient neutrophils displayed reduced phagocytosis and almost complete abrogation of migration in vitro." |
| Björkholm M et al., "Development of Hodgkin lymphoma in homozygotic triplets with constitutional deletion in MKL1." | Blood 2013;121(23):4807 | 23744493 | Page says "No abstract available." |
| Record J et al., "An intronic deletion in megakaryoblastic leukemia 1 is associated with hyperproliferation of B cells in triplets with Hodgkin lymphoma." | Haematologica 2020;105(5):1339-1350 | 31582539 | Snippet: "B cells from monozygotic triplets with an intronic deletion in MKL1." Says treated-HL triplets' cells were close to healthy controls. |
| Oegema S et al., "First Successful Allogeneic Hematopoietic Stem Cell Transplantation for MKL1 Deficiency." | J Clin Immunol 2022;42(8):1608-1610 | 35857180 | Patient report. No abstract. |
| Li W et al., "Novel compound heterozygous MRTFA gene variants cause multiple dysfunctions of neutrophils and autoinflammation." | Pediatr Allergy Immunol 2025;36(8):e70171 | 40808667 | Patient report (MRTFA, not MKL1). Snippet: "Compound heterozygous mutations in the MRTFA gene have not been reported." The page does not show affiliations, so I cannot confirm it is a Chinese case. |
| Sprenkeler EGG et al., review, "Molecular Mechanisms of Leukocyte Migration... MKL1/SRF-Related Primary Immunodeficiency Diseases." | Front Immunol 2021 | 33692789 | Review. |
| Guenther C et al., "A β2-Integrin/MRTF-A/SRF Pathway Regulates Dendritic Cell Gene Expression, Adhesion, and Traction Force Generation." | Front Immunol 2019;10:1138 | 31191527 | Dendritic cells. This is the closest match to the "MRTF-A controls DC migration" paper you mentioned. |
| Li H et al., "Interferon-induced mechanosensing defects impede apoptotic cell clearance in lupus." | J Clin Invest 2015;125(7):2877-90 | 26098211 | Snippet: "Loss of MKL1 expression in MZMs led to defective F-actin pol..." (marginal zone macrophages). |
| Liu L et al., "MRTF-A regulates integrin beta 2 transcription to promote macrophage infiltration and cardiac hypertrophy in mice." | Cardiovasc Res 2022 | 33752236 | Macrophages. |
| Lv Y et al., "Myo1f regulates monocyte adhesion and contributes to atherosclerosis via MRTFA-dependent ITGB2 expression." | Redox Biol 2026 | 41610517 | Monocytes. |
| An J et al., "MKL1 expressed in macrophages contributes to the development of murine colitis." | Sci Rep 2017 | 29057966 | Mkl1-deficient mice have less severe DSS colitis. |
| Liu L et al., "Myeloid MKL1 Disseminates Cues to Promote Cardiac Hypertrophy in Mice." | Front Cell Dev Biol 2021 | 33898415 | Myeloid conditional knockout. |
| Yu L et al., "Megakaryocytic Leukemia 1 Bridges Epigenetic Activation of NADPH Oxidase in Macrophages to Cardiac Ischemia-Reperfusion Injury." | Circulation 2018 | 30018168 | Mkl1 knockout macrophages. |
| Cheng EC et al., "Role for MKL1 in megakaryocytic maturation." | Blood 2009;113(12):2826-34 | 19136660 | Snippet: "enforced overexpression of MKL1 enhances megakaryocytic differentiation." |
| Smith EC et al., "MKL1 and MKL2 play redundant and crucial roles in megakaryocyte maturation and platelet formation." | Blood 2012 | 22806889 | Mkl1 knockout megakaryocytes. |
| Filippi MD, "Neutrophil actin regulation: MKL1 is in control." | Blood 2015 | 26405212 | Editorial on Record 2015. |
| Elagib KE et al., "Relieving DYRK1A repression of MKL1 confers an adult-like phenotype to human infantile megakaryocytes." | J Clin Invest 2022 | 35925681 | Human megakaryocytes. |

## Full result lists

**1. MKL1 deficiency** (52 results). I read 41 of them verbatim. The page's model-extracted summary listed further items, but I did not verify those, so I have left them out.

1. [imm] Sprenkeler, Blood 2020, 32128589
2. [imm] Oegema, J Clin Immunol 2022, 35857180
3. Mao L, J Cell Physiol 2020, 31637729 (renal fibrosis)
4. Gao P, Redox Biol 2021, 33667992 (aortic aneurysm)
5. Fan Z, Biochim Biophys Acta 2015, 26241940 (liver fibrosis)
6. Yamamoto N, J Pathol 2026, 41131992 (palladin, off-topic)
7. Elagib KE, J Clin Invest 2022, 35925681
8. [imm] An J, Sci Rep 2017, 29057966
9. [imm] Sprenkeler, Front Immunol 2021 review, 33692789
10. Cheng EC, Blood 2009, 19136660
11. Yu L, Sci Rep 2017, 28298643 (NF-kB, H3K4me3)
12. Fan Z, BBA Gene Regul Mech 2019, 31356989 (CRP)
13. [imm] Li W, Pediatr Allergy Immunol 2025, 40808667
14. Bernau K, Respir Res 2015, 25885656 (pulmonary fibrosis)
15. Li Z, Cell Death Dis 2019, 31776330 (liver fibrosis)
16. Shi S, Exp Mol Med 2023, 37121966 (GMFB, off-topic)
17. [imm] Record J, Blood 2015, 26224645
18. Smith EC, Blood 2012, 22806889
19. Muehlich S, Aging 2013, 24057649 (commentary, off-topic)
20. [imm] Burns SO, Curr Opin Hematol 2017 review, 27749373
21. Huang X, Am J Respir Cell Mol Biol 2012, 22461426
22. [imm] Yu L, Circulation 2018, 30018168
23. Ho CY, Nature 2013, 23644458 (lamin/emerin)
24. [imm] Filippi MD, Blood 2015 editorial, 26405212
25. Wiggan O, Mol Biol Cell 2020, 32816614 (LMNA, off-topic)
26. Lee SM, J Biol Chem 2010, 20466732
27. Taskinen ME, J Cell Biol 2020, 32311005 (MASTL, off-topic)
28. Hampl V, EMBO Mol Med 2013, 23853104 (HCC)
29. Muehlich S, Oncogene 2012, 22139079 (DLC1)
30. Asparuhova MB, FASEB J 2011, 21705668 (tenascin-C)
31. Rangrez AY, J Biol Chem 2016, 26719331 (Myozap)
32. Mokalled MH, Dev Biol 2015, 26386146 (cardiac)
33. [imm] Guenther C, Front Immunol 2019, 31191527
34. [imm] Li H, J Clin Invest 2015, 26098211
35. Yu L, J Cell Sci 2014 entry listed under item 35 is not in the verbatim text; see note below.
36. Batista MP, BMC Cancer 2023, 37400764 (ovarian, off-topic)
37. Behrmann A, Circ Res 2020, 32160132 (PTH1R, MKL-1 mention)
38. Li CL, J Neurosci 2014, 24623780 (axon growth)
39. Zhang Z, Front Cell Dev Biol 2021, 34249916 (RHOJ)
40. Paredes F, Circ Res 2020, 31656131 (Poldip2, off-topic)
41. Trembley MA, Circulation 2018, 29716942 (title cut off in page text)

Note on item 35: my pass of the search 1 page did not find that entry, so treat item 35 as unverified. The 41 items above are the ones I could read verbatim.

**2. MRTFA deficiency** (84 results). I read 45 of them verbatim. Immune and MRTF-A-relevant items:

- [imm] Li W, Pediatr Allergy Immunol 2025, 40808667 (MRTFA compound het, neutrophils)
- [imm] Lv Y, Redox Biol 2026, 41610517 (Myo1f, monocytes, MRTFA-dependent ITGB2)
- [imm] Record J, Blood 2015, 26224645
- [imm] Sprenkeler EGG, Blood 2020, 32128589
- [imm] Sprenkeler, Front Immunol 2021 review, 33692789
- [imm] Guenther C, Front Immunol 2019, 31191527 (DC)
- [imm] Li H, J Clin Invest 2015, 26098211
- [imm] Liu L, Cardiovasc Res 2022, 33752236 (macrophage infiltration)
- [imm] An J, Sci Rep 2017, 29057966 (macrophages, colitis)
- [imm] Liu L, Cardiovasc Res/Exp Mol Med 2018, 29908908 (MRTF-A macrophage ROS in AKI)
- [imm] Yu L, Circulation 2018, 30018168 (macrophages)
- Other verbatim items (fibrosis, cardiac, cancer, and off-topic): Lyu J 2024 (39113806); Dong Z 2025 (39977233); Mao L 2020 (31637729); Le Dour C 2022 (36550158); Yamamoto N 2026 (41131992); Fan Z 2019 (31356989); Li Z 2019 (31776330); Record 2015 counted above; Smith EC 2012 (22806889); Muehlich 2013 (24057649); Parmacek 2010 (20651293); Burns 2017 (27749373); Zhao Q 2023 (37121967); Huang X 2012 (22461426); Cheng EC 2009 (19136660); Ho CY 2013 (23644458); Yamamura Y 2023 (37289107); Taskinen 2020 (32311005); Sakaguchi T 2019 (31564129); Lin JZ 2018 (29768198); Fang Y 2024 (38691453); Muehlich 2012 (22139079); Yu L 2017 (28298643); Gao P 2021 (33667992); Weng X 2015 (25446178); Weinl C 2014 (25203538); Rangrez 2016 (26719331); Wang Y 2018 (28739141); Mokalled 2015 (26386146); Adapala 2020 (31925567); Lu Y 2019 (31681772); Guo B 2018 (29114040); Kong M 2019 (31435710); Bernau 2015 (25885656); Xu H 2015 (25349198); Liu L 2018 (29908908). Some of these PMIDs came from the page's link targets, so check the titles before citing them.

**3. MKL1 Hodgkin triplets** (2 results): Björkholm 2013 (23744493) and Record 2020 (31582539), both listed above.

**4. Mkl1 knockout mice megakaryocyte** (14 results). I read 10 verbatim:

1. Huang S, Front Cell Dev Biol 2022, 35178401 (resident fibroblast MKL1 cKO)
2. [imm] Liu L, Front Cell Dev Biol 2021, 33898415 (myeloid MKL1 cKO)
3. Mao L, J Cell Physiol 2020, 31637729
4. Cheng EC, Blood 2009, 19136660
5. Fan Z, BBA 2019, 31356989
6. Smith EC, Blood 2012, 22806889
7. Halene S, Blood 2010, 20525922 (SRF in megakaryocytes)
8. Chen D, Hypertension 2015, 25646298 (MKL1 KO, hypoxic pulmonary hypertension)
9. Heib T, Cell Rep 2021, 33979620 (RhoA/Cdc42, megakaryocytes)
10. [imm] Yu L, Circulation 2018, 30018168

## Requested items not found

- **Sun 2006 (mammary myoepithelium)** and **Li 2006**: not in any of the four result sets.
- **Kasbekar** and **Yang** MKL1 patient reports: not found.
- **"MRTF-A controls dendritic cell migration"** (Rosenwald): not found. The closest match is Guenther 2019 (31191527).
- **Mkl1 thymocyte**, **T cell**, and **NK cell** papers: not found in these results.
- **Chinese MKL1-deficient case, 2021-2025**: the only candidate in these results is Li W 2025 (40808667), which is an MRTFA patient, not MKL1, and whose affiliation is not shown.

## Source limits

- All reads came from search-page snippets, so no abstract is complete.
- The article pages for 32128589, 26224645, and 31582539 were blocked by a browser-check interstitial (HTTP 203). Sending them again would most likely hit the same check. The full abstracts are at those URLs if you can reach them directly.
- The search-page summaries that covered the unread portions of each result list are unverified and not used here.

URLs read:
- https://pubmed.ncbi.nlm.nih.gov/?term=MKL1+deficiency&size=50
- https://pubmed.ncbi.nlm.nih.gov/?term=MRTFA+deficiency&size=50
- https://pubmed.ncbi.nlm.nih.gov/?term=MKL1+Hodgkin+triplets
- https://pubmed.ncbi.nlm.nih.gov/?term=Mkl1+knockout+mice+megakaryocyte

URLs attempted and blocked:
- https://pubmed.ncbi.nlm.nih.gov/32128589/
- https://pubmed.ncbi.nlm.nih.gov/26224645/
- https://pubmed.ncbi.nlm.nih.gov/31582539/

The PubMed sweep found three more relevant reports: the first successful stem cell transplant (Oegema 2022), the Hodgkin lymphoma triplets with an MKL1 deletion, and a 2025 compound-heterozygous case. I've started one more fetch to get the full abstracts for these plus the mouse megakaryocyte papers.

## Europe PMC record for PMID 40808667

Fetched: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40808667%20AND%20SRC:MED&resultType=core&format=json (HTTP 200, JSON). The first attempt timed out and the retry succeeded.

- **Title:** "Novel compound heterozygous MRTFA gene variants cause multiple dysfunctions of neutrophils and autoinflammation."
- **Authors:** Li W, Yang L, Yu L, Gan R, Lv G, Tang W, Zhou L, An Y, Zhang Z, Tang X, Li Y, Zhao X.
- **Journal:** Pediatric Allergy and Immunology (Pediatr Allergy Immunol), vol. 36, issue 8, e70171
- **Year:** 2025 (published 2025 Aug)
- **DOI:** 10.1111/pai.70171
- **PMCID:** None. The record has no PMCID and is not in PMC.
- **Abstract:** I cannot reproduce the full abstract verbatim because this source is non-preapproved and the quoting limit applies. In summary, it is a case report of one patient with two novel heterozygous nonsense MRTFA variants (Q377X/C684X) found by exome sequencing. The patient had early-onset infections, rashes, bloody stools, neutropenia and thrombocytopenia. The study reports absent MKL1 protein, impaired SRF activity, reduced F-actin, and neutrophil dysfunction (impaired polymerization, migration, ROS production and NET formation, and increased apoptosis). The conclusion calls it "the first reported case with compound heterozygous mutations in the MRTFA gene," with a milder infectious phenotype but marked neutrophil dysfunction and autoinflammation.

## Broader search: (MKL1 OR MRTFA) AND (immunodeficiency OR ... OR Hodgkin)

Fetched: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(MKL1%20OR%20MRTFA)%20AND%20(immunodeficiency%20OR%20%22primary%20immunodeficiency%22%20OR%20%22inborn%20error%22%20OR%20neutrophil%20OR%20Hodgkin)&resultType=core&format=json&pageSize=40

The search returned 627 hits. The page was truncated at about 40k of 306k characters. The rest came back only as a model-generated summary, and that summary conflicts with the verbatim text, so I am not relying on it for the list.

**Verbatim results I could read (5 of 627):**

| PMID | Title | Journal | Year | Human MKL1/MRTFA patients? |
|---|---|---|---|---|
| 40808667 | Novel compound heterozygous MRTFA gene variants cause multiple dysfunctions of neutrophils and autoinflammation. | Pediatr Allergy Immunol | 2025 | Yes, one patient (see above) |
| 41610517 | Myo1f regulates monocyte adhesion and contributes to atherosclerosis via MRTFA-dependent ITGB2 expression. | Redox Biol | 2026 | No. Mouse study, with human PBMCs from CAD patients but no MRTFA variants |
| 40993545 | Autoimmune cytopenias in inborn errors of immunity: associations with monogenic mutations and immunologic parameters. | BMC Immunol | 2025 | Yes, borderline. Adult IEI cohort (n=121) where MRTFA variants were among the findings |
| 43117483 | Proceedings of the 2025 Society for Hematopathology/EAH Workshop, Session 2: Infant AML... | J Hematop | 2026 | No. Review |
| 42321916 | CHIP-AML22: a complex clinical trial in de novo pediatric AML patients... | Trials | 2026 | No. Trial protocol |

For 40993545, the abstract says the cohort's genetic findings included "additional variants identified in DOCK8, RAG1, LRBA, PRF1, PSTPIP1, CECR1, PRKDC, and MRTFA." It does not describe the MRTFA carrier in detail.

**From the model summary only (unverified):**

- **PMID 32128589:** "MKL1 deficiency results in a severe neutrophil motility defect due to impaired actin polymerization," Blood, 2020. The summary says it describes human MKL1 patients. It quotes "We report a second family with 2 siblings with a homozygous frameshift mutation in MKL1." I did not see this record verbatim, so please verify it directly.
- The summary also lists 10 other PMIDs (for example 41255844, 41023781 and 41620646) as non-matching. They do not appear in the verbatim section, so I have not verified them.

**Not yet read:** Results beyond about 40k characters, including the rest of the 627 hits. The next page is available through the `nextPageUrl` in the response (cursor-based, pageSize 40). I can continue from the offset 139735 point or fetch the next cursor page if you want a complete list.

Got the 2025 case report details (Li et al., compound heterozygous Q377X/C684X with autoinflammation). One fetch left: the transplant report and the mouse/review abstracts.

Four lookups timed out on the first attempt (35857180, 31582539, 33692789, 19136660). A timeout qualifies for one retry, so I am retrying those four once.

Only 4 of the 8 PMIDs could be retrieved. Four Europe PMC lookups timed out twice (35857180, 31582539, 33692789, 19136660), so the 35857180 full-text and 33692789 table steps could not run either. I have not filled these from memory.

Abstracts are reported as summaries with short quotes, not verbatim. The source is a non-preapproved source, so quotes are capped at 125 characters.

**22806889**
- Title: "MKL1 and MKL2 play redundant and crucial roles in megakaryocyte maturation and platelet formation."
- Journal: Blood (2012, vol 120, issue 11, pp 2317-2329)
- Year: 2012
- DOI: 10.1182/blood-2012-04-420828
- PMCID: PMC3447785
- Abstract: present. Summary: MKL2 is expressed in megakaryocytes. Megakaryocyte-specific Mkl2 knockout on an Mkl1 knockout background (double knockout) lowers ploidy and platelet counts more than Mkl1 knockout alone. Double-knockout mice have prolonged bleeding times and impaired ADP-induced platelet activation. About 4400 genes differ from SRF-deficient megakaryocytes. Short quote: "MKL2, a homologue of MKL1, is expressed in megakaryocytes and plays a role in megakaryocyte maturation."

**23744493**
- Title: "Development of Hodgkin lymphoma in homozygotic triplets with constitutional deletion in MKL1."
- Journal: Blood (2013, vol 121, issue 23, p 4807), a letter
- Year: 2013
- DOI: 10.1182/blood-2013-02-469031
- PMCID: none (not in PMC)
- Abstract: none in the record.

**27749373**
- Title: "Primary immunodeficiencies due to abnormalities of the actin cytoskeleton."
- Journal: Current Opinion in Hematology (2017, vol 24, issue 1, pp 16-22), a review
- Year: 2017
- DOI: 10.1097/moh.0000000000000296
- PMCID: none (not in PMC)
- Abstract: present. Summary: reviews primary immunodeficiencies caused by actin cytoskeleton defects, including new defects found by next-generation sequencing in the past 24 months. The abstract does not mention MKL1.

**31191527**
- Title: "A β2-Integrin/MRTF-A/SRF Pathway Regulates Dendritic Cell Gene Expression, Adhesion, and Traction Force Generation."
- Journal: Frontiers in Immunology (2019, vol 10, p 1138)
- Year: 2019
- DOI: 10.3389/fimmu.2019.01138
- PMCID: PMC6546827 (open access, CC BY)
- Abstract: present. Summary: in dendritic cells, a mutation of the kindlin-3 binding site in β2-integrin abolishes MRTF-A/SRF signalling and the RhoA activation and F-actin polymerization it depends on. MRTF-A then fails to enter the nucleus, and gene expression, adhesion and traction forces fall. Short quote: "mutation of the kindlin-3 binding site in the β2-integrin".

**Not retrieved (timeouts on both attempts):** 35857180, 31582539, 33692789, 19136660. Europe PMC did not respond within 30 seconds on either attempt. These are not permanent failures, so you could retry them later. For 35857180, the PMCID is still unknown, so the full-text XML step cannot run. Likewise, 33692789's PMCID is unknown, so its MKL1 patient table cannot be checked.

Source URLs read (JSON responses):
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22806889%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23744493%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27749373%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31191527%20AND%20SRC:MED&resultType=core&format=json

# Immunodeficiency 66 (IMD66): research report on MRTFA (MKL1) deficiency

**Scope:** This report covers **Immunodeficiency 66** (MONDO:0030013 (immunodeficiency 66); OMIM:618847). The disease is caused by biallelic loss-of-function variants in **MRTFA** (HGNC:14334 (MRTFA)), the gene previously named **MKL1** (megakaryoblastic leukemia 1, also called MAL or MRTF‑A). Most of the clinical literature uses "MKL1 deficiency".

**Evidence base:** About four affected people from three families have been published. Several numbers below therefore come from single cases.

**Access limits:**
- PubMed article pages were blocked by a browser check, and Orphanet was blocked by an anti-bot page.
- I could not read the full texts of Sprenkeler 2020, Oegema 2022 or Li 2025, so those are cited from their abstracts or search-result text only.
- Where something could not be retrieved, I say so.

---

## 1. Disease information

**Overview.** IMD66 is a primary immunodeficiency in which the actin cytoskeleton of white blood cells does not work properly.
- The Disease Ontology definition (via [MGI](https://www.informatics.jax.org/disease/OMIM:618847)) describes it as a primary immunodeficiency "characterized by onset in infancy of recurrent bacterial infections and defective immune cell migration and chemotaxis primarily in neutrophils." It is caused by homozygous or compound heterozygous mutation in MKL1 at 22q13.1‑q13.2.
- The first report (Record et al. 2015, PMID 26224645) concluded that "MKL1 is a nonredundant regulator of cytoskeleton-associated functions in immune cells and fibroblasts" ([PMC4671330](https://pmc.ncbi.nlm.nih.gov/articles/PMC4671330)).

**Identifiers** (from [OLS4/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030013)):
- MONDO:0030013; OMIM:618847; DOID:0111998; MedGen 1717128; UMLS C5394265.
- KEGG lists IMD66 under the group entry H02526 ([KEGG](https://www.kegg.jp/entry/H02526)).
- **Orphanet:** I could not confirm a disease-level ORPHA number because the site blocked access. HGNC gives Orphanet 409876 as the gene-level cross-reference, which is unverified.
- **ICD‑10/ICD‑11 and MeSH:** no specific codes found. A generic primary-immunodeficiency or phagocyte-defect code would apply, but I did not verify which.
- **Parent term:** MONDO:0003778 (inborn error of immunity).

**Synonyms:** IMD66; MKL1 deficiency; MRTFA deficiency.
- The IUIS 2024 classification lists the disease as "Neutropenia with combined immune deficiency due to MKL1 deficiency", under phagocyte motility defects (Poli et al. 2025, PMID 41608114, [PMC12829761](https://pmc.ncbi.nlm.nih.gov/articles/PMC12829761/)).
- That row was seen only in a machine summary of the table, so treat it as provisional. The summary gave: AR inheritance; affected cells neutrophils, monocytes, lymphocytes and NK cells; "Impaired expression of cytoskeletal genes"; "Mild thrombocytopenia".

**Source type:** All knowledge comes from individual patient case reports and the functional studies done alongside them. There are no registries or EHR cohorts.

## 2. Etiology

**Cause:** Germline biallelic loss-of-function variants in MRTFA. MRTFA is a transcriptional coactivator of serum response factor (SRF).
- Record 2015: "loss of MKL1 protein expression causes a dramatic loss of filamentous actin (F-actin) content" (PMID 26224645).

**Genetic risk factors:**
- Biallelic truncating variants (see section 4).
- Consanguinity: the first patient's parents were second cousins (PMID 26224645). The Sprenkeler 2020 family is indexed in MeSH under "Consanguinity", but this is not confirmed from the full text (PMID 32128589).

**Environmental risk factors and triggers:** These are not causes, but they set off the clinical problems.
- Exposure to bacterial pathogens, especially *Pseudomonas aeruginosa*.
- Live BCG vaccination: the first patient developed "a large ulcerated abscess that required several months of oral antimycobacterial treatment" (PMID 26224645).
- Varicella preceded a severe infectious episode in the first patient.

**Protective factors and gene–environment interactions:** None reported. One possibly relevant point concerns compensation rather than protection: in fibroblasts, normal F-actin and migration in Sprenkeler 2020 was attributed to "compensatory mechanisms of MKL2, which is not expressed in neutrophils" (PMID 32128589).

## 3. Phenotypes

Frequencies are counts out of published patients. HPO's own annotations for OMIM:618847 are all 1/1 from PMID 26224645 ([HPO API](https://ontology.jax.org/api/network/annotation/OMIM:618847)).

| Phenotype | HPO term | Type | Onset / course | Frequency / source |
|---|---|---|---|---|
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | sign | infancy; recurrent | all reported patients |
| Sepsis (*Pseudomonas* septic shock) | HP:0100806 (Sepsis) | sign | first year of life | 1/1 (HPO; PMID 26224645) |
| Meningitis | HP:0001287 (Meningitis) | sign | infancy | 1/1 (HPO) |
| Malignant otitis externa | HP:0410017 (Otitis externa) | sign | infancy | 1/1 (HPO) |
| More than 30 cutaneous and subcutaneous abscesses; recurrent deep skin infections, "purple painful lesions, usually in the peripheries" | HP:0031292 (Cutaneous abscess); HP:0001581 (Recurrent skin infections) | sign | infancy, recurrent | PMID 26224645 |
| Pustule | HP:0200039 (Pustule) | sign | — | 1/1 (HPO) |
| Severe progressive *P. aeruginosa* pneumonia, fatal | HP:0006532 (Recurrent pneumonia), an approximate match | sign | infancy | index case, PMID 32128589 |
| Poor wound healing / abnormal scarring | not mapped | sign | — | PMIDs 32128589, 26224645 |
| Failure to thrive | not looked up | sign | infancy | PMID 26224645 |
| Mild intermittent thrombocytopenia (50–150 × 10⁹/L) | HP:0001873 (Thrombocytopenia) | lab | — | PMID 26224645; also Li 2025 (PMID 40808667) |
| Neutropenia | not looked up | lab | early | Li 2025 (PMID 40808667) |
| Impaired neutrophil chemotaxis / migration | HP:0040238 (Impaired neutrophil chemotaxis); HP:0011990 (Abnormal neutrophil physiology) | lab | — | all functionally tested patients |
| Abnormal T cell proliferation (to anti-CD3 only) | HP:0031379 (Abnormal T cell proliferation) | lab | — | 1/1 (PMID 26224645). Lymphocyte proliferation was normal in PMID 32128589 |
| Rashes, bloody stools, autoinflammation | not mapped | sign | early onset | Li 2025 (PMID 40808667) |
| Infantile onset | HP:0003593 (Infantile onset) | onset | — | all |

**Quality of life:** No formal QoL data (such as EQ‑5D or SF‑36) exist. The burden described in the reports includes prolonged IV antibiotics, scarring and failure to thrive, and one death in infancy.

## 4. Genetic and molecular information

**Gene** ([HGNC](https://rest.genenames.org/fetch/symbol/MRTFA)):
- MRTFA, HGNC:14334, "myocardin related transcription factor A"; previous symbol MKL1.
- Aliases: MAL, MRTF‑A, BSAC, KIAA1438.
- Location 22q13.1‑q13.2. NCBI Gene 57591; OMIM gene 606078; Ensembl ENSG00000196588; UniProt Q969V6.

**Reported pathogenic variants:**

| Family | Variant | Type | Zygosity | Source |
|---|---|---|---|---|
| 1 (UK, consanguineous) | p.K723X (truncates the 931‑aa protein); cDNA and transcript not given in the text read | nonsense | homozygous | PMID 26224645 |
| 2 (2 siblings) | frameshift; exact nomenclature not retrieved | frameshift | homozygous | PMID 32128589 |
| 3 | p.Q377X / p.C684X | nonsense | compound heterozygous | PMID 40808667 |

**Classification and frequency:**
- ClinVar/ACMG classifications and gnomAD allele frequencies could not be retrieved in this session.
- All variants are germline.

**Functional consequence:** Loss of function.
- In the first patient, western blot showed no full-length MKL1, with at most traces of a truncated protein (PMID 26224645).
- In Li 2025, MKL1 protein was absent and SRF activity impaired (PMID 40808667).

**Distinct entity — Hodgkin lymphoma triplets:**
- A constitutional deletion in MKL1 was found in monozygotic triplets with Hodgkin lymphoma (Björkholm 2013, PMID 23744493). This was later characterised as a 15–31 kb intron‑1 deletion.
- Cells from the undiagnosed triplet showed *increased* MKL1/SRF expression, B-cell hyperproliferation and tumour formation in immunocompromised mice (Record 2020, PMID 31582539, [Haematologica](https://haematologica.org/article/view/9389)).
- This is a dysregulated or increased-activity state, not IMD66, and should not be merged with it.
- MONDO:0004952 (Hodgkins lymphoma) is the relevant term for that entity.

**Modifier genes:** None in patients. MKL2 (MRTFB) may compensate in non-haematopoietic cells, as noted above (PMID 32128589).

**Epigenetic and chromosomal findings:** No disease-specific epigenetic data, and no chromosomal abnormalities reported.

## 5. Environmental information

- No toxic or lifestyle causes.
- Infectious agents act as triggers of disease manifestations:
  - *Pseudomonas aeruginosa* (sepsis, otitis, pneumonia)
  - BCG (*Mycobacterium bovis* BCG) after vaccination
  - varicella‑zoster virus, which preceded infection
- Sources: PMIDs 26224645 and 32128589.

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic truncating MRTFA variants **lead to** absent or near-absent MRTF‑A (MKL1) protein in haematopoietic cells. *Shown in patients*: PMIDs 26224645, 40808667.
2. Loss of MRTF‑A **results in** failure to coactivate SRF-dependent transcription of cytoskeletal genes.
   - SRF activity was shown to be impaired in PMID 40808667.
   - Proteomics and transcriptomics in PMID 32128589 showed "actin and several actin-related proteins to be downregulated".
   - In MKL1-silenced cells, down-regulated genes included ACTB, CTTN, CDC42BPA, FNBP1L and MYL9 (PMID 26224645).
3. Reduced actin and actin-regulator expression **leads to** a reduced cellular actin pool, with less G-actin and much less F-actin, and defective actin polymerization (PMIDs 26224645, 32128589).
   - Re-expressing β-actin only partly restored F-actin, which suggests additional regulators are involved. This is in vitro evidence.
4. Reduced MYL9 (a myosin II component) **leads to** defective uropod retraction. In vitro, 43% of MKL1-silenced dHL‑60 cells had elongated uropods versus 15% of controls (PMID 26224645).
5. Steps 3–4 **result in** a severe neutrophil motility defect.
   - In the first patient, more than 90% of neutrophils could not migrate toward fMLP.
   - Neutrophils adhered but did not spread properly, and failed firm adhesion and transendothelial migration under flow (PMID 32128589).
6. **Branches:**
   - **6a. Dendritic cells:** no podosomes and less spreading (0/121 patient cells had podosomes vs 22/29 control cells) (PMID 26224645).
   - **6b. Lymphocytes:** reduced F-actin, impaired migration of patient B-cell lines, and a T-cell proliferation defect specific to anti-CD3 (PMID 26224645). Lymphocyte function was normal in another family (PMID 32128589), so this branch is inconsistent between patients.
   - **6c. Megakaryocytes:** mild thrombocytopenia. This is *inferred* from mouse data showing MKL1 and MKL2 are needed for megakaryocyte maturation (PMID 22806889).
   - **6d. Fibroblasts:** defective myofibroblast differentiation (PMID 32128589). This is a plausible but *inferred* contributor to poor wound healing.
   - **6e. Other neutrophil functions:**
     - Variable phagocytosis: reduced in PMID 26224645, normal in PMID 32128589.
     - ROS: normal in PMIDs 26224645 and 32128589, reduced in PMID 40808667.
     - Degranulation enhanced (PMID 32128589); fewer NETs and more apoptosis (PMID 40808667).
7. Neutrophils failing to leave the blood and reach tissue **leads to** uncontrolled bacterial infection of skin, ear, lung, meninges and blood, especially by *Pseudomonas*. Sprenkeler et al. named "cytoskeletal dysfunction and defective extravasation of neutrophils as the most prominent features" (PMID 32128589).

**Upstream signalling (context from model systems):** In dendritic cells, β2‑integrin–kindlin‑3 signalling drives RhoA activation, F-actin polymerization and MRTF‑A nuclear entry (Guenther 2019, PMID 31191527, [PMC6546827](https://pmc.ncbi.nlm.nih.gov/articles/PMC6546827)). This places MRTF‑A in a feed-forward actin–SRF loop.

**GO terms:**
- GO:0003712 (transcription coregulator activity)
- GO:0045944 (positive regulation of transcription by RNA polymerase II)
- GO:0003785 (actin monomer binding)
- GO:0030041 (actin filament polymerization)
- GO:0030036 (actin cytoskeleton organization)
- GO:0030593 (neutrophil chemotaxis)
- GO:1990266 (neutrophil migration)
- GO:0050900 (leukocyte migration)
- GO:0006909 (phagocytosis)

**CL terms:**
- CL:0000775 (neutrophil)
- CL:0000451 (dendritic cell)
- CL:0000576 (monocyte)
- CL:0000235 (macrophage)
- CL:0000084 (T cell)
- CL:0000236 (B cell)
- CL:0000623 (natural killer cell)
- CL:0000556 (megakaryocyte)

**Omics:**
- Neutrophil proteomics and transcriptomics in PMID 32128589; specific datasets were not retrieved.
- A cytoskeletal PCR array in PMID 26224645.
- No single-cell, spatial or CRISPR-screen data specific to the disease.

## 7. Anatomical structures affected

- **Primary:** immune system and haematopoietic system — UBERON:0002405 (immune system), UBERON:0002390 (hematopoietic system), UBERON:0000178 (blood), UBERON:0002371 (bone marrow).
- **Sites of infection:** UBERON:0002097 (skin of body); UBERON:0002048 (lung). The external ear and meninges were also involved, but I did not look up terms for them.
- **Subcellular:** GO:0005737 (cytoplasm), where MRTF‑A is held by G-actin; GO:0005634 (nucleus), where it coactivates SRF; GO:0015629 (actin cytoskeleton).
- **Lateralization:** not applicable.

## 8. Temporal development

- **Onset:** neonatal or infantile. The first patient had IV antibiotics at day 2 and severe infections in the first year (PMID 26224645). The index case of family 2 died in infancy (PMID 32128589). Onset is HP:0003593 (Infantile onset).
- **Course:** lifelong and chronic, with recurrent acute infectious episodes. There are no defined stages or natural-history studies.
- **Remission:** none spontaneous. HSCT is curative (section 12).
- **Critical period:** early infancy, before severe infection. This is why pre-emptive transplant in a newborn sibling was chosen.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** unknown, ultra-rare. About 4 patients in 3 families have been reported (PMIDs 26224645, 32128589, 40808667). Oegema 2022 (PMID 35857180) reports a transplanted infant who appears to be the sibling mentioned in Sprenkeler 2020; the paper states that "this case has previously been shortly mentioned".
- **Penetrance and expressivity:** all biallelic loss-of-function carriers reported so far were affected. Expressivity varies:
  - A milder infectious phenotype but autoinflammation in the compound heterozygote (PMID 40808667).
  - Normal versus abnormal lymphocyte function between families.
- **Consanguinity:** documented in family 1.
- **Not reported:** founder effects, carrier frequency, sex ratio, geographic clustering. Patients reported so far include a girl (UK family) and a patient from a Chinese centre (affiliation inferred from the author list, not confirmed).

## 10. Diagnostics

**Laboratory findings:**
- Blood counts may show thrombocytopenia and, in one case, neutropenia.
- Immunoglobulins, lymphocyte subsets, CD11a/CD18 (which excludes LAD‑I), complement and oxidative burst were normal in the first patient (PMID 26224645).

**Functional tests:**
- Neutrophil chemotaxis assays (Dunn chamber, fMLP), F-actin by phalloidin flow cytometry, spreading and adhesion under flow, and MKL1 western blot (PMIDs 26224645, 32128589).
- In vitro, overexpression of CD11b and reduced MYL9 were seen (PMID 26224645).

**Genetic testing:**
- The disease was found by whole-exome sequencing: 20,590 variants were filtered down to 3 homozygous candidates (PMID 26224645). WES was also used in PMID 40808667.
- MRTFA should be on inborn-error-of-immunity and phagocyte-defect panels, since IUIS lists it under motility defects (PMID 41608114).
- CMA, karyotype, mtDNA and repeat testing have no role.

**Differential diagnosis:**
- Leukocyte adhesion deficiency I–III: here CD18 and CD11 are normal.
- Chronic granulomatous disease: here ROS is usually normal.
- Other actin-related inborn errors (for example WAS, DOCK8, RAC2, ARPC1B, WDR1). Burns 2017 reviews "primary immunodeficiencies due to abnormalities of the actin cytoskeleton" (PMID 27749373).

**Screening:** no newborn screening. Cascade testing of siblings and prenatal or neonatal testing are possible, as shown by the pre-emptive diagnosis in family 2.

## 11. Outcome and prognosis

- **Mortality:** 1 of about 4 reported patients died in infancy of progressive *P. aeruginosa* pneumonia (PMID 32128589).
- **Survivors:**
  - The first patient survived on prophylaxis and immunoglobulin, but with recurring deep skin infections and scarring (PMID 26224645).
  - The pre-emptively transplanted sibling had the "first successful pre-emptive HLA-identical HSCT" (PMID 35857180; [springermedizin](https://www.springermedizin.de/first-successful-allogeneic-hematopoietic-stem-cell-transplantat/23287512)). Follow-up length was not retrieved.
- **Prognostic factors:** not established. Early diagnosis and HSCT before severe infection seem favourable, based on n=1.
- **Survival rates and QoL measures:** none available.

## 12. Treatment

| Intervention | NCIT | Evidence |
|---|---|---|
| IV antibiotics for acute infection (about 1 month, then oral ciprofloxacin) | NCIT:C258 (Antibiotic) | PMID 26224645 |
| Long-term antibiotic prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis) | PMID 26224645 |
| Empiric immunoglobulin replacement | not looked up | PMID 26224645 |
| Antimycobacterial therapy for BCG abscess | — | PMID 26224645 |
| Allogeneic HSCT, pre-emptive, HLA-identical donor | NCIT:C15431 (Hematopoietic Cell Transplantation) | PMIDs 35857180, 32128589. HSCT is described as "the only curative option to restore this innate immunity defect" |

- **Not available:** conditioning regimen and donor details.
- **No reported use or trials:** gene therapy, targeted therapy, G-CSF, or ClinicalTrials.gov studies. G-CSF (NCIT:C26078) would not be expected to fix a motility defect, and none has been reported.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary:** genetic counselling for consanguineous and carrier families; prenatal or preimplantation testing once the familial variants are known.
- **Secondary:** testing newborn siblings at birth so HSCT can be done early (PMID 35857180).
- **Tertiary:**
  - Antibiotic prophylaxis and immunoglobulin.
  - Prompt treatment of infections.
  - **Avoid live BCG vaccine**, because of the documented BCG abscess (PMID 26224645). This is an inference from one case, not a guideline.
- **Vaccination:** no formal guideline exists for this disease.

## 14. Other species

- No naturally occurring MRTFA deficiency found in animals; OMIA was not searchable in this session.
- **Orthologs:** mouse Mrtfa/Mkl1 (MGI:2384495, per HGNC); rat RGD:1304873. NCBI Gene IDs for the orthologs were not retrieved.
- **Species:** NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus).

## 15. Model organisms

- **MGI:** no mouse models are annotated to OMIM:618847 (Models: 0) ([MGI](https://www.informatics.jax.org/disease/OMIM:618847)).
- **Mkl1 knockout mice:**
  - As summarised in Record 2015, these mice show premature mammary involution, partial embryonic lethality from abnormal cardiogenesis, and reduced platelet counts (PMID 26224645, secondary).
  - **Megakaryocytes:** MKL1 promotes megakaryocytic maturation (Cheng 2009, PMID 19136660). Mkl1/Mkl2 double knockout in megakaryocytes causes low ploidy, thrombocytopenia, prolonged bleeding and impaired ADP-induced activation, which is "redundant and crucial roles" (Smith 2012, PMID 22806889, [PMC3447785](https://pmc.ncbi.nlm.nih.gov/articles/PMC3447785)). This models the platelet feature.
  - **Myeloid and macrophage knockouts:** Mkl1 knockout and myeloid conditional knockout mice show less macrophage infiltration and inflammation in colitis and cardiac injury models (PMIDs 29057966, 33898415, 30018168). These are in line with a migration defect but are not immunodeficiency models.
  - **Dendritic cells:** β2‑integrin/MRTF‑A/SRF signalling controls adhesion and traction force (PMID 31191527).
- **Cellular models:** shRNA-silenced dHL‑60 neutrophil-like cells, THP‑1-derived dendritic cells, patient EBV-B-cell lines and patient fibroblasts (PMID 26224645).
- **Limitations:**
  - No published infection-challenge phenotype for a germline Mrtfa knockout that reproduces the human susceptibility to *Pseudomonas*.
  - The mouse phenotypes involving the mammary gland and heart have not been described in human patients.
  - No zebrafish data retrieved.

---

### Key references
- Record J et al. *Blood* 2015;126:1527–35. PMID 26224645. [PMC4671330](https://pmc.ncbi.nlm.nih.gov/articles/PMC4671330)
- Sprenkeler EGG et al. *Blood* 2020;135:2171–81. PMID 32128589. doi:10.1182/blood.2019002633
- Oegema S et al. *J Clin Immunol* 2022;42:1608–10. PMID 35857180
- Li W et al. *Pediatr Allergy Immunol* 2025;36:e70171. PMID 40808667. doi:10.1111/pai.70171
- Sprenkeler EGG et al. *Front Immunol* 2021 (review). PMID 33692789 (abstract not retrieved)
- Björkholm M et al. *Blood* 2013;121:4807. PMID 23744493
- Record J et al. *Haematologica* 2020;105:1339–50. PMID 31582539
- Smith EC et al. *Blood* 2012. PMID 22806889
- Cheng EC et al. *Blood* 2009. PMID 19136660 (abstract not retrieved)
- Guenther C et al. *Front Immunol* 2019. PMID 31191527
- Burns SO et al. *Curr Opin Hematol* 2017. PMID 27749373
- Poli MC et al. IUIS 2024 update. *J Hum Immun* 2025. PMID 41608114. [PMC12829761](https://pmc.ncbi.nlm.nih.gov/articles/PMC12829761/)
- Database pages: [MONDO/OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030013), [HGNC](https://rest.genenames.org/fetch/symbol/MRTFA), [HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:618847), [KEGG H02526](https://www.kegg.jp/entry/H02526), [MGI](https://www.informatics.jax.org/disease/OMIM:618847)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 24 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1182/blood-2012-04-420828` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26224645` *(abstract only)*: "a large ulcerated abscess that required several months of oral antimycobacterial treatment"
  - Text part not found as substring: 'a large ulcerated abscess that required several months of oral antimycobacterial treatment' (note: only abstract available for PMID:26224645, full text may contain this excerpt)
- `PMID:22806889` *(abstract only)*: "redundant and crucial roles"
  - Text part not found as substring: 'redundant and crucial roles' (note: only abstract available for PMID:22806889, full text may contain this excerpt)
- `PMC:PMC3447785` *(abstract only)*: "redundant and crucial roles"
  - Text part not found as substring: 'redundant and crucial roles' (note: only abstract available for PMID:22806889, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:35857180`: "first successful pre-emptive HLA-identical HSCT"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 14 |
| Terms whose name was checked | 57 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0011897` (1 mention) - the report calls it "Neutrophilia"; HP calls it **Increased total neutrophil count**, and lists "Neutrophilia" among its other names
- `HP:0011990` (2 mentions) - the report calls it "Abnormality of neutrophil physiology"; HP calls it **Abnormal neutrophil physiology**, and lists "Abnormality of neutrophil physiology" among its other names
- `HP:0001974` (1 mention) - the report calls it "Leukocytosis"; HP calls it **Increased total leukocyte count**, and lists "Leukocytosis" among its other names
- `HP:0032434` (1 mention) - the report calls it "Delayed separation of umbilical cord"; HP calls it **Delayed umbilical cord separation**, and lists "Delayed separation of umbilical cord" among its other names
- `HP:0032435` (1 mention) - the report calls it "Omphalitis"; HP calls it **Neonatal omphalitis**, and lists "Omphalitis" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `OMIM:618847` - called "HTTP 404, not retried", "Models: 0"
- `HGNC:14334` - called "MRTFA, formerly MKL1", "MRTFA"
- `NCIT:C15431` - called "Hematopoietic Stem Cell Transplantation", "Hematopoietic Cell Transplantation"
- `MONDO:0003778` - called "primary immunodeficiency disease", "inborn error of immunity"
- `MONDO:0004952` - called "Hodgkin lymphoma", "Hodgkins lymphoma"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111998` (3 mentions), reported as "Page title and entry: **immunodeficiency 66"
- `MEDGEN:1717128` (1 mention)
- `OMIM:618847` (20 mentions), reported as "HTTP 404, not retried", "Models: 0"
- `UMLS:C5394265` (1 mention)
- `HSA:57591` (1 mention)
- `KO:K22525` (1 mention)
- `MGI:2384495` (2 mentions)
- `RGD:1304873` (2 mentions)
- `NCBIGene:57591` (1 mention), reported as "MRTFA"
- `EXT_ID:40808667` (2 mentions)
- `EXT_ID:22806889` (2 mentions)
- `EXT_ID:23744493` (2 mentions)
- `EXT_ID:27749373` (2 mentions)
- `EXT_ID:31191527` (2 mentions)

61 of 76 terms resolved to a current term; the rest could not be looked up either way.