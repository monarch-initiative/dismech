---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T11:41:54.785648'
end_time: '2026-12-25T11:47:54.743230'
duration_seconds: 359.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: COACH Syndrome 1
  mondo_id: MONDO:0800103
  category: Genetic
  causal_genes: TMEM67
  omim_id: OMIM:216360
  synonyms: cerebellar vermis hypo/aplasia, oligophrenia, congenital ataxia, ocular
    coloboma, and hepatic fibrosis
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
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 1.127332895
  session_id: e49656f0-4a1c-42ca-b923-71fe5f90e686
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 110
  retrieval_calls: 107
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 43
  verified: 43
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 43
  on_topic: 27
  off_topic: 1
  off_topic_references:
  - PMID:17185389
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 71
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 71
  labels_matching: 70
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:1454
  - OMIM:216360
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** COACH Syndrome 1
- **MONDO ID:** MONDO:0800103 (if available)
- **Causal gene(s):** TMEM67
- **OMIM:** OMIM:216360
- **Synonyms:** cerebellar vermis hypo/aplasia, oligophrenia, congenital ataxia, ocular coloboma, and hepatic fibrosis
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **COACH Syndrome 1** covering all of the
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

I'm collecting abstracts for the key COACH1/TMEM67 papers from PubMed, then I'll check the ontology terms and write the report.

