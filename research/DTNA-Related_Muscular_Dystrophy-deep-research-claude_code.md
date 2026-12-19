---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-19T03:05:01.202128'
end_time: '2026-12-19T03:10:59.286368'
duration_seconds: 358.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DTNA-Related Muscular Dystrophy
  mondo_id: MONDO:0975830
  category: Mendelian
  causal_genes: DTNA
  omim_id: OMIM:620971
  synonyms: MMCKR2; DTNA-related myopathy; Alpha-dystrobrevin-related muscular dystrophy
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
  num_turns: 16
  total_cost_usd: 0.8163196800000001
  session_id: 2651d9a7-92ab-4ed7-99c3-ef5bf7b8fdb6
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 124
  retrieval_calls: 122
  assistant_text_blocks: 3
citation_count: 11
reference_validation:
  total_references: 15
  verified: 14
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 2
  off_topic: 1
  off_topic_references:
  - PMID:15172004
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 41
  labels_variant: 1
  not_configured: 6
  not_configured_terms:
  - EXT_ID:15172004
  - EXT_ID:17933218
  - OMIM:620971
  - OMIM:620138
  - OMIM:601239
  - DOID:0061184
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DTNA-Related Muscular Dystrophy
- **MONDO ID:** MONDO:0975830 (if available)
- **Causal gene(s):** DTNA
- **OMIM:** OMIM:620971
- **Synonyms:** MMCKR2; DTNA-related myopathy; Alpha-dystrobrevin-related muscular dystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DTNA-Related Muscular Dystrophy** covering all of the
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

I'm still gathering sources. The main DTNA paper and OMIM pages couldn't be opened directly, so I'm using web search to get their details.

**Follow-up for PMID 36799992:** The abstract (fetched earlier) has no C2C12, Drosophila, or proliferation experiments, and its only mouse mention is in the MeSH terms. Categories (e) and (g) are answered below as far as the abstract goes.

**(a) Phenotype range, weakness, age of onset**
- "Myalgia and exercise intolerance, with variable ages of onset, were reported in 10 of 12 affected individuals."
- "Proximal lower limb weakness with onset in the first decade of life was noted in three individuals."
- "severity ranging from hyperCKemia, myalgias, and exercise intolerance to childhood-onset proximal muscle weakness" (about 180 characters, so I have not quoted it in full; the words that follow "severity ranging from" are the phenotype range)

**(b) CK elevation count**
- "Persistent elevations of serum creatine kinase (CK) levels were detected in 11 of 12 affected individuals"

**(c) Muscle biopsy findings**
- "Muscle biopsies in eight affected individuals showed mixed myopathic and dystrophic findings"
- "showed reduced α-dystrobrevin immunoreactivity" (immunofluorescence, five individuals)

**(d) Variants (HGVS names)**
- Family A: "c.1585G > A; p.Glu529Lys"
- Recurrent deletion: "c.1567_1587del; p.Gln523_Glu529del"

**(e) Functional and animal experiments**
- The abstract does not describe C2C12, Drosophila, or proliferation assays.
- "The DTNA deletion disrupted an interaction between α-dystrobrevin and syntrophin."

**(f) Autism / neurodevelopmental**
- "Autism spectrum disorder or learning disabilities were reported in four individuals with the c.1567_1587 deletion."

**(g) Penetrance / family studies**
- "Specific variants in the coiled-coil domain of DTNA cause skeletal muscle disease with variable penetrance."
- The abstract reports 12 individuals from four unrelated families, with families A to D.

**Further quotes, PMID 38507070 (Malik et al., 2024)**
- "a significant increase in the membrane-bound ATP synthase complex levels"
- "These whorls were prevalent in αdbn-deficient mice but were absent in wild-type muscles."

**Further quotes, PMID 10559919 (Grady et al., 1999)**
- "Structural components of the DGC are retained in the absence of alpha-dystrobrevin"
- "a DGC-associated signalling protein, nitric oxide synthase, is displaced from the membrane"

