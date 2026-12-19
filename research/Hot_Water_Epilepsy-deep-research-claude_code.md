---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T05:08:55.399272'
end_time: '2026-12-04T05:15:03.174040'
duration_seconds: 367.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hot Water Epilepsy
  mondo_id: MONDO:0013229
  category: Mendelian
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: epilepsy, hot water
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
  web_search_requests: 8
  num_turns: 2
  total_cost_usd: 1.2331943249999997
  session_id: 4401f4c5-922d-461f-b28f-d4437e1e182c
  stop_reason: end_turn
  tool_calls: 53
  retrieval_calls: 52
  assistant_text_blocks: 8
citation_count: 23
reference_validation:
  total_references: 50
  verified: 50
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 22
  quotes_valid: 19
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:22727658
  - PMID:35180572
  - PMID:12638006
  quotes_not_checkable: 1
  relevance_assessed: 50
  on_topic: 36
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  unresolvable_prefixes:
  - EXT_ID
  - GARD
  - ORPHA
  - OMIM
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hot Water Epilepsy
- **MONDO ID:** MONDO:0013229 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** epilepsy, hot water
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hot Water Epilepsy** covering all of the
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

Pulling the abstracts of the key papers (with their PMIDs) from Europe PMC.

Two background readers are pulling the main review and the key abstracts. Meanwhile I'm checking disease identifiers.

Identifiers are confirmed: MONDO:0013229 is the umbrella "hot water reflex epilepsy" entry, and GARD lists SLC1A1 as its causal gene. I'm waiting for the two background readers before writing.

Waiting for the two background readers (the review article and the key abstracts) to finish.

# Hot-water epilepsy review: extraction report

**Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC3724060/ (HTTP 200)
**Article:** "Hot-water epilepsy: From bench to bedside," Satishchandra P, Sinha S. Ann Indian Acad Neurol 2013 Apr-Jun;16(2):137-143. doi:10.4103/0972-2327.112442. PMCID PMC3724060. PMID 23956550. Authors are from NIMHANS, Bangalore.

**Reading note:** The fetch returned the full review body verbatim up to about 40,000 of 64,000 characters. The rest is the reference list, which was summarized by a model. The reference titles below come from that summary and are not verbatim. Figures in the body are cited by the review's own reference numbers, shown in brackets.

## Definition
- The review gives no formal definition. It describes seizures precipitated by "the stimulus of bathing with hot water pouring over the head" (Introduction). Also called "water-immersion epilepsy or bathing epilepsy" [9-12].
- First described in 1945 from New Zealand [13]. Mani's group described it in the late 1960s and 1970s [2,3].

## Prevalence and incidence
- Bangalore urban-rural house-to-house survey (102,557 people, South India): HWE is "6.9% of all epilepsies," a prevalence of 60 per 100,000. Marked "unpublished data," no reference given.
- Yelandur, rural area near Mysore: prevalence of 255/100,000 for HWE [20].
- Hospital cohort: 279 cases at NIMHANS, 1980-1983 [6,7].
- Most patients come from Karnataka districts: Mandya 30.5%, Ramanagara 30.0%, Mysore 15.2% (70-patient series [22]).

## Sex ratio
- "Males are affected more frequently than female subjects (2-2.5:1)." No reference given at that sentence.
- Meghana series [22]: HWE alone M:F 37:8; HWE with spontaneous seizures M:F 18:7.

## Age
- "Children are more frequently affected," though adults are also reported [2,3,6-8].
- Meghana [22]: age at HWE onset 18.7 ± 10.2 years (HWE alone) and 16.8 ± 10.3 years (HWE with spontaneous seizures).
- In the spontaneous-seizure subgroup, 56% (14/25) had HWE onset at or before age 12 [22].

## Seizure types and frequencies
- Most common type is complex partial seizure, with or without secondary generalization. Described as a "dazed look, sense of fear, irrelevant speech" with complex automatisms.
- "About 1/3rd of all reported cases have primary generalized tonic-clonic seizures" [5-7,15,17,22].
- Meghana [22], HWE alone: CPS 58.5%, CPS with secondary generalization 41.5%.
- Seizures last "30 s to 3 min" and occur at the start or end of the bath.
- Typical sequence: the patient sits, flexes the body and covers the ears, with an aura of fear, then the seizure. Postictal headache and sleep are present. No neurologic deficits [22].
- Frequency: "Generally, the frequency of these seizures depends on the frequency of head bathing."
- 5-10% have seizures during a body bath without head pouring, later in the natural history.
- Meghana [22]: 8 of the HWE-alone patients had 2-3 seizures/week.

## Water temperature
- Bathing water is "between 40°C and 50°C (ambient room temperature, 25-30°C)." Water is poured with a mug or tumbler from a bucket. Head washing is typically done once every 2-15 days.
- Rat model used 45°C water [26].
- Lukewarm water also provoked attacks in some patients: "10 used had seizures while pouring even luke warm water" (Meghana [22]).

## Spontaneous (non-reflex) seizures
- "Spontaneous non-reflex epilepsy has been reported to occur few years later in 16-38% of patients" [3,6-8,22].
- Meghana [22]: 25/70 had spontaneous seizures. Interval from HWE to spontaneous seizures averaged 33.9 ± 0.6 months.

## Family history
- "A history of epilepsy among the family members has been reported in 7-22.6% of cases" (clinical section).
- Genetics section: "positive family histories seen in about 10-23% HWE patients from Southern India" [3,6,7,22,37,38].
- Meghana [22]: family history of spontaneous epilepsy 33.3% (HWE alone) and 36.4% (HWE with spontaneous seizures). Family history of HWE 26.8% and 13.6%, respectively.
- Previous febrile convulsions: 11-27% of Indian HWE patients [3,4,7,22], and 22% vs 18.2% in Meghana's subgroups. The review notes this association "has not been noted from other parts of the world."

## Self-induction
- About 10% "who express intense desire and continue to pour hot water over the head until they lose consciousness" could be considered "self-induced HWE" (cited as unpublished observation).
- Meghana [22]: "23 out of 70 patients (32.8%)" showed self-induction. They feel "an aura of pleasure" and continue pouring water. 18 could abort attacks by controlling the euphoria.

## EEG
- **Interictal:** "usually normal, but 15-20% might show diffuse abnormalities" [3-8]. Lateralized or localized anterior temporal spikes in a few isolated cases [15,21,22].
- **Ictal:** seven reports of ictal EEG during water provocation [15,16,11,12,24]. Findings include left temporal rhythmic delta activity [15], bilateral spikes with left-hemisphere predominance [16], and in one split-screen recording, "delta waves starting from the right hemisphere with rapid secondary generalization" [24].
- Meghana [22]: 15/70 abnormal. Abnormalities were mostly fronto-temporal, on one or both sides.

## Structural imaging
- CT and MRI "negated the presence of any focal structural lesions in the majority."
- Autopsy pathology in three patients is reported by Shankar & Satishchandra [25]. The review does not state the findings.

## Functional imaging (SPECT)
- Study of 10 patients with recurrent pure HWE, using 99mTc-ECD. Five had ictal SPECT during in-lab provocation (50%).
- Subtracted ictal-minus-interictal scans showed "ictal hypermetabolic uptake in the medial temporal structures and hypothalamus on the left in three and on the right in two patients," with spread to the opposite hemisphere [35,36].
- Separately, a five-patient study (3 ictal, 2 interictal) showed medial temporal changes [35,36].
- Lateralization: left-sided in three, right-sided in two of the five ictal scans. The review concludes these preliminary data show "functional involvement of these structures in triggering HWE."

