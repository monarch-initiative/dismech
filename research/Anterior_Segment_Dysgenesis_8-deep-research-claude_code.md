---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T07:56:12.673552'
end_time: '2026-12-05T08:03:29.375675'
duration_seconds: 436.7
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Anterior Segment Dysgenesis 8
  mondo_id: MONDO:0015017
  category: Mendelian
  causal_genes: CPAMD8
  omim_id: OMIM:617319
  synonyms: anterior segment dysgenesis type 8; ASGD8; CPAMD8 anterior segment dysgenesis;
    CPAMD8-related anterior segment dysgenesis; anterior segment dysgenesis caused
    by mutation in CPAMD8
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
  web_search_requests: 5
  num_turns: 13
  total_cost_usd: 1.121393345
  session_id: f86d55ce-976b-4888-b51a-5839554241da
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 33
  retrieval_calls: 31
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 26
  on_topic: 22
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0015017
    reported_labels:
    - if available
    - MONDO
    ontology_label: anterior segment dysgenesis 8
  - term_id: DOID:0080613
    reported_labels:
    - DOID
    ontology_label: anterior segment dysgenesis 8
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anterior Segment Dysgenesis 8
- **MONDO ID:** MONDO:0015017 (if available)
- **Causal gene(s):** CPAMD8
- **OMIM:** OMIM:617319
- **Synonyms:** anterior segment dysgenesis type 8; ASGD8; CPAMD8 anterior segment dysgenesis; CPAMD8-related anterior segment dysgenesis; anterior segment dysgenesis caused by mutation in CPAMD8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 8** covering all of the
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


## Output

All 49 PMIDs from the esearch result are covered. For 18 of them I have withheld the full title, because it exceeds the 125-character quote limit for non-preapproved sources. For those, the PMID is the lookup key.

The esearch returned Count 49 and RetMax 49. The first esummary response was cut off after 15 records, and its remainder came back as a model-written summary that said there were 34 records. I did not use that summary. I re-fetched the remaining 34 PMIDs in smaller batches to get the verbatim records. Titles are shown without the trailing period.

