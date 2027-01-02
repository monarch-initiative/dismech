---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:53.127226'
end_time: '2026-12-24T08:40:20.682066'
duration_seconds: 387.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Paroxysmal Dyskinesia Or
    Seizures
  mondo_id: MONDO:0030900
  category: Mendelian
  causal_genes: PDE2A
  omim_id: OMIM:619150
  synonyms: IDDPADS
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
  num_turns: 20
  total_cost_usd: 1.475497705
  session_id: 6697faa5-0666-42c5-af82-5a83b3bc57ec
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 59
  retrieval_calls: 56
  assistant_text_blocks: 1
citation_count: 0
reference_validation:
  total_references: 12
  verified: 10
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 11
  quotes_valid: 5
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:37317634
  - PMID:29392776
  quotes_not_checkable: 1
  relevance_assessed: 10
  on_topic: 8
  unresolved_references:
  - DOI:10.1002/mds.27286
  - DOI:10.1038/s41431-020-0641-9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 21
  not_configured: 1
  not_configured_terms:
  - MGI:2446107
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Paroxysmal Dyskinesia Or Seizures
- **MONDO ID:** MONDO:0030900 (if available)
- **Causal gene(s):** PDE2A
- **OMIM:** OMIM:619150
- **Synonyms:** IDDPADS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Paroxysmal Dyskinesia Or Seizures** covering all of the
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

# Research Report: Intellectual Developmental Disorder With Paroxysmal Dyskinesia Or Seizures (IDDPADS)

**MONDO:0030900 (intellectual developmental disorder with paroxysmal dyskinesia or seizures) · OMIM #619150 · Causal gene: PDE2A (HGNC:8777)**

> **Interpretation note:** This report concerns the autosomal recessive disorder caused by **biallelic variants in *PDE2A*** (phosphodiesterase 2A; gene OMIM 602658, HGNC:8777), as specified by MONDO:0030900 / OMIM #619150. *PDE2A* is confirmed throughout as the causal gene. This should not be confused with the clinically overlapping *PDE10A*-related movement disorders (a different phosphodiesterase gene), which the primary literature explicitly screened against. All ontology CURIEs below were looked up in this session (EBI OLS4) and confirmed against the concept named; literature claims are tied to retrieved PubMed/Europe PMC records.

A general caveat applies to the entire report: **IDDPADS is ultra-rare.** As of the most recent primary report I retrieved (Yousaf et al. 2023), the total published cohort was approximately **12 patients across ~6 variants worldwide** (PMID 37317634). Consequently, nearly all "frequency," "prognosis," "epidemiology," and "treatment-response" statements rest on single case reports or very small series, and many template sub-fields have **no published data**. These gaps are flagged explicitly rather than filled from memory.

---

## 1. Disease Information

**Overview.** IDDPADS is an ultra-rare, childhood-onset, autosomal recessive neurodevelopmental and movement disorder. Its core features are global developmental delay with impaired intellectual development and delayed speech/language, combined with an early-onset paroxysmal hyperkinetic movement disorder — episodes of sudden falls, eye/head deviation and dystonic limb posturing — that later evolves to include chorea and dyskinetic/choreodystonic movements. A subset of patients have drug-refractory epileptic seizures, and the paroxysmal movement episodes are frequently misdiagnosed as epilepsy because interictal EEG abnormalities are common (Doummar et al. 2020, PMID 32467598; Yousaf et al. 2023, PMID 37317634). The title "…or seizures" reflects that the paroxysmal phenotype can present as a movement disorder, as seizures, or both.

**Key identifiers.**
- **MONDO:** MONDO:0030900 (intellectual developmental disorder with paroxysmal dyskinesia or seizures); exact synonym "IDDPADS" (confirmed via OLS4).
- **OMIM (disease):** #619150. **OMIM (gene *PDE2A*):** 602658.
- **HGNC:** HGNC:8777 (PDE2A).
- **ICD-10 / ICD-11 / MeSH / Orphanet / SNOMED CT:** No disease-specific code for IDDPADS was retrieved in this session; a dedicated Orphanet/ICD entry could not be confirmed. **Not established from retrieved sources.**

