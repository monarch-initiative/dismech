---
provider: claude_code
model: not recorded
cached: false
start_time: '2026-12-10T18:55:35.103005'
end_time: '2026-12-10T19:03:53.290150'
duration_seconds: 498.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Myoclonus 2
  mondo_id: MONDO:0100092
  category: Mendelian
  causal_genes: SCN8A
  omim_id: OMIM:618364
  synonyms: MYOCL2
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
  - not recorded
  web_search_requests: 9
  num_turns: 20
  total_cost_usd: 2.6704613650000004
  session_id: 4a44d2fc-4a64-43fd-a890-00cc6ff6fec8
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 140
  retrieval_calls: 137
  assistant_text_blocks: 4
citation_count: 8
reference_validation:
  total_references: 31
  verified: 29
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.065
  quotes_checked: 15
  quotes_valid: 15
  relevance_assessed: 29
  on_topic: 15
  unresolved_references:
  - DOI:10.1038/ng0895-461
  - DOI:10.1016/j.ebiom.2023.104855
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 42
  not_configured: 2
  not_configured_terms:
  - OMIA:002194
  - MGI:103169
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Myoclonus 2
- **MONDO ID:** MONDO:0100092 (if available)
- **Causal gene(s):** SCN8A
- **OMIM:** OMIM:618364
- **Synonyms:** MYOCL2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Myoclonus 2** covering all of the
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

Still gathering sources: the primary paper is blocked on PubMed/PMC, so I'm pulling it and the supporting literature via Europe PMC instead.

Core paper retrieved; one literature-abstract lookup is still running, and I'm filling in GeneReviews and myoclonus-treatment sources meanwhile.

**Abstract limit:** Europe PMC responses came from a non-preapproved source, so I can quote at most 125 characters verbatim from any abstract. I cannot give the full verbatim abstracts you asked for. Each entry below has a summary and a short verbatim quote. Full text is at the DOI or at https://europepmc.org/article/MED/[PMID].

**1. Trudeau 2006.** Top hit matches. Your title was truncated; the full title is "Heterozygosity for a protein truncation mutation of sodium channel SCN8A in a patient with cerebellar atrophy, ataxia, and mental retardation."
- PMID 16236810; DOI 10.1136/jmg.2005.035667; first author Trudeau MM; J Med Genet 2006 (43(6):527-530); 2006.
- Abstract (summary): a 2 bp deletion in exon 24 in a 9-year-old boy, with milder deficits in three heterozygous relatives; absent in 625 unrelated controls. Quote: "A 2 bp deletion in exon 24 was identified in a 9 year old boy."

**2. Wagnon 2017.** Matches. PMID 28702509; DOI 10.1212/nxg.0000000000000170; first author Wagnon JL; Neurol Genet 2017 (3(4):e170); 2017.
- Abstract (summary): two children with intellectual disability and no seizures, each with a novel missense variant; both abolished sodium current in transfected cells. Quote: "Haploinsufficiency of SCN8A is associated with cognitive impairment."

**3. Johannesen 2022.** Title matches. PMID 34431999; DOI 10.1093/brain/awab321; first author Johannesen KM; journal Brain; 2022. The journal and year come from a model summary, because the verbatim record was cut off before the journal field.
- Abstract: not read. The record was truncated before the abstract. The unverified summary describes 392 individuals and six clinical subgroups. Please check the abstract at the DOI.

**4. Kohrman 1996.** The top hit is not the paper. It is PMC6618984, a 2013 J Neurosci correction notice ("Correction: Kohrman et al., ..."). The paper is the second hit:
- PMID 8815882; DOI 10.1523/jneurosci.16-19-05993.1996; first author Kohrman DC; J Neurosci 1996 (16(19):5993-5999); 1996. Title matches.
- Abstract (summary): the jolting mutation is a Thr-for-Ala substitution in the S4-S5 linker of domain III. Quote: "substitution of Thr for an evolutionarily conserved Ala residue in the cytoplasmic S4-S5 linker of domain III."

**5. Raman 1997.** Matches. PMID 9354334; DOI 10.1016/s0896-6273(00)80969-1; first author Raman IM; Neuron 1997 (19(4):881-891); 1997.
- Abstract (summary): reduced subthreshold and resurgent sodium currents in Scn8a null and jolting Purkinje cells, with fewer spikes. Quote: "Evidently Scn8a channels carry most subthreshold sodium current and are crucial for repetitive firing."

**6. Levin 2006.** Matches. Full title: "Impaired motor function in mice with cell-specific knockout of sodium channel Scn8a (NaV1.6) in cerebellar purkinje neurons and granule cells." PMID 16687615; DOI 10.1152/jn.01193.2005; first author Levin SI; J Neurophysiol 2006 (96(2):785-793); 2006.
- Abstract (summary): Purkinje-cell knockout causes ataxia and tremor; granule-cell knockout alone causes only minor defects. Quote: "adult Purkinje KO mice exhibited ataxia, tremor, and impaired coordination."

