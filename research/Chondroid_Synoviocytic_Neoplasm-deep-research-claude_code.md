---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-06T00:12:56.595467'
end_time: '2026-12-06T00:34:54.119148'
duration_seconds: 1317.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Chondroid Synoviocytic Neoplasm
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: calcified chondroid mesenchymal neoplasm; chondroid tenosynovial giant
    cell tumor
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 20
  num_turns: 85
  total_cost_usd: 6.1880925
  session_id: c8b7bdf3-2a04-4acd-9193-93017941efac
  stop_reason: end_turn
  tool_calls: 84
  retrieval_calls: 84
  assistant_text_blocks: 1
citation_count: 44
reference_validation:
  total_references: 65
  verified: 65
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 65
  on_topic: 45
  off_topic: 1
  off_topic_references:
  - DOI:10.1177/0300985811432347
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 47
  not_found: 2
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.04
  labels_checked: 22
  labels_matching: 12
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: CL:0000092
    reported_labels:
    - osteoclast
    - Osteoclast / osteoclast-like giant cell
    ontology_label: osteoclast
  - term_id: CL:0000138
    reported_labels:
    - Chondrocyte (phenotypic mimic, not the tumour cell)
    ontology_label: chondrocyte
  labels_variant: 8
  unresolved_terms:
  - NCIT:C229438
  - NCIT:C229439
  obsolete_terms:
  - term_id: HP:0002744
    ontology_label: obsolete Bilateral cleft lip and palate
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Chondroid Synoviocytic Neoplasm
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** calcified chondroid mesenchymal neoplasm; chondroid tenosynovial giant cell tumor
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Chondroid Synoviocytic Neoplasm** covering all of the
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

**Scope note / interpretation.** The template's disease name ("Chondroid Synoviocytic Neoplasm"), its synonyms ("calcified chondroid mesenchymal neoplasm", "chondroid tenosynovial giant cell tumor"), and its blank MONDO ID together identify one entity: the tumour type newly admitted to the 6th-edition WHO Classification of Tumours of Soft Tissue and Bone (2026). I have researched that entity. Because no MONDO class exists for it and no causal gene was recorded in the template, I have anchored the report on the NCI Thesaurus concept **NCIT:C229438** (retrieved this session), which carries exactly the three names given. All claims below were retrieved in this session; sections where retrieval failed or where no data exist are marked explicitly.

---

# Chondroid Synoviocytic Neoplasm — Comprehensive Disease Report

## 1. Disease Information

### 1.1 Overview and causal gene

Chondroid synoviocytic neoplasm (CSN) is a rare, locally aggressive but non-metastasising mesenchymal tumour of synoviocytes that forms cartilaginous/chondroid matrix with distinctive "grungy" or lace-like calcification. **There is no germline causal gene. The disease is driven by a somatic gene fusion, most often one in which *FN1* (fibronectin 1; NCBI Gene ID 2335; chromosome 2q35 — retrieved from NCBI Gene esummary) donates its 5′ end and promoter to a receptor tyrosine kinase gene** — most commonly *FGFR2* (Gene ID 2263, 10q26.13), *FGFR1* (Gene ID 2260, 8p11.23) or *TEK* (Gene ID 7010, 9p21.2); a minority of morphologically identical tumours instead carry *PDGFRA::USP8* (Gene IDs 5156 and 9101) with no *FN1* involvement.

The entity was created in 2021 under the name "calcified chondroid mesenchymal neoplasm" (CCMN) by Liu et al., who wrote: *"These neoplasms represent a spectrum of chondroid/cartilage matrix-forming tumors harboring FN1-receptor TK fusions that include those classified as soft tissue chondroma as well as chondroid TGCT"* ([Liu YJ et al., Mod Pathol 2021; PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/), doi:10.1038/s41379-021-00786-x).

In 2024, Kao, Folpe and colleagues at Mayo Clinic argued that the lesion is a true neoplasm **of synoviocytes**, concluding: *"these unusual tumors represent a distinct category of synoviocytic neoplasia, which we term 'chondroid synoviocytic neoplasm,' rather than simply ordinary TGCT with cartilage. Despite potentially worrisome morphologic features, they appear to behave in at most a locally aggressive fashion"* ([Kao EY et al., Mod Pathol 2024;100598; PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/), doi:10.1016/j.modpat.2024.100598).

The **WHO 6th edition (STB6, 2026)** adopted *chondroid synoviocytic neoplasm* as the accepted tumour-type name, classified it under **fibrohistiocytic/synovial tumours with "Intermediate" behaviour**, and listed it among the 19 newly added entities. The WHO review states the entity is *"a.k.a. 'chondroid tenosynovial giant cell tumor' or 'calcified chondroid mesenchymal neoplasm'"*, with molecular features *"FN1 fusions (various partners)"*, morphology of *"Nodules of large, eosinophilic, moderately pleomorphic synoviocytes, surrounded by calcified matrix and cartilage"* with *"sparse histiocytes, osteoclasts, and foamy macrophages"*, and a *"Temporomandibular joint region"* predilection ([Hornick JL et al., Am J Surg Pathol 2026; PMID 42839882](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349), doi:10.1097/PAS.0000000000002624).

### 1.2 Key identifiers

| Resource | Identifier | Status (retrieved 2026-12-06) |
|---|---|---|
| **MONDO** | *none* | No MONDO class exists. The Monarch `dismech` curation issue #19548 states: *"MONDO has no class of its own for this tumour"*; nearest broader class recorded as `skos:broadMatch` **MONDO:0006424** ("soft tissue neoplasm"); *"A new MONDO term will be requested."* ([github.com/monarch-initiative/dismech/issues/19548](https://github.com/monarch-initiative/dismech/issues/19548)) |
| **NCIT** | **C229438** — "Chondroid Synoviocytic Neoplasm" | Preferred term. Parents: C6491 *Intermediate Fibrohistiocytic Neoplasm*; C8964 *Synovial Neoplasm*. Semantic type: Neoplastic Process. No ICD-O code or UMLS CUI in the record. (NCI EVS REST API) |
| **OMIM** | Not applicable | Somatic fusion neoplasm; no Mendelian OMIM phenotype entry retrieved |
| **Orphanet** | Not retrieved | No Orphanet entry found in this session |
| **ICD-10 / ICD-11** | No specific code retrieved | Coded by site/behaviour; no dedicated rubric found |
| **MeSH** | No specific descriptor retrieved | — |
| **ICD-O-3** | Not assigned in any source I retrieved | The NCIt record has no ICD-O code; I could not confirm an STB6 ICD-O assignment |
| Nearest related MONDO terms | MONDO:0002522 (tenosynovial giant cell tumor); MONDO:0002399 (TGCT, localized type); MONDO:0024686 (TGCT, diffuse type); MONDO:0006423 (soft tissue chondroma); MONDO:0002360 (chondroma) | Verified via EBI OLS4 |

### 1.3 Synonyms and alternative names

- **Chondroid synoviocytic neoplasm** (WHO 6th ed. / NCIT preferred term)
- **Calcified chondroid mesenchymal neoplasm (CCMN)** — NCIT synonym (SY); the 2021 originating term
- **Chondroid tenosynovial giant cell tumour (chondroid TGCT / CTGCT)** — NCIT synonym (SY); historical term, first reported 1990 per the literature reviewed in [Hoch BL et al., Int J Surg Pathol 2011; PMID 21087985](https://pubmed.ncbi.nlm.nih.gov/21087985/)
- **"Chondroblastoma-like soft tissue chondroma"** — a historical label now partly subsumed; Harnisch & Fritchie note that *"Lesions historically labeled as 'chondroblastoma-like soft tissue chondroma' and 'chondroid tenosynovial giant cell tumor' are part of the chondroid synoviocytic neoplasm-spectrum"* ([Harnisch K, Fritchie KJ, J Cutan Pathol 2026; PMID 43106064](https://pubmed.ncbi.nlm.nih.gov/43106064/), doi:10.1111/cup.70264)
- **PVNS with chondroid metaplasia** — obsolete descriptive term

### 1.4 Provenance of the information

**All data in this report derive from individual-patient-level published case reports and consultation-practice case series, aggregated in narrative/systematic reviews.** There is no EHR cohort, no population registry, no SEER histology code, and no Orphanet prevalence estimate for this entity. The largest primary series are n = 33 (Kallen 2023), n = 33 (Benard 2024), n = 21 (Kao 2024), and n = 20 (Nishino 2025); the largest pooled literature reviews are n = 50 (Chi 2024) and n = 88 (Weng 2026). Gross & Fritchie state: *"Since its initial description in 2021, nearly 100 CCMNs have been reported"* ([Gross JM, Fritchie KJ, Semin Diagn Pathol 2026;43(1):150978; PMID 41412024](https://pubmed.ncbi.nlm.nih.gov/41412024/), doi:10.1016/j.semdp.2025.150978).

### 1.5 Unresolved nosology (important for knowledge-base modelling)

Three competing framings coexist in the literature and should be represented as such:

1. **"CCMN" as a unifying family** (Liu/Chen, Kallen/Gross): a morphologic spectrum uniting soft tissue chondroma, chondroid TGCT, and a subset of tophaceous pseudogout, united by *FN1*–RTK fusions ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/); [Kao EY, Chen EY, Surg Pathol Clin 2024; PMID 38278609](https://pubmed.ncbi.nlm.nih.gov/38278609/)).
2. **"CSN" as a synoviocytic neoplasm** (Kao/Folpe, now adopted by WHO STB6): the TMJ-predominant, synoviocyte-rich lesions are a lineage-defined entity, not a chondroma variant ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)).
3. **Nosologic scepticism** (Nishino/Yoshida): *"Using 'CCMN' as an entity would entail mixed repercussions in diagnostic practice… it may arguably cause more confusion because it would substantially restructure the conventional framework by drawing a boundary within the chondroma and conflating the chondroma with chondroid tenosynovial giant cell tumor"* ([Nishino S et al., Mod Pathol 2025;38(7):100762; PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/), doi:10.1016/j.modpat.2025.100762).

Molecular data partly adjudicate this: Benard et al. found that *"All cases with FN1::TEK fusion were located at TMJ and had histologic features of TGCT with or without chondroid matrix. They formed a distinct cluster on unsupervised clustering analyses based on whole transcriptome and genome-wide methylome data"* ([Benard C et al., Am J Surg Pathol 2024; PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/), doi:10.1097/PAS.0000000000002260).

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: a somatic, clonal gene fusion generating constitutive receptor tyrosine kinase signalling.** There is no evidence for an infectious, toxic, or heritable cause.

Two mutually exclusive driver classes are established:

**(a) *FN1*::RTK fusions (majority).** Detected in 76% (25/33) of a French national series ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)), 10/12 in the originating series ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)), 15/20 (including *PDGFRA*) in the Japanese reappraisal ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)), and 41/61 evaluable pooled cases ([Weng C et al., Front Oncol 2026; PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/), doi:10.3389/fonc.2026.1783265).

