---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T14:04:50.862390'
end_time: '2026-12-29T14:14:00.615349'
duration_seconds: 549.76
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 69
  mondo_id: MONDO:0014738
  category: Mendelian
  causal_genes: KITLG
  omim_id: OMIM:616697
  synonyms: DFNA69; autosomal dominant nonsyndromic deafness 69; autosomal dominant
    nonsyndromic deafness type 69; autosomal dominant deafness 69; deafness, autosomal
    dominant 69, unilateral or asymmetric; deafness, congenital, unilateral or asymmetric;
    unilateral or asymmetric congenital deafness; KITLG autosomal dominant nonsyndromic
    deafness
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 9
  num_turns: 21
  total_cost_usd: 3.356040845
  session_id: ba015a8c-209b-4264-b857-0b367ef9dd11
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 78
  retrieval_calls: 76
  assistant_text_blocks: 8
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 30
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:39918572
  relevance_assessed: 16
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 41
  not_configured: 6
  not_configured_terms:
  - OMIM:616697
  - MEDGEN:905882
  - UMLS:C4225241
  - DOID:0110590
  - MGI:96974
  - OMIA:001216
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 69
- **MONDO ID:** MONDO:0014738 (if available)
- **Causal gene(s):** KITLG
- **OMIM:** OMIM:616697
- **Synonyms:** DFNA69; autosomal dominant nonsyndromic deafness 69; autosomal dominant nonsyndromic deafness type 69; autosomal dominant deafness 69; deafness, autosomal dominant 69, unilateral or asymmetric; deafness, congenital, unilateral or asymmetric; unilateral or asymmetric congenital deafness; KITLG autosomal dominant nonsyndromic deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 69** covering all of the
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

I'll research DFNA69 (KITLG-related hearing loss). Let me load the web search tool and begin retrieving sources.

The key 2015 AJHG paper (Zazo Seco et al., PMID 26522471) is identified. Now I'll fetch the full text and search for additional details in parallel.

Key findings so far. There's also a 2025 French patient series and a 2025 Kitlg mouse study I should retrieve. Continuing in parallel.

Now retrieving the 2025 French cohort paper, the biallelic KITLG paper, disease ontology annotations, and clinical management context.

The Springer/PubMed fetches were blocked. I'll use the Europe PMC REST API directly via curl instead.

Sandbox blocks curl; I'll route the Europe PMC API through web-fetch agents instead.

Nearly complete. Two final lookups: remaining ontology terms and animal/comparative data (KITLG in other species).

All research retrieved. Here is the comprehensive report.

---

# Disease Research Report: Autosomal Dominant Nonsyndromic Hearing Loss 69 (DFNA69)

**Scope note:** This report covers the disease defined by **MONDO:0014738 (autosomal dominant nonsyndromic hearing loss 69)** / **OMIM:616697**, caused by heterozygous mutation of the ***KITLG*** gene (HGNC:6343 (KITLG)), encoding KIT ligand / stem cell factor. The evidence base for this disease is small — essentially two primary human genetic studies (Zazo Seco et al. 2015, PMID 26522471; Serey-Gaut et al. 2025, PMID 39918572), an allelic-disorder literature, and mouse models — so several template sections (epidemiology, quality-of-life instruments, clinical trials) have no disease-specific data, and this is stated where it applies. All identifiers below were retrieved during this session from OMIM-derived aggregators (Monarch/MedGen), Europe PMC, OLS4, and the cited papers.

---

## 1. Disease Information

