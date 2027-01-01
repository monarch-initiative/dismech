---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:47:53.095942'
end_time: '2026-12-23T19:55:12.035733'
duration_seconds: 438.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Rahman Syndrome
  mondo_id: MONDO:0044323
  category: Mendelian
  causal_genes: H1-4
  omim_id: OMIM:617537
  synonyms: autosomal dominant intellectual disability-craniofacial dysmorphism-macrocephaly-hypotonia
    syndrome due to H1-4 mutation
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
  - claude-opus-4-8
  web_search_requests: 2
  num_turns: 17
  total_cost_usd: 1.50574192
  session_id: ce4945c2-3f2f-4dba-bf2e-fd1fee316ebd
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 62
  retrieval_calls: 59
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 10
  off_topic: 1
  off_topic_references:
  - PMID:17893239
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 24
  verified: 23
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 22
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Rahman Syndrome
- **MONDO ID:** MONDO:0044323 (if available)
- **Causal gene(s):** H1-4
- **OMIM:** OMIM:617537
- **Synonyms:** autosomal dominant intellectual disability-craniofacial dysmorphism-macrocephaly-hypotonia syndrome due to H1-4 mutation
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Rahman Syndrome** covering all of the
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

I'll research Rahman Syndrome. Let me start by loading the search tools and gathering sources.

Let me retrieve the key primary sources in parallel.

NCBI pages are behind a bot-check. Let me check the proxy README for the right approach and try the E-utilities API.

Let me use the web-fetch agent on the E-utilities API, which returns plain XML without bot-checks.

E-utilities works. The first search returned the real PMIDs. Let me fetch abstracts for the full set in batch (efetch accepts comma-separated IDs).

I have strong clinical literature. Now let me retrieve ontology identifiers (I must look these up, not recall them) and a few remaining items: HPO annotations, HGNC, MONDO/Orphanet, and model organism data.

MONDO:0044323 confirmed. Let me get HGNC, the key HPO/GO/UBERON/CL term IDs via EBI OLS (which works), and the histone H1 mouse-model literature.

Let me get the classic histone H1 knockout mouse papers with a more targeted search.

I now have a comprehensive, well-sourced body of primary literature and verified ontology identifiers. Writing the report.

---

# Comprehensive Research Report: Rahman Syndrome (HIST1H1E Syndrome)

**MONDO:0044323 (Rahman syndrome) · OMIM #617537 · Causal gene: H1-4 (HGNC:4718, formerly HIST1H1E)**

> **Interpretation note / scope statement.** "Rahman syndrome" (RMNS), OMIM #617537, is the same entity now most often called **HIST1H1E syndrome**. It is caused by heterozygous C-terminal truncating variants in the linker-histone gene **H1-4** (approved symbol per HGNC:4718; formerly *HIST1H1E*), located on chromosome **6p22.2**. This is distinct from the similarly named **Tatton-Brown–Rahman overgrowth syndrome** (MONDO:0014382, *DNMT3A*-related), which shares the eponym "Rahman" but is a different gene and disease — this report concerns **only** the H1-4 / OMIM 617537 entity, confirmed by EBI OLS (MONDO:0044323 exact synonym "autosomal dominant intellectual disability–craniofacial dysmorphism–macrocephaly–hypotonia syndrome due to H1-4 mutation"). All data are from aggregated disease-level resources (OMIM, MONDO, GeneReviews) and small published patient cohorts/case series; there is no large EHR-derived dataset for this ultra-rare condition.

> **Access caveat.** NCBI web pages (OMIM, GeneReviews, PMC) and Orphanet were behind bot-challenges in this session. Clinical/genetic content below was retrieved via the NCBI E-utilities API (PubMed abstracts and the GeneReviews record) and verified ontology IDs via EBI OLS. Where a statement could not be independently retrieved this session, it is flagged in the relevant section.

---

## 1. Disease Information

Rahman syndrome / HIST1H1E syndrome is a rare autosomal dominant neurodevelopmental disorder characterized by intellectual disability, a distinctive and age-evolving facial gestalt, hypotonia, variable somatic growth abnormalities (originally described in the context of overgrowth), and multisystem involvement. Per the MONDO description (sourced from Tatton-Brown et al. 2017): *"Rahman syndrome is characterized by mild to severe intellectual disability associated with variable somatic overgrowth manifest as increased birth length, height, weight, and/or head circumference"* (EBI OLS, MONDO:0044323).

