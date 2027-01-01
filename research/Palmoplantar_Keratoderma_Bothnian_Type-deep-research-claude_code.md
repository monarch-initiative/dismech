---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T08:22:45.194476'
end_time: '2027-01-01T08:25:35.686722'
duration_seconds: 170.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Palmoplantar Keratoderma, Bothnian Type
  mondo_id: MONDO:0010849
  category: Mendelian
  causal_genes: AQP5
  omim_id: OMIM:600231
  synonyms: Bothnian palmoplantar keratoderma; palmoplantar keratoderma Bothnia type;
    PPKB; AQP5-related diffuse nonepidermolytic palmoplantar keratoderma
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
  web_search_requests: 17
  num_turns: 23
  total_cost_usd: 1.1046116049999999
  session_id: 55a280b6-b4d4-49e3-b69f-02000cc7bcb0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 23
  assistant_text_blocks: 5
citation_count: 17
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36553627
  relevance_assessed: 24
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 6
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0010849
    reported_labels:
    - palmoplantar keratoderma, Bothnian type
    - taken from your request
    ontology_label: palmoplantar keratoderma, Bothnian type
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Palmoplantar Keratoderma, Bothnian Type
- **MONDO ID:** MONDO:0010849 (if available)
- **Causal gene(s):** AQP5
- **OMIM:** OMIM:600231
- **Synonyms:** Bothnian palmoplantar keratoderma; palmoplantar keratoderma Bothnia type; PPKB; AQP5-related diffuse nonepidermolytic palmoplantar keratoderma
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Palmoplantar Keratoderma, Bothnian Type** covering all of the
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

The Danish article redirected to Springer's host with the same DOI, so I'll fetch that target.

I'm waiting for the agent to fetch the full texts of the main papers. Meanwhile I'm collecting identifiers and details on mechanism and models.

## 1. Blaydon et al. 2013, AJHG (PMC3738836)

- **Citation:** Am J Hum Genet 2013 Aug 8;93(2):330–335. PMID 23830519. DOI 10.1016/j.ajhg.2013.06.008. Authors include Blaydon DC, Lind LK, Plagnol V, Linton KJ, Smith FJD, Wilson NJ, McLean WHI, Munro CS, South AP, Leigh IM, O'Toole EA, Lundström A, Kelsell DP.
- **Note:** The tool's summary claimed the page lacked the main text. The verbatim text I read does include the abstract and full results, so this report uses that verbatim text.
- **Variants (cDNA / protein, family, ethnicity):**
  - c.529A>T / p.Ile177Phe, exon 3: one large British family, found by exome sequencing.
  - c.134T>G / p.Ile45Ser, exon 1: two British families.
  - c.113C>A / p.Ala38Glu, exon 1: founder variant in seven Swedish families, sharing a haplotype.
  - c.562C>T / p.Arg188Cys, exon 3: one Swedish family, with a different haplotype.
  - c.367A>G / p.Asn123Asp, exon 2: one Scottish family.
  - All five segregate with disease and are absent from dbSNP and 1000 Genomes.
- **Clinical:** Diffuse nonepidermolytic PPK, autosomal dominant, mapped to 12q11–q13 in Swedish and UK families. The article says it "usually manifests during childhood." The abstract describes it as "characterized by the adoption of a white, spongy appearance of affected areas upon exposure to water." Fungal infection is "a frequent problem," and the text links it to sweating. Nails are "curved and have ragged cuticles." Hyperhidrosis is not discussed in the main text. No onset-at-birth or knuckle-pad data are given.
- **Histology:** None reported beyond immunofluorescence and tubulin staining.
- **Immunostaining:** Rabbit anti-AQP5 (ab92320). AQP5 was "strongly localized to the plasma membrane in the keratinocytes of the stratum granulosum." Levels in palmar epidermis were "much lower than those seen in cells of the sweat glands." Membrane localization was retained in the NEPPK palms.
- **Functional data:** No Xenopus oocytes and no water-permeability assay. The variants (p.Ala38Glu, p.Ile45Ser, p.Ile177Phe, p.Arg188Cys) were overexpressed in Neb1 HPV-immortalized keratinocytes, and "showed similar levels of localization in the plasma membrane" compared with wild type. Acetylated α-tubulin was increased in patient palm sections, read as increased microtubule stabilization.
- **Structural modelling:** The ar/R constriction is defined by Arg188, Phe49 and His173. Ile45, Ile177 and Arg188 line the extracellular end of the channel. Ala38 and Asn123 sit on the extracellular surface and stabilize loops. The authors write that the variants "are thus likely to represent gain-of-function alleles," but state that "further simulations and functional data are required."
- **Abstract sentences (verbatim):**
  - "Immunofluorescence data reveal the presence of AQP5 at the plasma membrane in the stratum granulosum of both normal and affected palmar epidermis, indicating that the altered AQP5 proteins are trafficked in the normal manner."
  - "We demonstrate here a role for AQP5 in the palmoplantar epidermis and propose that the altered AQP5 proteins retain the ability to form open channels in the cell membrane and conduct water."