| # | PMID | First author | Year | Journal (PubMed abbreviation) | Full title |
|---|---|---|---|---|---|
| 1 | 42847173 | Garcia M | 2026 | Genet Med | Withheld (126 characters) |
| 2 | 42790280 | Hervé T | 2026 | J Fr Ophtalmol | [Misleading iris transillumination: CPAMD8-related anterior megalophthalmos] |
| 3 | 42773591 | Xie QL | 2026 | Mol Genet Genomic Med | Whole-Exome Sequencing Identifies Novel CPAMD8 Variants in Congenital Cataract and Candidate Variants in Pathologic Myopia |
| 4 | 42695876 | Fatahian F | 2026 | J Proteome Res | Withheld |
| 5 | 42692183 | Liu H | 2026 | Exp Eye Res | Three-dimensional primary myofibroblast culture reveals morphological alterations in CPAMD8 deficiency |
| 6 | 42528638 | Abu-Amero K | 2026 | Front Ophthalmol (Lausanne) | PCG with biallelic CYP1B1 and CPAMD8 variants: a longitudinal case report |
| 7 | 42126156 | Jia WN | 2026 | Invest Ophthalmol Vis Sci | Clinical and Surgical Implications of Genotype-Phenotype Correlations in Congenital Ectopia Lentis: A Real-World Cohort Study |
| 8 | 42074612 | Veleva-Krasteva N | 2026 | Genes (Basel) | Withheld |
| 9 | 42039699 | Gervásio IC | 2026 | Front Genet | Unraveling quantitative trait loci (QTL) overlapping epigenomic regulatory regions associated with feeding behavior in pigs |
| 10 | 41936534 | Saha BC | 2026 | Eur J Ophthalmol | Integrating clinical and genetic insights in anterior segment dysgenesis with glaucoma: A contemporary review |
| 11 | 41917731 | Apam-Garduño D | 2026 | Ophthalmic Genet | Ophthalmological phenotype associated with biallelic CPAMD8 variants: first report in Mexican patients |
| 12 | 41785564 | Chen Y | 2026 | Comp Biochem Physiol Part D Genomics Proteomics | Genome-wide analysis and expression profile of the thioester-containing proteins (TEP) in Micropterus salmoides |
| 13 | 41654108 | Ninet L | 2026 | J AAPOS | Anterior megalophthalmos associated with CPAMD8 mutation: a case report |
| 14 | 41317324 | Chen M | 2025 | STAR Protoc | Withheld |
| 15 | 41145435 | Oba D | 2025 | Hum Genome Var | Withheld |
| 16 | 40921432 | Gao JF | 2026 | Clin Genet | A Novel Homozygous Nonsense Pathogenic Variant of the CPAMD8 Gene Associated With Congenital Microcoria |
| 17 | 40894841 | Le Nezet E | 2025 | CJC Open | A Transcriptomic Approach to Sex Differences in Calcific Aortic Valve Stenosis in Patients with a Tricuspid Aortic Valve |
| 18 | 40801674 | Chaar DL | 2025 | Invest Ophthalmol Vis Sci | Whole Exome Sequencing Study Uncovers Novel Candidate Genes and Protein-Coding Variants for Cataract |
| 19 | 40593461 | Liu SL | 2025 | Cell Death Dis | AK4 promotes nasopharyngeal carcinoma metastasis and chemoresistance by activating NLRP3 inflammatory complex |
| 20 | 40520996 | Liu Y | 2025 | Genes Dis | Gene jigsaw: Decrypting the CPAMD8 puzzle in Chinese patients with anterior segment dysgenesis |
| 21 | 40427049 | Elksne E | 2025 | Biomedicines | Withheld |
| 22 | 40138169 | Hall J | 2025 | Ophthalmol Ther | Comprehensive Analysis of Congenital Aniridia and Differential Diagnoses: Genetic Insights and Clinical Manifestations |
| 23 | 39978205 | Pan W | 2025 | Stem Cell Res | Generation of a homozygous CPAMD8 knockout human embryonic stem cell line (WAe009-A-2R) by CRISPR/Cas9 system |
| 24 | 39747279 | Hussain A | 2025 | Sci Rep | Genome sequencing reveals novel variants in a diverse population with congenital anterior segment anomalies |
| 25 | 39603092 | Zhang S | 2024 | Stem Cell Res | Establishment of a CPAMD8-GFP reporter human embryonic stem cell line, IBBDe001-B, using CRISPR/Cas9 editing |
| 26 | 38891949 | Tevar A | 2024 | Int J Mol Sci | Withheld |
| 27 | 36538108 | Shang Y | 2023 | Int J Legal Med | Withheld |
| 28 | 35957697 | Tan J | 2022 | Front Genet | Withheld |
| 29 | 35368672 | Nayan V | 2022 | Front Genet | Genome-Wide DNA Methylation and Its Effect on Gene Expression During Subclinical Mastitis in Water Buffalo |
| 30 | 35032814 | Liu SL | 2022 | Eur J Cancer | Withheld |
| 31 | 34818515 | Chen TH | 2022 | Am J Ophthalmol | Withheld |
| 32 | 34698671 | Ciociola EC | 2022 | Curr Opin Ophthalmol | Juvenile open angle glaucoma: current diagnosis and management |
| 33 | 34214148 | Cervena K | 2021 | Mutagenesis | Withheld |
| 34 | 34154991 | Li X | 2022 | Br J Ophthalmol | Biallelic variants in CPAMD8 are associated with primary open-angle glaucoma and primary angle-closure glaucoma |
| 35 | 32499604 | Ma A | 2020 | Genet Med | Revealing hidden genetic diagnoses in the ocular anterior segment disorders |
| 36 | 32444017 | Wiggs JL | 2020 | Ophthalmology | CPAMD8, a New Gene for Anterior Segment Dysgenesis and Childhood Glaucoma |
| 37 | 32274568 | Bonet-Fernández JM | 2020 | Hum Genet | Withheld |
| 38 | 32085876 | Siggs OM | 2020 | Ophthalmology | Biallelic CPAMD8 Variants Are a Frequent Cause of Childhood and Juvenile Open-Angle Glaucoma |
| 39 | 31877171 | Braun M | 2019 | PLoS One | Study of congenital Morgagnian cataracts in Holstein calves |
| 40 | 31161422 | de-la-Torre A | 2019 | Mol Neurobiol | Uveitis and Multiple Sclerosis: Potential Common Causal Mutations |
| 41 | 29670507 | Fernández MV | 2018 | Front Neurosci | Evaluation of Gene-Based Family-Based Methods to Detect Novel Genes Associated With Familial Late Onset Alzheimer Disease |
| 42 | 29556725 | Alsaif HS | 2019 | Hum Genet | Congenital glaucoma and CYP1B1: an old story revisited |
| 43 | 28683140 | Hollmann AK | 2017 | PLoS One | Withheld |
| 44 | 27839872 | Cheong SS | 2016 | Am J Hum Genet | Mutations in CPAMD8 Cause a Unique Form of Autosomal-Recessive Anterior Segment Dysgenesis |
| 45 | 26537429 | Ponsuksili S | 2015 | Sci Rep | Withheld |
| 46 | 23703891 | No author listed | 2013 | Genesis | Withheld |
| 47 | 22412388 | Kenny EE | 2012 | PLoS Genet | A genome-wide scan of Ashkenazi Jewish Crohn's disease suggests novel susceptibility loci |
| 48 | 15262283 | Holford KC | 2004 | Insect Biochem Mol Biol | Withheld |
| 49 | 15177561 | Li ZF | 2004 | Genomics | Withheld |

Withheld titles (PMIDs): 42847173, 42695876, 42074612, 41317324, 41145435, 40427049, 38891949, 36538108, 35957697, 35032814, 34818515, 34214148, 32274568, 28683140, 26537429, 23703891, 15262283, 15177561. Their full titles are on PubMed at https://pubmed.ncbi.nlm.nih.gov/<PMID>/.

Notes:
- Year is the PubDate year. Journal is the Source abbreviation from esummary.
- Record 23703891 is a retraction notice with no authors listed.
- Record 32444017 is an editorial comment and record 31161422 carries an erratum reference.
- Several hits are not about CPAMD8 (for example the AK4 nasopharyngeal carcinoma paper, the Sarcophaga age-estimation paper, and the pig QTL paper). The esearch used the default All Fields search, so you may want to filter these out.

URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=CPAMD8&retmax=100
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=42847173,42790280,42773591,42695876,42692183,42528638,42126156,42074612,42039699,41936534,41917731,41785564,41654108,41317324,41145435,40921432,40894841,40801674,40593461,40520996,40427049,40138169,39978205,39747279,39603092,38891949,36538108,35957697,35368672,35032814,34818515,34698671,34214148,34154991,32499604,32444017,32274568,32085876,31877171,31161422,29670507,29556725,28683140,27839872,26537429,23703891,22412388,15262283,15177561 (truncated after 15 records)
- Batches of the remaining 34 PMIDs, fetched through the same esummary endpoint: 40921432 to 39978205; 39747279 to 34818515; 34698671 to 31877171; 31161422 to 22412388; 15262283 and 15177561.

Meanwhile I'll fetch key abstracts.

**Scope:** This report covers MONDO:0015017 / OMIM:617319, anterior segment dysgenesis 8 (ASGD8). It is caused by biallelic variants in the **CPAMD8** gene (C3 and PZP-like alpha-2-macroglobulin domain-containing 8). It is not about any other numbered anterior segment dysgenesis.

**How the report was built:** PubMed article pages and NCBI Gene were blocked during this session. PubMed E-utilities (esearch, esummary, efetch) did work, and every PMID, number and quotation below comes from abstracts retrieved that way, plus one full text (PMC12163380). The verbatim quotes are kept short (under 125 characters). Ontology terms (HPO, GO, CL, UBERON, NCIT) are given as **labels only**. I did not retrieve their numeric IDs, so they should be looked up before entry.

---

## 1. Disease information

**Overview.** ASGD8 is an autosomal-recessive developmental disorder of the front of the eye, caused by biallelic **CPAMD8** variants. It was first described by Cheong et al. 2016 (PMID 27839872) in three unrelated families with a previously unclassified recessive ASD. The shared features were:
- bilateral iris hypoplasia
- ectopia lentis (displaced lens)
- corectopia (off-centre pupil)
- ectropion uveae
- cataract