**New PMID 15172004 (Kenton et al., 2004)**
- **Title:** "Isolated left ventricular noncompaction is rarely caused by mutations in G4.5, alpha-dystrobrevin and FK Binding Protein-12."
- **Journal:** Mol Genet Metab 2004 Jun;82(2):162-166. DOI 10.1016/j.ymgme.2004.02.009
- **Authors:** Kenton AB, Sanchez X, Coveler KJ, Makar KA, Jimenez S, Ichida F, Murphy RT, Elliott PM, McKenna W, Bowles NE, Towbin JA, Bowles KR.
- **Summary:** The study screened 48 isolated LVNC patients for mutations in G4.5, alpha-dystrobrevin and FKBP12. Mutations were found in only one patient, a G4.5 splice-site change, out of the 47 patients screened for mutations (the abstract's own wording is in the quote below).
- **Verbatim quotes:** "No mutations were identified in 47 of the 48 patients studied"; "a splice site acceptor site mutation of intron 10 of G4.5 was identified in one patient"

**New PMID 17933218 (Wang et al., 2007)**
- **Title:** "Complete deletion of all alpha-dystrobrevin isoforms does not reveal new neuromuscular junction phenotype."
- **Journal:** Gene Expr 2007;14(1):47-57. DOI 10.3727/000000007783991745. PMC6042018.
- **Authors:** Wang D, Kelly BB, Albrecht DE, Adams ME, Froehner SC, Feng G.
- **Summary:** The authors made mice with a large deletion removing all α-dystrobrevin isoforms. These mice did not show a more severe neuromuscular junction phenotype than mice with only exon 3 deleted.
- **Verbatim quote:** "these mice did not exhibit a more severe NMJ phenotype than that observed in the exon 3-deleted mice"

**URLs read (new in this follow-up):**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15172004%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17933218%20AND%20SRC:MED&resultType=core&format=json

**Scope note:** This report covers MONDO:0975830 (myopathy with myalgia, increased serum creatine kinase, and with or without episodic rhabdomyolysis 2), OMIM:620971 (MMCKR2), caused by heterozygous variants in **DTNA**, the gene for α-dystrobrevin (HGNC:3057 (DTNA)). It is not MMCKR1, which OMIM:620138 lists under a different gene (MLIP, recessive), nor DTNA-related left ventricular noncompaction (LVNC).

**Evidence limits:** The only published human cohort is one paper, Nascimento et al. 2023 (PMID 36799992), which reports 12 people from 4 families. I could read its abstract through Europe PMC, but not its full text, OMIM, ClinVar, Orphanet, MGI or KEGG; the fetch proxy refused those sites or they required sign-in. Where a section depends on those sources, I say so. Quotes are verbatim abstract text, cut to short spans.

---

## 1. Disease Information

**Overview.** MMCKR2 is a mild, autosomal dominant skeletal muscle disease. It is caused by heterozygous in-frame variants in the coiled-coil domain of α-dystrobrevin, which is part of the dystrophin-associated glycoprotein complex (DGC). Severity ranges from isolated hyperCKemia, myalgia and exercise intolerance up to childhood-onset proximal weakness.
- Nascimento et al. 2023 (PMID 36799992; Acta Neuropathol 145:479–496; doi:10.1007/s00401-023-02551-7) state: *"Specific variants in the coiled-coil domain of DTNA cause skeletal muscle disease with variable penetrance."*
- The same abstract notes that, before this paper, *"variants in DTNA have not previously been associated with human skeletal muscle disease"* (PubMed snippet).

**Identifiers**
- MONDO:0975830 (myopathy with myalgia, increased serum creatine kinase, and with or without episodic rhabdomyolysis 2). The label was confirmed in EBI OLS4.
- OMIM:620971 (phenotype); OMIM:601239 (DTNA gene entry).
- Disease Ontology: DOID:0061184, from search results only.
- KEGG lists a disease entry H02791 for the "myopathy with myalgia, increased serum CK…" group; I could not open it.
- Parent term: MONDO:0020121 (muscular dystrophy).
- I found no Orphanet, ICD-10/11 or MeSH code specific to MMCKR2. The disease would fall under generic muscular dystrophy or myopathy codes.

**Synonyms.** MMCKR2; DTNA-related myopathy; DTNA-related muscular dystrophy; α-dystrobrevin-related muscular dystrophy.

**Data source type.** The knowledge comes from aggregated case-series data (one multi-family study) and curated resources (OMIM, PanelApp), not from EHR cohorts.

## 2. Etiology

- **Cause:** heterozygous germline DTNA variants. OMIM describes MMCKR2 as caused by *"heterozygous mutation in DTNA on chromosome 18q12"* (search snippet of OMIM 601239).
- **Genetic risk factors:** two variants are reported. Both are in the coiled-coil region (Section 4).
- **Environmental risk factors:** none described. Exercise brings on the symptoms, since myalgia and exercise intolerance are the main complaints, and PanelApp notes one episode of rhabdomyolysis. Calling exercise a trigger is an inference from the phenotype, not a studied risk factor.
- **Protective factors:** none reported.
- **Gene–environment interactions:** none reported.
- **Possible modifiers:** penetrance and expressivity vary within families (PMID 36799992). No modifier genes have been identified.

## 3. Phenotypes

All frequencies come from Nascimento et al. 2023 (PMID 36799992), n = 12.

| Phenotype | HPO term | Frequency | Onset / course | Source quote |
|---|---|---|---|---|
| Elevated CK | HP:0003236 (Elevated circulating creatine kinase activity) | 11/12 (92%) | Persistent | *"Persistent elevations of serum creatine kinase (CK) levels were detected in 11 of 12 affected individuals"* |
| Myalgia | HP:0003326 (Myalgia); HP:0003738 (Exercise-induced myalgia) | 10/12 (83%), counted together with exercise intolerance | Variable age of onset | *"Myalgia and exercise intolerance, with variable ages of onset, were reported in 10 of 12 affected individuals."* |
| Exercise intolerance | HP:0003546 (Exercise intolerance) | Counted with myalgia (10/12) | Variable | As above |
| Proximal lower-limb weakness | HP:0008994 (Proximal lower limb muscle weakness); HP:0003701 (Proximal muscle weakness) | 3/12 (25%) | First decade, i.e. HP:0011463 (Childhood onset) | *"Proximal lower limb weakness with onset in the first decade of life was noted in three individuals."* |
| Autism spectrum disorder or learning disability | HP:0000717 (Autism); HP:0001328 (Specific learning disability) | 4/12, all carrying the c.1567_1587del deletion | Developmental | *"Autism spectrum disorder or learning disabilities were reported in four individuals with the c.1567_1587 deletion."* A causal link to DTNA is not established. |
| Rhabdomyolysis | HP:0003201 (Rhabdomyolysis) | 1 report (PanelApp summary) | Episodic | Genomics England PanelApp summary, from search results |
| Myopathic or dystrophic biopsy | HP:0003560 (Muscular dystrophy); HP:0011805 (Abnormal skeletal muscle morphology) | 8 biopsied people (the abstract does not say whether all 8 showed these changes) | — | *"Muscle biopsies in eight affected individuals showed mixed myopathic and dystrophic findings"* |

- Inheritance-related HPO terms: HP:0000006 (Autosomal dominant inheritance), HP:0003828 (Variable expressivity), HP:0003829 (Typified by incomplete penetrance), HP:0034857 (Typified by highly variable age of onset).
- Search results summarising the Disease Ontology definition also mention cramps, HP:0003394 (Muscle spasm), and onset from the first to the fourth decade.
- Cardiac involvement has not been reported in the MMCKR2 abstract. Separately, DTNA has been linked to LVNC (HP:0030682 (Left ventricular noncompaction); MONDO:0011403 (left ventricular noncompaction 1)), see Section 4.
- **Quality of life:** no EQ-5D, SF-36 or other quality-of-life data exist. The main limits on daily life appear to be exertional myalgia and exercise intolerance.

## 4. Genetic/Molecular Information

- **Gene:** DTNA (HGNC:3057 (DTNA)), on chromosome 18q12 (OMIM:601239).

**Reported variants (PMID 36799992)**
- **Family A:** *"c.1585G > A; p.Glu529Lys"*. This is a missense change. OMIM allele .0003, per search snippet.
- **Families B, C and D:** recurrent *"c.1567_1587del; p.Gln523_Glu529del"*. This is a 21-bp in-frame deletion in exon 18 that removes 7 conserved residues in the second helix of the coiled-coil. OMIM allele .0004.
  - ClinVar VCV003363147 appears to describe a 21-bp exon-18 in-frame deletion, based on a search snippet. I could not open the record, so its classification is unverified.
  - The same search summary also mentioned p.Lys552_Arg558del. That variant is not in the paper's abstract and remains unverified.

**Other data**
- Transcript IDs, gnomAD frequencies and ACMG classifications could not be retrieved.
- All variants are germline. De novo status could not be checked from the abstract.
- **Functional consequence:** *"The DTNA deletion disrupted an interaction between α-dystrobrevin and syntrophin"*, and biopsies *"showed reduced α-dystrobrevin immunoreactivity"* (PMID 36799992). Whether the effect is dominant-negative or haploinsufficient is not settled. The in-frame, domain-restricted variants and dominant inheritance suggest dominant-negative or altered function rather than simple loss of function, but this is an inference.
- **Other DTNA phenotypes:** Ichida et al. 2001 (PMID 11238270) reported *"a C-->T mutation was identified at nucleotide 362 of alpha-dystrobrevin"* in one family with LVNC. Kenton et al. 2004 (PMID 15172004) found *"No mutations were identified in 47 of the 48 patients studied"*; their cohort of 48 isolated-LVNC patients yielded no DTNA variants. A ClinGen-style curation shown on GeneBe judged the evidence for DTNA in autosomal dominant dilated cardiomyopathy insufficient.
- **Modifiers, epigenetics, chromosomal abnormalities:** none reported.

## 5. Environmental Information

No toxic, infectious or lifestyle causes are known. Exertion brings on symptoms (Section 2).

## 6. Mechanism / Pathophysiology

**Causal chain** (steps marked *inferred* have not been shown directly in patients)
1. A heterozygous in-frame variant in the α-dystrobrevin coiled-coil (p.Glu529Lys or p.Gln523_Glu529del) **leads to** a structurally altered protein (PMID 36799992).
2. The altered coiled-coil **results in** loss of α-dystrobrevin–syntrophin binding. This was shown for the deletion (PMID 36799992).
3. Mutant protein **leads to** reduced α-dystrobrevin at the sarcolemma. This was seen by immunofluorescence in patient muscle (PMID 36799992). Whether it is caused by instability or by mislocalisation is *inferred*.
4. Loss of dystrobrevin–syntrophin scaffolding **is expected to cause** displacement of syntrophin-anchored signalling partners. These include nNOS (neuronal nitric oxide synthase), which produces CHEBI:16480 (nitric oxide), and aquaporin-4. This step is *inferred* from mouse data: in Dtna-null mice, *"a DGC-associated signalling protein, nitric oxide synthase, is displaced from the membrane"* while *"Structural components of the DGC are retained"* (PMID 10559919).
5. **Branch A:** impaired NO signalling **leads to** poorer exercise-related regulation of muscle and blood flow, giving myalgia and exercise intolerance. This is *inferred*.
   **Branch B:** a weaker DGC signalling scaffold and organelle stress **lead to** fiber damage. In Dtna-deficient mice, ATP synthase levels change and SR whorls form; these were *"prevalent in αdbn-deficient mice but were absent in wild-type muscles"* (PMID 38507070, mouse).
6. Fiber damage **results in** CK leakage (hyperCKemia), degeneration and regeneration, and mixed myopathic and dystrophic histology (PMID 36799992). In a minority of patients this progresses to proximal weakness.

**Ontology terms for the mechanism**
- GO cellular components: GO:0016010 (dystrophin-associated glycoprotein complex), GO:0042383 (sarcolemma), GO:0043034 (costamere), GO:0031594 (neuromuscular junction), GO:0045211 (postsynaptic membrane).
- GO processes: GO:0046716 (muscle cell cellular homeostasis), GO:0043403 (skeletal muscle tissue regeneration).
- Cell types: CL:0008002 (skeletal muscle fiber) is primary; CL:0000594 (skeletal muscle satellite cell) is involved in regeneration. A search snippet mentioned that the mutant decreased proliferation in C2C12 myoblast experiments, CL:0000056 (myoblast); this is not in the abstract.

**Not available:** No patient transcriptomic, proteomic, metabolomic or single-cell data were found. Separately, PMID 39575567 (mouse) reports that miR-206 rises in Dtna-deficient muscle and targets Dtna transcripts.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0001134 (skeletal muscle tissue) and UBERON:0014892 (skeletal muscle organ, vertebrate). Weakness is proximal and in the lower limbs, e.g. UBERON:0000376 (hindlimb stylopod). Involvement is presumed bilateral and symmetric, but that is not stated in the abstract.
- **Possible secondary:**
  - UBERON:0000955 (brain), given the neurodevelopmental reports. α-dystrobrevin is also present in CL:0000127 (astrocyte) DGC complexes.
  - UBERON:0000948 (heart). Cardiomyopathy appears in the knockout mouse (PMID 10559919), but no cardiac disease has been reported in MMCKR2 patients.
- **Subcellular:** sarcolemma and DGC (see GO terms above).
- MRI findings could not be retrieved.

## 8. Temporal Development

- **Onset:** varies, from the first decade to adulthood, and is insidious and exertional.
- **Course:** described as mild and chronic. Weakness starts in childhood in about a quarter of patients.
- There are no natural-history data and no defined disease stages or remission patterns.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, with variable penetrance and expressivity (PMID 36799992). The recurrent deletion was found in three unrelated families.
- I found no data on founder effects, the origin of the families, prevalence, sex ratio or anticipation.
- **Prevalence:** unknown, ultra-rare. 12 patients have been published.

## 10. Diagnostics

**Recommended work-up**
- Serum CK, NCIT:C64489 (Creatine Kinase Measurement). Elevated in 92% of patients.
- Muscle biopsy, NCIT:C51895 (Muscle Biopsy). Shows mixed myopathic and dystrophic changes, and reduced α-dystrobrevin immunostaining is a useful clue.
- Muscle MRI, NCIT:C16809 (Magnetic Resonance Imaging). The pattern is not available.
- Cardiac screening by NCIT:C16525 (Echocardiography Test) and NCIT:C38053 (Electrocardiography). This is a reasonable precaution because DTNA has been linked to LVNC, but it is not evidence-based for MMCKR2.

**Genetic testing**
- Use NCIT:C101295 (Whole Exome Sequencing) or a neuromuscular gene panel. DTNA is on the Genomics England PanelApp congenital muscular dystrophy panel; its rating is unverified.
- Family segregation studies are advised because penetrance is variable.
- CMA, karyotype, mtDNA and repeat-expansion testing are not relevant.

**Differential diagnosis.** Other causes of hyperCKemia and exertional myalgia: dystrophinopathies (Becker), dysferlinopathy, sarcoglycanopathies, metabolic myopathies, RYR1-related exertional rhabdomyolysis, and MMCKR1 (MLIP).

**Screening.** There are no screening programs. Cascade testing of relatives is appropriate.

## 11. Outcome/Prognosis

The disease is described as "mild" (PMID 36799992). No mortality, survival or quality-of-life data exist. Possible complications are exertional rhabdomyolysis and myoglobinuria (HP:0002913 (Myoglobinuria)); whether cardiomyopathy occurs is unknown.

## 12. Treatment

There is no disease-specific therapy and I found no clinical trials. Care is supportive and based on general practice for muscular dystrophy, not on MMCKR2-specific evidence:
- NCIT:C15747 (Supportive Care)
- NCIT:C15302 (Physical Therapy), with graded, submaximal exercise and avoidance of overexertion
- NCIT:C15240 (Genetic Counseling)
- Surveillance for rhabdomyolysis

**Preclinical idea:** membrane-targeted (palmitoylated) α-dystrobrevin prevented dystrophy in Dtna-null mice (PMID 18057022). This is a mouse proof of concept only. Pharmacogenomic data: none.

## 13. Prevention

- Primary prevention: not applicable.
- Secondary prevention: early CK testing and cascade genetic testing of relatives.
- Tertiary prevention: avoid exertional triggers and monitor for rhabdomyolysis; consider baseline cardiac evaluation.
- Reproductive options: counsel on the 50% recurrence risk, and offer prenatal or preimplantation testing for known familial variants.

## 14. Other Species / Natural Disease

- I found no naturally occurring DTNA disease in animals in OMIA-type sources; OMIA itself was not checked.
- Orthologs exist in NCBITaxon:10090 (Mus musculus; gene *Dtna*) and NCBITaxon:7955 (Danio rerio). Dystrobrevin and dystrophin-family genes in zebrafish are described in PMID 18042440 (title only).
- Dtna also appears in poultry muscle-transcript studies (PMID 42617261).

## 15. Model Organisms

- **Dtna knockout mouse** (Grady et al. 1999, PMID 10559919): mice *"exhibit skeletal and cardiac myopathies"*, keep the structural DGC but lose membrane nNOS. Later reports describe it as a mild dystrophy. It reproduces the mild dystrophy, myopathic histology and signalling defect. Its limitation is that it is a null (recessive) model, not a heterozygous coiled-coil variant, so it does not model the dominant mechanism.
- **Mouse deleting all isoforms** (PMID 17933218): *"these mice did not exhibit a more severe NMJ phenotype than that observed in the exon 3-deleted mice"*.
- **Organelle phenotypes in Dtna-deficient mice** (PMID 38507070): mitochondrial and SR abnormalities.
- **Rescue with membrane-directed α-dystrobrevin** (PMID 18057022).
- **Cell models:** C2C12 myoblasts expressing the patient variant (from a search snippet of PMID 36799992).
- There is no knock-in mouse carrying the patient variants. That is a key gap.
- Resources: MGI, IMPC (not retrieved).

---

### Sources
- Nascimento A et al. Acta Neuropathol 2023;145:479–496. PMID 36799992. https://link.springer.com/article/10.1007/s00401-023-02551-7
- Grady RM et al. Nat Cell Biol 1999;1:215–220. PMID 10559919. https://dx.doi.org/10.1038/12034
- Malik SO et al. Hum Mol Genet 2024;33:1107–1119. PMID 38507070.
- Adams ME et al. J Cell Sci 2008;121:48–54. PMID 18057022.
- Wang D et al. Gene Expr 2007;14:47–57. PMID 17933218.
- Barden J et al. J Cell Sci 2024. PMID 39575567.
- Ichida F et al. Circulation 2001;103:1256–63. PMID 11238270.
- Kenton AB et al. Mol Genet Metab 2004;82:162–6. PMID 15172004.
- OMIM DTNA entry (snippets only): https://omim.org/entry/601239 and https://mirror.omim.org/allelicVariants/601239
- PanelApp DTNA: https://panelapp.genomicsengland.co.uk/panels/207/gene/DTNA/
- MalaCards MMCKR2: https://www.malacards.org/card/myopathy_with_myalgia_increased_serum_creatine_kinase_and_with_or_without_episodic_rhabdomyolysis_2
- ClinVar VCV003363147: https://www.ncbi.nlm.nih.gov/clinvar/variation/3363147/
- GeneBe DTNA: https://genebe.net/gene/hg38/DTNA
- EBI OLS4, used for the MONDO, HP, GO, CL, UBERON, NCIT, CHEBI, NCBITaxon and HGNC IDs: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| References weighed for topical relevance | 14 |
| On topic | 2 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:15172004` (3 mentions) - Isolated left ventricular noncompaction is rarely caused by mutations in G4.5, alpha-dystrobrevin and FK Binding Protein-12.
  - shared terms: patient

Weighed against this report's own most characteristic terms: `dtna`, `dystrobrevin`, `patient`, `variant`, `rhabdomyolysis`, `disease`, `muscle`, `gene`, `mmckr2`, `found`, `abstract`, `myalgia`, `exercise`, `phenotype`, `skeletal`, `weakness`, `coiled-coil`, `penetrance`, `snippet`, `cause`.

14 of 15 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 42 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:10090` (1 mention) - the report calls it "Mus musculus; gene *Dtna"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `OMIM:620971` - called "MMCKR2", "phenotype"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:15172004` (2 mentions)
- `EXT_ID:17933218` (2 mentions)
- `OMIM:620971` (2 mentions), reported as "MMCKR2", "phenotype"
- `OMIM:620138` (1 mention)
- `OMIM:601239` (2 mentions), reported as "DTNA gene entry"
- `DOID:0061184` (1 mention)

50 of 57 terms resolved to a current term; the rest could not be looked up either way.