**Key identifiers:**
- **MONDO:** MONDO:0044323 (Rahman syndrome) — verified via EBI OLS
- **OMIM:** #617537 (RAHMAN SYNDROME; RMNS)
- **HGNC (gene):** HGNC:4718 (H1-4) — verified via EBI OLS
- **MedGen:** CUI 1388282 (from search index)
- **KEGG DISEASE:** H02913 (Rahman syndrome) (from search index)
- **Orphanet / ICD-10/11 / MeSH:** Not independently retrievable this session (Orphanet blocked by bot-check); not confirmed here.

**Synonyms / alternative names** (verified via EBI OLS MONDO record unless noted):
- Rahman syndrome (RMNS)
- HIST1H1E syndrome / HIST1H1E neurodevelopmental syndrome
- Autosomal dominant intellectual disability–craniofacial dysmorphism–macrocephaly–hypotonia syndrome due to H1-4 mutation

**Data source type:** Aggregated disease-level resources and published cohorts/case reports (not individual EHR-derived). Largest published series: GeneReviews reports **47 affected individuals** to date (PMID 33270410); a 2023 genotype–phenotype review curated **52 patients** (PMID 37605493); a 2026 review tallied **70 published cases** (PMID 41358577).

---

## 2. Etiology

**Primary cause (genetic):** Heterozygous **protein-truncating (frameshift) variants in H1-4** clustered in the carboxy-terminal domain (CTD). The disorder was first identified by exome sequencing of a large overgrowth-with-intellectual-disability cohort (PMID 28475857). There is no environmental or infectious etiology.

**Genetic risk factors:**
- The causal variant class is highly specific: *"All mutations located in C-terminal tail were frameshift mutations leading to premature protein termination"* (Zhao et al. 2022, PMID 35156329). In the 30-patient series, all variants produced the **same reading-frame shift** clustered within a **94-bp region of the CTD** (Burkardt et al. 2019, PMID 31400068).
- No susceptibility loci, modifier genes, or polygenic contributions are established — the disorder is monogenic and essentially fully penetrant among carriers of the specific CTD frameshift class.

**Environmental risk factors:** None identified. The near-universal **de novo** occurrence means advanced parental age is a plausible but unproven generic contributor (not specifically studied for this gene).

**Protective factors / gene–environment interactions:** None identified or applicable for this Mendelian disorder.

---

## 3. Phenotypes

Phenotype frequencies below derive chiefly from the Burkardt 2019 cohort (n=30, PMID 31400068), the GeneReviews chapter (n=47, PMID 33270410), and genotype–phenotype reviews (PMID 37605493, n=52; PMID 41358577, n=70). HPO term IDs were verified via EBI OLS.

**Neurodevelopmental (near-universal / defining):**
- **Intellectual disability — HP:0001249 (Intellectual disability)** — present in **all** patients; *"ID was reported in all patients and is most frequently of moderate severity"* (PMID 31400068). GeneReviews notes the range is **mild to profound** (PMID 33270410). Onset: congenital/early childhood; course: stable (static encephalopathy, though see neurodegeneration note below). Severity: variable, modal = moderate.
- **Global developmental delay — HP:0001263 (Global developmental delay)** — motor and speech delay reported across cohorts (PMID 35156329).
- **Muscular hypotonia — HP:0001252 (Hypotonia)** — a core, mnemonic feature of "HIST1H1E" per GeneReviews (PMID 33270410).

**Behavioral — HP:0000729 (Autistic behavior):** Anxiety, obsessive/compulsive behaviors, ADHD features, and autism-spectrum features (PMID 33270410); craniofacial differences, ID, hypotonia, and autism/behavioral problems are listed as common across 52 patients (PMID 37605493).

**Craniofacial / growth (age-evolving gestalt):**
- **Macrocephaly — HP:0000256 (Macrocephaly)** and variable somatic overgrowth (increased birth length/height/weight/head circumference) — the original defining association (PMID 28475857; MONDO:0044323). **Important nuance:** growth is variable and often *not* overgrowth — *"five of seven patients did not exhibit skeletal overgrowth,"* with several showing declining height percentiles and short stature over time (Takenouchi et al. 2018, PMID 29383847).
- **High anterior hairline — HP:0009890 (High anterior hairline)**, **Frontal bossing — HP:0002007 (Frontal bossing)**, **Deeply set eye — HP:0000490 (Deeply set eye)** — the facial gestalt evolves: full lower cheeks and high frontal hairline in early childhood progressing to a markedly high hairline, frontal bossing, and deep-set eyes (PMID 31400068). Full cheeks, low-set ears, sparse eyebrows, short neck also described (PMID 35156329).
- Possible **Hypertelorism — HP:0000316 (Hypertelorism)** / wide nasal bridge, prominent cheekbones (PMID 29383847) — variably reported.