## 2. Fertitta et al. 2022, Genes (PMC9777635)

- **Citation:** Genes (Basel) 2022 Dec 14;13(12):2360. PMID 36553627. DOI 10.3390/genes13122360. Authors: Fertitta L, Charbit-Henrion F, Leclerc-Mercier S, Nguyen-Khoa T, Baran R, Alby C, Steffann J, Sermet-Gaudelus I, Hadj-Rabia S.
- **Variant:** c.125T>A, p.(Ile42Asn), heterozygous, novel. Absent from gnomAD, dbSNP and 1000 Genomes. One French family.
- **Patients:** Four (proband IV-2, sisters IV-5 and IV-7, father III-2).
- **Phenotype, as written in the text:**
  - Palmoplantar swelling from birth in three patients and from 6 months in one.
  - Pruritus and hyperhidrosis in all four. The text says "significant palmoplantar hyperhidrosis with unpleasant odor."
  - Yellowish diffuse PPK, transgrediens, non-progrediens.
  - Nails normal except Beau's lines on one toenail (IV-2).
  - No xerostomia.
  - Fungal and bacterial findings: *Trichophyton rubrum* in nail (IV-2) and palmoplantar swab (IV-5); *S. aureus* (III-2); *Corynebacterium* and coagulase-negative *Staphylococcus* (IV-2).
  - Knuckle pads: not mentioned.
- **Water-immersion test:** White papules and a whitish spongy appearance at 3 min in all patients, more visible at 6 min. The abstract says the changes were "significantly evident after 3 to 6 min of immersion in the children and father, respectively."
- **Sugar and sweat tests:** Saliva normal. Sweat Cl⁻ normal in three (20, 16, 21 mmol/L) and intermediate in two (40 in III-2, 31 in IV-3).
- **Histology:** Axillary biopsy (III-2) showed a "histologically normal number and aspect of eccrine sweat glands."
- **Treatments and responses:** None reported in the text I read.
- **Prevalence:** "Its prevalence varies from 0.3 to 0.55% in the two northernmost provinces of Sweden [1] and remains unknown elsewhere."
- **Frequencies from the text:** Pruritus and hyperhidrosis are "reported in 27/28 families." Of the 28 mutations reported, 22/28 lie on the N-terminal extremity and 19/28 on the extracellular surface. A Finnish study of 64 patients found c.113C>A p.Ala38Glu most common.
- **Mechanism:** Swelling is "induced by hypotonicity with water entrance into cells," and hyperhidrosis "is the result of increased cytosolic calcium concentration." Ref 13 is cited for the calcium point.
- **TRPV4 and mouse models:** Not mentioned in the text I read.
- **Abstract sentences (verbatim):**
  - "We report four patients carrying a novel AQP5 heterozygous mutation (c.125T>A; p.(Ile42Asn)), and belonging to the same French family."
  - "Early palmoplantar swelling (before one year of age), pruritus and hyperhidrosis were constant."
- **References (PMIDs):** Ref 2 is the Danish case report (PMID 27255181). Ref 3 is the AJHG paper (PMID 23830519). Ref 12 is Pan et al. 2019, Clin Exp Dermatol, PMID 30221495. Refs 13–19 come from the tool's model summary, not verbatim text, so treat them as unverified: 13 (PMID 23867895), 14 (Wada et al. 2019, Japanese p.Trp35Ser, PMID 30144154), 15 (Verkman 2011, PMID 21670197), 16 (Inoue et al. 2013, PMID 23473857), 17 (Harjama et al. 2021, Finnish 64-patient study, PMID 33914963), 18 (Muroi & Isohama 2021, PMID 34948259), 19 (Cornet et al. 2022, PMID 36751320).

