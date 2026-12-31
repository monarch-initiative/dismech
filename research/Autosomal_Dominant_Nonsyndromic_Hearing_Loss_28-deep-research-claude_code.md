---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T02:52:46.485035'
end_time: '2026-12-31T02:56:42.241057'
duration_seconds: 235.76
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 28
  mondo_id: MONDO:0012083
  category: Mendelian
  causal_genes: GRHL2
  omim_id: OMIM:608641
  synonyms: DFNA28; deafness, autosomal dominant 28; autosomal dominant nonsyndromic
    deafness 28; GRHL2 autosomal dominant nonsyndromic deafness; autosomal dominant
    nonsyndromic deafness caused by mutation in GRHL2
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
  web_search_requests: 13
  num_turns: 19
  total_cost_usd: 1.02989825
  session_id: 92b24ee3-e677-4503-a6dc-57c41ec2bcf5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 63
  retrieval_calls: 61
  assistant_text_blocks: 3
citation_count: 20
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 21
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 1
  not_configured_terms:
  - OMIM:608641
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 28
- **MONDO ID:** MONDO:0012083 (if available)
- **Causal gene(s):** GRHL2
- **OMIM:** OMIM:608641
- **Synonyms:** DFNA28; deafness, autosomal dominant 28; autosomal dominant nonsyndromic deafness 28; GRHL2 autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in GRHL2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 28** covering all of the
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

I'm checking PMIDs and the key details (mouse models, ectodermal dysplasia, PPCD4, ontology IDs) before I write the report.

The Europe PMC lookups worked for all six records, but I cannot give the abstracts verbatim. Europe PMC is a non-preapproved source, so I am limited to paraphrase and quotes of 125 characters or fewer. The full abstracts are at the URLs listed below.

**1. DOI 10.1093/hmg/11.23.2877**
- PMID: 12393799
- Title: "Mutation of a transcription factor, TFCP2L3, causes progressive autosomal dominant hearing loss, DFNA28."
- Journal/year: Hum Mol Genet, 2002 (vol 11, issue 23, pp 2877-2885)
- Abstract (paraphrase): A large American family with autosomal dominant progressive non-syndromic sensorineural hearing loss was linked to chromosome 8q22 (designated DFNA28). A frameshift in TFCP2L3 was found, with the quote "a frameshift mutation (1609-1610insC) resulting in a premature translation stop codon." Mouse Tfcp2l3 expression was shown in epithelial tissues, including cells lining the cochlear duct.

**2. DOI 10.3390/genes12040484**
- PMID: 33810548
- Title: "Novel GRHL2 Gene Variant Associated with Hearing Loss: A Case Report and Review of the Literature."
- Authors: Trebusak Podkrajsek K, Tesovnik T, Bozanic Urbancic N, Battelino S.
- Journal/year: Genes (Basel), 2021 (vol 12, issue 4, p 484)
- Abstract (paraphrase): Next-generation sequencing in a family with moderate late-onset hearing loss identified a novel GRHL2 variant (NM_024915: c.1510C>T; p.Arg504Ter). A review of known GRHL2 variants suggests truncating variants are more likely to be associated with hearing loss.

**3. PMID 23813623** (abstract requested)
- Title: "Confirmation of GRHL2 as the gene for the DFNA28 locus."
- Journal/year: Am J Med Genet A, 2013 (vol 161A, issue 8, pp 2060-2065)
- Abstract (paraphrase): A second large family with post-lingual hearing loss of highly variable onset and progression carried a splice-site mutation (c.1258-1G>A) in GRHL2, which produces a p.Gly420Glufs*111 frameshift. The quote "post-lingual hearing loss with a highly variable age of onset and progression" is from the abstract.

