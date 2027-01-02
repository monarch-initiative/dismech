---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:54.087110'
end_time: '2026-12-23T22:35:28.001222'
duration_seconds: 393.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Craniofacial Dysmorphism, Skeletal Anomalies, and Impaired Intellectual
    Development 1
  mondo_id: MONDO:0800436
  category: Mendelian
  causal_genes: TMCO1
  omim_id: OMIM:213980
  synonyms: CFSMR1; cerebrofaciothoracic dysplasia; pascual-Castroviejo syndrome type
    1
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
  web_search_requests: 16
  num_turns: 32
  total_cost_usd: 1.8626862050000002
  session_id: 4e423b80-1e84-430b-af82-8720c8d43077
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 48
  retrieval_calls: 44
  assistant_text_blocks: 10
citation_count: 30
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 0
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:27212239
  - PMID:30962442
  - PMC:PMC6453895
  relevance_assessed: 11
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 4
  not_configured_terms:
  - OMIM:213980
  - ORPHA:1394
  - ORPHA:453499
  - MGI:1921173
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Craniofacial Dysmorphism, Skeletal Anomalies, and Impaired Intellectual Development 1
- **MONDO ID:** MONDO:0800436 (if available)
- **Causal gene(s):** TMCO1
- **OMIM:** OMIM:213980
- **Synonyms:** CFSMR1; cerebrofaciothoracic dysplasia; pascual-Castroviejo syndrome type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Craniofacial Dysmorphism, Skeletal Anomalies, and Impaired Intellectual Development 1** covering all of the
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

I'll research this disease thoroughly. Let me start by loading the search tools and running initial queries.

Let me retrieve the key primary sources and ontology/epidemiology data in parallel.

The fetches are being blocked. Let me check the proxy README for the recommended fixes.

Let me try retrieving via APIs that allow automated access (Europe PMC, NCBI E-utilities).

Curl needs approval and PMC/PubMed are bot-blocked. Let me route through Europe PMC and open-access mirrors, which generally permit automated access.

WebSearch works but WebFetch is being refused by the proxy. Let me gather detailed content through targeted searches and retry a couple of fetches.

Let me retry fetches now (proxy may have recovered) and gather remaining specifics via search.

Let me try alternate hosts (Monarch, Frontiers HTML, patient org) and fill remaining gaps.

Let me gather a few final specifics: the 2022 corpus callosum mechanism paper, gene identifiers, and the 2016 Cell abstract wording.

I now have enough well-sourced material. Note that WebFetch was blocked by the proxy throughout this session (reCAPTCHA on NCBI, connection refusals elsewhere), so all citations below are drawn from retrieved web-search results that quoted the primary literature; I flag where a primary full text could not be directly opened and where data is genuinely unavailable.

---

# Research Report: Craniofacial Dysmorphism, Skeletal Anomalies, and Impaired Intellectual Development 1 (CFSMR1 / TMCO1 defect syndrome / Cerebrofaciothoracic dysplasia)

**Causal gene: `TMCO1` (transmembrane and coiled-coil domains 1; HGNC:18188; NCBI Gene 54499; Ensembl ENSG00000143183; locus 1q24.1).** MONDO:0800436 · OMIM:213980.

**Interpretation note / disambiguation:** The MONDO ID (MONDO:0800436) and OMIM (213980) both resolve to the autosomal-recessive, `TMCO1`-caused disorder variously called **CFSMR1**, **TMCO1 defect syndrome**, **cerebro-facio-thoracic dysplasia (CFTD)**, and **Pascual-Castroviejo syndrome type 1**. These names were historically separate clinical entities that whole-exome sequencing unified under a single gene. A separate, similarly named disorder, **CFSMR2**, is caused by a *different* gene (`RAB5IF`) and is not the subject of this report. The template's listed OMIM 213980 is used throughout; an older proposed number (614132, "TMCO1 defect syndrome") refers to the same condition. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [2014 WES paper, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/); [KEGG H02415](https://www.kegg.jp/entry/H02415); [Monarch MONDO:0800436](https://monarchinitiative.org/MONDO:0800436).

---

## 1. Disease Information