## Genetics
- Seven families studied at NIMHANS. Several are autosomal dominant with incomplete penetrance (families 150, 12, 14, 52, 227, 257, 261).
- **Locus 1, 10q21.3-q22.3** [39]: family 150, highest two-point LOD 3.17 (θ=0, 60% penetrance) at D10S412. Markers D10S201 and D10S581 bound the interval. Three of five additional families supported linkage to the same region. Critical interval about 15 Mb.
- **Locus 2, 4q24-q28** [40]: family 227, LOD 3.50 at D4S402. Markers D4S1572 and D4S2277 bound the interval. Critical interval about 24 Mb.
- **Locus 3, 9p24.3-p23** (no reference number in the text): family 300, LOD 3.42 at D9S286.
- Candidate genes sequenced without a causative coding mutation: KCNMA1, VDAC2, SLC29A3, SLC25A16 (10q), and SLC39A8, TRPC3 (4q). Other candidates listed but not tested: NEUROG3, CAMK2G, MYOZ1, TACR2, SPOCK2 (10q); NEUROG2, ANK2, CAMK2D, UGT8 (4q).
- Founder effect or genetic heterogeneity with gene-environment interaction is proposed as an explanation for high prevalence in South India.
- The review states the HWE loci differ from febrile-convulsion loci [41], suggesting "HWE and FC are independent clinical entities."
- Minor inconsistency: the 10q locus is written "10q21.3-q22.3" in the text but "10q21.2-q22.3" in the Figure 2 caption.

## Animal model
- Klauenberg & Sparber [26] showed repeated exposure of adult rats' heads to hot water (45°C) induced seizures, which they called "hyperthermic kindling."
- The Ullal rat model [27,28,30] was developed by the same group to mimic HWE in stimulus, ictal events and EEG. "Hyperthermic kindling" was confirmed by Timm staining (the review writes "Timm staining (OK)").
- Ullal et al. [30] tested antiepileptic drugs and a calcium channel blocker on hyperthermic seizures.
- The review does not report mossy fibre sprouting by name, and it reports no neurotransmitter findings. Timm staining is a marker used for mossy fibre sprouting, but the review does not say so.

## Pathophysiology
- Stensman & Ursing [15] proposed complex tactile and temperature-dependent stimuli. Hot-water towels, sauna and hot air did not provoke seizures in the lab, so the trigger is thought to need scalp-water contact, water temperature and a specific cortical area.
- Hyperthermia in patients: a "rapid spurt" of 2-3°F within about 2 min (thermistor in the ear canal). Return to baseline took 10-12 min, versus 0.5-0.6°F in healthy volunteers, who recovered immediately [28-30].
- Working hypothesis: "an aberrant thermoregulatory system" that is "genetically determined," with possible environmental influence.
- Kindling: the rat findings are treated as evidence for "hyperthermic kindling" in humans. The review says kindling in humans "is still controversial," and cites indirect evidence from the spontaneous-seizure progression [32].
- Autonomic [33,34]: impaired sympatho-vagal balance (more sympathetic, less parasympathetic activity). The authors cite this as support for hypothalamic dysfunction. Carbamazepine had no significant effect on autonomic measures.
- Structural lesion hypothesis [5] is not supported by MRI. The review says it is unclear whether seizures depend on local neuronal excitability, lower-centre (hypothalamic) involvement, or both [16].

## Treatment
- **Avoidance:** all patients are advised to avoid hot-water head baths [22].
- **Lukewarm water:** used for head baths or sponging, as an alternative to hot water [2-8,22].
- **Intermittent clobazam (CLB):** 5-10 mg orally, taken 1.5-2 h (or 60-90 min) before a head bath, not on every day [32,34]. Continuous AEDs are not needed for pure HWE. "Conventional AEDs are to be used only if the patients develop non-reflex seizures apart from HWE" [34].
- **Conventional AEDs (phenytoin, carbamazepine):** follow-up of 208 patients for a mean of 14 ± 12.9 months (range 6-60): 60% "could be easily controlled," 18.3% had a 50% reduction in frequency [7,22].
- **Intermittent CLB cohort:** 304 patients: pure HWE 198 (65.1%), HWE plus 62 (20.4%), defaulters 44 (14.5%). "Three fourths of patients on intermittent CLB (group a) showed excellent response" [6,7].
- **Meghana series [22]:**
  - HWE alone (n=45), follow-up 3-8 months: only 6/45 stopped hot baths and were seizure free. Of the 39 on intermittent CLB, 33 (84.6%) were seizure free. Six had uncontrolled seizures and were given carbamazepine 600 mg/day, and all became seizure free.
  - HWE with spontaneous seizures: 21 patients (drug-naive or on intermittent CLB) were given carbamazepine 800 mg/day plus lukewarm water. All were seizure free at 3-8 months.
  - Four patients already on continuous AEDs (phenobarbitone 60 mg/day, phenytoin 200 mg/day) are mentioned at baseline. Their response is not reported separately.
- Conclusion: intermittent CLB prophylaxis "has been established as the specific mode of treatment for this type of epilepsy" (Conclusions).

## Prognosis
- The review has no dedicated prognosis section. Relevant points: spontaneous non-reflex seizures develop in 16-38% [3,6-8,22], and 10% have self-induction. Conventional AEDs control 60% in the 208-patient series [7,22].

## Differential diagnosis
- **Febrile seizures:** HWE and high fever with febrile convulsions "suggest apparently similar mechanisms" (hyperthermic). The loci differ [41]. A febrile-convulsion history is common in Indian HWE patients (11-27%).
- **Bathing epilepsy / water-immersion epilepsy:** used as synonyms for HWE [9-12]. Shower and tub-bath cases have been reported from many countries, but are less common than the Indian pouring-water form.
- **Syncope:** not discussed in the fetched text.

## ILAE classification
- "The classification proposed by the International League Against Epilepsy task force in 2001 includes HWE under the reflex epilepsies" [21].
- Reference 21 is Engel (2001, Epilepsia, "A proposed diagnostic scheme for people with epileptic seizures and with epilepsy," per the reference summary). The review gives no further classification statements.

## Reference titles (from the model-summarized reference list, not verbatim)
- [15] Stensman & Ursing, 1971, Neurology: "Epilepsy precipitated by hot water immersion."
- [22] Meghana et al., 2012, Epilepsy Research: "Hot water epilepsy clinical profile and treatment - A prospective study."
- [26] Klauenberg & Sparber, 1984, Epilepsia: "A kindling-like effect induced by repeated exposure to heated water in rats."
- [28] Ullal et al., 1996, Seizure: "Hyperthermic seizures: An animal model for hot-water epilepsy."
- [35] Satishchandra et al., 2001, Epilepsia: "Inter-ictal and ictal 99 m TC ECD SPECT scan in hot-water epilepsy."
- [39] Ratnapriya et al., 2009, Hum Genet: 10q21.3-q22.3 locus.
- [40] Ratnapriya et al., 2009, Hum Genet: 4q24-q28 locus.
- [41] Audenaert et al., 2006, Hum Mutat: "Genes and loci involved in febrile seizures and related epilepsy syndromes."