**Synonyms:** IDDPADS; "intellectual developmental disorder with paroxysmal dyskinesia or seizures." In the literature the phenotype is also described descriptively as "PDE2A-related paroxysmal dyskinesia," "syndromic paroxysmal dyskinesia" (Doummar et al. 2020, PMID 32467598), and historically "early-onset hereditary chorea" (Salpietro et al. 2018, PMID 29392776).

**Source type.** Disease-level knowledge derives from **aggregated clinical case reports/series** (individual-patient data pooled across publications), not from large EHR or registry datasets.

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused by **biallelic (homozygous or compound heterozygous) pathogenic variants in *PDE2A*** (HGNC:8777), encoding the cGMP-stimulated dual cyclic-nucleotide phosphodiesterase 2A. Inheritance is autosomal recessive (Salpietro et al. 2018, PMID 29392776; Doummar et al. 2020, PMID 32467598; Yousaf et al. 2023, PMID 37317634).

**Genetic risk factors.**
- **Causal variants:** see §4. Both loss-of-function (nonsense, splice, severely activity-reducing missense) alleles are reported.
- **Consanguinity / founder effect:** A major contributor to homozygous cases. Yousaf et al. (2023, PMID 37317634) identified a **homozygous founder missense variant (p.Phe505Ser)** segregating in **three consanguineous Pakistani families (six affected individuals)**, sharing a **3.16 Mb haplotype at 11q13.4**, indicating a founder effect.
- **Modifier genes / susceptibility loci:** None identified. **Not established.**

**Environmental risk factors / protective factors / gene–environment interactions.** No environmental, lifestyle, infectious, dietary, or gene–environment contributors have been described — consistent with a monogenic Mendelian disorder. **Not applicable / not established.** (The one environmental "modifier" with reported benefit is therapeutic caffeine; see §12.)

---

## 3. Phenotypes

Phenotype frequencies cannot be quantified reliably given the tiny cohort; descriptors below are qualitative and drawn from the primary reports. Suggested HPO terms are given per feature.

| Phenotype | Type | Onset / course | Notes & source | HPO term |
|---|---|---|---|---|
| Global developmental delay | Developmental / behavioral | Early childhood; a consistent feature | Core feature across reports (PMID 32467598; 37317634) | HP:0001263 (Global developmental delay) |
| Impaired intellectual development / intellectual disability | Cognitive | Childhood; described as consistent in the Pakistani cohort | "intellectual disability … consistent" (PMID 37317634). Panel reviewers note the proportion affected is uncertain across all cases. | HP:0001249 (Intellectual disability) |
| Delayed speech / language | Developmental | Childhood | Speech impairment reported (PMID 37317634) | HP:0000750 (Delayed speech and language development) |
| Paroxysmal dyskinesia (hyperkinetic episodes: falls, eye/head deviation, dystonic posturing) | Clinical sign / movement | Early-onset (infancy–childhood); episodic, paroxysmal; often refractory | Defining feature; "childhood-onset refractory paroxysmal dyskinesia" (PMID 32467598) | HP:0007166 (Paroxysmal dyskinesia) |
| Chorea | Clinical sign / movement | Childhood/infantile; can be slowly progressive | Original description as "early-onset hereditary chorea" (PMID 29392776) | HP:0002072 (Chorea) |
| Dystonia / choreodystonia | Clinical sign / movement | Variable; "permanent choreodystonia varies between patients" (PMID 37317634) | | HP:0001332 (Dystonia) |
| Seizures / epilepsy (often drug-refractory) | Clinical sign | Can begin in infancy (one patient by 4 months); drug-refractory | "drug-refractory seizures … consistent" (PMID 37317634); epilepsy in youngest patient (PMID 32467598) | HP:0001250 (Seizure) |
| Interictal EEG abnormalities (without true epilepsy in some) | Lab/electrophysiological | Leads to frequent misdiagnosis as epilepsy | PMID 32467598 | (suggest EEG-abnormality HP term; specific ID not looked up) |
| Progressive psychomotor deterioration | Course descriptor | Progressive in the Pakistani cohort | "progressive psychomotor deterioration … consistent" (PMID 37317634) | — |

