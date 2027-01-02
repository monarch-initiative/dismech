---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T19:48:27.389552'
end_time: '2026-12-29T19:53:21.853610'
duration_seconds: 294.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Congenital Nail Disorder 5
  mondo_id: MONDO:0008125
  category: Genetic
  causal_genes: not recorded
  omim_id: OMIM:164800
  synonyms: nonsyndromic congenital nail disorder type 5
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
  web_search_requests: 3
  num_turns: 17
  total_cost_usd: 2.4030739300000006
  session_id: 38da2004-e5d1-414d-b8be-fc710bb4af62
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 52
  retrieval_calls: 51
  assistant_text_blocks: 4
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
citation_count: 9
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:26149975
  relevance_assessed: 8
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 15
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 14
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0007410
    reported_labels:
    - Palmoplantar hyperhidrosis
    - Occasional
    ontology_label: Palmoplantar hyperhidrosis
  not_configured: 6
  not_configured_terms:
  - OMIM:164800
  - DOID:0080083
  - GARD:0024602
  - Orphanet:79369
  - DOID:0080683
  - DOID:0050736
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Congenital Nail Disorder 5
- **MONDO ID:** MONDO:0008125 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:164800
- **Synonyms:** nonsyndromic congenital nail disorder type 5
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Congenital Nail Disorder 5** covering all of the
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

I'll research Nonsyndromic Congenital Nail Disorder 5 (OMIM 164800, MONDO:0008125). First, let me load the web search tool and start retrieving sources.

All core database records are retrieved. Now I'll get the primary literature abstracts via NCBI E-utilities and the GARD entry.

All primary sources retrieved. One final lookup to confirm ontology term IDs (HPO/UBERON/NCBITaxon) before writing the report.

# Research Report: Nonsyndromic Congenital Nail Disorder 5 (NDNC5)

