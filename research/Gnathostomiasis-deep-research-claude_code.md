---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T01:57:01.487963'
end_time: '2026-11-30T02:00:10.405927'
duration_seconds: 188.92
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Gnathostomiasis
  mondo_id: MONDO:0005776
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: not recorded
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
  web_search_requests: 14
  num_turns: 20
  total_cost_usd: 0.9625275000000001
  session_id: 1c193c2a-48dd-490c-9883-9012c0e120be
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 19
  retrieval_calls: 15
  assistant_text_blocks: 2
citation_count: 37
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 7
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:37719690
  - PMC:PMC10502356
  relevance_assessed: 13
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0005776
    reported_labels:
    - MONDO
    ontology_label: gnathomiasis
  - term_id: DOID:11379
    reported_labels:
    - Disease Ontology
    ontology_label: gnathomiasis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Gnathostomiasis
- **MONDO ID:** MONDO:0005776 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Gnathostomiasis** covering all of the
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

Let me write the script with Write tool.

I have enough sources and am writing the report now.

# Gnathostomiasis (MONDO:0005776): Disease Characteristics Research Report

**How this report was scoped and its limits:**
- **Which disease.** MONDO:0005776 is gnathostomiasis, a foodborne parasitic infection caused by nematodes of the genus *Gnathostoma*. It is **not a genetic disease**, and **no human causal gene exists** ("causal gene: not recorded" is correct). The NIH GARD record maps this disease to MONDO:0005776 ([GARD](https://rarediseases.info.nih.gov/assets/singles/9286.json)).
- **No direct PubMed access.** My PubMed E-utilities queries were blocked in this session. All evidence below comes from web search results, so I quote only short abstract or summary text that came back in those results.
- **PMIDs.** I give a PMID only where one turned up in a retrieved record. Otherwise I cite a PMC ID, DOI or URL.
- **Ontology IDs.** HPO, GO, CL, UBERON, CHEBI and NCIT terms are given as **labels only**. I did not retrieve their identifiers, so each should be looked up before it goes into the database.
- **Evidence base.** Almost all clinical evidence is case reports, case series and small open-label trials. There are no large RCTs, GWAS or omics studies of human disease.

---

## 1. Disease Information

**Overview.** Gnathostomiasis is "a foodborne zoonotic nematode infection" ([Frey et al., PLoS NTD 2026;20(7):e0014546](https://researchonline.jcu.edu.au/94532/)).
- People are infected when they eat raw or undercooked flesh containing advanced third-stage larvae (AL3).
- Humans are accidental, dead-end hosts. The larvae do not mature into adults but wander through tissues as a larva migrans ([CDC About](https://www.cdc.gov/gnathostoma/about/index.html); [CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html)).
- Disease ranges from intermittent migratory subcutaneous swellings (the most common form) to visceral, ocular and potentially fatal central nervous system (CNS) disease.

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0005776 | [GARD](https://rarediseases.info.nih.gov/assets/singles/9286.json) |
| Disease Ontology | DOID:11379 | [DO](https://disease-ontology.org/term/DOID:11379) |
| ICD-10 / ICD-10-CM | B83.1 | [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/b83-1); [AAPC](https://www.aapc.com/codes/icd-10-codes/B83.1) |
| ICD-11 | 1F67 | [CISMeF](https://www.cismef.org/page/detail/en/ICD11_CA_263366843) |
| MeSH | D058429 | DO cross-reference; GARD |
| Orphanet | none (GARD lists it as null) | [GARD](https://rarediseases.info.nih.gov/assets/singles/9286.json) |
| OMIM | not applicable (not a Mendelian disease) | — |

**Synonyms:** gnathostomosis; "wandering swelling" (ICD-11 synonym, [CISMeF](https://www.cismef.org/page/detail/en/ICD11_CA_263366843)); neurognathostomiasis for the CNS form ([Katchanov et al., EID 2011, PMID 21762569](https://wwwnc.cdc.gov/eid/article/17/7/10-1433)). Regional names such as "Yangtze edema", "Shanghai rheumatism", "tuao chid" and "migratory panniculitis" are traditional but were not confirmed in retrieved sources.

**Data source type:** aggregated disease-level resources (CDC, ICD and ontology entries) plus a literature built almost entirely of individual case reports and case series. A 2026 systematic review pooled published individual cases ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)).

---

## 2. Etiology

**Cause.** The disease is caused by infection with *Gnathostoma* larvae (Nematoda: Spirurida: Gnathostomatidae). "Among the 12 species in the genus, at least five, *G. binucleatum, G. doloresi, G. hispidum, G. nipponicum* and *G. spinigerum*, cause human disease" ([Liu et al., Parasit Vectors 2020;13:616, PMID 33298141](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724840)).
- *G. spinigerum* predominates in Asia.
- *G. binucleatum* predominates in Latin America. CDC calls it "the only zoonotic species in the Americas" and notes that Latin American cases historically attributed to *G. spinigerum* "were most likely caused by *G. binucleatum*" ([CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html)).

**Environmental and behavioural risk factors**
- **Raw or undercooked freshwater fish.** This was the most common exposure in the 2026 systematic review, at 70.7% of cases ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)). CDC says most cases come from endemic regions "in which raw fish dishes (e.g., sushi, ceviche) are popular, particularly in Japan, Thailand, Vietnam, and Mexico" ([CDC About](https://www.cdc.gov/gnathostoma/about/index.html)).
- **Raw or undercooked eels, frogs, birds, reptiles and other second-intermediate or paratenic hosts** ([CDC About](https://www.cdc.gov/gnathostoma/about/index.html)).
- **Ceviche.** "Marinating freshwater fish in lime juice, like when making ceviche, does not kill the parasite" ([CDC](https://www.cdc.gov/gnathostoma/about/index.html)). In Acapulco, larvae were found in commonly eaten fish, and investigators linked cases to ceviche ([EID 1999;5(2)](https://wwwnc.cdc.gov/eid/article/5/2/99-0211)).
- **Travel to endemic areas.** The disease is "being seen with increasing frequency in countries where it is not endemic and should be regarded as another emerging imported disease" ([Herman & Chiodini, Clin Microbiol Rev 2009;22:484–492, PMID 19597010](https://www.qxmd.com/r/19597010)). In British tourists returning from Botswana, "travel to Africa should now be considered a risk factor" ([Herman et al., EID 2009;15(4)](https://wwwnc.cdc.gov/eid/article/15/4/08-1646)).
- **Contaminated water.** Whether drinking water containing infected copepods can infect people "is not clear" ([CDC](https://www.cdc.gov/gnathostoma/about/index.html)).

**Genetic risk and protective factors:** none reported. I found no GWAS, ClinVar or susceptibility-locus data.

**Protective factors:** thorough cooking and freezing of fish (see Section 13), and avoiding raw freshwater fish and other flesh in endemic areas.

**Gene–environment interactions:** none described.

---

## 3. Phenotypes

The 2026 systematic review found that clinical manifestations "are predominantly larva migrans syndromes, including cutaneous involvement (83.6% of cases)" ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)).

| Phenotype | Type | Onset and course | Frequency | Suggested HPO label |
|---|---|---|---|---|
| Intermittent migratory subcutaneous swelling (panniculitis) | sign | episodic and relapsing over months to years | most common (cutaneous 83.6%) | Subcutaneous nodule; Panniculitis; Edema |
| Creeping eruption (cutaneous larva migrans–like track) | sign | episodic | common | Pruritus; Skin rash |
| Peripheral blood eosinophilia | laboratory | early, often fluctuating | common; used as a diagnostic criterion ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)) | Eosinophilia |
| Early non-specific symptoms (fever, malaise, nausea, epigastric pain after ingestion) | symptom | acute, within days | variable | Fever; Abdominal pain; Nausea |
| Radicular pain, then para- or quadriparesis (myeloradiculitis) | sign/symptom | acute and severe | the leading neurological syndrome | Radicular pain; Paraparesis; Urinary retention |
| Myeloencephalitis or cerebral involvement | sign | acute, severe | 140/248 (55%) of neuro cases ([Katchanov 2011, PMID 21762569](https://wwwnc.cdc.gov/eid/article/17/7/10-1433-t1)) | Encephalitis; Myelitis |
| Eosinophilic meningitis / CSF eosinophilic pleocytosis | laboratory/sign | acute | key CNS feature; CSF eosinophils >10% "highly suggestive" ([Schmutzhard et al. 1988, PMID 3351533](https://pmc.ncbi.nlm.nih.gov/articles/PMC1032717)) | Eosinophilic meningitis; CSF pleocytosis |
| Subarachnoid or intracerebral hemorrhage | sign | acute, life-threatening | reported in the main neuro syndromes ([PMID 3351533](https://pmc.ncbi.nlm.nih.gov/articles/PMC1032717)) | Subarachnoid hemorrhage; Intracerebral hemorrhage |
| Ocular disease (anterior uveitis, intraocular larva, iris holes, subretinal tracks or hemorrhage) | sign | acute or subacute | 73 cases in one review, plus 10 more after 2010 ([PMC5637603](https://pmc.ncbi.nlm.nih.gov/articles/PMC5637603)) | Anterior uveitis; Visual impairment |
| Visceral involvement (lung, gastrointestinal, genitourinary) | sign | variable | less common | Pleural effusion; Hematuria |

**Severity:** variable. Cutaneous disease causes recurrent morbidity and is rarely life-threatening. Neurological disease carries "high rates of illness and death" ([Katchanov 2011](https://wwwnc.cdc.gov/eid/article/17/7/10-1433)).

**Age of onset:** any age; depends on exposure rather than genetics.

**Quality of life:** no EQ-5D, SF-36 or other instrument data were found. The impact is inferred from recurrent painful swellings over months to years and from permanent neurological deficits after myelitis.

---

## 4. Genetic / Molecular Information

**Human causal genes, pathogenic variants, modifier genes, epigenetics and chromosomal abnormalities: none.** None of these apply to an infectious disease.

**Parasite molecular data**
- A proteomic study of AL3 excretory–secretory (ES) products found that the most common proteases were "zinc metalloproteinase nas-14, matrix metalloproteinase-like protein, and cathepsin B-like cysteine proteinase 6", along with abundant protease inhibitors ([Transcriptome and ES proteome of AL3, PMC6550564](https://pmc.ncbi.nlm.nih.gov/articles/PMC6550564/)).
- Matrix metalloproteinases (MMPs) are described as enzymes "secreted for degrading extracellular matrix molecules of host tissues" ([PMC3748490](https://pmc.ncbi.nlm.nih.gov/articles/PMC3748490)).
- Species identification relies on molecular markers (see the *G. binucleatum* reattribution in Section 2, [CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html)).

---

## 5. Environmental Information

**Infectious agents and hosts in the life cycle** ([CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html); [CDC About](https://www.cdc.gov/gnathostoma/about/index.html)):
- **Definitive hosts.** Adult worms live in "a tumor-like mass in the stomach wall of carnivorous mammals", including dogs, cats, raccoons, opossums, big cats, pigs, wild boar and weasels. Eggs are passed in stool and hatch in fresh water.
- **First intermediate host.** Freshwater copepods (*Cyclops*) eat the L1 larvae, which then moult twice into early L3.
- **Second intermediate hosts.** Fish and amphibians that eat copepods.
- **Paratenic hosts.** Snakes, birds and other animals that eat second intermediate hosts. Here "the AL3 do not develop further but remain infective".
- **Humans.** Accidental hosts infected by eating AL3 in raw flesh.

**Species and their NCBI Taxonomy IDs:** *G. spinigerum*, *G. binucleatum*, *G. hispidum*, *G. doloresi*, *G. nipponicum* ([PMID 33298141](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724840)). The NCBI Taxonomy IDs were not retrieved.

**Lifestyle factors:** the dominant factor is eating raw or undercooked fish and other flesh (sushi, sashimi, ceviche, *som fak*, and similar dishes). No toxin or occupational exposures are known.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. **Ingestion** of raw or undercooked flesh containing encysted AL3 **leads to** release of the larvae in the stomach.
2. **Larvae penetrate the gastric or intestinal wall** using their cephalic hooklets and secreted proteases. This **results in** early epigastric pain, nausea and fever in the first days. The role of proteases is *inferred* from ES proteome data ([PMC6550564](https://pmc.ncbi.nlm.nih.gov/articles/PMC6550564/)) and has not been shown directly in humans.
3. **Larvae migrate through the liver, peritoneum and muscle**, because humans do not support development to the adult stage ([CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html)). This **leads to** prolonged wandering through tissue, potentially lasting years.
4. **Mechanical tunnelling plus proteolytic breakdown of extracellular matrix** (MMP-like enzymes, metalloproteinases and cathepsins) **causes** haemorrhagic, necrotic tracks. The proteolysis step is *inferred*.
5. **Parasite antigens drive a type-2 immune response** (IgE and IgG antibodies, eosinophil recruitment). This **results in** blood eosinophilia and tissue eosinophilic infiltrates, and the antibody response is the basis for 24-kDa immunoblot diagnosis ([PMC2946771](https://pmc.ncbi.nlm.nih.gov/articles/PMC2946771)).
6. **The branch point is where the larvae migrate:**
   - **6a. Subcutaneous tissue:** episodic local inflammation and oedema, seen as intermittent migratory swellings or creeping eruption (83.6% of cases).
   - **6b. Along nerve roots into the spinal cord and brain:** necrotic tracts surrounded by inflammation, or subarachnoid haemorrhage ([Merck Manual](https://www.merckmanuals.com/professional/neurologic-disorders/brain-infections/helminthic-brain-infections)). Clinically this produces radicular pain, then myelitis with paraparesis, encephalitis, intracerebral or subarachnoid haemorrhage, and eosinophilic meningitis ([PMID 3351533](https://pmc.ncbi.nlm.nih.gov/articles/PMC1032717); [PMID 21762569](https://wwwnc.cdc.gov/eid/article/17/7/10-1433)).
   - **6c. The eye:** anterior uveitis, iris holes and subretinal tracks, which can lead to vision loss ([PMC5637603](https://pmc.ncbi.nlm.nih.gov/articles/PMC5637603)).
   - **6d. Viscera (lung, gastrointestinal, genitourinary tract):** organ-specific inflammation.
7. **The larva can survive in the host for a long time**, possibly helped by immune modulation. ES antigens alter monocyte function in vitro (abstract not retrieved), and infected mice show reversible immunodepression that "was abolished by anthelmintic (ivermectin) treatment" ([Saksirisampant et al.](https://ir.swu.ac.th/entities/publication/f22406db-70a0-4819-a7b1-cfecff92abf1)). Both are model or in vitro findings. Clinically this shows up as relapses, recorded up to 26 months after treatment ([CDC HCP](https://www.cdc.gov/parasites/gnathostoma/health_professionals/index.html)).

### Checklist detail
- **Immune involvement:** a type-2 (Th2) response with eosinophils, IgE and IgG. Eosinophil degranulation probably adds to tissue damage, but this was *not directly shown* in retrieved sources.
- **Tissue damage:** mechanical tunnelling, haemorrhage, necrosis and eosinophilic inflammation. MRI shows "haemorrhagic tracts or intracranial haemorrhage" ([MJA 2021](https://www.mja.com.au/journal/2021/215/4/cerebral-gnathostomiasis)). Spinal cord imaging shows swelling, multisegment T2 hyperintensity and mild to moderate gadolinium enhancement ([EID table](https://wwwnc.cdc.gov/eid/article/17/7/10-1433-t2)).
- **Host molecular pathways, metabolomics, single-cell and spatial studies:** no human data found.
- **Parasite omics:** the AL3 transcriptome and ES proteome are published ([PMC6550564](https://pmc.ncbi.nlm.nih.gov/articles/PMC6550564/)).

**Suggested GO process labels:** eosinophil migration; type 2 immune response; immunoglobulin E production; inflammatory response; extracellular matrix disassembly (parasite-driven).

**Suggested CL cell-type labels:** eosinophil; mast cell; CD4-positive T-helper 2 cell; monocyte; neuron and oligodendrocyte (damaged in CNS disease).

---

## 7. Anatomical Structures Affected

- **Primary sites:** subcutaneous tissue and skin (UBERON labels: subcutaneous tissue; skin of body).
- **Secondary or severe sites:**
  - Spinal cord, nerve roots, brain and meninges (nervous system)
  - Eye: anterior segment, iris, vitreous body, retina
  - Lung and pleura; liver; gastrointestinal tract; genitourinary tract
- **Body systems:** integumentary, nervous, visual, respiratory, digestive.
- **Tissue and cell level:** connective and adipose tissue (panniculitis); nervous tissue (necrotic tracts); eosinophil-rich infiltrates.
- **Subcellular level:** not applicable or not studied (GO cellular component: extracellular matrix as the target of parasite proteases).
- **Lateralization:**
  - Cutaneous lesions are usually single and migratory.
  - Ocular disease is typically unilateral; case reports describe one affected eye ([PMC5637603](https://pmc.ncbi.nlm.nih.gov/articles/PMC5637603); [PMC3403776](https://pmc.ncbi.nlm.nih.gov/articles/PMC3403776)).
  - Radiculomyelitis can be asymmetric. This comes from case literature and is not quantified.

---

## 8. Temporal Development

- **Onset:** acquired at any age; the exposure is dietary.
  - Early systemic symptoms appear within days of eating infected flesh.
  - Cutaneous swellings often appear weeks later.
  - Exact incubation figures were not retrieved.
- **Course:**
  - Cutaneous disease is episodic and relapsing. Swellings come and go over months to years.
  - CNS disease is acute and rapidly progressive: radicular pain, then paralysis or altered consciousness.
- **Remission:**
  - Spontaneous remission can happen when the larva dies.
  - Treatment-induced remission is common, but relapses occur "up to 26 months after initial therapy" ([CDC HCP](https://www.cdc.gov/parasites/gnathostoma/health_professionals/index.html)).
- **Critical window:**
  - Prevention happens at the point of food preparation.
  - Early treatment of cutaneous disease is intended to stop later visceral or CNS migration. That benefit is *inferred*, not proven.

---

## 9. Inheritance and Population

**Inheritance, penetrance, anticipation, founder effects and carrier frequency:** not applicable. This is a non-genetic infectious disease.

**Epidemiology**
- **Global count.** "Approximately 5000 cases of human gnathostomiasis have been reported worldwide, mainly from endemic areas in Japan and China, Thailand and other parts of Southeast Asia, Mexico, and Colombia and Peru in South America" ([PMID 33298141](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724840)).
- **Mexico.** More than 1,500 cases were reported across Nayarit, Sinaloa, Oaxaca, Guerrero, Veracruz and Tamaulipas ([EID 2000;6(4)](https://wwwnc.cdc.gov/eid/article/6/4/00-0424)). In Acapulco, 98 cases were identified in 1993–1997 ([EID 1999](https://wwwnc.cdc.gov/eid/article/5/2/99-0211)).
- **Neurological cases.** These are concentrated in Thailand: 241 of 248 reviewed cases ([PMID 21762569](https://wwwnc.cdc.gov/eid/article/17/7/10-1433)).
- **Imported cases** are rising in travellers ([PMID 19597010](https://www.qxmd.com/r/19597010)). Locally acquired cases have also been reported in several non-endemic countries ([PMID 33298141](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724840)).
- **Prevalence and incidence:** no population rates per 100,000 were found, and no GBD estimate exists.
- **Sex ratio:** no robust overall figure. Ocular reviews disagree: one reports a male-to-female ratio of about 6:4, another a female preponderance ([ocular review results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5637603)).
- **Age distribution:** mainly adults (exposure-driven). Not quantified in retrieved sources.

---

## 10. Diagnostics

**Diagnosis in practice** rests on exposure history (raw fish in 70.7% of cases), eosinophilia, positive serology and, when feasible, histopathology ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)). "A definitive diagnosis is still challenging because it is difficult to isolate larvae for parasitological confirmation" ([Nogrado et al. 2023, PMID 37719690](https://pmc.ncbi.nlm.nih.gov/articles/PMC10502356)).

**Definitive diagnosis:** recovering and identifying a larva from skin, eye or tissue, by morphology (cephalic bulb with rows of hooklets, cuticular spines) or by molecular methods ([CDC DPDx](https://www.cdc.gov/dpdx/gnathostomiasis/index.html)).

**Serology**
- **24-kDa band immunoblot.** This is the reference test.
  - An early study found that the 24k component reacted with all parasitologically proven patients and no healthy controls, but with one patient who had another parasitic infection ([Mahidol repository](https://repository.li.mahidol.ac.th/entities/publication/b55f53f2-f62a-4a86-85ca-7d9b506b14b0/full)).
  - In neurognathostomiasis (n=12), the 24-kDa band had 91.7% sensitivity and 100% specificity, and the 21-kDa band 83.3% sensitivity. Using either band gave 100% ([Intapan et al. 2010, PMC2946771](https://pmc.ncbi.nlm.nih.gov/articles/PMC2946771)).
  - Drawbacks: the test is "labour-intensive and time-consuming" and needs specialist laboratories.
- **Recombinant immunochromatographic test.** 93.75% sensitivity and 97.01% specificity, with cross-reactivity against cysticercosis, fascioliasis, paragonimiasis and angiostrongyliasis sera ([Parasit Vectors 2016](https://link.springer.com/10.1186/s13071-016-1294-y)).
- **Recombinant MMP-like protein immunoblot.** 100% sensitivity and 94.7% specificity ([PMC3748490](https://pmc.ncbi.nlm.nih.gov/articles/PMC3748490)).

**Other laboratory tests:** complete blood count with eosinophil count; CSF analysis (eosinophils >10% are suggestive, often with xanthochromic or bloody CSF) ([PMID 3351533](https://pmc.ncbi.nlm.nih.gov/articles/PMC1032717)).

**Imaging:** MRI of the brain and spine. Typical findings are haemorrhagic tracks, diffuse poorly defined T2-hyperintense lesions, nodular enhancement, and cord swelling with multisegment T2 signal ([Sawanyawisuth et al., AJNR 2004;25:446](https://www.ajnr.org/content/25/3/446); [EID 2011 table](https://wwwnc.cdc.gov/eid/article/17/7/10-1433-t2)). Ophthalmological examination for ocular disease.

**Biopsy and histopathology:** eosinophilic panniculitis; a larval section is diagnostic when present.

**Genetic testing of the host (WES, WGS, panels, CMA and similar): not applicable.**

**Differential diagnosis**
- **Angiostrongyliasis** (*A. cantonensis*): eosinophilic meningitis without haemorrhage. Gnathostomiasis tends to cause radiculomyelitis and haemorrhage.
- **Other conditions to rule out:**
  - Sparganosis, cysticercosis, paragonimiasis, fascioliasis and toxocariasis (also sources of serologic cross-reactivity)
  - Hookworm cutaneous larva migrans
  - Loiasis (Calabar swellings)
  - Strongyloidiasis
  - Non-infectious panniculitis and angioedema

**Screening:** no screening programme exists.

---

## 11. Outcome / Prognosis

- **Mortality**
  - Cutaneous disease rarely causes death.
  - Neurognathostomiasis has "high rates of illness and death" ([PMID 21762569](https://wwwnc.cdc.gov/eid/article/17/7/10-1433)). The exact case-fatality rate was not retrieved; the older Thai literature commonly cites roughly 8–25%, which is *not verified here*.
  - The 2026 systematic review reports a "potential case-fatality rate (33.9%)". That figure appears to be its denominator-specific estimate for severe or CNS disease and should be checked in the full text ([Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)).
- **Morbidity:** recurrent swellings over months to years. Permanent paraplegia, neurological sequelae or vision loss can follow CNS or ocular disease.
- **Recovery:** good for cutaneous disease with treatment, though relapse is common. Variable and often incomplete for CNS disease.
- **Prognostic factors:** neurological or ocular involvement and haemorrhage. No formal prognostic models or biomarkers exist.
- **Quality-of-life data:** none found.

---

## 12. Treatment

**Drug treatment.** "There are only two effective chemotherapeutics for human gnathostomiasis i.e. albendazole and ivermectin; relapse is managed by drug combination or extension of treatment duration" ([PMID 37719690](https://pmc.ncbi.nlm.nih.gov/articles/PMC10502356)).

| Drug (NCIT label) | Class / mechanism | Regimen | Evidence |
|---|---|---|---|
| Albendazole | benzimidazole; inhibits β-tubulin polymerisation | 400 mg once or twice daily for 21 days ([CDC HCP](https://www.cdc.gov/parasites/gnathostoma/health_professionals/index.html)) | Cure >90% at 6 months, but falls with longer follow-up ([CDC Clinical Care](https://cdc.gov/gnathostoma/hcp/clinical-care/index.html)). May provoke "outward migration of larvae" |
| Ivermectin | macrocyclic lactone; glutamate-gated chloride channel agonist | 200 µg/kg daily for 1–2 days | Cure 76–95.2% ([CDC](https://cdc.gov/gnathostoma/hcp/clinical-care/index.html)). May cause a temporary flare of skin symptoms |
| Albendazole + ivermectin | combination | — | Success 86.7%, versus albendazole alone 73.5% and ivermectin alone 56.7% (pooled case data, [Frey 2026](https://researchonline.jcu.edu.au/94532/7/94532.pdf)) |

**Key trials (all small and open-label)**
- **Nontasut et al. 2000** (Bangkok; ivermectin n=21, albendazole n=49): ivermectin was "an effective drug… had mild side-effects and was more convenient" ([SEAJTMPH 2000;31(2)](https://www.tm.mahidol.ac.th/seameo/2000_31_2/29-2490.pdf)).
- **Nontasut et al. 2005** (ivermectin 0.2 mg/kg for 2 days, n=15, versus albendazole, n=14): cure rates 100% versus 78.5%; "the difference was not statistically significant" (p=0.0996) ([SEAJTMPH 2005;36(3)](https://www.tm.mahidol.ac.th/seameo/2005_36_3/18-3539.pdf)).
- **Kraivichian et al.** (AJTMH 71(5):623): randomised open comparison of a single dose of ivermectin 200 µg/kg versus albendazole 400 mg/day for 21 days in cutaneous disease ([AJTMH](https://ajtmh.org/view/journals/tpmd/71/5/article-p623.xml)). I did not retrieve its results.

**CNS and ocular disease:** CDC says "it is not possible to give recommendations for the treatment of CNS or ocular disease other than to provide supportive care" ([CDC Clinical Care](https://cdc.gov/gnathostoma/hcp/clinical-care/index.html)). Corticosteroids are commonly used, but I retrieved no evidence for them.

**Surgery:** surgical removal of an accessible larva is curative. Examples include excision of subcutaneous larvae and surgical extraction of a live intravitreal larva ([PMC3403776](https://pmc.ncbi.nlm.nih.gov/articles/PMC3403776)). NCIT labels: surgical excision; vitrectomy.

**Supportive care:** pain control; neurological rehabilitation after myelitis (physiotherapy). No specific studies were found.

**Not applicable:** pharmacogenomics, gene, cell or RNA therapies, and immunotherapy. No registered NCT trials were identified.

**Treatment strategy:**
1. Confirm exposure, eosinophilia and serology.
2. Start albendazole for 21 days or ivermectin for 1–2 days.
3. Follow up for at least 1–2 years because of late relapse.
4. Re-treat, extend treatment or combine drugs if disease relapses.

---

## 13. Prevention

- **Primary prevention:**
  - Avoid raw or undercooked freshwater fish, eels, frogs, poultry, snakes and other potential hosts in endemic areas.
  - Do not rely on marinating in lime or citrus juice, which does not kill larvae ([CDC](https://www.cdc.gov/gnathostoma/about/index.html)).
  - Cook fish thoroughly or freeze it. Exact freezing parameters were not retrieved.
- **Vaccine:** none.
- **Prophylaxis:** none established.
- **Secondary prevention:** clinicians should recognise migratory swellings with eosinophilia in returning travellers ([PMID 19597010](https://www.qxmd.com/r/19597010)) and treat early.
- **Tertiary prevention:** prolonged follow-up and re-treatment for relapse.
- **Public health:** food-safety education in Thailand, Mexico and other endemic areas, and pre-travel advice. Controlling infection in dogs and cats near fish ponds is plausible but not evaluated in retrieved sources.
- **Genetic counselling or screening:** not applicable.

---

## 14. Other Species / Natural Disease

- **Natural definitive hosts:**
  - Domestic cats and dogs, wild felids, raccoons, opossums, pigs, wild boar and weasels ([CDC](https://www.cdc.gov/gnathostoma/about/index.html)).
  - Infected animals carry gastric-wall tumours containing adult worms. Veterinary relevance mostly involves gastric lesions in cats and dogs (*G. spinigerum*) and in pigs and wild boar (*G. hispidum* and *G. doloresi*); the swine-host assignment is from general knowledge and was not confirmed in retrieved text.
- **Intermediate and paratenic hosts:** copepods, fish, amphibians, reptiles and birds.
- **Zoonotic potential:** high. Gnathostomiasis is a foodborne zoonosis, and humans are dead-end hosts.
- **Comparative pathology:** in definitive hosts the larvae reach adulthood in the stomach. In humans and other paratenic hosts they migrate without maturing.
- **Not applicable:** orthologous genes, VBO breeds, OMIA entries.

---

## 15. Model Organisms

- **Mice (experimental AL3 infection):**
  - Used to study larval migration and eosinophilia (Saksirisampant et al. 2012) and reversible immunodepression abolished by ivermectin ([SWU repository](https://ir.swu.ac.th/entities/publication/f22406db-70a0-4819-a7b1-cfecff92abf1)).
  - Used to test drug effects: albendazole in mice (Maleewong et al. 1992, [Mahidol](https://repository.li.mahidol.ac.th/handle/123456789/22295)) and single-dose ivermectin 0.4 mg/kg ([Chula thesis](https://cuir.car.chula.ac.th/bitstream/123456789/7229/1/sunida.pdf)).
  - The full results of these studies were not retrieved.
- **Rabbits:** ivermectin efficacy against AL3, given as a single 0.2 mg/kg subcutaneous dose four weeks after infection (Anantaphruti et al.).
- **In vitro:**
  - Albendazole effects on AL3 ultrastructure (Arunyanart et al.)
  - Effects of ES antigens on human monocytes
  - Parasite transcriptome and ES proteome ([PMC6550564](https://pmc.ncbi.nlm.nih.gov/articles/PMC6550564/))
- **How well models reproduce human disease:** rodents act as paratenic hosts, so they reproduce larval migration, eosinophilia and the drug response. Reproducible CNS disease models were not documented in retrieved sources.
- **Genetic (knockout or transgenic) models:** not applicable. There are no MGI, IMPC or other database entries.

---

## Key references

| Source | Identifier | Evidence type |
|---|---|---|
| Liu GH et al., Parasit Vectors 2020;13:616 | PMID 33298141 | review |
| Nogrado K et al., Food Waterborne Parasitol 2023 | PMID 37719690 | review |
| Herman JS, Chiodini PL, Clin Microbiol Rev 2009;22:484 | PMID 19597010 | review |
| Katchanov J et al., Emerg Infect Dis 2011;17:1174 | PMID 21762569 | review of 248 human cases |
| Schmutzhard E et al., J Neurol Neurosurg Psychiatry 1988 | PMID 3351533 | human case series |
| Frey S et al., PLoS NTD 2026;20(7):e0014546 | PMID not retrieved | systematic review |
| Intapan PM et al. 2010 | PMC2946771 | diagnostic study (human sera) |
| Sawanyawisuth K et al., AJNR 2004;25:446 | PMID not retrieved | imaging case series |
| Nontasut P et al., SEAJTMPH 2000; 2005 | PMIDs not retrieved | open-label clinical trials |
| CDC DPDx and CDC Clinical Care pages | URLs above | guidance |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 13 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37719690`: "A definitive diagnosis is still challenging because it is difficult to isolate larvae for parasitological confirmation"
  - closest text in source: "Even now, a definitive diagnosis of gnathostomiasis is still challenging because it is difficult to isolate larvae for parasitological confirmation"
- `PMC:PMC10502356`: "A definitive diagnosis is still challenging because it is difficult to isolate larvae for parasitological confirmation"
  - closest text in source: "Even now, a definitive diagnosis of gnathostomiasis is still challenging because it is difficult to isolate larvae for parasitological confirmation"
- `PMID:37719690`: "There are only two effective chemotherapeutics for human gnathostomiasis i.e. albendazole and ivermectin; relapse is managed by drug combination or extension of treatment duration"
  - closest text in source: "Currently, the chemotherapeutics effective against human gnathostomiasis are albendazole and/or ivermectin in combination with corticosteroids but they do not guarantee a cure rate of 100% and occasionally have recorded relapses ( Waikagul and Camacho, 2007 ; Liu et al., 2020 )"
- `PMC:PMC10502356`: "There are only two effective chemotherapeutics for human gnathostomiasis i.e. albendazole and ivermectin; relapse is managed by drug combination or extension of treatment duration"
  - closest text in source: "Currently, the chemotherapeutics effective against human gnathostomiasis are albendazole and/or ivermectin in combination with corticosteroids but they do not guarantee a cure rate of 100% and occasionally have recorded relapses ( Waikagul and Camacho, 2007 ; Liu et al., 2020 )"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005776` (4 mentions) - the report calls it "MONDO"; MONDO calls it **gnathomiasis**
- `DOID:11379` (3 mentions) - the report calls it "Disease Ontology"; DOID calls it **gnathomiasis**