Sources read: https://pmc.ncbi.nlm.nih.gov/articles/PMC3724060/ (only this URL was fetched).

The review article is in. I'm waiting on the abstracts reader, which is still running.

All 15 Europe PMC URLs returned HTTP 200 with JSON. Record 15 is the exception: its abstract was not in the readable part of the response, so I could not verify it or give verbatim quotes for it.

**1. PMID 28324217**
- Citation: Karan KR, Satishchandra P, Sinha S, Anand A. Rare SLC1A1 variants in hot water epilepsy. Hum Genet. 2017;136(6):693-703. doi:10.1007/s00439-017-1778-7
- Summary: Linkage mapping and whole-exome sequencing in a three-generation family found a missense SLC1A1 variant. Screening 98 unrelated families found three rare variants (p.Asp174Asn, p.Val251Ile, p.Ile304Met). All three affected glutamate uptake, glutamate kinetics and anion conductance in cultured cells.
- Quotes: "we found three rare variants, p.Asp174Asn, p.Val251Ile and p.Ile304Met in the gene"; "All three non-synonymous variants affected glutamate uptake"; "probands of 98 apparently unrelated HWE families"

**2. PMID 19266219**
- Citation: Ratnapriya R, Satishchandra P, Kumar SD, Gadre G, Reddy R, Anand A. A locus for autosomal dominant reflex epilepsy precipitated by hot water maps to chromosome 10q21.3-q22.3. Hum Genet. 2009;125(5-6):541-549. doi:10.1007/s00439-009-0648-3
- Summary: Linkage in a 10-member family gave Z(max) = 3.17 at theta 0 for D10S412. Five more families were analysed. The critical interval is about 15 Mb, bounded by D10S581 and D10S201. Candidate genes KCNMA1, VDAC2, SLC25A16 and SLC29A3 showed no pathogenic mutation.
- Quotes: "providing a two-point LOD score of 4.86 at theta = 0 and 60% penetrance for D10S412"; "three out of five families showing concordance for the disease haplotype"; "revealed no potentially pathogenic mutation"

**3. PMID 19597845**
- Citation: Ratnapriya R, Satishchandra P, Dilip S, Gadre G, Anand A. Familial autosomal dominant reflex epilepsy triggered by hot water maps to 4q24-q28. Hum Genet. 2009;126(5):677-683. doi:10.1007/s00439-009-0718-6
- Summary: Genome-wide linkage in a four-generation family gave a maximum two-point LOD of 3.50 (theta 0) at D4S402. The critical interval spans 22.5 cM, about 24 Mb. Candidates are NEUROG2, ANK2, UGT8 and CAMK2D.
- Quotes: "with the highest two-point LOD score of 3.50 at recombination value (theta) of 0 for the marker D4S402"; "The critical genetic interval spans 22.5 cM and corresponds to about 24 megabases of DNA"; "we performed a genome-wide linkage analysis in a four-generation family"

**4. PMID 24929679**
- Citation: Satishchandra P, Dilipkumar S, Subbakrishna DK, Sinha S. Intermittent clobazam prophylaxis in hot water epilepsy is safe and effective: a prospective study. Epilepsy Res. 2014;108(7):1238-1242. doi:10.1016/j.eplepsyres.2014.04.016
- Summary: 260 patients (M:F 194:66). In the 198 "HWE alone" patients, followed for a mean of 17.6 ± 10.6 months, 147 (74.2%) became completely seizure-free on clobazam and 12 (6.1%) had a >75% reduction. 39 (19.7%) needed additional AEDs. The abstract does not report adverse events, despite the title's "safe".
- Quotes: "One hundred and forty seven patients (74.2%) had excellent response with complete seizure freedom"; "Intermittent clobazam prophylaxis prior to head water bath might be a preferred mode of treatment of pure HWE"; "Additional AEDs are required if they have associated non-reflex unprovoked seizure"

**5. PMID 35180572**
- Citation: Balgetir F, Gönen M, Müngen E, Berilgen A, Müngen B. Long-term clinical course and prognosis of hot water epilepsy: 15-Year follow-up. Epilepsy Behav. 2022;129:108607. doi:10.1016/j.yebeh.2022.108607
- Summary: 50 patients (31 M, 19 F) followed for a mean of 17.63 ± 10.46 years. 38 (76%) had a good prognosis, including 18 (36%) in complete remission. Of 12 with poor prognosis (24%), only 1 (2%) was controlled with AEDs. Seizure frequency (p = 0.019) and spontaneous seizures outside bathing (p = 0.000) were linked to poor prognosis.
- Quotes: "Hot water epilepsy, as previously known, is not a self-limiting benign disease."; "Approximately ¾ of the cases have a good prognosis, but the rest are in the case of chronic epilepsy."; "The low response rate to antiepileptics' treatment suggests that the pathogenesis of the HWE may differ"

**6. PMID 33417183**
- Citation: Bharathi NK, Shivappa SK, Gowda VK, Shivalingaiah S, Benakappa A. Clinical, Demographic, and Electroencephalographic Profile of Hot-Water Epilepsy in Children. Indian J Pediatr. 2021;88(9):885-891. doi:10.1007/s12098-020-03570-y
- Summary: 68 children, male:female 2.4:1. Most common onset was age 1-5 years. Focal seizures with impaired awareness were 48.5%. EEG was abnormal in 13.2% and neuroimaging in 4.4% (incidental). Nonreflex seizures occurred in 35.3%. Clobazam before bathing controlled seizures in 85.7%.
- Quotes: "Clobazam before taking bath helped to achieve seizure control in 85.7% of the children."; "Nonreflex seizures occurred in 35.3% of the children with HWE"; "EEG and neuroimaging are normal in the majority of cases."

**7. PMID 22727658**
- Citation: Meghana A, Sinha S, Sathyaprabha TN, Subbakrishna DK, Satishchandra P. Hot water epilepsy clinical profile and treatment--a prospective study. Epilepsy Res. 2012;102(3):160-166. doi:10.1016/j.eplepsyres.2012.05.011
- Summary: 70 patients (M:F 55:15). 45 had "HWE alone" and 25 had spontaneous seizures. Onset age was similar (18.7 ± 10.2 vs 16.8 ± 10.3 years, p = 0.34). Seizure duration was longer in the spontaneous-seizure group (119.5 vs 69.9 months, p = 0.028). Interictal EEG showed epileptiform activity in 15 (21.4%). Of 39 on intermittent clobazam, 33 were seizure-free.
- Quotes: "About 3/4th subjects with HWE alone were seizure free with intermittent clobazam"; "There was increased duration of seizures among those with additional spontaneous seizure."; "inter-ictal EEG (n=70) showed epileptiform activities in 15 patients (21.4%)" — the abstract reads "Inter-ictal EEG (n=70) showed epileptiform activities in 15 patients (21.4%)."

**8. PMID 1291880**
- Citation: Gururaj G, Satishchandra P. Correlates of hot water epilepsy in rural south India: a descriptive study. Neuroepidemiology. 1992;11(4-6):173-179. doi:10.1159/000110929
- Summary: 78 cases from two rural satellite clinics. Male:female 3.6:1, most common at ages 26-35. 89% had more than 1-4 attacks/month. A past history of febrile convulsions was present in 27% and a family history in 18%. Reflex-to-nonreflex conversion occurred in 30.8%.
- Quotes: "The conversion of reflex to nonreflex epilepsy occurred in 30.8% of cases."; "HWE was common in the age group of 26-35 years with a male to female ratio of 3.6:1."; "Geographical clustering was observed in one of the centres."