**4. PMID 17921507** (title and abstract requested)
- Title: "The grainyhead like 2 gene (GRHL2), alias TFCP2L3, is associated with age-related hearing impairment."
- Journal/year: Hum Mol Genet, 2008 (vol 17, issue 2, pp 159-169)
- Abstract (paraphrase): An association study of 2418 age-related hearing impairment samples from nine centres in seven European countries genotyped 768 tag SNPs in 70 candidate genes. One GRHL2 SNP survived multiple-testing correction, and most associated SNPs lie in intron 1.

**5. DOI 10.3389/fcell.2023.1112069** (Forrester-Gauntlett 2023)
- PMID: 37745294
- Title: "Grainyhead-like 2 is required for morphological integrity of mouse embryonic stem cells and orderly formation of inner ear-like organoids."
- Authors: Forrester-Gauntlett B, Peters L, Oback B.
- Journal/year: Front Cell Dev Biol, 2023 (vol 11, article 1112069)
- Abstract (paraphrase): Grhl2 knockout mouse embryonic stem cells were larger and less uniform, with lower Cdh1 expression. In directed differentiation, they formed larger, less compacted inner ear-like organoids, which were rescued by re-expressing Grhl2. The abstract concludes with the quote "Grhl2 is required for morphological maintenance of ESCs."

**6. PMID 21610158** (abstract requested)
- Title: "Grhl2 deficiency impairs otic development and hearing ability in a zebrafish model of the progressive dominant hearing loss DFNA28."
- Journal/year: Hum Mol Genet, 2011 (vol 20, issue 16, pp 3213-3226)
- Abstract (paraphrase): A zebrafish grhl2b mutant had enlarged otocysts, malformed semicircular canals, and no response to sound. Expression of cldnb and epcam was abolished or reduced. Human wild-type GRHL2 mRNA rescued the defect, but the DFNA28 mutant mRNA did not.

**7. GRHL2 AND (hearing OR deafness), resultType=lite, pageSize=60**
- The response reports hitCount 257 (this is the verbatim JSON value).
- My verbatim read reached record 46 before the page was cut. Those records (PMID, year) are: 42793043 (2026), 42379497 (2026), 20301607 (1993), 41227304 (2025), 41368739 (2026), 41172132 (2025), 41255877 (2025), 43116762 (2026), 42371110 (2026), 41718270 (2026), 41023131 (2025), 39932703 (2025), 40055553 (2025), 41904122 (2026), 39556694 (2024), 40040362 (2025), 41897287 (2026), 40905249 (2025), 37928735 (2023), 43210850 (2026), 39807511 (2025), 40089864 (2025), 37062025 (2023), 37745294 (2023), 40682330 (2025), 39230647 (2025), 38610765 (2024), 39411148 (2024), 42360208 (2026), 40507467 (2025), 38321988 (2024), 40908956 (2025), 37374360 (2023), 37396925 (2023), 38412189 (2024), 37364051 (2023), 37893031 (2023), 37818124 (2023), 41668483 (2026), 38563181 (2024), 37730634 (2023), 36672845 (2022), 33810548 (2021), 38539359 (2024), 32048449 (2020), 37107638 (2023).
- Titles were in the verbatim JSON for each of these records, but I have not reproduced them here because of the quoting limit on this source. The caller can get them from the URL.
- The remaining records were not read verbatim. A model-extracted summary of that part lists 15 further records, but it says the page gives no total hit count, which contradicts the JSON. Treat that summary as unverified and do not rely on it. One of its entries (PMID 35903368) is plausible, but I have not checked it against the page.
- Final URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=GRHL2%20AND%20(hearing%20OR%20deafness)&resultType=lite&format=json&pageSize=60

**Other Europe PMC responses (all HTTP 200)**
- Item 1 (DOI hmg/11.23.2877): hitCount 1, PMID 12393799.
- Item 2 (DOI genes12040484): hitCount 1, PMID 33810548.
- Item 3 (EXT_ID 23813623): hitCount 1, PMID 23813623.
- Item 4 (EXT_ID 17921507): hitCount 1, PMID 17921507.
- Item 5 (DOI fcell.2023.1112069): hitCount 1, PMID 37745294.
- Item 6 (EXT_ID 21610158): hitCount 1, PMID 21610158.