**(b) *PDGFRA*::*USP8* fusion (minority).** Fisher et al. reported four tumours *"morphologically corresponding to calcified chondroid mesenchymal neoplasm, but with a PDGFRA::USP8 gene fusion"*, concluding: *"In contrast to prior reports, these tumors harbored a novel PDGFRA::USP8 gene fusion, rather than FN1 rearrangement. Our findings expand the molecular diversity of these neoplasms, and suggest they are united through activation of protein kinases"* ([Fisher Y et al., Genes Chromosomes Cancer 2024; PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/), doi:10.1002/gcc.23197). Panagopoulos et al. showed the underlying cytogenetic event: *"a calcified chondroid mesenchymal neoplasm carrying a balanced t(4;15)(q12;q21) chromosomal translocation, resulting in the generation of both PDGFRA::USP8 and USP8::PDGFRA chimeras"* ([PMID 38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/), doi:10.21873/cgp.20444).

A critical mechanistic observation is that the fusion marks only a minority cell population: *"FN1 or PDGFRA rearrangement signals were restricted to epithelioid/polygonal cells, indicating that these were neoplastic elements mixed with abundant reactive cells"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).

### 2.2 Risk factors

**Genetic risk factors.** None established. No germline susceptibility locus, no GWAS, no familial clustering, and no ClinVar/ClinGen gene–disease validity assertion for this entity were retrieved. The driver events are somatic and, as far as published data show, sporadic. No modifier genes have been reported.

**Environmental / demographic risk factors.**
- **Age** is the only consistent correlate: adults, mean/median age 50–57 years across all series (Kallen mean 51.3 y; Kao median 50 y, range 31–80 y; Nishino median 57 y, range 29–82 y; Chi pooled mean 52 y, range 14–87 y; Weng pooled mean 53 y, range 11–87 y).
- **Sex**: discordant. Kallen 17 M : 16 F; Kao 10 M : 11 F; Nishino 7 M : 8 F; Chi described *"an approximately even sex distribution"*; but the largest pooled review reported female predominance *"with a ratio of 51:35"* ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)). The weight of primary series favours no meaningful sex bias.
- **Trauma / repetitive use**: explicitly *not* established for CSN. Importantly, its principal mimic, tenosynovitis with psammomatous calcifications, *is* framed as *"a pseudotumor possibly related to repetitive use and/or trauma"* ([Law S et al., Virchows Arch 2025; PMID 39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/), doi:10.1007/s00428-024-03997-0) — a distinction that matters for attribution. In the HMGA2-rearranged para-articular mimic, *"No patient had a history of trauma"* ([PMID 43085664](https://pubmed.ncbi.nlm.nih.gov/43085664/)).
- **Occupational exposure, toxins, radiation, smoking, diet, alcohol**: no data exist. Searches of the toxicogenomic/lifestyle literature returned nothing specific to this entity.
- **Metabolic disease**: not a risk factor. In the TPC comparison series, *"None had known metabolic abnormalities"* ([PMID 39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/)); CPPD crystal deposition occurs *within* CSN/CCMN lesions (see §5) rather than preceding them, though causal direction is unestablished.

### 2.3 Protective factors

**No genetic or environmental protective factors have been reported.** No gnomAD-based protective allele analysis, no dietary or lifestyle association, and no chemoprevention data exist for this entity.

### 2.4 Gene–environment interactions

**No data.** No GxE study, CTD entry, or PheGenI association was retrieved for chondroid synoviocytic neoplasm. One mechanistically interesting but *unresolved* interaction is the co-occurrence of calcium pyrophosphate dihydrate (CPPD) crystal deposition with fusion-positive tumours — reported in 2/12 by Liu et al. ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)) and 3/15 fusion-positive tumours by Nishino et al. ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)) — which could represent a local biochemical milieu interacting with the neoplastic clone, but this is speculative.

---

## 3. Phenotypes

CSN is an anatomically localised tumour; there is no syndromic phenotype. Phenotypes are **local mass effects** determined by site. No formal HPO annotation set exists for this disease; the HPO terms below are my suggestions, verified to exist in HPO via EBI OLS4.

### 3.1 Core presenting phenotype (all sites)

| Phenotype | Type | Suggested HPO | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Slowly enlarging soft-tissue mass | Physical manifestation | HP:0100242 (Sarcoma) — imperfect; no exact "soft tissue mass" term verified | Adult | Mild–moderate | Slowly progressive over years | Near-universal | *"CCMN typically affects adults, presenting as a slow-growing, painless mass in soft tissue"* ([Feng X et al., J Clin Pathol 2025; PMID 39798957](https://pubmed.ncbi.nlm.nih.gov/39798957/)) |
| Local pain / tenderness | Symptom | HP:0002829 (Arthralgia) when joint-related | Adult | Mild–moderate | Often appears late, after years of painlessness | Common but not universal | Hand case: *"a gradually enlarging, initially painless mass on the palmar aspect of the left index finger"* that became uncomfortable after 4 years ([Weldon EJ et al., Plast Reconstr Surg Glob Open 2026; PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/)); subungual hallux case was *"painful… slowly growing over a span of three years"* ([Machado I et al., J Cutan Pathol 2024; PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)) |
| Joint swelling | Clinical sign | HP:0001386 (Joint swelling) | Adult | Mild–moderate | Progressive | Common at articular sites | [PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/) |
| Small lesion size | Physical | — | — | — | — | — | Mean 2.1 cm (Kallen, n=33); pooled range 0.5–6.9 cm, mean 2.68 cm (Weng, n=88) |

### 3.2 Temporomandibular-joint / skull-base phenotype

This is the signature location and generates the most morbid phenotypes.

| Phenotype | Type | Suggested HPO | Notes / evidence |
|---|---|---|---|
| Preauricular / parotid-region mass | Physical sign | HP:0000403-adjacent; no exact term | *"a firm, non-tender, mobile mass, approximately 4 cm in diameter, located in the left preauricular region"*, present 8 years ([Too YX et al., Cureus 2025; PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/)) |
| TMJ pain / dysfunction | Symptom | HP:0010754 (Abnormality of the temporomandibular joint); HP:0040312 (Temporomandibular arthritis) | TMJ region = 16/21 CSN cases ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)) |
| Hearing loss | Symptom / lab-testable | HP:0000365 (Hearing impairment) | *"a six-year history of right-sided slow deterioration in hearing and a feeling of pressure in the right ear"* ([Bauerschmitz L et al., Eur Arch Otorhinolaryngol 2025; PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/), doi:10.1007/s00405-024-09024-x) |
| Facial nerve palsy | Clinical sign | HP:0010628 (Facial palsy) | Reported with masticator-space extension ([PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/)); post-resection House–Brackmann grade V improving to III ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)) |
| Lingual paraesthesia | Symptom | HP:0003401 (Paresthesia) | *"paresthesia of the right half of the tongue"* ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)) |
| Skull-base bone destruction | Imaging/physical | HP:0002744-adjacent; HP:0002705 (Abnormal skull base morphology) | *"an expansive tumor infiltrating and destroying the right lateral skull base"*, 5.8 × 5.3 × 4.7 cm ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)) |

### 3.3 Rare-site phenotypes

- **Spinal epidural**: thoracic back pain, T10–T12 epidural calcified lesion mimicking abscess; at surgery *"a white, highly adherent epidural mass rather than purulent material"* ([Estin J et al., J Surg Case Rep 2026; PMID 42695023](https://pubmed.ncbi.nlm.nih.gov/42695023/), doi:10.1093/jscr/rjag802). Suggested HPO: HP:0003418 (Back pain); HP:0002751 (Kyphoscoliosis) not applicable.
- **Perineum**: single reported case, initially suspected haemangioma on MRI ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).
- **Subungual/acral**: mimicked viral wart, verrucous SCC and melanoma clinically ([PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)).

### 3.4 Laboratory abnormalities

**Characteristically absent.** Critically, unlike phosphaturic mesenchymal tumour (PMT), CSN/CCMN does **not** cause hypophosphataemia or tumour-induced osteomalacia: *"All were FGF23 negative (0/10)"* by chromogenic ISH ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). The one partial exception: *"Among CCMN associated with FGFR1 fusions, 2 cases had overexpression of FGF23 without tumor-induced osteomalacia"* ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)). Suggested HPO for the *excluded* phenotype: HP:0002148 (Hypophosphatemia) — **negative/absent** in this disease.

### 3.5 Quality-of-life impact

**No disease-specific QoL instrument data exist.** No EQ-5D, SF-36, or PROMIS study of CSN was retrieved. Inference from case-level narrative: acral tumours impair hand/foot function and cause pain prompting excision ([PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/)); TMJ/skull-base tumours carry the highest functional burden through hearing loss, facial nerve deficit and the morbidity of radical skull-base surgery ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)). Notably, Nishino et al. showed that observation can be acceptable: *"4 patients with temporomandibular joint tumors were successfully followed up without surgery for 9 to 60 months"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

| Gene | HGNC symbol | NCBI Gene ID | Cytoband | Role |
|---|---|---|---|---|
| Fibronectin 1 | **FN1** | 2335 | 2q35 | 5′ fusion partner; promoter and N-terminal domain donor |
| FGF receptor 2 | **FGFR2** | 2263 | 10q26.13 | Most frequent 3′ kinase partner |
| FGF receptor 1 | **FGFR1** | 2260 | 8p11.23 | 3′ kinase partner |
| FGF receptor 3 | **FGFR3** | 2261 | 4p16.3 | Rare 3′ kinase partner |
| TEK (TIE2) | **TEK** | 7010 | 9p21.2 | 3′ kinase partner; **TMJ-restricted subgroup** |
| MER proto-oncogene TK | **MERTK** | 10461 | — | Rare 3′ kinase partner |
| NTRK1 | **NTRK1** | 4914 | 1q23.1 | Rare 3′ kinase partner |
| PDGFRα | **PDGFRA** | 5156 | 4q12 | Alternative 5′ driver (with USP8) |
| USP8 | **USP8** | 9101 | 15q21.2 | 3′ partner of PDGFRA |
| Proteoglycan 4 (lubricin) | **PRG4** | 10216 | 1q31.1 | Non-kinase 3′ partner (synoviocyte gene) |
| CSF1 | **CSF1** | 1435 | 1p13.3 | Expressed, not rearranged, in CSN (contrast with TGCT) |

(All Gene IDs and cytobands retrieved from NCBI Gene esummary/esearch this session.)

**No OMIM phenotype MIM number exists for this neoplasm.** The genes themselves have OMIM gene entries, but I did not retrieve those numbers in this session and therefore do not quote them.

### 4.2 Fusion spectrum and frequencies

**Originating series (n = 12; 10 fusion-positive)** — *"we detected gene fusions in ten cases, including three novel fusions, FN1-MERTK, FN1-NTRK1, and FN1-TEK, each in one case, recurrent FN1-FGFR2 fusion in five cases, FN1-FGFR1 in one case, and FGFR1-PLAG1 in one case"* ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)).

**Largest molecular series (n = 33)** — *"RNA-sequencing revealed a fusion of FN1 in 76% of cases (25/33) with different 5′ partners, including most frequently FGFR2 (14 cases), TEK or FGFR1… Four CCMN had PDGFRA::USP8 fusions"* ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)). *(Note: the abstract says "5′ partners" where it means the 3′ partners; FN1 is the 5′ gene.)*

**Japanese reappraisal (n = 20; 15 fusion-positive)** — *"FN1::FGFR2 (n = 4), FN1::TEK (n = 1), FN1::MERTK (n = 1), PDGFRA::USP8 (n = 2), FN1 rearrangements with undetermined non-FGFR2 partners (n = 4), and PDGFRA rearrangements with undetermined partners (n = 3)"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).