**Endocrine:**
- Hypothyroidism (reported; related HPO: **HP:0000851 (Congenital hypothyroidism)** for the congenital form) (PMID 31400068, 33270410).
- Multiple pituitary hormone deficiency reported in at least one case (Tanabe et al. 2023, PMID 37362168).

**Genitourinary:**
- **Cryptorchidism — HP:0000028 (Cryptorchidism)** — a mnemonic/core feature; undescended testes (PMID 31400068, 33270410).

**Skeletal:**
- **Scoliosis — HP:0002650 (Scoliosis)**, reduced bone mineral density, and other skeletal anomalies (PMID 33270410). Brachydactyly and curved fingers also noted (PMID 42318240, 33881201).

**Cardiac:**
- **Atrial septal defect — HP:0001631 (Atrial septal defect)** — the most frequent cardiac anomaly (PMID 33270410); cardiac anomalies generally (PMID 31400068).

**Neuroimaging:**
- Frequently abnormal brain MRI; *"Brain magnetic resonance imaging (MRI) is frequently abnormal"* with a **Thin corpus callosum — HP:0033725 (Thin corpus callosum)** a frequent finding (PMID 31400068).

**Ectodermal:**
- Sparse hair, thin nails, abnormal dentition/teeth (PMID 33270410); premature-aging skin changes (sagging skin, hyperkeratosis) described in an affected mother (PMID 35156329).

**Other / newly expanding features:**
- **Seizure — HP:0001250 (Seizure)**, craniosynostosis, hearing loss in some (PMID 33270410).
- **Respiratory:** neonatal respiratory distress 13.5%, upper-airway anomalies 2.8%, sleep-disordered breathing 1.4% across 70 reviewed cases; severe mixed sleep apnea with laryngomalacia in one infant (Barakat et al. 2026, PMID 41358577). Authors conclude *"respiratory morbidity may be under-evaluated rather than absent in Rahman syndrome."*
- **Neurodegenerative/ophthalmologic (rare, late):** first report of bilateral optic neuropathy and cerebellar atrophy in a 51-year-old, with ataxic gait, tremor, positive Romberg — *"This patient expands the HIST1H1E syndrome phenotype to include cerebellar and optic nerve atrophy"* consistent with a neurodegenerative process (Lai et al. 2026, PMID 42318240).

**Quality-of-life impact:** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) were found for this disorder. Impact is driven by intellectual disability, behavioral/communication difficulties, and multisystem care needs; life expectancy appears normal (see §11).

*Per-phenotype precise frequencies beyond the qualitative statements above were not retrievable this session (the HPO JAX annotation API was proxy-blocked).*

---

## 4. Genetic / Molecular Information

**Causal gene:** H1-4 (HGNC:4718; formerly HIST1H1E; OMIM *142220), chromosome **6p22.2**, within the histone gene cluster 1. Encodes **linker histone H1.4**, one of the somatic H1 subtypes. *"HIST1H1E (H1.4) is a linker histone that organizes higher-order chromatin"* (framing per PMID 31400068). This was *"the first [link] between it and a developmental disorder"* (PMID 28475857).

**Pathogenic variant spectrum:**
- **Variant type/class:** Exclusively **frameshift (protein-truncating) variants**, clustered in the **C-terminal tail / CTD**, within a ~94-bp hotspot (PMID 31400068, 35156329, 37605493).
- **Classification:** Pathogenic/likely pathogenic per their recurrent, clustered, de novo nature (ACMG framing; ClinVar not independently queried this session).
- **Recurrent / representative variants** (retrieved from individual reports, HGVS as published):
  - c.433dup p.(Ala145Glyfs*51) (PMID 29383847)
  - c.368dup p.(Gly124Argfs*72) (PMID 35156329)
  - c.416_419dup p.(Ala141Glufs*56) (NM_005321.2) (PMID 37605493)
  - c.435dupC p.(Thr146Hisfs*50) — in the first **mosaic** case (PMID 41358577)
  - c.464dupC p.(Lys157Glufs*39) (PMID 42318240)