**Scope note:** This report covers the disease defined by MONDO:0008125 (nonsyndromic congenital nail disorder 5) / OMIM 164800, also known in the literature as **hereditary distal onycholysis** or **hereditary partial onycholysis with scleronychia**. **No causal gene has been identified for this disorder** — this was confirmed during this research session: the HPO/Monarch annotation record for OMIM:164800 lists no associated gene ([ontology.jax.org annotation API](https://ontology.jax.org/api/network/annotation/OMIM%3A164800)), and no gene or locus appears in MedGen, Disease Ontology, or the published family reports. The entire evidence base consists of three family reports published between 1966 and 1990; many sections of the requested template therefore have no available data, and this is stated explicitly where it applies rather than filled from inference.

---

## 1. Disease Information

**Overview.** Nonsyndromic congenital nail disorder 5 (NDNC5) is an ultra-rare, autosomal dominant, isolated (nonsyndromic) nail disorder. Per the OMIM-derived definition reproduced in MedGen, it is characterized by slowed nail growth, scleronychia (thickened, hardened nails), and distal onycholysis (separation of the nail plate from the nail bed) with a straight or concave proximal edge of detachment; palmoplantar hyperhidrosis and marked sensitivity of the fingers to cold may also occur ([MedGen 318994](https://www.ncbi.nlm.nih.gov/medgen/318994), citing Bazex et al., 1990). The Disease Ontology defines it as "A nonsyndromic congenital nail disorder that is characterized by a decreased growth rate, thick and hard nails, and a straight or concave proximal edge of detachment" ([DOID:0080083](https://disease-ontology.org/term/DOID:0080083/), definition citing PMID 26149975). The nail lesions are isolated — skin, hair, teeth, and mucous membranes are normal (Bazex et al., 1990, PMID 2347107; Schulze family description in [Altmeyers Encyclopedia](https://www.altmeyers.org/en/dermatology/hereditary-distal-onycholysis-with-scleronychia-132430)).

**Identifiers** (all retrieved this session):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0008125 (nonsyndromic congenital nail disorder 5) |
| OMIM | 164800 (phenotype; alternative title "Onycholysis, partial, with scleronychia") |
| Disease Ontology | DOID:0080083 |
| UMLS | C1833909 |
| MedGen | 318994 |
| MeSH | C563503 (supplementary concept) |
| SNOMED CT | 1254945005 |
| GARD | GARD:0024602 (note: the GARD page at rarediseases.info.nih.gov/diseases/24602 returned 404 during this session; the ID is retained in MONDO xrefs) |
| Orphanet | No disease-specific ORPHA code found. The MONDO parent term MONDO:0019284 (inherited isolated nail anomaly) maps to Orphanet:79369. |

Sources: [OLS4 MONDO:0008125 record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008125), [MedGen 318994](https://www.ncbi.nlm.nih.gov/medgen/318994), [disease-ontology.org DOID:0080083](https://disease-ontology.org/term/DOID:0080083/).

**Synonyms:** nonsyndromic congenital nail disorder type 5; NDNC5; "Nail disorder, nonsyndromic congenital, 5"; hereditary distal onycholysis; onycholysis, hereditary distal; onycholysis, partial, with scleronychia; Onycholysis partialis with scleronychia; (German) hereditäre Onycholysis partialis mit Skleronychie (MONDO synonyms via OLS4; MedGen; Altmeyers).

**Ontology placement:** MONDO:0008125 is a child of MONDO:0019284 (inherited isolated nail anomaly), defined as "A nail anomaly that is not part of a larger syndrome" (OLS4 hierarchical parents query). DO places it under DOID:0080683 (nonsyndromic congenital nail disorder) and DOID:0050736 (autosomal dominant disease).

**Information provenance:** All knowledge derives from aggregated disease-level resources (OMIM, MONDO, DO, MedGen, HPO) that themselves rest on three published family case reports — not on EHR or cohort-level patient data.

---

## 2. Etiology

**Disease causal factors.** The cause is presumed genetic: the disorder segregates in families in an autosomal dominant pattern (OMIM 164800 inheritance annotation; HPO annotation HP:0000006 (Autosomal dominant inheritance) on OMIM:164800). **The causal gene, locus, and mutation are unknown.** No linkage study, exome study, or candidate-gene study of an NDNC5 family was found in this session's searches. The 2015 review of isolated hereditary nail disorder genetics (Khan S, Basit S, Habib R, Kamal A, Muhammad N, Ahmad W. "Genetics of human isolated hereditary nail disorders." Br J Dermatol. 2015;173(4):922-9, PMID 26149975, DOI 10.1111/bjd.14023) notes that OMIM subclassifies nonsyndromic congenital nail disorder into 10 types and that the genes identified so far (for other NDNC types) are expressed in the nail bed and function in nail development and morphogenesis — NDNC5 remains one of the types without a gene.

**Risk factors.** The only established risk factor is being a first-degree relative of an affected individual in a family segregating the trait (autosomal dominant transmission across up to 5 generations in the Schulze family, per the Altmeyers summary of Schulze 1966). No environmental, occupational, lifestyle, sex-related, or population genetic risk factors are reported. No ClinVar, GWAS Catalog, or CTD data exist for this disease (no gene/variant is defined to anchor such records).

**Protective factors.** None reported — no data available.

**Gene–environment interactions.** None reported — no data available.

---

## 3. Phenotypes

The official HPO annotation set for OMIM:164800 contains exactly three terms ([HPO/Monarch annotation API](https://ontology.jax.org/api/network/annotation/OMIM%3A164800)):

| HPO term | Annotation frequency | Category |
|---|---|---|
| HP:0008400 (Onycholysis of distal fingernails) | not specified | Skin, Hair, and Nails |
| HP:0007410 (Palmoplantar hyperhidrosis) | Occasional | Limbs |
| HP:0000006 (Autosomal dominant inheritance) | — | Inheritance |

The published family reports support a richer phenotype list. All frequencies below are qualitative, drawn from three families only:

1. **Distal onycholysis of fingernails and toenails** — HP:0008400 (Onycholysis of distal fingernails); broader term HP:0001806 (Onycholysis). Physical manifestation/clinical sign. Present in all affected individuals in all three families; the detachment edge is straight or concave proximally (Bazex et al., 1990, PMID 2347107; MedGen definition). In the Burg family proband, partial onycholysis affected all fingernails and toenails and developed gradually over 10 years (Burg 1975, PMID 1213896, as summarized by Altmeyers). Onset: in the Schulze family, onycholysis was present "since childhood" (OMIM-derived summary surfaced in web search of the PhenoDis mirror). Progression: slowly progressive to stable; lifelong. Severity: mild–moderate, cosmetic and functional nuisance rather than destructive.
2. **Scleronychia (thickened, hard nails)** — closest HPO term HP:0001805 (Onychogryphosis), whose exact synonyms include "Thick nail"/"Thickened nails" (OLS4 lookup; note the match is to the thickening synonym — the full onychogryphosis phenotype of claw-like deformity is not described in NDNC5, so curators may prefer the synonym-level concept with caution). Fingernails in the Burg family were "smooth and thickened, separated from the nail bed in the distal half, and waxy dull yellow distally"; toenails showed severe onychodystrophy and subungual hyperkeratosis (Altmeyers summary of Burg 1975). Present in the Schulze and Bazex families as well.
3. **Slow-growing nails** — HP:0008383 (Slow-growing nails). Reported in the Schulze family ("nail growth was clearly slowed down") and in the Bazex family; notably, nail growth was *normal* in the Burg family, indicating inter-family variability (Altmeyers; Bazex et al., 1990 abstract).
4. **Palmoplantar hyperhidrosis** — HP:0007410 (Palmoplantar hyperhidrosis). HPO frequency annotation: "Occasional." Described as "inconstant" (Altmeyers definition line, citing Bazex et al., 1990). Present in the Schulze family.
5. **Cold sensitivity of the fingers with paresthesia, without Raynaud phenomenon** — HP:0003401 (Paresthesia) for the paresthesia component. The Schulze family members "complained of extreme sensitivity to cold and pressure with paresthesia, but without Raynaud's phenomenon" (Altmeyers summary of Schulze 1966); "marked sensitivity of the fingers to cold" is in the OMIM-derived definition (MedGen, citing Bazex et al., 1990). This is the main symptom (as opposed to sign) of the disorder.
6. **Increased transverse nail curvature and absent lunulae** — candidate terms HP:0001795 (Hyperconvex nail) (plausible, not exact, per OLS lookup — its exact synonym is "Increased nail curvature") and HP:0030805 (Absent lunula). Both features were described in the Schulze family (Altmeyers summary of Schulze 1966); they are not in the formal HPO annotation set.

**Laboratory abnormalities / behavioral changes:** none reported.

**Quality of life impact:** No formal QoL instrument data (EQ-5D, SF-36, etc.) exist. From the clinical descriptions, impact is limited to cosmetic concern, nail fragility/detachment, discomfort from cold/pressure sensitivity of the fingertips, and hyperhidrosis-related inconvenience. The disorder does not shorten life or impair organ function (inference from the isolated nail phenotype; no source documents systemic involvement).

---

## 4. Genetic / Molecular Information

- **Causal gene: unknown.** No gene, no chromosomal locus, no linkage data. The HPO/Monarch record's gene list for OMIM:164800 is empty; OMIM maps it as a phenotype without a molecular basis (phenotype description only; the entry lists no gene per all secondary sources consulted). No HGNC term can be given.
- **Pathogenic variants:** none catalogued. No ClinVar records can exist without a defined gene. No allele frequency, variant class, or ACMG classification data are applicable.
- **Origin:** presumed germline, given multi-generational autosomal dominant segregation (Schulze family: 5 generations per Altmeyers; Bazex family: multiple affected members, "Inheritance is autosomal dominant," PMID 2347107 abstract).
- **Modifier genes, epigenetics, chromosomal abnormalities:** no data. No karyotype or microarray findings are reported in the three family studies.
- **Candidate biology (context, not NDNC5-specific):** the Khan et al. 2015 review (PMID 26149975) states that genes underlying the other nonsyndromic congenital nail disorders are expressed in the nail bed and participate in nail development and morphogenesis (examples in other NDNC types include RSPO4 for NDNC4/anonychia, per [MedGen C3277900](https://www.ncbi.nlm.nih.gov/medgen/C3277900)); by analogy the NDNC5 gene is expected to act in nail-unit biology, but this is explicitly an inference, not a demonstrated finding.

---

## 5. Environmental Information

No environmental, lifestyle, occupational, or infectious contributors are reported for the hereditary disorder. (Note for differential-diagnostic context: *acquired* distal onycholysis is commonly caused by trauma, psoriasis, onychomycosis, phototoxic drug reactions, and chemical exposure — general nail-disorder clinical references surfaced in searches, e.g. the [MSD Manuals nail disorders overview](https://www.msdmanuals.com/professional/dermatologic-disorders/nail-disorders/overview-of-nail-disorders) — but these are not causes of NDNC5.) Cold exposure aggravates the sensory symptoms (finger cold sensitivity, Schulze 1966 / Bazex 1990 descriptions) but is a symptom trigger, not a disease cause. No CTD records are applicable (no gene anchor).

---

## 6. Mechanism / Pathophysiology

**Causal chain (almost entirely inferred — flagged step by step):**

1. An unidentified germline variant, transmitted in an autosomal dominant manner (demonstrated by pedigree analysis: PMID 2347107; HP:0000006), **presumably leads to** dysfunction of a gene product active in the nail unit (inferred by analogy with other NDNC genes, which are nail-bed-expressed developmental genes; PMID 26149975).
2. This **results in** (demonstrated at the clinical level, mechanism not demonstrated) abnormal nail-plate production and nail-bed adhesion: slowed nail plate growth (HP:0008383), abnormal nail plate consistency (scleronychia/thickening), and failure of distal nail-plate–nail-bed attachment.
3. Failed distal attachment **manifests as** distal onycholysis with a straight or concave proximal detachment edge on fingernails and toenails (HP:0008400) — the defining clinical sign (MedGen/OMIM definition; PMID 2347107).
4. A parallel branch — **association, causal link not established** — involves eccrine and sensory abnormalities of the digits: inconstant palmoplantar hyperhidrosis (HP:0007410) and marked cold/pressure sensitivity with paresthesia (HP:0003401) without Raynaud phenomenon (Schulze 1966 via Altmeyers; Bazex 1990). Whether these reflect the same primary defect (e.g., in a gene shared by nail matrix and eccrine/neural tissue) or a secondary consequence of nail-bed exposure is unknown.

**Detail against the template checklist:** No molecular pathway (KEGG/Reactome), cellular-process, protein-dysfunction, metabolic, immune, transcriptomic, proteomic, metabolomic, single-cell, spatial, or functional-genomics data exist for NDNC5. No GO biological-process terms can be responsibly assigned beyond the generic nail-development context. The relevant cell type by anatomy is the nail-matrix/nail-bed keratinocyte — CL:0000312 (keratinocyte) (OLS lookup) — but direct demonstration of keratinocyte pathology (e.g., histology of affected nail beds) was not found in the retrieved literature. No histopathology of NDNC5 nails is described in the sources retrieved.

---

## 7. Anatomical Structures Affected

- **Organ/structure level:** the nail unit exclusively — UBERON:0001705 (nail), specifically the nail bed, UBERON:0005273 (nail bed), where the plate detaches distally. Both fingernails and toenails are affected, all 20 digits in described cases (Schulze and Burg family descriptions via Altmeyers). Body system: integumentary. Secondary involvement: palmar/plantar eccrine function (hyperhidrosis) and digital sensation (cold sensitivity, paresthesia); skin, hair, teeth, and mucous membranes are explicitly spared (Schulze 1966 and Burg 1975 descriptions via Altmeyers; "The lesions of the nails are isolated," Bazex et al., 1990 abstract).
- **Tissue/cell level:** epithelial tissue of the nail apparatus; presumptively the keratinocytes of the nail matrix and bed — CL:0000312 (keratinocyte) — though this is anatomical inference, not demonstrated histology.
- **Subcellular level:** unknown; no data.
- **Localization/lateralization:** bilateral and symmetric in effect (all nails affected in reported families); distal portion of the nail plate is the site of detachment, which can involve "the distal half" of the plate (Burg family, via Altmeyers).

---

## 8. Temporal Development

- **Onset:** congenital/childhood. The OMIM-derived family summaries describe affected members with onycholysis "since childhood" (PhenoDis/OMIM summary via web search). The disorder is classified as a *congenital* nail disorder (MONDO/DO naming). One documented exception: the Burg proband's onycholysis "developed gradually over 10 years" (Altmeyers summary of Burg 1975), suggesting insidious onset/progression in at least some individuals.
- **Progression:** insidious and slowly progressive to stable; chronic and lifelong. No staging system exists. No remissions are described.
- **Critical periods:** none identified; no data on intervention windows.

---

## 9. Inheritance and Population

- **Inheritance pattern:** autosomal dominant — HP:0000006 (Autosomal dominant inheritance) (HPO annotation on OMIM:164800; DO parent DOID:0050736 autosomal dominant disease; "Inheritance is autosomal dominant," Bazex et al., 1990, PMID 2347107).
- **Penetrance/expressivity:** not formally quantified. Multi-generation transmission (5 generations in the Schulze family per Altmeyers; father, paternal aunt, paternal grandmother, and a cousin affected in the Burg family) suggests high penetrance. Inter-family variability exists (nail growth rate slowed in Schulze/Bazex families, normal in the Burg family; hyperhidrosis "inconstant"), indicating variable expressivity.
- **Anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency:** no data; not applicable in the usual sense for a dominant trait with no known gene.
- **Epidemiology:** no prevalence or incidence figures exist. Only three families have been reported in the indexed literature (Germany: Schulze 1966, PMID 5926726; Germany: Burg 1975, PMID 1213896; France: Bazex et al. 1990, PMID 2347107 — whose abstract states it is "only the third report of such an onychopathy"). MONDO flags the term with the `rare` and `gard_rare` subsets (OLS4 record). Sex ratio: both sexes affected (mother and children in Schulze family; mixed-sex relatives in Burg family); no ratio calculable. Geographic distribution: the three reports are Western European; no inference about true distribution is warranted.

---

## 10. Diagnostics

- **Clinical diagnosis** rests on the characteristic exam findings: distal onycholysis of all or most finger- and toenails with a straight or concave proximal edge of detachment, nail plate thickening (scleronychia), slow nail growth, positive family history consistent with autosomal dominant transmission, and absence of skin/hair/teeth/mucosal abnormalities (composite of MedGen/OMIM definition and the three family reports). No laboratory test, biomarker, imaging study, electrophysiology, or standardized diagnostic criteria exist. No nail histopathology findings were retrievable for this disorder.
- **Genetic testing:** no single-gene test, panel, or GTR-listed test exists for NDNC5 because the gene is unknown. In practice, testing serves to *exclude* syndromic and gene-known mimics: isolated hereditary nail disorder gene panels covering the genes of other NDNC types (the genetics of the NDNC1–10 spectrum are reviewed in Khan et al. 2015, PMID 26149975). WES/WGS in an affected family would be a research undertaking (gene discovery), not clinical confirmation. CMA, karyotype, FISH, mtDNA, repeat-expansion testing: not indicated; no data.
- **Differential diagnosis:** (a) acquired onycholysis — psoriasis, onychomycosis, trauma, thyroid disease, drug phototoxicity (general dermatology references, e.g. [MSD Manuals](https://www.msdmanuals.com/professional/dermatologic-disorders/nail-disorders/nail-dystrophies)); distinguished by family history, symmetric involvement of all nails, childhood onset, and negative mycology; (b) other nonsyndromic congenital nail disorders (NDNC1–10 per OMIM; OMIM points from 164800 to NDNC1, OMIM 161050, for the genetic-heterogeneity series — MedGen note); (c) syndromic disorders featuring distal onycholysis, e.g. the autosomal dominant ectodermal dysplasia with progressive patterned scalp hypotrichosis, wiry hair, distal onycholysis, and intermittent cleft lip/palate described by Green et al. (J Investig Dermatol Symp Proc 2003;8(1):121-5, PMID 12895008) — distinguished from NDNC5 by the hair and orofacial features; (d) pachyonychia congenita and nail-patella spectrum disorders (distinguished by subungual hyperkeratosis pattern, plantar keratoderma, or skeletal signs — differential reasoning; not specifically discussed in the retrieved NDNC5 sources).
- **Screening:** no newborn, carrier, or population screening exists or is applicable.

---

## 11. Outcome / Prognosis

No survival, mortality, disability, or QoL outcome data have been published, reflecting the benign, isolated nature of the condition. From the clinical descriptions: the disorder is lifelong and does not remit, is compatible with normal lifespan and normal systemic health (nail lesions are "isolated," PMID 2347107), and morbidity is confined to nail dystrophy, fingertip cold/pressure discomfort, and hyperhidrosis. Complications such as secondary onychomycosis or bacterial colonization of the onycholytic space are a recognized risk of onycholysis generally (general nail-disorder references) but are not documented in NDNC5 families. No prognostic factors or biomarkers exist.

---

## 12. Treatment

**No disease-specific treatment exists and none has been evaluated.** No pharmacotherapy, gene/cell/RNA therapy, targeted therapy, or surgical intervention has been reported for NDNC5; no clinical trials were found (ClinicalTrials.gov is linked from the MedGen record only as a generic search, with no NDNC5 trials surfaced in this session's searches). The Altmeyers encyclopedia entry for the disorder contains no therapy section at all.

Management is supportive, extrapolated from standard care of onycholysis and hyperhidrosis rather than from NDNC5-specific evidence (this paragraph is general clinical practice, not NDNC5 literature): keeping onycholytic nails trimmed short and dry to limit secondary infection, trauma avoidance, cold protection for the sensitive fingertips, and conventional topical measures (e.g., aluminum-salt antiperspirants) for palmoplantar hyperhidrosis. Genetic counseling regarding the 50% transmission risk of a dominant trait is appropriate. NCIT clinical-intervention terms: none assigned — no NCIT term lookups were performed for these generic supportive measures, and no disease-specific interventions exist to annotate.

---

## 13. Prevention

- **Primary prevention:** not possible (unknown gene; congenital disorder). No vaccine or exposure relevance.
- **Secondary prevention:** none; no screening program exists or is warranted beyond examining at-risk relatives' nails.
- **Tertiary prevention:** nail care to prevent secondary infection of the onycholytic space and cold protection for symptomatic fingers (extrapolated supportive care, as in §12; no published protocols).
- **Genetic counseling:** autosomal dominant inheritance implies a 50% risk to each child of an affected parent (inheritance per OMIM/HPO; the risk figure is standard Mendelian reasoning). Prenatal/preimplantation testing is impossible without a known gene.
- **Public health measures:** not applicable.

---

## 14. Other Species / Natural Disease

No naturally occurring animal counterpart of NDNC5 was identified. The MGI (Jackson Laboratory) disease page for OMIM:164800 exists ([informatics.jax.org/disease/OMIM:164800](https://www.informatics.jax.org/disease/OMIM:164800)) but — consistent with the absence of a causal gene — no mouse genotype can be associated with the disease. No OMIA entry for this disorder was found in this session's searches. Comparative and zoonotic sections are not applicable. Affected species: NCBITaxon:9606 (Homo sapiens) only.

---

## 15. Model Organisms

**None.** Without a causal gene there are no knockout, knock-in, transgenic, or humanized models, no cellular or iPSC models, and no induced models of NDNC5. The disease cannot currently be modeled. Gene discovery in one of the reported families (or a newly ascertained family) via linkage plus exome/genome sequencing is the prerequisite research step; the candidate-gene landscape for nail development is outlined in the Khan et al. 2015 review (PMID 26149975).

---

## Key Evidence Base (complete, as far as retrievable)

| Reference | PMID | Contribution |
|---|---|---|
| Schulze HD. [Hereditäre Onycholysis partialis mit Skleronychie]. Dermatol Wochenschr. 1966;152(30):766-75 (German) | 5926726 | First description: mother and 2 children (trait traceable over 5 generations); onycholysis of distal fingernails with scleronychia, slow nail growth, increased transverse curvature, absent lunulae, cold/pressure sensitivity with paresthesia without Raynaud, palmoplantar hyperhidrosis; skin/teeth/hair/mucosae normal. No abstract in PubMed record. |
| Burg G. [Onycholysis partialis hereditaria cum skleronychia]. Hautarzt. 1975;26(7):386 (German, proceedings) | 1213896 | Second family: partial onycholysis of all finger- and toenails developing over 10 years; thickened smooth fingernails, waxy dull-yellow distally; toe onychodystrophy with subungual hyperkeratosis; normal nail growth rate; affected father, paternal aunt, grandmother, cousin. No abstract in PubMed record. |
| Bazex J, Baran R, Monbrun F, Grigorieff-Larrue N, Marguery MC. Hereditary distal onycholysis—a case report. Clin Exp Dermatol. 1990;15(2):146-8. DOI 10.1111/j.1365-2230.1990.tb02054.x | 2347107 | Third family; abstract establishes autosomal dominant inheritance, slower nail growth, scleronychia, straight/concave proximal detachment edge, palmoplantar hyperhidrosis, cold sensitivity; nail lesions isolated; "only the third report of such an onychopathy." Basis of the OMIM definition. |
| Khan S et al. Genetics of human isolated hereditary nail disorders. Br J Dermatol. 2015;173(4):922-9. DOI 10.1111/bjd.14023 | 26149975 | Review placing NDNC5 in the OMIM NDNC1–10 classification; cited by the Disease Ontology definition; notes known NDNC genes are nail-bed-expressed developmental genes. |
| Green J et al. J Investig Dermatol Symp Proc. 2003;8(1):121-5. DOI 10.1046/j.1523-1747.2003.12185.x | 12895008 | Differential diagnosis: syndromic AD ectodermal dysplasia with distal onycholysis plus hypotrichosis ± cleft lip/palate (listed under the MedGen NDNC5 record). |

**Database sources consulted this session:** [MedGen 318994](https://www.ncbi.nlm.nih.gov/medgen/318994) · [Disease Ontology DOID:0080083](https://disease-ontology.org/term/DOID:0080083/) · [EBI OLS4 MONDO:0008125](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008125) · [HPO/Monarch annotations for OMIM:164800](https://ontology.jax.org/api/network/annotation/OMIM%3A164800) · [Altmeyers Encyclopedia: Hereditary distal onycholysis with scleronychia](https://www.altmeyers.org/en/dermatology/hereditary-distal-onycholysis-with-scleronychia-132430) · [MGI disease page OMIM:164800](https://www.informatics.jax.org/disease/OMIM:164800) · NCBI E-utilities (PubMed records 2347107, 12895008, 26149975, 5926726, 1213896) · [MedGen C3277900 (NDNC4, consulted for contrast)](https://www.ncbi.nlm.nih.gov/medgen/C3277900) · [MSD Manuals nail disorders overview](https://www.msdmanuals.com/professional/dermatologic-disorders/nail-disorders/overview-of-nail-disorders). Access failures to note: omim.org itself returned 403 (entry content was obtained via its verbatim reproduction in MedGen and secondary OMIM-derived sources), and the GARD page for ID 24602 returned 404.

**Curation caveats for the knowledge-base entry:** (1) the causal gene field must remain empty — any gene assignment would be unsupported; (2) the HPO annotation set formally contains only HP:0008400, HP:0007410 (Occasional), and HP:0000006 — the additional phenotype terms suggested in §3 (HP:0008383, HP:0003401, HP:0030805, HP:0001795, HP:0001805-as-thick-nail) are literature-derived proposals, with HP:0001795 and HP:0001805 flagged as inexact matches; (3) one search result attributed the "mother and 2 children" pedigree summary to OMIM via a mirror site rather than omim.org directly, so that phrasing should be re-verified against the live OMIM entry before being quoted as OMIM text.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26149975` *(abstract only)*: "A nonsyndromic congenital nail disorder that is characterized by a decreased growth rate, thick and hard nails, and a straight or concave proximal edge of detachment"
  - closest text in source: "'Nail disorder, nonsyndromic congenital' (OMIM; Online Mendelian Inheritance in Man) is subclassified into 10 different types"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 15 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0007410` (4 mentions) - the report calls it "Palmoplantar hyperhidrosis", "Occasional"; HP calls it **Palmoplantar hyperhidrosis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0007410` - called "Palmoplantar hyperhidrosis", "Occasional"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:164800` (12 mentions)
- `DOID:0080083` (8 mentions), reported as "Disease Ontology"
- `GARD:0024602` (1 mention)
- `Orphanet:79369` (1 mention)
- `DOID:0080683` (1 mention), reported as "nonsyndromic congenital nail disorder"
- `DOID:0050736` (2 mentions), reported as "autosomal dominant disease"