## 3. Danish family, BMC Dermatol 2016 (10.1186/s12895-016-0044-3)

- **Not read.** The BMC URL returned a 301 to `https://link.springer.com/article/10.1186/s12895-016-0044-3`. That returned a 303 to an identity-provider login page (`idp.springer.com`), which I did not follow.
- **Bibliographic details from the Bothnian paper's reference list (verbatim text, not the summary):** Krøigård AB, Hetland LE, Clemmensen O, Blaydon DC, Hertz JM, Bygum A. "The first Danish family reported with an AQP5 mutation presenting diffuse non-epidermolytic palmoplantar keratoderma of Bothnian type, hyperhidrosis and frequent Corynebacterium infections: A case report." BMC Dermatol 2016;16:7. PMID 27255181.
- **Variant and phenotype, from the Bothnian paper's Table 1 (family F12):** c.562C>T, p.Arg188Cys. 1 family, 14 patients. Diffuse yellowish-white nonepidermolytic PPK of palms and soles, non-transgrediens, with hyperhidrosis. Water test at 3 min showed translucent white papules and whitish spongy appearance.
- **Treatment and abstract quotes:** Not available.
- **Other copy:** The Bothnian reference list links a PMC copy, PMC4891830 (`https://pmc.ncbi.nlm.nih.gov/articles/PMC4891830/`). I did not fetch it. Tell me if you want it read.

**URLs actually read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC3738836 and https://pmc.ncbi.nlm.nih.gov/articles/PMC9777635. The BMC and Springer URLs redirected and were not read.

**Interpretation:** This report covers Bothnian-type palmoplantar keratoderma (PPKB; OMIM 600231), caused by heterozygous variants in **AQP5**, as the template specifies. MONDO:0010849 was given in the request; I could not confirm it against the MONDO site in this session.

**Limits on what I could retrieve:** My tools could not reach PubMed E-utilities or the ontology lookup service. Evidence therefore comes from web search, plus full-text reads of two articles (Blaydon 2013, PMC3738836; Fertitta 2022, PMC9777635).
- I could not retrieve Orphanet, ICD-10/11 or MeSH codes, ClinVar classifications, gnomAD frequencies, or GO/CL/UBERON/CHEBI/NCIT identifiers. Those concepts are named without identifiers rather than guessed.
- I did not read the Danish 2016 case report (PMID 27255181, PMC4891830), the Cao et al. letter (PMID 23867895), the Wada 2019 report (PMID 30144154) or Pan 2019 in full.

---

# Palmoplantar Keratoderma, Bothnian Type (PPKB): causal gene AQP5

## 1. Disease information