- A 2023 review curated **23 distinct variants across 52 patients** (PMID 37605493); an earlier review counted **25 mutations across 48 children** (PMID 35156329).
- **Allele frequency:** Effectively absent from population databases (de novo, severe disorder); specific gnomAD frequencies not retrieved this session.
- **Germline vs somatic:** Germline (constitutional) and de novo in the vast majority; the **first documented mosaic (post-zygotic) case** was reported in 2026 (PMID 41358577).

**Functional consequences (proposed, from human genetic/biochemical inference):** The truncating/frameshift variants are predicted to yield an H1.4 protein with **reduced net positive charge** and loss of C-terminal residues needed for DNA binding and protein–protein interactions, thereby impairing linker-DNA binding: *"...a protein [that] binds linker DNA less well, because it carries a reduced net charge and has truncated residues needed for DNA binding and protein-protein interactions"* (PMID 28475857). Whether this is loss-of-function, dominant-negative, or gain-of-function is not definitively resolved; the specific CTD clustering (rather than scattered LoF or whole-gene deletion) argues against simple haploinsufficiency and favors an altered-protein (dominant-negative/neomorphic) mechanism — this remains **inferred**, not experimentally demonstrated for the human variants.

**Epigenetic consequence (a hallmark):** Affected individuals carry a specific, reproducible **genome-wide DNA hypomethylation "episignature"** in peripheral blood (Ciolfi et al. 2020, PMID 31910894; see §6 and §10).

**Modifier genes:** None identified. **Chromosomal abnormalities:** Not a feature (point/small frameshift variants, not CNVs).

---

## 5. Environmental Information

No environmental, lifestyle, occupational, toxic, or infectious contributing factors are identified or applicable. Rahman syndrome is a monogenic, predominantly de novo disorder. This section is **not applicable** beyond the generic (unproven) association of de novo variants with parental age.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A de novo (rarely mosaic) **frameshift variant in the C-terminal tail of H1-4** *leads to* a truncated linker histone H1.4 with reduced net positive charge and loss of DNA-binding/protein-interaction residues (PMID 28475857). *(demonstrated: genetics; protein consequence inferred from sequence)*
2. The altered H1.4 *results in* impaired binding of H1 to linker DNA and defective incorporation into/organization of higher-order chromatin (PMID 28475857, 31400068). *(inferred for human variant; H1 DNA-binding role demonstrated in model systems)*
3. Impaired linker-histone function *leads to* altered chromatin architecture — in model systems H1 depletion causes **decreased global nucleosome spacing and reduced local chromatin compaction** (Fan et al. 2005, PMID 16377562; Fan et al. 2003, PMID 12808097). *(demonstrated in mouse ES cells/embryos — branch: model-organism evidence)*
4. Altered chromatin state *results in* a **genome-wide DNA hypomethylation episignature** with loss of CpG methylation at specific loci — *"Histone H1 depletion ... some H1-regulated genes lose specific CpG methylation"* in mouse ES cells (PMID 16377562), and a reproducible blood hypomethylation signature in patients (PMID 31910894). *(demonstrated: patient methylomes + model mechanism)*
5. The episignature genes are **enriched for neuronal system development and function**, *leading to* dysregulated neurodevelopmental gene programs (PMID 31910894). *(demonstrated: functional enrichment; causal link to phenotype inferred)*
6. Dysregulated neurodevelopmental transcription *results in* the clinical phenotype — intellectual disability, hypotonia, craniofacial patterning differences, and multisystem anomalies (PMID 31400068, 33270410). *(inferred)*
7. **Branch (late/adult):** Linker-H1 dysfunction and chromatin-compaction changes may additionally *lead to* altered DNA-damage response and cellular/premature aging — H1-depleted cells show an altered DNA damage response and telomere changes (Murga et al. 2007, PMID 17893239), paralleling the premature-aging skin features (PMID 35156329) and late neurodegenerative optic/cerebellar atrophy (PMID 42318240). *(strongly inferred; mechanistic link to human aging phenotype not proven)*

**Molecular pathways / cellular processes:** The core defect is in **chromatin organization — GO:0006325 (chromatin organization)** and nucleosome/chromatin assembly — **GO:0006334 (nucleosome assembly)** — rather than a canonical signaling cascade (no Wnt/MAPK/mTOR involvement implicated). Downstream processes: transcriptional regulation and DNA methylation maintenance.