**Synoviocytic/TMJ-enriched series (n = 21; RNA-seq successful in 13, fusions in 7)** — *"FN1::TEK (5 cases); FN1::PRG4 (2 cases); and MALAT1::FN1, PDGFRA::USP35, and TIMP3::ZCCHC7 (1 case each). Three tumors contained more than 1 fusion"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). The presence of **multiple concurrent fusions in 3/7** and of non-kinase partners (*PRG4*, a synoviocyte lubricin gene) is unusual and argues the fusion landscape is not yet fully resolved.

**Novel partners reported as single cases:** *FGFR3* — *"an in-frame fusion between Exon 31 of FN1 and Exon 3 of FGFR3, which was subsequently confirmed by reverse transcription-polymerase chain reaction"* ([Georgantzoglou N et al., Genes Chromosomes Cancer 2023; PMID 36504176](https://pubmed.ncbi.nlm.nih.gov/36504176/), doi:10.1002/gcc.23115).

**Pooled literature:** 41/61 evaluable cases *FN1*-rearranged, *FN1::FGFR2* in 24 ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).

### 4.3 Breakpoint architecture and retained domains

*"The breakpoints in the 5′ partner gene FN1 ranged from exons 11-48, retaining the domains of a signal peptide, FN1, FN2, and/or FN3, while the 3′ partner genes retained the transmembrane domain, tyrosine kinase (TK) domains, and/or Ig domain"* ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)). A documented example: *FN1* exon 29 :: *FGFR2* exon 7 ([PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)); *FN1* exon 31 :: *FGFR3* exon 3 ([PMID 36504176](https://pubmed.ncbi.nlm.nih.gov/36504176/)); *PDGFRA* exon 22 :: *USP8* exon 5, identical in all four cases ([PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/)).

In the closely related *FN1*::*FGFR1* fusions of PMT, the breakpoint range is tighter: *"The most upstream breakpoint of the FN1 gene was located at the 3′ end of exon 12, and the most downstream breakpoint of the FGFR1 gene was at the 5′ end of exon 9"*, with reciprocal *FGFR1::FN1* transcripts in 18.6% ([Liu X et al., Mod Pathol 2023; PMID 37391169](https://pubmed.ncbi.nlm.nih.gov/37391169/), doi:10.1016/j.modpat.2023.100266).

### 4.4 Variant classification, origin, population frequency

- **Somatic vs germline:** **Somatic**, without exception in the published literature. All detections are in tumour tissue by RNA-seq, FISH or RT-PCR; no germline fusion carrier has been reported.
- **Variant type/class:** **Structural — balanced or unbalanced reciprocal translocation producing an in-frame chimeric transcript.** Demonstrated karyotypically as a sole aberration in one case: *"t(4;15)(q12;q21) as a sole aberration"* ([PMID 38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/)). No recurrent point mutations, no copy-number signature, and no *IDH1/2*, *H3F3A/B*, *GNAS* or *BRAF* alterations have been reported in CSN.
- **ACMG/AMP classification:** Not applicable — ACMG/AMP germline criteria do not apply. Under somatic (AMP/ASCO/CAP) tiering these fusions are **Tier I–II for diagnosis** (entity-defining) but not for therapy in this disease. No ClinVar entry for these fusions in this disease context was retrieved.
- **Allele frequency in gnomAD / 1000 Genomes / TOPMed:** **Not applicable** — somatic fusions are absent from germline population databases.
- **Functional consequence:** **Gain of function** — ligand-dependent or ligand-hypersensitised constitutive kinase activation (see §6).

### 4.5 Modifier genes

**None identified.** No modifier-gene analysis has been published.

### 4.6 Epigenetic information

Genome-wide DNA methylation profiling has been performed in 20 CCMN cases alongside transcriptome profiling in 30: *"All cases with FN1::TEK fusion were located at TMJ and had histologic features of TGCT with or without chondroid matrix. They formed a distinct cluster on unsupervised clustering analyses based on whole transcriptome and genome-wide methylome data"* ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)). Harnisch & Fritchie summarise that *"chondroid TSGCT form a distinct cluster, both by transcriptomic as well as methylation analysis, apart from the other members of this CCMN family"*. **No disease-specific methylation classifier calibrated score, no ENCODE/Roadmap/DiseaseMeth entry, and no locus-level differential methylation data exist for this entity.** Related entities have been resolved epigenetically — e.g. *USP8*-rearranged tumours *"formed a distinct epigenetic group"* by the Heidelberg Sarcoma Classifier ([Arciuolo D et al., Mod Pathol 2026; PMID 41380847](https://pubmed.ncbi.nlm.nih.gov/41380847/)) — indicating methylation is an active and informative axis for this tumour family.

### 4.7 Chromosomal abnormalities

- t(2;10) implied by *FN1*(2q35)::*FGFR2*(10q26.13); t(2;8) by *FN1*::*FGFR1*(8p11.23); t(2;9) by *FN1*::*TEK*(9p21.2).
- **t(4;15)(q12;q21)** documented directly by karyotype as the sole cytogenetic aberration in a *PDGFRA::USP8* case ([PMID 38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/)).
- Genomes are otherwise simple; no aneuploidy, no complex karyotype, no *CDKN2A* deletion has been described in CSN (contrast: *CDKN2A* homozygous deletion was found in a malignant chondroblastoma-like osteosarcoma/PMT with *FN1-FGFR1*, [Saba KH et al., Genes Chromosomes Cancer 2019; PMID 31066955](https://pubmed.ncbi.nlm.nih.gov/31066955/)).

---

## 5. Environmental Information

- **Environmental factors (toxins, radiation, pollution, occupational exposure):** **No data.** No CTD, EPA or TOXNET association with this entity was retrieved; no case has been attributed to an exposure.
- **Lifestyle factors (smoking, diet, exercise, alcohol):** **No data.** No CDC/WHO/NHANES-based association exists. Repetitive use/trauma has been proposed for the *mimic* TPC but not for CSN ([PMID 39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/)); in the HMGA2-rearranged para-articular mimic, *"No patient had a history of trauma"* ([PMID 43085664](https://pubmed.ncbi.nlm.nih.gov/43085664/)).
- **Infectious agents:** **None.** No pathogen has been implicated. Clinically relevant only as a *mimic* in the opposite direction: a spinal CSN was operated on as a presumed epidural abscess ([PMID 42695023](https://pubmed.ncbi.nlm.nih.gov/42695023/)), and a TMJ-region case was initially managed as otitis media with tympanostomy ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)).
- **Local biochemical milieu:** CPPD crystal deposition co-occurs in a minority — *"extensive calcium pyrophosphate dihydrate deposition in two cases"* of 12 ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)) and *"Three fusion-positive tumors harbored calcium pyrophosphate dihydrate crystals"* of 15 ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)). ChEBI term for the crystal species: **CHEBI:32598** (calcium diphosphate), verified via OLS4. Causal direction unestablished.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

> **Step 1.** A somatic, balanced chromosomal translocation (e.g. t(2;10) for *FN1*::*FGFR2*; t(4;15)(q12;q21) for *PDGFRA::USP8*) occurs in a single synoviocyte or closely related mesenchymal cell of a joint, tendon sheath or peri-articular soft tissue → **results in** an in-frame chimeric gene. *Demonstrated* (RNA-seq, FISH, karyotype; [PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/), [PMID 38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/)).
>
> **Step 2.** The chimeric gene places the receptor tyrosine kinase coding sequence under the **constitutively active, connective-tissue–dominant *FN1* promoter** → **leads to** gross overexpression of the kinase moiety in a cell type that natively transcribes *FN1* at very high level. *Demonstrated for the homologous PMT fusion*: *"The FN1 gene possibly provides its constitutively active promoter and the encoded protein's oligomerization domains to overexpress and facilitate the activation of the FGFR1 kinase domain"* ([Lee JC et al., J Pathol 2015; PMID 25319834](https://pubmed.ncbi.nlm.nih.gov/25319834/), doi:10.1002/path.4465). *Inferred* for CSN by homology, supported by PDGFRα protein overexpression on IHC in *PDGFRA::USP8* cases ([PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/)).
>
> **Step 3.** The retained FN1 N-terminal **FN type I/II/III oligomerisation domains** drive self-association of the chimera in the extracellular matrix, while the retained transmembrane and kinase domains anchor and transduce → **results in** receptor clustering and trans-autophosphorylation. *Inferred from domain architecture*; the retained-domain inventory is directly demonstrated ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)).
>
> **Step 3b (branch).** Where the fusion breakpoint deletes the FGFR **Ig1 (D1) autoinhibitory domain**, autoinhibition is relieved independently of ligand: *"The fusion event in this case involves the loss of the FGFR1 Ig1 (D1) domain, a mechanism proposed to drive oncogenesis by releasing FGFR1 from autoinhibition"* ([Shah A et al., J Cutan Pathol 2025; PMID 39945063](https://pubmed.ncbi.nlm.nih.gov/39945063/), doi:10.1111/cup.14794).
>
> **Step 3c (branch).** Unlike leukaemia-type FGFR1 fusions, the chimera usually **retains its ligand-binding domains**, so activation is ligand-amplified rather than purely ligand-independent: *"unlike the prototypical leukaemia-inducing FGFR1 fusion genes, which are ligand-independent, the FN1-FGFR1 chimeric protein was predicted to preserve its ligand-binding domains, suggesting an advantage of the presence of its ligands… in the activation of the chimeric receptor tyrosine kinase, thus effecting an autocrine or a paracrine mechanism of tumourigenesis"* ([PMID 25319834](https://pubmed.ncbi.nlm.nih.gov/25319834/)). *Predicted/inferred.*
>
> **Step 3d (branch, PDGFRA route).** USP8, a deubiquitinase, fused to PDGFRα is proposed to stabilise the receptor against ubiquitin-mediated turnover and/or supply dimerisation, converging on the same output: the authors conclude the tumours *"are united through activation of protein kinases"* ([PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/)). *Inferred.*
>
> **Step 4.** Constitutive RTK activation → **leads to** engagement of the canonical downstream cascades **RAS–RAF–MEK–ERK (MAPK)** and **PI3K–AKT–mTOR**, plus PLCγ and STAT arms. *Inferred for this entity* — no phospho-signalling or pathway-perturbation experiment has been published in CSN. KEGG/Reactome pathway anchors: FGFR signalling, PDGFR signalling, TIE2/angiopoietin signalling.
>
> **Step 5.** The transformed synoviocyte clone **proliferates as expansile nodules of large, eosinophilic, moderately atypical polygonal cells**. *Demonstrated*: *"Expansile nodules of large, moderately atypical synoviocytes were present"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)).
>
> **Step 6.** The clone **aberrantly executes a chondrogenic matrix programme**, depositing chondroid/cartilaginous matrix around itself → **results in** the defining histology. *Demonstrated morphologically*; the lineage-switch mechanism itself is *inferred*. Folpe's group documented that cells sitting in cartilage-like lacunae are still synoviocytes, not chondrocytes: *"Cells within lacunae showed a synoviocytic phenotype (clusterin positive; S100 protein and ERG negative)"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)) — this is the single strongest piece of evidence that matrix production is a neoplastic synoviocyte behaviour rather than entrapment of native cartilage.
>
> **Step 7.** Progressive **biomineralisation of the matrix**, beginning pericellularly: *"The process of calcification in chondroid synoviocytic neoplasm seems to begin with 'membranous' calcification around individual synoviocytes, progressing over time to trap individual cells and small groups of cells within matrix"* (Kao et al., as reported in the Modern Pathology article summary) → **produces** the "grungy", lace-like or chondroblastoma-like calcification seen radiologically and histologically ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/); [PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/): calcification in 48/55, 87%). GO anchor: **GO:0031214** (biomineral tissue development), verified via OLS4.
>
> **Step 8 (parallel "landscape" branch).** The neoplastic synoviocytes express **CSF1** → **recruits** CSF1R-bearing non-neoplastic monocytes/macrophages, foam cells, siderophages and osteoclast-like giant cells, which constitute the bulk of the lesion. *Demonstrated in CSN*: tumours were *"frequently CSF1 positive by chromogenic in situ hybridization (8/13)"* with *"Background small histiocytes… CD163 positive (12/12)"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). *Mechanism established in the parent lesion TGCT*: *"a tumor-landscaping effect with aberrant CSF1 expression in the neoplastic cells, leading to the abnormal accumulation of nonneoplastic cells that form a tumorous mass"* ([West RB et al., PNAS 2006; PMID 16407111](https://pubmed.ncbi.nlm.nih.gov/16407111/), doi:10.1073/pnas.0507321103). Directly corroborated in CSN by the minority-clone FISH finding: *"FN1 or PDGFRA rearrangement signals were restricted to epithelioid/polygonal cells, indicating that these were neoplastic elements mixed with abundant reactive cells"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).
>
> **Step 9.** The combined mass of neoplastic nodules + calcified matrix + recruited inflammatory landscape → **produces** a slowly expanding, firm, calcified peri-articular mass → **causes** local pain, swelling, and (at the TMJ/skull base) cranial nerve and otologic deficits, with bone scalloping but no cortical destruction or periosteal reaction in typical cases ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/)).
>
> **Step 10 (terminal).** Because downstream oncogenic pressure is limited and no secondary driver (TP53, CDKN2A) accrues, the lesion **remains locally aggressive and never metastasises** — *"No metastases or deaths from disease were observed"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)); *"no reports of malignant biologic behavior"* ([Chi AC et al., Oral Surg Oral Med Oral Pathol Oral Radiol 2024; PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)).

### 6.2 Component detail against the checklist

- **Molecular pathways.** FGFR signalling (**GO:0008543**, fibroblast growth factor receptor signalling pathway — verified via OLS4), PDGFR signalling, TIE2/angiopoietin signalling, downstream MAPK/ERK and PI3K–AKT–mTOR. **Upstream** = the fusion and its promoter capture; **downstream** = MAPK/PI3K, chondrogenic transcriptional output, CSF1 induction. Relevant GO regulatory terms: **GO:0045743** (positive regulation of FGFR signalling pathway), **GO:0007169** (transmembrane receptor protein tyrosine kinase signalling pathway).
- **Cellular processes.** Clonal proliferation of synoviocytes; chondroid/metaplastic differentiation; pericellular matrix mineralisation; chemokine-driven recruitment of mononuclear phagocytes; osteoclast-like giant cell formation; haemosiderin accumulation (siderophages). Mitotic activity is minimal: *"Pathological mitotic figures were absent or extremely rare, and no obvious necrosis was observed"* ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).
- **Protein dysfunction.** Chimeric transmembrane receptor with an ECM-binding/oligomerising N-terminus; gain of function by overexpression ± loss of the Ig1 autoinhibitory module ([PMID 39945063](https://pubmed.ncbi.nlm.nih.gov/39945063/)). No misfolding/aggregation mechanism.
- **Metabolic changes.** **None described.** Specifically, phosphate metabolism is *not* deranged (FGF23-negative; see §3.4) — the key metabolic contrast with PMT, where *"Both the phosphaturia and the TIO are due to paraneoplastic production of FGF23 (a phosphatonin) by the neoplastic cells"* ([Sent-Doux KN et al., Hum Pathol 2018; PMID 29514106](https://pubmed.ncbi.nlm.nih.gov/29514106/)).
- **Immune system involvement.** Non-autoimmune, non-immunodeficient. A CSF1-driven myeloid "landscape" is intrinsic to the lesion (Step 8). GO anchors: GO:0071636-adjacent macrophage chemotaxis terms; CL:0000235 (macrophage), CL:0000092 (osteoclast).
- **Tissue damage mechanisms.** Mass effect, pressure erosion/scalloping of adjacent bone, and — at the skull base — frank bone destruction and cranial-nerve compression ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)). No ischaemia, fibrosis-driven failure, or necrosis.
- **Biochemical abnormalities.** No enzyme deficiency, receptor-loss, or channelopathy. CPPD crystal deposition occurs in a minority (CHEBI:32598).
- **Molecular profiling.** *Transcriptomics:* whole-transcriptome profiling in 30 CCMN, which separated *FN1::TEK*/TMJ tumours into their own cluster ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)). *Epigenomics:* genome-wide methylome in 20 cases, same conclusion. *Proteomics, metabolomics, lipidomics:* **none published.** *Genomic structural features:* simple genomes with a single balanced translocation.
- **Advanced technologies.** *Single-cell and spatial transcriptomics:* **none published for this entity.** The nearest spatial evidence is FISH-based: rearrangement signals confined to epithelioid/polygonal cells ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)). *Multi-omics integration:* the Benard series (RNA + methylation + morphology) is the only one. *Functional genomics screens (CRISPR/RNAi), DepMap:* **no CSN model or cell line exists**, so none have been performed.