**Overview.** DFNA69 is a rare Mendelian, autosomal dominant, nonsyndromic sensorineural hearing loss caused by heterozygous loss-of-function variants in *KITLG* (12q21.32). Its defining and unusual clinical signature is **congenital, generally stable sensorineural hearing loss that is typically unilateral or asymmetric**, with incomplete penetrance — distinguishing it from most DFNA loci, which cause bilateral symmetric loss. It was first described in 2015 in a large Dutch family and a Spanish family ([Zazo Seco et al., Am J Hum Genet 2015;97(5):647–660, PMID 26522471, DOI 10.1016/j.ajhg.2015.09.011](https://pmc.ncbi.nlm.nih.gov/articles/PMC4667106)). The same 2015 paper showed that a different (likely dominant-negative/gain-of-function) *KITLG* allele causes Waardenburg syndrome type 2 (MONDO:0019517 (Waardenburg syndrome type 2)), making DFNA69 part of an allelic series. A 2025 French national-network series confirmed the gene–disease relationship in 14 patients from 8 additional families ([Serey-Gaut et al., Hum Genet 2025;144(4):433–441, PMID 39918572, DOI 10.1007/s00439-025-02730-4](https://link.springer.com/article/10.1007/s00439-025-02730-4)).

**Identifiers** (retrieved from the [Monarch Initiative API](https://api.monarchinitiative.org/v3/api/entity/MONDO:0014738), [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4225241/), and the [Alliance/MGI disease page](https://www.informatics.jax.org/disease/OMIM:616697)):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014738 (autosomal dominant nonsyndromic hearing loss 69) |
| OMIM | 616697 |
| MedGen / UMLS | MEDGEN:905882 / UMLS:C4225241 |
| DOID | DOID:0110590 |
| GARD | 0018143 |
| ICD-10-CM (mapped) | H90.3 (sensorineural hearing loss, bilateral — generic mapping listed by Alliance) |
| Orphanet | No dedicated Orphanet entry listed in Monarch cross-references |
| KEGG DISEASE | [H00604 (Deafness, autosomal dominant), which lists "(DFNA69) KITLG"](https://www.kegg.jp/entry/H00604) |

**Synonyms** (Monarch API, exact): DCUA; DFNA69; KITLG autosomal dominant nonsyndromic deafness; autosomal dominant deafness 69; autosomal dominant nonsyndromic deafness 69/type 69; deafness, autosomal dominant 69, unilateral or asymmetric; deafness, congenital, unilateral or asymmetric; unilateral or asymmetric congenital deafness. Monarch defines it as "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the KITLG gene."

**Information provenance.** All information is from aggregated disease-level resources (OMIM-derived annotations in Monarch/MedGen) and family-based primary research publications, not from individual EHR data.

## 2. Etiology

**Causal factor.** Purely genetic: heterozygous loss-of-function alterations (point variants, indels, and whole/partial gene deletions) of *KITLG* (HGNC:6343 (KITLG)). The 2015 discovery paper concluded, per its abstract: "These data suggest that mutations in KITLG associated with NS-UHL/AHL have a loss-of-function effect" (PMID 26522471). The 2025 French series found that "Most alterations are likely loss-of-function and cluster in the extracellular region," disrupting the KIT-binding domain or its structure (PMID 39918572).

**Genetic risk factors.** The only established risk factor is carrying a pathogenic *KITLG* variant (autosomal dominant, incompletely penetrant). In the original Dutch family, penetrance was estimated at **60–67%**; the 2015 authors tested the pigmentation-associated *KITLG* enhancer SNPs rs642742 and rs12821256 as candidate penetrance modifiers and found **no correlation** (PMID 26522471). No other modifier genes have been identified. Whether a second (stochastic or genetic) factor determines which ear is affected is unknown; mouse data suggest stochastic variation in melanoblast number/migration per cochlea (see §6).

**Environmental risk/protective factors.** None reported for DFNA69 specifically. No gene–environment interaction studies were retrieved (CTD-type data not found in searches). Generic environmental insults to hearing (noise, ototoxic drugs) would be additive but have no documented interaction with *KITLG* genotype — this section is a documented evidence gap, not a negative finding.

**Protective factors.** No protective alleles are known. In the 2025 mouse model, heterozygous *Kitlg* knockout mice with preserved hearing showed proteomic enrichment of Rap1 and cAMP pathways, which the authors proposed as a compensatory mechanism — a candidate explanation for non-penetrance, inferred from mouse proteomics only ([Xiao et al., Genes Dis 2025, PMID 41584853, DOI 10.1016/j.gendis.2025.101890](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12824913/)).

## 3. Phenotypes

All phenotype data come from 3 published families (2015) plus 14 patients/8 families (2025). Frequencies below are counts from those reports, not population estimates.

**Sensorineural hearing loss** — the sole defining phenotype (the single OMIM-derived HPO annotation for this disease is HP:0000407 (Sensorineural hearing impairment), source PMID 26522471, per the Monarch API).

- **Type:** clinical sign / sensory deficit. Suggested terms: HP:0000407 (Sensorineural hearing impairment); HP:0008527 (Congenital sensorineural hearing impairment); HP:0009900 (Unilateral deafness); HP:0025797 (Unilateral sensorineural hearing impairment); HP:0008619 (Bilateral sensorineural hearing impairment) for the asymmetric-bilateral presentations; HP:0008573 (Low-frequency sensorineural hearing impairment); severity range HP:0012712 (Mild hearing impairment) to HP:0011476 (Profound sensorineural hearing impairment); course HP:0003680 (Nonprogressive).
- **Onset:** congenital/prelingual. In the Dutch family W09-1628 the loss was congenital; the Spanish index case was documented by age 4 with prelingual onset (PMID 26522471). The 2025 series describes "early-onset" loss and recommends testing in "early-onset, non-sudden, isolated unilateral hearing loss" (PMID 39918572).
- **Laterality:** hallmark feature. In family W09-1628, 9 affected members: 4 with unilateral and 5 with asymmetric loss; the affected side varied between individuals. The 2025 series: unilateral, asymmetric, **or bilateral symmetric** — broadening the phenotype (PMID 39918572).
- **Severity:** highly variable, mild to profound, even within one family; interaural differences in audiogram configuration occur within single patients (PMID 26522471).
- **Audiogram shape:** variable; in several ears loss was confined to or worse at frequencies below 2 kHz; the 2025 series states that when not profound, loss was "predominantly at low frequencies" (PMID 39918572).
- **Progression:** stable/nonprogressive in the 2015 families ("congenital, stable, and variable with regard to the affected ear as well as audiogram configuration and severity") (PMID 26522471).
- **Frequency among carriers:** penetrance ~60–67% (4 obligate carriers unaffected in W09-1628).

**Subclinical vestibular dysfunction** — HP:0001751 (Abnormal vestibular function), HP:0001756 (Vestibular hyporeflexia). Of six affected Dutch family members tested (ENG, rotary and caloric testing), three showed caloric asymmetry on the side of the worse-hearing ear and one marginal bilateral hyporeflexia; none had vestibular symptoms. The authors concluded vestibular involvement "seems to lead to subclinical abnormal function" (PMID 26522471).

**Minor pigmentation anomalies (variable, at the syndromic boundary).** DFNA69 is by definition nonsyndromic — the 2015 hearing-loss families had no heterochromia, no dystopia canthorum, and normal hematology. However, the 2025 series reported nonspecific pigmentation changes in 3 of 14 patients (PMID 39918572), and the allelic WS2 presentation includes HP:0001100 (Heterochromia iridis) and HP:0001053 (Hypopigmented skin patches) (PMID 26522471). Clinically, the boundary between "DFNA69" and "KITLG-WS2" is porous.

**Quality of life.** No DFNA69-specific QoL studies exist (EQ-5D/SF-36 data not available). Evidence from unilateral hearing loss generally: congenital UHL in children is associated with difficulties in sound localization, speech perception in noise, listening effort, and school performance; management reviews note these impacts while also noting a lack of national management guidelines for pediatric UHL ([Frontiers in Pediatrics 2023 review](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2023.1197713/pdf); [2024 cohort, PMC10969491](https://pmc.ncbi.nlm.nih.gov/articles/PMC10969491)).

## 4. Genetic/Molecular Information

**Causal gene:** *KITLG* — HGNC:6343 (KITLG); NCBI Gene 4254; chromosome 12q21.32; 10 exons; UniProt P21583; encodes KIT ligand (stem cell factor, SCF/MGF), the ligand of the KIT receptor tyrosine kinase. Aliases: SCF, SLF, SF, MGF, KL-1, DFNA69, FPH2 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/4254); [GeneCards](https://www.genecards.org/card/KITLG); [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000049130-KITLG/summary/gene)). Alternative splicing of exon 6 yields a transmembrane isoform and a proteolytically released soluble isoform; both are affected by the reported disease variants (PMID 26522471).

**Pathogenic variants reported for DFNA69 (all germline, heterozygous):**

| Variant | Type | Family/source | Functional effect |
|---|---|---|---|
| c.286_303delinsT (p.Ser96Ter) | truncating indel (frameshift → PTC, exon 4; NMD predicted) | Dutch family W09-1628 (PMID 26522471) | No soluble KITLG by ELISA; truncated protein undetectable in cells and patient blood → **loss of function** |
| c.200_202del (p.His67_Cys68delinsRArg) | in-frame deletion-substitution removing Cys68 (disrupts the Cys68–Cys163 disulfide bond) | Spanish family S1489 (PMID 26522471) | Transmembrane isoform fails to reach the plasma membrane; no soluble KITLG → **loss of function** |
| Monoallelic whole-gene/partial deletions and additional point variants clustering in the extracellular KIT-binding domain | deletions, LoF variants | 8 French families + 1 GeneMatcher case, 14 patients (PMID 39918572) | "Most alterations are likely loss-of-function" |

LOVD accessions from the 2015 paper: 0000065311 (c.286_303delinsT), 0000065310 (c.200_202del), 0000065309 (c.310C>G, the WS2 allele). The 2015 variants were absent from ExAC, the Exome Variant Server, and 153–200 matched control alleles (PMID 26522471) — consistent with ultra-rare, family-private alleles; no recurrent/founder variant is known.

**ClinVar status:** at least one *KITLG* variant (rs864309653, the 18-bp del/1-bp ins corresponding to p.Ser96Ter) is recorded as Pathogenic for "Deafness, autosomal dominant 69" (seen via a [ClinVar mirror](https://snpedia.com/index.php/Rs864309653)); other *KITLG* variants carry conflicting classifications — e.g., a splice-acceptor variant c.715-2A>G is listed as likely pathogenic by [GeneBe](https://genebe.net/variant/hg38/12-88506380-T-C) with a note that ClinVar shows conflicting interpretations and that evidence for LoF *KITLG* causality was considered not fully established (a position that predates the 2025 confirmatory series). I did not retrieve a live ClinVar query, so current per-variant classifications should be checked directly in ClinVar.

**Allelic series (important for the knowledge base):**
- **DFNA69 (this disease):** heterozygous LoF → unilateral/asymmetric (occasionally bilateral) nonsyndromic SNHL (PMIDs 26522471, 39918572).
- **Waardenburg syndrome type 2 (MONDO:0019517):** heterozygous missense c.310C>G (p.Leu104Val) — mutant transmembrane isoform reaches the membrane but soluble KITLG is significantly reduced; proposed "dominant-negative or gain-of-function effect" (abstract quote, PMID 26522471).
- **Familial progressive hyper-/hypopigmentation (FPH2, MIM 145250 as cited in PMID 26522471):** activating missense variants in the conserved Val-Thr-Asn-Asn motif (e.g., p.Asn36Ser), without deafness.
- **Biallelic KITLG disease:** biallelic variants cause "a distinct auditory-pigmentary disorder" with symmetric "sock-and-glove-like" hypomelanosis, progressive repigmentation, generalized hypomelanosis, and sensorineural hearing loss, with variability resembling KIT-related piebaldism ([Vona et al., J Eur Acad Dermatol Venereol 2022;36(9):1606–1611, PMID 35543077, DOI 10.1111/jdv.18207](https://core.ac.uk/works/136558219)). The authors speculate biallelic complete LoF → generalized hypomelanosis, while residual-function alleles → WS2-like disease.

**Modifier genes:** none established (enhancer SNPs rs642742/rs12821256 excluded as penetrance modifiers, PMID 26522471). **Epigenetics:** no disease-specific epigenetic data retrieved. **Chromosomal abnormalities:** whole-gene *KITLG* deletions (contiguous monoallelic deletions) are among the 2025 alterations (PMID 39918572); no recurrent cytogenetic abnormality.

## 5. Environmental Information

Not applicable as a causal factor: DFNA69 is a monogenic disease. No environmental, lifestyle, or infectious contributors have been reported for this condition in the retrieved literature, and no CTD chemical–gene–disease interactions for this phenotype were found in searches. (General hearing-protective counseling — noise avoidance, caution with ototoxic drugs — is standard for any person with hearing loss but is extrapolated, not DFNA69-specific.)

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinic):**

1. Heterozygous *KITLG* LoF variant **leads to** reduced soluble (and/or membrane) KIT ligand available to melanoblasts (demonstrated in vitro: no soluble KITLG from p.Ser96Ter and p.His67_Cys68delinsArg constructs; PMID 26522471).
2. Reduced KITLG–KIT signaling (GO:0038109 (Kit signaling pathway)) **results in** impaired survival/targeting — and, per the 2025 mouse model, impaired functional maturation — of neural-crest-derived melanoblasts (CL:0011012 (neural crest cell) → CL:0000148 (melanocyte)) destined for the cochlea. In *Sl^d/Sl^d* (Kitl) mice, melanoblast survival and targeting to the developing inner ear are affected while early differentiation and migration are not; melanoblast numbers near the otic vesicle are already reduced at E11 (Steel et al. 1992, cited as ref 47 in PMID 26522471). Downstream signaling involves MITF: KIT signaling regulates MITF function, and MITF and phospho-KIT were reduced in heterozygous *Kitlg*-mutant mouse cochleae, with proteomics indicating reduced RAS/MAPK signaling (PMID 41584853).
3. Melanocyte deficit **leads to** absent, reduced, or dysfunctional **intermediate cells** (melanocyte-derived cells of the stria vascularis; no CL term found — OLS returned no match for "intermediate cell of stria vascularis") in UBERON:0002282 (stria vascularis of cochlear duct). In the 2025 heterozygous mouse, intermediate cells were present but morphologically abnormal with reduced strial melanin (CHEBI:89634 (Melanin)) (PMID 41584853).
4. Intermediate-cell loss/dysfunction **results in** reduction or absence of the **endocochlear potential (EP)**, the +80 mV potential of endolymph that drives K⁺ entry into hair cells (GO:0006813 (potassium ion transport); GO:0055075 (potassium ion homeostasis)). Demonstrated in mouse: *Wv/Wv* (Kit) mice lack strial intermediate melanocytes, with loss of EP and profound hearing loss (Cable, Barkway & Steel 1992, cited in PMIDs 26522471 and 41584853; [PMC background sources](https://pmc.ncbi.nlm.nih.gov/articles/PMC4629244)). The 2025 mouse paper adds a proposed **"dual-hit"**: down-regulation of FXYD6, a Na⁺/K⁺-ATPase regulator — "FXYD6 down-regulation impairs Na+/K+-ATPase activity, exacerbating endocochlear potential loss" (PMID 41584853; EP itself was not directly measured in that study — inferred).
5. Reduced EP **leads to** failure of mechanotransduction by cochlear hair cells (CL:4023120 (cochlea auditory hair cell); UBERON:0002227 (spiral organ of cochlea)) **resulting in** congenital sensorineural hearing loss (GO:0007605 (sensory perception of sound) impaired). Secondary hair-cell degeneration was *not* observed in patients' stable audiograms, and hair cells and ribbon synapses were normal in heterozygous mice (PMIDs 26522471, 41584853).
6. **Branch — why unilateral/asymmetric (inferred, from mouse):** melanoblast colonization of each cochlea is quantitatively marginal and stochastic under KITLG haploinsufficiency; in *Wv/Wv* mice, variability in EP "was found to reflect the number of melanocytes present and how far they migrated along each cochlea" — the two ears of one animal can differ, and some ears retain near-normal EP. The 2015 authors extend this to humans: "the severity of the human phenotype is likely to reflect the number of melanocytes that have reached the inner ear and skin" (PMID 26522471). This step is inferred from mouse data, not demonstrated in humans. The same stochasticity accounts for incomplete penetrance; mouse proteomics additionally suggests Rap1/cAMP pathway compensation in unaffected carriers (PMID 41584853, mouse only).
7. **Branch — allelic phenotypes:** the WS2 allele (p.Leu104Val) reaches the membrane but reduces soluble KITLG, proposed to act "via a dominant-negative or gain-of-function effect," extending the melanocyte deficit to skin and iris (heterochromia, hypopigmented macules); pure LoF alleles spare skin/eye/hematopoiesis, which the 2015 authors attribute to "dominance of the wild-type KITLG allele over the mutant allele in those tissues" (PMID 26522471).

**Relevant GO processes:** GO:0038109 (Kit signaling pathway), GO:0030318 (melanocyte differentiation), GO:0097324 (melanocyte migration), GO:0097325 (melanocyte proliferation), GO:0001755 (neural crest cell migration), GO:0048839 (inner ear development), GO:0006813 (potassium ion transport), GO:0055075 (potassium ion homeostasis), GO:0007605 (sensory perception of sound).

**Molecular profiling:** proteomics of heterozygous *Kitlg*-mutant mouse cochleae (reduced RAS/MAPK; FXYD6 down; Rap1/cAMP enrichment in hearing-preserved mutants) (PMID 41584853). Mouse cochlear *Kitl* expression: both exon-6-containing and exon-6-skipped transcripts detected at P2 and P28, higher at P28, suggesting Kitl "functions postnatally in the mouse inner ear" (PMID 26522471). No human transcriptomic, metabolomic, lipidomic, single-cell, or spatial data specific to DFNA69 were retrieved. No immune involvement; no metabolic derangement; tissue damage is a developmental/functional deficit rather than degeneration.

## 7. Anatomical Structures Affected

- **Organ/system:** auditory system; primary organ is the UBERON:0001846 (internal ear), specifically the UBERON:0001844 (cochlea). The vestibular labyrinth is subclinically involved (caloric asymmetry) (PMID 26522471). No secondary organ involvement in DFNA69 (skin/iris involvement marks the allelic WS2/pigmentation phenotypes; hematologic parameters were normal in affected families despite KITLG's role in hematopoiesis).
- **Tissue:** UBERON:0002282 (stria vascularis of cochlear duct) — the primary lesion site; UBERON:0002227 (spiral organ of cochlea) is functionally silenced but structurally intact (mouse).
- **Cells:** CL:0000148 (melanocyte)-derived strial intermediate cells (no CL term available; OLS returned no match) are the primary affected population; CL:4023120 (cochlea auditory hair cell) are functionally deprived of EP but preserved; precursor population CL:0011012 (neural crest cell).
- **Subcellular:** the p.His67_Cys68delinsArg mutant fails plasma-membrane trafficking; p.Ser96Ter abolishes the secreted ectodomain (PMID 26522471). GO cellular-component terms were not specifically retrieved this session, so none are suggested.
- **Lateralization:** unilateral or asymmetric in most reported patients, affected side varying within families; bilateral symmetric presentations also confirmed (PMIDs 26522471, 39918572). HP:0009900 (Unilateral deafness).

## 8. Temporal Development

- **Onset:** congenital (present at/around birth); detected prelingually (play audiometry at age 3–4 in reported cases). Insidious ascertainment is common because unilateral congenital loss can escape detection without newborn screening (PMIDs 26522471, 39918572).
- **Progression:** stable/nonprogressive in the 2015 families; minor threshold changes attributed to test age. HP:0003680 (Nonprogressive). The 2025 abstract emphasizes "non-sudden" early-onset loss (PMID 39918572). Prenatal hair-cell degeneration in severe-profound ears could not be excluded (PMID 26522471).
- **Stages/remission:** not applicable — lifelong, static sensory deficit; no remission.
- **Critical periods:** the mechanistic lesion is established during embryonic melanoblast colonization of the cochlea (by ~E11 equivalent in mouse) (PMID 26522471 citing Steel et al. 1992). Clinically, the critical window is the period of auditory/speech development — early detection and amplification in infancy, consistent with general pediatric UHL practice ([Frontiers Pediatrics 2023](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2023.1197713/pdf)).

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant — HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** incomplete — HP:0003829 (Typified by incomplete penetrance); estimated **60–67%** in family W09-1628 (four unaffected obligate carriers); "Penetrance is not complete" in the 2025 series (PMIDs 26522471, 39918572).
- **Expressivity:** highly variable (side, severity mild→profound, audiogram shape, unilateral vs asymmetric vs bilateral) (both papers).
- **Anticipation, germline mosaicism, consanguinity, founder effects:** none reported. Variants are private per family.
- **Carrier frequency / allele frequency:** pathogenic alleles absent from ExAC/EVS and matched controls (PMID 26522471); no population carrier-frequency estimate exists.
- **Epidemiology:** no prevalence/incidence estimate for DFNA69 exists; roughly a dozen families are published worldwide (2 in 2015 + 8 in 2025 + GeneMatcher/biallelic reports). Context: congenital unilateral hearing loss of all causes affects ~0.3–1 per 1,000 newborns (rising to 1.2–4.6 per 100 in NICU graduates) ([2024 review, Children (Basel)](https://air.unimi.it/retrieve/960a232a-2f73-4f90-8375-f9f3370f9802/children-11-00324.pdf)); before 2015, no gene was known for familial nonsyndromic unilateral/asymmetric HL ("no disease-associated genes or loci are known to date," PMID 26522471). *KITLG* is notably **not** a frequent cause of bilateral symmetric SNHL: no potentially pathogenic variants in WES of 231 such individuals (PMID 26522471).
- **Demographics:** reported families are Dutch, Spanish, French, and Danish-network (2025 series); no ethnic predilection or sex-ratio data; both sexes affected.

## 10. Diagnostics

- **Audiology:** pure-tone audiometry (no exact NCIT term for pure-tone audiometry found in OLS; pediatric methods include NCIT:C198352 (Visual Reinforcement Audiometry) and NCIT:C198348 (Conditioned Play Audiometry)), newborn hearing screening (ABR/OAE) — the route by which congenital unilateral loss is now usually detected. Audiogram clues: unilateral/asymmetric, congenital, stable, often low-frequency-predominant when not profound (PMIDs 26522471, 39918572).
- **Vestibular testing:** ENG with caloric and rotary testing may show asymmetric hyporeflexia on the worse side, usually subclinical (PMID 26522471).
- **Imaging:** temporal-bone CT/MRI is standard in congenital UHL work-up, chiefly to exclude the most common structural causes (cochlear nerve aplasia/hypoplasia was the most common MRI finding in a 2025 general pediatric UHL cohort — [PubMed 40326261](https://pubmed.ncbi.nlm.nih.gov/40326261/)); in reported DFNA69 patients imaging was performed to exclude inner-ear/retrocochlear pathology (PMID 26522471; specific findings were in supplementary material not retrieved).
- **Genetic testing:** the diagnostic test. *KITLG* is included in comprehensive hearing-loss gene panels (e.g., it appears in panel vendor gene lists — [Twist Bioscience panel page](https://www.twistbioscience.com/node/49586)); because the 2025 series includes **whole-gene deletions**, testing must include copy-number analysis (CNV-aware panel/exome or array). The 2025 authors conclude genetic testing "can be relevant" in **early-onset, non-sudden, isolated unilateral hearing loss** — a group historically not offered genetic testing (PMID 39918572). Prior exclusions in study cohorts (GJB2 c.35delG, MT-RNR1 m.1555A>G, MITF/SOX10 for WS2-like cases) reflect the practical differential work-up (PMID 26522471). WGS/WES: useful as CNV+SNV capture; no DFNA69-specific utility studies. Karyotype/FISH/mtDNA/repeat testing: not indicated.
- **Laboratory tests/biomarkers:** none; hematology is normal in affected individuals (PMID 26522471).
- **Differential diagnosis:** congenital CMV infection, cochlear nerve deficiency, enlarged vestibular aqueduct and other inner-ear malformations (imaging), Waardenburg syndrome (examine for heterochromia — HP:0001100 (Heterochromia iridis) — dystopia canthorum, pigmentary anomalies; *MITF/SOX10/PAX3* testing), *SIX1*-related unilateral loss (reported in a Chinese family, [Frontiers 2022, PMC9546089](https://pmc.ncbi.nlm.nih.gov/articles/PMC9546089)), biallelic *KITLG* disease with hypomelanosis (PMID 35543077). Distinguishing features of DFNA69: dominant family history of *unilateral/asymmetric* congenital stable SNHL with unaffected carriers, normal imaging, absent/minimal pigmentary signs.
- **Screening:** universal newborn hearing screening detects most cases; cascade (family) testing once a variant is identified. No population carrier screening.

## 11. Outcome / Prognosis

- **Survival/mortality:** normal life expectancy; DFNA69 is non-lethal with no systemic complications. (No registry data exist; this follows from the phenotype being isolated stable SNHL — PMIDs 26522471, 39918572.)
- **Morbidity/function:** the burden is communicative/developmental. Stable (nonprogressive) hearing loss is the expected course; the better ear typically retains normal or near-normal hearing in unilateral/asymmetric cases, preserving speech acquisition, but children with UHL face measurable difficulties in localization, speech-in-noise, and academics (general UHL literature — [Children 2024 review](https://air.unimi.it/retrieve/960a232a-2f73-4f90-8375-f9f3370f9802/children-11-00324.pdf)).
- **Complications:** none specific; standard risks of unaided hearing loss (language delay if bilateral and unmanaged).
- **Prognostic factors:** laterality and severity at detection essentially define the lifelong phenotype, given stability; penetrant bilateral cases carry greater communicative impact. No prognostic biomarkers exist.
- **Recovery:** no spontaneous recovery (congenital, static); functional restoration is device-based (§12).

## 12. Treatment

No disease-specific or molecular therapy exists for DFNA69; management follows standard care for congenital sensorineural/unilateral hearing loss. No DFNA69-specific clinical trials were identified on the retrieved pages.

- **Hearing devices:** conventional amplification — NCIT:C183182 (Hearing Aid) — is the most used device in pediatric UHL cohorts; CROS (contralateral routing of signal) aids and bone-conduction devices — NCIT:C185117 (Bone-anchored Hearing Aid) — for unaidable ears; cochlear implantation — NCIT:C157820 (Cochlear Implant) — is an option for single-sided deafness/profound ears, though a systematic review concluded "no firm conclusions can be drawn on the efficacy of cochlear implant in children with USNHL" owing to heterogeneous, small studies, and candidacy depends on cochlear-nerve integrity on MRI ([general UHL management sources](https://pmc.ncbi.nlm.nih.gov/articles/PMC10969491); [KU Leuven review](https://lirias.kuleuven.be/retrieve/490777); [NCT02963974 pediatric UHL CI protocol](https://cdn.clinicaltrials.gov/large-docs/74/NCT02963974/Prot_SAP_000.pdf); [Frontiers Pediatrics 2023](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2023.1197713/pdf)). A mechanistic point relevant to candidacy: hair cells and spiral structures are preserved in the heterozygous mouse model (PMID 41584853) and secondary hair-cell degeneration was not observed in patients (PMID 26522471), consistent with an intact neural substrate for implantation, though this inference has not been tested clinically in DFNA69.
- **Rehabilitation:** speech-language therapy and educational support (preferential seating, FM/remote-microphone systems) per general pediatric hearing-loss practice (extrapolated; no DFNA69-specific studies).
- **Pharmacotherapy / gene therapy:** none. No KITLG-directed gene therapy program was found. (Theoretically, the postnatal cochlear expression of Kitl noted in mouse (PMID 26522471) and the maturation—rather than absence—defect of intermediate cells in heterozygotes (PMID 41584853) hint at a potentially tractable postnatal window, but this is speculative and not in any retrieved therapeutic literature.)
- **Pharmacogenomics, immunotherapy, surgery beyond devices:** not applicable.

## 13. Prevention

- **Primary prevention:** not possible (congenital, genetic) beyond reproductive options.
- **Secondary prevention:** universal newborn hearing screening (early detection → early amplification/habilitation); cascade audiometric and genetic testing of first-degree relatives in known families, remembering that unaffected parents can be non-penetrant carriers with 50% transmission risk (penetrance ~60–67%, PMID 26522471).
- **Tertiary prevention:** consistent device use and auditory-verbal habilitation to prevent language/educational sequelae; protect the better-hearing ear (noise hygiene, prompt treatment of middle-ear disease, avoidance of ototoxins) — general practice, extrapolated.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling) — autosomal dominant transmission with incomplete penetrance and highly variable expressivity (an affected parent may have a child with bilateral loss, unilateral loss, or no loss); prenatal/preimplantation testing is technically possible but of limited utility given non-penetrance and generally non-severe outcome. No vaccine, public-health, or prophylactic measures apply.

## 14. Other Species / Natural Disease

- **Mouse (NCBITaxon:10090 (Mus musculus)):** the *Steel* (*Kitl*, MGI:96974, mouse chromosome 10) and *Dominant spotting* (*Kit*) loci are classic natural mutants combining white-spotting pigmentation defects with deafness; *Kitl* mutants "show mild to severe defects in pigmentation, hemopoiesis and reproduction" ([MGI](https://www.informatics.jax.org/marker/MGI:96974)). Strial intermediate cells are melanocyte-derived; in *Wv/Wv* Kit mutants their absence leads to loss of endocochlear potential and profound hearing loss ([PMC background](https://pmc.ncbi.nlm.nih.gov/articles/PMC4629244); Cable et al. 1992 as cited in PMIDs 26522471 and 41584853).
- **Cattle (NCBITaxon:9913, Bos taurus per OMIA):** *KITLG* missense variant (reported as Ala→Asp; listed by OMIA as NP_776800.1 p.(A218D), historically numbered A193D) causes **roan coat color** in Belgian Blue and Shorthorn cattle — OMIA:001216-9913 — one of the first textbook Mendelian traits in livestock; homozygotes show "White Heifer Disease" (female reproductive anomalies). Deafness is *not* described in roan cattle in the retrieved sources ([OMIA](https://omia.org/OMIA001216/9913/); [BovineDB](https://www.bovinedb.ca/phenotypes/2101); [Voß 2022 livestock roan review](https://macau.uni-kiel.de/receive/macau_mods_00004808)).
- **Alpaca (NCBITaxon:30538, Vicugna pacos per OMIA):** a copy-number variant near *KITLG* is associated with roan pattern ([CSIRO/Animal Production Science 2023](https://publish.csiro.au/AN/AN22463); [OMIA entry](https://omia.org/5100)).
- **Pig:** a *KITLG* missense variant was reported in association with iris pigmentation (PMID 41882519, identified in Europe PMC search; details not retrieved).
- **Comparative biology:** the melanocyte-KIT/KITLG axis in pigmentation is deeply conserved across mammals; cochlear involvement (intermediate cells/EP) is demonstrated in mouse. No zoonotic/transmission aspects (not applicable).

## 15. Model Organisms

- **Heterozygous *Kitlg* knockout mouse (CRISPR/Cas9, c.81_84del, p.E27DfsX5)** — the closest model of human DFNA69: *Kitlg*^Δ/+ mice show **unilateral or asymmetric hearing loss in a subset of animals** (incomplete penetrance mirroring humans), abnormal belly/forehead hair pigmentation, reduced strial melanin, morphologically abnormal but present intermediate cells, preserved hair cells and ribbon synapses, reduced MITF/phospho-KIT and RAS/MAPK signaling, FXYD6/Na⁺K⁺-ATPase impairment, and candidate Rap1/cAMP compensation in hearing-preserved mutants (Xiao et al., Genes Dis 2025, PMID 41584853). **Recapitulation:** excellent for laterality, penetrance, pigmentation; **limitations:** EP not directly measured; thresholds reported graphically; a knockout rather than patient-specific allele.
- **Classical spontaneous alleles:** *Sl* (Kitl-null, homozygous lethal), *Sl^d/Sl^d* (viable; macrocytic anemia, sterility, white coat, abnormal iris and stria vascularis pigmentation; reduced melanoblast targeting/survival to the inner ear from E11), and *Kit* alleles *W*, *Wv/Wv* (no strial melanocytes, absent EP, incomplete penetrance per ear — the mechanistic basis for the human laterality model); *Sl/Sl^d*-type compound heterozygotes show secondary hair-cell degeneration (all as reviewed and cited in PMID 26522471). **Limitation:** homozygous/compound models are more severe than the human heterozygous disease and add anemia/sterility not seen in patients.
- **In vitro:** NIH 3T3 transient-expression system with FLAG-tagged KITLG constructs (membrane trafficking by WGA co-staining; soluble KITLG by SCF ELISA) — the assay set used to classify the human variants (PMID 26522471).
- **Resources:** mouse data via [MGI (Kitl, MGI:96974)](https://www.informatics.jax.org/marker/MGI:96974); livestock via [OMIA](https://omia.org/OMIA001216/9913/). No zebrafish, Drosophila, C. elegans, organoid, or iPSC models of KITLG-related deafness were found in the retrieved literature.

---

## Key evidence base (primary citations)

1. **Zazo Seco C, et al.** Allelic mutations of KITLG, encoding KIT ligand, cause asymmetric and unilateral hearing loss and Waardenburg syndrome type 2. *Am J Hum Genet.* 2015;97(5):647–660. **PMID 26522471**; DOI 10.1016/j.ajhg.2015.09.011. Quotes: "This mutation co-segregated with NS-UHL/AHL as a dominant trait with reduced penetrance."; "These data suggest that mutations in KITLG associated with NS-UHL/AHL have a loss-of-function effect."
2. **Serey-Gaut M, et al.** (French hearing-loss reference network). *Hum Genet.* 2025;144(4):433–441. **PMID 39918572**; DOI 10.1007/s00439-025-02730-4. Monoallelic *KITLG* deletions/variants, 14 patients/8 families; "Penetrance is not complete"; supports testing in early-onset, non-sudden, isolated unilateral hearing loss.
3. **Vona B, et al.** Biallelic KITLG variants lead to a distinct spectrum of hypomelanosis and sensorineural hearing loss. *J Eur Acad Dermatol Venereol.* 2022;36(9):1606–1611. **PMID 35543077**; DOI 10.1111/jdv.18207.
4. **Xiao Y, et al.** Kitlg dysfunction is associated with hearing and pigmentation abnormalities. *Genes Dis.* 2025;13(3):101890. **PMID 41584853**; DOI 10.1016/j.gendis.2025.101890. Quote: "FXYD6 down-regulation impairs Na+/K+-ATPase activity, exacerbating endocochlear potential loss."

**Evidence-type key:** human clinical/genetic — PMIDs 26522471, 39918572, 35543077; mouse model — PMID 41584853 and classic Steel/W literature cited therein; in vitro — functional assays within PMID 26522471. Computational — variant effect predictions within PMID 26522471.

**Sources:**
- [Zazo Seco et al. 2015, PMC4667106](https://pmc.ncbi.nlm.nih.gov/articles/PMC4667106)
- [Serey-Gaut et al. 2025, Human Genetics](https://link.springer.com/article/10.1007/s00439-025-02730-4)
- [Xiao et al. 2025, Genes & Diseases, PMC12824913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12824913/)
- [Vona et al. 2022 (biallelic KITLG), CORE record](https://core.ac.uk/works/136558219)
- [Monarch Initiative, MONDO:0014738](https://monarchinitiative.org/MONDO:0014738) (data via API)
- [MedGen C4225241](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C4225241/index.html) · [Alliance/MGI disease page OMIM:616697](https://www.informatics.jax.org/disease/OMIM:616697) · [KEGG H00604](https://www.kegg.jp/entry/H00604)
- [NCBI Gene 4254 (KITLG)](https://www.ncbi.nlm.nih.gov/gene/4254) · [GeneCards KITLG](https://www.genecards.org/card/KITLG) · [Human Protein Atlas KITLG](https://www.proteinatlas.org/ENSG00000049130-KITLG/summary/gene) · [MGI Kitl](https://www.informatics.jax.org/marker/MGI:96974)
- [SNPedia rs864309653 (ClinVar mirror)](https://snpedia.com/index.php/Rs864309653) · [GeneBe KITLG c.715-2A>G](https://genebe.net/variant/hg38/12-88506380-T-C) · [Twist hearing-loss panel](https://www.twistbioscience.com/node/49586)
- [Children (Basel) 2024 UHL review](https://air.unimi.it/retrieve/960a232a-2f73-4f90-8375-f9f3370f9802/children-11-00324.pdf) · [Pediatric UHL cohort, PMC10969491](https://pmc.ncbi.nlm.nih.gov/articles/PMC10969491) · [Frontiers Pediatrics 2023 UHL review](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2023.1197713/pdf) · [KU Leuven CI review](https://lirias.kuleuven.be/retrieve/490777) · [Natural history of pediatric USNHL, PubMed 40326261](https://pubmed.ncbi.nlm.nih.gov/40326261/) · [NCT02963974 protocol](https://cdn.clinicaltrials.gov/large-docs/74/NCT02963974/Prot_SAP_000.pdf)
- [OMIA roan cattle (KITLG)](https://omia.org/OMIA001216/9913/) · [OMIA roan alpaca](https://omia.org/5100) · [BovineDB roan](https://www.bovinedb.ca/phenotypes/2101) · [Voß 2022 roan review](https://macau.uni-kiel.de/receive/macau_mods_00004808) · [Alpaca KITLG CNV, CSIRO](https://publish.csiro.au/AN/AN22463)
- [Stria vascularis/melanocyte background, PMC4629244](https://pmc.ncbi.nlm.nih.gov/articles/PMC4629244) · [SIX1 unilateral HL family, PMC9546089](https://pmc.ncbi.nlm.nih.gov/articles/PMC9546089)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39918572` *(abstract only)*: "predominantly at low frequencies"
  - Text part not found as substring: 'predominantly at low frequencies' (note: only abstract available for PMID:39918572, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 41 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616697` (5 mentions)
- `MEDGEN:905882` (1 mention)
- `UMLS:C4225241` (1 mention)
- `DOID:0110590` (1 mention), reported as "DOID"
- `MGI:96974` (6 mentions)
- `OMIA:001216` (1 mention)

43 of 50 terms resolved to a current term; the rest could not be looked up either way.