**Protein dysfunction:** Loss of C-terminal basic residues of linker histone H1.4 → impaired DNA condensation (loss-of-function or dominant-negative on chromatin; see §4).

**Epigenetic changes:** DNA hypomethylation episignature is both a mechanistic readout and a diagnostic biomarker (PMID 31910894).

**Upstream vs downstream:** Upstream = H1-4 frameshift → aberrant linker histone. Downstream = chromatin decompaction/nucleosome spacing change → DNA hypomethylation → neurodevelopmental transcriptional dysregulation → phenotype.

**Cell types / compartment:** Nuclear (**GO:0005634 (nucleus)**); phenotype prominently affects neurons (**CL:0000540 (neuron)**) and brain development, though H1.4 is ubiquitously expressed.

**Molecular profiling available:** Epigenomics (blood DNA-methylation episignature, PMID 31910894) is the best-characterized omics layer. Transcriptomic, proteomic, metabolomic, lipidomic, single-cell, and spatial data specific to Rahman syndrome were **not found** this session.

---

## 7. Anatomical Structures Affected

**Organ/system level (from clinical features):**
- **Central nervous system — UBERON:0000955 (brain)** — primary: intellectual disability, hypotonia, abnormal MRI; **corpus callosum — UBERON:0002336 (corpus callosum)** thinning is frequent (PMID 31400068). Late cerebellar and optic-nerve atrophy in one adult (PMID 42318240).
- **Endocrine** — thyroid (hypothyroidism) and pituitary (multiple hormone deficiency) (PMID 31400068, 37362168).
- **Cardiovascular** — atrial septal defect/cardiac anomalies (PMID 33270410).
- **Reproductive** — testes (cryptorchidism) (PMID 31400068).
- **Musculoskeletal** — spine (scoliosis), bone (reduced BMD), digits (brachydactyly) (PMID 33270410, 42318240).
- **Integumentary/ectodermal** — hair, nails, teeth, skin (PMID 33270410, 35156329).
- **Respiratory/upper airway** — larynx (laryngomalacia), sleep-disordered breathing (PMID 41358577).

**Tissue/cell level:** Effect is at the level of nucleated cells broadly (ubiquitous linker histone); neurodevelopmentally the brain/neuron (**CL:0000540 (neuron)**) is most clinically affected. No single targeted cell population has been proven.

**Subcellular level:** **Nucleus — GO:0005634 (nucleus)** / chromatin (the sole subcellular locus of pathology).

**Lateralization:** Bilateral/symmetric where applicable (e.g., bilateral optic neuropathy, PMID 42318240).

---

## 8. Temporal Development

- **Onset:** Congenital/early childhood. Hypotonia, developmental delay, and dysmorphism present from infancy; diagnosis often in childhood. A case diagnosed at 6 months is reported (PMID 35154720).
- **Onset pattern:** Chronic/insidious (static developmental disorder).
- **Progression:** Intellectual disability is generally static. The **facial gestalt is progressive/evolving** — becoming more distinctive with age (PMID 31400068). Height percentile may decline over childhood in a subset (PMID 29383847).
- **Course:** Chronic, lifelong, non-remitting. A **late neurodegenerative component** (cerebellar/optic atrophy, progressive visual decline and falls) is reported in adulthood in at least one 51-year-old (PMID 42318240) — suggesting possible vulnerability windows extending into mid-adult life, though this is a single case.
- **Critical periods:** Neurodevelopmental (prenatal/early childhood) for the core phenotype.
- **Duration / remission:** Lifelong; no remission.

---

## 9. Inheritance and Population

**Epidemiology:** Ultra-rare; no formal prevalence/incidence figure was retrievable this session (Orphanet blocked). Cumulative published cases: ~**47** (GeneReviews, PMID 33270410), **52** in a 2023 review (PMID 37605493), **70** in a 2026 review (PMID 41358577). Among a 48-child review, sex split was **21 males / 27 females** (PMID 35156329) — no strong sex bias evident.

**Inheritance (genetic):**
- **Autosomal dominant** (PMID 35156329, 41358577).
- **Predominantly de novo:** *Where parents were tested, all probands had de novo variants* (GeneReviews, PMID 33270410).
- **Penetrance:** Appears complete among carriers of the specific CTD frameshift; **expressivity is variable** (mild to profound ID; variable multisystem features). Rare transmission from a mildly affected parent is documented (affected mother with mild ID and premature-aging features transmitted c.368dup to her son, PMID 35156329).
- **Recurrence risk / mosaicism:** *"the recurrence risk to sibs is estimated to be 1%"* due to possible parental germline mosaicism (PMID 33270410). The **first somatic/mosaic case** was reported in 2026 (PMID 41358577).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effects / consanguinity / carrier frequency:** Not applicable (de novo dominant); no founder populations reported.