**9. PMID 17085837**
- Citation: Ullal GR, Satishchandra P, Kalladka D, Rajashekar K, Archana K, Mahadevan A, Shankar SK. Kindling & mossy fibre sprouting in the rat hippocampus following hot water induced hyperthermic seizures. Indian J Med Res. 2006;124(3):331-342. No DOI in record.
- Summary: 36 male Wistar rats received hot-water sprays at 48-hour intervals. After 8-12 episodes, the rectal temperature threshold fell from 41.5 to 40.0 °C, seizure latency from 185 to 118 s, and hippocampal discharge duration rose from 15 to 140 s. Behavioural severity rose from grade 1 to 5. Timm's staining showed neuronal sprouting.
- Quotes: "Following 8-12 episodes of hot water stimulations there was progressive epileptic activity"; "Hyperthermic seizures induced by hot water in the rat model kindle as demonstrated by Timm's staining."; "provided a useful animal model for human hot water epilepsy"

**10. PMID 8902925**
- Citation: Ullal GR, Satishchandra P, Shankar SK. Hyperthermic seizures: an animal model for hot-water epilepsy. Seizure. 1996;5(3):221-228. doi:10.1016/s1059-1311(96)80040-9
- Summary: Wistar rats exposed to a 50-55 °C hot-water jet on the head for 8-10 minutes had seizures with hippocampal discharges of 34 s to 3 min. Seizure onset depended on rectal temperature of 41.5 °C and hippocampal temperature of 37 °C. The authors saw no clear evidence of kindling. Post-ictal cooling prevented later spontaneous seizures.
- Quotes: "Freely ambulant wistar adult rats of both sexes when exposed to a hot water jet on the head"; "Seizure initiation was noted to be critically dependent on the rectal temperature of 41.5 degrees C"; "There appeared to be no clear evidence for kindling phenomenon."

**11. PMID 11580768**
- Citation: Bebek N, Gürses C, Gokyigit A, Baykan B, Ozkara C, Dervent A. Hot water epilepsy: clinical and electrophysiologic findings based on 21 cases. Epilepsia. 2001;42(9):1180-1184. doi:10.1046/j.1528-1157.2001.31000.x
- Summary: 21 patients, male:female 3:1. Onset ranged from 19 months to 27 years (mean 12). Spontaneous seizures were present in 62%. Six reported self-induction and nine reported pleasure during seizures. Interictal EEG was abnormal in eight. All 12 neuroimaging studies were normal.
- Quotes: "HWE has a male preponderance, can be self-induced, is often done for pleasure"; "Spontaneous seizures were present in 62% of the cases."; "Hot water epilepsy should be classified separately among the epileptic syndromes."

**12. PMID 3338422**
- Citation: Satishchandra P, Shivaramakrishana A, Kaliaperumal VG, Schoenberg BS. Hot-water epilepsy: a variant of reflex epilepsy in southern India. Epilepsia. 1988;29(1):52-56. doi:10.1111/j.1528-1157.1988.tb05098.x
- Summary: 279 cases seen in Bangalore in 1980-1983. Male:female 2.6:1. Complex partial seizures were the main presentation (67.0%). HWE was 4.4% of complex partial and generalized tonic-clonic seizures. 25.4% developed nonreflex epilepsy within 1-3 years.
- Quotes: "We report 279 cases of HWE that were seen between 1980 to 1983 in Bangalore, South India."; "Complex partial seizures constituted the main clinical presentation (67.0%)"; "25.4% of our patients developed nonreflex epilepsy within 1-3 years"

**13. PMID 32846313**
- Citation: Kenchaiah R, Satishchandra P, Bhargava Goutham K, Dawn BR, Sain J, Kulanthaivelu K, Mundlamuri RC, Asranna A, Sinha S. Cortical-Subcortical morphometric signature of hot water epilepsy patients. Epilepsy Res. 2020;167:106436. doi:10.1016/j.eplepsyres.2020.106436
- Summary: MRI of 99 HWE patients and 50 age-matched controls, analysed with FreeSurfer surface-based morphometry. Results showed global bihemispheric cortical thinning, reduced left cortical volume, and reduced thalamic and left caudate volumes. Bilateral amygdala, nucleus ambiguus, right caudate and putamen volumes were increased. The authors suggest HWE may be a variant of mesial TLE.
- Quotes: "Ninety-nine people with HWE and 50 age-matched healthy controls underwent high resolution volumetric MRI brain."; "SBM revealed a global reduction in bihemispheric cortical thickness and left hemispheric cortical volume."; "That bilateral amygdala swelling occurs in HWE is a novel observation"

**14. PMID 22898675**
- Citation: Meghana A, Sathyaprabha TN, Sinha S, Satishchandra P. Cardiac autonomic dysfunction in drug naïve hot water epilepsy. Seizure. 2012;21(9):706-710. doi:10.1016/j.seizure.2012.07.014
- Summary: 45 drug-naive HWE patients (M:F 37:8, mean age 24.6 ± 10.1) were compared with 45 matched controls using 5-minute resting ECG heart rate variability. Patients had higher LF nu and LF/HF, indicating sympathetic predominance. RMSSD and HF nu were lower, indicating reduced parasympathetic activity.
- Quotes: "showed significant increase in LF nu"; "This study has demonstrated an impaired sympatho-vagal balance characterized by increased sympathetic activity"; "The present study supports the notion that the hypothalamus is involved in both"

**15. PMID 34078716**
- Citation: Accogli A, Wiegand G, Scala M, Cerminara C, Iacomino M, Riva A, Carlini B, Camerota L, Belcastro V, Prontera P, Fernández-Jaén A, Bebek N, Scudieri P, Baldassari S, Salpietro V, Novelli G, De Luca C, von Stülpnagel C, Kluger F, Kluger GJ, Wohlrab GC, Ramantani G, Lewis-Smith D, Thomas RH, Lai M, Verrotti A, Striano S, Depienne C, Minetti C, Benfenati F, Brancati F, Zara F, Striano P. Clinical and Genetic Features in Patients With Reflex Bathing Epilepsy. Neurology. doi:10.1212/wnl.0000000000012298. PMCID PMC8424500.
- Verified from the readable JSON: PMID 34078716, the title, the full author string, the DOI and the PMCID.
- Not verified: the journal, volume, pages and year (Neurology, 2021, 97(6):e577-e586) come only from the model-written summary of the truncated part, not from the verbatim JSON.
- Abstract: the response was truncated at about 40% of its length, and the abstract was in the unread portion. The model-written summary of that portion says SYN1 was screened in 12 individuals from 10 families with bathing-triggered seizures, that 8 distinct pathogenic or likely pathogenic variants and 2 variants of unknown significance were found (9 novel), and that none of 12 HWE individuals had SYN1 variants. These figures are not verified, and I have no verbatim quotes for this record.
- The summary's statement that the PMID was "not present" is wrong, since the readable JSON gives "pmid":"34078716".