Final URLs read: the six `search?query=` URLs above, one per item.

**Disease Characteristics Report: Autosomal Dominant Nonsyndromic Hearing Loss 28 (DFNA28)**

**How I read the request:** This report covers MONDO:0012083 (autosomal dominant nonsyndromic hearing loss 28), OMIM:608641. The causal gene is **GRHL2** (grainyhead-like transcription factor 2, alias TFCP2L3; HGNC:2799 (GRHL2); gene OMIM *608576).

**Limits of this research:**
- I could not open the PubMed, OMIM or Orphanet pages; automated fetches were blocked.
- I confirmed PMIDs through Europe PMC and search-result metadata.
- I could not retrieve full abstracts verbatim. Quotes below are short abstract fragments shown in search results or Europe PMC, and some details are paraphrased.
- I could not retrieve the Orphanet number, ICD codes, MeSH ID, ClinGen gene-validity classification or gnomAD frequencies. Where those are missing, the section says so.

---

## 1. Disease Information

**Overview.** DFNA28 is a rare, autosomal dominant, non-syndromic sensorineural hearing loss caused by heterozygous variants in GRHL2.
- **Gene:** GRHL2 encodes an epithelial transcription factor of the grainyhead/CP2 family, on chromosome 8q22.
- **Typical presentation:** Hearing loss starts after language acquisition (post-lingual), gets worse over time, and both onset and progression vary widely.
- **Original family:** It was first described in a large North American family. Linkage mapped the locus to 8q22 (marker GAAT1A4), and the locus was named DFNA28 (Peters et al., 2002, *Hum Mol Genet* 11:2877–2885, **PMID 12393799**, DOI 10.1093/hmg/11.23.2877; OMIM summary at https://ncbi.nlm.nih.gov/omim/608576).
- **MONDO definition** (retrieved via OLS): "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the GRHL2 gene."

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0012083 (autosomal dominant nonsyndromic hearing loss 28) |
| OMIM (phenotype) | 608641 |
| OMIM (gene) | 608576 (GRHL2) |
| HGNC | HGNC:2799 (GRHL2) |
| MedGen/GTR concept | C1837640 (https://ncbi.nlm.nih.gov/gtr/conditions/C1837640) |
| KEGG Disease | H00604, the grouped "Deafness, autosomal dominant" entry (https://www.kegg.jp/entry/H00604) |
| Orphanet, ICD-10/11, MeSH | Not retrieved (Orphanet blocked automated access). DFNA28 is usually grouped under Orphanet's "autosomal dominant non-syndromic sensorineural deafness" and ICD-10 H90.3/H90.5 (sensorineural hearing loss), but I did not verify these. |

**Synonyms:** DFNA28; deafness, autosomal dominant 28; autosomal dominant nonsyndromic deafness 28; GRHL2-related autosomal dominant nonsyndromic deafness; TFCP2L3-related hearing loss.

**Evidence source type:** The evidence is aggregated, disease-level data drawn from a very small number of published families (human pedigree studies), plus ClinVar submissions. There are no EHR-derived cohorts.

---

## 2. Etiology

**Causal factors.** The cause is genetic: a heterozygous germline GRHL2 variant. Published variants are mostly truncating or frameshifting.
1. **c.1609_1610insC (1609–1610insC):** A frameshift that creates a premature stop codon, found in a large American family.
   - Peters et al. say the mutation results in *"a premature translation stop codon"* (PMID 12393799).
   - Its exon is reported as 14 in the original paper and as 13 in later descriptions; this is a numbering difference ([PMC3884766](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3884766/)).
2. **c.1258-1G>A:** A non-classical splice-site variant in intron 9 that produces p.Gly420Glufs*111, found in a second large German family (Vona et al., 2013, *Am J Med Genet A* 161A:2060–5, **PMID 23813623**).
   - Abstract: *"post-lingual hearing loss with a highly variable age of onset and progression."*
   - ClinVar lists it as Pathogenic, with no assertion criteria provided ([RCV000077792](https://ncbi.nlm.nih.gov/clinvar/RCV000077792)).
3. **c.1510C>T (p.Arg504Ter):** NM_024915. Found in a Slovenian mother and daughter with moderate, late-onset hearing loss (Trebušak Podkrajšek et al., 2021, *Genes* 12:484, **PMID 33810548**, [PMC8066333](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8066333/)).
   - The authors conclude that variants linked to hearing loss are more likely to be truncating, and that GRHL2 is an *"extremely rare cause of dominantly inherited hearing loss."*

**Genetic risk and susceptibility (beyond Mendelian DFNA28)**
- **Age-related hearing impairment (ARHI):** A European association study (2,418 samples from 9 centres in 7 countries; 768 tag SNPs in 70 candidate genes) found one GRHL2 SNP that survived multiple-testing correction. Most associated SNPs were in intron 1 (Van Laer et al., 2008, *Hum Mol Genet* 17:159–169, **PMID 17921507**).
- **Noise-induced hearing loss (NIHL) in Chinese workers:** Results are inconsistent and suggestive only.
  - Li et al., 2013 (*Ind Health*, **PMID 24131873**): the rs611419 AT/TT genotype was associated with protection (adjusted OR 0.71, 95% CI 0.52–0.98).
  - Chen et al., 2016 (IJERPH 13:561, [PMC4924018](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4924018/)): rs3735715 GG was associated with higher risk (adjusted OR 1.48). The authors note the findings *"were not significant after the Bonferroni correction"* and *"should be seen as suggestive."*
  - A 2015 *Environmental Health* study of EYA4, GRHL2 and DFNA5 also tested GRHL2 ([PMC4581404](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4581404/)); I did not retrieve its GRHL2-specific results.

**Environmental risk factors:** None are documented for DFNA28 itself. By analogy with the GRHL2 NIHL data above, noise exposure is a plausible modifier, but this is inferred and not shown in DFNA28 families.

**Protective factors:**
- Genetic: the GRHL2 rs611419 T allele was associated with protection against NIHL in one Chinese study (PMID 24131873). This has not been replicated, and its relevance to DFNA28 is unknown.
- Environmental: none documented.

**Gene–environment interaction:** Chen et al. reported that GRHL2 gene-by-noise interactions were stronger at higher noise exposure ([PMC4924018](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4924018/)). A NIH intramural poster describes building a mouse with the DFNA28-equivalent allele to test susceptibility to age-related or noise-induced loss; no results were reported ([NIH Research Festival poster](https://researchfestival.nih.gov/festival12/poster-GEN-GENOM-17.html)). I found no CTD-curated interactions specific to DFNA28.

---

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Sensorineural hearing loss that worsens over time | HP:0000408 (Progressive sensorineural hearing impairment) | Clinical sign / symptom | Post-lingual; childhood to adult | Mild to severe (variable) | Progressive | All affected members of the reported families | PMID 12393799; 23813623 |
| Post-lingual onset | HP:0008596 (Postlingual sensorineural hearing impairment) | Sign | — | — | — | Typical in the reported families | PMID 23813623 |
| Bilateral involvement | HP:0008619 (Bilateral sensorineural hearing impairment) | Sign | — | — | — | Reported as typical; this is an inference from family descriptions, and I did not verify per-patient data | PMID 12393799 |
| Late onset, moderate loss | HP:0003581 (Adult onset) | Onset modifier | Adult | Moderate | Progressive | Slovenian family | PMID 33810548 |
| Juvenile onset in some carriers | HP:0003621 (Juvenile onset) | Onset modifier | Childhood/adolescence | — | — | Some members (variable onset) | PMID 23813623 |
| Variable expressivity | HP:0003828 (Variable expressivity) | Inheritance modifier | — | — | — | Within and between families | PMID 23813623 |
| Possible high-frequency predominance | HP:0001757 (High-frequency sensorineural hearing impairment) | Sign | — | — | — | Not confirmed; I did not retrieve audiogram configuration | — |
| Tinnitus | HP:0000360 (Tinnitus) | Symptom | — | — | — | Not documented in the sources I retrieved | — |

- **Mode of inheritance:** HP:0000006 (Autosomal dominant inheritance).
- **Vestibular involvement:** Not documented in human DFNA28. Zebrafish grhl2b mutants show balance defects (PMID 21610158).
- **Quality of life:** No DFNA28-specific QoL data exist. Progressive adult-onset hearing loss generally affects communication, work and social participation. This is a general inference, not a disease-specific source.

---

## 4. Genetic / Molecular Information

**Causal gene:** GRHL2, HGNC:2799 (GRHL2), chromosome 8q22.3, transcript NM_024915.
- It encodes a CP2/grainyhead-family transcription factor that is widely expressed in human epithelia ([PMC3884766](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3884766/)).
- In mouse, Tfcp2l3 is expressed in epithelial tissues, including cells lining the cochlear duct (PMID 12393799).
- Grhl2 expression is high in the vestibular and cochlear duct, hair cells, supporting cells and stria vascularis (cited in Forrester-Gauntlett et al., 2023, **PMID 37745294**).

**Pathogenic variants (germline, heterozygous)**

| Variant | Type | Classification | Population | PMID |
|---|---|---|---|---|
| c.1609_1610insC | Frameshift; premature stop | Pathogenic (original segregation evidence; ClinVar status not retrieved) | North American | 12393799 |
| c.1258-1G>A (p.Gly420Glufs*111) | Splice acceptor; frameshift | Pathogenic (ClinVar, no assertion criteria) | German | 23813623 |
| c.1510C>T (p.Arg504Ter) | Nonsense | Reported as novel and likely causal; ClinVar status not retrieved | Slovenian | 33810548 |

- **Allele frequency:** I did not retrieve gnomAD values. These variants are described as private to the reported families.
- **Origin:** Germline only. No somatic role in deafness.
- **Functional consequence:**
  - Truncating variants suggest loss of function or haploinsufficiency.
  - A dominant-negative effect has also been proposed. Peters et al. hypothesized that a truncated protein lacking the C-terminal dimerization region could interfere with the wild-type protein. This is inferred.
  - In zebrafish, the DFNA28 mutant human GRHL2 mRNA failed to rescue grhl2b-deficient ears, while wild-type mRNA did. This shows the mutant has lost function in vivo (PMID 21610158).

**Allelic disorders of GRHL2 (for differential diagnosis and mechanism)**
- **Autosomal recessive ectodermal dysplasia syndrome (ECTDS, OMIM 616029):** Homozygous missense variants p.Tyr398His and p.Ile482Lys in the DNA-binding region, found in two Kuwaiti families. Three of six affected individuals had sensorineural deafness (Petrof et al., 2014, *Am J Hum Genet* 95:308–314, **PMID 25152456**).
- **Posterior polymorphous corneal dystrophy 4 (PPCD4, OMIM 618031):** Non-coding intron 1 variants (c.20+544G>T, c.20+257delT, c.20+133delA) that increase transcription and cause ectopic GRHL2 expression in corneal endothelium. This is a gain-of-expression mechanism (Liskova et al., 2018, *Am J Hum Genet* 102:447–459, **PMID 29499165**).

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported for DFNA28.

**Gene–disease validity:** The ClinGen Hearing Loss Expert Panel curated AD and AR hearing-loss genes separately (DiStefano et al., 2019, *Genet Med*, [s41436-019-0487-0](https://www.nature.com/articles/s41436-019-0487-0.pdf)). I could not retrieve the GRHL2–ADNSHL classification.

---

## 5. Environmental Information

- No toxin, lifestyle or infectious cause is part of DFNA28.
- Noise is a candidate modifier, based on the GRHL2 NIHL association studies (PMID 24131873; [PMC4924018](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4924018/)).
- Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (steps marked *inferred* have not been demonstrated in human or mammalian ear tissue):

1. A heterozygous truncating or splice variant in GRHL2 (PMID 12393799, 23813623, 33810548) **leads to** a premature stop codon, which **results in** nonsense-mediated decay and/or a C-terminally truncated GRHL2 protein. *NMD versus truncated-protein production has not been tested in patients (inferred).*
2. Reduced functional GRHL2 transcription factor activity in inner-ear epithelia **leads to** less transactivation of epithelial junction genes.
   - Shown in zebrafish: Grhl2b *"directly binds to the enhancers and promotes the expression of cldnb and epcam"* (PMID 21610158).
   - Shown in mammalian non-ear epithelia: Grhl2 activates Cldn4 and Cdh1 (Senga 2012 and Werth 2010, as cited in PMID 37745294).
3. Lower claudin, EpCAM and E-cadherin levels **result in** abnormal apical junctional complexes (tight and adherens junctions) in otic epithelial cells (zebrafish: PMID 21610158; mouse ESC/organoids: reduced Cdh1, PMID 37745294).
4. Impaired epithelial barrier and integrity in the cochlear duct **leads to** disrupted endolymph–perilymph compartmentalization and ionic homeostasis. *Inferred; not measured in DFNA28.*
   - **Branch A:** stria vascularis and marginal-cell barrier dysfunction **leads to** reduced endocochlear potential (inferred).
   - **Branch B:** gradual hair-cell and supporting-cell degeneration (inferred).
5. Cumulative cochlear dysfunction over years **results in** post-lingual progressive bilateral sensorineural hearing loss. Age- and noise-related stress may add to it; this is suggested by GRHL2 ARHI and NIHL associations (PMID 17921507, 24131873).

**Detail**
- **Pathways and processes:**
  - GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
  - GO:0070830 (bicellular tight junction assembly)
  - GO:0042472 (inner ear morphogenesis)
  - GO:0007605 (sensory perception of sound)
  - GRHL2 also represses epithelial-to-mesenchymal transition, including by directly repressing ZEB1 (PMID 29499165).
- **Cellular location:** GO:0005634 (nucleus).
- **Cell types:** CL:0000066 (epithelial cell); CL:0000855 (sensory hair cell); CL:0000630 (supporting cell).
- **Immune, metabolic and epigenetic changes:** None reported.
- **Omics, single-cell and CRISPR screens:** None specific to DFNA28.
  - Grhl2-knockout mouse embryonic stem cells form *"larger, less compacted"* inner ear-like organoids, which are rescued when Grhl2 is re-expressed. The abstract concludes *"Grhl2 is required for morphological maintenance of ESCs"* (PMID 37745294).
- **Upstream vs downstream:** Transcriptional loss of function (upstream) leads to junctional defects, which lead to epithelial and homeostatic failure, which leads to sensory-cell dysfunction (downstream). The mammalian-cochlea steps remain largely hypothetical.

---

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0001846 (internal ear); UBERON:0001844 (cochlea). Body system: auditory and sensory.
- **Secondary organs:** No secondary organ involvement (non-syndromic). The vestibular system is affected in zebrafish only.
- **Tissue:** Epithelium of UBERON:0001855 (cochlear duct of membranous labyrinth); UBERON:0002282 (stria vascularis of cochlear duct). Mouse expression supports these sites (PMID 12393799, 37745294).
- **Cells:** CL:0000066 (epithelial cell), CL:0000855 (sensory hair cell), CL:0000630 (supporting cell).
- **Subcellular:** GO:0005634 (nucleus) is where GRHL2 acts. The downstream effects fall on apical junctional complexes.
- **Laterality:** Bilateral. This is typical of ADNSHL and implied by family reports; I did not verify per-patient audiograms.

---

## 8. Temporal Development

- **Onset:** Post-lingual, gradual and insidious. Age at onset varies widely, from childhood to adulthood (PMID 23813623), and was late in the Slovenian family (PMID 33810548).
- **Progression:** Slowly progressive, at a variable rate. No formal stages. The course is lifelong and chronic, with no remission.
- **Critical periods:** Because onset is post-lingual, speech development is usually intact. Early detection in at-risk relatives allows timely amplification (general audiological principle, inferred).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** Appears high in adults, but age-dependent because onset varies (inferred from PMID 23813623).
- **Expressivity:** Variable (PMID 23813623).
- **Anticipation, mosaicism, founder effects, consanguinity:** None reported. Consanguinity is relevant only to the recessive GRHL2 ectodermal dysplasia (PMID 25152456).
- **Prevalence:** Unknown and extremely rare. The literature describes about three families: North American, German and Slovenian (PMID 12393799, 23813623, 33810548).
- **Sex ratio:** No sex bias expected (autosomal).
- **Geographic distribution:** Families reported in North America and Europe. I found no East Asian DFNA28 family reports.

---

## 10. Diagnostics

- **Clinical tests:**
  - Pure-tone and speech audiometry (closest NCIT term retrieved: NCIT:C184947 (Headphones Audiometry Testing)).
  - Tympanometry and otoacoustic emissions.
  - Vestibular testing if symptoms are present.
  - Imaging: CT or MRI of the temporal bone to exclude malformations. No DFNA28-specific imaging findings are reported.
- **Laboratory and biomarkers:** None.
- **Genetic testing:**
  - Multigene hearing-loss panels or exome sequencing that include GRHL2.
  - The second family was identified with an approximately 80-gene deafness panel (PMID 23813623).
  - The Slovenian family was identified by next-generation sequencing with Sanger confirmation (PMID 33810548).
  - Genome sequencing could detect deep-intronic or regulatory variants; relevant non-coding GRHL2 variants are known in PPCD4 (PMID 29499165).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated specifically, but are part of a broad hearing-loss work-up.
- **Differential diagnosis:**
  - Other ADNSHL loci with post-lingual progressive loss (e.g., DFNA2, DFNA9, DFNA10; listed for context, not sourced here).
  - Age-related or noise-induced hearing loss.
  - Syndromic GRHL2 disease: ectodermal dysplasia with deafness, distinguished by nail, skin, dental and asthma features (PMID 25152456).
- **Screening:** Cascade testing of at-risk relatives once the familial variant is known. Newborn screening may miss post-lingual-onset loss.

---

## 11. Outcome / Prognosis

- **Survival:** Life expectancy is normal; the disease is non-syndromic and has no reported mortality.
- **Morbidity:** Progressive communication disability. Severity ranges from moderate (PMID 33810548) to more severe, depending on the family and age.
- **Complications:** Psychosocial and occupational effects of hearing loss (general, not DFNA28-specific).
- **Prognostic factors:** Age and the individual's variable progression. No biomarkers.

---

## 12. Treatment

- **Pharmacotherapy or pharmacogenomics:** None.
- **Rehabilitation and supportive care:**
  - Hearing aids, NCIT:C183182 (Hearing Aid).
  - Cochlear implantation for severe-to-profound loss, NCIT:C157820 (Cochlear Implant).
  - Assistive listening devices and communication therapy.
  - There are no DFNA28-specific outcome data; cochlear implant outcomes are generally favourable in post-lingual hearing loss with an intact auditory nerve (general inference).
- **Gene, cell or RNA therapy:** None in development for GRHL2. I found no NCT trials specific to DFNA28.
- **Personalized approach:** Genotype confirmation guides counselling and monitoring. Because the course is progressive, serial audiometry is reasonable.

---

## 13. Prevention

- **Primary:** No way to prevent the genetic disease itself. Reproductive options include prenatal or preimplantation genetic testing for the familial variant.
- **Secondary:** Audiological surveillance of at-risk relatives.
- **Tertiary:** Noise protection and avoiding ototoxic drugs. This is a general recommendation, supported indirectly by the GRHL2–NIHL associations (PMID 24131873).
- **Counselling:** NCIT:C15240 (Genetic Counseling). Each child of an affected person has a 50% risk of inheriting the variant. Onset age is variable.
- **Immunization:** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring GRHL2-related deafness in animals was found (I did not search OMIA).
- Orthologs: zebrafish grhl2b, NCBITaxon:7955 (Danio rerio); mouse Grhl2, NCBITaxon:10090 (Mus musculus). Humans: NCBITaxon:9606 (Homo sapiens).
- Grhl2's role in otic epithelial development is evolutionarily conserved between fish and mammals (PMID 21610158).
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

**Zebrafish grhl2b Tol2-insertion mutant** (Han et al., 2011, *Hum Mol Genet* 20:3213–26, **PMID 21610158**). This is the main DFNA28 model.
- **Phenotype:** Enlarged otocysts, small or missing otoliths, malformed semicircular canals, insensitivity to sound and imbalanced swimming.
- **Molecular:** Reduced cldnb and epcam expression and abnormal apical junctions.
- **Rescue:** Wild-type human GRHL2 mRNA rescued the defects, but DFNA28 mutant mRNA did not. Co-injecting cldnb and epcam mRNA largely rescued the phenotype.
- **Limitations:** The model shows a developmental, early-onset defect, whereas human disease is progressive with post-lingual onset. It is a loss-of-expression model, not a heterozygous knock-in.

**Mouse**
- Grhl2-null mice die as embryos with neural tube closure defects. Heterozygous knockout mice are viable and fertile with a normal lifespan. Inner-ear analysis has been limited to the otocyst stage (reviewed in PMID 37745294).
- A DFNA28-equivalent knock-in allele was engineered (NIH poster, no results reported).
- **Grhl2-knockout mouse ESC-derived inner ear-like organoids:** Show junction/Cdh1-related morphological defects that are rescued by re-expressing Grhl2 (PMID 37745294).

**Resources:** ZFIN publication record [ZDB-PUB-110603-18](https://zfin.org/action/publication/ZDB-PUB-110603-18/disease). I did not query MGI or IMPC for Grhl2 hearing phenotypes.

---

### Key sources
- Peters LM et al. 2002 *Hum Mol Genet* — PMID 12393799 — https://zenodo.org/record/1234313
- Vona B et al. 2013 *Am J Med Genet A* — PMID 23813623 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3884766/
- Trebušak Podkrajšek K et al. 2021 *Genes* — PMID 33810548 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8066333/
- Han Y et al. 2011 *Hum Mol Genet* — PMID 21610158 — https://www.pubmed.gov/21610158/
- Van Laer L et al. 2008 *Hum Mol Genet* — PMID 17921507 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2556434
- Petrof G et al. 2014 *Am J Hum Genet* — PMID 25152456 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4157147/
- Liskova P et al. 2018 *Am J Hum Genet* — PMID 29499165 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5985340/
- Forrester-Gauntlett B et al. 2023 *Front Cell Dev Biol* — PMID 37745294 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10513505/
- Li X et al. 2013 *Ind Health* — PMID 24131873 — https://pubmed.ncbi.nlm.nih.gov/24131873
- Chen et al. 2016 IJERPH (GRHL2/POU4F3 NIHL) — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4924018/
- EYA4/GRHL2/DFNA5 NIHL study 2015 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4581404/
- ClinVar RCV000077792 — https://ncbi.nlm.nih.gov/clinvar/RCV000077792
- DiStefano MT et al. 2019 *Genet Med* (ClinGen HL curations) — https://www.nature.com/articles/s41436-019-0487-0.pdf
- NIH Research Festival poster (DFNA28 mouse) — https://researchfestival.nih.gov/festival12/poster-GEN-GENOM-17.html
- Ontology IDs were retrieved from EBI OLS4 (https://www.ebi.ac.uk/ols4).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608641` (1 mention)

29 of 31 terms resolved to a current term; the rest could not be looked up either way.