### 6.3 Suggested ontology terms for mechanism

| Concept | Term |
|---|---|
| FGFR signalling | GO:0008543 |
| Positive regulation of FGFR signalling | GO:0045743 |
| Transmembrane RTK signalling | GO:0007169 |
| Biomineral tissue development | GO:0031214 |
| Regulation of biomineral tissue development | GO:0070167 |
| Cartilage/chondroid matrix formation (morphologic finding) | NCIT:C229439 "Chondroid Matrix Formation" |
| Synovial cell (neoplastic compartment) | CL:0000214 |
| Type B synovial cell / fibroblast-like synoviocyte | CL:0002301 |
| Type A synovial cell (macrophage-like) | CL:0002302 |
| Macrophage (recruited landscape) | CL:0000235 |
| Osteoclast / osteoclast-like giant cell | CL:0000092 |
| Chondrocyte (phenotypic mimic, not the tumour cell) | CL:0000138 |
| Calcium diphosphate (CPPD crystals) | CHEBI:32598 |

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary:** synovium-lined structures — joints, tendon sheaths and bursae. Tang et al. place the entity firmly here: *"tenosynovial giant cell tumor and chondroid synoviocytic neoplasm are the only true neoplasms of synoviocytes"* ([Tang YL et al., Mod Pathol 2026;39(1):100913; PMID 41093145](https://pubmed.ncbi.nlm.nih.gov/41093145/), doi:10.1016/j.modpat.2025.100913).

**Site distribution (pooled, n = 88):** distal extremities (feet, hands, wrists, forearms) n = 64; TMJ/temporal/parotid region n = 19; buttock soft tissue n = 3; hamstring tendons n = 1; perineum n = 1 ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)). In the synoviocyte-defined CSN series the balance inverts toward the head: TMJ region 16/21, extremities 4, spine 1 ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). NCIT:C229438 adds hip, knee, thumb and spine.

**Secondary organ involvement (TMJ/skull-base tumours only):** petrous temporal bone, parotid gland, sphenoid sinus, temporal fossa, masticator space, middle ear/external auditory canal, facial nerve, lingual nerve territory ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/); [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/)). **Spinal epidural space** in one reported case ([PMID 42695023](https://pubmed.ncbi.nlm.nih.gov/42695023/)).

**Body systems:** musculoskeletal (primary); head and neck / cranial nervous system and auditory system (secondary, TMJ subgroup); integumentary (superficial acral/subungual variants, [PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)); central nervous system by compression (spinal case only).

### 7.2 Tissue and cell level

- **Tissues:** synovial membrane and tenosynovium; peri-articular fibrous connective tissue; neoplastic chondroid/cartilaginous matrix; subcutis and dermis in superficial acral cases. UBERON anchors (verified via OLS4): **UBERON:0007616** (layer of synovial tissue), **UBERON:0002217** (synovial joint), **UBERON:0000304** (tendon sheath), **UBERON:0011233** (synovial membrane of synovial tendon sheath), **UBERON:0003700** (temporomandibular joint), **UBERON:0011318** (capsule of TMJ), **UBERON:0011319** (disc of TMJ).
- **Neoplastic cell population:** synoviocytes — **CL:0000214** (synovial cell); more specifically the fibroblast-like/type B compartment, **CL:0002301**. Identity established immunophenotypically: *"The synoviocytes expressed clusterin (17/19) and less often desmin (3/15)"*, and lacunar cells retained this phenotype ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)).
- **Non-neoplastic recruited populations:** small histiocytes (CD163+ 12/12; **CL:0000235**), foamy macrophages, siderophages, osteoclast-like multinucleated giant cells (**CL:0000092**) — present in 38/53 (72%) of pooled cases ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).

### 7.3 Subcellular level

No disease-specific subcellular pathology has been described. Mechanistically implicated GO cellular components: **plasma membrane** (GO:0005886) — site of the chimeric receptor; **extracellular matrix/extracellular region** (GO:0031012 / GO:0005576) — site of FN1-moiety oligomerisation and matrix mineralisation; **cytoplasm** for haemosiderin accumulation in siderophages. *These are inferred from protein domain architecture and histology, not from direct subcellular localisation studies in this tumour.*

### 7.4 Localisation and lateralisation

**Unilateral and solitary** in all reported cases. No multifocal, bilateral or systemic presentation has been described. Growth is **multinodular/multilobular within a single anatomic compartment** — *"All tumors (80/80) exhibited a lobular growth pattern"* ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)) — which is relevant to recurrence after piecemeal excision.

---

## 8. Temporal Development

### 8.1 Onset

- **Age:** adult-onset. Median/mean 50–57 years across series; full reported range **11–87 years** (pooled, [PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)) and 14–87 years ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)). Paediatric onset is exceptional. Not congenital.
- **Onset pattern:** **insidious and chronic.** Documented symptom-to-diagnosis intervals: 3 years (subungual hallux, [PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)); 4 years of stability then discomfort (finger, [PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/)); 6 years (hearing loss, [PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)); 8 years (parotid-region mass, [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/)).

### 8.2 Progression

- **Staging:** **No AJCC stage, no FNCLCC grade, and no validated risk-stratification system applies.** The tumour is non-metastasising; WHO STB6 assigns a behaviour category of **"Intermediate"** ([PMID 42839882](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)). I found no ICD-O behaviour code assignment.
- **Progression rate:** **slow**, measured in years. *"All 20 tumors followed an indolent clinical course"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)). Radiology is correspondingly bland: lesions *"appeared indolent/benign"* ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/)).
- **Course pattern:** **slowly progressive, then stable after complete excision**; local persistence/recurrence in a minority.
- **Duration:** effectively **cured by complete excision**; otherwise chronic and persistent. Lifelong systemic disease does not occur.
- **Exception — the aggressive tail:** a minority of TMJ/skull-base tumours grow to 4–6 cm with bone destruction over years ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/); [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/)), and 24% of the Mayo CSN cohort were *"alive with persistent/recurrent local disease"* at a median 38 months ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)).