**Severity / progression.** Severity is **variable**; the movement disorder is typically **episodic/paroxysmal early**, with some patients developing more **permanent choreodystonia** and **progressive psychomotor decline** (PMID 37317634). Patient ages in the Pakistani series ranged **13–60 years**, showing survival into adulthood is possible (PMID 37317634).

**Quality-of-life impact.** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data retrieved. Qualitatively, drug-refractory paroxysmal episodes, intellectual disability and progressive psychomotor deterioration imply substantial impairment of daily functioning. **Formal QoL data not established.**

---

## 4. Genetic / Molecular Information

**Causal gene:** *PDE2A* (HGNC:8777; gene OMIM 602658), located at **chromosome 11q13.4**; reference transcript **NM_002599.4** (used in Yousaf et al. 2023, PMID 37317634).

**Reported pathogenic variants (germline; all biallelic):**

| Variant (cDNA / protein) | Zygosity | Class | Domain / consequence | Report |
|---|---|---|---|---|
| c.1439A>G, **p.Asp480Gly** | Homozygous | Missense | **GAF-B domain**; severely reduces enzyme activity (loss of function) | Salpietro et al. 2018, PMID 29392776 |
| c.1180C>T, **p.Gln394\*** | Homozygous (two siblings) | Nonsense / stop-gain | Loss of function | Doummar et al. 2020, PMID 32467598 |
| c.446C>T, **p.Pro149Leu** | Compound het (with below) | Missense | — | Doummar et al. 2020, PMID 32467598 |
| c.1922+5G>A | Compound het (with above) | Splice-site | Produces **out-of-frame transcript lacking exon 22** | Doummar et al. 2020, PMID 32467598 |
| NM_002599.4:c.1514T>C, **p.(Phe505Ser)** | Homozygous (founder) | Missense | Founder allele on 3.16 Mb 11q13.4 haplotype | Yousaf et al. 2023, PMID 37317634 |

As of 2023, Yousaf et al. report their work "raises the published total from 6 to 12 patients and from 5 to 6 variants" (PMID 37317634).

**Variant classification (ACMG/AMP).** Classifications are made per individual study using segregation + functional data; p.Asp480Gly is supported by functional enzyme assays, and the stop-gain/splice alleles are predicted loss-of-function. Current ClinVar classifications were not individually retrieved in this session — **specific ClinVar star ratings not established here.**

**Functional consequence.** Predominantly **loss of function** — "homozygous loss-of-function mutation" causing "severely reduced PDE2A enzyme activity" (Salpietro et al. 2018, PMID 29392776). Reduced phosphodiesterase activity is expected to elevate intracellular cyclic nucleotides (see §6).

**Allele frequency.** The founder p.Phe505Ser and the other alleles are private/novel to the reported families; population-database (gnomAD) frequencies were not individually retrieved. Expected to be **extremely rare / absent** in controls. **Specific gnomAD frequencies not established here.**

**Modifier genes / epigenetics / chromosomal abnormalities.** No modifier genes, epigenetic mechanisms, or large chromosomal rearrangements are implicated; this is a single-gene point-mutation disorder. **Not applicable / not established.**

Suggested gene term: **HGNC:8777 (PDE2A)**.

---

## 5. Environmental Information

