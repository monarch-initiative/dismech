---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T17:13:27.607435'
end_time: '2026-12-24T17:19:54.856660'
duration_seconds: 387.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Platelet-type Bleeding Disorder 14
  mondo_id: MONDO:0013597
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:614158
  synonyms: BDPLT14; TBXAS1 inherited bleeding disorder, platelet-type; inherited
    bleeding disorder, platelet-type caused by mutation in TBXAS1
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
  web_search_requests: 6
  num_turns: 19
  total_cost_usd: 1.50030751
  session_id: 945d1bfa-3949-4413-a161-92a1683834d1
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 59
  retrieval_calls: 53
  assistant_text_blocks: 11
citation_count: 11
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 3
  not_configured_terms:
  - OMIM:614158
  - NC_000007.14:139
  - MGI:98497
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Platelet-type Bleeding Disorder 14
- **MONDO ID:** MONDO:0013597 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:614158
- **Synonyms:** BDPLT14; TBXAS1 inherited bleeding disorder, platelet-type; inherited bleeding disorder, platelet-type caused by mutation in TBXAS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Platelet-type Bleeding Disorder 14** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and gathering sources.

Let me retrieve the primary OMIM entry and the original case reports.

Let me verify the key PMIDs and get the Ghosal syndrome discovery paper and Orphanet entry.

PubMed's web UI is bot-blocked, but the NCBI E-utilities API usually works. Let me use it directly.

Let me write a small script to query the API cleanly.

Let me run just the curl first.

Let me try the eutils API through the fetch agent instead.

Let me get the key abstracts verbatim via the API.

I could not reproduce the full abstracts verbatim. The sources are not pre-approved, so I am limited to short quotes (125 characters or fewer) and paraphrase the rest. The bibliographic details and PMIDs below are exact as returned. Every fetch returned HTTP 200.

**1. PMID 6101498 (efetch)**
- Citation: Lancet. 1980 Jan 19;1(8160):157. doi: 10.1016/s0140-6736(80)90642-x.
- Title: "Severe bleeding associated with defective thromboxane synthetase."
- Authors: Mestel F, Oetliker O, Beck E, Felix R, Imbach P, Wagner HP.
- The record contains no abstract text.

**2. PMID 6268139 (efetch)**
- Citation: Br J Haematol. 1981 Sep;49(1):29-41. doi: 10.1111/j.1365-2141.1981.tb07194.x.
- Title: "Familial bleeding tendency with partial platelet thromboxane synthetase deficiency: reorientation of cyclic endoperoxide metabolism."
- Authors: Defreyn G, Machin SJ, Carreras LO, Dauden MV, Chamone DA, Vermylen J.
- Full abstract, paraphrased: Three members of a family across three generations had a moderate bleeding tendency and a functional platelet defect. Their platelets did not aggregate with arachidonic acid. Thromboxane B2 and malondialdehyde formation were reduced, while prostaglandin F2a, E2, D2 and 6-keto PGF1a were increased. The authors read this as a partial platelet thromboxane synthetase deficiency with reoriented cyclic endoperoxide metabolism. They attribute the prolonged bleeding time to less thromboxane A2 and more the aggregation-inhibiting prostaglandins PGI2 and PGD2.

**3. PMID 18264100 (efetch)**
- I already reported this abstract in my previous reply, as a paraphrase. The citation is Nat Genet. 2008 Mar;40(3):284-6. doi: 10.1038/ng.2007.66. Nothing has changed, so I have not fetched it again.

**4. PMID 33595912 (efetch)**
- Citation: Mol Genet Genomic Med. 2021 Mar;9(3):e1494. doi: 10.1002/mgg3.1494. Epub 2021 Feb 17. PMCID: PMC8104173.
- Title: "Novel compound heterozygous variants of TBXAS1 presenting with Ghosal hematodiaphyseal dysplasia treated with steroids."
- Authors: Kim SY, Ing A, Gong S, Yap KL, Bhat R.
- Full abstract, paraphrased: The authors describe three Caucasian siblings from non-consanguineous parents. Two identical twins had transfusion-dependent normocytic anemia, thrombocytopenia, bone marrow fibrosis and cortical bone thickening. Sequencing found two compound heterozygous TBXAS1 variants, c.583_584del (p.Ala195Leufs*12) and c.1420G>T (p.Gly474Trp), inherited from the mother and father. The twins normalized on chronic steroids. Their sister has normal blood counts and the same variants, with cortical thickening, and needs no treatment.

**5. Search "Ghosal hematodiaphyseal aspirin COX treatment"**
- Count: 1
- PMIDs returned: **36574346**
- Top hit, efetch (PMID 36574346):
  - Citation: Blood. 2023 Mar 30;141(13):1553-1559. doi: 10.1182/blood.2022018667. PMCID: PMC10082374.
  - Title: "Nonsteroidal anti-inflammatory drugs as a targeted therapy for bone marrow failure in Ghosal hematodiaphyseal dysplasia."
  - Authors: Brown TJ, Barrett N, Meng H, Ricciotti E, McDonnell C, Dancis A, Qualtieri J, FitzGerald GA, Cotter M, Babushok DV.
  - Full abstract, paraphrased: The authors treated two patients with Ghosal hematodiaphyseal dysplasia, an adult and a child, with standard doses of NSAIDs (aspirin or ibuprofen). Both had rapid hematologic improvement and lower inflammatory markers, with no adverse events. Urinary prostaglandin metabolites rose, along with the lipoxygenase products 5-HETE and leukotriene E4. The authors conclude that standard-dose NSAIDs reduced both COX and LOX products, resolved the cytopenia, and should be considered first-line treatment.

URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=6101498
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=6268139
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=33595912
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term=Ghosal+hematodiaphyseal+aspirin+COX+treatment
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=36574346

I have strong primary sources. Let me look up the key ontology CURIEs via the EBI Ontology Lookup Service so I only cite verified IDs.

I now have a well-sourced evidence base. Writing the report.

---

# Comprehensive Research Report: Platelet-type Bleeding Disorder 14 (BDPLT14)

**MONDO:0013597 · OMIM:614158 · Causal gene: `TBXAS1` (thromboxane A synthase 1)**

### Interpretive note / scope (read first)

This report concerns the entity catalogued as **Bleeding disorder, platelet-type, 14 (BDPLT14; OMIM:614158; MONDO:0013597)**, defined by MedGen (UID 98307, Concept ID C0398635) as *"an inherited platelet-type bleeding disorder in which the cause is a mutation in the `TBXAS1` gene"* (NCBI MedGen, https://www.ncbi.nlm.nih.gov/medgen/?term=614158). The assigned causal gene is **`TBXAS1`** — `HGNC:11609`, NCBI Gene 6916, located at chromosome **7q34**, encoding **thromboxane A synthase 1 (TXAS/TBXAS1; UniProt P24557)**, the enzyme that converts prostaglandin H2 to thromboxane A2 (NCBI Gene 6916, https://www.ncbi.nlm.nih.gov/gene/6916; MedlinePlus, https://medlineplus.gov/genetics/gene/tbxas1).

A crucial caveat that recurs throughout: the **clinical/historical basis** of OMIM 614158 rests on older biochemical case reports of "thromboxane synthetase deficiency" (Mestel et al. 1980, PMID 6101498; Defreyn et al. 1981, PMID 6268139) that **predate gene cloning and were never molecularly confirmed to carry `TBXAS1` variants.** The molecular identification of `TBXAS1` as a human disease gene came from a **different, autosomal-recessive, high-bone-density disorder — Ghosal hematodiaphyseal dysplasia (GHDD; OMIM 231095)** — in which affected individuals have anemia rather than a prominent bleeding tendency (Geneviève et al. 2008, Nat Genet, PMID 18264100). Accordingly, the gene–disease relationship for BDPLT14 as a distinct "bleeding disorder" is **limited/provisional**: Genomics England's PanelApp lists the `TBXAS1`–"thromboxane synthase deficiency" link as provisional with **biallelic** (recessive) inheritance (https://panelapp.genomicsengland.co.uk/panels/175/gene/TBXAS1/), which conflicts with the autosomal-dominant framing in some aggregators (Disease Ontology). Where the evidence is thin or conflicting, I say so in that section rather than fill it in.

Evidence source types are flagged inline as **[human clinical]**, **[model organism]**, **[in vitro]**, or **[computational]**.

---

## 1. Disease Information

**Overview.** BDPLT14 is a rare inherited platelet-type bleeding disorder attributed to defective thromboxane A2 production or signaling in platelets, caused by alteration of `TBXAS1`-encoded thromboxane synthase. The historically described phenotype is a **mild-to-moderate mucocutaneous bleeding tendency** with normal platelet counts but defective platelet aggregation — notably **absent aggregation to arachidonic acid** and reduced thromboxane B2 generation (Defreyn et al. 1981, Br J Haematol 49(1):29–41, PMID 6268139). Orphanet characterizes the related clinical concept as "a rare genetic ... platelet disorder characterized by impaired platelet aggregation resulting from a defect in thromboxane synthesis or signaling, with mild to moderate bleeding such as easy bruising and prolonged nosebleeds" (Orphanet, via search snippet).

**Key identifiers (verified this session):**
- OMIM: **614158** (Bleeding disorder, platelet-type, 14)
- MONDO: **MONDO:0013597**
- MedGen: UID 98307 / Concept ID **C0398635** ("Thromboxane synthetase deficiency")
- SNOMED CT: **234477002**
- Related gene disorder (distinct): Ghosal hematodiaphyseal dysplasia, **OMIM 231095**
- ICD-10/ICD-11/MeSH: **No specific dedicated code retrieved** this session; the disorder falls generally under inherited platelet function disorders / qualitative platelet defects. (Not available — I was unable to retrieve a dedicated ICD-11 or MeSH descriptor specific to BDPLT14.)

Ontology: `MONDO:0013597` (the BDPLT14 class). `NCIT` / `HP` disease-level CURIE for BDPLT14 not retrieved.

**Synonyms:** BDPLT14; Thromboxane synthase deficiency / thromboxane synthetase deficiency; `TBXAS1` inherited bleeding disorder, platelet-type; inherited bleeding disorder, platelet-type caused by mutation in `TBXAS1` (MedGen; Disease Ontology via search snippets).

**Source type of information.** Almost entirely **aggregated disease-level resources** (OMIM, MedGen, Orphanet) layered on **individual-patient case reports** from the 1980s (Mestel 1980; Defreyn 1981). This is **not** an EHR- or registry-derived entity; no cohort/registry data specific to BDPLT14 were retrievable.

---

## 2. Etiology

**Disease causal factors — genetic.** The assigned cause is mutation in **`TBXAS1`** (thromboxane A synthase 1), 7q34 (NCBI Gene 6916). TXAS catalyzes prostaglandin H2 → thromboxane A2 (`GO:0004796` [thromboxane-A synthase activity]); loss of functional enzyme reduces platelet thromboxane A2, a key amplifier of platelet aggregation and a vasoconstrictor (NCBI Gene 6916; MedlinePlus). **[human clinical / in vitro]**

The foundational biochemical case reports describe:
- A 3-year-old girl with **massive gastrointestinal bleeding**, normal platelet count but defective aggregation (even to the endoperoxide PGH2) and no detectable plasma thromboxane B2 — interpreted as defective thromboxane A2 synthetase (Mestel et al., *Lancet* 1980 Jan 19;1(8160):157, "Severe bleeding associated with defective thromboxane synthetase," PMID 6101498). **[human clinical]** (This record has no abstract.)
- A three-generation family with moderate bleeding and a platelet functional defect: platelets did not aggregate with arachidonic acid; thromboxane B2 and malondialdehyde formation were reduced while PGF2α, PGE2, PGD2 and 6-keto-PGF1α were increased — interpreted as **partial platelet thromboxane synthetase deficiency with "reorientation" of cyclic endoperoxide metabolism** (Defreyn et al., *Br J Haematol* 1981;49(1):29–41, PMID 6268139). **[human clinical / in vitro]**

Note that a contemporaneous reinterpretation argued one such patient's defect reflected **impaired platelet response to thromboxane A2 and impaired calcium mobilization rather than a synthesis defect** (search snippet), underscoring mechanistic uncertainty.

**Genetic risk factors (causal variants / loci).** The causal locus is `TBXAS1` itself. No susceptibility/modifier loci or GWAS associations specific to BDPLT14 were retrievable. Molecularly confirmed pathogenic `TBXAS1` genotypes in the literature come from the GHDD phenotype (see §4).

**Environmental risk factors.** None established for BDPLT14. As a Mendelian platelet defect, the bleeding phenotype can be **unmasked or worsened by antiplatelet drugs (aspirin/NSAIDs), anticoagulants, surgery, trauma, and menstruation** — general to platelet function disorders rather than disease-specific (no BDPLT14-specific source retrieved; stated as clinical inference).

**Protective factors.** No genetic or environmental protective factors specific to BDPLT14 were retrievable. (Not available.)

**Gene–environment interactions.** None documented for BDPLT14. (Not available.)

---

## 3. Phenotypes

Because BDPLT14's phenotype derives from a handful of cases, frequencies are qualitative, not quantitative.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Epistaxis (prolonged nosebleeds) | Symptom/sign | Childhood onset; mild–moderate; episodic | `HP:0000421` (Epistaxis) |
| Easy bruising / ecchymoses | Clinical sign | Mild–moderate; episodic | `HP:0000978` (Bruising susceptibility) |
| Prolonged bleeding time | Laboratory abnormality | Markedly prolonged in the Defreyn family (PMID 6268139) | `HP:0003010` (Prolonged bleeding time) |
| Abnormal platelet aggregation (absent AA response) | Laboratory abnormality | Defective aggregation to arachidonic acid/PGH2; reduced TXB2 (PMID 6268139, 6101498) | `HP:0030402` (Abnormal platelet aggregation) |
| Gastrointestinal hemorrhage | Symptom/sign | Severe in index case (3-yr-old, PMID 6101498); appears variable/rare | `HP:0002239` (Gastrointestinal hemorrhage) |
| Menorrhagia | Symptom | Expected in affected females (general to platelet disorders; not BDPLT14-specific source) | `HP:0000132` (Menorrhagia) |

**Age of onset:** childhood (index GI-bleed case was 3 years old; familial cases presented across generations) (PMID 6101498, 6268139). **Severity:** variable — from severe GI bleeding in one child to mild/moderate mucocutaneous bleeding in the three-generation family. **Progression:** non-progressive/episodic, bleeding provoked by hemostatic challenge. **Frequency:** too few cases for percentages.

**Quality-of-life impact:** Not formally studied (no EQ-5D/SF-36/PROMIS data retrievable for BDPLT14). By analogy to mild inherited platelet function disorders, impact is typically modest except around surgery, childbirth, and menstruation. (Stated as inference; not available as BDPLT14-specific data.)

*Note on phenotype overlap:* In the molecularly confirmed `TBXAS1` (biallelic) disorder GHDD, the dominant phenotype is instead **anemia** (`HP:0001903`), **thrombocytopenia** (`HP:0001873`), **myelofibrosis/bone-marrow fibrosis** (`HP:0011974`), and **increased bone density** (`HP:0011001`) — not bleeding (PMID 18264100, 33595912). Blood clotting problems are generally *absent* in GHDD per MedlinePlus.

---

## 4. Genetic / Molecular Information

**Causal gene.** `TBXAS1` (`HGNC:11609`; NCBI Gene 6916; Ensembl ENSG00000059377; UniProt P24557; legacy symbol **CYP5A1**), chromosome **7q34**, ~20 exons, GRCh38 coordinates NC_000007.14:139,778,242–140,020,293 (NCBI Gene 6916, https://www.ncbi.nlm.nih.gov/gene/6916). The protein is an **endoplasmic-reticulum membrane** cytochrome-P450-family enzyme (TXA synthase).

**Pathogenic variants.** No `TBXAS1` variant was molecularly identified in the original BDPLT14/thromboxane-synthetase-deficiency bleeding cases (they predate gene cloning). The variants documented in the literature are from **GHDD** (biallelic `TBXAS1`):
- Geneviève et al. 2008 identified `TBXAS1` mutations in consanguineous GHDD families (**homozygous**, consistent with recessive loss of function) (PMID 18264100). **[human clinical]**
- Kim et al. 2021 reported **compound heterozygous** variants `c.583_584del (p.Ala195Leufs*12)` — a **frameshift** — and `c.1420G>T (p.Gly474Trp)` — a **missense** — in non-consanguineous siblings with GHDD (PMID 33595912; PMC8104173). **[human clinical]**
- MedlinePlus states "at least four mutations in the `TBXAS1` gene have been found to cause Ghosal hematodiaphyseal dysplasia" (https://medlineplus.gov/genetics/condition/ghosal-hematodiaphyseal-dysplasia).

**Variant classification / type / origin:** Reported disease alleles are **loss-of-function** (frameshift, missense) and **germline**; inheritance of the confirmed cases is **autosomal recessive** (homozygous or compound heterozygous). ACMG classifications and gnomAD allele frequencies specific to these variants were **not retrieved** this session (not available). No somatic involvement (non-neoplastic Mendelian disorder) — COSMIC/TCGA not applicable.

**Functional consequence.** Loss of thromboxane synthase activity (`GO:0004796`) → reduced thromboxane A2 (`CHEBI:15627`) and accumulation/shunting of the substrate prostaglandin H2 (`CHEBI:15554`) toward other prostaglandins (PMID 6268139; PMID 18264100).

**Modifier genes / epigenetics / chromosomal abnormalities.** None documented for this disorder (not available). The marked **intrafamilial variability** — e.g., a sibling with identical `TBXAS1` genotype but normal blood counts (Kim et al. 2021, PMID 33595912) — implies unidentified modifiers but none are characterized.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious causal/trigger factors are established for BDPLT14 (CTD/TOXNET-type exposures: not applicable; not available). The only clinically relevant non-genetic modifiers are **exogenous antiplatelet agents** (aspirin, other NSAIDs) that further suppress thromboxane generation and can exacerbate bleeding — a pharmacologic interaction, stated as clinical inference rather than a retrieved BDPLT14-specific finding. No infectious agents are involved (NCBI Taxonomy / pathogen databases: not applicable).

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **`TBXAS1` loss-of-function variant** reduces or abolishes functional **thromboxane A synthase** in platelets/megakaryocytes. *(demonstrated biochemically; molecular genotype inferred for the historical bleeding cases)* (PMID 6101498, 6268139).
2. This **leads to** reduced conversion of **prostaglandin H2 (`CHEBI:15554`) → thromboxane A2 (`CHEBI:15627`)** via the arachidonic-acid cascade (substrate arachidonic acid `CHEBI:15843`) (NCBI Gene 6916; PMID 18264100).
3. Reduced thromboxane A2 **results in** loss of the autocrine/paracrine amplification signal for platelet aggregation (TXA2 normally binds platelet TP receptors to drive secondary aggregation and granule release) → **defective platelet aggregation, especially absent response to arachidonic acid** (`GO:0070527` [platelet aggregation]; `HP:0030402`) (PMID 6268139). *(demonstrated in vitro)*
4. **Branch (substrate reorientation):** accumulated PGH2 is **shunted** toward other prostaglandins — PGD2, PGE2 (`CHEBI:15551`), PGF2α, and PGI2 (6-keto-PGF1α). Several of these (PGI2, PGD2) are themselves **aggregation inhibitors**, which **further impairs** hemostasis and **contributes to** the markedly prolonged bleeding time (PMID 6268139). *(demonstrated; proposed as the "reorientation of cyclic endoperoxide metabolism")*
5. The net platelet dysfunction **results in** the clinical bleeding phenotype: epistaxis, bruising, mucocutaneous and (rarely) gastrointestinal hemorrhage (`HP:0000421`, `HP:0000978`, `HP:0002239`) (PMID 6101498, 6268139). **[human clinical]**

**Alternative/competing mechanism (same clinical picture).** In at least one historical patient the defect was argued to be **impaired platelet *response* to thromboxane A2 and impaired calcium mobilization** rather than impaired synthesis (search snippet) — i.e., a downstream signaling rather than an enzymatic lesion. This is why the disease concept spans "thromboxane synthesis **or** signaling" defects (Orphanet).

**Divergent downstream biology in the recessive `TBXAS1` disorder (GHDD).** Geneviève et al. showed that in cultured primary **osteoblasts** (`CL:0000062`), TXAS and thromboxane A2 modulate expression of **TNFSF11 (RANKL)** and **TNFRSF11B (osteoprotegerin)** — linking the enzyme defect to dysregulated bone remodeling and increased bone density (PMID 18264100). **[in vitro / human clinical]** A proposed mechanism for GHDD's bone and marrow phenotype is that **excess PGH2 raises prostaglandin E2 (`CHEBI:15551`)**, contributing to the bone abnormalities and anemia (search snippet; MedlinePlus). Brown et al. 2023 further showed that in GHDD patients, substrate accumulation shunts into both **COX and lipoxygenase (LOX)** pathways, with elevated urinary prostaglandin metabolites plus 5-HETE and leukotriene E4; NSAID-mediated COX inhibition reduced these products and resolved cytopenias (PMID 36574346; PMC10082374). **[human clinical]**

- **Molecular pathway:** arachidonic-acid/eicosanoid cascade (prostaglandin–thromboxane biosynthesis). Cellular process: `GO:0070527` (platelet aggregation). Enzyme activity: `GO:0004796` (thromboxane-A synthase activity).
- **Protein dysfunction:** loss of function of ER-membrane TXAS (UniProt P24557).
- **Cell types:** `CL:0000233` (platelet), `CL:0000556` (megakaryocyte); for GHDD also `CL:0000062` (osteoblast) and `CL:0000092` (osteoclast).
- **Subcellular compartment:** endoplasmic reticulum membrane (per NCBI Gene description).
- Transcriptomic/proteomic/metabolomic single-cell datasets specific to BDPLT14: **not available/not retrieved.** Eicosanoid metabolite profiling (a targeted metabolomics approach) is the informative "omics" layer, demonstrated in both the 1981 family (PMID 6268139) and the 2023 GHDD study (PMID 36574346).

---

## 7. Anatomical Structures Affected

- **Body system:** hematologic / hemostatic system (cardiovascular–blood).
- **Primary cell/tissue:** circulating **platelets** (`CL:0000233`) and their precursor **megakaryocytes** (`CL:0000556`) in **bone marrow** (`UBERON:0002371`).
- **Secondary sites of manifestation (bleeding):** nasal mucosa (epistaxis), skin (ecchymoses), gastrointestinal tract (hemorrhage) — these are bleeding *sites*, not primary disease tissues (PMID 6101498, 6268139).
- **Subcellular:** endoplasmic reticulum membrane (site of TXAS).
- **Lateralization:** not applicable (systemic hematologic disorder).

For the recessive `TBXAS1` disorder GHDD, additional structures are affected: **long-bone diaphyses** (`UBERON:0004769`, diaphysis; cortical thickening/increased bone density `HP:0011001`) and bone marrow (fibrosis/anemia) (PMID 18264100, 33595912).

---

## 8. Temporal Development

- **Onset:** childhood for the bleeding phenotype (index GI case at 3 years; familial cases recognized across three generations) (PMID 6101498, 6268139). GHDD typically presents in infancy/childhood with anemia (PMID 33595912).
- **Onset pattern:** chronic/constitutional (lifelong), with episodic bleeding provoked by hemostatic challenge.
- **Progression/course:** non-progressive, episodic/fluctuating bleeding; lifelong trait. No defined "stages."
- **Remission:** not a remitting disorder; it is a stable constitutional defect. (For GHDD, hematologic parameters can **normalize on treatment** — steroids or NSAIDs; see §12 — PMID 33595912, 36574346.)
- **Critical periods:** perioperative, peripartum, and menstrual windows are the periods of greatest bleeding risk (clinical inference for platelet function disorders; no BDPLT14-specific source).

---

## 9. Inheritance and Population

- **Epidemiology:** **Ultra-rare**; no prevalence/incidence figures for BDPLT14 were retrievable (OMIM/Orphanet did not yield a numeric prevalence this session — treated as "unknown / <1/1,000,000" by rarity). The literature comprises a few families/cases. (Not available as a precise figure.)
- **Inheritance pattern — conflicting:** Sources disagree. The historical bleeding reports and some aggregators describe **autosomal dominant** transmission (three affected generations in Defreyn et al., PMID 6268139; Disease Ontology snippet). The **molecularly confirmed** `TBXAS1` disorder is **autosomal recessive** (homozygous/compound-heterozygous LOF), and Genomics England records the `TBXAS1` mode of inheritance as **biallelic** (https://panelapp.genomicsengland.co.uk/panels/175/gene/TBXAS1/). This discordance is itself a key finding: the dominant "partial thromboxane synthetase deficiency" bleeding trait and the recessive `TBXAS1` loss-of-function disorder may be biologically distinct. **This should be flagged in the knowledge-base entry.**
- **Penetrance/expressivity:** **Variable expressivity**, including an unaffected sibling carrying the same biallelic `TBXAS1` genotype as affected GHDD brothers (PMID 33595912) — implying incomplete penetrance and/or modifiers.
- **Anticipation / germline mosaicism:** not documented (not applicable/not available).
- **Founder effects / consanguinity:** GHDD was identified in **consanguineous** families, chiefly from the **Middle East and India** (PMID 18264100; MedlinePlus). This reflects recessive inheritance; no defined founder haplotype was retrieved.
- **Carrier frequency:** not available (no gnomAD figure retrieved for specific alleles).
- **Sex ratio / age distribution:** no sex predilection documented; onset in childhood.

---

## 10. Diagnostics

**Laboratory / functional tests (the diagnostic core for a thromboxane-pathway platelet defect):**
- **Platelet aggregometry (light transmission):** characteristic **absent/markedly reduced aggregation to arachidonic acid**, with absent second-wave aggregation; typically impaired response to agents acting via TXA2, with relatively preserved response to high-dose ADP/thrombin (PMID 6268139). This pattern phenocopies aspirin ingestion and COX-1 (PTGS1) deficiency.
- **Thromboxane metabolite assays:** reduced **thromboxane B2** (stable TXA2 metabolite) and reduced malondialdehyde; increased PGD2/PGE2/PGF2α/6-keto-PGF1α on eicosanoid profiling (PMID 6268139).
- **Bleeding time / PFA-100:** prolonged bleeding time reported (PMID 6268139).
- **Platelet count/morphology:** normal count (distinguishes from thrombocytopenic platelet disorders) (PMID 6101498).

**Biomarkers / imaging / electrophysiology / biopsy:** No disease-specific circulating biomarker beyond eicosanoid profiling. Imaging and electrophysiology are not applicable to BDPLT14. (For GHDD, radiographs show diaphyseal cortical thickening/increased density, and marrow biopsy shows fibrosis — PMID 18264100, 33595912.)

**Genetic testing:** Definitive diagnosis requires **`TBXAS1` sequencing**. MedGen lists **11 Genetic Testing Registry (GTR) tests** for this condition, including sequence analysis, **deletion/duplication** analysis (≥8 assays), and **targeted variant** analysis (NCBI MedGen). Appropriate approaches: single-gene `TBXAS1` sequencing, **inherited-platelet-disorder / inherited-bleeding-disorder gene panels** (TBXAS1 is included in Genomics England panels 175 "Inherited bleeding disorders" and 545 "Bleeding and platelet disorders"), WES, or WGS. CMA/karyotype/FISH/mtDNA/repeat-expansion testing are **not applicable**.

**Clinical criteria / differential diagnosis.** No formal diagnostic criteria exist. Key differentials for an "aspirin-like" aggregation defect:
- **Cyclooxygenase-1 (PTGS1/COX-1) deficiency** — upstream enzyme defect; distinguished because COX-1 deficiency impairs generation of all downstream prostaglandins/thromboxane, whereas TXAS deficiency causes PGH2 reorientation toward *elevated* other prostaglandins (search snippets on PTGS1 cases).
- **Thromboxane receptor (TBXA2R) defects** — downstream signaling defect with normal TXA2 synthesis.
- **Exogenous aspirin/NSAID effect** — acquired, reversible.
- Other secretion/release-reaction defects (cf. Wu et al. 1981, PMID 7470394).

**Omics-based diagnostics:** targeted **eicosanoid metabolomics** (urinary/plasma prostaglandin and thromboxane metabolites) is the relevant modality (PMID 6268139, 36574346). Liquid biopsy/epigenomics: not applicable.

**Screening:** Newborn/population screening not applicable. **Cascade genetic testing** of relatives is appropriate once a `TBXAS1` genotype is established. (ACMG newborn-screening inclusion: not applicable.)

---

## 11. Outcome / Prognosis

- **Survival/mortality:** The isolated bleeding trait is generally **not life-limiting**; prognosis is good with appropriate hemostatic management, though **severe/life-threatening hemorrhage can occur** (the index case had massive GI bleeding — PMID 6101498). No survival statistics exist for BDPLT14 (not available).
- **Morbidity/function:** Morbidity relates to bleeding events (anemia from blood loss, procedural/peripartum bleeding). No disability or QoL instrument data retrieved (not available).
- **Complications:** iron-deficiency anemia from chronic blood loss; perioperative/peripartum hemorrhage. (For GHDD specifically, transfusion-dependent anemia and marrow failure are the major morbidities — PMID 33595912.)
- **Recovery/prognostic factors:** bleeding severity appears to track with the **degree of residual thromboxane synthesis** (partial vs near-complete deficiency; PMID 6268139) — stated as mechanistic inference. No validated prognostic biomarkers (not available).

---

## 12. Treatment

**No BDPLT14-specific approved therapy exists.** Management is that of inherited platelet function disorders generally; the sourced, disease-relevant interventions are below.

**For bleeding (platelet-type phenotype) — general principles (clinical inference, not BDPLT14-specific trials):**
- **Antifibrinolytics** — tranexamic acid / aminocaproic acid for mucosal bleeding and procedures.
- **Desmopressin (DDAVP)** — often used empirically in mild platelet function disorders.
- **Platelet transfusion** — for severe/refractory bleeding or major surgery.
- **Avoidance of aspirin/NSAIDs** and other antiplatelet agents.
- Hormonal management of menorrhagia.
(These are standard-of-care generalizations; no BDPLT14-specific efficacy data were retrieved.)

**For the recessive `TBXAS1` disorder (GHDD) — sourced, and mechanistically informative:**
- **Corticosteroids** (e.g., prednisone, `NCIT:C770`) — traditional first-line; normalize hemoglobin and platelet counts in GHDD (PMID 33595912, Kim et al. 2021). **[human clinical]**
- **NSAIDs / COX inhibitors** — Brown et al. 2023 (*Blood* 141(13):1553–1559, PMID 36574346) treated two GHDD patients with **standard-dose aspirin (`NCIT:C287`) or ibuprofen (`NCIT:C561`)**, with rapid hematologic improvement, reduced inflammatory markers, and no adverse events; they propose NSAIDs **"should be considered first-line treatment"** for GHDD marrow failure. The rationale: blocking COX reduces the excess prostaglandin and lipoxygenase products that accumulate when TXA2 cannot be made. **[human clinical]** — *Note the apparent paradox: NSAIDs would normally be contraindicated in a bleeding-type platelet disorder, so this applies to the GHDD/anemia phenotype, not to a patient presenting with the bleeding trait.*

**Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none reported for this disorder (not available). **Surgery/rehabilitation:** not applicable. **Experimental trials:** no BDPLT14- or GHDD-specific interventional NCT trials were retrieved this session (not available). **Pharmacogenomics:** not applicable/not available.

NCIT intervention CURIEs (verified): `NCIT:C287` (Aspirin), `NCIT:C561` (Ibuprofen), `NCIT:C770` (Prednisone).

---

## 13. Prevention

- **Primary prevention:** Not applicable to a Mendelian trait beyond reproductive options. Avoidance of antiplatelet drugs/NSAIDs prevents bleeding exacerbation in affected individuals (clinical inference).
- **Secondary prevention:** cascade genetic testing of at-risk relatives; pre-procedural hematologic optimization.
- **Tertiary prevention:** peri-operative/peri-partum hemostatic prophylaxis (antifibrinolytics, DDAVP, platelet support) to prevent hemorrhagic complications (clinical inference).
- **Genetic counseling:** essential, complicated by the **unresolved inheritance model** (dominant partial-deficiency trait vs recessive LOF disorder) and documented variable expressivity/incomplete penetrance (PMID 33595912). Consanguinity counseling is relevant given the recessive GHDD families (PMID 18264100). Prenatal/preimplantation testing is feasible once a familial `TBXAS1` genotype is defined.
- **Immunization / public health / environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human (*Homo sapiens*); the orthologous gene exists in mouse (*Mus musculus*). (I did not independently verify NCBITaxon CURIEs this session, so I give species names rather than assert IDs.)
- **Orthologous gene:** Mouse ortholog **Tbxas1**, **MGI:98497** (verified via Mouse Genome Informatics, https://www.informatics.jax.org/accession/MGI:98497). NCBI human Gene ID 6916.
- **Natural disease in other species / veterinary relevance / comparative pathology / zoonosis:** No naturally occurring `TBXAS1` bleeding disorder in companion animals or wildlife was retrieved (OMIA not queried successfully this session). (Not available.) Thromboxane biology is **evolutionarily conserved** across mammals (basis for mouse modeling), but no species-specific natural disease was documented. Zoonotic potential: not applicable.

---

## 15. Model Organisms

No model specific to **BDPLT14** was retrieved. The relevant, confirmed resource is the **mouse ortholog Tbxas1 (MGI:98497)** (Mouse Genome Informatics). Thromboxane-synthase and thromboxane-pathway knockout/receptor-knockout mice are standard tools for studying platelet TXA2 signaling in hemostasis, but I did **not retrieve a specific published `Tbxas1`-knockout line and its phenotype** this session, so I will not assert its characteristics.

- **Model types available in principle:** murine knockout/knock-in; the human phenotype can also be interrogated in **patient-derived platelets ex vivo** (the actual basis of the historical mechanistic work — PMID 6268139) and in **patient primary osteoblast cultures** (used by Geneviève et al. to link TXAS to RANKL/OPG — PMID 18264100). **[in vitro / human clinical]**
- **Phenotype recapitulation / limitations / databases (MGI, IMPC, etc.):** **Not available** — not retrieved this session. This is a genuine gap; populating it would require querying MGI/IMPC directly for `Tbxas1` phenotype annotations.

---

## Consolidated Evidence Table (verified sources)

| Claim | Source | Type |
|---|---|---|
| BDPLT14 defined as inherited platelet-type bleeding disorder caused by `TBXAS1` mutation; synonyms BDPLT14; SNOMED 234477002; MONDO:0013597 | NCBI MedGen C0398635 (UID 98307) | Aggregated |
| Severe GI bleeding + defective thromboxane synthetase, 3-yr-old girl | Mestel F et al., *Lancet* 1980;1(8160):157, **PMID 6101498** | Human clinical |
| Three-generation family, partial platelet thromboxane synthetase deficiency, absent AA aggregation, reduced TXB2/MDA, increased other prostaglandins, prolonged bleeding time | Defreyn G et al., *Br J Haematol* 1981;49(1):29–41, **PMID 6268139**, DOI 10.1111/j.1365-2141.1981.tb07194.x | Human clinical / in vitro |
| `TBXAS1` encodes thromboxane synthase; mutations cause Ghosal syndrome (GHDD); TXAS/TXA2 modulate RANKL (TNFSF11) and OPG (TNFRSF11B) in osteoblasts | Geneviève D et al., *Nat Genet* 2008;40(3):284–6, **PMID 18264100**, DOI 10.1038/ng.2007.66 | Human clinical / in vitro |
| Compound-het `TBXAS1` c.583_584del (p.Ala195Leufs*12) + c.1420G>T (p.Gly474Trp); GHDD normalized on steroids; unaffected sib with same genotype | Kim SY et al., *Mol Genet Genomic Med* 2021;9(3):e1494, **PMID 33595912**, PMC8104173 | Human clinical |
| Standard-dose NSAIDs (aspirin/ibuprofen) reverse GHDD marrow failure; reduced COX+LOX products; proposed first-line | Brown TJ et al., *Blood* 2023;141(13):1553–9, **PMID 36574346**, PMC10082374 | Human clinical |
| Related release-reaction bleeding defect (differential) | Wu KK et al., *Br J Haematol* 1981;47(2):241–9, **PMID 7470394** | Human clinical |
| Thromboxane synthetase inhibitor reorients endoperoxide metabolism | Vermylen J, Deckmyn H, *Br J Clin Pharmacol* 1983;15 Suppl 1:17S–22S, **PMID 6297527** | In vitro / clinical |
| `TBXAS1`: HGNC:11609, Gene 6916, 7q34, 20 exons, UniProt P24557, ENSG00000059377, legacy CYP5A1; mouse Tbxas1 MGI:98497 | NCBI Gene 6916; MGI:98497 | Reference DB |
| `TBXAS1` provisional/biallelic in inherited-bleeding panels | Genomics England PanelApp panels 175 & 545 | Aggregated |
| GHDD: thick bones + anemia, marrow fibrosis, Middle East/India, ≥4 mutations, usually no clotting problems | MedlinePlus Genetics (TBXAS1; GHDD) | Aggregated |

### Verified ontology CURIEs used
`MONDO:0013597` (bleeding disorder, platelet-type, 14); `HGNC:11609` (`TBXAS1`); `GO:0004796` (thromboxane-A synthase activity); `GO:0070527` (platelet aggregation); `CHEBI:15627` (thromboxane A2); `CHEBI:15554` (prostaglandin H2); `CHEBI:15843` (arachidonic acid); `CHEBI:15551` (prostaglandin E2); `CL:0000233` (platelet); `CL:0000556` (megakaryocyte); `CL:0000062` (osteoblast); `CL:0000092` (osteoclast); `UBERON:0002371` (bone marrow); `UBERON:0004769` (diaphysis); `HP:0000421` (Epistaxis); `HP:0000978` (Bruising susceptibility); `HP:0003010` (Prolonged bleeding time); `HP:0030402` (Abnormal platelet aggregation); `HP:0002239` (Gastrointestinal hemorrhage); `HP:0001903` (Anemia); `HP:0001873` (Thrombocytopenia); `HP:0011974` (Myelofibrosis); `HP:0011001` (Increased bone mineral density); `HP:0000132` (Menorrhagia); `NCIT:C287` (Aspirin); `NCIT:C561` (Ibuprofen); `NCIT:C770` (Prednisone).

---

### Key limitations of this report
1. **OMIM and Orphanet full-text were not machine-retrievable** (403 / bot-challenge); clinical descriptions rely on MedGen, MedlinePlus, Genomics England, and the primary PubMed records retrieved via the NCBI E-utilities API.
2. **No molecularly confirmed `TBXAS1` genotype exists for the original BDPLT14 bleeding cases** — the gene–disease assignment is inferred/provisional, and the inheritance model is genuinely conflicting (dominant partial-deficiency trait vs recessive LOF/GHDD). The knowledge-base entry should preserve this ambiguity.
3. **No epidemiologic (prevalence/incidence), QoL, model-organism phenotype, or trial data** specific to BDPLT14 were retrievable; these are marked "not available" rather than inferred.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:6101498`: "thromboxane synthetase deficiency"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614158` (2 mentions)
- `NC_000007.14:139` (1 mention)
- `MGI:98497` (6 mentions)

26 of 30 terms resolved to a current term; the rest could not be looked up either way.