Final URLs read (all HTTP 200, application/json):
1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28324217%20AND%20SRC:MED&resultType=core&format=json
2. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19266219%20AND%20SRC:MED&resultType=core&format=json
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:19597845%20AND%20SRC:MED&resultType=core&format=json
4. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24929679%20AND%20SRC:MED&resultType=core&format=json
5. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35180572%20AND%20SRC:MED&resultType=core&format=json
6. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33417183%20AND%20SRC:MED&resultType=core&format=json
7. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22727658%20AND%20SRC:MED&resultType=core&format=json
8. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:1291880%20AND%20SRC:MED&resultType=core&format=json
9. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17085837%20AND%20SRC:MED&resultType=core&format=json
10. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8902925%20AND%20SRC:MED&resultType=core&format=json
11. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:11580768%20AND%20SRC:MED&resultType=core&format=json
12. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:3338422%20AND%20SRC:MED&resultType=core&format=json
13. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32846313%20AND%20SRC:MED&resultType=core&format=json
14. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22898675%20AND%20SRC:MED&resultType=core&format=json
15. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34078716%20AND%20SRC:MED&resultType=core&format=json

# Hot Water Epilepsy (MONDO:0013229): research report

**Scope and interpretation.** MONDO:0013229 is the umbrella entry "hot water reflex epilepsy". The NIH GARD record (GARD:0017028) cross-references it to ORPHA:166412 and to the OMIM phenotypic series PS613339. That series groups two linkage loci: HWE1 (OMIM 613339, 10q21.3–q22.3) and HWE2 (OMIM 613340, 4q24–q28). The template gives no causal gene. GARD lists **SLC1A1** as the causal gene for this MONDO entry, with autosomal dominant inheritance ([GARD 17028](https://rarediseases.info.nih.gov/assets/singles/17028.json)). The primary evidence is Karan et al. 2017 (PMID 28324217). This report therefore treats SLC1A1 as the gene most directly implicated. It also notes that the genetics is heterogeneous and largely unresolved.

**Evidence limits.**
- Most clinical data come from one centre: NIMHANS in Bangalore, South India.
- Abstract quotes were taken from Europe PMC records retrieved in this session.
- Ontology term *labels* are suggestions. Their numeric IDs were not retrieved in this session and need to be checked before curation.
- Identifiers I did not retrieve (HGNC ID, NCBI Gene ID, the OMIM gene number for SLC1A1, ICD-11 code) are marked "not retrieved".

---

## 1. Disease information

**Overview.** Hot water epilepsy (HWE) is a reflex epilepsy. Seizures are triggered by bathing with hot water, usually by pouring hot water (about 40–50 °C) over the head.
- GARD/MONDO definition: "characterized by the onset of generalized or focal seizures following immersion of the head in hot water" ([GARD](https://rarediseases.info.nih.gov/assets/singles/17028.json)).
- The largest series comes from South India, where head-bathing is a cultural practice: "We report 279 cases of HWE that were seen between 1980 to 1983 in Bangalore, South India" (PMID 3338422; Satishchandra et al., *Epilepsia* 1988).
- HWE was first described in 1945 from New Zealand. Mani et al. characterised it in India (PMIDs 5709924, 4463542). These points are from the review by Satishchandra & Sinha 2013 (PMID 23956550; [PMC3724060](https://pmc.ncbi.nlm.nih.gov/articles/PMC3724060/)).
- Classification: "The classification proposed by the International League Against Epilepsy task force in 2001 includes HWE under the reflex epilepsies" (PMID 23956550).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0013229 (hot water reflex epilepsy) | GARD |
| OMIM | Phenotypic series PS613339; HWE1 613339; HWE2 613340 | GARD; [MGI](https://www.informatics.jax.org/disease/OMIM:613339) |
| Orphanet | ORPHA:166412 | GARD |
| GARD | 0017028 | GARD |
| DOID | DOID:0081104 (per GARD); DOID:0081106 = "hot water epilepsy 1" (per MGI) | GARD / MGI |
| UMLS / MedGen | C4706506 / MedGen 1631373 | GARD |
| SNOMED CT | 230454005; 763534009 | GARD |
| ICD-10 | G40.8 (per PhenoDis mirror; GARD lists none) | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1156) |
| ICD-11, MeSH | Not retrieved / no specific MeSH heading found | — |

**Synonyms.** Epilepsy, hot water; hot water epilepsy; hot water reflex epilepsy; hot-water epilepsy. "Water-immersion epilepsy" and "bathing epilepsy" are older or overlapping terms (PMID 23956550). Bathing epilepsy is now regarded as a distinct, SYN1-related entity (Section 10).

**Data provenance.** Disease-level, aggregated resources (GARD, Orphanet, OMIM) plus published case series and cohorts. No EHR-derived data were found.

---

## 2. Etiology

**Causal factors.** HWE is multifactorial. A genetic predisposition (autosomal dominant with incomplete penetrance in some families) acts together with an obligatory environmental trigger: hot water on the scalp.
- The working hypothesis in the review is "an aberrant thermoregulatory system" that is "genetically determined," possibly with environmental influence (PMID 23956550).

**Genetic risk factors**
- **SLC1A1 rare variants.** Linkage mapping plus exome sequencing in a three-generation family found a missense SLC1A1 variant. Screening "probands of 98 apparently unrelated HWE families" then found "three rare variants, p.Asp174Asn, p.Val251Ile and p.Ile304Met in the gene" (PMID 28324217; Karan et al., *Hum Genet* 2017).
- **HWE1 locus, 10q21.3–q22.3.** The family-wide result was "a two-point LOD score of 4.86 at theta = 0 and 60% penetrance for D10S412". Sequencing of candidate genes (KCNMA1, VDAC2, SLC25A16, SLC29A3) "revealed no potentially pathogenic mutation" (PMID 19266219; Ratnapriya et al. 2009).
- **HWE2 locus, 4q24–q28.** The top result was "the highest two-point LOD score of 3.50 at recombination value (theta) of 0 for the marker D4S402". The interval is about 24 Mb, with positional candidates NEUROG2, ANK2, UGT8 and CAMK2D (PMID 19597845).
- **Third locus, 9p24.3–p23.** LOD 3.42 at D9S286 in one family, reported in the review (PMID 23956550). No separate primary PMID was retrieved.
- **ZGRF1 c.1805C>T (p.Thr602Ile).** Reported to co-segregate in the 4q-linked family. This is a bioRxiv preprint only ([bioRxiv 728188](https://www.biorxiv.org/content/10.1101/728188.full.pdf)) and its peer-reviewed status was not confirmed.
- **Family history.** 7–22.6% of cases (PMID 23956550); 18% in a rural survey (PMID 1291880).
- **Personal history of febrile convulsions.** 11–27% of Indian patients (PMIDs 1291880, 23956550).

**Environmental and demographic risk factors**
- Bathing by pouring hot water (40–50 °C) over the head, a regional custom in South India (PMID 23956550).
- Male sex: M:F ratios of 2.6:1 (PMID 3338422), 3.6:1 (PMID 1291880) and 3:1 in Turkey (PMID 11580768).
- Childhood and young-adult age.

**Protective factors.** No genetic protective factors have been reported. Environmentally, lukewarm water and avoiding hot water on the head prevent attacks in most patients, though "10 used had seizures while pouring even luke warm water" (PMID 23956550, citing PMID 22727658).

**Gene–environment interaction.** HWE requires an external thermal/tactile trigger acting on a genetically susceptible brain. The authors propose a founder effect or genetic heterogeneity with gene–environment interaction to explain the high prevalence in South India (PMID 23956550). There are no formal GxE studies, and nothing relevant was found in CTD.

---

## 3. Phenotypes

| Phenotype | Suggested HPO label | Frequency / characteristics | Evidence |
|---|---|---|---|
| Reflex seizures triggered by hot water on the head | Reflex seizure (bathing-triggered) | 100% (defining). Each seizure lasts 30 s–3 min, at the start or end of the bath | PMID 23956550 |
| Focal impaired-awareness (complex partial) seizures | Focal impaired awareness seizure | 67.0% (PMID 3338422); 48.5% in children (PMID 33417183); 58.5% CPS in "HWE alone" (PMID 22727658, via review) | |
| Secondary generalisation / bilateral tonic-clonic seizures | Focal to bilateral tonic-clonic seizure; Generalized tonic-clonic seizure | About one-third have primary GTCS (PMID 23956550); 41.5% CPS with secondary generalisation (PMID 22727658) | |
| Aura of fear; dazed look; automatisms | Ictal fear; Automatism | Common; "dazed look, sense of fear, irrelevant speech" | PMID 23956550 |
| Pleasurable aura / self-induction | Self-induced seizures (behavioural) | 32.8% (23/70) in PMID 22727658; 6/21 self-induced and 9/21 reported pleasure in PMID 11580768 | |
| Later spontaneous (non-reflex) seizures | Seizure (unprovoked) | 25.4% within 1–3 years (PMID 3338422); 30.8% (PMID 1291880); 35.3% in children (PMID 33417183); 62% in a Turkish series (PMID 11580768); 16–38% overall (PMID 23956550) | |
| Postictal headache and sleep | Postictal headache; Postictal sleep | Common; no neurological deficits | PMID 23956550 |
| Interictal EEG abnormality | EEG abnormality; Interictal epileptiform activity | Epileptiform activity in 21.4% (PMID 22727658); abnormal in 13.2% of children (PMID 33417183); 15–20% diffuse (PMID 23956550) | |
| Autonomic dysfunction (sympathetic predominance) | Autonomic dysregulation | "impaired sympatho-vagal balance characterized by increased sympathetic activity" in 45 drug-naive patients | PMID 22898675 |
| Exaggerated ear temperature rise when bathing | Hyperthermia (episodic) | Rise of 2–3 °F within about 2 min, with slow recovery (10–12 min) | PMID 23956550 |
| History of febrile seizures | Febrile seizures | 11–27% | PMIDs 1291880, 23956550 |

**Onset, severity and course**
- Onset is most often in childhood. One paediatric series found onset most often at 1–5 years (PMID 33417183). In the Meghana series, the mean onset age was 18.7 ± 10.2 years (PMID 22727658). The full range in a Turkish series was 19 months to 27 years (PMID 11580768).
- Seizures are episodic, and their frequency "depends on the frequency of head bathing" (PMID 23956550).
- Severity ranges from mild (pure HWE) to chronic epilepsy (Section 11).

**Quality of life.** No EQ-5D, SF-36 or HWE-specific quality-of-life studies were found. The likely impact comes from bathing restrictions, self-induction behaviour and the development of non-reflex epilepsy. This is inferred, not measured.

---

## 4. Genetic / molecular information

**SLC1A1** (solute carrier family 1 member 1; neuronal glutamate transporter EAAT3/EAAC1). HGNC ID, NCBI Gene ID and OMIM gene number were not retrieved in this session.
- Variants: p.Asp174Asn, p.Val251Ile and p.Ile304Met (germline missense; heterozygous, autosomal dominant segregation). In addition, the index family carries a missense variant whose nomenclature was not retrieved (PMID 28324217).
- Functional effect (in vitro): "All three non-synonymous variants affected glutamate uptake"; they "exhibited altered glutamate kinetics and anion conductance properties of SLC1A1" (PMID 28324217). SLC1A1 is described as "a neuronal glutamate transporter which limits excitotoxicity" (abstract text as surfaced in search, [doi:10.1007/s00439-017-1778-7](https://dx.doi.org/10.1007/s00439-017-1778-7)). The direction of the effect (loss vs gain of function) is variant-specific and is not summarised in the retrieved abstract.
- ClinVar/ACMG classifications and gnomAD allele frequencies were not retrieved. The paper describes the variants as "rare".
- Somatic vs germline: germline.

**Other loci and genes**
- HWE1 and HWE2: no gene identified in OMIM.
- Candidate genes sequenced with no causal coding variant found: KCNMA1, VDAC2, SLC25A16, SLC29A3, SLC39A8 and TRPC3 (PMIDs 19266219, 23956550).
- SYN1 variants have been discussed in HWE ("Hot water epilepsy and SYN1 variants," PMID 30390306; letter, no abstract). However, SYN1 is mainly the cause of X-linked *bathing* epilepsy (PMIDs 26096837, 34078716). In the Accogli cohort, SYN1 screening of HWE individuals reportedly found no variants, but this result could not be verified verbatim in this session.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported for HWE.
- Isolated case reports describe HWE occurring alongside syndromes: White-Sutton syndrome (POGZ) with SHOX variants (PMID 33837909), McCune-Albright syndrome (PMID 18706835), macrocephaly-capillary malformation syndrome (PMID 26625665) and pachygyria (PMID 21932090). These are coincident or symptomatic associations, not established causes.

---

## 5. Environmental information

- **Trigger.** Hot water (40–50 °C) poured over the head from a bucket by mug, with head washing every 2–15 days in South India (PMID 23956550). Hot towels, sauna and hot air did not provoke seizures in the laboratory. The trigger therefore appears to need scalp–water contact plus temperature (PMID 23956550, citing Stensman & Ursing 1971).
- **Lower temperatures.** HWE "occurring at temperature below the core temperature" has been reported (PMID 16376042).
- **Lifestyle.** Cultural bathing practice; self-induction for pleasure (PMID 16877047; PMID 11580768).
- **Infectious agents.** Not applicable.
- **Toxins.** None known.

---

## 6. Mechanism / pathophysiology

**Causal chain**
1. A germline susceptibility exists: heterozygous SLC1A1 missense variants in some families (PMID 28324217), or unidentified genes at 10q/4q/9p (PMIDs 19266219, 19597845). This **leads to** altered neuronal glutamate transport. This step is demonstrated in vitro for the SLC1A1 variants.
2. Altered glutamate clearance (changed uptake, kinetics and anion conductance) **is proposed to result in** greater synaptic glutamate and neuronal hyperexcitability. This is *inferred*; it has not been shown in vivo.
3. Separately (a branch), an "aberrant thermoregulatory system" **results in** an exaggerated, slowly recovering rise in head temperature during a hot-water bath: 2–3 °F within about 2 min, versus 0.5–0.6 °F in controls (PMID 23956550). This is demonstrated in humans by ear-canal thermistor. Autonomic data (sympathetic predominance, PMID 22898675) are taken to *suggest* hypothalamic involvement. This is inferred.
4. Thermal and tactile stimulation of the scalp in a susceptible brain **triggers** focal seizures that start in mesial temporal and hypothalamic structures. Ictal SPECT showed "ictal hypermetabolic uptake in the medial temporal structures and hypothalamus" (left in 3, right in 2 patients; PMID 23956550, citing Satishchandra et al. 2001). MRI morphometry supports limbic involvement: "That bilateral amygdala swelling occurs in HWE is a novel observation" (PMID 32846313).
5. Repeated stimulation **leads to** "hyperthermic kindling". In rats, "Following 8–12 episodes of hot water stimulations there was progressive epileptic activity," with mossy-fibre sprouting on Timm staining (PMID 17085837). In humans this is *inferred*, and the review itself calls human kindling "still controversial" (PMID 23956550).
6. Kindled limbic networks **result in** spontaneous non-reflex seizures in 16–38% of patients and in chronic epilepsy in about 24% (PMIDs 23956550, 35180572).

**Other mechanism categories**
- **Molecular pathways:** glutamatergic synaptic transmission; glutamate reuptake.
- **Protein dysfunction:** altered transporter kinetics and anion conductance (SLC1A1).
- **Immune, metabolic, transcriptomic, proteomic and single-cell data:** none reported.
- **Suggested GO terms (labels):** L-glutamate import across plasma membrane; chemical synaptic transmission; regulation of neuronal synaptic plasticity; temperature homeostasis; axonogenesis/sprouting (mossy fibre).
- **Suggested CL terms:** glutamatergic neuron; dentate granule cell (mossy fibres); hippocampal pyramidal neuron; hypothalamic neuron.

---

## 7. Anatomical structures affected

- **System:** nervous system. Structure is normal in most patients: CT/MRI "negated the presence of any focal structural lesions in the majority" (PMID 23956550). All 12 scans were normal in PMID 11580768.
- **Sites (suggested UBERON labels):**
  - Medial temporal lobe, hippocampus, amygdala and hypothalamus (SPECT; PMID 23956550).
  - Thalamus and caudate: volumes reduced. Amygdala, putamen and right caudate: volumes increased (PMID 32846313).
  - Cerebral cortex: global bihemispheric thinning (PMID 32846313).
  - Scalp/head skin as the receptive trigger site.
- **Secondary involvement:** cardiac autonomic regulation (HRV changes; PMID 22898675).
- **Lateralisation:** variable. Ictal onset was left in 3 and right in 2 SPECT cases. Volume loss in the morphometry study was predominantly left-hemispheric (PMID 32846313).
- **Subcellular (suggested GO CC labels):** neuronal plasma membrane and presynaptic/postsynaptic membrane, where EAAT3 acts.

---

## 8. Temporal development

- **Onset:** infancy to young adulthood. It is mostly paediatric (1–5 years in one paediatric cohort, PMID 33417183). In the rural survey the commonest affected age group was 26–35 years (PMID 1291880). Onset is acute and episodic, tied to bathing.
- **Course:** Some patients stay in a reflex-only phase. Others progress to non-reflex seizures within 1–3 years (25.4%, PMID 3338422), at a mean interval of 33.9 months (PMID 23956550).
- **Remission:** Over 15 years, "18 (36%) in complete remission" (PMID 35180572).
- **Long-term outlook:** "Hot water epilepsy, as previously known, is not a self-limiting benign disease" (PMID 35180572). Older literature called it "benign" (PMID 10695897).
- **Critical period:** early intervention (avoiding the trigger and using prophylaxis) before kindling and non-reflex seizures develop. This is inferred.

---

## 9. Inheritance and population

- **Prevalence:**
  - Bangalore house-to-house survey (102,557 people): HWE was "6.9% of all epilepsies," with a prevalence of 60/100,000. This figure is unpublished and cited in the review (PMID 23956550).
  - Yelandur (rural Karnataka): 255/100,000 (PMID 23956550).
  - Hospital data: HWE was 4.4% of patients with complex partial and generalised tonic-clonic seizures (PMID 3338422).
  - Orphanet/PhenoDis: no prevalence data.
- **Incidence:** not available.
- **Inheritance:** mostly sporadic. Some families show autosomal dominant inheritance with incomplete penetrance (60% modelled; PMID 19266219). GARD lists autosomal dominant.
- **Not reported:** anticipation, mosaicism, carrier frequency.
- **Founder effect:** proposed for South India, not proven (PMID 23956550).
- **Twins:** a monozygotic co-twin case has been reported (PMID 118095).
- **Geography:** clustered in South India (Karnataka districts Mandya 30.5%, Ramanagara 30.0%, Mysore 15.2%; PMID 23956550). "Geographical clustering was observed in one of the centres" (PMID 1291880). Cases are also reported from Turkey (PMIDs 11580768, 16698323, 35180572), Japan, Europe and the Americas (PMIDs 15578219, 18367432, 10695897).
- **Sex ratio:** male-predominant, 2–3.6:1.

---

## 10. Diagnostics

- **Clinical diagnosis:** a history of seizures triggered by hot-water bathing. Video documentation or in-laboratory provocation can be used (PMID 23956550).
- **EEG:** interictal EEG is mostly normal; "EEG and neuroimaging are normal in the majority of cases" (PMID 33417183). When abnormal, findings are fronto-temporal or anterior temporal. Reported ictal EEG patterns include temporal rhythmic delta and bilateral spikes (PMID 23956550; PMID 1344769).
- **Imaging:** MRI is mostly normal and serves to exclude symptomatic lesions such as cortical malformations or cysts (PMIDs 15351089, 16546449, 8411782). Ictal SPECT is a research tool (PMID 25506178). Simultaneous EEG-fMRI has been used in research (PMID 24691294).
- **Laboratory tests and biomarkers:** none.
- **Genetic testing:** no guideline exists, and there is no dedicated clinical panel. Options:
  - Epilepsy exome or genome sequencing in familial cases, looking for SLC1A1 variants.
  - SYN1 testing when the phenotype fits bathing epilepsy: males, shower or immersion triggers, possible neurodevelopmental features.
  - CMA, karyotype, mtDNA and repeat-expansion testing are not indicated unless there are syndromic features.
- **Differential diagnosis:**
  - SYN1-related X-linked bathing/reflex epilepsy, which "should be classified separately" according to some authors (PMIDs 26096837, 34078716).
  - Febrile seizures and Dravet syndrome (hyperthermia-sensitive).
  - Syncope (e.g., bath-related vasovagal events).
  - Psychogenic "pseudo hot water epilepsy" (PMID 23825849).
  - Symptomatic epilepsy due to structural lesions.
- **Screening:** none.

---

## 11. Outcome / prognosis

- **Mortality:** no deaths or survival data reported.
- **Prognosis (15-year follow-up, n=50):** "Approximately ¾ of the cases have a good prognosis, but the rest are in the case of chronic epilepsy." Poor prognosis was linked to seizure frequency (p=0.019) and spontaneous seizures (p<0.001). Only 1 of the 12 poor-prognosis patients was controlled with AEDs (PMID 35180572).
- **Prognostic factors:** additional spontaneous seizures and longer seizure duration (119.5 vs 69.9 months; PMID 22727658); high seizure frequency (PMID 35180572).
- **Complications:** conversion to non-reflex epilepsy; injury during seizures. The review does not quantify injury.
- **Quality of life:** no QoL measures published.

---

## 12. Treatment

| Intervention (suggested NCIT label) | Evidence |
|---|---|
| Trigger avoidance / lukewarm water (behavioural modification) | Standard advice for all patients (PMID 23956550) |
| **Intermittent clobazam prophylaxis** (5–10 mg orally, 1–2 h before a head bath; benzodiazepine GABA-A positive modulator) | In 198 pure HWE patients: "147 patients (74.2%) had excellent response with complete seizure freedom"; 6.1% had >75% reduction; 19.7% needed additional AEDs. "Intermittent clobazam prophylaxis prior to head water bath might be a preferred mode of treatment of pure HWE" (PMID 24929679). Children: "Clobazam before taking bath helped to achieve seizure control in 85.7%" (PMID 33417183). 33/39 (84.6%) seizure-free in PMID 22727658. Earlier report: PMID 12693453. Daily clobazam case: PMID 26959518 |
| Continuous AEDs (carbamazepine, phenytoin) | For HWE with non-reflex seizures: "Additional AEDs are required if they have associated non-reflex unprovoked seizure" (PMID 24929679). With conventional AEDs, 60% were controlled and 18.3% had ≥50% reduction (n=208; PMID 23956550) |
| Behavioural psychotherapy | For pseudo-HWE (PMID 23825849) |

- **Adverse events:** the clobazam study abstract does not report them.
- **Pharmacogenomics, gene/cell/RNA therapy, surgery, clinical trials (NCT):** none found.
- **Treatment algorithm** (synthesised from PMIDs 23956550 and 24929679):
  1. Avoid the trigger and use lukewarm water.
  2. If attacks persist, add intermittent clobazam before bathing.
  3. If non-reflex seizures develop, add continuous AEDs.

---

## 13. Prevention

- **Primary:** none established.
- **Secondary / tertiary:**
  - Avoid hot water on the head and use lukewarm water.
  - Intermittent clobazam prophylaxis.
  - Counsel against self-induction (PMID 16877047).
  - Early control may limit kindling and progression to non-reflex seizures. This is inferred.
- **Public health:** health education about bathing practices in endemic South Indian districts. Suggested by geographic clustering (PMID 1291880), but no intervention studies exist.
- **Genetic counselling:** for familial cases, empirical autosomal dominant risk with reduced penetrance. No prenatal or preimplantation testing is indicated.
- **Vaccination:** not applicable.

---

## 14. Other species / natural disease

- No naturally occurring hot-water-triggered epilepsy in animals was found, including in OMIA.
- No breed associations were found.
- Orthologue IDs for SLC1A1 (e.g., mouse *Slc1a1*) were not retrieved in this session.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

- **Rat hyperthermic seizure model (induced).**
  - Wistar rats exposed to a hot-water jet on the head had seizures with hippocampal discharges. "Seizure initiation was noted to be critically dependent on the rectal temperature of 41.5 degrees C"; at that stage, "There appeared to be no clear evidence for kindling phenomenon" (PMID 8902925; Ullal et al., *Seizure* 1996).
  - With repeated sprays at 48-h intervals, the threshold fell from 41.5 to 40.0 °C, latency fell from 185 to 118 s, and afterdischarges rose from 15 to 140 s. "Hyperthermic seizures induced by hot water in the rat model kindle as demonstrated by Timm's staining" (PMID 17085837).
  - AED and calcium channel blocker testing in the model: PMID 9055098.
  - Earlier work by Klauenberg & Sparber (1984) described a kindling-like effect of heated water in rats (cited in PMID 23956550).
- **Recapitulation:** good for the trigger, temperature dependence and limbic seizures. Limitations: no genetic basis; the model uses adult rats, whereas most human onset is in childhood; and progression in humans is not proven.
- **Genetic models:** no SLC1A1 knock-in mouse modelled on the HWE variants was found. MGI lists no models for OMIM:613339 ([MGI](https://www.informatics.jax.org/disease/OMIM:613339)).
- **In vitro:** cell-based glutamate uptake and electrophysiology assays of the SLC1A1 variants (PMID 28324217).
- **Computational:** fold-prediction modelling of "Bdm1", a probable α/β hydrolase "associated with hot water epilepsy" (PMID 12638006). Its relevance is unclear.

---

## Key references (PMIDs)

**Genetics**
- 28324217 — Karan et al. 2017, *Hum Genet*: SLC1A1 variants
- 19266219 — Ratnapriya et al. 2009: 10q locus
- 19597845 — Ratnapriya et al. 2009: 4q locus
- 30390306 — Peron et al. 2018: HWE and SYN1 variants
- 34078716 — Accogli et al. 2021: bathing epilepsy and SYN1
- 26096837 — Nguyen et al. 2015: X-linked focal epilepsy with reflex bathing seizures

**Clinical cohorts and epidemiology**
- 3338422 — Satishchandra et al. 1988: 279 Bangalore cases
- 1291880 — Gururaj & Satishchandra 1992: rural South India
- 11580768 — Bebek et al. 2001: 21 Turkish cases
- 22727658 — Meghana et al. 2012: prospective clinical profile and treatment
- 33417183 — Bharathi et al. 2021: children
- 35180572 — Balgetir et al. 2022: 15-year follow-up
- 23956550 — Satishchandra & Sinha 2013: review

**Treatment**
- 24929679 — Satishchandra et al. 2014: intermittent clobazam
- 12693453 — Dhanaraj & Jayavelu 2003: prophylactic clobazam

**Mechanism and imaging**
- 22898675 — Meghana et al. 2012: cardiac autonomic dysfunction
- 32846313 — Kenchaiah et al. 2020: MRI morphometry
- 25506178 — Patel et al. 2014: SPECT

**Models**
- 8902925 — Ullal et al. 1996: rat model
- 17085837 — Ullal et al. 2006: kindling and mossy fibre sprouting
- 9055098 — Ullal et al. 1996: AEDs and calcium channel blocker in the model

**Sources:**
- [GARD 17028](https://rarediseases.info.nih.gov/assets/singles/17028.json)
- [MGI OMIM:613339](https://www.informatics.jax.org/disease/OMIM:613339)
- [PMC3724060](https://pmc.ncbi.nlm.nih.gov/articles/PMC3724060/)
- [Karan 2017, doi:10.1007/s00439-017-1778-7](https://dx.doi.org/10.1007/s00439-017-1778-7)
- [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1156)
- [bioRxiv 728188](https://www.biorxiv.org/content/10.1101/728188.full.pdf)
- [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22hot%20water%20epilepsy%22)
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 22 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 50 |
| On topic | 36 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22727658` *(abstract only)*: "10 used had seizures while pouring even luke warm water"
  - closest text in source: "The duration of seizures were more in HWE with spontaneous seizure group: 119.5±66.9 months compared to HWE alone: 69.9±13.8 months (p=0.028)"
- `PMID:35180572` *(abstract only)*: "18 (36%) in complete remission"
  - closest text in source: "18 (36%) of them achieved complete remission, who did not require preventive measures"
- `PMID:12638006` *(abstract only)*: "associated with hot water epilepsy"
  - closest text in source: "Hot water epilepsy (HWE) is a benign and rare form of reflex epilepsy that occurs most commonly in humans"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s00439-017-1778-7`: "a neuronal glutamate transporter which limits excitotoxicity"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `GARD`, `ORPHA`, `OMIM`.

3 of 21 terms resolved to a current term; the rest could not be looked up either way.