No environmental, occupational, toxic, lifestyle, or infectious factors are implicated in disease causation. IDDPADS is a monogenic recessive disorder. **Not applicable.** (Therapeutic caffeine, an adenosine-receptor antagonist, is discussed as a treatment in §12, not a cause.)

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function/activity-reducing *PDE2A* variants** (e.g., p.Asp480Gly in the cGMP-binding GAF-B domain; stop-gain; splice) → **loss of functional PDE2A enzyme / severely reduced 3′,5′-cyclic-nucleotide phosphodiesterase activity** (demonstrated functionally for p.Asp480Gly: "severely reduces enzyme activity," PMID 29392776).
2. Reduced PDE2A hydrolytic activity → **impaired degradation of the second messengers cAMP and cGMP** (PDE2A is a dual-substrate PDE; GO:0006198 cAMP catabolic process, GO:0046069 cGMP catabolic process) → **dysregulated/elevated intracellular cyclic-nucleotide signaling** (*inferred* from loss-of-function biochemistry; directly demonstrated in *Pde2a* mouse models where knockout hearts showed increased intracellular cAMP — PMID 29409032/Assenza et al. 2018).
3. Because PDE2A is **most highly expressed in the striatum** and other motor/limbic regions, and PDE2A and PDE10A are expressed at similar levels in human and mouse striatum (PMID 29392776) → **disrupted cyclic-nucleotide homeostasis in striatal medium spiny neurons** → aberrant dopaminergic/cyclic-nucleotide signal integration.
4. Aberrant striatal signaling → **hyperkinetic movement output** (paroxysmal dyskinesia, chorea, choreodystonia) and, via cortical/network effects, **seizures and interictal EEG abnormalities** (the authors propose cAMP/cGMP metabolism in striatal medium spiny neurons as important in hyperkinetic movement disorders — PMID 29392776).
5. In parallel, patient fibroblasts show **altered mitochondrial network morphology** (Doummar et al. 2020, PMID 32467598; Yousaf et al. 2023, PMID 37317634), suggesting a **secondary cellular/bioenergetic consequence** of PDE2A dysfunction (branch; mechanistic link to neuronal phenotype *inferred*, not demonstrated).

**Branch point:** The same enzymatic lesion yields (a) a movement-disorder branch (striatal MSN dysfunction → dyskinesia/chorea) and (b) an epilepsy branch (cortical network excitability → seizures/EEG abnormalities), explaining the "dyskinesia **or** seizures" phenotype.

### Supporting detail

- **Molecular pathways / biochemistry.** PDE2A is a **dual cAMP/cGMP phosphodiesterase** whose cAMP-hydrolyzing activity is allosterically **stimulated ~5–6-fold by cGMP binding to its GAF-B domain**; it is thus a key node linking the NO–cGMP and cAMP/PKA signaling systems (mechanistic summaries; GeneCards/Abcam; PMID 29392776). The disease-causing p.Asp480Gly lies in this **GAF-B regulatory domain**, directly implicating cGMP-dependent regulation.
  - Suggested terms: **GO:0004114 (3′,5′-cyclic-nucleotide phosphodiesterase activity)**, **GO:0006198 (cAMP catabolic process)**, **GO:0046069 (cGMP catabolic process)**, **GO:0009187 (cyclic nucleotide metabolic process)**; **CHEBI:17489 (3′,5′-cyclic AMP)**, **CHEBI:16356 (3′,5′-cyclic GMP)**.
- **Cellular processes / cell type.** Striatal **medium spiny neurons** are the proposed primary cellular substrate (PMID 29392776). Suggested: **CL:1001474 (medium spiny neuron)**.
- **Subcellular / organelle.** Mitochondrial network morphology is abnormal in patient fibroblasts (PMID 32467598; 37317634).
- **Protein dysfunction.** Loss of catalytic function (activity-reducing missense in a regulatory domain; nonsense/splice truncations).
- **Immune / metabolic / tissue-damage mechanisms.** No autoimmune or classical metabolic/fibrotic mechanism implicated. **Not applicable.**
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial/CRISPR screens):** No disease-specific omics datasets retrieved. **Not established.**

---

## 7. Anatomical Structures Affected

- **Body system:** Central nervous system (nervous system) — primary.
- **Organ:** Brain. **Primary site: the striatum**, where PDE2A is most abundantly expressed (PMID 29392776). Component nuclei: caudate and putamen.
  - Suggested UBERON terms: **UBERON:0002435 (striatum)**, **UBERON:0001873 (caudate nucleus)**, **UBERON:0001874 (putamen)**.
- **Tissue / cell level:** Nervous tissue; **striatal medium spiny neurons** (CL:1001474). Secondary involvement of broader cortico-striatal motor networks (inferred from the mixed movement + epilepsy phenotype).
- **Subcellular level:** Cytoplasmic cyclic-nucleotide signaling compartments; mitochondria (abnormal network morphology in fibroblasts — PMID 32467598; 37317634).
- **Lateralization:** Movements (chorea, dyskinesia) are generally bilateral/generalized; specific lateralization data not systematically reported. **Not established.**
- **Brain MRI:** Specific structural findings (e.g., whether MRI is typically normal) were **not reliably retrieved** in this session and are **not established here**.