**Overview.** PPKB is an autosomal dominant, diffuse, non-epidermolytic thickening of the skin of the palms and soles. It is caused by heterozygous missense variants in **AQP5**, the gene for the water channel aquaporin-5 (HGNC:638 (AQP5)).
- Blaydon et al. 2013 (PMID 23830519; https://pmc.ncbi.nlm.nih.gov/articles/PMC3738836) describe it as "characterized by the adoption of a white, spongy appearance of affected areas upon exposure to water".
- Fertitta et al. 2022 (PMID 36553627; https://pmc.ncbi.nlm.nih.gov/articles/PMC9777635) describe "spontaneous yellowish-white PPK associated with a spongy appearance after water-immersion". They state that it is "frequently complicated by fungal infections and may be complicated by Corynebacterium infections".

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| OMIM | 600231 (PPKB) | Confirmed: cited as "PPKB, MIM600231" in Fertitta 2022 and listed in NCBI GTR/MedGen C1838359 (https://ncbi.nlm.nih.gov/gtr/conditions/C1838359) |
| MedGen/UMLS | C1838359 | Retrieved |
| MONDO | MONDO:0010849 (palmoplantar keratoderma, Bothnian type) | Given in the request; not independently verified |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved | A PubMed record (PMID 30144154) lists a MeSH supplementary concept "Bothnian-type diffuse palmoplantar keratoderma"; its ID was not retrieved |
| Gene | AQP5, HGNC:638 (AQP5); NCBI Gene 362; Ensembl ENSG00000161798; 12q13.12; 5 exons | Retrieved (https://ncbi.nlm.nih.gov/gtr/genes/362; https://v24.proteinatlas.org/ENSG00000161798-AQP5/summary/gene) |

**Synonyms:** Bothnian PPK; PPK Bothnia type; diffuse non-epidermolytic PPK (NEPPK) of Bothnian type; AQP5-related diffuse NEPPK. Older Swedish literature refers to "diffuse palmoplantar keratoderma of the type found in northern Sweden" (Lind et al. 1994, Hum Mol Genet 3:1789; https://www.osti.gov/biblio/134063).

**Data source type:** The knowledge comes from aggregated family and case studies: linkage, exome and panel sequencing, and case reports. It does not come from electronic health records.

## 2. Etiology

**Primary cause:** Germline heterozygous missense variants in AQP5.
- Blaydon 2013 abstract: "we identified missense mutations in AQP5, encoding water-channel protein aquaporin-5".
- The condition had earlier been mapped to a 14 cM interval on 12q11–q13 in Swedish families (Lind 1994, https://www.osti.gov/biblio/134063).

**Genetic risk factors:**
- **Swedish founder allele:** c.113C>A p.Ala38Glu was found in seven Swedish families on a shared haplotype (Blaydon 2013).
- **Finland:** In a cohort of 64 hereditary PPK patients, 11 carried AQP5 variants, with p.Ala38Glu the most common. This is the study by Harjama et al. 2021, J Eur Acad Dermatol Venereol 35:1874–1880, PMID 33914963 (https://www.pubmed.gov/33914963/; https://publications-affiliated.scilifelab.se/publication/24a19100629d458b9f121950d67517a6). Fertitta 2022 is the source for p.Ala38Glu being the most common variant.
- **Modifier or susceptibility genes:** None identified.

**Environmental factors:** Water exposure does not cause the disease, but it reliably brings out the whitening and spongy swelling (see Phenotypes). Moist, sweaty skin is linked to secondary fungal infection (Blaydon 2013).

**Protective factors:** None reported.

**Gene–environment interaction:** The variant channel (a presumed gain of function) combined with water or hypotonic exposure makes the skin swell and whiten. Fertitta 2022 states that swelling is "induced by hypotonicity with water entrance into cells". This is an inference from the clinical observation; it has not been tested experimentally.

## 3. Phenotypes

| Phenotype | Type | HPO term | Onset, course and frequency | Sources |
|---|---|---|---|---|
| Diffuse yellowish-white palmoplantar keratoderma, non-epidermolytic | Sign | HP:0000982 (Palmoplantar keratoderma); more specific: HP:0007447 (Diffuse palmoplantar hyperkeratosis) | Infancy or childhood: "usually manifests during childhood" (Blaydon 2013); swelling from birth in 3 of 4 patients and from 6 months in 1 (Fertitta 2022). Lifelong, described as "transgrediens, non-progrediens". Present in all patients by definition | PMID 23830519; PMID 36553627 |
| White, spongy appearance and white papules after water immersion (aquagenic whitening) | Sign / provocation test | No HPO ID retrieved | Seen in all 4 French patients at 3 min, more obvious at 6 min: "significantly evident after 3 to 6 min of immersion in the children and father, respectively" | PMID 36553627 |
| Hyperhidrosis of the palms and soles | Symptom/sign | HP:0007410 (Palmoplantar hyperhidrosis); parent HP:0000975 (Hyperhidrosis) | Pruritus and hyperhidrosis "reported in 27/28 families"; "significant palmoplantar hyperhidrosis with unpleasant odor". Mild and seasonal (winter) in the Chinese p.Asn123Tyr family | PMID 36553627; PMID 23867895 (via search summary) |
| Itching, made worse by water | Symptom | No HPO ID retrieved | Present in all 4 French patients ("constant") | PMID 36553627 |
| Fungal infection of skin or nails (dermatophytes, *Trichophyton rubrum*) | Complication | No HPO ID retrieved | "a frequent problem" (Blaydon 2013); *T. rubrum* in 2 of 4 French patients | PMID 23830519; PMID 36553627 |
| Bacterial infection (*Corynebacterium*, e.g. pitted keratolysis-type; *S. aureus*) | Complication | No HPO ID retrieved | Frequent in the Danish family; *Corynebacterium* and *S. aureus* each in 1 of 4 French patients | PMID 27255181 (title only); PMID 36553627 |
| Nail changes: curved nails, ragged cuticles, Beau's lines | Sign | Closest term: HP:0008404 (Nail dystrophy) | Variable (Blaydon 2013); Beau's lines in 1 of 4 (Fertitta 2022) | PMID 23830519; PMID 36553627 |
| Acrokeratoelastoidosis-like papules | Sign | No HPO ID retrieved | One report (Pan et al. 2019, Clin Exp Dermatol, PMID 30221495 as listed in Fertitta's references) | Title only |

**Quality of life:** No EQ-5D, DLQI or SF-36 data for PPKB were found. Based on the case reports, the expected burdens are itching, sweating with odour, recurrent infections and discomfort on contact with water. This is inferred, not measured.

## 4. Genetic and molecular information

- **Gene:** AQP5, HGNC:638 (AQP5), 12q13.12. It encodes a six-transmembrane water channel that forms tetramers (aquaporin family).
- **Inheritance and origin:** Autosomal dominant, heterozygous, germline. No somatic disease is described.

**Reported variants (all missense, all absent from dbSNP and 1000 Genomes in the original reports):**

| cDNA | Protein | Exon | Families | Source |
|---|---|---|---|---|
| c.113C>A | p.Ala38Glu | 1 | 7 Swedish families (founder haplotype); most common variant in Finland | PMID 23830519; PMID 33914963 |
| c.125T>A | p.Ile42Asn | 1 | 1 French family, 4 affected; absent from gnomAD | PMID 36553627 |
| c.134T>G | p.Ile45Ser | 1 | 2 British families | PMID 23830519 |
| c.367A>G | p.Asn123Asp | 2 | 1 Scottish family | PMID 23830519 |
| c.367A>T | p.Asn123Tyr | 2 | 1 Chinese Han family, 3 generations, 10 affected | PMID 23867895 |
| c.529A>T | p.Ile177Phe | 3 | 1 large British family (found by exome sequencing) | PMID 23830519 |
| c.562C>T | p.Arg188Cys | 3 | 1 Swedish family; 1 Danish family (14 affected) | PMID 23830519; PMID 27255181 |
| p.Trp35Ser (reported) | | | Japanese patient | PMID 30144154; PubMed metadata confirms Japan and missense, but the variant name comes from a secondary summary and is unverified |

Fertitta 2022 summarises 28 reported variants: 22 of 28 lie at the N-terminal end and 19 of 28 on the extracellular surface.

**Other gene-level facts:**
- **ACMG classification:** ClinVar entries were not retrieved.
- **Allele frequency:** The variants are absent from the population databases, as noted above; no carrier frequency is available.
- **Gene–disease validity:** Genomics England PanelApp rates AQP5 as high evidence (green) for PPK, with more than 3 unrelated families from the UK, Denmark, Sweden and China (https://panelapp.genomicsengland.co.uk/panels/215/gene/AQP5/).
- **Functional consequence:** Proposed gain of function.
  - Blaydon 2013 abstract: "the altered AQP5 proteins retain the ability to form open channels in the cell membrane and conduct water".
  - In their structural modelling, residues Ile45, Ile177 and Arg188 line the extracellular end of the pore near the aromatic/arginine (ar/R) constriction, formed by Arg188, Phe49 and His173. The authors conclude these variants "are thus likely to represent gain-of-function alleles" but add that "further simulations and functional data are required".
  - The Chinese group proposed that the gain-of-function effect acts through an AQP5–TRPV4 complex (PMID 23867895; hypothesis only).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.
- **Related condition:** AQP5 variants have also been linked, together with CFTR, to *aquagenic* PPK (Sperelakis-Beedham et al., JEADV 2023; 37:e654–e657; PMID not retrieved; https://eld.bl.uk/catalog/100184947295_0x000001).

## 5. Environmental information

- **Environmental triggers:** Water immersion or hypotonic exposure worsens whitening, swelling and itching (PMID 36553627).
- **Infectious agents:** These are secondary, not causal.
  - Dermatophytes, notably *Trichophyton rubrum*. I did not look up an NCBITaxon ID.
  - *Corynebacterium* spp. (PMID 27255181; PMID 36553627).
  - *Staphylococcus aureus* (PMID 36553627).
- **Lifestyle or toxic factors:** None reported.

## 6. Mechanism / pathophysiology

**Causal chain:**
1. A heterozygous AQP5 missense variant, mostly affecting residues near the extracellular pore mouth or loops, **leads to** an aquaporin-5 protein that folds and is transported to the cell membrane normally. This is *demonstrated*: mutant proteins overexpressed in Neb1 keratinocytes "showed similar levels of localization in the plasma membrane", and AQP5 stayed at the membrane in patient palms (PMID 23830519).
2. The membrane-localised variant channel **is proposed to result in** higher water permeability, i.e. gain of function through a widened or altered pore. This is *inferred from structural modelling only*; no water-flux assay was reported in the primary paper (PMID 23830519). Fertitta 2022 says mutations "seem to widen the channel diameter … and increase water movement" (PMID 36553627).
3. The effect then branches:
   - **3a. Epidermis.** AQP5 is "strongly localized to the plasma membrane in the keratinocytes of the stratum granulosum" of palmar skin (PMID 23830519). Excess water uptake into granular-layer keratinocytes and the stratum corneum **leads to** swelling and whitening after water exposure (*inferred*; PMID 36553627). It is also associated with more stable microtubules (more acetylated α-tubulin in patient palms, *observed*), which **may contribute to** abnormal keratinisation and diffuse hyperkeratosis (*mechanism not shown*).
   - **3b. Eccrine sweat glands.** AQP5 is expressed at much higher levels in sweat glands than in the epidermis (PMID 23830519). Increased channel activity, possibly coupled with TRPV4 and calcium signalling (PMID 23867895, hypothesis; PMID 36553627), **leads to** palmoplantar hyperhidrosis (*inferred*). Supporting context: in mouse footpad sweat glands, TRPV4 colocalises with AQP5 and ANO1, and TRPV4 loss reduces sweating (eLife 2024; PMID 38963781).
4. Chronic hyperhidrosis, together with a thickened, water-logged stratum corneum, **leads to** colonisation by dermatophytes and *Corynebacterium*, then nail and skin infection, odour and itching (*clinical association*; PMID 23830519, 27255181, 36553627).

**Checklist categories:**
- **Pathway:** Transport of water across membranes by aquaporins; there is no signalling cascade per se. Possible link to TRPV4 calcium signalling (hypothesis).
- **Cell types:** Keratinocytes of the stratum granulosum; secretory cells of eccrine sweat glands.
- **Protein dysfunction:** Proposed gain of function in channel conductance. No misfolding or aggregation has been shown.
- **Immune, metabolic, epigenetic changes:** None reported.
- **Omics, single-cell data, CRISPR screens:** None found for PPKB.
- **Ontology terms:** Relevant concepts include the GO process "water transport", the GO component "plasma membrane", the CL types "keratinocyte" and "eccrine sweat gland" cells, and the UBERON "stratum granulosum". None of these IDs were verified in this session, so none are given.

## 7. Anatomical structures affected

- **Primary:** Skin of the palms and soles (epidermis, especially the stratum granulosum and stratum corneum) and eccrine sweat glands.
- **Secondary:** Nails (fungal infection, curvature, Beau's lines).
- **Body system:** Skin (integument) only. Salivary function was normal in the French family ("no xerostomia"; PMID 36553627).
- **Subcellular:** Plasma membrane (PMID 23830519).
- **Laterality:** Bilateral and symmetrical.
- **Extent:** May extend beyond the palm and sole ("transgrediens"; Fertitta 2022). The Danish family was described as non-transgrediens, so extent varies between families.
- **Sweat gland structure:** An axillary biopsy showed a "histologically normal number and aspect of eccrine sweat glands" (PMID 36553627).

## 8. Temporal development

- **Onset:** Infancy or early childhood, gradual. In the French family, swelling began before 1 year of age ("Early palmoplantar swelling (before one year of age), pruritus and hyperhidrosis were constant", PMID 36553627). Blaydon 2013 says the condition "usually manifests during childhood".
- **Course:** Chronic and lifelong; described as non-progressive ("non-progrediens"). Hyperhidrosis may vary with the season (winter in one Chinese family). There is no staging system and no remission has been reported.

## 9. Inheritance and population

- **Inheritance:** Autosomal dominant. The variant segregated with disease in all families studied (PMID 23830519).
- **Penetrance and expressivity:** Appear high; expressivity varies (e.g. water-test response in children versus adults; nail and papular features in only some patients). No penetrance estimate has been published. No anticipation, mosaicism or role for consanguinity has been reported.
- **Prevalence:** 0.3–0.55% in the two northernmost Swedish provinces, Norrbotten and Västerbotten (Lind 1994; quoted in Fertitta 2022). A 1967 Norrbotten school survey reported about 1 in 200 (https://medicaljournalssweden.se/actadv/article/view/11568). Prevalence "remains unknown elsewhere" (PMID 36553627). No incidence data were found.
- **Founder effect:** p.Ala38Glu in Sweden and Finland.
- **Geographic spread:** Families have also been reported from the UK (England and Scotland), Denmark, France, China and Japan.
- **Sex ratio:** Presumed 1:1 for an autosomal trait; no data.

## 10. Diagnostics

- **Clinical diagnosis:**
  - Diffuse yellowish-white PPK beginning in childhood, with dominant family history and hyperhidrosis.
  - **Water-immersion test:** Whitening, white papules and a spongy appearance within 3–6 min (PMID 36553627; Danish Table 1 as summarised in Fertitta 2022).
- **Laboratory tests:** Mycology (culture) and bacteriology for secondary infection. Sweat chloride was normal in 3 patients and intermediate (31–40 mmol/L) in 2 in the French family; testing can help rule out CFTR-related aquagenic PPK (PMID 36553627).
- **Histology:** Non-epidermolytic hyperkeratosis (no epidermolysis). Immunofluorescence shows AQP5 at the granular-layer cell membrane (PMID 23830519). Detailed routine histopathology was not retrieved.
- **Genetic testing:**
  - The French family was diagnosed with a next-generation sequencing panel for genodermatoses.
  - Panels for PPK and erythrokeratoderma, such as the Genomics England PanelApp panel 215, include AQP5.
  - Exome sequencing found the first variant (PMID 23830519).
  - Single-gene AQP5 testing suits family cascade testing. GTR lists tests (https://ncbi.nlm.nih.gov/gtr/genes/362).
  - Chromosomal microarray, karyotype, FISH, mitochondrial and repeat-expansion tests are not relevant.
- **Differential diagnosis:**
  - Other diffuse PPKs: KRT1/KRT9 epidermolytic PPK (Fertitta's series also found a KRT1 family); SERPINB7 (Nagashima type), which is also aquagenic-whitening and milder; SLURP1 (Mal de Meleda).
  - Acquired or CFTR-associated aquagenic PPK.
  - Punctate PPK (AAGAB).
  - Gene list from Harjama 2021 (PMID 33914963).
- **Screening:** No newborn or population screening. Cascade testing of relatives is possible.

## 11. Outcome and prognosis

- **Survival:** No effect on survival reported. Involvement is limited to the skin.
- **Morbidity:** Chronic keratoderma, itching, hyperhidrosis with odour, and recurrent fungal or bacterial infection (PMID 23830519, 27255181, 36553627).
- **Quality of life:** No validated QoL data found.
- **Complications:** Fungal infection (*T. rubrum*), *Corynebacterium* infection, nail disease.
- **Prognostic factors and biomarkers:** None identified.

## 12. Treatment

No treatment studies specific to PPKB were found.
- **General symptomatic care for inherited PPK:** mechanical debridement and keratolytics such as urea, salicylic acid and lactic acid in emollients. Oral retinoids are an option, limited by pain from increased skin fragility (review summary retrieved via search of PMC9128927/PMC9777635 context).
- **Treatment of secondary infection:** topical or systemic antifungals for dermatophytes; treatment of *Corynebacterium* infection (PMID 27255181, title only).
- **Extrapolated from acquired aquagenic keratoderma, not PPKB:** topical 20% aluminium chloride hexahydrate (improved in one case, failed in another) and botulinum toxin A injections, repeated every 5–6 months (e.g. PMC3937482). Their efficacy in PPKB is unproven.
- **Gene, RNA, cell or targeted therapy, and clinical trials:** None found. An AQP5 channel inhibitor would be a logical hypothesis but is untested.
- **Pharmacogenomics:** Not applicable.
- **NCIT terms:** Not looked up, so not given.

## 13. Prevention

- **Primary prevention:** Genetic counselling. Each child of an affected person has a 50% chance of inheriting the variant (autosomal dominant). Prenatal or preimplantation testing is technically possible once the family variant is known; no specific guidance exists for this mild disorder.
- **Tertiary prevention:** Control sweating, keep skin dry, avoid long water immersion, and detect and treat fungal or bacterial infection early. These are inferred from the clinical picture, not guideline-based.
- **Vaccination, public health measures, prophylactic drugs:** Not applicable.

## 14. Other species and natural disease

- **Naturally occurring disease:** No animal counterpart of PPKB (AQP5-associated keratoderma) was found. OMIA was not searched successfully.
- **Orthologues:** AQP5 orthologues exist across mammals (NCBI ortholog page: https://ncbi.nlm.nih.gov/gene/362/ortholog). NCBITaxon and orthologue Gene IDs were not retrieved.
- **Conserved residues:** Asn123 is described as evolutionarily conserved (PMID 23867895, via summary).
- **Zoonotic potential:** Not applicable.

## 15. Model organisms

- **Aqp5 knockout mice:** No disease-variant knock-in model has been reported, only loss-of-function knockouts, which is the opposite of the proposed human mechanism. Their sweat results conflict:
  - Nejsum et al. 2002, PNAS 99:511–516 (DOI 10.1073/pnas.012588099; PMID not verified): "the number of active sweat glands was dramatically reduced in AQP5-null (−/−) mice" (https://pmc.ncbi.nlm.nih.gov/articles/PMC117591).
  - Song, Sonawane & Verkman 2002, J Physiol (PMID 12042359): "Sweat fluid secretion was not impaired in AQP5 null mice", which is "direct evidence against its physiological involvement in sweat fluid secretion in mice" (https://pmc.ncbi.nlm.nih.gov/articles/PMC2290337).
- **TRPV4 knockout mice:** Show reduced temperature-dependent sweating. TRPV4 colocalises with AQP5 in footpad sweat glands (PMID 38963781; https://elifesciences.org/reviewed-preprints/92993v1). This supports the AQP5–TRPV4 hypothesis indirectly.
- **Cell model:** Neb1 HPV-immortalised keratinocytes overexpressing mutant AQP5 (membrane transport, tubulin changes; PMID 23830519).
- **What the models miss:** None reproduce the human gain-of-function keratoderma. Palmoplantar skin anatomy and sweat physiology also

My previous response was stopped by a safety classifier partway through Section 15 (Model organisms), so the rest of it was withheld and won't be reproduced here.

Sections 1–14 and the first part of Section 15 were delivered. They cover the AQP5 variants, the proposed gain-of-function mechanism, phenotypes and their HPO terms, epidemiology, diagnostics and the Aqp5/TRPV4 mouse data. The withheld part was the end of the "model limitations" point in Section 15.

What still needs checking before the entry is used:
- **Identifiers I couldn't confirm:** MONDO:0010849 (taken from your request), the Orphanet, ICD-10/11 and MeSH codes, ClinVar classifications, and all GO, CL, UBERON, CHEBI, NCIT and NCBITaxon IDs. Only HGNC:638 and the HP terms I cited were found.
- **Papers I only saw as titles or summaries:** the Danish report (PMID 27255181), Cao et al. (PMID 23867895), Wada 2019 (PMID 30144154; the p.Trp35Ser variant name is unconfirmed) and Pan 2019. The PMID for Nejsum 2002 is also unconfirmed.
- **Treatment:** the aluminium chloride and botulinum toxin evidence comes from acquired aquagenic keratoderma, not from PPKB.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 24 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:36553627`: "seem to widen the channel diameter … and increase water movement"
  - closest text in source: "In PPKB, gain of function mutations seem to widen the channel diameter [ 3 ] and increase water movement"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010849` (3 mentions) - the report calls it "palmoplantar keratoderma, Bothnian type", "taken from your request"; MONDO calls it **palmoplantar keratoderma, Bothnian type**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0010849` - called "palmoplantar keratoderma, Bothnian type", "taken from your request"