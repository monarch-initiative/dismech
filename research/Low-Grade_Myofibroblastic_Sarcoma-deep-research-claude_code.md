---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T11:53:14.095222'
end_time: '2026-12-05T12:08:56.194852'
duration_seconds: 942.1
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Low-Grade Myofibroblastic Sarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: LGMS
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
  web_search_requests: 28
  num_turns: 78
  total_cost_usd: 5.747327499999999
  session_id: 404661a6-0e1d-4918-bf3f-9a0219d516ca
  stop_reason: end_turn
  tool_calls: 77
  retrieval_calls: 77
  assistant_text_blocks: 3
citation_count: 36
reference_validation:
  total_references: 64
  verified: 64
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 35
  quotes_valid: 21
  quotes_unsupported: 14
  unsupported_quote_references:
  - PMID:35312984
  - PMID:40348771
  - PMID:9777985
  - PMID:31046697
  - PMID:41814291
  - PMID:37540486
  - PMID:36959809
  - PMID:24132324
  - PMID:40374967
  - PMID:42520693
  - PMID:41966275
  quotes_not_checkable: 2
  relevance_assessed: 64
  on_topic: 35
  off_topic: 2
  off_topic_references:
  - PMID:35312984
  - PMC:PMC9018918
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 18
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - ORPHA
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Low-Grade Myofibroblastic Sarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** LGMS
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Low-Grade Myofibroblastic Sarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the search tools and gathering sources.

I'll research this now, starting with parallel searches across key resources.