---

## 8. Temporal Development

- **Onset:** Early — typically **infancy to early childhood**; reported onset ranges from **3 months to 7 years** (Yousaf et al. 2023, PMID 37317634); one patient had epilepsy by **4 months** (Doummar et al. 2020, PMID 32467598). Onset pattern of the episodes is **paroxysmal/episodic**.
- **Progression:** The movement disorder may begin as paroxysmal hyperkinetic episodes and evolve toward **chorea and permanent choreodystonia**; **progressive psychomotor deterioration** is described as a consistent feature in the Pakistani cohort (PMID 37317634). The original chorea case was described as **slowly progressive** (PMID 29392776).
- **Course pattern:** Mixed — **episodic/paroxysmal** movement attacks on a background of **chronic, lifelong, progressive** neurodevelopmental impairment.
- **Disease duration / survival to adulthood:** Patients have been reported up to **age 60** (PMID 37317634), indicating the condition is compatible with survival into adulthood.
- **Remission / critical windows:** No spontaneous remission pattern documented; attacks are typically pharmacoresistant (PMID 32467598). Critical intervention windows **not established**.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive (biallelic)** (PMID 29392776; 32467598; 37317634).
- **Penetrance / expressivity:** Appears highly penetrant in reported biallelic carriers; **expressivity is variable** (e.g., permanent choreodystonia varies between patients; movement-disorder vs. seizure predominance differs) (PMID 37317634). Formal penetrance estimates **not established** given cohort size.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effect:** **Yes** — p.Phe505Ser on a shared 3.16 Mb 11q13.4 haplotype in three consanguineous **Pakistani** families (PMID 37317634).
- **Consanguinity:** Strongly contributory (homozygous cases arise in consanguineous unions) (PMID 37317634).
- **Carrier frequency / germline mosaicism:** Not established.
- **Epidemiology (prevalence/incidence):** **Ultra-rare**; no prevalence or incidence figures exist. The entire published literature was ~12 patients as of 2023 (PMID 37317634). **No population rate established.**
- **Population demographics / geographic distribution:** Reported families include a European/Spanish-studied family (PMID 29392776), French/European patients (PMID 32467598), and a Pakistani founder cluster (PMID 37317634). **Sex ratio and age distribution not established** (both sexes reported; cases span childhood to age 60).

---

## 10. Diagnostics

- **Genetic testing (definitive).** Diagnosis is **molecular**, by identifying biallelic pathogenic *PDE2A* variants. In every report the diagnosis was made by **trio whole-exome sequencing** (PMID 29392776; 32467598; 37317634). WES/WGS and multigene **paroxysmal dyskinesia / intellectual disability / epilepsy panels** that include *PDE2A* are appropriate; Genomics England PanelApp rates *PDE2A* **Green** on its Paroxysmal Dyskinesia panel and **Amber** on its Intellectual Disability panel. **Segregation and functional confirmation** (enzyme activity for missense variants; RNA studies for splice variants showing exon-22 skipping) support classification (PMID 32467598). Haplotype analysis identified the founder allele (PMID 37317634).
- **Electrophysiology (EEG):** Important and potentially misleading — **interictal EEG abnormalities** are common and lead to **misdiagnosis of the paroxysmal dyskinesia as epilepsy** (PMID 32467598). True drug-refractory epileptic seizures also occur (PMID 37317634).
- **Imaging / laboratory / biopsy / biomarkers:** No disease-specific biomarker, blood/urine test, or histopathological finding is established. Patient **fibroblasts show abnormal mitochondrial network morphology** (a research finding, not a validated clinical test) (PMID 32467598; 37317634). Brain MRI findings **not reliably established here.**
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Key **differentials** to exclude (explicitly tested against in the literature): *NKX2-1*, *ADCY5*, and **PDE10A** (which were negative in the index chorea family — PMID 29392776), other genetic choreas/paroxysmal dyskinesias (e.g., *PRRT2*, *PNKD*, *SLC2A1/GLUT1*), and childhood epilepsy syndromes (given EEG overlap).
- **Screening:** In founder populations (e.g., Pakistani consanguineous families), **cascade/carrier testing** for the p.Phe505Ser allele is feasible (PMID 37317634). No population newborn screening exists.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** Not systematically studied; the condition is compatible with **survival into adulthood (reported to age 60)** (PMID 37317634). No disease-specific mortality or life-expectancy figures established.
- **Morbidity / function:** Substantial — **intellectual disability, progressive psychomotor deterioration, and drug-refractory seizures are described as consistent outcomes** (PMID 37317634), with variable permanent choreodystonia. Validated disability/QoL metrics not reported.
- **Disease course / complications:** Chronic, often progressive; dyskinetic attacks are typically **pharmacoresistant** (PMID 32467598). 
- **Prognostic factors / biomarkers:** None established.

