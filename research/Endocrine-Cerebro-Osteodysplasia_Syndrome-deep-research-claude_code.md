---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-26T21:20:17.819055'
end_time: '2026-12-26T21:31:40.424239'
duration_seconds: 682.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Endocrine-Cerebro-Osteodysplasia Syndrome
  mondo_id: MONDO:0012980
  category: Mendelian
  causal_genes: CILK1
  omim_id: OMIM:612651
  synonyms: ECO syndrome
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
  - claude-opus-5-6
  web_search_requests: 9
  num_turns: 33
  total_cost_usd: 1.9574619150000003
  session_id: 50e7f8b6-c0c1-4a7f-a258-58aaee93fd6f
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 265
  retrieval_calls: 260
  assistant_text_blocks: 2
citation_count: 44
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 17
  relevance_assessed: 32
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 115
  verified: 99
  not_found: 0
  obsolete: 0
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 73
  labels_matching: 73
  not_configured: 3
  not_configured_terms:
  - OMIM:612651
  - MGI:1934157
  - RGD:71050
  service_unreachable: 10
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Endocrine-Cerebro-Osteodysplasia Syndrome
- **MONDO ID:** MONDO:0012980 (if available)
- **Causal gene(s):** CILK1
- **OMIM:** OMIM:612651
- **Synonyms:** ECO syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Endocrine-Cerebro-Osteodysplasia Syndrome** covering all of the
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

PubMed and PMC web pages are now refusing automated visits, so I'm switching to the literature APIs built for programmatic access: Europe PMC and NCBI E-utilities.

# Endocrine-Cerebro-Osteodysplasia (ECO) Syndrome: Disease Characteristics Report

**Scope and access**
- Endocrine-cerebro-osteodysplasia syndrome is MONDO:0012980 (endocrine-cerebro-osteodysplasia syndrome), OMIM 612651. It is caused by biallelic germline variants in **CILK1**, HGNC:21219 (CILK1), formerly *ICK* (intestinal cell kinase).
- "ICK" and "CILK1" are the same gene. Most ECO papers use the old symbol.
- I read the full text of the second-family paper (Oud 2016) and most of the CILK1 cranioectodermal dysplasia paper (Sezer 2025).
- For the founding paper (Lahiry 2009), the short-rib polydactyly paper (Taylor 2016) and the knockout mouse paper (Moon 2014), I could read only the abstracts. Clinical detail from Lahiry 2009 comes second-hand from Oud 2016, HPO annotations and OMIM search extracts.
- The Orphanet, OMIM and GeneReviews pages blocked direct access. Statements from OMIM and GeneReviews come from search extracts and are labelled as such.
- Evidence types are tagged **[human]**, **[mouse]**, **[in vitro]**, **[C. elegans]**, **[database]** or **[inference]**.

---

## 1. Disease Information