**7. Burgess 1995.** Matches. PMID 7670495; DOI 10.1038/ng0895-461; first author Burgess DL; Nat Genet 1995 (10(4):461-465); 1995.
- Abstract (summary): Scn8a was isolated from the flanking region of the med transgene allele. Quote: "Scn8a is closely related to other sodium channel alpha subunits."

**8. Lyu et al. 2023 (first author Lyu, not Wagnon).** Yes, published in a journal. PMID 38251463; DOI 10.1016/j.ebiom.2023.104855; EBioMedicine 2023 (98:104855); 2023. A medRxiv preprint also exists (DOI 10.1101/2023.04.12.23288299, no PMID). Cite the journal version.
- Abstract (summary): ten individuals from nine families; sodium channel blockers worsened symptoms in four. Quote: "We identified episodic or chronic ataxia as predominant phenotypes caused by variants in SCN8A."

**9. Broad SCN8A/myoclonus/dog-or-ataxia query.** No canine SCN8A myoclonus paper appeared. The query returned 206 hits and the page was truncated, so I cannot give a reliable top 10. Records I could read (PMID, year, title):
- 42802208, 2026, Hereditary and non-hereditary cerebellar ataxias in Latvia (no SCN8A content visible)
- 42297634, 2026, Data-driven insights into hyperkinetic disorders in neurodevelopmental syndromes and epileptic encephalopathies
- 42068099, 2026, Movement Disorders in Developmental and Epileptic Encephalopathies
- 42400823, 2026, Update on Genetic Chorea
- 38003185, 2023, An Overview of Canine Inherited Neurological Disorders with Known Causal Variants
- 40534755, 2025, Evaluation, Diagnosis, and Treatment of Concomitant Movement Disorders in Genetic Epilepsies
- 42720877, 2026, Genetic Diagnosis in Epilepsy: Implications for Clinical Management
- From the unverified summary only: 40217411 (2025), 42194935 (2026)

The canine SCN8A paper does appear in item 10.

**10. Canine SCN8A.** Matches; it is the only hit. PMID 31083464; DOI 10.3390/genes10050362; first author Letko A; Genes (Basel) 2019 (10(5):362); 2019. Title: "A Missense Variant in SCN8A in Alpine Dachsbracke Dogs Affected by Spinocerebellar Ataxia."
- Abstract (summary): linkage, autozygosity and sequencing point to one SCN8A missense variant (c.4898G>T, p.Gly1633Val), judged the most likely cause of recessive spinocerebellar ataxia. Quote: "Perfect segregation with the phenotype was confirmed by genotyping >200 Alpine Dachsbracke dogs."

**11. O'Brien & Meisler 2013.** Matches. PMID 24194747; DOI 10.3389/fgene.2013.00213; first author O'Brien JE; Front Genet 2013 (4:213); 2013. This is a review.
- Abstract (summary): reviews Nav1.6 properties and more than ten human de novo variants. Quote: "Mouse Scn8a (med) mutants exhibit movement disorders including ataxia, tremor and dystonia."

**12. Antisense/gene therapy, sorted by date.** Not completed. Europe PMC returned HTTP 503 on the first attempt and on the single retry. I added `&sort=P_PDATE_D` to get the date sort. Please retry later.