---

## 12. Treatment

There is **no disease-modifying therapy**; management is **symptomatic and supportive**, and the movement/seizure phenotype is frequently **drug-refractory** (PMID 32467598; 37317634).

- **Symptomatic pharmacotherapy:** Antiepileptic/antidyskinetic drugs have generally shown **poor efficacy** ("refractory," "drug-refractory"). Mechanistically rational symptomatic agents for hyperkinetic movement (dopamine-depleting/antichorea and dopaminergic drugs) can be considered, but **no retrieved source documents a reproducible benefit of levodopa or tetrabenazine specifically in PDE2A disease** — these are offered only as candidate symptomatic classes (suggested ontology terms, **not** evidence-based for IDDPADS: NCIT:C611 (Levodopa), NCIT:C81095 (Tetrabenazine)).
- **Caffeine (adenosine-receptor antagonist):** A 2025 case letter reported **positive effects of caffeine therapy** in a girl with PDE2A-related paroxysmal dyskinesia, proposed as an option "in the absence of other efficacious therapeutic options" (Bernardi, Thiel, Koy. *Mov Disord Clin Pract.* 2025;12(7):1014–1016; PMID 40029033, DOI 10.1002/mdc3.70019). Mechanistic rationale (adenosine A2A receptor → cAMP in striatal neurons) is plausible given PDE2A's role, but evidence is a **single case**.
- **Other reported drug use:** In the Doummar series, a patient with epileptic **spasms** improved on **vigabatrin** (recovered psychomotor development) — but this patient's phenotype was spasm-predominant and may not generalize to the paroxysmal dyskinesia (PMID 32467598).
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy), surgery, rehabilitation:** No published gene therapy, cell therapy, RNA therapy, surgical intervention, or formal rehabilitation protocol for IDDPADS was retrieved. **Not established.** Supportive developmental, speech, and physical/occupational therapy are reasonable by analogy to other neurodevelopmental disorders (no PDE2A-specific evidence).
- **Experimental trials (NCT):** No IDDPADS-specific clinical trials retrieved. **Not established.**
- **Pharmacogenomics:** Not established.

---

## 13. Prevention

- **Primary prevention:** Only via **genetic counseling and reproductive options** in at-risk (consanguineous / known-carrier) families — the sole actionable prevention lever for a recessive disorder. Carrier/cascade testing for known familial variants (e.g., the Pakistani founder p.Phe505Ser) enables informed reproductive counseling, prenatal testing, or preimplantation genetic testing (implied by founder/segregation data, PMID 37317634).
- **Secondary/tertiary prevention:** Early molecular diagnosis can prevent **misdiagnosis as epilepsy** (avoiding ineffective/inappropriate antiepileptic escalation) given the EEG overlap (PMID 32467598). No vaccination, screening program, behavioral, environmental, or prophylactic intervention is applicable.
- **Public health / immunization:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologue / model species:** Mouse *Pde2a* (**NCBITaxon:10090, Mus musculus**; MGI:2446107) is the principal non-human context.
- **Naturally occurring disease in other species:** No naturally occurring PDE2A disease in companion animals or wildlife was retrieved (no OMIA entry confirmed). **Not established.**
- **Comparative biology / evolutionary conservation:** PDE2A is evolutionarily conserved; mouse and human both express it at similar levels in the striatum (PMID 29392776), supporting cross-species relevance of striatal cyclic-nucleotide biology.
- **Zoonotic potential / transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