**Population demographics / geographic distribution:** Reported worldwide (Europe, North America, Australia, East Asia — e.g., Chinese and Japanese cases, PMID 35156329, 37362168). No ethnic enrichment or geographic clustering described. Variant-specific geographic distribution: none (recurrent frameshifts arise independently in the CTD hotspot).

---

## 10. Diagnostics

**Molecular diagnosis (definitive):** Identification of a heterozygous pathogenic/likely-pathogenic **frameshift variant in H1-4 (C-terminal hotspot)**. Per GeneReviews, diagnosis requires suggestive findings plus a heterozygous pathogenic H1-4 variant (PMID 33270410).

**Genetic testing approach:**
- **Exome sequencing (WES)** — the principal diagnostic modality in essentially all reports (PMID 28475857, 31400068, 35154720, 37605493); trio exome confirms de novo status (PMID 35156329).
- **Single-gene / targeted H1-4 analysis** and **multigene panels** (intellectual disability / overgrowth panels) are suitable once suspected.
- **Genome sequencing (WGS):** applicable but not required.
- **Chromosomal microarray / karyotype / FISH / mtDNA / repeat-expansion testing:** not informative (disease is caused by small frameshifts, not CNVs/aneuploidy/repeats).

**Epigenetic (episignature) diagnostics — a key adjunct:** A **peripheral-blood DNA-methylation classifier** distinguishes Rahman syndrome with high accuracy: methylome analysis of six affected subjects defined a hypomethylation signature; the classifier *"reached full sensitivity and specificity"* and reclassified an undiagnosed proband — *"We demonstrate an epigenetic signature in subjects with Rahman syndrome that can be used to reach molecular diagnosis"* (Ciolfi et al. 2020, PMID 31910894). Useful for resolving variants of uncertain significance.

**Clinical/imaging work-up:** Brain MRI (frequently abnormal; thin corpus callosum), thyroid function testing, echocardiography (ASD), skeletal/spine evaluation, DEXA (bone mineral density), and — per 2026 recommendations — airway assessment and polysomnography in children with stridor, desaturations, or sleep-related breathing problems (PMID 41358577).

**Differential diagnosis:** Other overgrowth-with-intellectual-disability (OGID) syndromes identified in the same cohort study — notably **Sotos syndrome (NSD1), Weaver/EZH2, DNMT3A-related (Tatton-Brown–Rahman), CHD8, EED-related** overgrowth; six epigenetic regulators (NSD1, EZH2, DNMT3A, CHD8, HIST1H1E, EED) together accounted for 44% of OGID cases (PMID 28475857). The declining-growth subset overlaps clinically with short-stature Sotos patients (PMID 29383847).

**Screening:** No population/newborn screening exists (ultra-rare, de novo). Cascade testing is generally not indicated given de novo origin; prenatal/preimplantation testing is possible once a familial variant is known (PMID 33270410).

---

## 11. Outcome / Prognosis

- **Life expectancy:** Appears normal — *"Life expectancy does not appear to be reduced in HIST1H1E syndrome"* (GeneReviews, PMID 33270410). No survival-rate/mortality tables exist (not a lethal or malignant condition).
- **Morbidity / disability:** Driven by lifelong intellectual disability (modal moderate; range mild–profound), behavioral/communication difficulties, and multisystem anomalies (cardiac, endocrine, skeletal). Functional dependence is common but variable.
- **Complications:** Scoliosis, reduced bone mineral density, hypothyroidism, cardiac defects, seizures, hearing loss, sleep-disordered breathing/airway compromise (PMID 33270410, 41358577), and — in adulthood, rarely — a neurodegenerative course with cerebellar/optic atrophy, falls, and visual loss (PMID 42318240).
- **Prognostic factors:** Severity of intellectual disability and burden of multisystem involvement; genotype–phenotype correlation is imperfect — *"different genotypes can produce different phenotypes, and the same phenotype can arise from different genotypes"* (PMID 37605493).
- **Prognostic biomarkers:** None validated; the methylation episignature is diagnostic rather than prognostic.
- **QoL measures:** No disease-specific or standardized QoL data found.