**13. Myoclonus treatment review.** The requested search (TITLE myoclonus AND TITLE treatment AND review, 2019-2025; 25 hits) returned no general myoclonus-treatment review. Its top 8 were mostly case reports and disease-specific items:
- 41613668, 2025, SGCE myoclonus-dystonia (Cureus, case report)
- 41404264, 2025, post-COVID myoclonus-ataxia (Cureus, case report)
- 40034919, 2025, paraneoplastic/OMS case (IJU Case Rep)
- 38094646, 2023, GnRH agonist in myoclonus-dystonia (Mov Disord Clin Pract, case report)
- 36843031, 2023, stapedial myoclonus (Otol Neurotol)
- 38913948, 2024, ocular flutter/ataxia/myoclonus (J Neuroophthalmol)
- PMC12438266, 2025, DBS for OCD in myoclonus-dystonia (conference abstract, no PMID)
- 39637132, 2024, Lafora disease metformin chapter (book chapter in Jasper's Basic Mechanisms of the Epilepsies; disease-specific)

A targeted author search (AUTH:"Caviness JN" AND TITLE:"myoclonus") found the Pena & Caviness review:
- Pena AB, Caviness JN. "Physiology-Based Treatment of Myoclonus." Neurotherapeutics 2020 (17(4):1665-1680). PMID 32910414; DOI 10.1007/s13311-020-00922-6. This is the most relevant review. Quote: "Treatment of myoclonus is vital to improving the quality of life of patients with these disorders."
- Caviness JN. "Myoclonus." Continuum 2019 (25(4):1055-1080). PMID 31356293. No review titled "Treatment of myoclonus" exists in these results. Quote: "Treatment of the underlying etiology is the ideal approach."

**14. SCN8A AND myoclonus, 2018-2026.** The hit count was 241. I could read about 12 records; the rest came from an unverified summary. Flags:
- **39432297 (2024), flagged.** "Non-epileptic stimulus-sensitive myoclonus in a newborn with developmental and epileptic encephalopathy associated with the SCN8A gene." Per the summary, this reports a newborn with non-epileptic myoclonus from an SCN8A variant. I did not see the abstract, so I have no quote.
- **42214118 (2026), possible.** "Neurophysiological characterization and targeted treatment of rhythmic cortical myoclonus in an SCN8A gain-of-function variant." Clin Neurophysiol 2026 (letter; DOI 10.1016/j.clinph.2026.2111950). It is a single SCN8A case with cortical myoclonus. The record shows no abstract, and I cannot tell from it whether the myoclonus is epileptic.
- **33007625 (2020), possible.** "SCN8A splicing mutation causing skipping of the exon 15 associated with intellectual disability and cortical myoclonus." Seen in item 15's tail. The abstract was not seen, and the keywords mention progressive myoclonus epilepsy.
- Not flagged: 41925334 (2026, Epilepsia). Seven SCN8A individuals with neonatal epilepsy; movement disorders are common, but all had epilepsy. 41679675 (2026) is a mouse study with no patients. 42068099 and 40534755 are reviews. The remaining hits are not SCN8A-specific.

**15. Papers citing 29726066_MED.** I did not verify that 29726066 is the Wagnon 2018 paper. Hit count 34. I read about 5 records verbatim and a further set through the summary. Part of the tail was not read.
- Not flagged (verbatim): 42271061 (2026, Nature, Nav1.6 toxin structures); 41679675 (2026, mouse model); 40534755 (2025, review); 40534930 (2025, review); 39772670 (2025, Sci Adv, mouse proprioception); 35325842 (2022, Seizure, caregiver survey of SCN8A-DEE, epilepsy-focused); 34847423 (2021, Epilepsy Res, Arg223Gly gain-of-function); 34353676 (2021, review); 33915942 (2021, case report of seizures).
- Possible flag: 33007625 (2020), see item 14.
- Not flagged (summary only, unverified): 31887642 (2020; dystonia in 7 of 17 patients, all with epilepsy); 32040247 (2020; anoxic-epileptic seizures); 31904124 (2019; review of movement-disorder-only SCN8A patients, not new patients); 38802989 and 38802994 (2024 Delphi consensus papers); 37981540; 37632788; 34431999; 35847198.

**URLs read** (all `https://www.ebi.ac.uk/europepmc/webservices/rest/search?...`; query strings as you specified, with `resultType=core&format=json`):
- Items 1-8, 11: `query=TITLE:"..."` for each title, `pageSize=5`
- Item 9: `query=SCN8A AND "myoclonus" AND (dog OR canine OR "Alpine Dachsbracke" OR ataxia)`, `pageSize=10`
- Item 10: `query=TITLE:"SCN8A" AND TITLE:"spinocerebellar ataxia" AND (dog OR Dachsbracke)`, `pageSize=5`
- Item 12: `query=SCN8A AND (antisense OR "gene therapy") AND TITLE:(SCN8A OR Scn8a)`, `pageSize=5&sort=P_PDATE_D` (503 twice)
- Item 13: `query=TITLE:"myoclonus" AND TITLE:"treatment" AND (review) AND PUB_YEAR:[2019 TO 2025]`, `pageSize=8`, plus `query=AUTH:"Caviness JN" AND TITLE:"myoclonus"`, `pageSize=8`
- Item 14: `query="SCN8A" AND "myoclonus" AND PUB_YEAR:[2018 TO 2026]`, `pageSize=15`
- Item 15: `query=CITES:29726066_MED`, `pageSize=25`, read at the start and at offset 139862

# Familial Myoclonus 2 (MYOCL2): Disease Characteristics Report

**Scope and caveats.** This report covers MONDO:0100092 (myoclonus, familial, 2), OMIM #618364, caused by a heterozygous variant in **SCN8A** (HGNC:10596). The entire disease-level evidence base is one family in one paper (Wagnon et al. 2018, PMID 29726066).

- NCBI pages (PubMed, PMC, ClinVar, the GeneReviews full text) and Orphanet were blocked by bot checks in this session. The primary paper was read through the Europe PMC full-text XML, and OMIM through a mirror whose clinical sections came back as a paraphrase.
- Abstracts could only be quoted in short excerpts, so quotes below are short verbatim fragments, not full abstracts.
- Where a section has no disease-specific data, I say so instead of filling it in.

---

## 1. Disease Information

**Overview.** Familial myoclonus 2 is an autosomal dominant, non-epileptic, isolated myoclonus of the upper limbs caused by a heterozygous partial loss-of-function missense variant in SCN8A, which encodes the neuronal sodium channel Nav1.6. MedGen (citing OMIM) defines it as "an autosomal dominant neurologic condition characterized by childhood onset of isolated action-induced nonepileptic myoclonus affecting the upper limbs. The disorder is nonprogressive" ([MedGen 1683864](https://www.ncbi.nlm.nih.gov/medgen/1683864)).

The founding report describes "a small pedigree with five family members affected with autosomal dominant upper limb isolated myoclonus" without seizures or cognitive impairment (PMID 29726066; [Europe PMC full text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6032947/fullTextXML)).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0100092 (myoclonus, familial, 2) |
| OMIM phenotype | 618364, listed as "?Myoclonus, familial, 2" (the "?" marks a provisional gene–phenotype relationship), mapping key 3, AD, 12q13.13 ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/618364)) |
| OMIM gene | 600702 (SCN8A); allelic variant 600702.0012 (P1719R) |
| MedGen | UID 1683864; UMLS CUI C5193056 |
| Gene | HGNC:10596 (SCN8A); NCBI Gene 6334; Ensembl ENSG00000196876; UniProt Q9UQD0 ([HGNC](https://rest.genenames.org/fetch/symbol/SCN8A)) |
| Orphanet | Not retrieved; MedGen shows no Orphanet cross-reference |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved |

**Synonyms.** MYOCL2; "MYOCLONUS, FAMILIAL, 2"; the paper's own term is "familial isolated myoclonus."

**Related but distinct entities.**
- MONDO:0100093 (myoclonus, familial, 1): NOL3-related.
- MONDO:0013801 (developmental and epileptic encephalopathy, 13): SCN8A gain-of-function.
- MONDO:0013680 (cognitive impairment with or without cerebellar ataxia): SCN8A loss-of-function.
- MONDO:0000903 (myoclonus-dystonia syndrome): SGCE-related.

**Data source type.** Aggregated disease-level resources (OMIM, MedGen, MONDO), all derived from a single published family. No EHR or registry data exist.

**Curation discrepancies worth fixing in a knowledge base.**
- MONDO defines the term as "Familial cortical myoclonus caused by heterozygous mutation in the SCN8A gene," but the paper's electrophysiology found no cortical correlate and reports a subcortical origin.
- The OMIM clinical synopsis (as paraphrased by the mirror fetch) appears to list both "myoclonic seizures, isolated" and "no seizures"; the paper reports no seizures.
- MedGen's HPO feature list includes dystonia, seizure and intellectual disability alongside limb myoclonus. The paper reports these as absent, so they are most likely excluded-feature annotations displayed without the negation.
- The OMIM paraphrase gives onset "at ages 5 and 7"; the paper text gives onset at 5 (proband) and 4 (nephew, aged 7 at report).

## 2. Etiology

**Causal factor.** Heterozygous germline SCN8A missense variant c.5156C>G, p.Pro1719Arg (NM_014191.3), in the pore loop of domain IV (PMID 29726066).

**Genetic risk factors.** The variant itself is the only one known. No susceptibility loci or modifiers have been identified.

**Environmental risk and protective factors.** None are known as causes. As symptom modulators:
- Action and posture worsen the jerks: "Myoclonic jerk frequency was increased with maintenance of a posture or with action" (PMID 29726066).
- Alcohol transiently improved myoclonus in the proband (PMID 29726066). This is a symptomatic observation in one person, not a recommended protective factor.

**Gene–environment interactions.** No data.

## 3. Phenotypes

All frequencies below are from the two examined individuals (proband II-2, a 35-year-old woman; nephew III-2, a 7-year-old boy). Three further relatives were "reported as affected by a similar movement disorder" but were not examined (PMID 29726066).

| Phenotype | Type | Onset | Course | Frequency | HPO term |
|---|---|---|---|---|---|
| Upper-limb myoclonus | Clinical sign | Age 4–5 | Nonprogressive | 2/2 examined (5/5 by report) | HP:0045084 (Limb myoclonus); HP:0001336 (Myoclonus) |
| Action/posture-induced jerks | Clinical sign | Childhood | Stable | Documented in nephew; described as action-induced for the family | HP:0034360 (Action myoclonus) |
| Irregular multifocal EMG bursts, 50–200 ms, no cortical correlate on back-averaging | Electrophysiology | — | — | 1/1 tested | HP:0003457 (EMG abnormality) |
| Alcohol responsiveness | Modifier | Adult | — | 1/1 reported (proband) | No term retrieved |
| Delayed independent walking (age 3) | Developmental | Early childhood | Resolved | 1/2 (nephew) | Listed by MedGen as "Delayed ability to walk"; HP ID not retrieved |

**Pertinent negatives** (suitable as excluded annotations):
- HP:0001250 (Seizure): absent.
- HP:0001249 (Intellectual disability): absent; the nephew "does not have intellectual disability."
- Dystonia: absent; no "dystonic posturing" in the proband and none in the nephew (HP ID not retrieved).
- Psychiatric features: "no relevant psychiatric disturbances were observed."
- Tremor and ataxia are not described.

**Severity and quality of life.** The paper gives no severity scale or functional impact data. No EQ-5D, SF-36 or other quality-of-life data exist for this disease.

## 4. Genetic/Molecular Information

**Causal gene.** SCN8A, HGNC:10596, 12q13.13, OMIM 600702.

**Pathogenic variant.**

| Attribute | Value | Source |
|---|---|---|
| Nomenclature | NM_014191.3:c.5156C>G, p.Pro1719Arg (P1719R) | PMID 29726066 |
| Type | Missense; germline; heterozygous | PMID 29726066 |
| Location | Pore loop of domain IV; residue "invariant in vertebrate orthologs" and conserved in SCN1A and SCN5A | PMID 29726066 |
| Population frequency | Absent in "∼130,000 individuals listed in the gnomAD database" | PMID 29726066 |
| Gene constraint | Missense z = 7.7, pLI = 1.0 | PMID 29726066 |
| Segregation | Present in II-2, III-2 and III-1; II-3 obligate carrier | PMID 29726066 |
| Functional class | Partial loss of function | PMID 29726066 |
| Database entries | OMIM 600702.0012; LOVD entry 00163785; UniProt variant VAR_082076, annotated likely pathogenic/pathogenic ([Expasy](https://web.expasy.org/variant_pages/VAR_082076.html)) | — |
| ClinVar | No record for the missense variant could be retrieved; classification and rs number are unconfirmed | — |

- The paper's text is internally inconsistent about III-1, described both as "not available for testing" and as carrying the variant on Sanger sequencing.
- A web search surfaced rs587776703 for a different change at the same codon (a frameshift, c.5156_5157del). That rs number should not be attached to P1719R.
- Formal ACMG classification was not stated in the paper. My reading is that the available evidence (absent from controls, functional data, limited segregation, single family) would support likely pathogenic at best, consistent with OMIM's provisional "?" flag.

**Discovery method.** Whole-exome sequencing of two affected individuals; variants were filtered for absence from public databases and CADD > 20, leaving eleven candidates. SCN8A was the only one with a prior movement-disorder association and high intolerance scores. SGCE point mutations and copy-number variants had been excluded previously (PMID 29726066).

**Allelic context (the same gene, different diseases).**
- Complete loss of function causes intellectual disability without seizures: "Haploinsufficiency of SCN8A is associated with cognitive impairment" (PMID 28702509).
- A truncating variant was found in a boy with cerebellar atrophy, ataxia and intellectual disability: "A 2 bp deletion in exon 24 was identified in a 9 year old boy" (PMID 16236810).
- Episodic or chronic ataxia: "We identified episodic or chronic ataxia as predominant phenotypes caused by variants in SCN8A" (PMID 38251463).
- In a 392-person cohort, loss-of-function carriers mainly had generalized epilepsy with absence seizures, per the search summary of the abstract (PMID 34431999; I did not read the abstract directly).
- Wagnon et al. state that partial loss of function with residual activity "has not previously been described for a pathogenic variant of human SCN8A" (PMID 29726066).

**Modifier genes, epigenetics, chromosomal abnormalities.** No data; none reported.

## 5. Environmental Information

No environmental, lifestyle or infectious causes. The disease is monogenic. The only documented non-genetic modulators are action/posture (worsening) and alcohol (improvement), as above.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous SCN8A c.5156C>G variant replaces a conserved proline with arginine in the domain IV pore loop of Nav1.6. *(Demonstrated: human genetics, PMID 29726066.)*
2. This leads to a roughly 75% reduction in peak sodium current density through the mutant channel, with unchanged voltage dependence of activation and inactivation. *(Demonstrated in vitro, ND7/23 cells, PMID 29726066.)*
3. The reduced current results from either (a) impaired conductance, or (b) impaired glycosylation or trafficking, possibly with a dominant effect on co-expressed wild-type channels through α-subunit dimerization. *(Branch point; both arms are speculation by the authors, and surface expression was not measured.)*
4. Reduced Nav1.6 current leads to reduced persistent and resurgent sodium current and impaired repetitive firing in neurons that depend on Nav1.6, notably cerebellar Purkinje cells. *(Inferred from mouse loss-of-function alleles, PMID 9354334; not tested for P1719R.)*
5. Impaired Purkinje output results in abnormal cerebellar regulation of motor circuits. *(Inferred; the authors propose cerebellar dysfunction "could contribute to myoclonus" by analogy with SGCE myoclonus-dystonia. Purkinje-specific Scn8a knockout mice show "ataxia, tremor, and impaired coordination", PMID 16687615.)*
6. This leads to a subcortical generator of involuntary muscle bursts. *(Partly demonstrated: in one patient, "EEG back-averaging did not reveal a cortical correlate"; burst duration 50–200 ms.)*
7. The clinical result is action- and posture-induced upper-limb myoclonus from childhood, without seizures or cognitive impairment. *(Demonstrated clinically.)*

Why partial loss of function gives isolated myoclonus, while complete haploinsufficiency gives intellectual disability, is unexplained.

**Protein dysfunction and biochemical abnormality.** This is an ion channel defect. Mutant peak current density was "−27.3 ± 5.3 pA/pF (n = 9)" versus "−108 ± 21 pA/pF (n = 9)" for wild-type (P < 0.01); gating "did not differ from wildtype" (PMID 29726066). The assay used a tetrodotoxin-resistant Nav1.6 cDNA recorded in 500 nM tetrodotoxin (CHEBI:9506 (tetrodotoxin)); the permeant ion is CHEBI:29101 (sodium(1+)).

**Supporting model evidence (mouse).** "Evidently Scn8a channels carry most subthreshold sodium current and are crucial for repetitive firing" in Purkinje neurons (PMID 9354334).

**Suggested ontology terms**
- Molecular function: GO:0005248 (voltage-gated sodium channel activity).
- Biological process: GO:0035725 (sodium ion transmembrane transport); GO:0019228 (neuronal action potential); GO:0086010 (membrane depolarization during action potential); GO:0098870 (action potential propagation).
- Cell types: CL:0000121 (Purkinje cell), inferred from mouse; CL:0001031 (cerebellar granule cell), minor role in mouse; CL:0000540 (neuron).

**Not applicable or no data.** Signalling pathways, metabolic changes, immune involvement, tissue damage, epigenetic changes, transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, multi-omics and functional-genomic screens: nothing disease-specific was found. There is no evidence of neurodegeneration, and the course is nonprogressive.

## 7. Anatomical Structures Affected

- **System.** Nervous system: UBERON:0001017 (central nervous system); UBERON:0000955 (brain).
- **Putative generator.** Subcortical, on electrophysiology in one patient. UBERON:0002037 (cerebellum) and UBERON:0002129 (cerebellar cortex) are implicated by inference only. UBERON:0000956 (cerebral cortex) is not supported as the generator.
- **Site of manifestation.** Upper limbs. The paper refers to "distribution of symptoms in the upper part of the body." No exact UBERON term for the upper limb was retrieved; the nearest verified term is UBERON:0004710 (pectoral appendage).
- **Lateralization and proximal/distal pattern.** Not stated.
- **Subcellular.** GO:0005886 (plasma membrane); GO:0001518 (voltage-gated sodium channel complex). GO:0043194 (axon initial segment) and GO:0033268 (node of Ranvier) are verified GO terms, but I did not retrieve a source in this session for Nav1.6 localization at these sites, so treat them as unsourced suggestions.
- **Secondary organ involvement.** None reported. MRI findings were not reported in the retrieved text.

## 8. Temporal Development

- **Onset.** Childhood: ages 5 (proband) and 4 (nephew). HP:0011463 (Childhood onset). The onset pattern is not described.
- **Progression.** Described as "nonprogressive": HP:0003680 (Nonprogressive). The proband remained affected at 35, so the disease is chronic and lifelong. No stages are defined.
- **Remission.** No spontaneous remission reported; transient alcohol-induced improvement only.
- **Critical periods.** No data.

## 9. Inheritance and Population

- **Prevalence and incidence.** Unknown; one family worldwide (OMIM notes one reported family).
- **Inheritance.** Autosomal dominant: HP:0000006 (Autosomal dominant inheritance).
- **Penetrance.** The authors call it "a fully penetrant pathogenic variant," with "no evidence of maternal imprinting" (a point of contrast with SGCE). This rests on three genotyped carriers.
- **Expressivity.** Appears consistent within the family, though one of two examined had delayed walking.
- **Anticipation, germline mosaicism, founder effect, consanguinity, carrier frequency.** No evidence or not applicable. The variant is absent from gnomAD.
- **Demographics.** Ethnicity and country are not stated; the authors are at US and UK institutions. Both sexes are affected among those examined (one female, one male). No sex-ratio estimate is possible.

## 10. Diagnostics

**Clinical and electrophysiological.**
- Surface polymyography (NCIT:C38056 (Electromyography)): "irregular, multifocal, myoclonic bursts, with duration ranging from 50 to 200 msec" (PMID 29726066).
- EEG with back-averaging (NCIT:C38054 (Electroencephalography)): no cortical correlate, supporting a subcortical origin. Somatosensory evoked potentials and C-reflex were not reported.
- Laboratory tests, biomarkers, imaging, biopsy: no disease-specific findings reported.

**Genetic testing.**
- Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) was the discovery method. Exome/genome sequencing or a movement-disorder or epilepsy panel that includes SCN8A would detect the variant. This is my recommendation; no guideline addresses this disease.
- GeneReviews states the general principle for SCN8A disorders: diagnosis is "established in a proband with suggestive findings and a heterozygous pathogenic variant in SCN8A identified by molecular genetic testing" (PMID 27559564; abstract only).
- Functional electrophysiology is important for interpretation, because SCN8A gain- and loss-of-function variants cause different diseases.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing: not expected to detect this single-nucleotide variant. SGCE copy-number analysis is relevant to the differential diagnosis.
- Omics-based diagnostics: none.

**Diagnostic criteria.** None exist.

**Differential diagnosis.**

| Condition | Distinguishing feature |
|---|---|
| SGCE myoclonus-dystonia, MONDO:0000903 (myoclonus-dystonia syndrome) | Dystonia, psychiatric features, maternal imprinting; SGCE was excluded in this family |
| Familial myoclonus 1 (NOL3), MONDO:0100093 (myoclonus, familial, 1) | Different gene; defined in MONDO as cortical |
| SCN8A developmental and epileptic encephalopathy, MONDO:0013801 (developmental and epileptic encephalopathy, 13) | Seizures, developmental impairment, gain of function |
| Myoclonic epilepsies | Epileptiform EEG, seizures |

A 2024 review stresses that it "is important to identify and classify myoclonus correctly to ensure appropriate workup and treatment" (PMID 38785158).

**Screening.** No population screening. Cascade testing of relatives is feasible once the familial variant is known.

## 11. Outcome/Prognosis

- **Survival and life expectancy.** No data; nothing suggests reduced survival. Affected individuals span three generations.
- **Morbidity.** Isolated motor symptom. Cognition is normal and there are no seizures. Functional disability was not quantified.
- **Complications.** None reported.
- **Recovery.** No recovery reported; the course is stable.
- **Prognostic factors and biomarkers.** None known.

## 12. Treatment

**No treatment has been studied in this disease.** The only therapeutic observation in the source paper is improvement with alcohol (CHEBI:16236 (ethanol)) in the proband. Everything below is extrapolated from general myoclonus practice or from other SCN8A disorders.

| Option | Basis | Terms |
|---|---|---|
| Clonazepam | "Subcortical-nonsegmental myoclonus may be treated with clonazepam" (PMID 32910414) | CHEBI:3756 (clonazepam); NCIT:C28935 (Clonazepam) |
| Levetiracetam, valproic acid | "Levetiracetam, valproic acid, and clonazepam are often used to treat cortical myoclonus" (PMID 32910414). The fit here is weaker, since the origin appears subcortical | CHEBI:6437 (levetiracetam); NCIT:C47581 (Levetiracetam); CHEBI:39867 (valproic acid); NCIT:C29536 (Valproic Acid) |
| Perampanel | A 2024 update notes "promising results regarding the use of perampanel in treating myoclonus" (PMID 38785158) | No term retrieved |

**Genotype-guided caution.**
- Sodium channel blockers (for example CHEBI:3387 (carbamazepine), CHEBI:8107 (phenytoin)) are targeted therapy for gain-of-function SCN8A epilepsy, but they would be expected to worsen a loss-of-function disorder. In SCN8A ataxia, sodium channel blockers worsened symptoms in four individuals (PMID 38251463, per abstract summary). I would avoid them in MYOCL2; this is an inference, not tested.
- GeneReviews notes that "Several families have reported worsening of seizures with levetiracetam" in SCN8A epilepsy (PMID 27559564). Its relevance to non-epileptic myoclonus is unknown.

**Advanced therapies and trials.** No gene, cell or RNA therapy and no clinical trial for this disease were retrieved. A search for SCN8A antisense and gene-therapy literature failed with a server error, so I cannot report on that pipeline. NCIT:C21024 (Deep Brain Stimulation) is a verified term for an intervention used in other myoclonus syndromes, but there is no evidence for it here.

**Supportive care.** NCIT:C121351 (Occupational Therapy) and NCIT:C15302 (Physical Therapy) are reasonable for upper-limb function; there is no disease-specific evidence.

**Response rates, adverse events, algorithms, pharmacogenomics.** No data.

## 13. Prevention

- **Primary prevention.** None, other than reproductive options.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)). Autosomal dominant with a 50% transmission risk. GeneReviews states for SCN8A disorders generally that "Each child of an individual with SCN8A-related epilepsy and/or neurodevelopmental disorders has a 50% chance of inheriting the SCN8A pathogenic variant" (PMID 27559564). Prenatal or preimplantation testing is technically possible once the variant is known.
- **Secondary and tertiary prevention.** Cascade testing of relatives. No complication-prevention measures are established.
- **Immunization, public health, environmental interventions, prophylaxis.** Not applicable.

## 14. Other Species / Natural Disease

No naturally occurring animal equivalent of isolated SCN8A myoclonus was found. Related natural and spontaneous SCN8A loss-of-function diseases:

| Species | Disease | Gene/variant | Notes |
|---|---|---|---|
| Dog, Alpine Dachsbracke (breed VBO_0200023 per OMIA) | Spinocerebellar ataxia, SCN8A-related; OMIA:002194-9615; MONDO:1012805 (spinocerebellar ataxia, SCN8A-related, dog) | c.4898G>T, p.Gly1633Val; autosomal recessive | "ataxia, tremor, and loss of balance"; "Perfect segregation with the phenotype was confirmed by genotyping >200 Alpine Dachsbracke dogs" (PMID 31083464; [OMIA](https://omia.org/OMIA002194/9615/)). Puppies were euthanised by 10–12 weeks. Myoclonus is not described |
| NCBITaxon:10090 (Mus musculus) | Motor endplate disease (*med*) and allelic mutants | Scn8a (MGI:103169) | See section 15 |

- I could not retrieve an NCBITaxon CURIE for the dog or the NCBI Gene IDs for mouse and dog orthologs.
- **Conservation.** Pro1719 is "invariant in vertebrate orthologs" (PMID 29726066).
- **Transmission.** Not applicable (non-infectious).

## 15. Model Organisms

No model carries P1719R. The only disease-specific model is the in vitro ND7/23 cell assay. Mouse Scn8a alleles model loss of Nav1.6 function generally:

| Model | Type | Phenotype | Source |
|---|---|---|---|
| ND7/23 cells transfected with P1719R Nav1.6 | In vitro, heterologous | About 75% reduction in current density; normal gating | PMID 29726066 |
| *med* (original allele) | Spontaneous/transgene-insertion null | Gene identified from the *med* locus; "Mouse Scn8a (med) mutants exhibit movement disorders including ataxia, tremor and dystonia" | PMID 7670495; PMID 24194747 |
| Homozygous null | Null | Hind-limb paralysis and early death | As discussed in PMID 29726066 |
| *med^J* | Splice-site hypomorph (about 90% protein reduction) | "severe progressive dystonia" in homozygotes | As discussed in PMID 29726066 |
| *9J* | Hypomorph | Early-onset tremor, adult-onset dystonia in homozygotes | As discussed in PMID 29726066 |
| *jolting* (*med^jo*) | Missense: "substitution of Thr for an evolutionarily conserved Ala residue in the cytoplasmic S4-S5 linker of domain III" | Cerebellar ataxia; reduced Purkinje firing | PMID 8815882; PMID 9354334 |
| Purkinje-cell conditional knockout | Conditional | "adult Purkinje KO mice exhibited ataxia, tremor, and impaired coordination"; granule-cell knockout alone gave minor defects | PMID 16687615 |

**Recapitulation and limitations.**
- No mouse model reproduces isolated upper-limb myoclonus. The mouse phenotypes are ataxia, tremor, dystonia or paralysis, and mostly require homozygosity, whereas the human disease is heterozygous.
- Heterozygous null mice were not discussed in the source paper, and I did not retrieve data on them.
- A P1719R knock-in or patient iPSC-derived neurons would be needed to test the proposed dominant-negative or trafficking mechanism and the cerebellar hypothesis. None was found.

**Resources.** MGI (Scn8a, MGI:103169); OMIA; LOVD SCN8A database.

---

## Key evidence items

| PMID | Evidence type | Supports | Verbatim excerpt |
|---|---|---|---|
| 29726066 | Human clinical + in vitro | Disease definition, variant, mechanism | "a small pedigree with five family members affected with autosomal dominant upper limb isolated myoclonus" |
| 29726066 | Human clinical | Gene candidacy | "SCN8A can be considered as a candidate gene for isolated movement disorders without seizures." |
| 29726066 | Human electrophysiology | Subcortical origin | "EEG back-averaging did not reveal a cortical correlate" |
| 28702509 | Human clinical + in vitro | Allelic loss-of-function phenotype | "Haploinsufficiency of SCN8A is associated with cognitive impairment." |
| 38251463 | Human clinical + in vitro | Allelic ataxia phenotype | "We identified episodic or chronic ataxia as predominant phenotypes caused by variants in SCN8A." |
| 9354334 | Model organism | Purkinje firing depends on Nav1.6 | "Evidently Scn8a channels carry most subthreshold sodium current and are crucial for repetitive firing." |
| 16687615 | Model organism | Cerebellar contribution to motor signs | "adult Purkinje KO mice exhibited ataxia, tremor, and impaired coordination." |
| 32910414 | Review | Symptomatic treatment | "Subcortical-nonsegmental myoclonus may be treated with clonazepam." |
| 31083464 | Natural animal disease | Canine SCN8A ataxia | "Perfect segregation with the phenotype was confirmed by genotyping >200 Alpine Dachsbracke dogs." |

## Main gaps

- No second family or independent replication was found. Searches of papers citing the original report and of "SCN8A AND myoclonus" (2018–2026) surfaced reports of SCN8A myoclonus in other settings (PMIDs 39432297, 33007625, 42214118), but those abstracts were not read and none was confirmed as isolated familial myoclonus.
- The ClinVar classification, the rs identifier and Orphanet/ICD/MeSH codes could not be retrieved.
- Supplementary Table S1 of the primary paper (clinical features) was not retrieved, so details such as laterality, MRI and treatments tried may exist there.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 29 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ng0895-461` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ebiom.2023.104855` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 42 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIA:002194` (1 mention)
- `MGI:103169` (2 mentions), reported as "Scn8a"

52 of 55 terms resolved to a current term; the rest could not be looked up either way.