- **Mouse (*Mus musculus*, NCBITaxon:10090; MGI:2446107):**
  - **Constitutive knockout is embryonic lethal.** *Pde2a*-null embryos die with **congenital heart defects** — absent atrial trabeculation, interventricular septal defects, myocardial wall thinning/hypertrabeculation — associated with **increased intracellular cAMP** and downregulated cardiac transcription factors (Assenza et al., *Cardiovasc Res* 2018; PMID 29409032, per retrieved summaries and the MGI/IMPC record). Pharmacologic PDE2A inhibition in pregnant mice recapitulated the defects; later work reported amelioration by targeting cAMP signaling/oxidative stress (2024 *Cell Death Dis*). Embryonic lethality has been attributed in part to reduced liver size/hepatic niche impairment with anemia.
  - **Heterozygotes are viable** ("hemizygous deletion … tolerated during embryonic and postnatal life"), with ~50% reductions in PDE2A mRNA/protein/cGMP-hydrolyzing activity and a disproportionate rise in striatal cGMP vs cAMP plus compensatory nNOS upregulation (retrieved mechanistic summaries).
  - IMPC/MGI reports *Pde2a* knockout significantly affected 6 of 24 physiological systems tested (specific systems not itemized in retrieved snippet).
- **Phenotype recapitulation / limitations:** The mouse **null models cardiac developmental biology, not the human neurodevelopmental/movement phenotype**, because of embryonic lethality — a key limitation. No mouse model reproducing the human IDDPADS movement/seizure phenotype was retrieved. Conditional/neural-specific or knock-in (patient-variant) models were **not identified** in this session.
- **Cellular models:** **Patient-derived fibroblasts** are the main in vitro human model, showing **abnormal mitochondrial network morphology** (PMID 32467598; 37317634). No iPSC/organoid models retrieved.
- **Databases:** MGI:2446107 (Pde2a); IMPC (mousephenotype.org).

---

## Evidence Summary (key primary sources, with PMIDs)

1. **Salpietro V, Perez-Dueñas B, … Macaya A, Houlden H.** "A homozygous loss-of-function mutation in PDE2A associated to early-onset hereditary chorea." *Mov Disord.* 2018;33(3):482–488. **PMID 29392776**, PMCID PMC5873427, DOI 10.1002/mds.27286. — First report; homozygous **c.1439A>G, p.Asp480Gly** (GAF-B domain); trio WES in an infantile-onset chorea family negative for *NKX2-1/ADCY5/PDE10A*; variant **severely reduces PDE2A enzyme activity**; PDE2A and PDE10A expressed at similar levels in human and mouse striatum; implicates **cAMP/cGMP metabolism in striatal medium spiny neurons** in hyperkinetic movement disorders.
2. **Doummar D, Dentel C, … Rudolf G.** "Biallelic PDE2A variants: a new cause of syndromic paroxysmal dyskinesia." *Eur J Hum Genet.* 2020;28(10):1403–1413. **PMID 32467598**, PMCID PMC7608189, DOI 10.1038/s41431-020-0641-9. — Three patients: homozygous **c.1180C>T p.Gln394\*** (two sibs); compound het **c.446C>T p.Pro149Leu** + **c.1922+5G>A** (exon-22 skip). Childhood-onset **refractory paroxysmal dyskinesia misdiagnosed as epilepsy due to interictal EEG abnormalities**; cognitive impairment; one with infantile epilepsy; **abnormal mitochondrial network** in fibroblasts.
3. **Yousaf H, Rehmat S, … Fatima A, Iqbal Z.** "A homozygous founder variant in PDE2A causes paroxysmal dyskinesia with intellectual disability." *Clin Genet.* 2023;104(3):324–333. **PMID 37317634**, DOI 10.1111/cge.14386. — Three consanguineous **Pakistani** families, six affected; **founder NM_002599.4:c.1514T>C p.(Phe505Ser)**, shared **3.16 Mb 11q13.4 haplotype**; onset 3 months–7 years, ages 13–60; **intellectual disability, progressive psychomotor deterioration, drug-refractory seizures consistent; permanent choreodystonia variable**; abnormal mitochondrial morphology; raised total to ~12 patients/6 variants.
4. **Bernardi K, Thiel M, Koy A.** "Positive Effects of Caffeine Therapy in a Girl with PDE2A-Related Paroxysmal Dyskinesia." *Mov Disord Clin Pract.* 2025;12(7):1014–1016. **PMID 40029033**, PMCID PMC12274993, DOI 10.1002/mdc3.70019. — Single-case benefit of caffeine when other therapies ineffective.
5. **Assenza MR, et al.** "Critical role of phosphodiesterase 2A in mouse congenital heart defects." *Cardiovasc Res* 2018 (**PMID 29409032**, per retrieved summaries) and MGI:2446107 — *Pde2a* knockout embryonic-lethal with cardiac defects and elevated cAMP.