---

## 12. Treatment

**No disease-modifying or targeted therapy exists.** Management is entirely **supportive, symptomatic, and surveillance-based** (PMID 33270410).

- **Developmental/rehabilitative:** Early intervention, special education, and **speech/language rehabilitation** (explicitly recommended — PMID 35156329); physical and occupational therapy for hypotonia/motor delay.
- **Endocrine:** Thyroid hormone replacement for hypothyroidism; pituitary hormone replacement where indicated (PMID 37362168).
- **Cardiac:** Standard management/repair of atrial septal defect and other anomalies.
- **Surgical/interventional:** Orchidopexy for cryptorchidism; orthopedic management of scoliosis; airway surgery for laryngomalacia/obstructive apnea (two airway surgeries required in the reported severe-apnea infant, PMID 41358577).
- **Behavioral/psychiatric:** Management of anxiety, OCD-type behaviors, ADHD, and autism-spectrum features (PMID 33270410).
- **Supportive:** Audiology, ophthalmology (strabismus/refractive error; monitor for optic neuropathy), dental care, bone-health monitoring; polysomnography/airway assessment where sleep-disordered breathing is suspected (PMID 41358577).
- **Pharmacogenomics / gene/cell/RNA/immuno/targeted therapies / experimental trials:** None reported; no ClinicalTrials.gov interventional entries were identified this session.

*(NCIT clinical-intervention CURIEs were not looked up this session and are therefore omitted rather than guessed; applicable concepts include thyroid hormone replacement, orchidopexy, scoliosis surgery, and speech therapy.)*

---

## 13. Prevention

- **Primary prevention:** None possible (de novo dominant disorder); no modifiable risk factors.
- **Secondary prevention / early detection:** No population or newborn screening. Early molecular diagnosis (exome + methylation episignature) enables early intervention and anticipatory surveillance (cardiac, thyroid, skeletal, airway) (PMID 33270410, 31910894, 41358577).
- **Genetic counseling:** De novo origin means low sibling recurrence, estimated ~1% due to possible germline mosaicism (PMID 33270410). Affected individuals have a 50% transmission risk; variable expressivity should be counseled (mildly affected transmitting parent documented — PMID 35156329). Prenatal/preimplantation testing available once the familial variant is known.
- **Immunization / behavioral / public-health / environmental / prophylaxis:** Not applicable.
- **Tertiary prevention:** Surveillance-based management of complications (scoliosis, BMD, thyroid, cardiac, sleep/airway) as above.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** H1-4 (H1.4) is a somatic linker histone conserved across mammals; the mouse ortholog is *Hist1h1e* (H1e), part of a cluster with *Hist1h1c* (H1c) and *Hist1h1d* (H1d). *(Species NCBITaxon and NCBI Gene CURIEs were not looked up this session and are omitted rather than guessed.)*
- **Natural/spontaneous disease in other species:** No naturally occurring animal model of Rahman syndrome (OMIA entry not retrieved this session).
- **Comparative biology:** Linker-histone function is deeply conserved; mouse genetics (§15) show H1 subtypes are partly redundant but collectively essential (PMID 12808097).
- **Zoonotic/transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

There is **no published animal model engineered specifically to carry the human C-terminal H1-4 frameshift**. Mechanistic understanding comes from **mouse linker-histone knockout/depletion models** of the H1 family (model-organism, in vivo and ES-cell evidence):

- **Mouse, individual vs combined H1 knockouts (Fan et al. 2003, *Mol Cell Biol*, PMID 12808097):** Single H1-subtype knockouts are compatible with life (redundancy), but combined **triple knockout of H1c/H1d/H1e is embryonic lethal** by mid-gestation — *"H1 linker histones are essential for mouse development."* Triple-null embryos retain *"about 50% of the normal ratio of H1 to nucleosomes,"* and mice null for 5 of 6 H1 alleles are *"viable but ... underrepresented in litters"* and much smaller. H1 reduction caused *"global shortening of the spacing between nucleosomes."*
- **Mouse ES cells, H1-triple-depleted (Fan et al. 2005, *Cell*, PMID 16377562):** ~50% H1 reduction *"decreased global nucleosome spacing, reduced local chromatin compaction,"* yet *"expression of only a small number of genes is affected"* — many imprinted or X-linked — with loss of specific CpG methylation at some H1-regulated genes while global DNA methylation was unchanged. This is the mechanistic basis linking H1 dysfunction to the human **hypomethylation episignature**.
- **Mouse ES cells (Murga et al. 2007, *J Cell Biol*, PMID 17893239):** H1 depletion / global chromatin compaction changes alter the DNA-damage response and telomere length — potentially relevant to premature-aging/neurodegenerative features.
- **Mouse ES cells, genomic mapping (Cao et al. 2013, *PLoS Genet*, PMID 23633960):** H1c/H1d enriched at major satellites; depletion of H1c/H1d/H1e causes pericentric chromocenter clustering and de-repression of major satellites.