**Scope:** This report covers COACH syndrome 1 (COACH1; MONDO:0800103 (COACH syndrome 1); OMIM #216360), caused by **biallelic variants in *TMEM67*** (HGNC:28396, also called meckelin or MKS3). It is not about COACH2 (*CC2D2A*) or COACH3 (*RPGRIP1L*), which are separate OMIM entries ([OMIM #216360 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/216360)). The parent term is MONDO:0100349 (COACH syndrome), and the wider disease group is MONDO:0018772 (Joubert syndrome).

**How the evidence was gathered:** Literature came from PubMed E-utilities, ontology IDs from EBI OLS4, plus web searches. Quotes marked "verbatim" were copied from PubMed abstract text. The fetch tool limited direct quotes to 125 characters or fewer, so some abstracts are paraphrased and labelled that way. Some identifiers were not retrieved directly from source records: the Orphanet code, and PMIDs for Iannicelli 2010, Otto 2009 and Cook 2009. These are marked **[unverified]** or given by DOI or journal citation instead.

---

## 1. Disease Information

**Overview.** COACH syndrome is an autosomal recessive member of the Joubert syndrome and related disorders (JSRD) group. Its name lists the main features: **C**erebellar vermis hypo/aplasia, **O**ligophrenia (intellectual disability), congenital **A**taxia, ocular **C**oloboma and **H**epatic fibrosis. The defining feature is Joubert syndrome (molar tooth sign) plus congenital hepatic fibrosis (CHF). Some authors treat it as a subtype of Joubert syndrome with CHF ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/216360); [KEGG H01001](https://www.kegg.jp/entry/H01001)).

- Brancati et al. 2009 (PMID 19058225), paraphrased from the abstract: COACH is "a distinct JSRD subgroup with core features of JS plus CHF, which major gene is MKS3."
- Doherty et al. 2010 (PMID 19574260), verbatim: *"Mutations in MKS3 are responsible for the majority of COACH syndrome, with minor contributions from CC2D2A and RPGRIP1L"*

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0800103 (COACH syndrome 1); parent MONDO:0100349 (COACH syndrome) | Verified (OLS) |
| OMIM | #216360 COACH1 | Verified ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/216360)) |
| GTR / MedGen | C5435651 | Verified ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C5435651)) |
| KEGG Disease | H01001 | Verified ([KEGG](https://www.kegg.jp/entry/H01001)) |
| Orphanet | ORPHA:1454 | **[unverified]**: cross-reference listed by [Pharos](https://pharos.nih.gov/diseases/COACH%20syndrome%201); the Orphanet page could not be fetched |
| MeSH | C536430 (Supplementary Concept) | **[unverified]**: from the Pharos cross-reference list |
| SNOMED CT | 721847002 | **[unverified]**: from Pharos |
| GARD | 1410 | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/1410.json) |
| ICD-10/ICD-11 | No specific code was retrieved. Joubert-spectrum disorders are usually coded under congenital cerebellar malformations; not verified in this session | — |

**Synonyms:** COACH1; Joubert syndrome with congenital hepatic fibrosis; JSRD with liver involvement; cerebellar vermis hypo/aplasia, oligophrenia, congenital ataxia, ocular coloboma and hepatic fibrosis; Gentile syndrome (not verified in this session).

**Type of evidence:** All information here is aggregated disease-level data (OMIM, KEGG, GTR) together with case series and cohorts. No EHR-level data were used.

## 2. Etiology

- **Cause:** Germline biallelic loss-of-function or hypomorphic variants in *TMEM67*. These disrupt the ciliary transition zone and primary cilia (sections 4 and 6). Brancati 2009 found *MKS3* mutations in 8 of 14 COACH families (57%) (PMID 19058225). Doherty 2010, verbatim: *"19/23 families (83%) with COACH syndrome carried MKS3 mutations, compared to 2/209 (1%) with JSRD but no liver disease."* (PMID 19574260).
- **Genetic risk factors:**
  - Biallelic *TMEM67* variants.
  - Consanguinity raises the chance of homozygosity. *MKS3* mapping was first done in consanguineous Meckel–Gruber families (PMID 16415887).
  - Across Joubert syndrome generally, *TMEM67* loss of function is associated with liver fibrosis and coloboma: "loss of TMEM67 function is associated with liver fibrosis and coloboma, but we observe no clear-cut distinction between JS subtypes" (Bachmann-Gagescu 2015, J Med Genet 52:514, PMID 26092869, [abstract](https://jmg.bmj.com/content/52/8/514.abstract)).
  - In the NIH Joubert cohort, *TMEM67* variants were associated with probable portal hypertension (P = 0.001) (Strongin 2018, PMID 29112083).
- **Modifier or oligogenic factors:** Not established for COACH1. The TMEM218 study reports synergy between TMEM218 and the NPHP module and a physical interaction with TMEM67 (PMID 35137054). This is model-organism and in vitro evidence and has not been shown to modify COACH1.
- **Environmental risk factors, protective factors and gene–environment interactions:** None are known. The disease is monogenic and congenital. No protective variants or GxE interactions were found in the literature retrieved.

## 3. Phenotypes

Frequencies come from COACH and *TMEM67* cohorts where available. Brancati 2009 (PMID 19058225), paraphrased: colobomas and nephronophthisis occurred only in a subset of mutated cases.

| Phenotype | HPO | Type | Onset / course | Frequency / notes (source) |
|---|---|---|---|---|
| Molar tooth sign | HP:0002419 (Molar tooth sign on MRI) | imaging sign | congenital; stable | Obligatory (defining JS feature) (PMID 19574260) |
| Cerebellar vermis hypoplasia | HP:0001320 (Cerebellar vermis hypoplasia) | sign | congenital; stable | Core (OMIM) |
| Intellectual disability | HP:0001249 (Intellectual disability) | neurodevelopmental | childhood; static | Core but variable. Liver disease can be severe when neurological signs are mild (Foell 2002, PMID 12210305) |
| Global developmental delay | HP:0001263 (Global developmental delay) | sign | infancy | Common (JS core) |
| Hypotonia | HP:0001252 (Hypotonia) | sign | neonatal/infancy | Common (JS core) |
| Ataxia | HP:0001251 (Ataxia) | sign | early childhood | Core (OMIM) |
| Abnormal breathing pattern | HP:0002793 (Abnormal pattern of respiration) | sign | neonatal | Variable (JS feature). No COACH-specific frequency retrieved |
| Oculomotor apraxia | HP:0000657 (Oculomotor apraxia) | sign | infancy | Common in JS. No COACH-specific frequency retrieved |
| Nystagmus | HP:0000639 (Nystagmus) | sign | infancy | Variable |
| Chorioretinal coloboma | HP:0000567 (Chorioretinal coloboma) | physical | congenital | Subset of cases (PMID 19058225). Coloboma is associated with higher liver-disease risk and lower retinal-degeneration risk in JS (Vilboux 2017, Genet Med 19:875) |
| Optic disc coloboma | HP:0000588 (Optic disc coloboma) | physical | congenital | Subset |
| Congenital hepatic fibrosis | HP:0002612 (Congenital hepatic fibrosis) | physical/histology | congenital; progressive | Defining (100% by definition) |
| Hepatic fibrosis | HP:0001395 (Hepatic fibrosis) | histology | progressive; documented on repeat biopsy in an adult (PMID 22790627) | Defining |
| Portal hypertension | HP:0001409 (Portal hypertension) | sign | childhood to adulthood; progressive | Main source of illness and death. Fatal variceal bleeding has been reported (OMIM) |
| Splenomegaly | HP:0001744 (Splenomegaly) | sign | childhood | Used as a portal hypertension surrogate. 13 of 100 JS patients were classed as probable portal hypertension (PMID 29112083) |
| Esophageal varix | HP:0002040 (Esophageal varix) | sign | childhood/adulthood | Complication (OMIM; PMID 37965976) |
| Gastrointestinal hemorrhage | HP:0002239 (Gastrointestinal hemorrhage) | sign | variable | From varices (OMIM) |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | laboratory | progressive | Platelets were lower in the portal hypertension group (PMID 29112083) |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | laboratory | early | Part of the liver-involvement definition (PMID 29112083) |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | sign | childhood | Reported |
| Cholestasis | HP:0001396 (Cholestasis) | laboratory/sign | can be neonatal | Case reports of neonatal cholestasis and severe cholangiopathy (PMID 21237470; PMID 12210305) |
| Cholangitis | HP:0030151 (Cholangitis) | sign | variable | Recognised complication of CHF in general. Not quantified for COACH1 in retrieved sources |
| Nephronophthisis | HP:0000090 (Nephronophthisis) | physical/histology | childhood to adolescence; progressive | Subset. 3 of 23 families (13%) had chronic renal insufficiency or ESRD, and 2 (8%) needed renal transplant (PMID 19574260 via search summary) |
| Chronic kidney disease | HP:0012622 (Chronic kidney disease) | sign/lab | progressive | "Renal insufficiency is a component of COACH syndrome" (Kumar 1996, PMID 8669436) |
| Renal cyst | HP:0000107 (Renal cyst) | imaging | variable | Fibrocystic renal biopsy in a sib pair (PMID 8669436) |
| Retinal dystrophy | HP:0000556 (Retinal dystrophy) | sign | variable | Less frequent with *TMEM67* than with *CEP290* (PMID 26092869) |

**Quality of life:** No COACH-specific QoL instrument data (EQ-5D, SF-36) were found. The main burdens are neurodevelopmental disability, visual impairment from coloboma, and morbidity from portal hypertension and kidney failure.

## 4. Genetic/Molecular Information

- **Gene:** *TMEM67*, HGNC:28396 (TMEM67, transmembrane protein 67). Synonyms in OLS/HGNC: MKS3, meckelin, JBTS6, NPHP11. Location: 8q22.1 ([OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/216360)). Gene OMIM: *609884 ([NCBI OMIM](https://ncbi.nlm.nih.gov/omim/609884)).
- **Protein:** Smith 2006 (PMID 16415887), verbatim: *"It encodes a 995-amino acid seven-transmembrane receptor protein of unknown function that we have called meckelin."* The same paper mapped MKS3 to *"a 12.67-Mb interval (8q21.13-q22.1) that is syntenic to the Wpk locus in rat."*
- **Allelic disorders (one gene, several diseases):** MONDO:0011821 (Meckel syndrome, type 3), Joubert syndrome 6, MONDO:0013302 (nephronophthisis 11), COACH1, and RHYNS syndrome (PMID 29891882).
- **Variant spectrum:**
  - Missense, nonsense, frameshift and splice variants are all seen. Patients are usually compound heterozygous for one hypomorphic (often missense) allele plus a null allele, or homozygous for a missense allele. COACH or JS generally needs at least one hypomorphic allele, whereas biallelic null variants are linked to Meckel–Gruber syndrome.
  - Iannicelli et al. 2010 (Hum Mutat 31:E1319–E1331, DOI 10.1002/humu.21239; PMID **[unverified]**) screened 341 probands and found 33 mutations, 20 of them novel. Mutations were present in 8 of 10 (80%) JS patients with liver involvement (the COACH phenotype) and in 12 of 76 (16%) Meckel–Gruber fetuses. Missense mutations in exons 8–15 were enriched in Meckel–Gruber cases ([search summary](https://brain.ucsf.edu/sites/brain.ucsf.edu/files/Novel%20TMEM67%20Mutations%20and%20Genotype-Phenotype%20Correlates%20in%20Meckelin-related%20Ciliopathies.pdf)).
  - Lee 2017 (PMID 28860541) reported two novel compound heterozygous variants in a 20-year-old Korean man. Verbatim: *"this is the first report verifying the causality between COACH syndrome and TMEM67"*.
  - Variant interpretation in *C. elegans* (PMID 34964473), verbatim: five missense VUS were *"pathogenic (Cys170Tyr, His782Arg, Gly786Glu, His790Arg and Ser961Tyr)"* and three were benign.
- **ACMG classification, ClinVar and gnomAD allele or carrier frequencies:** Not retrieved in this session. Check ClinVar (*TMEM67*) and gnomAD directly.
- **Origin:** Germline. Somatic variants are not relevant.
- **Functional consequence:** Loss of function or hypomorphic loss of function (PMID 28860541; PMID 36334440).
- **Epigenetics and chromosomal abnormalities:** None reported for COACH1.

## 5. Environmental Information

No environmental, lifestyle or infectious cause is known. COACH1 is fully genetic. A practical point that is not specific to COACH: because hepatic fibrosis and portal hypertension are present, hepatotoxic exposures such as alcohol should reasonably be avoided. No source was retrieved for this.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic *TMEM67* variants (germline) **lead to** absent or reduced amounts of functional meckelin, a 7-transmembrane protein (PMID 16415887; PMID 28860541).
2. Loss of meckelin **results in** a faulty ciliary transition zone gate, GO:0035869 (ciliary transition zone), and abnormal cilium assembly or length, GO:0060271 (cilium assembly). In TMEM67-knockout RPE1 cells, verbatim: *"TMEM67-KO cells displayed impaired ciliogenesis, elongated cilia, perturbed ciliary localization"*. TMEM67 is also *"required for the gating function of the transition zone that controls entry of membrane-associated proteins ARL13B and INPP5E"* (PMID 36334440, in vitro). Meckelin and MKS1 interact and are needed for centriole migration and ciliogenesis (PMID 17185389, in vitro).
3. Faulty primary cilia **lead to** abnormal ciliary signalling. This branches:
   - **3a. Non-canonical Wnt/PCP:** TMEM67 *"is essential for phosphorylation of the non-canonical Wnt receptor ROR2"*, and mutant lungs *"failed to respond to stimulation of epithelial branching morphogenesis by Wnt5a"* (PMID 26035863, mouse). GO:0060071 (Wnt signaling pathway, planar cell polarity pathway).
   - **3b. Canonical Wnt/β-catenin in the cerebellum:** *"Tmem67 mutant cerebella were hypoplastic and had aberrantly high canonical Wnt/β-catenin signalling"*, dependent on HOXB5 (PMID 30931988, mouse).
   - **3c. Hedgehog:** In zebrafish morphants, *"Wnt signaling, but not Hedgehog signaling, was suppressed"* (PMID 28860541). This conflicts with the mouse findings in 3b, so the direction of the Wnt change probably depends on tissue and model. GO:0007224 (smoothened signaling pathway) was not altered in that zebrafish model.
   - **3d. mTOR:** In zebrafish *tmem67* mutants, *"mTOR inhibition ameliorated renal cysts"* (PMID 33574160). This places mTOR activation downstream of TMEM67 loss in the kidney (model evidence).
4. Branch outcomes by organ:
   - **4a. Cerebellum and brainstem:** Abnormal developmental signalling (3b) **leads to** vermis hypoplasia and the molar tooth malformation (mouse evidence; link to human inferred). This **results in** hypotonia, ataxia, abnormal eye movements and intellectual disability. Meckelin is also needed for retinoic acid–dependent neural differentiation in mouse ES cells (PMID 24613594).
   - **4b. Liver:** Ciliary dysfunction in cholangiocytes, CL:1000488 (cholangiocyte), **leads to** a ductal plate malformation, UBERON:8410003 (ductal plate) (PMID 19058225 describes CHF as "resulting from malformation of the embryonic ductal plate"). This **leads to** periportal fibrosis, probably through activated hepatic stellate cells, CL:0000632 (hepatic stellate cell) (inferred). That **results in** presinusoidal portal hypertension, splenomegaly, thrombocytopenia and variceal bleeding, usually with preserved synthetic function (PMID 29112083).
   - **4c. Kidney:** Dysfunctional tubular epithelial cilia, CL:1000494 (nephron tubule epithelial cell), **lead to** nephronophthisis or cysts, which **result in** CKD and ESRD (PMID 8669436; PMID 19574260). Cystogenesis involves mTOR in zebrafish (PMID 33574160).
   - **4d. Eye:** Faulty optic fissure closure **leads to** coloboma (mechanism inferred, not shown).

**Other mechanism categories**
- **Immune involvement:** No primary role.
- **Metabolic changes:** None specific.
- **Tissue damage:** Fibrosis of liver portal tracts; tubulointerstitial fibrosis in the kidney.
- **Molecular profiling:** No COACH1 omics or single-cell data were found. Mouse retina proteomics in an unrelated *Emc6* model showed reduced TMEM67, which is not disease-specific (PMID 37692493).
- **Suggested GO terms:** GO:0035869 (ciliary transition zone), GO:0060271 (cilium assembly), GO:0044782 (cilium organization), GO:0097730 (non-motile cilium), GO:0060170 (ciliary membrane), GO:0005814 (centriole), GO:0060071 (Wnt signaling pathway, planar cell polarity pathway). Some meckelin is in the ER, GO:0005789 (endoplasmic reticulum membrane); this was not specifically sourced in this session.

## 7. Anatomical Structures Affected

- **Primary organs:**
  - UBERON:0004720 (cerebellar vermis) and UBERON:0002298 (brainstem), forming the molar tooth.
  - UBERON:0002107 (liver) and UBERON:0003704 (intrahepatic bile duct), arising from UBERON:8410003 (ductal plate).
  - UBERON:0000970 (eye), UBERON:0000966 (retina) and UBERON:0001783 (optic disc), through coloboma.
- **Secondary organs:**
  - UBERON:0002113 (kidney) in a subset.
  - UBERON:0002106 (spleen), from portal hypertension.
  - UBERON:0002017 (portal vein).
- **Body systems:** Nervous, hepatobiliary/digestive, visual and renal.
- **Cell types:**
  - Liver: CL:1000488 (cholangiocyte), CL:0000632 (hepatic stellate cell, inferred).
  - Cerebellum: CL:0000121 (Purkinje cell) and CL:0001031 (cerebellar granule cell). These are inferred from the cerebellar hypoplasia in mice (PMID 30931988).
  - Kidney: CL:1000494 (nephron tubule epithelial cell).
  - Eye: CL:0000210 (photoreceptor cell), relevant to retinal dystrophy in a minority.
- **Subcellular level:** Primary cilium and transition zone, basal body and centriole (GO terms above).
- **Laterality:** Brain findings are midline. Colobomas may be unilateral or bilateral; no COACH-specific laterality data were retrieved.

## 8. Temporal Development

- **Onset:** The brain malformation and ductal plate malformation are congenital. Neurological signs appear in infancy. Liver disease shows a range of timing, from neonatal cholestasis (PMID 21237470) and severe fibrosis on biopsy at 16 months (PMID 12210305) to an adult with fibrosis progressing over repeated biopsies (PMID 22790627).
- **Progression:** Brain findings are static. Liver fibrosis and portal hypertension are slowly progressive. Kidney disease, when present, progresses to CKD or ESRD. Vilboux 2017 describes "age-dependent and progressive organ-specific manifestations" in JS (Genet Med 19:875).
- **Course:** Lifelong. There is no remission.
- **Critical period:** Early recognition of liver disease, before variceal bleeding occurs, is key (OMIM).

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) ([KEGG](https://www.kegg.jp/entry/H01001); OMIM).
- **Penetrance and expressivity:** Penetrance of the core features is complete in biallelic carriers. Expressivity varies: coloboma and nephronophthisis appear only in some patients (PMID 19058225), and neurological and liver severity can be discordant (PMID 12210305).
- **Anticipation and germline mosaicism:** None reported.
- **Consanguinity:** Increases risk (PMID 16415887 for MKS3-linked families).
- **Founder effects and carrier frequency:** Not retrieved. Check gnomAD.
- **Prevalence:** Not established. GARD gives an unsourced US estimate of about 1,000 cases ([GARD](https://rarediseases.info.nih.gov/assets/singles/1410.json)). *TMEM67* explains about 83% of COACH families (PMID 19574260). Within broad JS cohorts, liver fibrosis occurs in about 14% and coloboma in about 17% (PMID 26092869). In the NIH cohort, 43 of 100 JS patients had liver involvement (PMID 29112083).
- **Geography:** Pan-ethnic. Reports include Japan (PMID 19261004), Turkey (PMID 25698282), India (PMID 26075130), Korea (PMID 28860541), China (PMID 33323469; PMID 36008300) and Iran (PMID 42872013).
- **Sex ratio:** Expected 1:1. No data retrieved.

## 10. Diagnostics

- **Imaging:**
  - Brain MRI showing the molar tooth sign and vermis hypoplasia.
  - Abdominal ultrasound for liver echogenicity, spleen size and kidney echogenicity or cysts.
  - Doppler of the portal vein.
  - Spleen length relative to height was used as a portal hypertension surrogate (PMID 29112083). Note that "none had macroscopic liver cysts or bile duct dilatation."
  - Imaging findings are also described in Barzilai 1998 (PMID 9530063, no abstract).
- **Laboratory tests:** Liver enzymes (ALT, AST, GGT), bilirubin, platelet count and synthetic function (albumin, INR). Synthetic function was intact even with portal hypertension (PMID 29112083). Kidney tests: creatinine, eGFR and urine concentrating ability.
- **Biopsy:**
  - Liver: CHF with ductal plate malformation (PMID 19058225).
  - Kidney: fibrocystic changes (PMID 8669436).
- **Eye:** Fundoscopy for coloboma, plus retinal assessment.
- **Genetic testing:**
  - Doherty 2010, verbatim: *"MKS3 should be the first gene tested in patients with JSRD plus liver disease and/or coloboma"* (PMID 19574260).
  - Current practice: a multigene JS/ciliopathy panel or exome. A 27-gene panel followed by exome found the cause in 94% of JS families (Vilboux 2017).
  - Genome sequencing is useful for deep-intronic or structural variants.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated, apart from CMA to look for exon-level deletions.
  - Zebrafish rescue and *C. elegans* knock-ins can support VUS classification (PMID 28860541; PMID 34964473).
- **Differential diagnosis:**
  - Other JS subtypes: *CEP290* (retinal dystrophy), *CC2D2A*/COACH2 and *RPGRIP1L*/COACH3.
  - Meckel–Gruber syndrome: encephalocele HP:0002084 (Encephalocele), polydactyly HP:0010442 (Polydactyly), lethal.
  - NPHP11, which has liver fibrosis without the molar tooth sign.
  - ARPKD. An example is a case of suspected ARPKD that turned out to be COACH (PMID 36617405).
  - Arima and Senior–Løken syndromes (PMID 10508989).
- **Screening:** No newborn screening. Carrier and cascade testing is possible once familial variants are known.

## 11. Outcome/Prognosis

- **Survival:** No survival statistics have been published. The main causes of death are complications of portal hypertension, including fatal variceal bleeding (OMIM), and ESRD.
- **Kidney:** 13% of COACH families had CKD or ESRD, and 8% needed a kidney transplant (PMID 19574260).
- **Transplantation:**
  - Combined liver–kidney transplant in a 28-year-old woman, with excellent graft function at 5 years (PMID 16313315).
  - Chen 2024 (PMID 37965976) reviewed four children plus three previously reported cases. Liver transplant was described as effective for severe portal hypertension, with a call for close follow-up of kidney function.
  - Liver transplant for hepatic insufficiency is also reported (PMID 12390436).
  - Multifocal liver tumours have been reported (PMID 12385458).
- **Prognostic factors:** *TMEM67* genotype, coloboma and kidney disease predict portal hypertension (PMID 29112083; Vilboux 2017). Neurological severity does not predict liver severity (PMID 12210305).
- **Quality of life:** No validated QoL data were found.

## 12. Treatment

No disease-modifying therapy exists, and no COACH1 trials (NCT numbers) were found.

- **Liver:**
  - NCIT:C15271 (Liver Transplantation) for end-stage disease or refractory portal hypertension (PMID 37965976).
  - NCIT:C126288 (Transjugular Intrahepatic Portosystemic Shunt) and endoscopic variceal ligation (no NCIT term found) are general portal hypertension treatments; no COACH-specific outcome data were retrieved.
  - NCIT:C1818 (Ursodiol) is sometimes used for cholestasis. No COACH-specific evidence was retrieved.
- **Kidney:** NCIT:C15265 (Kidney Transplantation), or combined liver–kidney transplant (PMID 16313315).
- **Supportive and rehabilitative care:** NCIT:C15302 (Physical Therapy), plus occupational, speech and visual-impairment services. Respiratory monitoring in infancy.
- **Experimental (preclinical only):** mTOR inhibition reduced renal cysts in *tmem67* zebrafish (PMID 33574160). There are no human data.
- **Pharmacogenomics, gene therapy, RNA-based therapy and cell therapy:** None reported.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- **Primary prevention:** Genetic counselling. Carrier testing of relatives. Prenatal or preimplantation testing once both familial *TMEM67* variants are known (no NCIT term was retrieved for prenatal diagnosis). Recurrence risk for carrier parents is 25%.
- **Secondary prevention:** Molecular diagnosis to start organ surveillance (Vilboux 2017).
- **Tertiary prevention:** Regular liver monitoring (enzymes, platelets, spleen size, ultrasound), variceal surveillance, kidney function and eye monitoring (PMID 29112083; OMIM). Vaccination, behavioural and public-health measures are not applicable.

## 14. Other Species / Natural Disease

- **Sheep:** NCBITaxon:9940 (Ovis aries) has a natural hepatorenal fibrocystic disease. Verbatim: *"Homozygous missense p.(Ile681Asn; Ile687Ser) mutations identified in ovine TMEM67 were pathogenic"*, giving *"an ovine model of MKS, with kidney and liver abnormalities, without polydactyly"* (Stayner 2017, PMID 28487520). This is the closest naturally occurring parallel to the liver and kidney features of COACH.
- **Rat:** NCBITaxon:10116 (Rattus norvegicus) has a spontaneous *Tmem67* mutation, the Wpk rat (PMID 16415887; PMID 30705305).
- **Orthologues and conservation:** Orthologues exist in mouse, rat, zebrafish and *C. elegans* (*mks-3*). The R549 residue is conserved across vertebrates (PMID 26191240). No OMIA entry or breed (VBO) data were retrieved. There is no zoonotic relevance.

## 15. Model Organisms

| Model | Description | How well it matches human disease | Source |
|---|---|---|---|
| Wpk rat, NCBITaxon:10116 (Rattus norvegicus) | Spontaneous *Tmem67* missense | Severe PKD, hydrocephalus, death at about 3 weeks. Gene-dose–dependent hydrocephalus, including in heterozygotes. Closer to MKS than to COACH | PMID 16415887; PMID 30705305 |
| *Tmem67* spontaneous-deletion mouse, NCBITaxon:10090 (Mus musculus) | Spontaneous deletion | PKD, death by 3 weeks, hydrocephalus in some | Cook 2009, J Am Soc Nephrol 20:753 (PMID **[unverified]**) |
| *Tmem67*tm1Dgen knockout mouse | Targeted knockout | Cerebellar hypoplasia with raised Wnt/β-catenin (matches the vermis phenotype). Lung branching and ROR2 defects | PMID 26035863; PMID 30931988 |
| *Tmem67*-knockout mouse ES cells | Cellular model | Impaired neural differentiation | PMID 24613594 |
| Zebrafish, NCBITaxon:7955 (Danio rerio) | Morphants and mutants | Ciliopathy phenotypes rescued by wild-type but not mutant human RNA. Adult mutants develop progressive renal cysts that respond to mTOR inhibition. Penetrance varies between transition-zone mutants | PMID 28860541; PMID 33574160; PMID 36533556 |
| *C. elegans*, NCBITaxon:6239 (Caenorhabditis elegans) | *mks-3* knock-ins | Functional variant classification | PMID 34964473 |
| Sheep | Natural TMEM67 missense | Liver and kidney fibrocystic disease, dysmorphic cilia | PMID 28487520 |
| Human RPE1 TMEM67-KO cells | In vitro | Transition zone gating, cilium length | PMID 36334440 |

**Limitations of the models:** Most mammalian models are null or severe and resemble Meckel–Gruber syndrome, with early death from PKD. No model fully reproduces COACH, meaning the molar tooth plus CHF plus coloboma combination with long-term survival. Hypomorphic knock-in models that match human COACH alleles were not identified.

**Model resources:** MGI (OMIM:216360 disease page, [informatics.jax.org](https://informatics.jax.org/disease/OMIM:216360)), ZFIN and WormBase. These were not queried in detail.

---

### Key sources
- Brancati 2009, Hum Mutat, PMID 19058225 ([PMC2635428](https://pmc.ncbi.nlm.nih.gov/articles/PMC2635428))
- Doherty 2010, J Med Genet, PMID 19574260 ([PMC3501959](https://pmc.ncbi.nlm.nih.gov/articles/PMC3501959))
- Smith 2006, Nat Genet, PMID 16415887
- Dawe 2007, Hum Mol Genet, PMID 17185389
- Lee 2017, Sci Rep, PMID 28860541 ([PMC5579020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5579020/))
- Strongin 2018, JPGN, PMID 29112083 ([PMC5825259](https://pmc.ncbi.nlm.nih.gov/articles/PMC5825259))
- Bachmann-Gagescu 2015, J Med Genet, PMID 26092869 ([abstract](https://jmg.bmj.com/content/52/8/514.abstract))
- Vilboux 2017, Genet Med 19:875 ([PMC11528337](https://pmc.ncbi.nlm.nih.gov/articles/PMC11528337))
- Chen 2024, Pediatr Transplant, PMID 37965976
- Uemura 2005, PMID 16313315
- Kumar 1996, PMID 8669436
- Foell 2002, PMID 12210305
- Abdelhamed 2015, PMID 26035863
- Abdelhamed 2019, PMID 30931988
- Zhu 2021, PMID 33574160
- Yinsheng 2022, PMID 36334440
- Stayner 2017, PMID 28487520
- Shim 2019, PMID 30705305
- Lange 2022, PMID 34964473
- Iannicelli 2010, Hum Mutat ([PDF](https://brain.ucsf.edu/sites/brain.ucsf.edu/files/Novel%20TMEM67%20Mutations%20and%20Genotype-Phenotype%20Correlates%20in%20Meckelin-related%20Ciliopathies.pdf))
- Databases: [OMIM #216360 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/216360), [KEGG H01001](https://www.kegg.jp/entry/H01001), [GTR C5435651](https://ncbi.nlm.nih.gov/gtr/conditions/C5435651), [Pharos](https://pharos.nih.gov/diseases/COACH%20syndrome%201), [GARD](https://rarediseases.info.nih.gov/assets/singles/1410.json)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 43 |
| On topic | 27 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:17185389` (2 mentions) - The Meckel-Gruber Syndrome proteins MKS1 and meckelin interact and are required for primary cilium formation.
  - shared terms: syndrome, hepatic

Weighed against this report's own most characteristic terms: `liver`, `tmem67`, `coach`, `disease`, `kidney`, `portal`, `hypertension`, `coloboma`, `fibrosis`, `syndrome`, `coach1`, `variant`, `plus`, `found`, `verbatim`, `hepatic`, `function`, `molar`, `tooth`, `vermis`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 71 |
| Terms named correctly | 70 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000632` (2 mentions) - the report calls it "hepatic stellate cell", "hepatic stellate cell, inferred"; CL calls it **hepatic stellate cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000632` - called "hepatic stellate cell", "hepatic stellate cell, inferred"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1454` (1 mention), reported as "Orphanet"
- `OMIM:216360` (3 mentions)

71 of 74 terms resolved to a current term; the rest could not be looked up either way.