**Overview.** ECO is an ultra-rare, autosomal recessive, perinatally lethal skeletal ciliopathy. It combines severe limb shortening and polydactyly with brain malformation, orofacial clefting, and pituitary and adrenal absence or hypoplasia.
- The founding report calls it "a previously unidentified neonatal lethal recessive disorder with multiple anomalies" ([PMID:19185282](https://pubmed.ncbi.nlm.nih.gov/19185282/), 2009) [human].
- The second report supports "confirming that ECO syndrome is a severe ciliopathy" ([PMID:27069622](https://pubmed.ncbi.nlm.nih.gov/27069622/), 2016) [human, in vitro].

**Identifiers** ([OLS4 MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012980))

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0012980 (endocrine-cerebro-osteodysplasia syndrome) |
| OMIM phenotype / gene | 612651 / 612325 |
| Orphanet | 199332 |
| MeSH | C567210 |
| UMLS / MedGen | C2675227 / 390740 |
| GARD | 0017094 |
| Disease Ontology | 0060641 |
| SNOMED CT | 723309006 |
| ICD-11 foundation | 413985102 |
| ICD-10 | Q87.8 (search extract of [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1796); not directly verified) |

**Synonyms:** ECO syndrome; ECO; endocrine-cerebroosteodysplasia.

**Data source type.** The evidence is individual-level: published pedigrees and case reports, later aggregated by OMIM, HPO and Orphanet. I found no registry, EHR cohort or natural history study.

---

## 2. Etiology

**Causal factor.** The cause is monogenic: homozygous loss-of-function or hypomorphic missense variants in the CILK1 kinase domain.
- Sezer et al. state: "Biallelic variants in the catalytic domain are associated with lethal skeletal dysplasia" ([PMID:40615527](https://pubmed.ncbi.nlm.nih.gov/40615527/), 2025) [human].

**Genetic risk factors**
- Having two carrier parents.
- Consanguinity: the Turkish parents were consanguineous ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)).
- Old Order Amish ancestry, through the p.Arg272Gln founder allele (Section 9).

**Modifier genes.** None are established for ECO. For the milder CILK1 cranioectodermal dysplasia, the authors propose IFT122, IFT52 and GLI3 as possible modifiers, without evidence of effect ([PMC12479750](https://pmc.ncbi.nlm.nih.gov/articles/PMC12479750/)).

**Environmental risk, protective factors and gene-environment interaction.** I found no reports for this disease.

---

## 3. Phenotypes

**Onset and course (all features).** Onset is antenatal in 6/6 annotated infants, HP:0030674 (Antenatal onset) ([HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:612651)). The malformations are congenital and structural. Because all confirmed cases were lethal, per-phenotype progression and quality-of-life measures do not apply.

**How to read the table**
- "Amish" counts are from Table 1 of Oud 2016, which updates Lahiry 2009 and adds one new individual ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)).
- Denominators vary because not every infant was examined for every feature. CNS and endocrine denominators are especially small.
- "Turkish" is the single p.Gly120Cys fetus.

| Feature | Suggested term | Amish | Turkish fetus |
|---|---|---|---|
| **Limbs and skeleton** | | | |
| Micromelia | HP:0002983 (Micromelia) | 7/7 | + severe |
| Postaxial polydactyly | HP:0100259 (Postaxial polydactyly) | 6/6 | + hands, seven digits |
| Preaxial foot polydactyly | HP:0001841 (Preaxial foot polydactyly) | absent | + seven digits |
| Brachydactyly | HP:0001156 (Brachydactyly) | 6/6 | + severe |
| Syndactyly | HP:0001159 (Syndactyly) | 7/7 | + all four limbs |
| Bowed forearms | HP:0003956 (Bowed forearm bones) | 6/6 | + |
| Ulnar deviation of hands | HP:0009487 (Ulnar deviation of the hand) | 6/6 | absent |
| Sandal gap | HP:0001852 (Sandal gap) | 6/6 | absent |
| Lower-leg bowing | HP:0002982 (Tibial bowing) | 2/6 | absent |
| Talipes | HP:0001762 (Talipes equinovarus) | absent | + |
| Narrow chest | HP:0000774 (Narrow chest) | 1/6 | + |
| Short ribs | HP:0000773 (Short ribs) | not listed | + |
| Small ilia | HP:0000946 (Hypoplastic ilia) | 1/1 | + |
| **Craniofacial** | | | |
| Midface hypoplasia | HP:0011800 (Midface retrusion) | 6/6 | + |
| Micrognathia | HP:0000347 (Micrognathia) | 6/6 | + |
| Cleft palate | HP:0009099 (Median cleft palate) | 5/6 midline | cleft soft palate |
| Cleft lip | HP:0000161 (Median cleft upper lip); HP:0100336 (Bilateral cleft lip) | midline 5/7; bilateral 2/7 | midline notch |
| Deep-set eyes | HP:0000490 (Deeply set eye) | 5/5 | + |
| Microphthalmia | HP:0000568 (Microphthalmia) | 4/6 | + |
| Retinal dysplasia | HP:0007973 (Retinal dysplasia) | 1/3 | unknown |
| Low-set, dysplastic ears | HP:0000369 (Low-set ears) | 5/5 | + |
| Wide nasal bridge | HP:0000431 (Wide nasal bridge) | 6/6 | + |
| Dolichocephaly | HP:0000268 (Dolichocephaly) | 3/6 | absent |
| Natal teeth | HP:0000695 (Natal tooth) | 1/6 | + |
| Fused eyelids | HP:0009755 (Ankyloblepharon) | 1/6 | absent |
| **Brain** | | | |
| Holoprosencephaly | HP:0001360 (Holoprosencephaly) | 4/4 | absent |
| Corpus callosum anomaly | HP:0001274 (Agenesis of corpus callosum) | 3/3 | + |
| Absent septum pellucidum | HP:0001331 (Absent septum pellucidum) | 2/2 | + |
| Hydrocephalus or ventriculomegaly | HP:0000238 (Hydrocephalus); HP:0002119 (Ventriculomegaly) | 2/2 | + |
| Cortical malformation | HP:0002536 (Abnormal cortical gyration) | 3/3 | unknown |
| Brainstem malformation | HP:0002363 (Abnormal brainstem morphology) | 3/3 | unknown |
| Cerebellar abnormality | HP:0007360 (Aplasia/Hypoplasia of the cerebellum) | 2/2 | absent |
| Olfactory bulb abnormality | HP:0032466 (Aplasia of the olfactory bulb) | 2/2 | unknown |
| Hippocampal agenesis | no term confirmed | 2/2 | unknown |
| **Endocrine** | | | |
| Absent pituitary | no exact term found; HP:0010627 (Anterior pituitary hypoplasia) is the nearest | 2/2 | unknown |
| Adrenal absent | HP:0011743 (Adrenal gland agenesis) | 1/3 | unknown |
| Adrenal hypoplastic | HP:0000835 (Adrenal hypoplasia) | 2/3 | unknown |
| **Other** | | | |
| Abnormal external genitalia | HP:0000062 (Ambiguous genitalia); HP:0012245 (Sex reversal) | 4/7 | + (46,XY with hypoplastic labial folds) |
| Echogenic kidneys | HP:0004719 (Hyperechogenic kidneys) | 3/6 | + |
| Enlarged kidneys | HP:0000105 (Enlarged kidney) | 1/6, cystic tubules | + |
| Laryngeal hypoplasia or absence | HP:0008749 (Laryngeal hypoplasia) | 2/3 | unknown |
| Epiglottic hypoplasia or absence | HP:0005349 (Hypoplasia of the epiglottis) | 2/3 | unknown |
| Pulmonary hypoplasia | HP:0002089 (Pulmonary hypoplasia) | 1/1 | unknown |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | absent | + |
| Hydrops | HP:0001789 (Hydrops fetalis) | absent | + |
| Cystic hygroma | HP:0000476 (Cystic hygroma) | not listed | + |
| Polyhydramnios | HP:0001561 (Polyhydramnios) | 1/6 | absent |

**Curation caution.** HPO records some features against all six infants, while Oud 2016 uses only those examined. Examples:
- Holoprosencephaly: 3/6 in HPO versus 4/4 in Oud.
- Agenesis of the corpus callosum: 1/6 in HPO versus corpus callosum anomaly 3/3 in Oud.
- Ankyloblepharon: 4/4 in HPO versus fused eyelids 1/6 in Oud.

**Laboratory abnormalities.** I found no hormone or chemistry measurements in living infants. The endocrine findings are anatomical.

---

## 4. Genetic and Molecular Information

**Gene.** CILK1 lies at 6p12.1 (NCBI Gene 22858; Ensembl ENSG00000112144; UniProt Q9UPZ9; MANE transcript NM_014920.5) ([HGNC](https://rest.genenames.org/fetch/symbol/CILK1)). It encodes a 632-residue serine/threonine kinase ([UniProt](https://rest.uniprot.org/uniprotkb/Q9UPZ9.txt)).

**Biallelic disease variants (all germline)**

| Variant (NM_014920) | Domain | Phenotype | Functional effect | ClinVar |
|---|---|---|---|---|
| c.815G>A, p.Arg272Gln (rs118203918) | Kinase; also affects a nuclear localization signal | ECO, Amish | "fails to localize at the nucleus and has diminished kinase activity" ([PMID:19185282](https://pubmed.ncbi.nlm.nih.gov/19185282/)) | Pathogenic, VCV000000640 |
| c.358G>T, p.Gly120Cys | Kinase | ECO, Turkish | Accumulates at the ciliary tip; nuclear localization retained ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)) | Pathogenic, VCV000625143 |
| c.238G>A, p.Glu80Lys | Kinase | Short-rib polydactyly, also listed under ECO | "abolished serine/threonine kinase activity" ([PMID:27466187](https://pubmed.ncbi.nlm.nih.gov/27466187/)) | Likely pathogenic, VCV000617858; Pathogenic (ECO), VCV004082157 |
| c.1664_1665del, p.(Tyr555Cysfs*48) | C-terminal, non-catalytic | Cranioectodermal dysplasia, **not ECO** | Fewer, longer cilia ([PMID:40615527](https://pubmed.ncbi.nlm.nih.gov/40615527/)) | Pathogenic, VCV003366972 |

**Classification strength.** The four ClinVar records covering p.Arg272Gln, p.Gly120Cys and p.Glu80Lys all have the status "no assertion criteria provided", the lowest review tier ([ClinVar summary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=640,625143,617858,4082157&retmode=json)). I did not find a formal ACMG/AMP evaluation for them.

**Newer ClinVar submissions labelled ECO** [database]
- c.1024C>T (p.Gln342Ter): likely pathogenic, VCV005002900, evaluated 2026.
- c.-172-1G>A: likely pathogenic, VCV004526597, evaluated 2025.
- I found no published phenotype for either, so they should not be counted as confirmed cases.

**Population frequency**
- p.Arg272Gln: 3 of about 1.46 million alleles in gnomAD exomes (2.05 × 10⁻⁶) and 1 of about 152,000 in gnomAD genomes (6.6 × 10⁻⁶) ([Ensembl](https://rest.ensembl.org/variation/human/rs118203918?content-type=application/json;pops=1)). It is far commoner in the Amish (Section 9).
- p.Gly120Cys: absent from ExAC (checked October 2015) and from 1,020 Turkish exomes ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)).

**Mechanism class.** Loss of function. The Oud authors suggest the ECO alleles may be hypomorphic but did not test this. No dominant-negative mechanism has been shown for ECO.

**Allelic disorders and genotype-phenotype pattern**
- Catalytic-domain biallelic variants cause ECO or short-rib polydactyly.
- A distal C-terminal frameshift causes the milder MONDO:0009032 (cranioectodermal dysplasia). All five patients survived the perinatal period, although one died at 9 years ([PMC12479750](https://pmc.ncbi.nlm.nih.gov/articles/PMC12479750/)).
- Heterozygous variants have been linked to MONDO:0009696 (juvenile myoclonic epilepsy): "heterozygous variants in ICK caused juvenile myoclonic epilepsy in 7% of the patients" ([PMID:29539279](https://pubmed.ncbi.nlm.nih.gov/29539279/), 2018) [human]. This link is contested (Section 9).

**Epigenetic information and chromosomal abnormalities.** I found no disease-specific epigenetic data. Karyotypes were normal in number: 46 chromosomes in 6/6 Amish infants, and 46,XY in the Turkish fetus.

---

## 5. Environmental Information

I found no toxin, lifestyle or infectious contributor. ECO is a fully genetic developmental disorder on current evidence.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Homozygous CILK1 kinase-domain variants** lead to reduced or absent kinase activity. *Demonstrated in vitro* for p.Arg272Gln and p.Glu80Lys. Kinase activity of p.Gly120Cys was not reported in the paper I read.
2. **Loss of CILK1 function** results in failed turnaround and return of intraflagellar transport (IFT) trains at the ciliary tip. *Demonstrated in CILK1/ICK-deficient cells and in worms.*
3. **Failed retrograde transport** leads to accumulation of IFT-A, IFT-B and BBSome components at the ciliary tip and altered cilia. *Demonstrated in knockout cells.* The cilia are either:
   - abnormally long (mouse tissue, p.Glu80Lys), or
   - reduced in number (p.Arg272Gln human fibroblasts).
4. **Abnormal cilia** result in defective Hedgehog signalling. *Demonstrated in mouse limb, palate and lung, and in p.Glu80Lys disease.*
5. **Defective Hedgehog signalling** then branches:
   - **5a. Skeleton:** leads to reduced chondrocyte proliferation and maturation, which results in short, poorly mineralized bones. Altered digit patterning leads to polydactyly. *Demonstrated in mouse.*
   - **5b. Palate:** leads to reduced mesenchymal proliferation and failed shelf outgrowth, which results in cleft palate. *Demonstrated in mouse, with partial pharmacological rescue.*
   - **5c. Lung:** leads to impaired branching and airspace deficiency, which results in respiratory failure at birth. *Demonstrated in mouse; inferred for human ECO, where pulmonary hypoplasia was recorded in the one infant assessed.*
   - **5d. Forebrain:** leads to holoprosencephaly and midline defects. *Inferred. Knockout mice show hydrocephalus, but I found no direct demonstration of the holoprosencephaly step.*
   - **5e. Pituitary and adrenal:** leads to agenesis or hypoplasia. *Inferred. I found no model data on these glands.*
6. **Combined lung, airway, brain and endocrine failure** results in fetal or neonatal death. *The contribution of each in humans is inferred.*

### Supporting detail

**IFT and cilia**
- "Loss of ICK caused the accumulation of IFT-A, IFT-B, and BBSome components at the ciliary tips." ([PMID:24797473](https://pubmed.ncbi.nlm.nih.gov/24797473/), 2014) [in vitro].
- "ICK deficiency severely impairs the retrograde trafficking of IFT particles and ciliary G protein-coupled receptors." ([PMID:32732286](https://pubmed.ncbi.nlm.nih.gov/32732286/), 2020) [in vitro].
- The worm homologue behaves the same way: "In the absence of DYF-5, retrograde transport is vastly reduced" ([PMID:40072497](https://pubmed.ncbi.nlm.nih.gov/40072497/), 2025) [C. elegans].

**Patient cells.** Only 24% of p.Arg272Gln ECO fibroblasts were ciliated, versus 92% and 85% in two controls (p < 0.0001). Cilium length was not notably different ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)) [in vitro]. This rests on one patient line.

**Unresolved: long cilia or few cilia?** Mouse models and p.Glu80Lys disease show elongated cilia, whereas the human p.Arg272Gln fibroblasts showed reduced numbers with normal length. Cell type and assay conditions may explain this, but it has not been settled.

**Substrates and partners**
- *KIF3A*, HGNC:6319 (KIF3A), is a direct substrate ([PMID:24797473](https://pubmed.ncbi.nlm.nih.gov/24797473/)). However, mice lacking the phosphosite are viable: "eliminating Kif3a Thr674 phosphorylation by Cilk1 is insufficient to reproduce the severe developmental defects" ([PMID:32935890](https://pubmed.ncbi.nlm.nih.gov/32935890/), 2021) [mouse]. Other substrates must therefore matter.
- *KATNIP*, HGNC:29068 (KATNIP): "KATNIP functions as a regulatory subunit of CILK1 that potentiates its actions." ([PMID:37665596](https://pubmed.ncbi.nlm.nih.gov/37665596/), 2023) [in vitro]. KATNIP disease variants fail to support CILK1 activation ([PMID:40621737](https://pubmed.ncbi.nlm.nih.gov/40621737/), 2025).
- *CCRK/CDK20*, *BROMI/TBC1D32* and *FAM149B1* act with ICK in IFT turnaround ([PMID:35609210](https://pubmed.ncbi.nlm.nih.gov/35609210/), 2022) [in vitro].

**Other pathways**
- *Activation:* "ICK is activated by dual phosphorylation of the TDY motif." ([PMID:15988018](https://pubmed.ncbi.nlm.nih.gov/15988018/), 2005).
- *FGF:* "FGF signaling partially abolished ICK's kinase activity" ([PMID:30782830](https://pubmed.ncbi.nlm.nih.gov/30782830/), 2019) [in vitro].
- *mTORC1:* ICK phosphorylates Raptor at Thr-908 ([PMID:22356909](https://pubmed.ncbi.nlm.nih.gov/22356909/), 2012), and ICK effects on transport appear to need mTORC1 ([PMID:25243405](https://pubmed.ncbi.nlm.nih.gov/25243405/), 2014) [in vitro]. Relevance to ECO is unproven.
- *ERK:* altered in p.Glu80Lys short-rib polydactyly ([PMID:27466187](https://pubmed.ncbi.nlm.nih.gov/27466187/)).
- *Autophagy:* perturbed in Ick p.Arg272Gln mouse lung ([PMID:28380258](https://pubmed.ncbi.nlm.nih.gov/28380258/), 2017) [mouse].

**Transcriptomics.** ECO fibroblasts have been profiled by microarray and mRNA-seq. mRNA-seq agreed better with qRT-PCR (r² = 0.794 versus 0.137) ([PMID:21980446](https://pubmed.ncbi.nlm.nih.gov/21980446/), 2011) [in vitro]. The abstract is mainly methodological and names no ECO pathway.

**Not found for ECO:** proteomics, metabolomics, lipidomics, single-cell or spatial data, functional screens, and evidence of immune or primary metabolic involvement.

### Suggested ontology terms

- **GO processes:** GO:0060271 (cilium assembly); GO:0042073 (intraciliary transport); GO:0035721 (intraciliary retrograde transport); GO:0061512 (protein localization to cilium); GO:0007224 (smoothened signaling pathway); GO:0006468 (protein phosphorylation); GO:0035988 (chondrocyte proliferation); GO:0002062 (chondrocyte differentiation); GO:0001958 (endochondral ossification); GO:0035108 (limb morphogenesis); GO:0030324 (lung development); GO:0006914 (autophagy).
- **GO function:** GO:0004674 (protein serine/threonine kinase activity).
- **CL:** CL:0000138 (chondrocyte); CL:1000217 (growth plate cartilage chondrocyte); CL:0008019 (mesenchymal cell); CL:0000057 (fibroblast).
- **CHEBI:** CHEBI:15422 (ATP), the kinase co-substrate.

---

## 7. Anatomical Structures Affected

Human involvement below is from [PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/).

| Level | Structures |
|---|---|
| Primary organs | UBERON:0002101 (limb); UBERON:0002495 (long bone); UBERON:0000955 (brain); UBERON:0000007 (pituitary gland); UBERON:0002369 (adrenal gland); UBERON:0001716 (secondary palate) |
| Other organs | UBERON:0002048 (lung); UBERON:0001737 (larynx); UBERON:0000388 (epiglottis); UBERON:0002113 (kidney); UBERON:0004176 (external genitalia); UBERON:0002228 (rib) |
| Brain sites | UBERON:0002336 (corpus callosum); UBERON:0002037 (cerebellum) |
| Tissue (mouse) | UBERON:0004129 (growth plate cartilage); palatal and lung mesenchyme |
| Subcellular | GO:0005929 (cilium); GO:0097542 (ciliary tip); GO:0036064 (ciliary basal body); GO:0005634 (nucleus) |

**Body systems:** skeletal, nervous, endocrine, craniofacial, respiratory, genitourinary, and occasionally cardiac.

**Lateralization.** I found no formal analysis. Limb findings were described in all four limbs in the Turkish fetus.

---

## 8. Temporal Development

- **Onset:** embryonic or fetal. Abnormalities were visible by ultrasound at 16 weeks in the Turkish fetus ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)).
- **Delivery:** Amish infants were delivered at 24–34 weeks. The Turkish pregnancy was terminated at 33 weeks.
- **Course:** no staging, remission or chronic phase. The outcome is fetal or neonatal death.
- **Critical window (mouse only):** the palate could be rescued by a Smoothened agonist given at embryonic day 11.25 but not 13.5. Dosing at day 10.5 caused malformations ([PMC6945271](https://pmc.ncbi.nlm.nih.gov/articles/PMC6945271/)).

---

## 9. Inheritance and Population

**Inheritance:** HP:0000007 (Autosomal recessive inheritance).

**Reported cases**
- One Amish pedigree: six infants in the original report, plus one added in Oud 2016.
- One Turkish fetus. The Oud authors called this "the second family with ECO syndrome world-wide." Two earlier siblings (one neonatal death at 12 hours, one stillbirth) were not genetically confirmed.
- That makes about eight individuals by my count. Sezer 2025 tabulates seven patients in two families.
- One further infant with p.Glu80Lys was published as short-rib polydactyly, with clinical overlap.

**Prevalence and incidence.** No population estimate was available. A PhenoDis search extract, based on Orphanet, says "No data available."

**Founder effect and carrier frequency**
- GeneReviews (search extract) lists a carrier frequency of 1/51 for c.815G>A, based on exomes from 301 Lancaster Amish controls. The same table attributes the variant to the Amish of Ontario, Canada ([NBK558237](https://www.ncbi.nlm.nih.gov/books/NBK558237/)). I could not resolve this geographic mismatch.
- OMIM (search extract) gives an allele frequency of 0.97% in the Old Order Amish ([OMIM 612325](https://omim.org/entry/612325)).
- *My calculation:* under Hardy-Weinberg, 0.97% implies roughly 1 affected conception per 10,600 in that population. This is not a published incidence.

**Penetrance and expressivity**
- All reported homozygotes for ECO variants were severely affected, consistent with complete penetrance, but the numbers are very small.
- Expressivity varies. Holoprosencephaly was present in 4/4 Amish infants examined but absent in the Turkish fetus.

**Sex ratio.** Among Amish infants karyotyped, 4/6 were XY and 2/6 XX. This is too few to infer a bias.

**Risk to heterozygous carriers (conflicting evidence)**
- *For:* 21 pathogenic ICK variants in 22 of 310 patients with juvenile myoclonic epilepsy ([PMID:29539279](https://pubmed.ncbi.nlm.nih.gov/29539279/)).
- *Against:*
  - Mice heterozygous for the ECO allele showed no such phenotype: "Our findings argue against CILK1 haploinsufficiency being the mechanism that links CILK1 variants to JME" ([PMID:34445580](https://pubmed.ncbi.nlm.nih.gov/34445580/), 2021) [mouse].
  - None of 22 carriers of the frameshift variant had epilepsy ([PMC12479750](https://pmc.ncbi.nlm.nih.gov/articles/PMC12479750/)) [human].
- *Interpretation:* ECO carriers should not be told they have an established epilepsy risk on present evidence.

**Anticipation and germline mosaicism.** Not reported; anticipation is not expected for a recessive missense disorder [inference].

---

## 10. Diagnostics

**Prenatal ultrasound**, NCIT:C222238 (Fetal Ultrasound Imaging). Findings in the Turkish fetus ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/)):
- *16 weeks:* cystic hygroma, scalp edema, ascites, bilateral ventriculomegaly, very short tubular bones, polydactyly, short ribs.
- *19 weeks:* large hyperechogenic kidneys and a ventricular septal defect.
- The initial differential was short-rib thoracic dysplasia.

**Radiographs.** Very short tubular bones, bowed radii, short incurved ulnae, very short tibiae and fibulae, torpedo-like femora, premature epiphyseal ossification at the knees, short ribs and small ilia.

**Autopsy**, NCIT:C25153 (Autopsy). Important for documenting pituitary, adrenal, laryngeal and brain anomalies. These were "unknown" in the Turkish fetus, so its endocrine status remains unclear.

**Laboratory tests, biomarkers and electrophysiology.** None established.

**Genetic testing**, NCIT:C15709 (Genetic Testing)
- *Exome sequencing*, NCIT:C101295 (Whole Exome Sequencing), combined with homozygosity mapping identified p.Gly120Cys. Exome sequencing also identified p.Glu80Lys.
- *Gene panels:* Sezer et al. recommend including CILK1 in diagnostic panels, even for atypical presentations. Panels should be checked for both symbols, ICK and CILK1 [inference].
- *Targeted testing* for c.815G>A is a logical first step in Amish families [inference].
- *Microarray or karyotype* helps exclude chromosomal causes of holoprosencephaly or polydactyly but will not detect the known variants [inference].
- *Mitochondrial and repeat-expansion testing* have no role [inference].
- *Omics-based diagnostics:* none validated.

**Diagnostic criteria.** No formal criteria exist. A practical trigger is short limbs with polydactyly plus midline brain or facial defects, with or without pituitary or adrenal absence [inference].

**Differential diagnosis**

| Condition | Relationship to ECO |
|---|---|
| Short-rib thoracic dysplasia with polydactyly (Majewski and Mohr-Majewski types) | Named by Oud et al. as the closest overlap; the Turkish fetus resembled type II radiographically |
| MONDO:0006037 (hydrolethalus syndrome) | Also named by Oud et al. as overlapping |
| CILK1 cranioectodermal dysplasia | Same gene; survival into childhood, with kidney, liver and ectodermal disease; no clefting, holoprosencephaly or microphthalmia in 5 patients |
| MONDO:0007804 (Pallister-Hall syndrome); MONDO:0018921 (Meckel syndrome) | Reasonable to consider for polydactyly with brain or pituitary/renal anomalies [inference; not sourced] |

Clinical overlap is substantial, so molecular testing is what separates these conditions.

**Screening.** Newborn screening does not apply. Carrier and cascade testing are covered in Section 13.

---

## 11. Outcome and Prognosis

- **Survival:** perinatal death in 7/7 tabulated ECO patients ([PMC12479750](https://pmc.ncbi.nlm.nih.gov/articles/PMC12479750/)). I found no reported long-term survivor.
- **Related p.Glu80Lys case:** a male infant who died of respiratory insufficiency a few hours after birth ([OMIM 612325](https://omim.org/entry/612325), search extract).
- **Cause of death:** respiratory failure is the best-supported candidate. Homozygous mice "die at birth due to respiratory distress" ([PMID:28380258](https://pubmed.ncbi.nlm.nih.gov/28380258/)). Absent pituitary, small adrenals and airway anomalies may contribute in humans [inference].
- **Prognostic factors:** variant location is the only signal. Catalytic-domain variants have been lethal, while the distal C-terminal frameshift allowed survival. This rests on very few families.
- **Disability, quality of life and recovery:** not applicable or not reported.

---

## 12. Treatment

**No disease-modifying treatment exists.** I found no published ECO treatment guideline. ClinicalTrials.gov returned no studies for the disease or for CILK1 ([disease query](https://clinicaltrials.gov/api/v2/studies?query.cond=endocrine-cerebro-osteodysplasia); [gene query](https://clinicaltrials.gov/api/v2/studies?query.term=CILK1)).

**Supportive options** (general principles, not ECO-specific evidence) [inference]
- NCIT:C15292 (Palliative Therapy) and NCIT:C15747 (Supportive Care): perinatal palliative planning is the most relevant approach.
- NCIT:C70909 (Mechanical Ventilation): only if active care is chosen. I found no evidence of benefit.
- NCIT:C15599 (Hormone Replacement Therapy): theoretically relevant to pituitary or adrenal insufficiency in a live-born infant. I found no reported use.
- NCIT:C92954 (Induced Abortion Procedure): one reported pregnancy was terminated at 33 weeks.

**Experimental: Smoothened agonist (SAG)** [mouse only], CHEBI:131809 (SMO receptor agonist)
- The compound "rescued several congenital defects, including cleft palate." ([PMID:31662288](https://pubmed.ncbi.nlm.nih.gov/31662288/), 2019).
- Dams received 20 mg/kg. With dosing at embryonic day 11.25, 6/16 mutants had full palate rescue, 3/16 partial and 7/16 none ([PMC6945271](https://pmc.ncbi.nlm.nih.gov/articles/PMC6945271/); rescue counts come from a machine-read summary and should be checked).
- Earlier dosing caused polydactyly, cleft lip and spina bifida. Survival was not reported. It is not a clinical option.
- SAG also "partially restored mesenchymal cluster formation" in Cilk1-null intestine ([PMID:41192595](https://pubmed.ncbi.nlm.nih.gov/41192595/), 2026) [mouse].

**CILK1 inhibitors are not a treatment for ECO.** Alvocidib, CHEBI:47344 (alvocidib), inhibits CILK1 (IC50 = 20 nM) and lengthens cilia ([PMID:35897693](https://pubmed.ncbi.nlm.nih.gov/35897693/), 2022). That would be expected to mimic the defect [inference].

**Gene, cell and RNA therapies; surgery; rehabilitation; pharmacogenomics.** I found nothing for ECO. Re-expressing CILK1 corrected cilia defects in cranioectodermal dysplasia fibroblasts ([PMC12479750](https://pmc.ncbi.nlm.nih.gov/articles/PMC12479750/)), which is proof of concept in cells only.

---

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling) for carrier couples. The recurrence risk is 25% per pregnancy. Sezer et al. recommend counselling, community carrier testing and cascade testing for CILK1 variants.
- **Carrier screening:** most useful in Old Order Amish communities with the c.815G>A founder variant, and for relatives of known cases.
- **Reproductive options:** once familial variants are known, preimplantation testing or prenatal molecular diagnosis is feasible in principle [inference; no ECO-specific reports found].
- **Secondary prevention:** early detailed fetal ultrasound in at-risk pregnancies. Abnormalities were visible at 16 weeks in one case.
- **Tertiary prevention:** none established.
- **Immunization, behavioural, environmental and drug prophylaxis:** not applicable.

---

## 14. Other Species and Natural Disease

I found no report of naturally occurring ECO in animals, but I did not search OMIA directly. The disease is genetic, so zoonotic transmission does not apply.

**Orthologues** ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/22858))

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | CILK1 | 22858 |
| NCBITaxon:10090 (Mus musculus) | Cilk1 (MGI:1934157) | 56542 |
| *Rattus norvegicus* | Cilk1 (RGD:71050) | 84411 |
| NCBITaxon:6239 (Caenorhabditis elegans) | dyf-5 | 187442 |

**Conservation.** Arg272 is "conserved across species and among ethnicities" ([PMID:19185282](https://pubmed.ncbi.nlm.nih.gov/19185282/)). The role in ciliary transport is conserved from worm to mammal (Section 6).

---

## 15. Model Organisms

| Model | Main findings | Match to human ECO |
|---|---|---|
| **Ick knockout mouse** ([PMID:24853502](https://pubmed.ncbi.nlm.nih.gov/24853502/), 2014) | "displayed cleft palate, hydrocephalus, polydactyly, and delayed skeletal development"; long cilia; reduced Shh signalling | Good for limb, palate and hydrocephalus |
| **Ick p.Arg272Gln knock-in, bone** ([PMID:29098359](https://pubmed.ncbi.nlm.nih.gov/29098359/), 2018) | "recapitulated major ECO skeletal defects such as short limbs and polydactyly"; femur at least 50% shorter at E18.5; average 6.5 digits | Best genetic match; carries the Amish variant |
| **Ick p.Arg272Gln knock-in, lung** ([PMC5466854](https://pmc.ncbi.nlm.nih.gov/articles/PMC5466854/), 2017) | Death within minutes of birth; hypoplastic lungs; about 50% fewer lung buds at E12.5–13.5; heterozygotes normal | Models perinatal lethality |
| **Ick tm1a mouse, palate** ([PMC6945271](https://pmc.ncbi.nlm.nih.gov/articles/PMC6945271/), 2019) | Complete cleft palate in 10/10; reduced Ptch1 and Gli1; partial SAG rescue | Models clefting; used for drug testing |
| **Inner-ear Cilk1 deletion** ([PMID:28115485](https://pubmed.ncbi.nlm.nih.gov/28115485/), 2017; [PMID:33382037](https://pubmed.ncbi.nlm.nih.gov/33382037/), 2020) | Hair-cell polarity defects; low-frequency hearing loss | No known human ECO correlate |
| **Collecting-duct Cilk1 deletion** ([PMID:35961787](https://pubmed.ncbi.nlm.nih.gov/35961787/), 2022) | "CILK1 deficiency leads to PKD accompanied by abnormal ciliary trafficking" | Relevant to renal findings |
| **Cilk1-null intestine** ([PMID:41192595](https://pubmed.ncbi.nlm.nih.gov/41192595/), 2026) | Loss of mesenchymal cilia after E14.5; impaired Hedgehog signalling; abnormal villi | May relate to GI anomalies (2/3 Amish infants) [inference] |
| **Cilk1-null teeth** ([PMID:41320695](https://pubmed.ncbi.nlm.nih.gov/41320695/), 2025) | Supernumerary teeth; fewer, longer cilia | Possible link to natal teeth [inference] |
| **C. elegans dyf-5 mutant** ([PMID:40072497](https://pubmed.ncbi.nlm.nih.gov/40072497/), 2025) | Loss of retrograde IFT | Molecular mechanism only |
| **ECO patient fibroblasts** ([PMC4827216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4827216/), 2016) | 24% ciliated versus 85–92% in controls | Direct human cells; one donor |

**Limitations**
- None of the mouse papers I read report pituitary, adrenal or holoprosencephaly findings, so the "endocrine" part of ECO is not modelled in this evidence.
- Mouse cilia are elongated, whereas human p.Arg272Gln fibroblasts mainly show loss of cilia.
- I found no iPSC, organoid or zebrafish ECO model.

**Resources:** MGI:1934157 (mouse) and RGD:71050 (rat).

---

## Key Gaps and Confidence

| Topic | Confidence | Reason |
|---|---|---|
| CILK1 causes ECO | High | Two families, one infant with an overlapping phenotype, and a knock-in mouse |
| Ciliary transport and Hedgehog mechanism | High | Consistent across cells, mouse and worm |
| Skeletal, palate and lung branches | Moderate to high | Direct mouse evidence |
| Brain and endocrine branches | Low | Inferred; no model evidence found |
| Phenotype frequencies | Low | Eight or fewer individuals, mostly one pedigree and one founder variant |
| Epilepsy risk in carriers | Unresolved | Conflicting human and mouse data |
| Prevalence outside the Amish | Unknown | No data found |

**Checks recommended before curation**
1. Confirm per-patient counts against the full text of Lahiry 2009.
2. Decide whether the p.Glu80Lys case belongs under ECO or short-rib polydactyly, because ClinVar lists it under both.
3. Verify the GeneReviews carrier frequency and its population label.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 32 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 115 |
| Resolved | 99 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 13 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 73 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1934157` - called "Cilk1", "mouse"
- `RGD:71050` - called "Cilk1", "rat"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:612651` (2 mentions)
- `MGI:1934157` (2 mentions), reported as "Cilk1", "mouse"
- `RGD:71050` (2 mentions), reported as "Cilk1", "rat"

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0008749` (1 mention)
- `HP:0001561` (1 mention)
- `MONDO:0009032` (1 mention)
- `GO:0042073` (1 mention)
- `GO:0035721` (1 mention)
- `GO:0061512` (1 mention)
- `GO:0007224` (1 mention)
- `GO:0035108` (1 mention)
- `GO:0030324` (1 mention)
- `CL:0000057` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0060271` (1 mention)

99 of 115 terms resolved to a current term; the rest could not be looked up either way.