### 8.3 Patterns

- **Remission:** **treatment-induced only** (complete surgical excision). **No spontaneous regression has been reported.** However, spontaneous *stability* is documented: 4 TMJ tumours were *"successfully followed up without surgery for 9 to 60 months"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).
- **Critical periods:** there is no developmental window. The one clinically actionable window is **at first surgery**: every reported recurrence in the pooled literature followed *incomplete* excision ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/): *"2 reported local recurrences (after incomplete excision)"*). The second is **at first biopsy**, where misdiagnosis as chondrosarcoma risks catastrophic overtreatment — the explicit motivation of the Kallen series, which emphasised distinguishing the entity *"from malignant chondrosarcoma"* ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/)).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**No prevalence or incidence figure exists for this disease.** There is no Orphanet prevalence class, no SEER histology-specific rate, no GBD estimate, and no national registry. What can be stated factually is the cumulative reported case count and its trajectory:

| Source | Cumulative reported cases | Date |
|---|---|---|
| Liu et al. — originating series | 12 | 2021 ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)) |
| Chi et al. literature review | *"only 50 well-documented cases in the English-language literature"* | 2024 ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)) |
| Feng et al. | 5 new + 87 reviewed | 2025 ([PMID 39798957](https://pubmed.ncbi.nlm.nih.gov/39798957/)) |
| Weng et al. pooled analysis | 88 | 2026 ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)) |
| Gross & Fritchie review | *"nearly 100 CCMNs have been reported"* | 2026 ([PMID 41412024](https://pubmed.ncbi.nlm.nih.gov/41412024/)) |

The true frequency is certainly higher than reported, since cases were historically filed as soft tissue chondroma, chondroid TGCT, or tophaceous pseudogout — a reclassification explicitly documented: within one 33-case cohort, *"15 cases showed morphologic overlap with soft tissue chondroma, 8 cases with tophaceous pseudogout, and 10 cases with chondroid TGCT"* ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)).

### 9.2 Genetic etiology parameters

All of the following are **not applicable** because the disease is caused by somatic fusions in a sporadic neoplasm, not by germline variation:

- **Inheritance pattern:** not heritable; sporadic somatic. No AD/AR/X-linked/mitochondrial/polygenic model.
- **Penetrance, expressivity, anticipation:** not applicable.
- **Germline mosaicism:** not reported, not applicable.
- **Founder effects:** none; no population-specific fusion variant has been described.
- **Consanguinity:** no role.
- **Carrier frequency:** not applicable; no carrier screening.

### 9.3 Population demographics

- **Ethnic/ancestral predilection:** **none identified.** Cases are reported from North America, Europe (France, Germany, Spain/Greece), East Asia (Japan, China, Taiwan, Singapore), the Middle East and South Asia. The French ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)), Japanese ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)) and Chinese ([PMID 39798957](https://pubmed.ncbi.nlm.nih.gov/39798957/)) series report concordant fusion spectra, arguing against ancestry-specific biology.
- **Geographic distribution:** worldwide; no endemic clustering. Reporting density reflects referral-centre molecular capability, not true geography.
- **Geographic distribution of specific variants:** none; *FN1::FGFR2* is the dominant fusion in every geographic series.
- **Sex ratio:** approximately **1:1** in primary series (Kallen 17 M : 16 F; Kao 10 M : 11 F; Nishino 7 M : 8 F), with one pooled review reporting **F:M 51:35** ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)). Report as "approximately equal, possible slight female excess, unresolved."
- **Age distribution:** unimodal, centred on the 5th–6th decades; tails to adolescence and the ninth decade.

---

## 10. Diagnostics

### 10.1 Overall approach

Diagnosis is **histopathological, confirmed molecularly.** There is no blood test, no biomarker, and no screening pathway. The practical algorithm is: imaging → excisional/incisional biopsy → morphology (multinodular chondroid matrix + grungy calcification + large eosinophilic synoviocytes + osteoclast-like giant cells) → **exclude phosphaturic mesenchymal tumour (FGF23 ISH) and chondrosarcoma** → confirm with RNA-based fusion testing or *FN1* FISH.

### 10.2 Laboratory tests

**No diagnostic serum or urine abnormality exists.** Serum phosphate, alkaline phosphatase and FGF23 are normal — their *normality* is diagnostically useful in excluding PMT. Relevant LOINC-codable tests for the exclusionary workup: serum phosphate, serum calcium, intact FGF23, 1,25-dihydroxyvitamin D. No laboratory monitoring is required.

### 10.3 Biomarkers

**No circulating, FDA-recognised, or prognostic biomarker exists.** The only validated biomarker is the tissue fusion transcript itself: *"Detecting FN1 gene fusions aids in distinguishing CCMN from morphologically similar tumours"* ([PMID 39798957](https://pubmed.ncbi.nlm.nih.gov/39798957/)).

### 10.4 Imaging

| Modality | Findings | Evidence |
|---|---|---|
| **Radiograph/CT** | Well-circumscribed soft tissue mass with variable internal calcification; may scallop adjacent bone; **no cortical destruction or periosteal reaction** in typical cases; calcifications *"scattered, coarse, and grungy in appearance"* | [PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/); [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/) |
| **MRI** | T1 hypointense / T2 hyperintense with low-signal calcific and cartilaginous foci; heterogeneous enhancement. Hand case: *"a 12 × 8 × 18 mm oval enhancing subcutaneous mass"* with peripheral hyperintensity. Perineal case showed *"progressive enhancement and gradually fills towards the center"*, initially read as haemangioma | [PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/); [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/); [PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/) |
| **Ultrasound** | *"A hypo- to isoechoic nodular lesion… heterogeneous internal echotexture with areas of calcification"* | [PMID 40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/) |
| **Aggressive-appearing minority** | *"an expansive tumor infiltrating and destroying the right lateral skull base"*, 5.8 × 5.3 × 4.7 cm | [PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/) |

**Imaging alone cannot establish the diagnosis** and has repeatedly misled: pre-operative impressions have included TGCT, haemangioma, parotid neoplasm, otitis media, and epidural abscess.

### 10.5 Functional tests and electrophysiology

Not diagnostic. **Audiometry** and **facial nerve function grading (House–Brackmann)** are relevant for TMJ/skull-base tumours as deficit-documentation and outcome measures, not for diagnosis ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)). No role for EEG, EMG, ECG, NCS or pulmonary function testing.

### 10.6 Biopsy / histopathology — the diagnostic core

**Gross:** small (mean 2.1 cm, Kallen n=33; pooled mean 2.68 cm, range 0.5–6.9 cm), tan-white, rubbery, often gritty.

**Microscopy:**
- *"multinodular architecture with a prominent chondroid matrix"* with bland polygonal cells and calcified deposits ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/))
- *"nodular/lobular growth of polygonal to stellate cells within a chondroid matrix, often accompanied by various patterns of calcification, resembling those described for the chondroblastoma-like variant of soft tissue chondroma"* ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/))
- In synoviocyte-rich (CSN) cases: *"all were composed of synoviocytes, small histiocytes, foamy macrophages, siderophages, and osteoclast-like giant cells in variably hyalinized background. Expansile nodules of large, moderately atypical synoviocytes were present, in addition to 'chondroblastoma-like,' 'chondroma-like,' or 'phosphaturic mesenchymal tumor-like' calcified matrix"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/))
- Matrix patterns reported historically in chondroid TGCT: *"chondromyxoid, chondro-osseous, hyaline-like, and lace-like calcification similar to that seen in chondroblastoma"* ([PMID 21087985](https://pubmed.ncbi.nlm.nih.gov/21087985/))
- **Nuclear atypia is frequent and must not be over-read**: *"Nuclear atypia was frequent"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)); mitoses absent/rare; necrosis absent ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).

**Immunohistochemistry / in situ hybridisation (from the CSN series, n = 21):** clusterin **17/19 positive**; desmin **3/15**; CSF1 by CISH **8/13 positive** but CSF1 by IHC **0/3**; CD163 in background histiocytes **12/12**; **FGF23 0/10 (negative)**; lacunar cells clusterin-positive, S100-negative, ERG-negative ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). In *PDGFRA::USP8* cases, *"immunohistochemical staining confirmed the presence of PDGFRα overexpression"* ([PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/)).