**Phenotype recapitulation / limitations:** These models recapitulate the *molecular* consequences of linker-histone dysfunction (altered nucleosome spacing, chromatin decompaction, locus-specific methylation changes) and demonstrate developmental essentiality, but they model **loss/depletion of H1**, not the human **heterozygous C-terminal frameshift** (likely a dominant-negative/altered-protein effect). No current model reproduces the full Rahman-syndrome phenotype (facial gestalt, intellectual disability, multisystem anomalies). *(Model databases such as MGI/IMPC were not queried this session.)*

---

## Evidence Summary (key PMIDs)

| PMID | Source type | Contribution |
|---|---|---|
| 28475857 | Human cohort (710 OGID) | Discovery of HIST1H1E as cause; protein-charge mechanism; 44% epigenetic-regulator yield |
| 29383847 | Human case + review | Growth pattern; proposed name "Rahman syndrome"; overgrowth often absent |
| 31400068 | Human cohort (n=30) | Core phenotype; 94-bp CTD frameshift hotspot; age-evolving gestalt; thin corpus callosum |
| 31910894 | Human methylome (n=6) | DNA-hypomethylation episignature; diagnostic classifier |
| 33270410 | GeneReviews (n=47) | Clinical synopsis; management; normal life expectancy; ~1% sib recurrence |
| 35156329 | Human (2 Chinese pts) + review (48) | Transmitted variant; premature-aging features; CTD frameshifts |
| 37362168 | Human case | Multiple pituitary hormone deficiency |
| 37605493 | Review (52 pts, 23 variants) | Genotype–phenotype; imperfect correlation |
| 41358577 | Review (70 cases) + case | Respiratory involvement; first mosaic case |
| 42318240 | Human case (51 y) | Cerebellar + optic atrophy; neurodegenerative expansion |
| 12808097 / 16377562 / 17893239 / 23633960 | Mouse / ES-cell | Linker-histone essentiality, chromatin/methylation mechanism |

**Verified ontology terms used:** MONDO:0044323 (Rahman syndrome); HGNC:4718 (H1-4); HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay); HP:0001252 (Hypotonia); HP:0000256 (Macrocephaly); HP:0009890 (High anterior hairline); HP:0002007 (Frontal bossing); HP:0000490 (Deeply set eye); HP:0000316 (Hypertelorism); HP:0000028 (Cryptorchidism); HP:0033725 (Thin corpus callosum); HP:0002650 (Scoliosis); HP:0000851 (Congenital hypothyroidism); HP:0001631 (Atrial septal defect); HP:0000729 (Autistic behavior); HP:0001250 (Seizure); GO:0006325 (chromatin organization); GO:0006334 (nucleosome assembly); GO:0005634 (nucleus); CL:0000540 (neuron); UBERON:0000955 (brain); UBERON:0002336 (corpus callosum).

**Not retrievable this session (flagged gaps):** Orphanet ORPHA code and formal prevalence class; ICD-10/ICD-11 and MeSH codes; gnomAD allele frequencies; per-phenotype HPO frequency percentages (JAX HPO annotation API blocked); ClinVar variant classifications; NCIT/CHEBI/NCBITaxon CURIEs (not looked up — omitted rather than guessed).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:17893239` (2 mentions) - Global chromatin compaction limits the strength of the DNA damage response.
  - shared terms: phenotype

Weighed against this report's own most characteristic terms: `syndrome`, `disability`, `intellectual`, `session`, `variant`, `rahman`, `h1-4`, `disorder`, `gene`, `hist1h1e`, `feature`, `genetic`, `affected`, `hypotonia`, `phenotype`, `frameshift`, `novo`, `patient`, `episignature`, `optic`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 24 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 22 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 0 |

23 of 24 terms resolved to a current term; the rest could not be looked up either way.