**Interpretation note (stated up front, as required):** The template supplied no MONDO ID and recorded no causal gene. Both blanks are correct and were confirmed in this session, not merely assumed: MONDO currently has **no class of its own** for low-grade myofibroblastic sarcoma ([monarch-initiative/dismech issue #19540](https://github.com/monarch-initiative/dismech/issues/19540), which states "MONDO has no class of its own for this tumour, so the title carries no MONDO ID" and records `MONDO:0006209` (fibroblastic neoplasm) as the nearest broader class / `skos:broadMatch`), and **LGMS has no causal gene** — it is a sporadic, somatically arising mesenchymal neoplasm, not a Mendelian disorder. Everything below is written on that basis. Where a "gene" section is unavoidable, the closest molecular correlate is *USP6* overexpression without rearrangement, reported for the first time in 2026 (PMID 41966275); this is an expression-level driver candidate, **not** a germline or causal gene.

---

# Low-Grade Myofibroblastic Sarcoma (LGMS) — Comprehensive Disease Characteristics Report

**Compiled:** 5 December 2026 | **Evidence base:** 144 PubMed-indexed records for the exact phrase "low-grade myofibroblastic sarcoma" (NCBI E-utilities esearch, retrieved this session), of which the great majority are single case reports; no prospective trial, no randomised controlled trial, and no registry-grade natural history study exists for this entity.

---

## 1. Disease Information

### 1.1 Overview

Low-grade myofibroblastic sarcoma (LGMS) is a rare malignant mesenchymal neoplasm showing myofibroblastic differentiation. It was separated as a distinct diagnostic entity by **Mentzel, Dry, Katenkamp and Fletcher in 1998** in a series of 18 cases (*Am J Surg Pathol* 1998;22(10):1228–38, **PMID 9777985**), who concluded it represents "a distinct entity in the spectrum of low-grade myofibroblastic neoplasms." A closely related series by **Montgomery, Goldblum and Fisher** under the synonym *myofibrosarcoma* followed (*Am J Surg Pathol* 2001;25(2):219–28, **PMID 11176071**, DOI 10.1097/00000478-200102000-00010).

The defining clinical behaviour is a **high propensity for local recurrence with a low probability of distant metastasis**. The 2023 international clinicopathologic series states it directly: "Low-grade myofibroblastic sarcoma (LGMS) represents an atypical tumor composed of myofibroblasts with a variety of histological patterns and with a high tendency to local recurrence and a low probability of distant metastases" (Giraldo-Roldan et al., *Head Neck Pathol* 2023;17(3):832–850, **PMID 37540486**, DOI 10.1007/s12105-023-01577-3).

The most recent molecular characterisation describes it as "a rare, indolent mesenchymal neoplasm exhibiting myofibroblastic differentiation, with a propensity for local recurrence" (Yeung MCF, Cheung HMH, Liu APY, Shek TWH. *Mod Pathol* 2026 Jun;39(6):100998, **PMID 41966275**, DOI 10.1016/j.modpat.2026.100998).

A 2025 case report frames the disease burden: LGMS is "a rare malignant neoplasm of the soft tissues, originating from stromal cells and **accounting for approximately 1% of all malignant soft tissue tumors**" (Lang J, Xiong Z. *Front Immunol* 2025, **PMID 41394850**, DOI 10.3389/fimmu.2025.1606825).

### 1.2 Key identifiers

| Resource | Identifier | Status / source |
|---|---|---|
| **MONDO** | **None exists** | Confirmed: [dismech #19540](https://github.com/monarch-initiative/dismech/issues/19540); broad match `MONDO:0006209` (fibroblastic neoplasm); a new MONDO term has been requested |
| **NCIT** | **NCIT:C49024** "Low Grade Myofibroblastic Sarcoma" | Retrieved from EBI OLS4 NCIT record |
| **ICD-O-3** | **8825/3** | NCIT:C49024 annotation (ICD-O-3 code property); behaviour code /3 = malignant |
| **UMLS CUI** | **C1708751** | NCIT:C49024 annotation; Semantic Type "Neoplastic Process" |
| **OMIM** | **Not applicable** — no Mendelian entry; not a germline disorder | — |
| **Orphanet** | **No dedicated ORPHA entry found** for LGMS in searches this session. Related entries retrieved: Soft tissue sarcoma ORPHA:3394 (prevalence 1–5/10,000); Myxofibrosarcoma ORPHA:79105 (prevalence unknown); Fibrosarcoma ORPHA:2030 (prevalence unknown); Inflammatory myofibroblastic tumor ORPHA:178342 | orpha.net |
| **ICD-11** | **Not resolved in this session.** The ICD-11 browser search API could not be queried successfully. Related fibroblastic sarcomas map to the generic `2B5F.2` ("Sarcoma, not elsewhere classified of other specified sites") plus a histology X-code; no LGMS-specific X-code was retrieved. **Flagged as a gap.** | — |
| **MeSH** | **No dedicated MeSH descriptor retrieved.** Indexed under broader sarcoma/soft tissue neoplasm headings. **Flagged as a gap.** | — |

**Related NCIT child/site-specific terms (all retrieved from OLS4 in this session):**
- `NCIT:C188973` — Childhood Low Grade Myofibroblastic Sarcoma
- `NCIT:C173478` — Oral Cavity Low Grade Myofibroblastic Sarcoma
- `NCIT:C202621` — Tongue Low Grade Myofibroblastic Sarcoma
- `NCIT:C202622` — Gingival Low Grade Myofibroblastic Sarcoma

### 1.3 Synonyms and alternative names

From the NCIT:C49024 synonym list (retrieved via OLS4): **Low Grade Myofibroblastic Sarcoma; Low-Grade Myofibroblastic Sarcoma; Myofibroblastic Sarcoma; Myofibrosarcoma**. **LGMS** is the standard abbreviation. The WHO 5th edition merged "intermediate-type myofibrosarcoma" into this entity.

### 1.4 Classification position

LGMS is placed in the **"Fibroblastic and myofibroblastic tumours"** family. In the **WHO Classification of Soft Tissue and Bone Tumours, 5th edition (2020)** it sits in the **intermediate (rarely metastasizing)** behavioural tier, despite carrying the ICD-O behaviour code /3. The WHO-derived diagnostic criteria are: *diffuse infiltrative growth pattern often affecting skeletal muscle; cellular bundles of spindle cells with pale eosinophilic cytoplasm; at least moderate focal nuclear atypia; variable positivity for desmin and/or SMA.*

Critically for molecular curation, the WHO 5th-edition head-and-neck update states that among fibroblastic and myofibroblastic tumours, **LGMS alone "has no identified recurrent molecular alterations"** (Jo VY, Demicco EG. *Head Neck Pathol* 2022;16(1):87–100, **PMID 35312984**, DOI 10.1007/s12105-022-01425-w).

The **WHO Classification of Tumors of Soft Tissue and Bone, 6th edition (2026)** (Hornick JL, Bovée JVMG, et al., *Am J Surg Pathol*, **PMID 42839882**, DOI 10.1097/PAS.0000000000002624) added 19 new entities, of which two are fibroblastic/myofibroblastic (*PRRX1*-rearranged fibroblastic tumour; nodular necrotizing fibroblastic tumour), and moved undifferentiated pleomorphic sarcoma into the fibroblastic/myofibroblastic section. **This paper does not discuss LGMS specifically**, and no change to its definition, grading or categorisation was retrieved — LGMS appears to carry over unchanged.

### 1.5 Information provenance

All data below derive from **aggregated disease-level resources and published literature** — predominantly retrospective single-institution case series, systematic reviews of published case reports, and two SEER-based population analyses. **No EHR-derived individual-patient cohort, no disease registry, and no natural history study specific to LGMS was identified.** This is the single largest evidence limitation across every section of this report.

---

## 2. Etiology

### 2.1 Disease causal factors

**LGMS is a sporadic somatic neoplasm of unknown cause.** No causal gene, no germline predisposition, no infectious agent, and no established environmental cause has been demonstrated. The WHO 5th edition position — that LGMS "has no identified recurrent molecular alterations" (PMID 35312984) — remains the authoritative statement of causal ignorance.

The 2026 multiomics study (PMID 41966275) is the first to propose a candidate molecular driver: **prominent *USP6* overexpression at the transcript level, in a genomically stable tumour**, with the authors concluding the findings "establish LGMS as a genomically stable, epigenetically distinct myofibroblastic sarcoma driven by USP6 overexpression and an inflammation-enriched transcriptome." Important caveats: *n* = 6 cases; the overexpression is **not** accompanied by a detectable *USP6* fusion (no pathogenic fusions were reported); and the mechanism by which *USP6* becomes overexpressed is unexplained.

### 2.2 Genetic risk factors

- **Causal variants:** none known.
- **Susceptibility loci:** no GWAS exists for LGMS; none was retrievable.
- **Germline predisposition syndromes:** no established association. A targeted search for germline predisposition in LGMS returned only data on *unrelated* entities (EBV-associated smooth muscle tumours in ITK deficiency and other immunodeficiencies), none of which implicate LGMS.
- **Modifier genes:** not reported.

### 2.3 Environmental risk factors

**Therapeutic ionising radiation is the only credible, documented exogenous cause.** A 2023 case documents LGMS arising in the retropectoral area **16 years** after breast-conserving surgery with 60 Gy/30 fractions adjuvant radiotherapy, satisfying all four Cahan criteria for a radiation-induced sarcoma (sarcoma in a prior RT field, histologically distinct from the original invasive ductal carcinoma, absent at RT initiation, prolonged latency) (*J Breast Cancer* 2023, **PMID 37661085**, DOI 10.4048/jbc.2023.26.e36). The authors note that at the time of writing "only one case of RT-induced mammary myofibroblastic sarcoma has been reported" previously — i.e. this mechanism accounts for a vanishingly small fraction of cases.

- **Age:** LGMS spans the whole age range but clusters in young-to-middle adulthood (see §9).
- **Sex:** no consistent predominance (see §9).
- **Family history:** no reported familial clustering.
- **Occupational/toxic exposures, smoking, alcohol, diet:** **no data.** No CTD, NHANES, EPA or equivalent exposure association for LGMS was retrievable. Treat as unstudied, not as negative.

### 2.4 Protective factors

**None identified, genetic or environmental.** No protective-variant, gnomAD-based, or nutritional/lifestyle protective evidence exists for this entity. Searched and not found.

### 2.5 Gene–environment interactions

**No data.** Mechanistically, the only plausible GxE axis would be radiation-induced DNA damage on a permissive myofibroblastic background, but no study has tested this in LGMS. Stated as an inference, not a finding.

---

## 3. Phenotypes

LGMS has no systemic phenotype. Its clinical manifestations are **entirely local and site-determined**: a mass, plus whatever that mass compresses, infiltrates or destroys. There is no laboratory abnormality, no behavioural phenotype, and no biochemical marker characteristic of the disease.

### 3.1 Core phenotype — the primary mass

| Attribute | Finding | Source |
|---|---|---|
| **Presentation** | "A painless, enlarging mass was the most common clinical presentation" | PMID 9777985 (Mentzel 1998) |
| **Presentation descriptors (oral/maxillofacial, n=78)** | Mass 30.76%, tumour 26.92%, swelling 12.82%, nodule 6.41%, nasal stuffiness 6.41% | PMID 40374967 |
| **Symptom duration before diagnosis** | 1 week to 30 months; **mean 5.38 months** | PMID 40374967 |
| **Tumour size (head & neck, multiomics cohort)** | median **1.45 cm** | PMID 41966275 |
| **Tumour size (extremity/trunk surgical series)** | mean **3.1 cm** (range 0.7–5.9) | PMID 34872570 |
| **Tumour size (spinal series)** | mean **6.3 ± 1.4 cm** | PMID 41814291 |
| **Depth** | subcutaneous and deep soft tissue; intraosseous in a large minority — 48.71% of oral/maxillofacial cases were intraosseous vs 51.28% soft tissue | PMID 40374967 |

**Suggested HPO terms (all verified against HPO via OLS4 in this session):**
- `HP:0030448` — **Soft tissue sarcoma** ("A type of sarcoma that develops from soft tissues like fat, muscle, nerves, fibrous tissues, blood vessels, or deep skin tissues.") — *best single-term match*
- `HP:0100242` — **Sarcoma** ("A connective tissue neoplasm formed by proliferation of mesodermal cells.") — *parent term*
- `HP:0100244` — **Fibrosarcoma** — *related, for the fibroblastic differential only; not a synonym*

### 3.2 Site-specific secondary phenotypes

**Spinal LGMS** (n=7, *BMC Surg* 2026, **PMID 41814291**, DOI 10.1186/s12893-026-03634-4) gives the richest neurological phenotype set: low back pain, radicular pain, lower-limb numbness and weakness, and bladder/bowel dysfunction. Preoperative Frankel grades were D (n=3) and E (n=4) — i.e. most patients retained useful function at presentation despite large tumours (mean 6.3 cm).

**Orbital/periorbital LGMS** manifests as proptosis and restricted globe mobility (reported in human orbital case reports and — far more systematically — in the feline homologue; see §14).

**Oral/maxillofacial LGMS**: ulcerated mucosal swelling, loose teeth, jaw expansion. The surface epithelium "in several cases was ulcerated, covered by a fibrinopurulent membrane" (PMID 37540486 / PMC10513986) — a feature that drives frequent misdiagnosis as a reactive/inflammatory lesion.

**Nasal/sinonasal LGMS**: nasal obstruction ("nasal stuffiness," 6.41% of oral/maxillofacial cases, PMID 40374967).

### 3.3 Phenotype characteristics

- **Age of onset:** adult-onset predominantly, but **genuinely all-age**. Oral/maxillofacial systematic review: mean 35.32 years, **range 1–77 years**, with 70.51% aged >19 years (PMID 40374967). Extremity systematic review: mean 43.6 years, range 6–86 (PMID 38002641). Paediatric disease is established — three oral-cavity cases aged 7, 12 and 13 years are presented "to highlight an emerging disease that requires additional data for further characterization" (*Dermatopathology* 2021, **PMID 33401376**, DOI 10.3390/dermatopathology8010001), and NCIT recognises `NCIT:C188973` Childhood LGMS. **HPO onset terms applicable:** Adult onset / Childhood onset — exact HP IDs not verified in this session, flagged for lookup.
- **Severity:** mild-to-moderate at presentation in most; severe where anatomy is unforgiving (spine, skull base, orbit).
- **Progression:** **slowly progressive**, then **locally recurrent after long latency**. Not episodic, not relapsing–remitting in the inflammatory sense.
- **Frequency among affected individuals:** the mass is universal (100%); all other phenotypes are site-conditional.

### 3.4 Quality of life

**No LGMS-specific QoL instrument data exist.** No EQ-5D, SF-36 or PROMIS study for this entity was retrievable. The only functional proxies retrieved are the **Frankel grades** in the spinal series (PMID 41814291) and the functional consequences implied by the procedures used — e.g. partial maxillectomy (PMID 33401376), maxillectomy with radiotherapy (PMID 37540486), latissimus dorsi flap reconstruction after chest-wall resection (PMID 37661085), and spinal reconstruction with titanium screw-rod systems, artificial vertebral bodies and bone allograft (PMID 41814291). **This is a genuine evidence gap, not a negative finding.**

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

**None.** LGMS is not caused by a gene. The WHO position is that it is the one fibroblastic/myofibroblastic tumour with **no recurrent molecular alteration** (PMID 35312984).

### 4.2 The 2026 multiomics characterisation — the current molecular ground truth

Yeung MCF, Cheung HMH, Liu APY, Shek TWH. "Low-Grade Myofibroblastic Sarcoma Represents an Epigenetically Distinct Myofibroblastic Tumor With USP6 Upregulation and Stable Genome." *Mod Pathol* 2026 Jun;39(6):100998. **PMID 41966275**, DOI 10.1016/j.modpat.2026.100998.

**Design:** the "first comprehensive multiomics analysis" of LGMS — **six cases**, integrating whole-exome sequencing, RNA sequencing, and **Illumina Methylation EPICv2 array** profiling, with comparison against other fibroblastic/myofibroblastic tumour cohorts.

**Cohort:** median age 35.5 years; median tumour size 1.45 cm; predominantly head and neck. Of five with follow-up (median 92.5 months), two local recurrences, **zero metastases**.

**Genomic findings:**
- **"a low tumor mutational burden (median 2.31 mut/Mb)"** and a minimal fraction of genome altered — i.e. a **stable genome**
- **Deletions** of **TP53** and **TSC2** in a subset
- **Amplifications** of **NTRK1** and **ERBB3** in a subset
- **No pathogenic fusions detected**

**Transcriptomic findings:**
- prominent **USP6 overexpression**
- upregulation of inflammatory and immune-related genes, including **CD274 (PD-L1)**
- enrichment of **inflammatory and interferon-gamma response signatures**

**Epigenomic findings:**
- LGMS forms "**a unique methylation cluster closest to inflammatory myofibroblastic tumor**"
- numerous differentially methylated regions vs other fibroblastic tumours
- **higher immune infiltration, particularly monocytes**, by deconvolution

**Authors' conclusion (abstract):** the findings "establish LGMS as a genomically stable, epigenetically distinct myofibroblastic sarcoma driven by USP6 overexpression and an inflammation-enriched transcriptome," and nominate "**USP6-associated pathways and immune checkpoint blockade as promising therapeutic strategies**" for recurrent or unresectable disease.

**Curation caution:** *n* = 6, single institution, head-and-neck-biased, no functional validation of USP6 as a driver in LGMS. This should be entered as a **high-value but preliminary** finding.

### 4.3 The *USP6* gene itself

| Field | Value | Source |
|---|---|---|
| **Symbol** | *USP6* (ubiquitin specific peptidase 6); alias TRE17 | GeneCards / Cell Death Discov review |
| **HGNC** | **HGNC:12629** | retrieved via GeneCards summary |
| **Locus** | chromosome **17p13** | PMID 40348771 |
| **Protein** | 1,406 aa; 158,658.12 Da; **hominoid-specific** | PMID 40348771 |
| **Domains** | "a functional ubiquitin-specific protease domain at the C-terminus and a TBC/Rab-GAP homology domain at the N-terminus"; the TBC domain is catalytically inactive but binds Arf6 GTPase | PMID 40348771 |
| **Known substrates** | **JAK1**, Frizzled receptors, NMDAR | PMID 40348771 |

Syed S, Painda MYK, Ghafoor D, Gu D, Wang F. "Physiological roles and therapeutic implications of USP6." *Cell Death Discov* 2025 May 10. **PMID 40348771**, DOI 10.1038/s41420-025-02466-0.

**Crucially, *USP6* in every other context acts through rearrangement, not overexpression alone.** *USP6* fusions define a family of benign/self-limited myofibroblastic lesions: nodular fasciitis (**74–100%** of cases rearranged), aneurysmal bone cyst (**~60–70%**, most commonly *CDH11::USP6* from t(16;17)(q22;p13); other partners include *SPARC, USP9X, SEC31A, EIF1, FOSL2, RUNX2, STAT3, PAFAH1B1, CTNNB1, ANGPTL2, ASAP1, FAT1, SAR1A, TNC*), myositis ossificans, fibro-osseous pseudotumour of digits, cellular fibroma of tendon sheath, and cranial fasciitis (PMID 40348771). **That LGMS shows USP6 *overexpression without rearrangement* is the key novelty and the key unexplained observation.**

### 4.4 Single-case sequencing (independent, discordant)

The apatinib case (Lin Y et al., *Pharmgenomics Pers Med* 2022, **PMID 35698620**, DOI 10.2147/PGPM.S359492) performed WES + RNA-seq on one LGMS:
- **5 mutations**: *MKI67, OR2J2, EPPK1, FCGBP, OR10G4* — none recurrent, none canonical drivers; three are olfactory-receptor/mucin-family genes typically regarded as passenger-prone
- Variant class distribution: **missense 95%, nonsense 1%, splice site 1%, frameshift 1%, in-frame deletion 2%**
- **269 CNV genes: 1 amplified, 265 deleted** — a deletion-skewed profile
- RNA-seq: **1,422 genes upregulated, 1,890 downregulated**; enrichment in the **PI3K signalling pathway**, neuroactive ligand–receptor interaction, and cAMP signalling

This case did **not** report USP6 and is not concordant with the 2026 series — unsurprising for n=1.

### 4.5 Variant classification, allele frequency, germline vs somatic

- **ACMG/AMP classification:** **not applicable.** No LGMS variant has been submitted to ClinVar as pathogenic for this disease; there is no gene–disease validity assertion in ClinGen for LGMS.
- **Population allele frequency (gnomAD/1000G/TOPMed):** **not applicable** — no germline variant to query.
- **Somatic vs germline:** **all reported alterations are somatic.** No germline contribution demonstrated.
- **Functional consequence:** the *TP53* and *TSC2* deletions are presumptive **loss of function** (tumour suppressors); *NTRK1* and *ERBB3* amplifications are presumptive **gain of function**; *USP6* overexpression is presumptive **gain of function**. **All four are inferred from the class of alteration, not functionally demonstrated in LGMS.**

### 4.6 Modifier genes

**None reported.**

### 4.7 Epigenetic information

This is the strongest molecular signal in the disease. LGMS forms a **distinct DNA-methylation cluster** on EPICv2 arrays, positioned **closest to inflammatory myofibroblastic tumour** among fibroblastic/myofibroblastic neoplasms, with numerous differentially methylated regions (PMID 41966275). This is both a biological finding and a **practical diagnostic opportunity** — methylation classification could in principle resolve LGMS from its mimics where morphology and IHC cannot. No methylation classifier for LGMS is yet clinically deployed.

No ENCODE, Roadmap Epigenomics, MethBase or DiseaseMeth entry specific to LGMS was retrievable.

### 4.8 Chromosomal abnormalities

**No recurrent translocation, inversion, or aneuploidy.** The genome is explicitly described as stable with minimal fraction-of-genome-altered (PMID 41966275). No DECIPHER or dbVar entry. **Notably, the absence of a translocation is itself diagnostically useful** — it separates LGMS from *USP6*-rearranged nodular fasciitis and from *ALK*-rearranged inflammatory myofibroblastic tumour.

---

## 5. Environmental Information

- **Environmental factors:** **Therapeutic ionising radiation** is the only documented cause (PMID 37661085; 60 Gy, 16-year latency, Cahan criteria met). No toxin, pollutant, or occupational exposure has been linked. No CTD/TOXNET/EPA association retrievable.
- **Lifestyle factors:** **no data.** Smoking, diet, alcohol and exercise have not been studied in relation to LGMS. Not reported as negative — simply unstudied.
- **Infectious agents:** **none implicated.** A targeted search for EBV or other viral association in LGMS returned only data on *unrelated* entities (EBV-associated smooth muscle tumours in immunodeficiency; EBV-positive inflammatory follicular dendritic cell sarcoma). **LGMS has no established infectious aetiology and occurs in immunocompetent hosts.**

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The honest statement up front: **the initiating lesion in LGMS is unknown.** The chain below is anchored at both ends — a demonstrated molecular state (step 2–3) and a demonstrated clinical outcome (steps 8–10) — with the connecting steps **inferred** from USP6 biology established in *other* tumours. Each step is labelled.

1. **[UNKNOWN — the critical gap]** An unidentified initiating event — sporadic in nearly all cases, **ionising radiation–induced DNA damage in rare documented instances** (PMID 37661085) — occurs in a myofibroblast or a fibroblastic precursor capable of myofibroblastic differentiation. This **leads to** a transformed clone. No recurrent mutation, fusion or chromosomal rearrangement marks this step (PMID 35312984; PMID 41966275).

2. **[DEMONSTRATED, n=6]** The transformed clone exhibits **marked overexpression of *USP6* transcript**, in the **absence** of any *USP6* fusion and against a background of a **stable genome (median TMB 2.31 mut/Mb)** (PMID 41966275). → The mechanism producing this overexpression **is not known** and is the single most important open question in LGMS biology.

3. **[DEMONSTRATED in other systems; INFERRED for LGMS]** Elevated USP6 protein, acting through its C-terminal deubiquitinase domain, **deubiquitinates JAK1**, "protecting it from proteasomal degradation" and prolonging its half-life, which **results in** sustained **STAT3 phosphorylation and activation** (Quick L, Young R, Henrich IC, Wang X, Asmann YW, Oliveira AM, Chou MM. "Jak1-STAT3 Signals Are Essential Effectors of the USP6/TRE17 Oncogene in Tumorigenesis." *Cancer Res* 2016;76(18):5337–47, **PMID 27440725**, DOI 10.1158/0008-5472.CAN-15-2391; correction PMID 27909066; reviewed PMID 40348771). In that model system, "Inactivation of this pathway by CRISPR-mediated gene editing or pharmacologic means dramatically attenuates tumorigenesis by USP6." **This step has not been demonstrated in LGMS tissue.**

4. **[BRANCH A — DEMONSTRATED in other systems; INFERRED for LGMS]** USP6 binds the IKK complex and "increased the canonical NFκB hetero- and homodimer's nuclear accumulation and activation," which **induces** MMP-9 and MMP-10 overexpression, **leading to** matrix degradation, inflammation and angiogenesis (PMID 40348771 — established for aneurysmal bone cyst).

5. **[BRANCH B — DEMONSTRATED in other systems; INFERRED for LGMS]** USP6 "stabilizes the Frizzled receptor and directly deubiquitinates it, activating the **Wnt** pathway" (PMID 40348771). → This branch is the most attractive explanation for an otherwise puzzling LGMS observation: **approximately 30% of LGMS show nuclear β-catenin staining *in the absence of CTNNB1 mutation*** (PMID 35312984). Receptor-level Wnt activation would produce exactly that phenotype — nuclear β-catenin without a mutation to explain it. **This connection is a hypothesis generated in this report from two independently retrieved facts; it has not been tested.**

6. **[CONVERGENCE — DEMONSTRATED, n=6]** JAK1–STAT3 and NF-κB output **converges on** an inflammation-dominant transcriptional programme: upregulation of inflammatory and immune genes including **CD274 (PD-L1)**, and enrichment of **interferon-gamma response signatures** (PMID 41966275). STAT3 is a canonical IFN-γ-pathway effector, making this convergence mechanistically coherent.

7. **[DEMONSTRATED, n=6]** This programme **is accompanied by** a distinctive epigenetic state — a unique methylation cluster nearest **inflammatory myofibroblastic tumour** — and **results in** increased immune infiltration, **particularly monocytes** (PMID 41966275). Whether methylation is cause or consequence is undetermined.

8. **[DEMONSTRATED]** The tumour cell adopts and maintains a **myofibroblastic phenotype** — α-smooth muscle actin–containing stress fibres, pale eosinophilic cytoplasm, collagen production. (General myofibroblast biology: TGF-β1 is "the leading agonist for myofibroblast differentiation and induces transcription of genes encoding smooth muscle α-actin and interstitial collagen"; α-SMA "represents the most reliable marker of the myofibroblastic phenotype." **This is generic myofibroblast biology, retrieved from the fibrosis literature; TGF-β1's specific role in LGMS has not been studied.**)

9. **[DEMONSTRATED]** The myofibroblastic clone grows with a **diffusely infiltrative, permeative front** rather than a pushing margin — "Eleven (84.6%) cases showed diffuse infiltrative growth, sometimes between skeletal muscle fibers" (PMID 37540486). → This **directly causes** the defining clinical problem: the macroscopic tumour boundary understates the microscopic one.

10. **[DEMONSTRATED]** Infiltration **leads to** (a) incomplete excision when margins are planned on imaging/palpation, and hence **local recurrence**; and (b) where the tumour is intraosseous, **"massive infiltrative or vermiform bone destruction with poorly distinguishable lesion margins"** (*BMC Med Imaging* 2019, **PMID 31046697**, DOI 10.1186/s12880-018-0287-z). → Tissue damage in LGMS is by **direct infiltration and displacement**, not by ischaemia, oxidative stress or necrosis-driven injury.

11. **[DEMONSTRATED]** Low proliferative drive (mitoses typically **1–6/10 HPF**, PMID 9777985) **results in** the indolent tempo: slow growth, late recurrence, rare metastasis. → **Branch point:** where mitotic activity exceeds **>6/10 HPF and/or spontaneous necrosis appears**, behaviour shifts to aggressive with high mortality (Cai C, Dehner LP, El-Mofty SK. *Virchows Arch* 2013;463:827–836, **PMID 24132324**, DOI 10.1007/s00428-013-1494-1). This is the mechanistic basis of grading within the myofibroblastic sarcoma spectrum.

### 6.2 Checklist coverage

- **Molecular pathways:** JAK1–STAT3 (step 3); NF-κB → MMP-9/MMP-10 (step 4); Wnt/β-catenin via Frizzled stabilisation (step 5); IFN-γ response (step 6); **PI3K signalling** — reported as enriched in the single-case RNA-seq (PMID 35698620), not replicated in the six-case series; TGF-β1 → α-SMA for myofibroblast identity (step 8, generic).
- **Cellular processes:** myofibroblast differentiation; deubiquitination-mediated protein stabilisation; chronic inflammation and immune infiltration; matrix remodelling; cell migration/invasion. Apoptosis, autophagy and cell-cycle dysregulation have **not** been studied in LGMS.
- **Protein dysfunction:** gain of USP6 deubiquitinase activity by dosage, not by structural alteration — the protein is wild-type and overabundant. Presumptive LOF of p53 and tuberin (TSC2 deletions, subset); presumptive GOF of TrkA and ERBB3 (amplifications, subset). **No structural/misfolding/aggregation mechanism is implicated.** No PDB/AlphaFold-level structural work specific to LGMS retrieved.
- **Metabolic changes:** **no data.** No HMDB/KEGG metabolic study. (TSC2 deletion would predict mTORC1 activation and a glycolytic shift — **this is a prediction from TSC2 biology, not an LGMS finding.**)
- **Immune system involvement:** central and newly established. PD-L1 (CD274) upregulation, IFN-γ signature, monocyte-rich infiltrate (PMID 41966275). This is **tumour-promoting/immune-evasive inflammation**, not autoimmunity or immunodeficiency. It is the direct rationale for the checkpoint-blockade responses observed clinically (§12).
- **Tissue damage mechanisms:** direct infiltration of skeletal muscle and bone; osteolysis. **Not** fibrosis-as-disease, **not** ischaemia, **not** oxidative stress — no evidence for any of these in LGMS.
- **Biochemical abnormalities:** none — no enzyme deficiency, receptor defect or channelopathy. No systemic biochemical derangement.
- **Molecular profiling:** transcriptomics and methylomics as above (PMID 41966275; PMID 35698620). **Proteomics: none.** **Metabolomics: none.** **Lipidomics: none.** No PRIDE/MetaboLights/LIPID MAPS dataset for LGMS.
- **Advanced technologies:** **No single-cell study. No spatial transcriptomics. No CRISPR or RNAi functional screen in LGMS. No TCGA/ICGC/cBioPortal cohort** (LGMS is absent from TCGA). The immune deconvolution in PMID 41966275 is computational inference from bulk data, not single-cell measurement.

### 6.3 Ontology terms for mechanism

**GO biological process (verified against GO via OLS4 this session):**
- `GO:0036446` — **myofibroblast differentiation**
- `GO:1904760` — regulation of myofibroblast differentiation
- `GO:1904762` — positive regulation of myofibroblast differentiation
- `GO:1904761` — negative regulation of myofibroblast differentiation

Additional processes that should be annotated — **protein deubiquitination, JAK-STAT signal transduction, I-κB kinase/NF-κB signalling, canonical Wnt signalling, cellular response to interferon-gamma, extracellular matrix organization** — are named here in words; **their GO IDs were not verified in this session** and must be looked up before entry. I am not supplying unverified identifiers.

**Cell type (verified via OLS4):**
- `CL:0000186` — **myofibroblast cell** ("An animal cell that has characteristics of both a fibroblast cell and a smooth muscle cell.") — the cell of origin / line of differentiation

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

LGMS "may occur almost anywhere in the body." Distribution differs markedly by series, which is itself informative — **referral pattern, not biology, drives much of the apparent site distribution** (head-and-neck series come from oral pathology laboratories; extremity series from orthopaedic oncology).

**SEER population-based (n=49, Chan JY et al., *Laryngoscope* 2017;127:116–121, PMID 27377169, DOI 10.1002/lary.26146)** — the least referral-biased dataset available:
- **Extremities 40.8%**
- **Head and neck 26.5%**

**Oral/maxillofacial systematic review (n=78, PMID 40374967):** mandible 29.48%, maxilla 19.23%, tongue 15.38%, maxillary sinus 10.25%, nasal cavity 6.41%; palate, parotid gland, buccal mucosa, gingiva each <3%.

**Extremity systematic review (n=59, PMID 38002641):** upper extremity 29 tumours (47%), lower extremity and groin 34 (54%); **44 soft tissue vs 15 bone**, with bone cases showing "predilection for femur."

**Japanese multicentre (n=24, PMID 37190242):** trunk 10, lower extremity 6, head/neck 5, upper extremity 3.

**Single-centre surgical (n=15, PMID 34872570):** upper extremities 7, trunk 4, lower extremities 3, head/neck 1.

**Imaging series (n=14, PMID 31046697):** 5 bone (3 distal femur, 1 scapula, 1 pubic region); 9 soft tissue (axilla, thigh, breast, **liver**, laryngopharynx).

**Rare/notable sites documented in retrieved literature:** spine — sacrum, lumbar, thoracic, cervical (PMID 41814291); male and female breast (PMID 37661085); orbit; larynx; parapharyngeal space with lung metastases (PMID 37469511); lung and jejunum (PMID 35698620); salivary gland; pelvis/inguinal region with widespread nodal-appearing disease (PMID 36959809).

**Secondary organ involvement (metastatic):** **lung** is the dominant metastatic site, followed by bone and lymph nodes. Mentzel's index series recorded one patient with metastases to "soft tissue, bone, and lung" (PMID 9777985). The imaging series recorded distant metastasis "primarily to lungs and bones" (PMID 31046697). The spinal series recorded metastases to "lung, spine, abdominal cavity" (PMID 41814291). Additional sites in the 13-case international series: "lungs, skull base, left humerus" (PMID 37540486).

**Body systems:** musculoskeletal (primary); head and neck/upper aerodigestive; nervous system (by spinal/skull-base compression — secondary, never primary); respiratory (metastatic); lymphatic (nodal spread, uncommon but prognostically significant — see §11).

### 7.2 Tissue and cell level

- **Tissue types affected:** connective/soft tissue (primary); **skeletal muscle** — infiltrated between fibres in 84.6% of cases (PMID 37540486); **bone** — with permeative osteolysis (PMID 31046697); mucosa (secondary ulceration).
- **Cell of origin:** the **myofibroblast** — `CL:0000186`. The 2026 series confirms the line of differentiation is genuinely myofibroblastic, not merely morphologic, by placing LGMS methylation-wise adjacent to inflammatory myofibroblastic tumour (PMID 41966275).
- **Tumour microenvironment cell populations:** **monocytes** are specifically enriched by immune deconvolution (PMID 41966275) — a finding worth annotating, as it distinguishes LGMS from immune-cold sarcomas.

### 7.3 Subcellular level

- The **cytoskeleton** is the defining compartment: α-SMA–containing **stress fibres/microfilament bundles** are the structural basis of the myofibroblastic phenotype and of SMA/calponin/HHF35 immunoreactivity.
- Ultrastructural myofibroblastic differentiation was documented in the index series by electron microscopy (PMID 9777985).
- USP6 acts in the **cytosol** on JAK1 and at the **plasma membrane** on Frizzled; NF-κB effects require **nuclear** translocation; β-catenin accumulation is **nuclear** in ~30% (PMID 35312984).

**GO cellular component IDs were not verified in this session** — the relevant concepts (actin filament bundle / stress fibre, cytosol, nucleus, plasma membrane) are named in words only. Look up before entry.

### 7.4 Localization and lateralization

- **UBERON terms verified via OLS4 this session:** `UBERON:0001684` **mandible**; `UBERON:0001134` **skeletal muscle tissue**; `UBERON:0003898` skeletal muscle tissue of trunk; `UBERON:0008001` irregular bone (the class containing mandible and maxilla).
- **UBERON IDs for maxilla, tongue, oral cavity, femur, lung, vertebral column and orbit were NOT verified in this session** and are deliberately omitted rather than guessed.
- **Lateralization: unilateral and solitary.** LGMS is a solitary, unilateral mass. This has direct diagnostic value: the FDG-PET case that mimicked lymphoma was ultimately distinguished partly because lymphoma is typically "bilateral in the inguinal region," whereas the LGMS "showed involvement on one side only" (PMID 36959809). Multifocal presentation should prompt reconsideration of the diagnosis. (Note the contrast with the feline homologue, which is characteristically **bilateral** — §14.)

---

## 8. Temporal Development

### 8.1 Onset

- **Age:** adult-predominant with a wide range. Mean 35.32 y (oral/maxillofacial, range 1–77, PMID 40374967); mean 43.6 y (extremities, range 6–86, PMID 38002641); mean 45.7 y (Japan, range 11–83, PMID 37190242); mean 50.8 y (surgical series, range 20–71, PMID 34872570); mean 42.6 ± 17.9 y (spinal, range 24–71, PMID 41814291); median 42 y (index series, range 19–72, PMID 9777985); median 35.5 y (multiomics, PMID 41966275). **Not congenital; not characteristically geriatric.**
- **Onset pattern: insidious and chronic.** Mean symptom duration before presentation **5.38 months**, range 1 week to 30 months (PMID 40374967). Painless growth is the rule (PMID 9777985) — which is precisely why presentation is delayed.

### 8.2 Progression

- **Staging:** no LGMS-specific staging system. Generic AJCC soft tissue sarcoma staging applies. The functionally important classification is **grade within the myofibroblastic sarcoma spectrum**: >6 mitoses/10 HPF and/or spontaneous necrosis identifies tumours that "behave more aggressively, accompanied by a high mortality rate" and that must be "differentiated from the more indolent low-grade myofibroblastic sarcoma" (PMID 24132324). Note that 11.53% (9/78) of published "oral/maxillofacial LGMS" cases were in fact labelled high-grade or myofibrosarcoma, "though these designations lack WHO classification recognition" (PMID 40374967) — a real source of literature contamination.
- **Progression rate: slow.** Local relapse-free survival **91.3% at 2 years, 75.4% at 5 years** (PMID 37190242).
- **Course pattern: progressive, with late local relapse.** Not remitting. Recurrences were documented "within 7 months to 4 years" in the imaging series (PMID 31046697) and at 8 and 12 months in the surgical series (PMID 34872570); follow-up windows in which recurrences accrued extend to **144 months** (PMID 40374967) and **192 months** (PMID 38002641).
- **Duration: lifelong risk.** The 2026 trunk systematic review's central recommendation is that "**long-term follow-up is recommended due to late recurrence risk**" (PMID 42520693).

### 8.3 Patterns

- **Spontaneous remission: never reported.** This is a clinically important negative — it separates LGMS from nodular fasciitis, a self-limiting *USP6*-rearranged lesion that can regress, and which is its leading benign mimic.
- **Treatment-induced remission:** achievable. Complete response has been documented with pembrolizumab monotherapy after anlotinib combination (PMID 37469511); a complete response and a partial response were seen with radical IMRT 60 Gy in unresectable cases (PMID 37190242).
- **Critical period for intervention:** the **primary operation**. Margin status at first excision is the dominant modifiable determinant of outcome (§11, §12). Re-excision after an inadequate first attempt is common and is a worse starting position — in the spinal series, 6 of 10 operations were for recurrence or metastasis (PMID 41814291), and Ki-67 was higher after revision than after primary surgery (30–70% vs 5–40%).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**No true incidence or prevalence figure exists.** Orphanet has no entry. What can be stated:

- LGMS accounts for **approximately 1% of all malignant soft tissue tumours** (PMID 41394850).
- **SEER yield gives the practical scale:** **49 cases across the entire SEER catchment, 2001–2012** (PMID 27377169) and **96 cases, 2001–2015** (PMID 32607812). These are the two population-based denominated datasets in existence.
- Cumulative published literature: **144 PubMed records** for the exact phrase, mostly single cases (NCBI esearch, this session). Systematic reviews have assembled 78 oral/maxillofacial cases from 42–43 studies (PMID 40374967), 59 extremity cases from 17 studies (PMID 38002641), and 59 truncal cases from 30 studies screened from 404 (PMID 42520693).

**Flagged gap:** cases per 100,000 cannot be computed from the retrieved data.

### 9.2 Genetic etiology parameters

**All of the following are NOT APPLICABLE — LGMS is a somatic, non-heritable neoplasm:**

- Inheritance pattern — **not applicable** (no Mendelian inheritance; sporadic somatic)
- Penetrance — **not applicable**
- Expressivity — **not applicable**
- Genetic anticipation — **not applicable**
- Germline mosaicism — **not applicable**
- Founder effects — **not applicable**
- Consanguinity — **not applicable**
- Carrier frequency — **not applicable**

These should be entered as explicit "not applicable" values rather than left blank, to prevent downstream misinterpretation of the disease as heritable.

### 9.3 Population demographics

- **Sex ratio:** **essentially 1:1, with no consistent direction across series.** Oral/maxillofacial: 51.28% F / 48.71% M (PMID 40374967). Extremities: "a balanced male-to-female ratio of 1:1" (PMID 38002641). Index series: 11 M / 7 F (PMID 9777985). Japan: 10 M / 14 F (PMID 37190242). Surgical series: 8 M / 7 F (PMID 34872570). Spinal: 2 M / 5 F (PMID 41814291). Imaging series: 8 M / 6 F (PMID 31046697). SEER found a female majority (PMID 27377169). **Conclusion: no meaningful sex predilection; apparent differences are small-sample noise.**
- **Ethnicity:** SEER reported the majority as **white** (PMID 27377169) — a finding that reflects the SEER denominator and cannot be read as a risk difference. The oral/maxillofacial systematic review found **only 11.53% of published cases documented race at all** (PMID 40374967), making ethnic distribution essentially unknowable from the literature.
- **Geographic distribution:** cases reported worldwide — the 13-case international series alone spans **Brazil, Peru, Guatemala and South Africa** (PMID 37540486), with additional series from **Japan** (PMID 37190242), **China** (PMID 31046697; PMID 41814291; PMID 42520693), **Korea** (PMID 37661085), **Europe** (PMID 9777985) and **North America** (PMID 11176071; PMID 27377169). **No endemic region, no regional clustering, no geographic variant distribution.**
- **Age distribution:** see §8.1. SEER found the majority **<60 years** (PMID 27377169).

---

## 10. Diagnostics

**The central diagnostic reality: LGMS is a diagnosis of morphology plus immunophenotype plus exclusion.** There is no confirmatory molecular test. It is widely described as a diagnostic challenge, and misdiagnosis as a benign lesion is common.

### 10.1 Laboratory tests and biomarkers

**There is no blood, urine, or serum test for LGMS. No circulating biomarker. No enzyme assay. No FDA-recognised biomarker.** This is an explicit negative, not a gap in searching.

### 10.2 Imaging

**CT** (n=14 series, PMID 31046697):
- Bone: "**Massive infiltrative or vermiform bone destruction with poorly distinguishable lesion margins**"
- Soft tissue: "slightly irregular hyper- or lower-density masses with poorly-circumscribed margins"
- Two of fourteen showed "massive calcification and ossification"

**MRI** (PMID 31046697): **T1WI** — "homogeneous iso- or hyper-signal intensities"; **T2WI** — "homogeneous or heterogeneous hyper-signal intensities"; enhancement homogeneous (2 cases) or rim (2 cases). The extremity systematic review (PMID 38002641) describes the mass as "typically hypo- to iso-intense to muscle in T1 images, while in T2 images it exhibits heterogeneous high signal intensity." Bone lesions show osteolysis and calcification with "**no periosteal reactions**."

**18F-FDG PET/CT** (PMID 36959809, DOI 10.3389/fonc.2023.1139720): LGMS can be markedly FDG-avid — **SUVmax 12.1** (right inguinal), 9.8–10.2 (right common iliac), 7.0–7.1 (mediastinal node), largest mass 9.4 × 6.0 cm — and can convincingly mimic lymphoma through "intense 18F-FDG activity foci corresponding to multiple enlarged lymph nodes with mutual fusion throughout the body." Discriminating features favouring LGMS: "apparent liquefied necrosis" and **unilateral** distribution, versus lymphoma's "homogeneous in density and mostly symmetrical" pattern.

**Clinically relevant implication:** high SUVmax does **not** exclude LGMS and should not be used to argue against a low-grade diagnosis.

### 10.3 Biopsy, histopathology and immunohistochemistry — the diagnostic core

**Histology** (PMID 40374967; PMID 37540486; PMID 38002641):
- Diffuse infiltrative growth pattern, often between skeletal muscle fibres (84.6% of cases, PMID 37540486)
- Spindle cells in **fascicles of variable length and/or storiform arrangement**
- "ill-defined palely eosinophilic cytoplasm, with fusiform, oval, or wavy elongated nuclei"
- "**moderate nuclear atypia** with enlarged, hyperchromatic, and irregular nuclei"
- Multiple thin-walled capillaries
- Mitoses typically **1–6/10 HPF** (PMID 9777985); ranges to 17/10 HPF reported (PMID 37540486)

**Immunohistochemistry — pooled oral/maxillofacial data (n up to 63, PMID 40374967):**

| Marker | Positive / tested | Interpretation |
|---|---|---|
| **Vimentin** | **40/40 (100%)** | universal, non-specific |
| **SMA** | **60/63 (95%)** | the key positive marker |
| **Calponin** | 15/21 (71%) | supportive |
| **HHF35 (muscle actin)** | 18/25 (72%) | supportive |
| **Desmin** | **12/57 (21%)** | variable — positive in a minority |
| **S100 protein** | 6/46 (13%) | usually negative |
| **CD34** | 3/34 (9%) | usually negative |
| **h-caldesmon** | **3/23 focal only; 20/23 negative** | **the critical discriminator** |
| **Ki-67** | range **2–80%** (n=13) | wide; not a diagnostic criterion |

The systematic review states it compactly: "LGMS demonstrates immunoreactivity for smooth muscle actin (SMA) and calponin, occasionally for desmin, but **uniformly lacking reactivity for h-caldesmon**" (PMID 40374967).

The 13-case international series (PMID 37540486 / PMC10513986) is concordant: "positivity for SMA (12 of 13 cases), HHF35 (2 of 4 cases), β-catenin (3 of 5 cases), desmin (3 of 11 cases), vimentin (4 of 4 cases), calponin (2 of 4), and Ki-67 (ranging from 5 to 50%)"; "**H-caldesmon was negative in all cases**."

**The β-catenin trap — essential for a knowledge base:** "approximately **30% of cases show nuclear β-catenin staining (in the absence of *CTNNB1* mutation)**," which risks misdiagnosis as desmoid fibromatosis; the distinguishing feature is that "low-grade myofibroblastic sarcoma shows increased cellularity and cytologic atypia relative to desmoid fibromatosis" (PMID 35312984). **Nuclear β-catenin must not be used to exclude LGMS or to confirm desmoid.**

### 10.4 Genetic testing

- **Recommended approach: none established.** Genetic testing has **no established role** in diagnosing LGMS, because there is no recurrent alteration to test for.
- **WGS / WES:** research-only. WES in the 6-case series found only a low TMB with non-recurrent subset-level *TP53*/*TSC2* deletions and *NTRK1*/*ERBB3* amplifications (PMID 41966275); WES in a single case found five non-canonical mutations (PMID 35698620). **Neither supports diagnostic use.**
- **Gene panels / single-gene testing:** no validated panel. No GTR entry for LGMS.
- **FISH / karyotyping / CMA:** **negative results are the diagnostic contribution.** Absence of *USP6* rearrangement helps exclude nodular fasciitis; absence of *ALK* rearrangement helps exclude inflammatory myofibroblastic tumour. The tumour is otherwise karyotypically stable (PMID 41966275).
- **mtDNA testing, repeat expansion testing:** **not applicable.**

### 10.5 Omics-based diagnostics

- **DNA methylation profiling is the most promising emerging diagnostic modality.** LGMS forms "a unique methylation cluster closest to inflammatory myofibroblastic tumor," and the authors argue this "supports recognizing LGMS as a standalone diagnostic entity" (PMID 41966275). **Not yet clinically validated or deployed.**
- **RNA-seq:** research-only; may detect *USP6* overexpression and absence of fusions.
- **Proteomics, metabolomics, liquid biopsy:** **none exist for LGMS.**

### 10.6 Clinical criteria and differential diagnosis

Diagnosis follows the **WHO 5th edition criteria** (§1.4). There are no society-specific diagnostic criteria beyond WHO.

**Differential diagnosis with distinguishing features** (PMID 37540486 / PMC10513986; PMID 40374967; PMID 35312984):

| Mimic | Distinguishing features |
|---|---|
| **Myofibroma** | "composed of interlacing fascicles of spindle cells with tapered or blunt-ended nuclei"; "Nuclear atypia is, at most, mild; the mitotic index is usually low"; biphasic zonation |
| **Nodular fasciitis** | "typically has a short history of rapid growth and does **not** affect bone"; **USP6 rearrangement in 74–100%** (PMID 40348771); self-limiting |
| **Desmoid fibromatosis** | "less cellular and more collagenous, with evenly distributed neoplastic cells"; "Nuclear pleomorphism is absent as are myofibroblastic markers"; "β-catenin is positive in the nuclei of most deep fibromatosis" — **but LGMS is nuclear-β-catenin-positive in ~30% without CTNNB1 mutation**, so β-catenin alone cannot separate them |
| **Desmoplastic fibroma of bone** | "hypocellular and consists of myofibroblastic cells embedded in an abundant stroma collagen"; "mitotic figures are uncommon and necrosis is absent" |
| **Leiomyosarcoma** | "alternating fascicles of cells that are less tapered with nuclei that have blunt ends"; **"expression of H-caldesmon and smooth muscle myosin"** — the single most useful discriminator |
| **Fibrosarcoma** | "fascicles have a spiky arrangement, the nuclei are longer and tapered, and the cytoplasm is very scarce"; "α-SMA, when positive, is only expressed in a minority of cells" |
| **Inflammatory myofibroblastic tumour** | ALK expression/rearrangement; prominent inflammatory infiltrate; **note LGMS is its nearest methylation neighbour** (PMID 41966275), so this is the hardest and most biologically meaningful distinction |
| **Intermediate/high-grade myofibroblastic sarcoma** | **>6 mitoses/10 HPF and/or spontaneous necrosis** (PMID 24132324) |

### 10.7 Screening

**No screening is possible or indicated.** There is no asymptomatic detectable phase, no newborn screening, no carrier screening, and no cascade screening — all follow from the absence of germline causation. Searched; confirmed not applicable.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

| Metric | Value | Cohort / source |
|---|---|---|
| **1-year OS** | **92.6%** | 78 oral/maxillofacial cases, PMID 40374967 |
| **5-year OS** | **71.8%** | same |
| **5-year OS** | **71.6%** | SEER n=49, PMID 27377169 |
| **5-year disease-specific survival** | **76.3%** | SEER n=49, PMID 27377169 |
| **1/3/5/10-year OS** | **88% / 77% / 70% / 59%** | SEER n=96, 2001–2015, PMID 32607812 |
| **5-year disease-specific survival** | **100%** | Japan n=24, PMID 37190242 |
| **Median survival (spinal)** | **23 months** | n=7, PMID 41814291 |

**The spread between these figures is the single most important prognostic fact about LGMS, and it is anatomical, not biological.** A head-and-neck or extremity LGMS treated with a clean wide excision has an excellent outlook — the Japanese series reported **100% 5-year disease-specific survival** (PMID 37190242) and the 15-patient surgical series reported **zero metastases** with a 13.3% recurrence rate (PMID 34872570). A **spinal** LGMS, where en bloc resection is often anatomically impossible, had **4 deaths among 7 patients and a median survival of 23 months** (PMID 41814291). Surgical accessibility, not grade, dominates outcome.

**Patient status in the pooled oral/maxillofacial review:** 66.66% alive, 11.53% deceased, 2.56% lost to follow-up (PMID 40374967).

### 11.2 Local recurrence and metastasis

| Cohort | Local recurrence | Distant metastasis |
|---|---|---|
| Oral/maxillofacial, n=78 (PMID 40374967) | **20.51%** (16 cases) | **5.12%** (4 cases) |
| 13-case international + literature (PMID 37540486) | **24.24%** (follow-up 2–144 months) | 4 patients (lungs, skull base, left humerus, one unspecified); **8 patients died of disease** |
| Extremities, n=59 (PMID 38002641) | **22%** (13 cases) | **10%** (5 cases); mean follow-up 51 months (6–192) |
| Japan, n=24 (PMID 37190242) | **20.8%** (5 cases) | **4.2%** (1 case: lung + lymph node) |
| Surgical series, n=15 (PMID 34872570) | **13.3%** (2 cases, at 8 and 12 months) | **0** |
| Spinal, n=7 (PMID 41814291) | **28.6%** (2 cases) | **42.9%** (3 cases: lung, spine, abdominal cavity) |
| Imaging series, n=14 (PMID 31046697) | **21.4%** (3/14, 7 months–4 years) | **35.7%** (5/14, lungs and bones) |
| Multiomics, n=5 with follow-up (PMID 41966275) | 2/5 over median 92.5 months | **0** |
| Index series, n=11 with follow-up (PMID 9777985) | 2 (median follow-up 29 months) | 1 (soft tissue, bone, lung) |
| Montgomery 2001 (PMID 11176071) | "four of nine grade 1 and three of four grade 2 tumors recurred" | — |

Historical series have reported recurrence rates as disparate as **18% and 54%** (cited in PMID 37540486).

**Synthesis for curation: local recurrence ~13–29% (converging on ~20–24%); distant metastasis ~4–10% in accessible sites, rising sharply (to ~43%) in spinal disease.**

### 11.3 Prognostic factors

**Established (multivariate, population-level):** "Age greater than 60 years, positive nodal status, and no surgical treatment were independent prognostic factors for patients with LGMS, whereas chemotherapy and radiation treatment were not" (SEER n=96, PMID 32607812). SEER n=49 similarly found "only older age was significantly associated with worse survival" (PMID 27377169).

**Established (institutional):**
- **Tumour size ≥5 cm** → significantly higher local relapse (**p < 0.01**, PMID 37190242)
- **Local tissue invasion** and **surgical method** → significantly associated with recurrence (p = 0.014 and p = 0.002, PMID 34872570)
- **Surgery alone** was "significantly associated with a lower metastasis rate (p = 0.005)" (PMID 40374967) — almost certainly confounding by indication (adjuvant therapy was given to worse tumours), and should be recorded as such, not as evidence that adjuvant therapy causes metastasis
- **Margin status**: R0 in 14, R1 in 7, R2 in 1 of the Japanese cohort, where "Wide excision aimed at the microscopically R0 margin is considered the standard treatment" (PMID 37190242)
- **>6 mitoses/10 HPF and/or spontaneous necrosis** → aggressive behaviour and high mortality (PMID 24132324)
- **Anatomical location** — head/neck, pelvis, spine carry higher recurrence risk by virtue of resection constraints

**Prognostic biomarkers:** **Ki-67 is the only candidate, and the evidence is weak.** Ki-67 ranges 2–80% across cases (PMID 40374967), 5–50% (PMID 37540486), 5–70% (PMID 41814291). In the spinal series, "Ki-67 level after revision surgery was higher than that after primary surgery (30–70% vs. 5–40%), suggesting that Ki-67 may be positively correlated with the recurrence or metastasis of spinal LGMS" (PMID 41814291) — an observation, not a validated cut-off. **No validated prognostic biomarker, no molecular prognostic signature, and no prognostic model or clinical calculator exists for LGMS.**

### 11.4 Morbidity, disability and quality of life

**No GBD estimate, no ICF-coded disability data, no validated QoL measurement.** Morbidity is dominated by the consequences of local control surgery (maxillectomy, chest-wall resection and flap reconstruction, spinal reconstruction) and, in spinal disease, by neurological deficit. Operative morbidity in spinal LGMS is substantial: mean operative time **361.9 ± 152.9 minutes**, mean blood loss **2,100 ± 1,322.9 mL** (PMID 41814291).

### 11.5 Recovery potential

Excellent with complete R0 excision of an accessible tumour; one patient in the imaging series had "no recurrence or metastasis within 12-year follow-up" (PMID 31046697). Poor where en bloc resection is not achievable.

---

## 12. Treatment

### 12.1 Surgery — the only treatment with established benefit

**Complete surgical excision with clear margins is unambiguously the treatment of choice.** Stated directly: "Complete surgical excision with clear margins is the treatment of choice" (PMID 37540486); "Wide excision aimed at the microscopically R0 margin is considered the standard treatment" (PMID 37190242); "wide local excision under the proper diagnosis is the most important treatment" (PMID 34872570); "Wide excision with negative margins may be a reasonable primary treatment option" (PMID 42520693).

**Practical parameters from the 15-patient series achieving zero metastases and 13.3% recurrence** (PMID 34872570): wide local excision in 13, en bloc excision in 2; **mean resection margin 2.54 cm**; negative margins confirmed **intraoperatively** in all cases; **no adjuvant therapy given to any patient**.

**Treatment distribution across 78 oral/maxillofacial cases** (PMID 40374967): surgery alone 60.25%; surgery + RT 7.69%; surgery + chemotherapy 6.41%; surgery + RT + chemotherapy 10.25%; not stated 15.38%.

**ESMO–EURACAN–GENTURIS soft tissue sarcoma guidance** (*Ann Oncol* 2021) applies generically: the standard procedure is **en bloc wide excision with R0 margins**; with R2 surgery, "reoperation in reference centres is mandatory"; all patients should be treated by a surgeon specifically trained in sarcoma surgery within a multidisciplinary team. Importantly for LGMS, **"For low-grade lesions, adjuvant RT is not recommended, though this can be individualized based on risk factors."**

**NCIT clinical-intervention terms suggested (names given; NCIT codes for these interventions were not individually verified in this session and should be looked up before entry):** Wide Local Excision; En Bloc Resection; Maxillectomy; Mandibulectomy; Spinal Reconstruction; Radiation Therapy; Intensity-Modulated Radiation Therapy; Doxorubicin; Ifosfamide; Liposomal Doxorubicin; Pembrolizumab; Toripalimab; Anlotinib; Apatinib; Pazopanib; Imatinib; Erlotinib.

### 12.2 Radiotherapy

**Not routinely indicated after R0 resection, but useful where surgery is not possible.**

- SEER n=96: "Chemotherapy and/or radiation therapy **should not be routinely performed** in LGMS, especially for those with negative margins after surgery" (PMID 32607812). 28/96 (29.2%) received radiation; it was **not** an independent prognostic factor.
- **However**, radical radiotherapy is effective in unresectable disease: 2 patients treated with **IMRT 60 Gy** achieved **one complete response and one partial response**; 4 further patients received adjuvant RT (PMID 37190242). The authors conclude RT is "a viable alternative for unresectable cases."
- Palliative RT in a twice-relapsed patient, followed by anlotinib + toripalimab, produced stable disease with tumour shrinkage and striking **increased calcification and ossification** of relapsed lesions — **PFS2 of 48 months and overall survival of 9 years** (PMID 41394850).

### 12.3 Chemotherapy

**No demonstrated survival benefit; used empirically in advanced disease.**
- SEER: 20/96 received chemotherapy; **not an independent prognostic factor** (PMID 32607812).
- Regimens used in practice: **doxorubicin + ifosfamide**, liposomal doxorubicin + ifosfamide (PMID 41814291; PMID 35698620).
- In the apatinib case, the patient had already **failed imatinib, liposomal doxorubicin, and ifosfamide** before responding to apatinib (PMID 35698620).

### 12.4 Targeted therapy

| Agent | Class / target | Evidence | Outcome |
|---|---|---|---|
| **Apatinib** 250 mg/day | VEGFR2 TKI | n=1, PMID 35698620 | **PFS 8.5 months; OS 17 months** after failure of imatinib, liposomal doxorubicin and ifosfamide. Rationale: apatinib can "inhibit VEGFR at very low concentrations" and block "signal transduction after VEGF-VEGFR binding," supported by PI3K-Akt pathway enrichment on RNA-seq |
| **Anlotinib** 12 mg/day | multi-target VEGFR/PDGFR/FGFR TKI | n=2+, PMID 37469511; PMID 41394850 | partial response in combination with pembrolizumab (discontinued for **hypertension**); contributed to PFS2 48 months / OS 9 years in combination with RT and toripalimab |
| **Imatinib** | BCR-ABL/KIT/PDGFR TKI | n=1, PMID 35698620 | **failed** |
| **Erlotinib, "carbotinib," anlotinib** | TKIs | spinal series, PMID 41814291 | used postoperatively; "targeted therapy approaches may warrant further investigation through multi-center studies" |

**Emerging molecular rationale (not yet acted on clinically):** *NTRK1* amplification and *ERBB3* amplification in a subset (PMID 41966275) would nominate TRK inhibitors and HER3-directed agents respectively, and *TSC2* deletion would nominate mTOR inhibition. **All three are hypotheses from the n=6 series; none has been tested in LGMS. Note also that NTRK *amplification* is not the same as NTRK *fusion*, and only fusions are established predictors of TRK-inhibitor response.**

### 12.5 Immunotherapy — the most striking recent development

A 40-year-old man with parapharyngeal LGMS (7.5 × 7.5 × 3 cm) and lung metastases, after resection and rapid relapse with multiple nodal and pulmonary metastases, received **pembrolizumab 200 mg q21d + anlotinib 12 mg daily for 4 cycles**, achieving a "partial response (PR) to the treatment"; anlotinib was stopped for hypertension, and "the patient subsequently received monotherapy of pembrolizumab for 22 cycles and **achieved a complete response (CR)**," with disappearance of target lesions by RECIST confirmed August 2022 (*Front Immunol* 2023, **PMID 37469511**, DOI 10.3389/fimmu.2023.1190210). **PD-L1, TMB and MSI status were not reported for this patient.**

**Toripalimab** (anti-PD-1) combined with anlotinib after palliative RT delivered PFS2 of 48 months and OS of 9 years (PMID 41394850).

**This clinical signal is now matched by biology.** The 2026 multiomics study independently found CD274 (PD-L1) upregulation, IFN-γ response enrichment, and monocyte-rich immune infiltration, and explicitly nominates "immune checkpoint blockade" as a therapeutic strategy for recurrent or unresectable LGMS (PMID 41966275). **Two independent lines of evidence — clinical response and tumour immunobiology — now converge. This is the most actionable finding in the entire LGMS literature and warrants prospective testing.**

### 12.6 Advanced therapeutics

- **Gene therapy:** none; not applicable.
- **Cell therapy / CAR-T:** none reported.
- **RNA-based therapies (ASO, siRNA, mRNA):** none reported.
- **Pharmacogenomics:** **no PharmGKB or CPIC entry; no genotype-guided dosing for any agent used in LGMS.**

### 12.7 Supportive care and rehabilitation

**No LGMS-specific supportive care or rehabilitation literature exists.** Needs are driven by the resection performed — reconstruction (latissimus dorsi flap, PMID 37661085; titanium screw-rod systems, artificial vertebral bodies and bone allograft, PMID 41814291), neurorehabilitation after spinal surgery, and speech/swallowing rehabilitation after oral and maxillofacial resection.

### 12.8 Experimental treatments and clinical trials

**There is no clinical trial anywhere that is specific to LGMS.** A ClinicalTrials.gov API query for "low-grade myofibroblastic sarcoma" returned only two broad non-rhabdomyosarcoma soft tissue sarcoma (NRSTS) umbrella studies in which LGMS could potentially be eligible under a general histology list:

| NCT | Title | Status | Phase | Interventions | Start |
|---|---|---|---|---|---|
| **NCT06239272** | NRSTS2021 — Risk Adapted Study Evaluating Maintenance Pazopanib, Limited Margin Dose-Escalated RT and Selinexor in NRSTS | Recruiting | 1/2 | surgical resection, proton beam RT, pazopanib, ifosfamide, doxorubicin, selinexor | 27 Mar 2024 |
| **NCT02180867** | RT ± Combination Chemotherapy or Pazopanib Before Surgery in Newly Diagnosed Resectable NRSTS | Completed | 2/3 | doxorubicin, ifosfamide, pazopanib, RT, surgery | 12 Aug 2014 |

A broader "myofibroblastic sarcoma" query returned trials targeting **inflammatory myofibroblastic tumour** (NCT01524926 CREATE/crizotinib; NCT04094610 repotrectinib; NCT01742286 ceritinib) — these are **ALK/ROS1/NTRK-driven entities and are not applicable to LGMS**, which lacks these rearrangements.

### 12.9 Treatment algorithm

1. **Biopsy and expert sarcoma pathology review** — because the mimics are mostly benign and the error is costly in both directions.
2. **Staging** — local MRI; chest imaging for pulmonary metastases (the dominant metastatic site). Do not be dissuaded by high FDG avidity (PMID 36959809).
3. **Wide local excision aiming at microscopically negative (R0) margins**, by a sarcoma-trained surgeon, with intraoperative margin assessment (PMID 37190242; PMID 34872570).
4. **R1/R2 result → re-excision** where anatomically feasible (ESMO 2021).
5. **Adjuvant RT: not routine.** Consider for unresectable disease, R1 margins that cannot be re-excised, or anatomically constrained sites (PMID 32607812; PMID 37190242; ESMO 2021).
6. **Adjuvant chemotherapy: not routine** (PMID 32607812).
7. **Unresectable / recurrent / metastatic:** radical RT (IMRT 60 Gy has produced CR and PR, PMID 37190242); anti-angiogenic TKI (apatinib, anlotinib); **PD-1 blockade, alone or with a TKI — supported by both clinical CR (PMID 37469511) and tumour immunobiology (PMID 41966275)**.
8. **Long-term surveillance** — recurrences occur out to 4+ years and follow-up windows capturing them extend to 144–192 months (PMID 42520693; PMID 40374967; PMID 38002641).

---

## 13. Prevention

**LGMS is not a preventable disease, and this should be recorded explicitly rather than left blank.**

- **Primary prevention:** **none possible.** No modifiable risk factor is known. The only identified exogenous cause — therapeutic ionising radiation (PMID 37661085) — is itself a necessary cancer treatment; the implication is **radiotherapy dose and field optimisation**, not avoidance. The absolute risk of any post-irradiation sarcoma is small.
- **Secondary prevention / early detection:** **no screening programme is possible or indicated.** No asymptomatic detectable phase; no biomarker. The practical equivalent of early detection is **prompt biopsy of an enlarging painless soft tissue mass and expert pathology review** — because the dominant real-world failure is misdiagnosis as a benign lesion (the hard-palate case report is titled "A Diagnostic Challenge"; one paediatric case had previously been diagnosed as fibrous epulis, PMID 33401376; another report is titled "A rare low-grade myofibroblastic sarcoma in lower jaw with the resemblance to benign lesions," PMID 36064342).
- **Tertiary prevention — the only level with real content:**
  - **R0 margin at the first operation** is the single most effective preventive act (PMID 37190242; PMID 34872570).
  - **Long-term surveillance** for late local recurrence (PMID 42520693).
  - **Surveillance of the chest** for pulmonary metastasis.
  - For radiation-induced cases, long-term follow-up of previously irradiated fields with awareness of latencies up to 16+ years (PMID 37661085).
- **Immunization:** **not applicable** — no infectious aetiology.
- **Genetic screening, carrier screening, PGD, prenatal testing:** **not applicable** — no germline basis.
- **Genetic counselling:** **not indicated.** A diagnosis of LGMS carries **no implications for relatives**. This is a clinically important negative to record, so that patients are not referred unnecessarily.
- **Risk stratification for prevention:** not applicable at a population level. Within diagnosed patients, risk stratification for recurrence uses **tumour size ≥5 cm, mitotic rate >6/10 HPF, necrosis, margin status, and anatomical site**.
- **Behavioural interventions, public health and environmental interventions, prophylaxis:** **none applicable.**

---

## 14. Other Species / Natural Disease

**This is an unexpectedly strong section: myofibroblastic sarcoma occurs naturally in companion animals, and the feline form is a well-characterised, clinically significant entity.**

### 14.1 Cat — Feline Restrictive Orbital Myofibroblastic Sarcoma (FROMS)

**Taxonomy:** *Felis catus* (**NCBI Taxonomy ID: 9685** — widely used identifier; **not independently verified in this session**, flagged for confirmation).

Bell CM, Schwarz T, Dubielzig RR. "Diagnostic features of feline restrictive orbital myofibroblastic sarcoma." *Vet Pathol* 2011 May;48(3):742–50. **PMID 20516295**, DOI 10.1177/0300985810369900.

- **12 cases** from the Comparative Ocular Pathology Laboratory of Wisconsin
- Age range **7–16 years (mean 10.8)**
- "All cats had a history of **severely restricted mobility of the globe and eyelids** with secondary corneal disease"
- **Eleven cats (92%) had concurrent involvement of the contralateral eye and/or the oral cavity** — i.e. characteristically **bilateral**, in sharp contrast to the unilateral, solitary human disease
- **FROMS was the most frequently diagnosed orbital tumour in cats** in this study
- The authors proposed the name FROMS to replace "feline orbital pseudotumor," adopting it "to reflect the restricted mobility of the eyelids and globe and the imaging and histologic features of an **invasive yet low-grade myofibroblastic sarcoma**"

A further single-animal report, "Restrictive orbital myofibroblastic sarcoma in a cat" (*Vet Ophthalmol*, DOI 10.1111/vop.12016), confirms the entity.

### 14.2 Dog — canine myofibroblastic sarcoma

**Taxonomy:** *Canis lupus familiaris*. **Breed (VBO):** **Dobermann** — VBO identifier **not verified in this session**, flagged for lookup.

*Vet Sci* 2025 May 26;12(6):521. **PMID 40559758**, DOI 10.3390/vetsci12060521.
- **5-year-old spayed female Dobermann** with abdominal enlargement and a ~20 cm hepatic mass (quadrate and caudate lobes)
- Histology: "Nodular, infiltrative, sparsely cellular, moderately demarcated, unencapsulated neoplasm" with spindle-to-oval cells in an Alcian blue–positive myxoid matrix
- **IHC: vimentin diffusely positive; GFAP ~70%; NGFR ~70%; SMA ~50%; HHF35 ~50%. Negative: CKAE1-AE3, CK7, S100, CD117, desmin**
- Treatment: doxorubicin 30 mg/m² IV ×4 cycles q21d, then metronomic cyclophosphamide + piroxicam + thalidomide
- **Survival >690 days** at manuscript preparation

In domestic animals generally, myofibroblastic sarcomas "occur mainly in subcutaneous tissues of the head, neck, and extremities and are rarely observed in the bone and viscera."

### 14.3 Comparative pathology

| Feature | Human LGMS | Feline FROMS | Canine hepatic MS |
|---|---|---|---|
| Typical site | head/neck, extremities | **orbit, bilateral, ± oral cavity** | liver (visceral; atypical for the species) |
| Laterality | **unilateral, solitary** | **bilateral in 92%** | solitary |
| Behaviour | locally infiltrative, rarely metastasising | "invasive yet low-grade" | infiltrative; good chemo response |
| Vimentin | 100% | positive | diffusely positive |
| SMA | ~95% | positive | ~50% |
| S100 | ~13% (usually neg) | **positive** | **negative** |
| Desmin | ~21% | — | negative |

**The SMA-positive, vimentin-positive myofibroblastic immunophenotype is conserved across species.** The divergences — feline S100 positivity and bilaterality, canine GFAP/NGFR expression — suggest the animal entities are **phenotypic analogues rather than strict homologues**, and should be curated as such. The canine authors explicitly flag possible species differences: they note that human inflammatory myofibroblastic tumours typically express ALK and show prominent inflammatory infiltrate, both absent in their case, "suggesting possible molecular differences between canine and human entities."

### 14.4 Orthologous genes

*USP6* is **hominoid-specific**, located at 17p13 (PMID 40348771). **This is a critical constraint: there is no mouse, rat, zebrafish, Drosophila or C. elegans ortholog of USP6.** Any mechanistic model of the USP6 axis in LGMS must therefore be built with the **human** gene expressed in a heterologous host (as was done in the Jak1-STAT3 work, PMID 27440725), not by knocking out an endogenous ortholog. This single fact explains much of the absence of animal models for USP6-driven tumours.

### 14.5 Transmission

**Not applicable.** LGMS is a neoplasm with **no zoonotic potential and no cross-species transmission**. Searched; confirmed not applicable.

### 14.6 OMIA

**No OMIA entry for myofibroblastic sarcoma was retrieved in this session.** Flagged as a gap — the feline FROMS literature is substantial enough to warrant one.

---

## 15. Model Organisms

**Bottom line: there is no model organism for low-grade myofibroblastic sarcoma. No mouse model, no cell line, no PDX, no organoid, no iPSC model.** This was searched directly and is a true negative, not a search failure. It is also, as noted above, partly explained by *USP6* being hominoid-specific.

### 15.1 What does not exist

- **No LGMS mouse model** of any type — not knockout, knock-in, transgenic, conditional, or humanised. No MGI, IMPC, KOMP, EuMMCR or IMSR entry.
- **No LGMS cell line.** No Cellosaurus or ATCC entry retrieved. By contrast, a related entity does have one: a "spontaneously immortalised myxofibrosarcoma patient-derived cell line (MF-R 3)" exists and is proposed as a model "for studying the molecular pathogenesis of myxofibrosarcoma and for testing new drugs and therapeutic strategies" — **this is myxofibrosarcoma, a different tumour, and is not a model for LGMS.**
- **No LGMS PDX.** General sarcoma PDX methodology is well developed — PDX models "retain the principal histopathology, biological behaviors, and molecular and genetic characteristics of the original tumor" — but **no LGMS PDX has been reported.** The general literature also notes that **low-grade tumours are disproportionately difficult to engraft**, which is a plausible technical explanation for the absence.
- **No organoid, iPSC, zebrafish, Drosophila, C. elegans or yeast model.**
- **No functional genomics screen** — no DepMap line, no CRISPR or RNAi screen in LGMS.

### 15.2 What exists that is adjacent and usable

1. **USP6/TRE17 xenograft tumorigenesis models** (Quick L, Young R, Henrich IC, Wang X, Asmann YW, Oliveira AM, Chou MM, *Cancer Res* 2016;76(18):5337–47, **PMID 27440725**). These express the **human** USP6 transgene and were used to show that "Inactivation of this pathway by CRISPR-mediated gene editing or pharmacologic means dramatically attenuates tumorigenesis by USP6." Given the 2026 finding that LGMS overexpresses USP6, **this is the most directly relevant existing model system for LGMS mechanism**, though it was built for aneurysmal bone cyst / nodular fasciitis biology.
   - **Pharmacological tool compounds available in this system:** **Momelotinib (CYT387)** — "tumors taken from animals treated with CYT387 simultaneously showed a considerable reduction in size and avascularity"; also **FT385, PR-619** (PMID 40348771). *These have never been tested in LGMS.*
2. **Naturally occurring animal disease** (§14) — **FROMS in cats is the single best available in vivo system**: it is spontaneous, immunocompetent, occurs in an outbred population, and has a defined clinical course and a 12-case characterised series (PMID 20516295). It is an **analogue model of convenience**, not an engineered model.
3. **Generic myofibroblast differentiation systems** — TGF-β1-driven fibroblast-to-myofibroblast conversion in culture reproduces the α-SMA stress-fibre phenotype and is matrix-stiffness-dependent; "The stiff matrix found in 3D cultures using stiff collagen matrix or in vivo in granulation tissue is able to induce full myofibroblast differentiation in concert with growth factor stimulation from TGF-β1." Useful for studying the **differentiated state**, not for studying **transformation**.

### 15.3 Phenotype recapitulation and limitations

**No model recapitulates LGMS.** If one were built, the features it would need to reproduce are: (i) USP6 overexpression **without** rearrangement — the hardest, since no mechanism for it is known; (ii) a **stable** genome with low TMB; (iii) a diffusely infiltrative, muscle-permeating growth front; (iv) an SMA+/calponin+/h-caldesmon− myofibroblastic immunophenotype; (v) an inflammation-rich, PD-L1-high, monocyte-infiltrated microenvironment; (vi) slow growth with late local recurrence and rare metastasis. Features (v) and (vi) rule out immunodeficient xenografts for anything but pure growth studies — **an immunocompetent model would be essential to study the checkpoint-blockade biology that is currently the most promising therapeutic lead.**

### 15.4 Research applications a model would unlock

The three highest-value open questions, each currently unanswerable: **what causes USP6 overexpression in the absence of rearrangement**; **whether the JAK1–STAT3 and Wnt/Frizzled branches are actually operative in LGMS** (which would also test the nuclear-β-catenin-without-CTNNB1-mutation hypothesis in §6.1 step 5); and **whether PD-1 blockade response can be predicted** from the IFN-γ/PD-L1/monocyte signature.

### 15.5 Model databases

MGI, RGD, ZFIN, FlyBase, WormBase, SGD, IMSR, EMMA, MMRRC, Cellosaurus, ATCC, DepMap — **none contains an LGMS-specific resource.**

---

## Summary of Evidence Gaps

Recorded explicitly so that downstream users do not mistake absence of data for absence of phenomenon:

| Domain | Status |
|---|---|
| MONDO term | **Does not exist**; request pending (dismech #19540) |
| ICD-11 code | **Not resolved** this session |
| MeSH descriptor | **Not resolved** this session |
| Orphanet entry | **Does not appear to exist** |
| Incidence/prevalence per 100,000 | **Not computable** from available data |
| Causal gene | **None — correctly recorded as "not recorded"** |
| GWAS / susceptibility loci | None exist |
| Lifestyle, occupational, dietary risk factors | **Unstudied** |
| Protective factors | None identified |
| Gene–environment interaction | **Unstudied** |
| Quality of life instruments | **No LGMS-specific data** |
| Validated prognostic biomarker / model | **None** |
| Proteomics, metabolomics, lipidomics | **None** |
| Single-cell, spatial transcriptomics, CRISPR/RNAi screens | **None** |
| TCGA/ICGC/cBioPortal representation | **Absent** |
| LGMS-specific clinical trial | **None exists anywhere** |
| Model organism (any) | **None exists** |
| OMIA entry | **Not found** despite substantial veterinary literature |
| GO cellular component / most UBERON IDs / NCIT intervention codes | **Named in words; IDs not verified — do not enter without lookup** |

**Two findings deserve to be carried forward as the headline items for this knowledge base entry:** (1) the 2026 Modern Pathology multiomics study (PMID 41966275) is the first molecular characterisation of LGMS and reframes it as a **genomically stable, epigenetically distinct, inflammation-rich, USP6-overexpressing** tumour; and (2) that molecular profile **independently corroborates** the complete response to pembrolizumab reported clinically in 2023 (PMID 37469511), making **immune checkpoint blockade in unresectable or recurrent LGMS** the clearest, best-supported research priority in a disease that currently has no clinical trial of its own.

---

## Sources

**Primary literature (PMID)**
- [PMID 9777985 — Mentzel T, Dry S, Katenkamp D, Fletcher CD. Low-grade myofibroblastic sarcoma: analysis of 18 cases. *Am J Surg Pathol* 1998;22(10):1228–38](https://pubmed.ncbi.nlm.nih.gov/9777985/)
- [PMID 11176071 — Montgomery E, Goldblum JR, Fisher C. Myofibrosarcoma: a clinicopathologic study. *Am J Surg Pathol* 2001;25(2):219–28](https://pubmed.ncbi.nlm.nih.gov/11176071/)
- [PMID 20516295 — Bell CM, Schwarz T, Dubielzig RR. Diagnostic features of feline restrictive orbital myofibroblastic sarcoma. *Vet Pathol* 2011;48(3):742–50](https://pubmed.ncbi.nlm.nih.gov/20516295/)
- [PMID 24132324 — Cai C, Dehner LP, El-Mofty SK. *Virchows Arch* 2013;463:827–836](https://link.springer.com/article/10.1007/s00428-013-1494-1)
- [PMID 27377169 — Chan JY et al. Low-grade myofibroblastic sarcoma: A population-based study. *Laryngoscope* 2017;127:116–121](https://onlinelibrary.wiley.com/doi/10.1002/lary.26146)
- [PMID 27440725 — Quick L et al. Jak1-STAT3 Signals Are Essential Effectors of the USP6/TRE17 Oncogene in Tumorigenesis. *Cancer Res* 2016;76(18):5337–47](https://dx.doi.org/10.1158/0008-5472.CAN-15-2391)
- [PMID 31046697 — Low-grade myofibroblastic sarcoma: clinical and imaging findings. *BMC Med Imaging* 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6498682/)
- [PMID 32607812 — Is there a role for chemotherapy and radiation in LGMS? *Clin Transl Oncol* 2020](https://pubmed.ncbi.nlm.nih.gov/32607812/)
- [PMID 33401376 — LGMS of the Oral Cavity: Three Cases in Children. *Dermatopathology* 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838777/)
- [PMID 34872570 — Surgical treatment and long-term outcomes of LGMS: 15 patients. *World J Surg Oncol* 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8650527/)
- [PMID 35312984 — Jo VY, Demicco EG. WHO 5th Ed Head and Neck Soft Tissue Tumors. *Head Neck Pathol* 2022;16(1):87–100](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018918/)
- [PMID 35698620 — Lin Y et al. Effective Treatment of LGMS with Apatinib. *Pharmgenomics Pers Med* 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9188403)
- [PMID 36959809 — LGMS resembling lymphoma on 18F-FDG PET/CT. *Front Oncol* 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10028173/)
- [PMID 37190242 — Clinical Outcome of LGMS in Japan (JMOG). *Cancers* 2023;15:2314](https://pmc.ncbi.nlm.nih.gov/articles/PMC10137232/)
- [PMID 37469511 — Immunotherapy for LGMS of the pharynx. *Front Immunol* 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10352614/)
- [PMID 37540486 — Giraldo-Roldan D et al. LGMS of the Oral and Maxillofacial Region: 13 Cases. *Head Neck Pathol* 2023;17(3):832–850](https://pmc.ncbi.nlm.nih.gov/articles/PMC10513986/)
- [PMID 37661085 — Radiation-Induced LGMS After Breast-Conserving Surgery. *J Breast Cancer* 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10475708/)
- [PMID 38002641 — Systematic Review of LGMS of the Extremities. *J Clin Med* 2023;12:7027](https://pmc.ncbi.nlm.nih.gov/articles/PMC10672639/)
- [PMID 40348771 — Syed S et al. Physiological roles and therapeutic implications of USP6. *Cell Death Discov* 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12065817/)
- [PMID 40374967 — Oral and Maxillofacial LGMS: A Systematic Review. *Head Neck Pathol* 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12081803/)
- [PMID 40559758 — Canine Hepatic Myofibroblastic Sarcoma. *Vet Sci* 2025;12:521](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197649/)
- [PMID 41394850 — Lang J, Xiong Z. RT followed by anlotinib and toripalimab in relapsed LGMS. *Front Immunol* 2025](https://pubmed.ncbi.nlm.nih.gov/41394850/)
- [PMID 41814291 — Surgical management of spinal LGMS. *BMC Surg* 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13088665/)
- [PMID 41966275 — Yeung MCF et al. LGMS Represents an Epigenetically Distinct Myofibroblastic Tumor With USP6 Upregulation and Stable Genome. *Mod Pathol* 2026;39(6):100998](https://pubmed.ncbi.nlm.nih.gov/41966275/)
- [PMID 42520693 — He LF et al. Systematic literature review on LGMS of the trunk. *Surg Oncol* 2026;68:102501](https://pubmed.ncbi.nlm.nih.gov/42520693/)
- [PMID 42839882 — Hornick JL, Bovée JVMG et al. The 2026 WHO Classification of Tumors of Soft Tissue and Bone: 6th Edition. *Am J Surg Pathol*](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)

**Ontologies, databases and guidelines**
- [EBI OLS4 — NCIT:C49024 Low Grade Myofibroblastic Sarcoma](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C49024)
- [EBI OLS4 — HPO sarcoma terms](https://www.ebi.ac.uk/ols4/api/search?q=sarcoma&ontology=hp&rows=30)
- [EBI OLS4 — CL:0000186 myofibroblast cell](https://www.ebi.ac.uk/ols4/api/search?q=myofibroblast&ontology=cl&rows=15)
- [EBI OLS4 — GO:0036446 myofibroblast differentiation](https://www.ebi.ac.uk/ols4/api/search?q=myofibroblast+differentiation&ontology=go&rows=15)
- [EBI OLS4 — UBERON mandible / skeletal muscle tissue](https://www.ebi.ac.uk/ols4/api/select?q=mandible&ontology=uberon&rows=5)
- [Monarch Initiative dismech issue #19540 — Curate low-grade myofibroblastic sarcoma (no MONDO term)](https://github.com/monarch-initiative/dismech/issues/19540)
- [NCBI E-utilities — PubMed esearch, "low-grade myofibroblastic sarcoma" (144 records)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%22low-grade+myofibroblastic+sarcoma%22&retmax=120&sort=date&retmode=json)
- [ClinicalTrials.gov API — "low-grade myofibroblastic sarcoma"](https://clinicaltrials.gov/api/v2/studies?query.term=%22low-grade%20myofibroblastic%20sarcoma%22)
- [Soft tissue and visceral sarcomas: ESMO–EURACAN–GENTURIS Clinical Practice Guidelines. *Ann Oncol* 2021](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)
- [Orphanet — Soft tissue sarcoma (ORPHA:3394)](https://www.orpha.net/en/disease/detail/3394)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 64 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 35 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 14 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 64 |
| On topic | 35 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

12 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35312984` *(abstract only)*: "has no identified recurrent molecular alterations"
  - Text part not found as substring: 'has no identified recurrent molecular alterations' (note: only abstract available for PMID:35312984, full text may contain this excerpt)
- `PMID:40348771` *(abstract only)*: "stabilizes the Frizzled receptor and directly deubiquitinates it, activating the **Wnt** pathway"
  - closest text in source: "USP6 is pivotal in signaling pathways, including NF-κB, JAK-STAT, and Wnt, which are fundamental for maintaining cellular homeostasis and mediating stress responses"
- `PMID:9777985` *(abstract only)*: "soft tissue, bone, and lung"
  - closest text in source: "Eight soft-tissue cases involved skeletal muscle, three cases were located in perifascial tissues, and two arose in subcutaneous tissue"
- `PMID:31046697` *(abstract only)*: "primarily to lungs and bones"
  - closest text in source: "RESULTS: X-Ray and CT scan: Five cases developed LGMS in bones, including 3 cases in the distal femur, 1 in the right shoulder blade, and another 1 in the right inferior ramus"
- `PMID:41814291` *(abstract only)*: "lung, spine, abdominal cavity"
  - Text part not found as substring: 'lung, spine, abdominal cavity' (note: only abstract available for PMID:41814291, full text may contain this excerpt)
- `PMID:37540486`: "lungs, skull base, left humerus"
  - closest text in source: "Metastases were reported in four patients, occurring in the lungs [10], skull base [13], left humerus [15], and another non-specified location (multiple metastases) [19]"
- `PMID:36959809` *(abstract only)*: "showed involvement on one side only"
  - Text part not found as substring: 'showed involvement on one side only' (note: only abstract available for PMID:36959809, full text may contain this excerpt)
- `PMID:24132324` *(abstract only)*: "differentiated from the more indolent low-grade myofibroblastic sarcoma"
  - closest text in source: "A substantial subset of previously reported myofibroblastic sarcomas (MFS), particularly in the head and neck region, are associated with appreciable tumor-associated morbidity and mortality and should be differentiated from the more indolent LGMFS"
- `PMID:40374967`: "though these designations lack WHO classification recognition"
  - closest text in source: "There is potential for future revisions in the classification of this tumor, as reports suggest high rates of recurrence and metastasis, along with aggressive behavior in some cases"
- `PMID:42520693` *(abstract only)*: "**long-term follow-up is recommended due to late recurrence risk**"
  - closest text in source: "Prolonged long-term regular follow-up is recommended for all patients, considering the risk of late recurrence."
- `PMID:35312984` *(abstract only)*: "low-grade myofibroblastic sarcoma shows increased cellularity and cytologic atypia relative to desmoid fibromatosis"
  - Text part not found as substring: 'low-grade myofibroblastic sarcoma shows increased cellularity and cytologic atypia relative to desmoid fibromatosis' (note: only abstract available for PMID:35312984, full text may contain this excerpt)
- `PMID:41966275` *(abstract only)*: "supports recognizing LGMS as a standalone diagnostic entity"
  - closest text in source: "They support its recognition as a standalone entity, facilitate integration into methylation-based sarcoma classifiers for improved diagnostic precision, and nominate USP6-associated pathways and immune checkpoint blockade as promising therapeutic strategies for recurrent or unresectable disease."
- `PMID:41814291` *(abstract only)*: "Ki-67 level after revision surgery was higher than that after primary surgery (30–70% vs. 5–40%), suggesting that Ki-67 may be positively correlated with the recurrence or metastasis of spinal LGMS"
  - closest text in source: "The aim of this study was to gain a better understanding of the distinctive features of spinal LGMS and explore its treatment options through retrospective analysis of 7 consecutive patients with spinal LGMS in the context of a literature review"
- `PMID:31046697` *(abstract only)*: "no recurrence or metastasis within 12-year follow-up"
  - Text part not found as substring: 'no recurrence or metastasis within 12-year follow-up' (note: only abstract available for PMID:31046697, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35312984` (9 mentions) - Update from the 5th Edition of the World Health Organization Classification of Head and Neck Tumors: Soft Tissue Tumors.
  - shared terms: tissue, soft
- `PMC:PMC9018918` (1 mention) - Update from the 5th Edition of the World Health Organization Classification of Head and Neck Tumors: Soft Tissue Tumors.
  - shared terms: tissue, soft

Weighed against this report's own most characteristic terms: `lgms`, `myofibroblastic`, `tumour`, `sarcoma`, `serie`, `disease`, `usp6`, `tissue`, `oral`, `cell`, `year`, `gene`, `low-grade`, `molecular`, `bone`, `spinal`, `negative`, `soft`, `inflammatory`, `maxillofacial`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s12105-023-01577-3`: "Low-grade myofibroblastic sarcoma (LGMS) represents an atypical tumor composed of myofibroblasts with a variety of histological patterns and with a high tendency to local recurrence and a low probability of distant metastases"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.modpat.2026.100998`: "a rare, indolent mesenchymal neoplasm exhibiting myofibroblastic differentiation, with a propensity for local recurrence"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

18 of 23 terms resolved to a current term; the rest could not be looked up either way.