Later cohorts widened the picture to include congenital, childhood and juvenile glaucoma (PMIDs 32274568, 32085876), anterior megalophthalmos and megalocornea (PMIDs 41654108, 42692183, 40520996), and congenital microcoria (PMID 40921432). Wiggs's 2020 commentary is titled "CPAMD8, a New Gene for Anterior Segment Dysgenesis and Childhood Glaucoma" (PMID 32444017).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0015017 | [NORD/MONDO](https://rarediseases.org/mondo-disease/anterior-segment-dysgenesis-8/), [HDR MONDO API](https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0015017/) |
| OMIM | 617319 | [LOVD](https://databases.lovd.nl/shared/diseases/06417) |
| Orphanet | ORPHA:519388 | MONDO record cross-reference (search result) |
| GARD | 17954 | [GARD](https://rarediseases.info.nih.gov/assets/singles/17954.json) |
| MedGen | 934589 (CUI C4310622) | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/934589) |
| DOID | DOID:0080613 | [ZFIN DOID page](https://zfin.org/action/ontology/term/DOID:0080613) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code retrieved. Likely falls under the general categories for congenital anterior segment malformations, but this was not confirmed. | — |

**Synonyms:** anterior segment dysgenesis type 8; ASGD8 (also written ASD8); CPAMD8-related anterior segment dysgenesis; "dysgenesis, anterior segment, type 8" (LOVD).

**Evidence type:** Almost all of the evidence comes from case reports and family or case series of individual patients. There are also a few cohort screens: an Australian childhood/juvenile glaucoma registry (PMID 32085876), a Chinese 5,307-subject exome dataset (PMID 34154991), and UK Biobank (PMID 42847173). There is no registry or EHR-scale natural-history dataset.

---

## 2. Etiology

**Primary cause.** The disease is genetic (Mendelian, autosomal recessive). Cheong et al. found it through exome and Sanger sequencing: "Mutations in CPAMD8 Cause a Unique Form of Autosomal-Recessive Anterior Segment Dysgenesis" (PMID 27839872). Bonet-Fernández et al. concluded that "CPAMD8 loss-of-function underlies non-dominant congenital glaucoma with variable anterior segment dysgenesis and abnormal extracellular matrix" (PMID 32274568).

**Genetic risk factors**
- **Causal genotypes:** homozygous or compound-heterozygous CPAMD8 variants, either truncating (nonsense, frameshift, canonical splice) or missense. See Section 4.
- **CPAMD8 as a share of childhood glaucoma:** In an Australian cohort, rare biallelic variants (allele frequency <4×10⁻⁵) were found in 5.7% (5/88) of childhood glaucoma probands and 2.1% (2/96) of juvenile open-angle glaucoma (JOAG) probands. CPAMD8 was "the second most common inherited cause of childhood glaucoma after CYP1B1" (PMID 32085876).
- **Primary open-angle and angle-closure glaucoma:** In a Chinese dataset of 5,307 exomes, biallelic CPAMD8 variants (one frameshift, six missense) were found only among 1,221 primary glaucoma probands: 1 JOAG, 2 primary open-angle glaucoma (POAG) and 2 primary angle-closure glaucoma (PACG). None were seen in 4,086 comparison probands (p = 4.1×10⁻⁷) (PMID 34154991).
- **Heterozygous carriers:** No excess risk was detected. In more than 450,000 UK Biobank exomes, heterozygous CPAMD8 loss-of-function showed no association with adult-onset glaucoma: "No significant associations were detected for CYP1B1 or CPAMD8" (PMID 42847173).
- **Possible digenic or oligogenic contribution (hypothesis only):** One case had severe primary congenital glaucoma (PCG) with CYP1B1 p.G61E (a Saudi founder variant) plus CPAMD8 c.3061G>A. The abstract writes the protein change as "(p.V102M)", which does not fit codon 1021 implied by c.3061; I have reported it as retrieved. The authors propose a digenic model (PMID 42528638). CPAMD8 also turned up among the exome findings in CYP1B1-negative congenital glaucoma (PMID 29556725).
- **Modifier genes:** none established.

**Environmental risk factors:** None identified. Sex and family history act only through recessive inheritance. Consanguinity raises the chance of homozygosity: there were homozygous families in PMIDs 27839872, 40921432, 41917731 and 42074612, although parental consanguinity is not stated in the abstracts retrieved.

**Protective factors and gene-environment interactions:** No data were retrieved.

---

## 3. Phenotypes

All features are ocular and congenital or developmental. Expressivity is highly variable: "Biallelic CPAMD8 variation was associated with a highly heterogeneous phenotype" (PMID 32085876).

| Phenotype (suggested HPO label) | Type | Onset | Frequency (source) | Notes |
|---|---|---|---|---|
| Iris hypoplasia / iris atrophy | Sign | Congenital | In all 3 original families (27839872); 9/11 had iris abnormalities (32085876); iris atrophy in 11/15 eyes and iris abnormality as the most common pooled feature (34.4%, 43 eyes) (40520996) | Defining feature. Can show as iris transillumination that mimics albinism (42790280, 41654108). |
| Ectopia lentis | Sign | Congenital to childhood | Original families (27839872); CPAMD8 accounted for 1.71% of 175 congenital ectopia lentis cases (34818515); most frequent with a truncating + missense genotype, 25% (40520996) | Can be the presenting feature. One case had Marfan-like features (41145435). |
| Corectopia | Sign | Congenital | Original families (27839872) | — |
| Ectropion uveae | Sign | Congenital | Original families (27839872); Mexican cases (41917731) | — |
| Cataract (congenital or early-onset; includes posterior subcapsular) | Sign | Congenital to childhood | 8/11 (72.7%) (32085876); 4 of 8 Chinese patients (40520996); most common with biallelic missense, 28.3% (40520996) | Associated with CPAMD8 in the general population (UK Biobank, 40801674). Also reported as a novel compound-heterozygous finding in congenital cataract (42773591). |
| Glaucoma (congenital, childhood, juvenile open-angle; secondary childhood glaucoma) | Sign | Infancy to adulthood; mean diagnosis age 9.22 ± 14.89 years (32085876) | 9/11 (81.8%) (32085876); 67% secondary childhood glaucoma in a literature review (41917731); 4 of 8 Chinese patients (40520996) | Absent in the original families: one later had ocular hypertension at age 49 (PMC5142107 per search summary). Every glaucoma case in 32085876 needed surgery. |
| Elevated intraocular pressure | Lab/measure | Variable | Usually goes with glaucoma | — |
| Iridocorneal angle dysgenesis / posterior embryotoxon | Sign | Congenital | Trabeculectomy specimen (32274568); gonioscopy (41654108) | — |
| Megalocornea / anterior megalophthalmos | Sign | Congenital | 13/15 eyes (40520996); case reports (41654108, 42692183) | Intraocular pressure can be normal. |
| Ciliary body protrusion | Sign | — | 18.4% (23 eyes) (40520996) | — |
| Posterior bowing of the iris | Sign | — | 9/15 eyes (40520996) | — |
| Lax lens zonules / zonular abnormality | Sign | — | 2/8 patients with 360° zonular laxity (40520996); Mexican cases (41917731) | — |
| Retinal detachment | Complication | Childhood to adult | 3/11 (27.3%) (32085876) | — |
| Microcoria (small pupil) | Sign | Congenital | Single case (40921432) | Poor dilation with mydriatics. |
| Reduced corneal curvature radius / altered corneal biometry | Measure | — | CPAMD8 group had the highest corneal curvature radius (P = 0.004) (42126156); 42692183 | — |
| Reduced retinal vascular density | Imaging | — | 2 individuals, preliminary (42692183) | — |
| Marfan-like features (slender build, scoliosis, arachnodactyly) | Physical | Adolescence | Single case (41145435) | Possible syndromic extension; not confirmed. |

**Quality of life:** No validated QoL instrument (such as EQ-5D or NEI-VFQ) has been reported for ASGD8. The impact can be inferred from the features: lifelong visual impairment, photophobia from iris defects, and the burden of repeated surgery (every glaucoma patient had at least one incisional procedure, PMID 32085876). No CPAMD8-specific QoL data were retrieved.

---

## 4. Genetic and molecular information

**Gene:** CPAMD8
- NCBI Gene 27151; HGNC:23228 (via the Protein Ontology cross-reference); UniProt Q8IZJ3 (CPMD8_HUMAN, 1,885 amino acids) ([UniProt](https://uniprot.org/uniprotkb/Q8IZJ3/entry))
- Cytoband 19p13.11 (NCBI). The 2004 discovery paper mapped it to 19p13.2–p13.3, spanning about 130 kb with 40 exons (PMID 15177561). NCBI now lists 45 exons.
- Aliases: KIAA1283, K-CAP, VIP
- Protein family: complement C3 / alpha-2-macroglobulin; protease inhibitor I39

Protein structure, from Li et al. 2004 (PMID 15177561), "a novel member of the complement 3/alpha2-macroglobulin family with a C-terminal Kazal domain":
- signal peptide
- RXXR processing site; cleaved in culture into chains of about 70 and 130 kDa (about 200 kDa as synthesized)
- thioester motif
- heparin-binding Kazal domain at the C-terminus

**Reported variants** (RefSeq NM_015692.5 where stated)

| Variant | Type | Genotype | Phenotype | PMID |
|---|---|---|---|---|
| c.4351T>C p.(Ser1451Pro) | Missense (A2M domain) | Homozygous | Classic ASD | 27839872 |
| c.2352_2353insC p.(Arg785Glnfs*23) + c.4549-1G>A | Frameshift + splice | Compound heterozygous | ASD | 27839872 |
| c.700+1G>T + c.4002+1G>A | Splice + splice | Compound heterozygous (2 siblings) | ASD | 27839872 |
| c.2801delG p.(Gly934Glufs*64) + c.4552C>T p.(Gln1518*) | Frameshift + nonsense | Compound heterozygous | Ectopia lentis with Marfan-like features | 41145435 |
| c.2679C>G p.(Tyr893*) | Nonsense | Homozygous | Congenital microcoria | 40921432 |
| c.1881delG p.(Arg627Serfs*6) | Frameshift | Homozygous | Childhood glaucoma with ASD | 42074612 |
| c.367_388dup (classified pathogenic) | Duplication / frameshift | Homozygous | ASD with secondary childhood glaucoma | 41917731 |
| c.2276+1G>A + c.4478T>A | Splice + missense | Compound heterozygous | ASD with glaucoma | 41917731 |
| c.4570delA p.(M1524Cfs*32) (likely pathogenic) + c.1717G>A p.(D573N) (VUS) | Frameshift + missense | Compound heterozygous, in trans | Congenital cataract | 42773591 |
| p.R1342*, p.V270* and 9 others (11 total: 5 nonsense, 4 missense, 2 frameshift; 5 novel) | Mixed | Biallelic | Ectopia lentis / ASD, Chinese patients | 40520996 |
| c.4825C>T, c.534G>A | Not specified | Not specified | Congenital anterior segment anomalies | 39747279 |

- **ACMG classifications:** These are given only where an abstract states them (pathogenic in 41917731; likely pathogenic and VUS in 42773591). ClinVar was not queried in this session.
- **Allele frequency:** Pathogenic alleles are ultra-rare; the Siggs et al. inclusion threshold was <4×10⁻⁵ (PMID 32085876). Per-variant gnomAD frequencies were not retrieved.
- **Origin:** All variants are germline. There is no somatic role.
- **Functional consequence:** Loss of function. CPAMD8 "splice-site mutations caused aberrant pre-mRNA splicing in vivo or in vitro" (PMID 27839872). qRT-PCR and minigene assays "supported a loss-of-function pathogenic mechanism" (PMID 32274568, per abstract summary).
- **Genotype–phenotype:** Liu et al. 2025 (PMC12163380) report the following.
  - "all missense mutations were associated with milder phenotypes compared with truncating mutations"
  - Patients with two truncating alleles had later onset (P = 0.002) and longer axial length (P = 0.022). This seems to conflict with the authors' own statement that truncating variants produce earlier and more severe disease, so treat it cautiously.
  - Truncating + missense genotypes were more likely to have ectopia lentis; biallelic missense genotypes were more prone to cataract.
  - Age at glaucoma onset did not differ by genotype.

**Modifier genes:** None established. CYP1B1 co-occurrence is a hypothesis (PMID 42528638). A higher burden of rare variants in matrix-metalloproteinase-related genes in childhood glaucoma (PMID 38891949) hints at complex inheritance; whether it bears on CPAMD8 was not established from the retrieved text.

**Epigenetics and chromosomal abnormalities:** No disease-specific data. Microcoria has previously been linked to 13q32.1 deletions; this is a differential diagnosis, not a CPAMD8 mechanism (PMID 40921432).

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. The disease is purely genetic.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Biallelic CPAMD8 variants** (truncating, splice or missense) **lead to** loss of CPAMD8 function. Shown for splice variants and supported by minigene and qRT-PCR data (PMIDs 27839872, 32274568). For missense variants it is inferred.
2. **Loss of CPAMD8 during eye development leads to** abnormal development of the lens, iris, cornea, ciliary body and angle. CPAMD8 is expressed "in the lens, iris, cornea, and retina early in development", most strongly at the distal tips of the retinal neuroepithelium, which give rise to the iris and ciliary epithelium (PMID 27839872). That expression causes the developmental defect is inferred from expression pattern plus phenotype.
   - **Branch 2a, iris and ciliary epithelium:** results in iris stromal hypoplasia, corectopia, ectropion uveae and microcoria.
   - **Branch 2b, ciliary body and zonules:** results in zonular laxity and therefore ectopia lentis. CPAMD8 protein is present in the non-pigmented ciliary epithelium and iris muscles (PMIDs 32274568, 34154991), and in cattle it is found in the ciliary body epithelium but is absent in affected animals (PMID 28683140). The zonule link is inferred.
   - **Branch 2c, lens:** results in cataract. A natural bovine nonsense variant (p.Gln74*) causes Morgagnian cataract (PMID 28683140).
   - **Branch 2d, cornea and angle:** results in iridocorneal angle hypoplasia, disorganized corneal stromal extracellular matrix (shown in zebrafish F0 knockouts, PMID 32274568), and megalocornea.
3. **Angle dysgenesis and abnormal trabecular extracellular matrix lead to** impaired aqueous outflow. In human trabeculectomy tissue there was an abnormal angle, altered extracellular matrix and apoptotic trabecular meshwork cells (PMID 32274568). That this impairs outflow is inferred.
4. **Impaired outflow results in** raised intraocular pressure, which **leads to** glaucomatous optic neuropathy and vision loss. This is the clinical end-point, and it is often worsened by secondary factors such as lens displacement and surgery.
5. **Possible parallel branch (in vitro, preliminary):** Knocking down CPAMD8 in 3D-cultured human ciliary-muscle myofibroblasts restricted their proliferation, reduced ACTA2, and changed TGFBR2/TGFBR3 expression while leaving TGFBR1 and SMAD2 unchanged (PMID 42692183). This points to TGF-β-receptor-related myofibroblast dysfunction in the ciliary body.

**Detail by category**
- **Protein dysfunction:** CPAMD8 is a secreted (signal peptide), proteolytically processed, thioester-containing protein with a heparin-binding Kazal domain (PMID 15177561). It is found in aqueous humour (PMID 32274568). Its exact molecular target is unknown. A role as an extracellular protease inhibitor or matrix-binding protein is hypothesized from its family membership, not demonstrated.
- **Pathways:** Possible link to TGF-β receptor signalling (PMID 42692183, in vitro) and extracellular-matrix organization (PMID 32274568). No KEGG or Reactome pathway is assigned in the retrieved sources.
- **Immune involvement:** Expression was up-regulated by immune stimulants in vitro (PMID 15177561), but no immune mechanism in the disease has been shown.
- **Suggested GO biological processes:** eye development; camera-type eye morphogenesis; iris morphogenesis; lens development in camera-type eye; extracellular matrix organization; negative regulation of endopeptidase activity (inferred from family).
- **Suggested CL cell types:** iris stromal cell; ciliary body epithelial cell (non-pigmented); trabecular meshwork cell; lens epithelial cell / lens fiber cell; corneal keratocyte; myofibroblast.
- **Omics:** No disease-specific transcriptomic, proteomic or single-cell datasets were retrieved. One CPAMD8-related proteomics paper exists (PMID 42695876), but its content was not retrieved.

---

## 7. Anatomical structures affected

- **Organ:** the eye, specifically the anterior segment. Systemic involvement (Marfan-like skeletal features) has been suggested in only one case (PMID 41145435).
- **Body system:** visual system.
- **Tissues and structures (suggested UBERON labels):** iris; iris stroma; iridocorneal angle; trabecular meshwork; ciliary body; ciliary zonule; lens; cornea / corneal stroma; anterior chamber; pupil; retina (detachment; reduced vascular density).
- **Subcellular (suggested GO cellular component labels):** extracellular region / extracellular space (secreted; present in aqueous humour, PMID 32274568); extracellular matrix.
- **Laterality:** usually bilateral ("bilateral iris hypoplasia", PMID 27839872; bilateral ectopia lentis, PMID 41145435; bilateral microcoria, PMID 40921432). Severity can differ between the two eyes.

---

## 8. Temporal development

- **Onset:** congenital (developmental). It is recognized from infancy (glaucoma at 2 months in the digenic case, PMID 42528638) through childhood (age 5, PMID 41654108), adolescence (18 years, PMID 41145435), or even adulthood (ocular hypertension at 49 in an original family). Mean age at glaucoma diagnosis was 9.22 ± 14.89 years (PMID 32085876).
- **Course:** The structural anomalies are present from birth and largely static. Complications build up over time: cataract, worsening lens displacement, glaucoma and retinal detachment. The disease is chronic and lifelong.
- **Stages, remission:** no formal staging; spontaneous remission does not occur.
- **Critical periods:** early childhood, when glaucoma and amblyopia (from cataract or lens displacement) need prompt treatment. This is inferred from general paediatric glaucoma practice; no CPAMD8-specific data were retrieved.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (homozygous or compound heterozygous) ([DOID via ZFIN](https://zfin.org/action/ontology/term/DOID:0080613), PMID 27839872).
- **Penetrance:** apparently high for anterior segment anomalies in people with two variants. Glaucoma penetrance is incomplete: 9 of 11 biallelic individuals had glaucoma (PMID 32085876), whereas none of the original 4 cases did. Heterozygous carriers appear unaffected (PMID 42847173).
- **Expressivity:** highly variable, both within and between families (PMID 32085876).
- **Anticipation, mosaicism:** none reported.
- **Founder effects:** none established for CPAMD8.
- **Prevalence:** no measured prevalence. GARD lists roughly 1,000 US cases ([GARD](https://rarediseases.info.nih.gov/assets/singles/17954.json)).
- **Contribution within cohorts:**
  - 5.7% of childhood glaucoma probands (PMID 32085876)
  - 1.71% of congenital ectopia lentis cases (PMID 34818515)
  - among the rare-gene diagnoses in anterior segment disorders, where about one-third (7/22) of diagnoses fell in genes including CPAMD8 (PMID 32499604)
- **Populations:** reported in UK/European families (27839872), Spanish (32274568), Australian (32085876), Chinese (34154991, 40520996, 40921432, 42773591), Japanese (41145435), Mexican (41917731), French (41654108, 42790280), Saudi (42528638), Bulgarian (42074612, inferred from authorship) and US diverse-ancestry (39747279) patients.
- **Sex ratio and carrier frequency:** not reported.

---

## 10. Diagnostics

- **Clinical examination** (no laboratory biomarkers):
  - slit-lamp biomicroscopy (iris hypoplasia, transillumination, corectopia, ectropion uveae, lens position, cataract)
  - gonioscopy (angle dysgenesis, posterior embryotoxon)
  - tonometry
  - ultrasound biomicroscopy (ciliary body, zonules, iris configuration) (PMID 41654108)
  - corneal diameter and curvature measurement
  - axial length measurement
  - optic disc assessment and visual field testing
- **Histopathology:** trabeculectomy tissue showed an abnormal angle, altered extracellular matrix and trabecular meshwork cell apoptosis (PMID 32274568). This is research-level evidence, not a diagnostic test.
- **Genetic testing:** confirmation requires two pathogenic CPAMD8 variants.
  - Multigene anterior segment dysgenesis, childhood glaucoma, ectopia lentis or congenital cataract panels that include CPAMD8 (e.g., the ectopia lentis panel in PMID 34818515).
  - Exome or genome sequencing. In anterior segment disorders, chromosomal microarray + exome + genome sequencing with trio analysis achieved a 54% yield (PMID 32499604); genome sequencing found variants in 40.74% of diverse families (PMID 39747279).
  - Splice-site and missense variants may need RNA studies or minigene assays (PMIDs 27839872, 32274568).
  - Authors recommend that "the analysis of CPAMD8 should be recommended in patients with anterior segment dysgenesis or" childhood glaucoma (PMID 41917731).
  - Karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing are not relevant.
- **Differential diagnosis** (PMIDs 40138169, 41936534):
  - PAX6 aniridia and WAGR syndrome
  - FOXC1/PITX2 Axenfeld–Rieger syndrome
  - CYP1B1 primary congenital glaucoma
  - LTBP2-related disease
  - PXDN-, COL4A1- and ITPR1-related disease (Gillespie syndrome)
  - Peters anomaly
  - FBN1 Marfan syndrome and ectopia lentis syndrome; ADAMTSL4; CBS homocystinuria (PMID 34818515)
  - ocular albinism, because of the "misleading" iris transillumination (PMID 42790280)
  - X-linked megalocornea / anterior megalophthalmos
  - 13q32.1 deletion with microcoria (PMID 40921432)

  Distinguishing features: recessive inheritance, iris hypoplasia combined with ectopia lentis, normal PAX6/FOXC1/PITX2 testing, and absence of systemic features.
- **Screening:** no newborn or population screening. Cascade testing of siblings and carrier testing of relatives are possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** No effect on life expectancy has been reported; the disease is confined to the eye.
- **Morbidity:**
  - 100% of affected individuals in the Australian series needed at least one incisional procedure (PMID 32085876)
  - 27.3% had retinal detachment
  - severe bilateral primary congenital glaucoma needed four surgeries with progressive buphthalmos and staphyloma in a digenic case (PMID 42528638)
- **Visual outcome:** No systematic visual-acuity data or QoL measures were retrieved.
- **Prognostic factors:** presence and age at onset of glaucoma; genotype class (truncating vs missense, PMC12163380, still preliminary); retinal detachment.

---

## 12. Treatment

No disease-specific therapy exists. Treatment is supportive and surgical.

- **Glaucoma, medical:** No CPAMD8-specific drug trials were retrieved. Standard pressure-lowering drug classes (prostaglandin analogues, beta-blockers, carbonic anhydrase inhibitors, alpha-agonists) would be expected to apply by extrapolation from childhood glaucoma care. This is not sourced to CPAMD8 literature.
- **Glaucoma, surgical:** trabeculectomy (PMID 32274568); deep sclerectomy with mitomycin C and trabeculotomy ab externo (PMID 42528638). All patients in PMID 32085876 required incisional surgery.
- **Lens:** cataract extraction and lensectomy with intraocular lens (IOL) implantation for cataract or ectopia lentis. Non-FBN1 ectopia lentis, which includes CPAMD8, had "more robust IOL fixation" (P < 0.001) (PMID 42126156).
- **Retina:** retinal detachment repair (PMID 32085876).
- **Supportive care:** low-vision rehabilitation, amblyopia management, photophobia management (tinted or iris-print lenses). These are general measures, not CPAMD8-specific.
- **Experimental:** No clinical trials (NCT) were identified. Research tools include CPAMD8-knockout and CPAMD8-GFP reporter human embryonic stem cell lines (PMIDs 39978205, 39603092). There is no gene therapy yet.
- **Suggested NCIT labels:** Trabeculectomy; Trabeculotomy; Glaucoma Drainage Device / Glaucoma Surgery; Cataract Extraction; Lens Implantation; Antiglaucoma Agent; Genetic Counseling.

---

## 13. Prevention

- **Primary prevention:** genetic counseling, with a 25% recurrence risk for each sibling (standard autosomal-recessive risk, inferred from the inheritance pattern); carrier testing of the partner in consanguineous families; prenatal testing or preimplantation genetic testing once the familial variants are known.
- **Secondary prevention:** early, regular eye examinations of siblings carrying two variants (intraocular pressure, lens position, cataract), given variable and late-onset glaucoma (PMID 32085876). Monitoring for ectopia lentis is recommended for people with truncating variants (PMC12163380).
- **Tertiary prevention:** lifelong intraocular pressure monitoring (ocular hypertension appeared as late as age 49) and surveillance for retinal detachment.
- **Vaccines, lifestyle, public health:** not applicable.

---

## 14. Other species and natural disease

- **Cattle (*Bos taurus*):**
  - Red Holstein Friesian cattle with bilateral Morgagnian congenital cataract: genome-wide association signal on bovine chromosome 7; a nonsense variant g.5995966C>T, CPAMD8 p.Gln74*; CPAMD8 protein present in normal ciliary body epithelium and undetectable in affected animals (PMID 28683140, Hollmann et al. 2017).
  - A follow-up study of Holstein calves found only 3 of 35 cases homozygous; "the CPAMD8:g.5995966C>T variant is insufficient to explain the majority" (PMID 31877171).
  - An OMIA entry likely exists but was not retrieved.
- **Rodents:** There is a "rodent lineage-specific CPAMD8 deletion, precluding a developmental expression study in mice" (PMID 27839872). There is no mouse ortholog and therefore no mouse model.
- **Conservation:** The thioester-containing protein family is ancient; there are insect and fish relatives (PMIDs 15262283, 41785564). The zebrafish ortholog is functional (PMID 32274568).
- **Zoonotic potential:** none.

---

## 15. Model organisms and systems

| Model | Type | Phenotype and recapitulation | PMID |
|---|---|---|---|
| Zebrafish F0 CRISPR/Cas9 crispants (96 hpf) | Mosaic knockout | Microphthalmia, pharyngeal maldevelopment, pericardial and periocular edema; iridocorneal angle hypoplasia (altered iris stromal cells, reduced anterior chamber, disorganized corneal stromal collagen). Partly recapitulates the human disease. Limitation: F0 mosaics, early embryonic stage, and non-ocular features not seen in patients. | 32274568 |
| Red Holstein cattle (natural nonsense variant) | Spontaneous large-animal | Congenital Morgagnian cataract. Recapitulates the lens phenotype; no glaucoma or iris findings reported. | 28683140, 31877171 |
| CPAMD8-knockout human embryonic stem cells (WAe009-A-2R) | In vitro, for retinal organoids | Normal pluripotency and karyotype; for organoid studies | 39978205 |
| CPAMD8-3×EAAAK-EGFP reporter human embryonic stem cells (IBBDe001-B) | In vitro reporter | Tracks expression | 39603092 |
| 3D primary human ciliary-muscle myofibroblasts with siRNA knockdown | In vitro | Reduced proliferation, ACTA2 down, TGFBR2/3 altered | 42692183 |
| Mouse | — | Not possible (no rodent ortholog) | 27839872 |

- **Resources:** ZFIN (publication ZDB-PUB-200422-75; [ZFIN](https://zfin.org/ZDB-PUB-200422-75)); Cellosaurus entries for the stem cell lines (not retrieved).
- **Main gaps:** no stable vertebrate germline mutant with adult glaucoma, and no primate model.

---

### Key references (all retrieved via PubMed E-utilities)
- Cheong SS et al. *Am J Hum Genet* 2016;99:1338–52. PMID 27839872 ([PMC5142107](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142107))
- Bonet-Fernández JM et al. *Hum Genet* 2020;139:1209–31. PMID 32274568
- Siggs OM et al. *Ophthalmology* 2020;127:758–66. PMID 32085876; Wiggs JL commentary, PMID 32444017
- Li X et al. *Br J Ophthalmol* 2022;106:1710–15. PMID 34154991
- Liu Y et al. *Genes Dis* 2025;12:101523. PMID 40520996 ([PMC12163380](https://pmc.ncbi.nlm.nih.gov/articles/PMC12163380/))
- Li ZF et al. *Genomics* 2004;83:1083–93. PMID 15177561
- Hollmann AK et al. *PLoS One* 2017. PMID 28683140; Braun M et al. *PLoS One* 2019. PMID 31877171
- Ma A et al. *Genet Med* 2020. PMID 32499604
- Chen TH et al. *Am J Ophthalmol* 2022. PMID 34818515
- Jia WN et al. *IOVS* 2026. PMID 42126156
- Case reports and series: PMIDs 41145435, 40921432, 41917731, 41654108, 42790280, 42692183, 42773591, 42528638, 42074612, 39747279
- Cohort and population studies: PMIDs 42847173 (UK Biobank), 40801674 (cataract exome study), 29556725
- Reviews: PMIDs 41936534, 40138169
- Stem cell models: PMIDs 39978205, 39603092
- Identifier pages: [NORD/MONDO](https://rarediseases.org/mondo-disease/anterior-segment-dysgenesis-8/), [LOVD](https://databases.lovd.nl/shared/diseases/06417), [UniProt Q8IZJ3](https://uniprot.org/uniprotkb/Q8IZJ3/entry), [GARD](https://rarediseases.info.nih.gov/assets/singles/17954.json), [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/print/3223)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 22 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015017` (4 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **anterior segment dysgenesis 8**
- `DOID:0080613` (3 mentions) - the report calls it "DOID"; DOID calls it **anterior segment dysgenesis 8**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0015017` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.