**Caveats on IHC:** results are inconsistent across series. One acral case was *"diffuse and strong"* ERG-positive and patchily S100-positive ([PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/)), contradicting the ERG-negative lacunar phenotype above. The pooled review concludes bluntly: *"To date, no immunohistochemical markers have been identified as significantly beneficial in diagnosing"* CCMN ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)). D2-40 and YKL-40 *"may provide support but are not specific"* ([PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/)). FGFR1 IHC has value chiefly for the PMT differential, where it is positive in 82% (45/55) ([Lee JC et al., Mod Pathol 2016; PMID 27443518](https://pubmed.ncbi.nlm.nih.gov/27443518/)).

### 10.7 Genetic testing

**This is somatic tumour testing, not germline genetic testing.** No GTR-listed germline test, no GeneReviews chapter, and no ClinGen curation exists.

| Modality | Utility in this disease |
|---|---|
| **Targeted RNA sequencing / fusion panel** | **The reference standard.** Used in every defining study; e.g. *"targeted RNA-seq with a 115-gene panel"* ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)); TruSight RNA Fusion panel ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)). Detects novel partners that FISH misses. Sensitivity in series: 76% (25/33) for *FN1* ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)); RNA-seq failed in 8/21 archival CSN cases ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)) — a real limitation in decalcified specimens. |
| **FISH (*FN1* break-apart; *PDGFRA*)** | Useful, widely available, and uniquely able to show **which cells carry the rearrangement**, which established the minority-clone model ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)). **Less sensitive than RNA-seq**: in the related synovial chondromatosis work, *"RNA sequencing revealed the presence of the FN1-ACVR2A fusion in several cases that were negative by FISH suggesting that the true prevalence of this fusion is potentially higher"* ([Amary F et al., Mod Pathol 2019; PMID 31273315](https://pubmed.ncbi.nlm.nih.gov/31273315/), doi:10.1038/s41379-019-0315-8). |
| **RT-PCR** | Confirmatory for a known breakpoint ([PMID 36504176](https://pubmed.ncbi.nlm.nih.gov/36504176/)). |
| **Karyotype** | Occasionally informative — t(4;15)(q12;q21) as a sole aberration ([PMID 38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/)). Not routine. |
| **DNA methylation profiling** | **Research-grade**; separates the *FN1::TEK*/TMJ subgroup ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)). No validated calibrated classifier for routine diagnosis. |
| **WGS / WES** | **No established role.** DNA-based exome sequencing poorly detects these fusions; no recurrent SNV target exists. |
| **Gene panels (DNA), chromosomal microarray, mitochondrial DNA testing, repeat-expansion testing** | **Not applicable / no role.** |

### 10.8 Omics-based diagnostics

- **RNA sequencing:** diagnostic standard (above). Repositories: no CSN-specific GEO/ArrayExpress series was retrieved.
- **Proteomics, metabolomics, epigenomics, liquid biopsy:** **no diagnostic application; no published data.** Liquid biopsy is conceptually inapplicable to a non-metastasising localised lesion.

### 10.9 Clinical criteria and differential diagnosis

There are **no society diagnostic criteria, no DSM/ICD operational definition, and no NCCN pathway** for this entity. The practical criteria are the WHO STB6 morphologic + molecular description ([PMID 42839882](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)).

**Differential diagnosis, with discriminators:**

| Mimic | Discriminator | Evidence |
|---|---|---|
| **Phosphaturic mesenchymal tumour** | FGF23 ISH/IHC positive; hypophosphataemia + TIO; *FN1::FGFR1* or *FN1::FGF1*; FGFR1 IHC positive in 82% | [PMID 27443518](https://pubmed.ncbi.nlm.nih.gov/27443518/); [PMID 29514106](https://pubmed.ncbi.nlm.nih.gov/29514106/); CSN is FGF23-negative 0/10 ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)) |
| **Low-grade / extraskeletal chondrosarcoma** | Permeative growth, bone destruction, higher cellularity, IDH1/2 in some; **the single most dangerous misdiagnosis** | [PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/) |
| **Soft tissue chondroma** | Hyaline cartilage lobules; MONDO:0006423; *FN1* alterations in ~50% by FISH but **no ACVR2A** | [PMID 31273315](https://pubmed.ncbi.nlm.nih.gov/31273315/) |
| **Synovial chondromatosis** | **FN1::ACVR2A** fusion, recurrent in 57%; multiple free-floating bodies | [PMID 31273315](https://pubmed.ncbi.nlm.nih.gov/31273315/) |
| **Conventional TGCT** | **CSF1 rearrangement** (CSF1::COL6A3, CSF1::S100A10); no chondroid matrix | [PMID 16407111](https://pubmed.ncbi.nlm.nih.gov/16407111/) |
| **Tenosynovitis with psammomatous calcifications** | Round psammomatous calcific debris in tenosynovium, histiocytoid cells, **no fusion**, no recurrence (0/12 followed); strongly female, acral | [PMID 39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/) |
| **Tophaceous pseudogout / CPPD** | CPPD crystals; but note 8/33 CCMN overlapped morphologically with it ([PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/)) and 5 fusion-negative tumours with abundant crystal deposition *"may represent reactive conditions"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)) |
| **Para-/intra-articular chondrohamartomatous tumour** | **HMGA2 rearrangement** (HMGA2::LPP, HMGA2::LUM), HMGA2 IHC+, adipocytic+osseous+vascular components, knee predilection, distinct methylation profile | [Makise N et al., Mod Pathol 2026; PMID 43085664](https://pubmed.ncbi.nlm.nih.gov/43085664/) |
| **Chondroid tumour with FOS::PABPN1** | FOS IHC+, *WIF1* overexpression, young patients, peri-osseous | [Kharmoum J et al., Genes Chromosomes Cancer 2026; PMID 42565647](https://pubmed.ncbi.nlm.nih.gov/42565647/) |
| **Acral fibrochondromyxoid tumour; OGT-rearranged neoplasm; GLI1-altered neoplasm; myoepithelioma; glomus tumour; superficial acral fibromyxoma** | Distinct molecular/epigenetic signatures | [PMID 43106064](https://pubmed.ncbi.nlm.nih.gov/43106064/); [PMID 38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/) |
| **Calcifying aponeurotic fibroma** | Also *FN1*-rearranged; paediatric, palmar/plantar aponeurosis | [Nishio J et al., Cancer Genomics Proteomics 2026; PMID 41771581](https://pubmed.ncbi.nlm.nih.gov/41771581/) |
| **Inflammatory myofibroblastic tumour** | Can share *PDGFRA::USP8*; distinguished by methylation (IMT calibrated score 0.99) and morphology | [Vernemmen AIP et al., Genes Chromosomes Cancer 2025; PMID 39950323](https://pubmed.ncbi.nlm.nih.gov/39950323/) |

A caution on fusion specificity: *"this case expands the landscape of kinase fusions in IMT… further highlighting the genetic pleiotropy of kinase gene fusions in soft tissue tumors"* ([PMID 39950323](https://pubmed.ncbi.nlm.nih.gov/39950323/)) — and *FN1::FGFR1* also occurs in primary cutaneous spindle cell sarcoma ([PMID 39945063](https://pubmed.ncbi.nlm.nih.gov/39945063/)) and in a chondroblastoma-like osteosarcoma ([PMID 31066955](https://pubmed.ncbi.nlm.nih.gov/31066955/)). **The fusion is necessary context, not sufficient proof; morphology must agree.**

### 10.10 Screening

**No screening is indicated or available.** No newborn screening, no carrier screening, no cascade screening, no population imaging screen. The disease is somatic, sporadic, non-heritable and non-lethal.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

- **Disease-specific mortality: zero reported.** *"No metastases or deaths from disease were observed"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)); *"no reports of malignant biologic behavior"* ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)); *"Currently, there are no reported cases of metastasis"* ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).
- **5-/10-year survival:** not formally computed; expected to equal that of the age-matched population. No SEER data exist.
- **Life expectancy:** unaffected.

### 11.2 Morbidity and function

- **Local recurrence** is the principal morbidity. Mayo CSN cohort: of 17 patients followed a median 38 months (range 4–173), *"13 (76%) to be alive without evidence of disease and 4 (24%) to be alive with persistent/recurrent local disease"* ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)). Pooled CCMN literature is more favourable: *"Among the patients with available follow-up data, two cases experienced recurrence"* ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)), and *"2 reported local recurrences (after incomplete excision)"* among 50 ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)). **The difference is explained by case mix:** the synoviocyte-rich, TMJ-predominant CSN definition selects for the more locally aggressive tail; the acral-predominant CCMN definition selects for indolent lesions.
- **Disability outcomes:** none for acral tumours after excision. For skull-base tumours, permanent facial-nerve deficit and hearing loss can result from tumour or from resection; one patient improved from House–Brackmann V to III post-operatively ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)).
- **Quality-of-life measures:** **no EQ-5D, SF-36, PROMIS or disease-specific PRO data exist.**

### 11.3 Disease course and complications

Complications are mechanical and site-determined: bone scalloping; skull-base erosion; cranial nerve VII palsy; conductive/sensorineural hearing loss; spinal cord/root compression (one case). No infection, organ failure, or systemic complication is attributable to the tumour. **Recovery is complete after margin-negative excision** in the great majority; salvage re-excision is effective where recurrence occurs.

### 11.4 Prognostic factors

**No validated prognostic model, biomarker, or nomogram exists.** Factors supported by the descriptive literature:

| Factor | Direction | Evidence |
|---|---|---|
| **Completeness of excision** | The dominant determinant — recurrences clustered after incomplete excision | [PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/) |
| **Anatomic site (TMJ/skull base vs acral)** | TMJ/skull base → higher persistence, greater functional morbidity, harder margins | [PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/) vs [PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/) |
| **Nuclear atypia** | **Not prognostic** — frequent, yet behaviour remains indolent | [PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/); [PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/) |
| **Fusion partner** | *FN1::TEK* marks the TMJ/TGCT-like subgroup, but **no partner has been shown to predict recurrence** | [PMID 39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/) |
| **Fusion presence vs absence** | No prognostic effect demonstrated in CSN; in the related PMT, *"No significant correlation was identified between fusions and recurrence (P = .786)"* | [PMID 37391169](https://pubmed.ncbi.nlm.nih.gov/37391169/) |

---

## 12. Treatment

### 12.1 Surgery — the only established treatment

**Complete surgical excision with negative margins is the standard and usually curative.** NCIT suggested terms: **NCIT:C15329** (Surgery) / surgical resection; local excision; marginal excision.

- *"Surgical resection"* was the standard approach across 88 pooled cases ([PMID 41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/)).
- Acral example: *"Surgical excision was performed with negative margins… The patient recovered well postoperatively, with no evidence of recurrence at final follow-up"* ([PMID 42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/)).
- Skull base example (radical): *"tumor resection via a transparotideal-infratemporal approach, including complete parotidectomy, resection of the zygomatic and the ascending mandibular branch of the facial nerve"*, with galea-periosteum/fibrin glue/autologous fat reconstruction; *"no residual tumor has been detected in imaging studies (MRI and CT) within 2 years and 4 months"* ([PMID 39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/)).
- Spinal example: surgical decompression, with imaging resolution at 12 months and asymptomatic status at 18 months ([PMID 42695023](https://pubmed.ncbi.nlm.nih.gov/42695023/)).

**Active surveillance is a legitimate alternative in selected TMJ cases**: *"4 patients with temporomandibular joint tumors were successfully followed up without surgery for 9 to 60 months"* ([PMID 40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/)).

**Because the tumour never metastasises, mutilating surgery is rarely justified** — which is precisely why misdiagnosis as chondrosarcoma matters ([PMID 37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/)).

### 12.2 Pharmacotherapy

**There is no established systemic therapy, no approved drug, and no reported case of drug treatment for this disease.** My searches returned no CSN/CCMN patient treated with any systemic agent.

**Theoretical targets, with the honest caveat that none has been tested in this disease:**

| Target | Agents (NCIT term) | Rationale and status |
|---|---|---|
| **FGFR1/2/3** | Pemigatinib (NCIT:C123834-class FGFR inhibitor), infigratinib, futibatinib, erdafitinib, derazantinib | FDA-approved for *FGFR2*-fusion cholangiocarcinoma and *FGFR3*-altered urothelial carcinoma, not for soft tissue tumours. Pemigatinib achieved ORR 35.5% (38/107) in previously treated *FGFR2*-fusion cholangiocarcinoma ([Frontiers in Pharmacology 2024 review](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2024.1509891/full)). **No CSN data.** Gatekeeper mutations (e.g. FGFR2 V564F) are the common acquired-resistance mechanism. |
| **NTRK1** | Larotrectinib, entrectinib | Tumour-agnostic approvals exist; relevant only to the single reported *FN1-NTRK1* case ([PMID 33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/)). **No CSN data.** |
| **PDGFRα** | Imatinib, avapritinib | Relevant to *PDGFRA::USP8* cases ([PMID 37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/)). **No CSN data.** |
| **CSF1R** | Pexidartinib (Turalio), vimseltinib (Romvimza), pimicotinib (ABSK-021) | Approved for **TGCT, not CSN.** Pexidartinib FDA-approved August 2019 on ENLIVEN (ORR 38% vs 0% placebo at 25 weeks) ([OncLive](https://www.onclive.com/view/fda-approves-pexidartinib-for-tenosynovial-giant-cell-tumor)); vimseltinib FDA-approved 14 February 2025 on MOTION (n=123; ORR 40% vs 0% at week 25) ([Medscape](https://www.medscape.com/viewarticle/fda-approves-vimseltinib-tenosynovial-giant-cell-tumors-2025a10003zt); [MSKCC](https://www.mskcc.org/news/fda-approves-vimseltinib-for-tenosynovial-giant-cell-tumor-tgct)). **A plausible but entirely untested hypothesis** for CSN, given CSF1 CISH positivity in 8/13 CSN ([PMID 39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/)) — note, however, that CSN tumours were *"at best weakly positive for CSF1 by immunohistochemistry (0/3)"*, so the CSF1 dependency may be weaker than in TGCT. |

**Pharmacogenomics:** **no PharmGKB/CPIC guideline applies.** No genotype-guided dosing exists for this disease.

### 12.3 Advanced therapeutics

**Gene therapy, cell therapy, RNA-based therapy, immunotherapy: none exist, none are in development, and none are mechanistically indicated** for a localised, surgically curable, non-metastasising neoplasm.

### 12.4 Supportive care and rehabilitation

No disease-specific protocol. Generic: analgesia; hand therapy after acral excision; audiologic rehabilitation and facial-nerve physiotherapy after skull-base surgery; jaw physiotherapy after TMJ surgery. **No published rehabilitation outcome data for this entity.**

### 12.5 Experimental treatments and clinical trials

**A ClinicalTrials.gov API query for "calcified chondroid mesenchymal neoplasm" returned zero studies** (retrieved 2026-12-06). There is no interventional or observational trial for this disease. For context only, actively recruiting trials in the related TGCT space include **NCT04192344** (ABSK-021/pimicotinib, advanced solid tumours incl. TGCT), **NCT07499362** (J-MANEUVER, pimicotinib, Japan), **NCT07075471** (MOVE, real-world vimseltinib), **NCT07315841** (ICG fluorescence imaging in TGCT surgery), and **NCT02390752** (pexidartinib, paediatric/young adult) — **none enrol chondroid synoviocytic neoplasm.**

### 12.6 Treatment outcomes, algorithm, and personalisation

- **Response rate to the only established treatment (surgery):** ~76–95% durable local control depending on cohort definition and site (§11.2).
- **Adverse events:** those of the operation (nerve injury, wound complications, functional loss at the skull base). No drug toxicity profile applies. No FAERS signal exists for this indication.
- **Algorithm:** image → biopsy/excise → confirm histology → exclude PMT (FGF23) and chondrosarcoma → confirm fusion by RNA-seq/FISH → **complete marginal excision** → clinical ± imaging surveillance for local recurrence → re-excise if recurrent. **No adjuvant radiotherapy or chemotherapy is indicated**, given the absence of metastatic potential.
- **Combination therapy / personalised medicine:** not applicable today. The only realistic future personalisation is partner-matched kinase inhibition for an unresectable or morbidly located recurrence — a reasonable idea with **no supporting evidence in this disease**, which should be stated as such in any knowledge base entry.

---

## 13. Prevention

- **Primary prevention:** **none possible or indicated.** The disease arises from a sporadic somatic translocation with no known modifiable risk factor. No vaccination, no risk-factor modification, no chemoprevention.
- **Secondary prevention (early detection):** no screening programme exists or is justified (see §10.10). The practical analogue of secondary prevention is **accurate first-pass diagnosis** — ensuring a chondroid acral or TMJ mass is molecularly characterised before mutilating surgery for presumed chondrosarcoma. Law et al. make the parallel argument for the mimic TPC: *"Increased awareness… should allow confident distinction from morphologic mimics and avoidance of overtreatment"* ([PMID 39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/)).
- **Tertiary prevention (preventing complications):** **complete margin-negative excision at the first operation** is the single effective measure, since every documented recurrence followed incomplete excision ([PMID 38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/)). Post-operative imaging surveillance for local recurrence is reasonable; no interval has been validated.
- **Immunization:** not applicable.
- **Genetic screening / counselling:** **not indicated.** There is no germline risk, no familial transmission, no carrier state, and therefore no role for carrier screening, prenatal testing, PGD, or cascade testing. Patients and families can be reassured on this point.
- **Risk stratification:** no validated model.
- **Behavioural, public-health, and environmental interventions:** none applicable; no exposure has been implicated.
- **Prophylaxis:** none.

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart of chondroid synoviocytic neoplasm has been reported.** My searches of the veterinary literature and OMIA returned no entry for this entity.

- **Taxonomy:** *Homo sapiens* (**NCBITaxon:9606**) is the only species in which the disease is documented.
- **Breed (VBO):** not applicable — no breed predisposition in any species.
- **Orthologous genes (NCBI Gene, mouse):** orthologues exist for every driver gene (*Fn1*, *Fgfr1*, *Fgfr2*, *Fgfr3*, *Tek*, *Mertk*, *Ntrk1*, *Pdgfra*, *Usp8*, *Prg4*, *Csf1*). **I did not retrieve the mouse Gene IDs in this session and therefore do not quote them.** The genes are deeply conserved across vertebrates.
- **Related naturally occurring animal disease (not the same entity):** canine **synovial osteochondromatosis**, including a documented case of malignant transformation to chondrosarcoma in a dog ([Aeffner F et al., Vet Pathol 2012, journals.sagepub.com/doi/full/10.1177/0300985811432347](https://journals.sagepub.com/doi/full/10.1177/0300985811432347)), and canine **giant cell tumour of tendon sheath / villonodular tenosynovitis**. These are morphologic analogues of CSN's differential diagnoses, **not of CSN itself**, and no molecular characterisation establishing an *FN1* fusion in any animal lesion has been published.
- **Comparative pathology:** cannot be assessed — there is no animal case series to compare against.
- **Evolutionary conservation of mechanism:** the *pathways* (FGFR, PDGFR, TIE2, CSF1/CSF1R) are highly conserved across vertebrates, but the *disease* is a stochastic somatic rearrangement and would not be expected to recur as a species-typical condition.
- **Zoonotic potential / cross-species transmission:** **none.** Not applicable to a somatic neoplasm.
- **Veterinary relevance:** negligible.

---

## 15. Model Organisms

**There is no published animal, cellular, or organoid model of chondroid synoviocytic neoplasm.** This is the largest evidence gap in the field and should be recorded explicitly in any knowledge base entry.

- **Mammalian models:** none for CSN. The closest effort is a funded but apparently unpublished project — *"A Mouse Model of Fn1-Fgfr1 Fusion Gene Expression and Phosphaturic Mesenchymal Tumor Pathogenesis"*, PI Jen-Chieh Lee, Department of Pathology, National Taiwan University, funded by the National Science and Technology Council (MOST106-2320-B002-028-MY3), funding period 1 August 2017 – 31 July 2018 ([NTU Scholars project record](https://scholars.lib.ntu.edu.tw/entities/project/33be2b27-83b8-49e8-b26c-b7e352cd3cf1)). The repository page lists **no publications or outputs**, and I found no resulting publication. Note this targets the PMT fusion, not CSN.
- **Invertebrate models (Drosophila, C. elegans), zebrafish, yeast:** none.
- **Cell lines:** **no CSN/CCMN cell line exists** in ATCC or Cellosaurus so far as my searches found; consequently the entity is absent from DepMap and no CRISPR/RNAi screen has been performed.
- **Organoids / iPSC models:** none.
- **Genetic model types (knockout, knock-in, conditional, humanized):** none constructed for any CSN fusion. MGI/IMPC/KOMP/IMSR contain constitutive and conditional alleles for the component genes (*Fn1*, *Fgfr1*, *Fgfr2*, *Tek*, *Pdgfra*, *Csf1*, *Prg4*), but **none models the fusion or the tumour.**
- **Induced models:** none.
- **Phenotype recapitulation:** **cannot be assessed** — no model exists.
- **Model limitations / what would be needed:** a faithful model would require conditional expression of an *Fn1::Fgfr2* (or *Fn1::Tek*) chimera under its endogenous *Fn1* regulatory context, restricted to synoviocytes (e.g. a *Prg4*-driven Cre), in adult animals — since the human lesion is adult-onset, synoviocyte-restricted, and depends on the *FN1* promoter for its expression level. The CSF1 "landscape" component would additionally require an immunocompetent host, which rules out xenograft approaches.
- **Research applications currently possible:** only human tissue–based work — RNA-seq, FISH, methylation profiling, immunohistochemistry. Functional validation of the proposed mechanism (Steps 2–4 in §6.1) **has not been performed in any system for this disease** and is extrapolated from the PMT *FN1::FGFR1* literature ([PMID 25319834](https://pubmed.ncbi.nlm.nih.gov/25319834/); [PMID 27443518](https://pubmed.ncbi.nlm.nih.gov/27443518/)).
- **Model databases to monitor:** MGI, IMPC, IMSR, Cellosaurus, DepMap, Alliance of Genome Resources — currently empty for this entity.

---

## Appendix A — Consolidated ontology term suggestions

| Domain | Suggested terms |
|---|---|
| **Disease** | **NCIT:C229438** (Chondroid Synoviocytic Neoplasm) — primary anchor. MONDO: **none exists**; use `skos:broadMatch` **MONDO:0006424** (soft tissue neoplasm) pending a new MONDO request. Related: MONDO:0002522, MONDO:0002399, MONDO:0024686, MONDO:0006423, MONDO:0002360 |
| **Parent classes (NCIT)** | NCIT:C6491 (Intermediate Fibrohistiocytic Neoplasm); NCIT:C8964 (Synovial Neoplasm) |
| **Morphologic finding** | NCIT:C229439 (Chondroid Matrix Formation) |
| **Phenotype (HP)** | HP:0001386 (Joint swelling); HP:0002829 (Arthralgia); HP:0010754 (Abnormality of the temporomandibular joint); HP:0040312 (Temporomandibular arthritis); HP:0000365 (Hearing impairment); HP:0010628 (Facial palsy); HP:0003401 (Paresthesia); HP:0003418 (Back pain). **Explicitly negative:** HP:0002148 (Hypophosphatemia) |
| **Anatomy (UBERON)** | UBERON:0003700 (temporomandibular joint); UBERON:0011318 (capsule of TMJ); UBERON:0011319 (disc of TMJ); UBERON:0002217 (synovial joint); UBERON:0007616 (layer of synovial tissue); UBERON:0000304 (tendon sheath); UBERON:0011233 (synovial membrane of synovial tendon sheath) |
| **Cell types (CL)** | CL:0000214 (synovial cell — neoplastic compartment); CL:0002301 (type B synovial cell / fibroblast-like synoviocyte); CL:0002302 (type A synovial cell); CL:0000235 (macrophage — recruited); CL:0000092 (osteoclast — recruited); CL:0000138 (chondrocyte — phenotypic mimic only) |
| **Biological process (GO)** | GO:0008543 (FGFR signaling pathway); GO:0045743 (positive regulation of FGFR signaling); GO:0007169 (transmembrane receptor protein tyrosine kinase signaling); GO:0031214 (biomineral tissue development); GO:0070167 (regulation of biomineral tissue development) |
| **Chemical (ChEBI)** | CHEBI:32598 (calcium diphosphate — CPPD crystals) |
| **Intervention (NCIT)** | Surgical resection / local excision (NCIT:C15329 Surgery). *No pharmacologic intervention has an evidence-based annotation in this disease.* |
| **Genes (NCBI Gene ID)** | FN1 2335; FGFR1 2260; FGFR2 2263; FGFR3 2261; TEK 7010; MERTK 10461; NTRK1 4914; PDGFRA 5156; USP8 9101; PRG4 10216; CSF1 1435 |

## Appendix B — Primary evidence index

| PMID | First author, year | Journal | n | Role in this report |
|---|---|---|---|---|
| [33727696](https://pubmed.ncbi.nlm.nih.gov/33727696/) | Liu YJ, 2021 | Mod Pathol | 12 | **Originating series**; coined "CCMN"; fusion spectrum; breakpoints |
| [37102574](https://pubmed.ncbi.nlm.nih.gov/37102574/) | Kallen ME, 2023 | Am J Surg Pathol 47(6):725-737 | 33 | Largest morphologic series; demographics; radiology |
| [39016330](https://pubmed.ncbi.nlm.nih.gov/39016330/) | Benard C, 2024 | Am J Surg Pathol | 33 | **Multi-omics**: RNA-seq + transcriptome + methylome; FN1::TEK/TMJ cluster |
| [39181450](https://pubmed.ncbi.nlm.nih.gov/39181450/) | Kao EY, 2024 | Mod Pathol 100598 | 21 | **Defines "chondroid synoviocytic neoplasm"**; IHC; outcomes |
| [40139500](https://pubmed.ncbi.nlm.nih.gov/40139500/) | Nishino S, 2025 | Mod Pathol 38(7):100762 | 20 | Nosologic critique; minority-clone FISH; observation without surgery |
| [38616481](https://pubmed.ncbi.nlm.nih.gov/38616481/) | Chi AC, 2024 | Oral Surg Oral Med Oral Pathol Oral Radiol | 50 (review) | Pooled site/age/fusion/recurrence data |
| [41907644](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021877/) | Weng C, 2026 | Front Oncol | 88 (review) | Largest pooled dataset; histologic frequencies |
| [41412024](https://pubmed.ncbi.nlm.nih.gov/41412024/) | Gross JM, Fritchie KJ, 2026 | Semin Diagn Pathol 43(1):150978 | review | Current synthesis; "nearly 100 reported" |
| [42839882](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349) | Hornick JL, 2026 | Am J Surg Pathol | — | **WHO STB6**: entity admitted, "Intermediate", fibrohistiocytic/synovial |
| [41093145](https://pubmed.ncbi.nlm.nih.gov/41093145/) | Tang YL, 2026 | Mod Pathol 39(1):100913 | review | Synoviocytic lineage framing |
| [43106064](https://pubmed.ncbi.nlm.nih.gov/43106064/) | Harnisch K, 2026 | J Cutan Pathol | review | Acral differential; historical labels |
| [41771581](https://pubmed.ncbi.nlm.nih.gov/41771581/) | Nishio J, 2026 | Cancer Genomics Proteomics | review | FN1-rearranged tumour family |
| [38278609](https://pubmed.ncbi.nlm.nih.gov/38278609/) | Kao EY, Chen EY, 2024 | Surg Pathol Clin | review | CCMN morphologic spectrum |
| [31273315](https://pubmed.ncbi.nlm.nih.gov/31273315/) | Amary F, 2019 | Mod Pathol | — | FN1::ACVR2A vs FGFR1/2 mutual exclusivity; FISH vs RNA-seq sensitivity |
| [25319834](https://pubmed.ncbi.nlm.nih.gov/25319834/) | Lee JC, 2015 | J Pathol | 4 | **Core mechanism**: FN1 promoter + oligomerisation domains |
| [27443518](https://pubmed.ncbi.nlm.nih.gov/27443518/) | Lee JC, 2016 | Mod Pathol | 66+7 | FN1-FGF1 autocrine loop; FGFR1 IHC |
| [37391169](https://pubmed.ncbi.nlm.nih.gov/37391169/) | Liu X, 2023 | Mod Pathol | 76 | Breakpoint anatomy; reciprocal transcripts |
| [39945063](https://pubmed.ncbi.nlm.nih.gov/39945063/) | Shah A, 2025 | J Cutan Pathol | 1 | Ig1/D1 autoinhibition loss; fusion pleiotropy |
| [16407111](https://pubmed.ncbi.nlm.nih.gov/16407111/) | West RB, 2006 | PNAS | — | CSF1 landscape effect (TGCT) |
| [21087985](https://pubmed.ncbi.nlm.nih.gov/21087985/) | Hoch BL, 2011 | Int J Surg Pathol | 5 | Historical chondroid TGCT; matrix patterns |
| [37642440](https://pubmed.ncbi.nlm.nih.gov/37642440/) | Fisher Y, 2024 | Genes Chromosomes Cancer | 4 | PDGFRA::USP8; "united through activation of protein kinases" |
| [38670591](https://pubmed.ncbi.nlm.nih.gov/38670591/) | Panagopoulos I, 2024 | Cancer Genomics Proteomics | 1 | t(4;15)(q12;q21) karyotype |
| [36504176](https://pubmed.ncbi.nlm.nih.gov/36504176/) | Georgantzoglou N, 2023 | Genes Chromosomes Cancer | 1 | FN1::FGFR3 |
| [39636307](https://pubmed.ncbi.nlm.nih.gov/39636307/) | Law S, 2025 | Virchows Arch | 18 | TPC differential |
| [43085664](https://pubmed.ncbi.nlm.nih.gov/43085664/) | Makise N, 2026 | Mod Pathol | 10 | HMGA2 para-articular differential |
| [42565647](https://pubmed.ncbi.nlm.nih.gov/42565647/) | Kharmoum J, 2026 | Genes Chromosomes Cancer | 2 | FOS::PABPN1 chondroid differential |
| [41380847](https://pubmed.ncbi.nlm.nih.gov/41380847/) | Arciuolo D, 2026 | Mod Pathol | 7 | USP8-rearranged tumours; methylation |
| [39950323](https://pubmed.ncbi.nlm.nih.gov/39950323/) | Vernemmen AIP, 2025 | Genes Chromosomes Cancer | 1 | PDGFRA::USP8 in IMT; fusion pleiotropy |
| [39404883](https://pmc.ncbi.nlm.nih.gov/articles/PMC11805841/) | Bauerschmitz L, 2025 | Eur Arch Otorhinolaryngol | 1 | Skull-base case; hearing loss; FN1::FGFR2 |
| [40585604](https://pmc.ncbi.nlm.nih.gov/articles/PMC12206535/) | Too YX, 2025 | Cureus | 1 | Masticator space; imaging |
| [42422243](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344918/) | Weldon EJ, 2026 | Plast Reconstr Surg Glob Open | 1 | Hand case; FN1::FGFR1 |
| [38328983](https://pmc.ncbi.nlm.nih.gov/articles/PMC11001517/) | Machado I, 2024 | J Cutan Pathol | 1 | Subungual acral; discordant IHC |
| [42695023](https://pubmed.ncbi.nlm.nih.gov/42695023/) | Estin J, 2026 | J Surg Case Rep | 1 | Spinal epidural; abscess mimic |
| [40716920](https://pubmed.ncbi.nlm.nih.gov/40716920/) | Kallen ME, Gross JM, 2025 | Surg Pathol Clin | review | Intraarticular tumour context |
| [29514106](https://pubmed.ncbi.nlm.nih.gov/29514106/) | Sent-Doux KN, 2018 | Hum Pathol | 1 | Nonphosphaturic PMT; FGF23 CISH workup |
| [31066955](https://pubmed.ncbi.nlm.nih.gov/31066955/) | Saba KH, 2019 | Genes Chromosomes Cancer | 1 | FN1-FGFR1 in a malignant chondroblastoma-like tumour |

---

## Appendix C — Explicit evidence gaps for the knowledge base

Record these as "no data", not as "unknown but presumably X":

1. **No MONDO class** (curation requested; nearest broader MONDO:0006424).
2. **No ICD-O, ICD-10/11, MeSH, Orphanet, or OMIM identifier** retrieved.
3. **No incidence or prevalence estimate** of any kind.
4. **No germline genetics, no inheritance, no penetrance/expressivity, no carrier frequency** — not applicable by disease mechanism.
5. **No environmental, lifestyle, occupational, infectious, protective, or gene–environment factor** identified.
6. **No functional validation of the mechanism in any model system**; Steps 2–4 of the causal chain are extrapolated from phosphaturic mesenchymal tumour.
7. **No animal, cell-line, organoid, or iPSC model; no DepMap/CRISPR screen data.**
8. **No naturally occurring disease in another species.**
9. **No proteomic, metabolomic, lipidomic, single-cell, or spatial data.**
10. **No clinical trial** (ClinicalTrials.gov returns zero studies) and **no reported systemic drug treatment**.
11. **No quality-of-life instrument data** (EQ-5D/SF-36/PROMIS).
12. **No validated prognostic model or screening programme.**
13. **Unsettled sex ratio** (primary series ≈1:1 vs one pooled review 51 F : 35 M).
14. **Unsettled nosology** — whether CSN and CCMN are one entity, two, or a spectrum remains actively disputed despite WHO STB6 adopting a single name.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 65 |
| On topic | 45 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1177/0300985811432347` (3 mentions) - Synovial Osteochondromatosis With Malignant Transformation to Chondrosarcoma in a Dog
  - shared terms: none

Weighed against this report's own most characteristic terms: `tumour`, `fusion`, `disease`, `chondroid`, `csn`, `exist`, `fn1`, `gene`, `neoplasm`, `cell`, `tissue`, `ccmn`, `tmj`, `entity`, `pathol`, `tumor`, `serie`, `pdgfra`, `pooled`, `synoviocytic`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 2 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 22 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000092` (4 mentions) - the report calls it "osteoclast", "Osteoclast / osteoclast-like giant cell"; CL calls it **osteoclast**
- `CL:0000138` (2 mentions) - the report calls it "Chondrocyte (phenotypic mimic, not the tumour cell)"; CL calls it **chondrocyte**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:C229438` (3 mentions) - NCIT does not contain this term
- `NCIT:C229439` (2 mentions), reported as "Chondroid Matrix Formation" - NCIT does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002744` (obsolete Bilateral cleft lip and palate) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:32598` (4 mentions) - the report calls it "Calcium diphosphate (CPPD crystals)", "calcium diphosphate — CPPD crystals"; CHEBI calls it **calcium diphosphate**
- `GO:0008543` (3 mentions) - the report calls it "FGFR signalling"; GO calls it **fibroblast growth factor receptor signaling pathway**, and lists "FGFR signaling pathway" among its other names
- `GO:0045743` (3 mentions) - the report calls it "Positive regulation of FGFR signalling"; GO calls it **positive regulation of fibroblast growth factor receptor signaling pathway**, and lists "positive regulation of FGFR signaling pathway" among its other names
- `GO:0007169` (3 mentions) - the report calls it "Transmembrane RTK signalling"; GO calls it **cell surface receptor protein tyrosine kinase signaling pathway**, and lists "transmembrane receptor protein tyrosine kinase signalling pathway" among its other names
- `CL:0000235` (4 mentions) - the report calls it "macrophage", "Macrophage (recruited landscape)"; CL calls it **macrophage**
- `CL:0000214` (3 mentions) - the report calls it "Synovial cell (neoplastic compartment)"; CL calls it **synovial cell**
- `CL:0002301` (3 mentions) - the report calls it "Type B synovial cell / fibroblast-like synoviocyte"; CL calls it **type B synovial cell**, and lists "fibroblast-like synoviocyte" among its other names
- `CL:0002302` (2 mentions) - the report calls it "Type A synovial cell (macrophage-like)"; CL calls it **type A synovial cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CHEBI:32598` - called "Calcium diphosphate (CPPD crystals)", "calcium diphosphate — CPPD crystals"
- `CL:0000235` - called "macrophage", "Macrophage (recruited landscape)"
- `CL:0000092` - called "osteoclast", "Osteoclast / osteoclast-like giant cell"