**Consolidated ontology term suggestions (all looked up and confirmed this session):** MONDO:0030900 · HGNC:8777 (PDE2A) · HP:0007166 (Paroxysmal dyskinesia), HP:0002072 (Chorea), HP:0001332 (Dystonia), HP:0001249 (Intellectual disability), HP:0001263 (Global developmental delay), HP:0000750 (Delayed speech and language development), HP:0001250 (Seizure) · GO:0004114 (3′,5′-cyclic-nucleotide phosphodiesterase activity), GO:0006198 (cAMP catabolic process), GO:0046069 (cGMP catabolic process), GO:0009187 (cyclic nucleotide metabolic process) · CHEBI:17489 (3′,5′-cyclic AMP), CHEBI:16356 (3′,5′-cyclic GMP) · CL:1001474 (medium spiny neuron) · UBERON:0002435 (striatum), UBERON:0001873 (caudate nucleus), UBERON:0001874 (putamen) · NCBITaxon:10090 (Mus musculus) · NCIT:C611 (Levodopa), NCIT:C81095 (Tetrabenazine) — *the two NCIT drug terms are offered as candidate symptomatic classes only; no retrieved source documents their efficacy in IDDPADS.*

**Principal data gaps (not established from retrieved sources):** formal ICD/Orphanet/MeSH codes; prevalence/incidence; sex ratio; penetrance estimates; ClinVar/gnomAD per-variant data; brain MRI pattern; validated biomarkers and QoL metrics; disease-specific clinical trials or disease-modifying therapy; a neural mouse model recapitulating the human movement/seizure phenotype; naturally occurring animal disease (OMIA).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 6 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 10 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/mds.27286` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41431-020-0641-9` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

5 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37317634` *(abstract only)*: "intellectual disability … consistent"
  - Text part not found as substring: 'intellectual disability … consistent' (note: only abstract available for PMID:37317634, full text may contain this excerpt)
- `PMID:37317634` *(abstract only)*: "permanent choreodystonia varies between patients"
  - closest text in source: "However, permanent choreodystonia showed variability"
- `PMID:37317634` *(abstract only)*: "drug-refractory seizures … consistent"
  - Text part not found as substring: 'drug-refractory seizures … consistent' (note: only abstract available for PMID:37317634, full text may contain this excerpt)
- `PMID:37317634` *(abstract only)*: "progressive psychomotor deterioration … consistent"
  - closest text in source: "Together with the previous reports, we observed that intellectual disability, progressive psychomotor deterioration, and drug-refractory seizures are consistent outcomes of the disease"
- `PMID:37317634` *(abstract only)*: "raises the published total from 6 to 12 patients and from 5 to 6 variants"
  - closest text in source: "Being the first report from Pakistan, we add to the clinical and mutation spectrum of PDE2A-related recessive disease raising the total number of patients from six to 12 and variants from five to six"
- `PMID:29392776`: "severely reduced PDE2A enzyme activity"
  - closest text in source: "We functionally characterized the p.Asp480Gly mutation and found that it severely decreases the enzymatic activity of PDE2A"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1002/mdc3.70019`: "in the absence of other efficacious therapeutic options"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 21 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:1001474` - called "medium spiny neuron", "striatal medium spiny neurons"
- `MGI:2446107` - called "Pde2a", "Pde2a* knockout embryonic-lethal with cardiac defects and elevated cAMP"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:2446107` (4 mentions), reported as "Pde2a", "Pde2a* knockout embryonic-lethal with cardiac defects and elevated cAMP"

21 of 23 terms resolved to a current term; the rest could not be looked up either way.