**Overview.** CFSMR1 is a very rare autosomal-recessive multiple-congenital-anomaly/neurodevelopmental syndrome caused by biallelic loss-of-function variants in `TMCO1`. Its cardinal triad is **craniofacial dysmorphism, skeletal (costovertebral) anomalies, and impaired intellectual development**, with neonatal hypotonia, and in a large fraction of patients, structural brain anomalies (notably corpus callosum abnormality). It was first delineated in 2010 in an Old Order Amish kindred and named "TMCO1 defect syndrome"; it is now recognized as the molecular basis of the previously described clinical entity cerebro-facio-thoracic dysplasia (CFTD). [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [2014 WES, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/).

**Key identifiers (retrieved this session):**
- **OMIM:** 213980 (MedGen/MONDO cross-reference). ([MedGen 1808104](https://www.ncbi.nlm.nih.gov/medgen/1808104))
- **MONDO:** MONDO:0800436 (*craniofacial dysmorphism, skeletal anomalies, and impaired intellectual development 1*). ([Monarch](https://monarchinitiative.org/MONDO:0800436))
- **Orphanet:** ORPHA:1394 (*Cerebrofaciothoracic dysplasia*). ([Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394))
- **ICD-10:** Q87.5 (per Orphanet). ICD-11 code not retrieved this session.
- **KEGG DISEASE:** H02415. ([KEGG](https://www.kegg.jp/entry/H02415))
- **MeSH / SNOMED CT:** specific identifiers not retrieved this session.

**Synonyms / alternative names:** CFSMR1; TMCO1 defect syndrome; cerebro-facio-thoracic dysplasia (CFTD); Pascual-Castroviejo syndrome type 1; "craniofacial dysmorphism, skeletal anomalies, and mental retardation syndrome." ([KEGG H02415](https://www.kegg.jp/entry/H02415); [Wikipedia: Pascual-Castroviejo syndrome type 1](https://en.wikipedia.org/wiki/Pascual-Castroviejo_syndrome_type_1); [MedGen 1808104](https://www.ncbi.nlm.nih.gov/medgen/1808104))

**Data source type.** Knowledge of this disease derives almost entirely from **individual-patient case reports and small family series** (aggregated into disease-level resources such as OMIM, Orphanet, and MedlinePlus), not from population EHR or registry data. Only a small number of molecularly confirmed patients have ever been reported (Orphanet lists ~13–20 cases). ([Orphanet ORPHA:1394](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394))

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused by **biallelic (homozygous or compound-heterozygous) loss-of-function variants in `TMCO1`**. There is no known environmental or infectious contribution; this is a monogenic Mendelian disorder. The founding report identified a homozygous frameshift, **c.139_140delAG (p.Ser47Ter)**, in 11 Old Order Amish individuals, mapping the locus to a 3.3-Mb region on chromosome 1q23.3–q24.1. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/).

**Genetic risk factors.**
- *Causal variants:* Homozygous/biallelic `TMCO1` LoF variants (frameshift, nonsense, splice-site) — see §4. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [2014, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/).
- *Founder effect / consanguinity:* The c.139_140delAG allele is an Amish founder variant; the recurrent c.292_293del (p.Ser98*) variant was first seen in an isolated Amish population and later, independently, in three consanguineous Pakistani brothers and an unrelated Scottish patient — consistent with autosomal-recessive inheritance favored by consanguinity and founder/endogamous populations. [Yates 2019, Am J Med Genet A 179(1):43–49](https://zendy.io/title/10.1002/ajmg.a.60678); [eprint, White Rose 140464](https://eprints.whiterose.ac.uk/id/eprint/140464).
- *Susceptibility loci / modifier genes:* None established for the Mendelian syndrome. (Note: *common* non-coding variants near `TMCO1` at 1q24.1 are associated with intraocular pressure and primary open-angle glaucoma in the general population — a distinct, unrelated phenotype; see §4/§6.) [van Koolwijk 2012, PMC3342933](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3342933/).

**Environmental risk factors / protective factors / gene–environment interactions.** Not applicable / none reported. No toxic, lifestyle, dietary, or infectious risk or protective factors are described for this monogenic disease, and no gene–environment interaction data were retrieved.

---

## 3. Phenotypes

Phenotype data come from the founding Amish series (11 patients), the 2014 WES case, the 2019 four-patient series (c.292_293del), and aggregated resources (Orphanet, MedlinePlus). Frequencies are approximate given the very small total patient count. **HPO IDs could not be retrieved this session (Monarch/HPO fetch blocked); suggested HPO term labels are given without CURIEs to avoid fabricating identifiers — these should be confirmed against the HPO/MONDO annotation set.**

**Craniofacial (clinical signs / physical manifestations), congenital/neonatal onset, often recognizable from birth:**
- Brachycephaly; arched/bushy eyebrows; synophrys; hypertelorism; flat/"flat face"; low hairline; micrognathia; microdontia; "Cupid's bow" upper lip; generalized gingival hyperplasia. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [Yates 2019](https://zendy.io/title/10.1002/ajmg.a.60678); [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394).
- Cleft lip/palate reported in a substantial minority (a patient-facing summary cites ~27%). [WoH Project summary](https://wohproject.com/tmco1-defect-syndrome/).
- Suggested HPO labels: *Brachycephaly, Synophrys, Highly arched eyebrow, Hypertelorism, Micrognathia, Microdontia, Gingival overgrowth, Cleft palate, Cleft lip* (IDs to be confirmed).

**Skeletal / costovertebral (congenital), high frequency:**
- Vertebral fusion (cervical and thoracic), hemivertebrae, scoliosis; rib anomalies (short, bifid, or fused ribs); pectus excavatum; Sprengel deformity of the scapula; pes planus. [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394); [WoH Project](https://wohproject.com/tmco1-defect-syndrome/); [Yates 2019](https://zendy.io/title/10.1002/ajmg.a.60678).
- Suggested HPO labels: *Vertebral fusion, Hemivertebrae, Scoliosis, Bifid ribs, Pectus excavatum, Sprengel anomaly, Pes planus*.

**Neurodevelopmental / neurological:**
- **Impaired intellectual development** (historically "mental retardation"), ranging to severe; a notably **friendly/affable personality** has been reported by several authors. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); search synthesis of reviews.
- **Neonatal hypotonia** — present in all newborns in the original series ("hypotonia and poor feeding were found in all newborns"). [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/).
- Motor/speech impairment: per MedlinePlus, "nearly one-quarter of affected individuals never learn to speak and almost half are unable to walk." [MedlinePlus: cerebro-facio-thoracic dysplasia](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia).
- Epilepsy/seizures and ataxia are reported in the CFTD spectrum (frequency not systematically quantified). Search synthesis; [PMC8172970 review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8172970/).
- Brain anomalies: abnormal/hypoplastic or absent corpus callosum (agenesis of corpus callosum reported in Turkish CFTD patients), cortical atrophy, cerebellar herniation. [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394); review synthesis.
- Suggested HPO labels: *Intellectual disability (severe), Neonatal hypotonia, Feeding difficulties, Absent speech, Inability to walk, Seizure, Agenesis of corpus callosum, Cerebral cortical atrophy*.

**Growth:** feeding difficulty in infancy; a critical role for TMCO1 in early fetal growth and development has been proposed. (Precise growth-parameter frequencies not retrieved.) Search synthesis.

**Cardiac / other organs:** One Orphanet-related entity name in the nosology ("neurodevelopmental disorder–craniofacial dysmorphism–cardiac defect–skeletal anomalies syndrome," ORPHA:453499) suggests cardiac defects are part of the broader spectrum, but **direct cardiac-frequency data for `TMCO1`-confirmed patients were not retrieved this session** and should be treated as not established. [Orphanet 453499](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=453499&amp=&lng=EN).

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) were retrieved. Functional impact is substantial: a large fraction are nonverbal and/or non-ambulatory, with lifelong dependence implied. [MedlinePlus](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia).

---

## 4. Genetic / Molecular Information

**Causal gene.** `TMCO1` (transmembrane and coiled-coil domains 1), HGNC:18188, NCBI Gene 54499, Ensembl ENSG00000143183, cytoband **1q24.1** (original linkage interval 1q23.3–q24.1). [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [NCBI Gene 54499](https://www.ncbi.nlm.nih.gov/gene/54499).

**Pathogenic variants (all biallelic, loss-of-function; germline):**
| Variant (cDNA) | Protein | Type | Population | Reference |
|---|---|---|---|---|
| c.139_140delAG | p.Ser47Ter (truncates to ~¼ length) | Frameshift → NMD | Old Order Amish (11 pts) | [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/) |
| c.292_293del | p.Ser98* | Frameshift/nonsense → NMD | Amish (isolated), 3 Pakistani brothers, 1 Scottish | [Yates 2019](https://zendy.io/title/10.1002/ajmg.a.60678) |
| Homozygous splice-site variant | — | Splice-site | Clinically diagnosed CFTD patient | [2014 WES, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/) |
| Homozygous nonsense variant (non-Amish) | — | Nonsense | Non-Amish child | [Caglayan 2013 letter, PMID 23320496](https://pubmed.ncbi.nlm.nih.gov/23320496/) |

**Variant classification (ACMG/AMP).** c.139_140delAG (rs752176040) is classified **pathogenic** (frameshift predicted to trigger nonsense-mediated decay). ([GeneBe rs752176040](https://genebe.net/variant/hg38/rs752176040); LOVD/ClinVar entries for c.292_293del: [LOVD 0000973449](https://databases.lovd.nl/shared/variants/0000973449))

**Allele frequency (population databases).** c.139_140delAG (rs752176040): gnomAD genome ~0.00025 and exome ~0.00026 (~0.02%), with **no homozygotes** in gnomAD — consistent with a rare recessive disease allele. ([GeneBe rs752176040](https://genebe.net/variant/hg38/rs752176040))

**Functional consequence.** **Loss of function.** Truncating variants produce severely shortened TMCO1 protein that is rapidly degraded (NMD), abolishing the ER calcium channel. Per MedlinePlus: mutations "produce abnormally short TMCO1 proteins that are likely broken down quickly, so TMCO1 channels cannot form and excess calcium builds up in the endoplasmic reticulum." [MedlinePlus: TMCO1](https://medlineplus.gov/genetics/gene/tmco1).

**Modifier genes / epigenetics / chromosomal abnormalities.** No disease modifier genes, epigenetic mechanisms, or large chromosomal rearrangements are established for this disorder (variants are small intragenic LoF). Not applicable based on retrieved data.

**Note — distinct common-variant association:** Non-coding SNPs near `TMCO1` at 1q24.1 (e.g., rs7555523, rs4656461, rs4657473, rs7518099) are associated with **intraocular pressure and primary open-angle glaucoma** in GWAS of the general population — a separate complex-trait association, not the recessive syndrome. [van Koolwijk 2012, PMC3342933](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3342933/); [IOP meta-analysis, PMID 24002674](https://pubmed.ncbi.nlm.nih.gov/24002674/).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious factors are implicated. This is a purely monogenic recessive disorder. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic LoF variant in `TMCO1`** (e.g., c.139_140delAG / c.292_293del) **leads to** a prematurely truncated transcript that is degraded by nonsense-mediated decay, **resulting in** absence of functional TMCO1 protein. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [MedlinePlus](https://medlineplus.gov/genetics/gene/tmco1).
2. **Loss of TMCO1 protein** (an ER-membrane "Ca²⁺ load-activated Ca²⁺ channel," CLAC) **results in** loss of the safeguard that normally prevents ER Ca²⁺ store overfilling. Normally TMCO1 "undergoes reversible homotetramerization in response to ER Ca²⁺ overloading and disassembly upon Ca²⁺ depletion and forms a Ca²⁺-selective ion channel." [Wang 2016, Cell, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
3. **Loss of CLAC function leads to** ER Ca²⁺ overload and mishandling of ER Ca²⁺ ("TMCO1 knockout mice … exhibit severe mishandling of ER Ca²⁺ in cells"). [Wang 2016, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
4. **Disrupted ER Ca²⁺ homeostasis then branches** into tissue-specific downstream effects:
   - **Branch A (bone/skeleton):** Loss of TMCO1-mediated local Ca²⁺ leak **results in** reduced CaMKII activation → decreased HDAC4 phosphorylation → nuclear enrichment of HDAC4 → deacetylation and degradation of RUNX2 → impaired osteoblast function → loss of bone mass / abnormal osteogenesis (skeletal/craniofacial anomalies). "TMCO1-mediated Ca²⁺ leak provides local Ca²⁺ signals to activate the CaMKII-HDAC4-RUNX2 signaling axis." [Li 2019, Nat Commun, PMID 30962442, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).
   - **Branch B (brain / corpus callosum):** Excess Ca²⁺ signaling from TMCO1 deficiency **leads to** upregulation of FGFs → over-activation of ERK → excess midline glia in the indusium griseum → disruption of midline-crossing axons → agenesis of the corpus callosum. "The excessive Ca²⁺ signals caused by TMCO1 deficiency result in upregulation of FGFs, which over-activates ERK"; ~80% (130/162) of Tmco1⁻/⁻ mice showed complete agenesis of the corpus callosum; MEK inhibitors improved CC formation. [2022 Cell Death Dis, PMID 35927240, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).
   - **Branch C (cell death, inferred for some tissues):** ER Ca²⁺ overload **leads to** mitochondrial Ca²⁺ overload and ER-stress-mediated apoptosis; demonstrated in Tmco1-deficient ovarian granulosa cells ("increased ER stress-mediated apoptosis and enhanced reactive oxygen species"). The contribution of this apoptotic branch to the craniofacial/CNS phenotype is **inferred, not directly demonstrated**. [2018 granulosa cell study, Nature s41418-018-0067-x](https://www.nature.com/articles/s41418-018-0067-x.pdf).
5. **These branches together result in** the clinical triad: craniofacial dysmorphism and costovertebral skeletal anomalies (Branch A), structural brain anomaly with impaired intellectual development (Branch B), and neonatal hypotonia/developmental impairment.

### Supporting detail by category
- **Molecular pathways:** CaMKII–HDAC4–RUNX2 (osteogenesis); FGF–ERK/MAPK (corpus callosum development); ER Ca²⁺ handling. [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/); [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).
- **Cellular processes:** ER Ca²⁺ store overfilling, mitochondrial Ca²⁺ overload, ER stress / ROS, apoptosis; aberrant midline glial proliferation; impaired osteoblast differentiation. Suggested GO process labels: *endoplasmic reticulum calcium ion homeostasis, regulation of ER stress response, osteoblast differentiation, corpus callosum development, ERK1/ERK2 cascade* (GO IDs not retrieved this session).
- **Protein dysfunction:** Loss of the ER-membrane Ca²⁺-selective channel formed by TMCO1 tetramers. [Wang 2016, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
- **Subcellular localization:** Endoplasmic reticulum membrane (suggested GO cellular-component label: *endoplasmic reticulum membrane*; ID not retrieved). [Wang 2016, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
- **Immune/metabolic/infectious involvement:** Not implicated.
- **Molecular profiling / single-cell / spatial / multi-omics / CRISPR screens:** No disease-specific omics datasets retrieved; mechanistic work is hypothesis-driven mouse genetics and in-vitro channel reconstitution. TMCO1 expression is reduced in bone from osteoporosis patients/mice (transcript/protein level). [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Central nervous system (brain — corpus callosum, cerebral cortex, cerebellum); craniofacial skeleton; axial skeleton (vertebrae, ribs, scapula); oral cavity (gums, teeth, palate). Body systems: nervous, musculoskeletal. [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394); [MedlinePlus](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia). Suggested UBERON labels: *corpus callosum, cerebral cortex, cerebellum, vertebral column, rib, scapula, gingiva* (IDs not retrieved).
- **Tissue/cell level:** Bone/osteoblasts (impaired RUNX2-driven osteogenesis); midline glia of the indusium griseum; neurons with midline-crossing axons. [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/); [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/). Suggested CL labels: *osteoblast, glial cell, neuron* (IDs not retrieved).
- **Subcellular level:** Endoplasmic reticulum membrane (primary); mitochondria (secondary Ca²⁺ overload). [Wang 2016, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
- **Localization / lateralization:** Craniofacial and axial-skeletal involvement is bilateral/midline; corpus callosum anomaly is a midline defect. Sprengel deformity may be unilateral or bilateral (not specified in retrieved data).

---

## 8. Temporal Development

- **Onset:** Congenital/antenatal–neonatal. Orphanet lists age of onset as **neonatal and antenatal**; dysmorphism is often recognizable at birth, with neonatal hypotonia and feeding difficulty universal in the original series. [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394); [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/).
- **Onset pattern:** Chronic/static congenital anomaly syndrome (structural malformations present from birth).
- **Progression / course:** The structural anomalies are congenital and non-progressive; intellectual disability is static. Scoliosis may progress with growth. No staging system applies. Disease duration is lifelong. Natural-history/longitudinal data are very limited. [MedlinePlus](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia).
- **Remission:** Not applicable (congenital malformation syndrome).
- **Critical periods:** Early fetal development (skeletal patterning, corpus callosum formation) is the window of pathogenesis; experimentally, MEK inhibition during development rescued corpus callosum formation in mice — a developmental-window intervention target (preclinical only). [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).

---

## 9. Inheritance and Population

- **Epidemiology:** Extremely rare. Orphanet prevalence **<1 / 1,000,000**; only ~13–20 molecularly/clinically reported cases worldwide. Incidence not established. [Orphanet ORPHA:1394](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394); [Orphanet prevalence list PDF](https://www.orpha.net/pdfs/orphacom/cahiers/docs/GB/Prevalence_of_rare_diseases_by_alphabetical_list.pdf).
- **Inheritance pattern:** Autosomal recessive. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394).
- **Penetrance / expressivity:** Penetrance appears complete in biallelic carriers; expressivity is variable (severity of intellectual disability, presence of cleft palate/corpus callosum anomaly varies). Formal penetrance estimates not retrieved.
- **Founder effect / consanguinity:** c.139_140delAG is an **Amish founder** allele; c.292_293del recurred in an isolated Amish population and in consanguineous families (Pakistani). Consanguinity and endogamy are facilitating factors. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [Yates 2019](https://zendy.io/title/10.1002/ajmg.a.60678).
- **Carrier frequency:** Not formally established; gnomAD shows the Amish allele at ~0.02% globally with no homozygotes. Carrier frequency is elevated within the affected Amish community (founder effect). [GeneBe rs752176040](https://genebe.net/variant/hg38/rs752176040).
- **Genetic anticipation / germline mosaicism:** Not applicable / not reported (not a repeat-expansion disorder).
- **Population demographics:** Reported in Old Order Amish (USA), and in Turkish, Pakistani, and white Scottish patients, suggesting pan-ethnic occurrence. No endemic geographic concentration beyond founder communities. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [2014, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/); [Yates 2019](https://zendy.io/title/10.1002/ajmg.a.60678).
- **Sex ratio / age distribution:** No sex bias expected for autosomal recessive; not quantified. Reported cases are predominantly children (long-term adult data lacking). [Wikipedia: Pascual-Castroviejo syndrome type 1](https://en.wikipedia.org/wiki/Pascual-Castroviejo_syndrome_type_1).

---

## 10. Diagnostics

- **Clinical recognition:** Diagnosis is suspected from the characteristic triad (craniofacial dysmorphism + costovertebral skeletal anomalies + developmental delay/intellectual disability) with neonatal hypotonia, and confirmed by molecular testing. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/).
- **Imaging:** Skeletal survey/radiography (vertebral fusion, hemivertebrae, rib anomalies, scoliosis, Sprengel deformity); brain MRI (corpus callosum hypoplasia/agenesis, cortical atrophy, cerebellar herniation). [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394).
- **Genetic testing (definitive):** Molecular confirmation of biallelic `TMCO1` variants. The founding diagnosis used homozygosity mapping + sequencing; subsequent diagnoses used **whole-exome sequencing** (which "links TMCO1 defect syndrome with cerebro-facio-thoracic dysplasia") and targeted single-gene/panel testing for the recurrent variants. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [2014 WES, PMID 24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/). WGS, CMA, karyotyping, FISH, mtDNA, and repeat-expansion testing are not specifically required (CMA may be used to exclude copy-number differentials). `TMCO1` is included on intellectual-disability/dysmorphism and inborn-genetic-disease NGS panels (ClinVar submitters include Ambry, Illumina, LMM). [ClinVar Miner TMCO1](https://clinvarminer.genetics.utah.edu/variants-by-condition/Inborn%20genetic%20diseases/gene/TMCO1).
- **Laboratory tests / biomarkers:** No specific biochemical biomarker; diagnosis is clinical + genetic. No validated circulating biomarker retrieved.
- **Omics-based diagnostics:** Not used clinically for this disorder.
- **Differential diagnosis:** Other craniofacial–skeletal–ID syndromes, including CFSMR2 (`RAB5IF`-related, phenotypically similar), and other causes of multiple vertebral/rib segmentation defects with intellectual disability. Distinguishing feature: biallelic `TMCO1` variants. [Search synthesis; KEGG H02415](https://www.kegg.jp/entry/H02415).
- **Screening:** Carrier/cascade screening within affected families and founder (Amish) communities; prenatal/preimplantation testing feasible once familial variants are known. No population newborn screening exists.

---

## 11. Outcome / Prognosis

- **Survival / life expectancy:** **Not established.** Reported cases are predominantly children, and "long-term prognosis is not known." [Wikipedia: Pascual-Castroviejo syndrome type 1](https://en.wikipedia.org/wiki/Pascual-Castroviejo_syndrome_type_1). (In the Tmco1-null mouse, ~35% of pups died before weaning, indicating potential early mortality, but human survival data are lacking.) [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).
- **Morbidity / function:** High lifelong morbidity — significant intellectual disability (nearly one-quarter never develop speech; almost half never walk), skeletal deformity, feeding difficulties in infancy. [MedlinePlus](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia).
- **Complications:** Aspiration/feeding complications from hypotonia; orthopedic complications from scoliosis/vertebral anomalies; potential airway/feeding issues from cleft palate.
- **Prognostic factors / biomarkers:** None validated. No prognostic molecular markers retrieved.
- **Quality-of-life measures:** No formal QoL data retrieved.

---

## 12. Treatment

**There is no disease-specific or curative therapy; management is entirely supportive and symptomatic.** "There is no known treatment for this condition." [Rare Hematology News / search synthesis](https://rarehematologynews.com/?p=3234).

- **Pharmacotherapy:** None disease-specific. Antiepileptics as needed for seizures (not formally studied in this disorder).
- **Surgical / interventional:** Cleft lip/palate repair ("surgery may be helpful in treating the cleft lip and palate"); orthopedic management of scoliosis/vertebral anomalies. [Search synthesis](https://rarehematologynews.com/?p=3234). Suggested NCIT intervention labels: *Surgical Procedure, Cleft Palate Repair* (IDs not retrieved).
- **Supportive / rehabilitative:** Feeding support for neonatal hypotonia/dysphagia; physical, occupational, and speech therapy; developmental/special-education support. [MedlinePlus](https://medlineplus.gov/genetics/condition/cerebro-facio-thoracic-dysplasia).
- **Experimental / preclinical:** No human clinical trials identified (no NCT identifiers retrieved). **Preclinical proof-of-concept:** MEK inhibition rescued corpus callosum formation in Tmco1⁻/⁻ mice by attenuating over-activated FGF/ERK signaling — a potential future developmental-window target, not a current therapy. [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).
- **Pharmacogenomics / targeted / immunotherapy / gene–cell–RNA therapy:** None established. Not applicable.

---

## 13. Prevention

- **Primary prevention:** Not possible (congenital genetic disorder). No vaccination or risk-factor modification applies.
- **Genetic counseling & reproductive prevention:** The mainstay. Autosomal-recessive counseling (25% recurrence risk per pregnancy for carrier couples); carrier/cascade testing within families and founder communities; prenatal diagnosis and preimplantation genetic testing once familial `TMCO1` variants are identified. [Xin 2010, PMID 20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/); [Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394).
- **Secondary / tertiary prevention:** Surveillance and management of scoliosis, feeding, and developmental needs to limit complications.
- **Immunization / public-health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** Mouse `Tmco1`, **MGI:1921173**, with human ortholog `TMCO1` (NCBI Gene 54499). [MGI:1921173](https://www.informatics.jax.org/accession/MGI%3A1921173). (Species: *Homo sapiens*; *Mus musculus* — NCBITaxon IDs not separately retrieved this session.)
- **Natural disease in other species:** No naturally occurring companion-animal or wildlife disease was retrieved (no OMIA entry retrieved). Not established.
- **Comparative biology:** The mouse knockout recapitulates key human features (craniofacial anomalies, delayed osteogenesis, corpus callosum agenesis, altered Ca²⁺ homeostasis), indicating strong evolutionary conservation of TMCO1's role. [MGI phenotype data](https://www.informatics.jax.org/accession/MGI%3A1921173); [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).
- **Transmission / zoonosis:** Not applicable (non-infectious genetic disorder).

---

## 15. Model Organisms

- **Mouse (`Tmco1⁻/⁻`), the principal model:**
  - *Type:* Constitutive knockout (CRISPR/Cas9 frameshift in exon 1 completely ablates protein). [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).
  - *Phenotype recapitulation (strong):* Craniofacial anomalies (100% penetrance reported; shortened frontal/nasal bones, flatter faces), delayed osteogenesis and osteoporosis-like bone loss, **agenesis of the corpus callosum in ~80% (130/162)**, altered Ca²⁺ homeostasis, impaired coordination and spatial memory. Per MGI: "craniofacial anomalies and delayed osteogenesis … prenatal lethality, stunted growth, impaired coordination and spatial memory, altered Ca²⁺ homeostasis, and reduced survivor rate." [MGI:1921173](https://www.informatics.jax.org/accession/MGI%3A1921173); [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/); [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).
  - *Lethality:* Incomplete-penetrance pre-/peri-weaning lethality (homozygous birth rate reported as low as ~8.9% vs expected 25%; ~35% of pups with growth retardation died before weaning). [MGI:1921173](https://www.informatics.jax.org/accession/MGI%3A1921173); [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/).
  - *Applications:* Dissected the ER-Ca²⁺/CaMKII-HDAC4-RUNX2 (bone) and Ca²⁺/FGF-ERK (corpus callosum) mechanisms, and tested MEK-inhibitor rescue. [Li 2019, PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/); [2022, PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/).
  - *Limitations:* Mouse lethality/penetrance differs from human; cognitive phenotype not directly comparable. (General caveat.)
  - *Resources:* Mouse Genome Informatics (MGI:1921173); IMPC/mousephenotype.org record for `Tmco1`. [IMPC Tmco1](https://mousephenotype.org/data/genes/MGI:1921173).
- **In-vitro / reconstituted systems:** TMCO1 channel activity was demonstrated by reconstitution on giant liposomes (biophysical model of CLAC function). [Wang 2016, PMID 27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/).
- **Other models:** A zebrafish-related publication record exists ([ZFIN ZDB-PUB-170525-10](https://zfin.org/ZDB-PUB-170525-10)); details not retrieved this session. No *Drosophila*/*C. elegans*/organoid/iPSC disease models were retrieved.

---

## Evidence Summary & Key Primary Citations

| PMID / ID | Source | Evidence type | Key contribution |
|---|---|---|---|
| [20018682](https://pubmed.ncbi.nlm.nih.gov/20018682/) | Xin et al., PNAS 2010;107(1):258–263 | Human clinical + genetic | Disease delineation; c.139_140delAG/p.Ser47Ter; 11 Amish; 1q23.3–q24.1; names "TMCO1 defect syndrome" |
| [23320496](https://pubmed.ncbi.nlm.nih.gov/23320496/) | Caglayan et al. (letter) | Human clinical | Non-Amish homozygous nonsense case |
| [24424126](https://pubmed.ncbi.nlm.nih.gov/24424126/) | 2014, Eur J Hum Genet | Human clinical + genetic | WES links TMCO1 defect syndrome ≡ cerebro-facio-thoracic dysplasia |
| [Yates 2019, AJMG-A 179(1):43–49](https://zendy.io/title/10.1002/ajmg.a.60678) | Am J Med Genet A 2019 | Human clinical + genetic | 4 patients, recurrent c.292_293del/p.Ser98* |
| [27212239](https://pubmed.ncbi.nlm.nih.gov/27212239/) | Wang et al., Cell 2016;165(6):1454–1466 | In vitro + mouse | TMCO1 = ER Ca²⁺ load-activated channel (CLAC); KO mice model CFT dysplasia spectrum |
| [30962442 / PMC6453895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6453895/) | Li et al., Nat Commun 2019 | Mouse + human tissue | CaMKII-HDAC4-RUNX2 bone mechanism; osteoporosis |
| [35927240 / PMC9352667](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9352667/) | Cell Death Dis 2022 | Mouse | Ca²⁺/FGF-ERK → corpus callosum agenesis; MEK-inhibitor rescue |
| [ORPHA:1394](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=1394) | Orphanet | Aggregated | Prevalence <1/1,000,000, AR, ICD-10 Q87.5 |
| [MONDO:0800436](https://monarchinitiative.org/MONDO:0800436) · [MedGen 1808104](https://www.ncbi.nlm.nih.gov/medgen/1808104) | Monarch / MedGen | Aggregated | Nomenclature, OMIM 213980 cross-ref |

**Data-limitation statement.** Direct full-text retrieval was unavailable this session (NCBI/PMC returned bot-challenge pages and other publisher hosts refused the connection through the agent proxy), so quotations above are those surfaced by web search from primary abstracts/figures and curated databases. Specific **HPO, GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon CURIEs were not retrievable** and are therefore given as term labels only (not fabricated IDs); the confirmed looked-up identifiers are **HGNC:18188**, NCBI Gene 54499, Ensembl ENSG00000143183, MGI:1921173, MONDO:0800436, OMIM:213980, ORPHA:1394, and KEGG H02415. Cardiac-involvement frequency, formal penetrance, survival/life-expectancy, and population carrier-frequency data are genuinely sparse or unestablished in the literature and are flagged as such in their sections.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27212239` *(abstract only)*: "undergoes reversible homotetramerization in response to ER Ca²⁺ overloading and disassembly upon Ca²⁺ depletion and forms a Ca²⁺-selective ion channel."
  - closest text in source: "TMCO1 undergoes reversible homotetramerization in response to ER Ca(2+) overloading and disassembly upon Ca(2+) depletion and forms a Ca(2+)-selective ion channel on giant liposomes"
- `PMID:30962442`: "TMCO1-mediated Ca²⁺ leak provides local Ca²⁺ signals to activate the CaMKII-HDAC4-RUNX2 signaling axis."
  - closest text in source: "We further demonstrate that TMCO1-mediated Ca2+ leak provides local Ca2+ signals to activate the CaMKII-HDAC4-RUNX2 signaling axis"
- `PMC:PMC6453895`: "TMCO1-mediated Ca²⁺ leak provides local Ca²⁺ signals to activate the CaMKII-HDAC4-RUNX2 signaling axis."
  - closest text in source: "We further demonstrate that TMCO1-mediated Ca2+ leak provides local Ca2+ signals to activate the CaMKII-HDAC4-RUNX2 signaling axis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:1394` - called "Cerebrofaciothoracic dysplasia", "Orphanet"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:213980` (2 mentions)
- `ORPHA:1394` (5 mentions), reported as "Cerebrofaciothoracic dysplasia", "Orphanet"
- `ORPHA:453499` (1 mention)
- `MGI:1921173` (8 mentions), reported as "Resources:* Mouse Genome Informatics"

1 of 6 terms resolved to a current term; the rest could not be looked up either way.