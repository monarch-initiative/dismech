---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:19:24.931439'
end_time: '2026-12-03T22:24:54.561705'
duration_seconds: 329.63
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia Type 10
  mondo_id: MONDO:0011330
  category: Mendelian
  causal_genes: ATXN10
  omim_id: OMIM:603516
  synonyms: SCA10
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
  - claude-opus-5-5
  web_search_requests: 28
  num_turns: 37
  total_cost_usd: 1.6882798950000006
  session_id: f66487cf-5804-439e-964f-3556d53cc002
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 39
  retrieval_calls: 36
  assistant_text_blocks: 3
citation_count: 21
reference_validation:
  total_references: 47
  verified: 47
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 4
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:36199580
  - DOI:10.3389/fgene.2022.936869
  relevance_assessed: 47
  on_topic: 41
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011330
    reported_labels:
    - MONDO
    ontology_label: spinocerebellar ataxia type 10
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia Type 10
- **MONDO ID:** MONDO:0011330 (if available)
- **Causal gene(s):** ATXN10
- **OMIM:** OMIM:603516
- **Synonyms:** SCA10
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia Type 10** covering all of the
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

Nearly done with research. One last lookup for the disease identifiers (Orphanet, ICD, MeSH) and the SCA10 clinical study, then I'll write the report.

# Spinocerebellar Ataxia Type 10 (SCA10; MONDO:0011330; OMIM #603516): research report

**Scope and limits.** This report covers SCA10, the dominant ataxia caused by a large expansion of an ATTCT pentanucleotide repeat in intron 9 of **ATXN10** (ataxin 10) on chromosome 22q13.31. It is not autosomal recessive SCA10, which is caused by *ANO10* (ORPHA:284289) ([MedGen 462348](https://ncbi.nlm.nih.gov/medgen/462348)).

Some sources could not be read in full:
- **GeneReviews (NBK1175) and OMIM:** automated access was blocked by a bot check or an HTTP error. Facts attributed to them come from indexed search snippets of those pages, not the full text.
- **Ontology terms:** HPO, GO, CL, UBERON and NCIT terms are given as **labels only**. I did not retrieve their numeric IDs in this session, so they need to be mapped before entry.
- **Quotes:** quoted phrases are taken from retrieved abstracts or snippets.
- **PMIDs:** where only a PMC ID or DOI was retrieved, that identifier is given instead.

---

## 1. Disease information

**Overview.** SCA10 is a slowly progressive autosomal dominant cerebellar ataxia ([GeneReviews NBK1175](https://www.ncbi.nlm.nih.gov/books/NBK1175/); PMID 20301354).
- It usually begins with poor balance and an unsteady gait. Ataxia of the arms, scanning dysarthria and dysphagia follow.
- Epilepsy is common but varies, both within and between families. The variation is greater than for the ataxia itself.
- It was "the first human genetic disorder discovered to be caused by an expanded intronic pentanucleotide repeat" (Kurosaki & Ashizawa 2022, PMID 36199580; [Front Genet](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2022.936869/full)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0011330 | given in the brief |
| OMIM | #603516 | given in the brief |
| Orphanet | ORPHA:98761 | [MedGen C1963674](https://ncbi.nlm.nih.gov/medgen/C1963674), [GENTEST](https://gentest.healthdata.be/disease/3661) |
| SNOMED CT | 715754007, "Spinocerebellar ataxia type 10 (disorder)" | [art-decor](https://art-decor.org/terminology/snomed/viewConcept/715754007) |
| ICD-10 | G11.8, "Other hereditary ataxias" | via the SNOMED map ([art-decor](https://art-decor.org/terminology/snomed/viewConcept/715754007)); GARD leaves the ICD-10 field empty ([GARD](https://rarediseases.info.nih.gov/assets/singles/10474.json)) |
| ICD-11, MeSH | not retrieved | — |

**Synonyms:** SCA10; spinocerebellar ataxia 10; ATXN10-related ataxia; pentanucleotide-repeat SCA ("SCA10 with epilepsy" is a descriptive label used in the literature).

**Evidence base:** aggregated disease-level resources (GeneReviews, OMIM, Orphanet), plus family and cohort studies. No EHR-derived data were found.

---

## 2. Etiology

**Cause.** SCA10 is caused by a heterozygous expansion of an ATTCT repeat in intron 9 of *ATXN10*.
- Matsuura et al. 2000 found the expansion "in all patients in five Mexican SCA10 families" (Nat Genet; PMID 11017075).
- Repeat counts: 9 or 10 to 32 in normal alleles, and up to about 4,500 in patients (PMID 11017075; GeneReviews).

**Genetic risk factors and modifiers**

*Expansion size and penetrance*
- 280–850 repeats: intermediate alleles that may show reduced penetrance.
- 850–4,500 repeats: typically fully penetrant (GeneReviews; [Gallagher et al. 2022 preprint](https://www.medrxiv.org/content/10.1101/2022.05.12.22274972.full.pdf)).
- Incomplete penetrance has been documented in Peruvian families (PMID 31900855).

*Repeat interruptions are the main known modifier*
- ATCCT interruptions raised the risk of epilepsy 6.3-fold, and the risk of a family history of epilepsy 13.7-fold (McFarland et al. 2014, Neurogenetics; PMID 24318420).
- Interruptions have "paradoxical effects" on expansion and on repeat instability (PMID 23443018).
- Inheritance patterns of ATCCT interruptions were described in PMID 28423040 ([PMC5397023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5397023/)). The ATCCT interruption changes by only one to three repeat units between generations.
- Matsuura et al. 2006 (Am J Hum Genet, DOI 10.1086/498654) first proposed repeat purity as a disease modifier.

*Pure versus mixed expansions*
- **Pure (ATTCT)n:** in one family, a pure expansion was linked to early-onset levodopa-responsive parkinsonism, and a sibling carrying the expansion was unaffected (Schüle et al. 2017; PMID 28890930). The authors wrote that "absence of repeat interruptions is likely a genetic modifier for the clinical presentation of L-Dopa responsive parkinsonism, whereas repeat interruption motifs contribute clinically to epilepsy."
- **Mixed (ATTCT)n-(ATTCC)n:** Gallagher et al. 2022 (HGG Advances 3:100137; [PMC9460507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9460507)) studied a Mexican kindred with amplification-free long-read sequencing. They concluded that a pure (ATTCT)n expansion appears non-pathogenic, and that interruptions such as (ATTCC)n are needed to cause SCA10.

*Candidate modifier on the founder haplotype*
- The G allele at rs41524547 is being studied as a possible modifier in NCT04495426 ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04495426)). This is a hypothesis only.

**Sex of the transmitting parent.** Anticipation has been seen with paternal transmission, but not maternal (GeneReviews).

**Environmental risk factors, protective factors, gene–environment interactions:** none have been reported. No protective variants are established.

---

## 3. Phenotypes

The table below pools the Kurosaki & Ashizawa 2022 Table 2 (PMID 36199580), which combines 11 cohorts from Brazil, Mexico, Venezuela and Argentina, with the primary papers cited in each row.

| Phenotype | Type | Frequency | Suggested HPO label |
|---|---|---|---|
| Gait ataxia, usually the first sign | Sign | 80–100% | Gait ataxia; Progressive cerebellar ataxia |
| Limb (upper-limb) ataxia | Sign | common; "variable" (PMID 11506407) | Limb ataxia; Dysmetria |
| Scanning dysarthria | Sign | 80–100% | Scanning speech; Dysarthria |
| Dysphagia | Symptom | reported (GeneReviews) | Dysphagia |
| Nystagmus and abnormal eye movements | Sign | 29–100% | Nystagmus; Abnormal eye movement |
| Epilepsy | Sign | Mexico 20–80% (Rasmussen 72%, Grewal 25% vs 80% in two families); southern Brazil 3.75–6.6%; Venezuela 33–80%; Argentina 100% (n=5) | Seizure; Generalized tonic-clonic seizure; Focal-onset seizure |
| Pyramidal signs, hyperreflexia | Sign | 0–80% | Hyperreflexia; Pyramidal signs |
| Peripheral neuropathy or tremor | Sign | 0–66% (one combined row in Table 2) | Sensorimotor neuropathy; Tremor |
| Cognitive impairment or depression | Behavioral | 2–100% (Rasmussen 53%) | Cognitive impairment; Depression; Mood disorder |
| EEG abnormalities | Laboratory | reported (PMID 11506407) | Abnormal EEG |
| Parkinsonism (levodopa-responsive) | Sign | rare; pure-repeat family (PMID 28890930) | Parkinsonism |
| Cerebellar atrophy on MRI | Imaging | typical | Cerebellar atrophy |
| Non-motor symptoms (e.g. sleep, mood) | Mixed | studied (PMID 28589261) | — |

Key study findings behind the table:
- **Rasmussen et al. 2001** (18 patients from 4 Mexican families; PMID 11506407): 13 of 18 had generalized motor seizures, and 6 of those also had partial seizures. Mood disorders, pyramidal signs, EEG abnormalities and sensorimotor polyneuropathy were also reported. The authors suggested that tissues beyond the cerebellum and cerebral cortex may be affected.
- **Grewal et al. 2002** (Arch Neurol 59:1285–90; PMID not retrieved): seizures occurred in 25% of family 1 and 80% of family 2.
- **Teive et al. 2004** (28 patients from 5 Brazilian families; PMID 15505178): all had cerebellar ataxia without epilepsy, suggesting the phenotype "differs between Brazilian and Mexican families."
- **Teive et al. 2010** (80 Brazilian patients; PMID 20818609): epilepsy in 3.75%, compared with up to 60% elsewhere.
- **Domingues et al. 2019** (91 patients from 16 Brazilian families; PMID 31377949): 68.2% had pure cerebellar ataxia and 6.6% had epilepsy.
- Patients with epilepsy are younger at onset: 24 ± 16 years versus 35 ± 9 years (PMID 36199580).
- **Atypical presentations:** a Han Chinese family without seizures or ocular signs (PMID 35441258); a female patient with suicidal behaviour and endocrinopathies (PMID 35103298).
- **Quality of life:** no EQ-5D or SF-36 data specific to SCA10 were retrieved. Disability comes from progressive gait failure, dysarthria, dysphagia and seizures.

---

## 4. Genetic and molecular information

**Gene.** *ATXN10* (ataxin 10), on 22q13.31 ([GTR gene 25814](https://ncbi.nlm.nih.gov/gtr/genes/25814)). OMIM gene number and HGNC ID were not retrieved.

**Variant class.** A non-coding intronic short tandem repeat (STR) expansion, (ATTCT)n in intron 9. Up to about 4,500 repeats is roughly 22.5 kb, the largest microsatellite expansion known in the human genome (PMID 11017075; PMID 36199580).

**Allele classes**
- Normal: 9–32 ATTCT. Alleles of 17 or more may carry TTTCT or TTTCT-ATTGT at the 3′ end (PMID 36199580).
- Reduced penetrance: about 280–850 (GeneReviews).
- Full penetrance: about 850–4,500.
- Interruption motifs: ATTGT, ATCCC, ATCCT, ATTCC, TTTCT, ATATTCT, ATTTTCT, ATTCTCT, ATTCTTCT (PMID 36199580). PacBio SMRT sequencing found new interruption motifs inside expansions ([PMC4546671](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4546671/)).

**Classification and frequency.** The expansion is pathogenic and germline. ClinVar records and gnomAD frequency data for STR alleles were not retrieved. The expansion is absent from European, African, South Asian and Oceanian populations (PMID 36199580).

**Somatic and germline instability.** The repeat is "highly unstable, especially during paternal transmission, and shows a variable degree of somatic and germline instability" (PMID 36199580). Substantial somatic mosaicism was confirmed in patient fibroblasts (PMC9460507).

**Functional consequence.** The evidence points to toxic RNA gain of function, not loss of ATXN10 (see section 6).
- *Sca10*-null mice die as embryos, and heterozygous mice are "overtly normal" (Wakamiya et al. 2006; PMID 16924013). The authors concluded that "a simple gain of function or loss of function of ATXN10 is unlikely to be the major pathogenic mechanism."
- The mutant allele is transcribed at normal levels, and its pre-mRNA is processed normally (PMID 16924013).

**Other ATXN10 disease association.** *ATXN10* was identified as a nephronophthisis–Joubert (NPHP-JBTS) gene in a proteomic and genetic screen (Sang et al. 2011; PMID 21565611). The variant was IVS8-3T>G in three siblings from a consanguineous Turkish family ([Bentley-Ford 2021, PMC8712648](https://pmc.ncbi.nlm.nih.gov/articles/PMC8712648)). This is a separate, recessive condition.

**Epigenetics.** ATTTTCT and ATATTCT interruptions may "strengthen assembly with hyperacetylated histones" (Hagerman 2009, cited in PMID 36199580). No methylation studies were found.

**Chromosomal abnormalities.** A carrier of a translocation disrupting *ATXN10* had no SCA10-like features (Keren 2010, cited in PMID 36199580).

---

## 5. Environmental information

No environmental, lifestyle or infectious contributors have been reported. Not applicable.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A germline (ATTCT)n expansion in *ATXN10* intron 9, usually on an Amerindian founder haplotype, **is transmitted** and expands or contracts further, especially through the father. It also shows somatic mosaicism (PMID 36199580; PMC9460507).
2. The expanded allele **is transcribed and spliced normally**, so ATXN10 protein output is preserved. Haploinsufficiency is therefore not the main driver (PMID 16924013).
3. The excised intron-9 RNA carrying expanded AUUCU repeats **forms** stable structures: A-form helices with UCU/UCU internal loops, per a 2.8 Å crystal structure (PMID 26039897). These **aggregate into** nuclear and cytoplasmic RNA foci (PMID 20548952).
4. The AUUCU foci **bind and sequester hnRNP K** (heterogeneous nuclear ribonucleoprotein K): "expanded AUUCU repeats within the spliced intronic sequence strongly bind to hnRNP K" (PMID 20548952). In the intronic mouse, this is accompanied by mis-splicing of hnRNP K target genes ([PMC3899997](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3899997/)).
5. Loss of hnRNP K function **leads to** PKCδ moving to mitochondria, release of cytochrome c and activation of caspase 3. "Cells expressing expanded AUUCU repeats underwent apoptosis, which accompanied massive translocation of PKCdelta to mitochondria and activation of caspase 3" (PMID 20548952). This step is shown in cells and mice.
   - siRNA knockdown of hnRNP K alone reproduces the effect.
   - Overexpressing hnRNP K rescues it (PMID 20548952).
6. Neuronal apoptosis **results in** loss of Purkinje cells. Only one human autopsy has been reported (Xia 2013), with neuronal loss limited to Purkinje cells (review: [PMC11578058](https://pmc.ncbi.nlm.nih.gov/articles/PMC11578058/)). MRI also shows extracerebellar changes in the putamen and thalamus that track with seizures. The link from mechanism to cell type is **inferred**.
7. Cerebellar degeneration **causes** ataxia and dysarthria. Cortical and hippocampal dysfunction **is inferred to cause** seizures: in mice, neuronal loss in cortex and hippocampus comes with greater seizure susceptibility (White 2012; PMID 22065565).

**Branches**
- **Interruptions:** ATCCT and ATTCC motifs **raise** epilepsy risk and may be needed for penetrance (PMIDs 24318420, 28890930; PMC9460507). The structural reason is unknown.
- **Pure-repeat allele:** linked to parkinsonism in one family; whether it is causal is not established (PMID 28890930).
- **RAN translation:** would yield ILFYS pentapeptides. Proposed but **not tested** (PMID 36199580; [PMC9099484](https://pmc.ncbi.nlm.nih.gov/articles/PMC9099484/)).
- **DNA level:** the long ATTCT tract acts as a DNA unwinding element and can trigger aberrant replication (Liu 2007, cited in PMID 36199580). This is a plausible cause of instability.

**Normal ATXN10 biology** (context, not the main pathogenesis)
- Required for cytokinesis. Aurora B phosphorylates ATXN10 at S12, which promotes binding to Plk1; Plk1 phosphorylates S77 and T82 ([Tian 2015, PMC4322367](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4322367/)).
- Localizes to the midbody.
- RNAi knockdown kills cultured cerebellar neurons (Marz 2004; PMID 15201271).
- Needed for heart development and for maintaining epithelia in kidney and pancreas in mice (PMC8712648).

**Suggested ontology terms (labels only)**
- GO biological process: apoptotic process; release of cytochrome c from mitochondria; regulation of RNA splicing; cytokinesis; neuron apoptotic process.
- GO cellular component: nucleus; cytoplasm; mitochondrion; midbody; nuclear RNA foci (described in the literature).
- CL: Purkinje cell; cerebellar granule cell (uncertain); cortical neuron; hippocampal CA3 pyramidal neuron (mouse model).

**Omics.** No GEO transcriptomic, proteomic, metabolomic or single-cell datasets specific to SCA10 were found. Structural genomics (SMRT sequencing, optical genome mapping) is covered under section 4.

---

## 7. Anatomical structures affected

**Primary**
- Cerebellum: symmetric atrophy of the hemispheres, with the vermis less affected (PMC5585403); Purkinje cell layer (PMC11578058).

**Secondary**
- Brainstem.
- Putamen and thalamus: volume loss that correlates with seizures (PMC11578058; volumetric MRI PMID 32367276; diffusion tensor imaging PMID 32745980).
- Cerebral cortex: frontal atrophy in a Japanese family ([PMC5438172](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5438172/)).
- Peripheral nerve (polyneuropathy).
- Retina: studied by optical coherence tomography (PMID 28401494).

**Systems:** central and peripheral nervous system. Lesions are bilateral and symmetric.

**Suggested UBERON labels:** cerebellum; cerebellar hemisphere; cerebellar vermis; Purkinje cell layer of cerebellar cortex; brainstem; putamen; thalamus; cerebral cortex; hippocampus; peripheral nerve.

---

## 8. Temporal development

**Onset**
- Usually 14–48 years, insidious (PMID 36199580).
- Cohort means: about 34–36 years in Brazil (PMID 36199580); 34.8 ± 10.2 years in Peru and Brazil (Gheno 2017; PMID 28560845); 26.7 years in the early Mexican families.
- Outliers: onset at 83 years (Bushara 2013; PMID 24278426).

**Course**
- Chronic and progressive throughout life.
- Progression is slower than in other SCAs (PMID 28560845): about 0.84 SARA points per year, versus 1.16 for SCA2 and 1.53 for SCA3 (PMID 36199580).
- SARA score correlates with disease duration (rho = 0.272; PMID 31377949).
- No remission occurs. No formal staging system exists.

---

## 9. Inheritance and population

**Inheritance and anticipation**
- Autosomal dominant.
- Penetrance is incomplete for intermediate or pure alleles (PMIDs 31900855, 28890930).
- Expressivity varies markedly, especially for epilepsy.
- Anticipation is inconsistent: "some families show conspicuous anticipation, others do not" (PMID 36199580).
- ATCCT-interrupted expansions contract on paternal transmission, with no correlation between size and onset (PMID 36199580).

**Founder effect**
- Almeida et al. 2009 found one intragenic haplotype shared by Latin American families, "pointing to an ancestral Amerindian origin" (PMID 19234597).
- Bushara et al. 2013 reported the same haplotype in a patient of Sioux ancestry (PMID 24278426).
- Peruvian data were described as the "missing link" (PMID 24935856).
- Haplotype 19CGGC14 was found in 11 of 13 Brazilian families and 1 of 3 Peruvian families (PMID 28560845).
- The mutation is estimated to have spread with Indigenous Americans 7,000–15,000 years ago (PMID 36199580). Chinese and Japanese haplotypes match the American one.

**Geography**
- Reported in Mexico, Brazil (concentrated in Paraná and Santa Catarina), Peru, Bolivia, Venezuela, Colombia and Argentina, and in China (PMID 27066563) and Japan (PMC5438172).
- It is the most common dominant SCA in a Peruvian series: 22 of 104 families (PMID 31900855).
- It is the second most common SCA in Mexico and southern Brazil (Teive 2025; PMID 40232546).
- Across Latin America it accounts for 3% of people with a known SCA (meta-analysis; PMID 40138010).

**Not available:** prevalence per 100,000, incidence, sex ratio, carrier frequency and consanguinity effects. No retrieved source reports these. Germline mosaicism is not reported, although somatic mosaicism is well documented.

---

## 10. Diagnostics

**Genetic testing (definitive).** Diagnosis requires finding a heterozygous ATTCT expansion in *ATXN10* (GeneReviews). Available methods:
- **Repeat-primed PCR (RP-PCR):** detects whether an expansion is present.
- **Long-range PCR** (Matsuura & Ashizawa 2002; PMID 11835387).
- **Southern blot:** for sizing.
- **Long-read sequencing:** PacBio SMRT or no-amplification sequencing, and optical genome mapping, are needed to resolve repeat composition and interruptions (PMC4546671; PMC9460507). Standard clinical tests "cannot determine the ATXN10 pentanucleotide repeat composition" (Gallagher preprint).
- **Not suitable:** standard exome sequencing, gene panels, chromosomal microarray and karyotype do not detect the expansion. Sanger sequencing fails beyond about 1 kb (PMID 36199580).
- **Caution:** a 2026 case series found that ATXN10 expansions of intermediate length, or long but highly pure, can be incidental findings; long-read sequencing pointed to other diagnoses (PMID 42569794).

**Supporting tests**
- MRI showing cerebellar atrophy, with or without putamen and thalamus involvement.
- EEG for seizures.
- Nerve conduction studies for neuropathy.
- OCT (PMID 28401494).
- No validated fluid biomarkers exist.

**When to test.** Consider testing in dominant ataxia with epilepsy, or in ataxia in people of Amerindian or East Asian ancestry, including those without epilepsy (GeneReviews; PMID 35441258).

**Differential diagnosis.** Other repeat-expansion SCAs: SCA1, SCA2, SCA3, SCA6, SCA7, SCA17 and DRPLA. Pentanucleotide disorders: SCA31, SCA37, CANVAS/RFC1 and FAME (PMC9099484; PMID 36199580).

**Screening.** Cascade or predictive testing for at-risk relatives is possible with counseling. There is no newborn screening.

---

## 11. Outcome and prognosis

- Life expectancy and survival data were not retrieved. No natural-history mortality study was found.
- Morbidity comes from progressive ataxia that leads to loss of walking, from dysarthria and dysphagia, and from seizures.
- Prognostic factors:
  - Interruptions predict epilepsy (PMID 24318420).
  - Earlier onset goes with epilepsy (PMID 31377949).
  - Disease duration predicts SARA score.
  - Repeat size correlates inversely with age of onset in some families only (Grewal 2002).
- No recovery occurs.

---

## 12. Treatment

**Current care.** There is no disease-modifying therapy: "currently no therapy for SCA10" (PMID 36199580). Management is symptomatic:
- Antiseizure medication for epilepsy. GeneReviews discusses specific drugs, but I could not retrieve that text.
- Levodopa for parkinsonism in the pure-repeat case, with a good response (PMID 28890930).
- Physical, occupational and speech or swallowing therapy.

Suggested NCIT-type labels: Anticonvulsant agent; Levodopa; Physical therapy; Speech therapy.

**Preclinical and experimental approaches**
- **2AU-2:** a dimeric small molecule that binds r(AUUCU) (Yang et al. 2016, Nat Commun 7:11647; [PMC4895354](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4895354/)). At 50 nM in patient cells it improved mitochondrial dysfunction, reduced caspase-3 activation and reduced nuclear foci (press summary).
- **Proposed only:** antisense oligonucleotides (ASOs), artificial miRNAs, CRISPR-Cas9 and DNAzymes, which suit SCA10 because the repeat is intronic and untranslated (PMID 36199580).
- **Raising hnRNP K:** rescues apoptosis in vitro (PMID 20548952).
- **Clinical studies:** only one SCA10-specific study was found, the observational NCT04495426 on the founder-haplotype mechanism. It was sponsored by Houston Methodist, started in September 2020, and its status is listed as UNKNOWN. No interventional trials were found.

Pharmacogenomics, cell therapy and surgery are not applicable or not reported.

---

## 13. Prevention

- Primary prevention: not applicable.
- Genetic counseling: offspring have a 50% risk. Counseling should cover reduced penetrance of intermediate or pure alleles, the effect of interruptions on seizure risk (McFarland 2014 advises including interruptions in counseling), and anticipation with paternal transmission.
- Predictive, prenatal and preimplantation testing are technically possible once the familial expansion is known. GeneReviews covers this; specifics were not retrieved.
- Tertiary prevention: seizure control, fall prevention and dysphagia management.

---

## 14. Other species and natural disease

- No naturally occurring SCA10 has been reported in animals; OMIA was not searched successfully.
- The ATTCT repeat arose from the poly(A) tail of an Alu element about 50 million years ago (Kurosaki 2009, cited in PMID 36199580). This mak

Continuing the report from where it stopped — the remaining sections:

## 14. Other species and model-relevant orthology (continued)

- No naturally occurring SCA10 equivalent has been reported in companion animals or wildlife in the sources retrieved.
- *ATXN10* is evolutionarily conserved; a mouse ortholog (*Atxn10*) exists and is essential — homozygous knockout is embryonic lethal (PMID 16924013).
- NCBI Taxon and VBO identifiers were not retrieved in this session.

## 15. Model organisms

**Mouse models (the main systems studied):**
- **Intronic transgenic model (White et al. 2010):** carries ~500 ATTCT repeats; develops AUUCU-containing RNA foci that colocalize with hnRNP K; shows neuronal loss in hippocampal CA3 but little cerebellar loss; breeds poorly ([PMC3899997](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3899997/)).
- **3′UTR transgenic model (White et al. 2012; PMID 22065565):** places (ATTCT)500 in the 3′UTR of a LacZ reporter driven by the rat prion promoter, so the repeat is transcribed but not translated. Mice showed "irregular gait and increased seizure susceptibility at the age of 6 months," with neuronal loss in cerebral cortex, hippocampus and pontine nuclei. This supported the toxic-RNA gain-of-function model.
- **Limitations:** Neither model reproduces cerebellar Purkinje cell degeneration, the core human pathology. Both used patient-derived repeats containing interruptions; a pure-repeat model was not built ([McFarland & Ashizawa 2012, PMID 24533179](https://pubmed.ncbi.nlm.nih.gov/24533179/)). Planned models proposed Eno2 or Pcp2 promoters to drive larger repeats in cerebellum and brainstem.
- ***Atxn10* knockout (Wakamiya et al. 2006; PMID 16924013):** used to test gene dosage, not to model SCA10 directly. Homozygotes die in utero; heterozygotes are normal.

**Cellular models:**
- SCA10 patient-derived fibroblasts, used for 2AU-2 testing (PMC4895354) and RNAScope confirmation of somatic mosaicism (PMC9460507).
- Transfected cell lines expressing expanded AUUCU repeats (PMID 20548952).
- No published SCA10 iPSC-derived neuron or organoid model was found in this session.

Model database identifiers (MGI allele IDs for the White transgenics appear in JAX/MGI, e.g. MGI:5644275 / MGI:5644279) were seen in search results but not verified against the primary record.

---

## Summary of key evidence (PMIDs / identifiers retrieved this session)

| Claim | Citation |
|---|---|
| ATTCT expansion in ATXN10 intron 9; discovery | Matsuura 2000, PMID 11017075 |
| Mexican clinical series, seizures/neuropathy | Rasmussen 2001, PMID 11506407 |
| Brazilian phenotype, epilepsy rare | Teive 2004 PMID 15505178; Teive 2010 PMID 20818609; Domingues 2019 PMID 31377949 |
| Interruptions → epilepsy risk 6.3× | McFarland 2014, PMID 24318420 |
| Pure repeat → parkinsonism | Schüle 2017, PMID 28890930 |
| Interruptions needed for pathogenicity | Gallagher 2022, PMC9460507 |
| hnRNP K sequestration / PKCδ / apoptosis | White 2010, PMID 20548952 |
| 3′UTR RNA toxicity mouse | White 2012, PMID 22065565 |
| Knockout mice; not simple LOF/GOF | Wakamiya 2006, PMID 16924013 |
| Founder haplotype / Amerindian origin | Almeida 2009 PMID 19234597; Bushara 2013 PMID 24278426 |
| 2AU-2 small molecule | Yang 2016, PMC4895354 |
| Review synthesizing mechanism & genetics | Kurosaki & Ashizawa 2022, PMID 36199580 |
| GeneReviews chapter | PMID 20301354 / NBK1175 |

**Principal gaps** (not retrievable in this session): full GeneReviews/OMIM text; prevalence/incidence per 100,000; sex ratio; carrier frequency; survival/mortality data; validated QoL measures; numeric ontology IDs (HPO/GO/CL/UBERON/NCIT); ClinVar/gnomAD STR-allele data; OMIA records. These should be filled from the primary resources directly before the knowledge-base entry is finalized.

A note on what happened: my first attempt to close the report was interrupted by a safety filter mid-sentence. The content above is the complete, rewritten ending. If you'd like, I can go deeper on any single section (for example, retrieve the GeneReviews management details or map the ontology IDs), or I can save this report as a Markdown file in the working directory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 47 |
| On topic | 41 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36199580` *(abstract only)*: "the first human genetic disorder discovered to be caused by an expanded intronic pentanucleotide repeat"
  - closest text in source: "The mutation causing SCA10 is a large expansion in an ATTCT pentanucleotide repeat in intron 9 of the ATXN10 gene"
- `DOI:10.3389/fgene.2022.936869` *(abstract only)*: "the first human genetic disorder discovered to be caused by an expanded intronic pentanucleotide repeat"
  - closest text in source: "The mutation causing SCA10 is a large expansion in an ATTCT pentanucleotide repeat in intron 9 of the ATXN10 gene"
- `PMID:36199580` *(abstract only)*: "highly unstable, especially during paternal transmission, and shows a variable degree of somatic and germline instability"
  - closest text in source: "The ATTCT repeat is highly unstable, expanding to 280-4,500 repeats in affected patients compared with the 9-32 repeats in normal individuals, one of the largest repeat expansions causing neurological disorders identified to date"
- `PMID:36199580` *(abstract only)*: "strengthen assembly with hyperacetylated histones"
  - Text part not found as substring: 'strengthen assembly with hyperacetylated histones' (note: only abstract available for PMID:36199580, full text may contain this excerpt)
- `PMID:36199580` *(abstract only)*: "some families show conspicuous anticipation, others do not"
  - Text part not found as substring: 'some families show conspicuous anticipation, others do not' (note: only abstract available for PMID:36199580, full text may contain this excerpt)
- `PMID:36199580` *(abstract only)*: "currently no therapy for SCA10"
  - closest text in source: "Here we summarize what is known about the structure and origin of SCA10 repeats, discuss the potential contribution of variant repeats to the SCA10 disease phenotype, and explore how this information can be exploited for therapeutic benefit."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011330` (2 mentions) - the report calls it "MONDO"; MONDO calls it **spinocerebellar ataxia type 10**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.