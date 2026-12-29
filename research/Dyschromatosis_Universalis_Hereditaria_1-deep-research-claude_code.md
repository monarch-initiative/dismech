---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T05:00:10.277035'
end_time: '2026-12-14T05:05:20.756926'
duration_seconds: 310.48
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dyschromatosis Universalis Hereditaria 1
  mondo_id: MONDO:0024524
  category: Mendelian
  causal_genes: SASH1
  omim_id: OMIM:127500
  synonyms: DUH1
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
  web_search_requests: 10
  num_turns: 17
  total_cost_usd: 0.994314665
  session_id: ab206f20-ce0f-48a6-823e-341a336eb636
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 90
  retrieval_calls: 88
  assistant_text_blocks: 11
citation_count: 23
reference_validation:
  total_references: 26
  verified: 19
  not_found: 1
  unverifiable: 6
  confabulation_rate: 0.05
  relevance_assessed: 19
  on_topic: 15
  unresolved_references:
  - DOI:10.1038/ejhg2014213
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 2
  labels_variant: 31
  not_configured: 8
  not_configured_terms:
  - EXT_ID:23333244
  - EXT_ID:27885802
  - EXT_ID:32849825
  - EXT_ID:40511878
  - EXT_ID:18462451
  - EXT_ID:23519333
  - OMIM:127500
  - HSA:23328
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dyschromatosis Universalis Hereditaria 1
- **MONDO ID:** MONDO:0024524 (if available)
- **Causal gene(s):** SASH1
- **OMIM:** OMIM:127500
- **Synonyms:** DUH1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dyschromatosis Universalis Hereditaria 1** covering all of the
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

Next I'm pulling the primary abstracts and checking the ontology IDs.

Two background fetches are running, one for the paper abstracts and one for the ontology IDs. Meanwhile I'm searching for treatment and differential-diagnosis literature.

I'll run the OLS4 searches in parallel, starting with the MONDO and first set of HP queries.

I could read only one of the 12 PubMed pages. The other 11 returned a browser-check interstitial (HTTP 203, "Checking your browser... Enable cookies"), not article content. That is a site block, so I did not retry.

**Readable: PMID 32174800** (the top result for the search "SASH1 TGF-beta1 melanocytes hyperpigmentation")
- **PMID:** 32174800
- **First author:** Cui H (with Guo S, He H, Guo H, Zhang Y, Wang B)
- **Year:** 2020 (Feb 10)
- **Journal:** Int J Biol Sci. 2020;16(7):1264-1273. doi: 10.7150/ijbs.38415
- **Title:** "SASH1 promotes melanin synthesis and migration via suppression of TGF-beta1 secretion in melanocytes resulting in pathologic hyperpigmentation."
- **Abstract quote (from the search-result snippet, which is truncated, so this is not the full abstract):** "Bioinformatics analysis showed that mutated SASH1 downregulated thrombospondin 1 (THBS1) expression and inactivated" (the snippet continues past this point, and I could not read the rest). I did not see any HGVS or protein-level variant notation, family, or phenotype details in what I could read.
- Source: https://pubmed.ncbi.nlm.nih.gov/?term=SASH1+TGF-beta1+melanocytes+hyperpigmentation

The same search page also listed a 2025 follow-up, PMID 41284354 (Cui H et al., Pigment Cell Melanoma Res 2025;38(6):e70064), titled "SASH1 Modulates Melanin Synthesis and Melanoma Cell Metastasis via Suppression of the TGF-beta Signaling Pathway." I only saw its title and snippet, not its abstract.

**Not retrieved (blocked, HTTP 203 interstitial):**
- https://pubmed.ncbi.nlm.nih.gov/23333244/
- https://pubmed.ncbi.nlm.nih.gov/27885802/
- https://pubmed.ncbi.nlm.nih.gov/32849825/
- https://pubmed.ncbi.nlm.nih.gov/40511878/
- https://pubmed.ncbi.nlm.nih.gov/18462451/
- https://pubmed.ncbi.nlm.nih.gov/?term=SASH1+MAP2K2+p53+ERK1%2F2+CREB
- https://pubmed.ncbi.nlm.nih.gov/?term=Mutated+SASH1+promotes+Mitf+expression+knock-in+mouse
- https://pubmed.ncbi.nlm.nih.gov/?term=Shellman+SASH1+autosomal+dominant+lentiginous
- https://pubmed.ncbi.nlm.nih.gov/?term=Courcet+autosomal-recessive+SASH1+variants+genodermatosis
- https://pubmed.ncbi.nlm.nih.gov/?term=Novel+missense+mutation+of+SASH1+Chinese+family+dyschromatosis+universalis+hereditaria+BMC

For these, I have no PMIDs, authors, or abstract text. Retrying the same URLs would fail the same way. The PMIDs in your list are unverified by me. To get them, open the pages in a browser that can pass the check, or use the NCBI E-utilities API (eutils.ncbi.nlm.nih.gov), which I have not tried.

The MONDO and HP results are in. Next I'll run the GO, CL and UBERON searches.

The GO, CL and UBERON results are in. Next are CHEBI, NCIT, NCBITaxon and the SASH1 lookups.

Most of the batch returned. The four non-OLS lookups (HGNC REST, NCBI Gene, MeSH, Orphanet) were refused by the proxy. I still need the OLS hgnc query for SASH1.

All OLS4 queries returned results. The four non-OLS lookups (HGNC REST, NCBI Gene, MeSH, Orphanet) failed with "proxy refused the connection", so those IDs are unverified.

**Failed, not retried:** `https://rest.genenames.org/fetch/symbol/SASH1`, `https://www.ncbi.nlm.nih.gov/gene/?term=SASH1+human`, `https://meshb.nlm.nih.gov/record/ui?ui=C535730`, `https://www.orpha.net/en/disease/search?name=Dyschromatosis+universalis+hereditaria`. The error is a proxy refusal, not a timeout or 502/503/504, so re-sending these would fail the same way. I have no NCBI Gene ID, MeSH label or ORPHA number to report.

**OLS4 results.** Each row is the top hit for the query. "Exact" means the label equals the query text.

| Query | Top CURIE | Top label | Exact? |
|---|---|---|---|
| mondo: dyschromatosis universalis hereditaria 1 | MONDO:0024524 | dyschromatosis universalis hereditaria 1 | Yes |
| mondo: dyschromatosis universalis hereditaria | MONDO:0000736 | dyschromatosis universalis hereditaria | Yes |
| hp: Hyperpigmented macule | HP:0011509 | Macular hyperpigmentation | No (no label "Hyperpigmented macule"; HP:0001034 "Hypermelanotic macule" has it as an exact synonym) |
| hp: Hypopigmented macule | HP:0020073 | Hypopigmented macule | Yes |
| hp: Generalized hyperpigmentation | HP:0007440 | Generalized hyperpigmentation | Yes |
| hp: Mottled pigmentation | HP:0001070 | Mottled pigmentation | Yes |
| hp: Abnormality of the nail | HP:0100643 | Abnormality of nail color | No ("Abnormality of the nail" is an exact synonym of HP:0001597, "Abnormal nail morphology") |
| hp: Hypopigmentation of the skin | HP:0001010 | Hypopigmentation of the skin | Yes |
| hp: Lentigines | HP:0012060 | Acral lentiginous melanoma | No (HP:0001003 "Multiple lentigines" is the closest term in the top 3) |
| hp: Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance | Yes |
| hp: Freckling | HP:0001480 | Freckling | Yes |
| hp: Cafe-au-lait spot | HP:0000957 | Cafe-au-lait spot | Yes |
| hp: Palmoplantar keratoderma | HP:0000982 | Palmoplantar keratoderma | Yes |
| go: melanocyte migration | GO:0097324 | melanocyte migration | Yes |
| go: regulation of cell migration | GO:0030334 | regulation of cell migration | Yes |
| go: melanin biosynthetic process | GO:0042438 | melanin biosynthetic process | Yes |
| go: pigmentation | GO:0043473 | pigmentation | Yes |
| go: melanosome transport | GO:0032402 | melanosome transport | Yes |
| go: cytoplasm | GO:0005737 | cytoplasm | Yes |
| cl: melanocyte of skin | CL:1000458 | melanocyte of skin | Yes |
| cl: keratinocyte | CL:0000312 | keratinocyte | Yes |
| uberon: skin of body | UBERON:0002097 | skin of body | Yes |
| uberon: epidermis | UBERON:0002025 | stratum basale of epidermis | No (no label "epidermis" in the top 3) |
| uberon: stratum basale of epidermis | UBERON:0002025 | stratum basale of epidermis | Yes |
| uberon: nail | UBERON:0001705 | nail | Yes |
| chebi: melanin | CHEBI:89634 | Melanin | Yes |
| chebi: hydroquinone | CHEBI:17594 | hydroquinone | Yes |
| ncit: Genetic Counseling | NCIT:C15240 | Genetic Counseling | Yes |
| ncit: Sunscreen | NCIT:C851 | Sunscreen | Yes |
| ncbitaxon: Homo sapiens | NCBITaxon:9606 | Homo sapiens | Yes |
| ncbitaxon: Mus musculus | NCBITaxon:10090 | Mus musculus | Yes |
| ncbitaxon: Danio rerio | NCBITaxon:7955 | Danio rerio | Yes |
| hgnc (OLS): SASH1 | hgnc:19182 | SASH1 | Yes |

For the GO item given as "melanocyte migration" OR "regulation of cell migration", I ran both queries; both top hits are listed above.

**HGNC.** The only HGNC ID I have is hgnc:19182, from the OLS hgnc search. Its record gives the gene name "SAM and SH3 domain containing 1" and the URL `https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/19182`. I could not confirm it against the HGNC REST API.

**URLs read:** the OLS4 search URLs of the form `https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<ont>&exact=false&rows=3` (spaces as `+`), one per query above.

Eight of the queries timed out ("No data for 30s"). A timeout is worth one retry, so I am retrying those once.

Eleven of the 17 queries returned records. Six failed with "No data for 30s" twice, so I did not retry them again. Those are queries 1, 8, 10, 11, 12 and 14. Query 8's record (32582980) still came back in query 7's results. Query 11's variant is covered by a record from query 16.

All reads were from `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<Q>&resultType=core&format=json&pageSize=3`, with Q as listed below (pageSize=10 for query 17). The source is non-preapproved, so quotes are kept short.

**1. EXT_ID:23333244: failed.** No record retrieved (timeout, retried once).

**2. EXT_ID:27885802**
- PMID 27885802; Zhou D; 2017; J Cell Mol Med 21(4):802-815
- Title: "A novel P53/POMC/Gαs/SASH1 autoregulatory feedback loop activates mutated SASH1 to cause pathologic hyperpigmentation."
- Quotes: "we found three mutations encoding amino acid substitutions in the gene"; "SASH1 is regulated by a novel p53/POMC/α-MSH/Gαs/SASH1 cascade to mediate melanogenesis."
- No HGVS notation in the abstract.

**3. EXT_ID:32849825**
- PMID 32849825; Wu N; 2020; Front Genet 11:841
- Title: "Identification of a Novel Mutation in SASH1 Gene in a Chinese Family With Dyschromatosis Universalis Hereditaria and Genotype-Phenotype Correlation Analysis."
- Quotes: "A novel heterozygous missense mutation p.Q518P in SASH1 gene was detected in this family."; "A majority of patients with SASH1 mutations presented as a distinct clinical phenotype"

**4. EXT_ID:40511878** (succeeded on retry)
- PMID 40511878; Bishnoi A; 2025; Pigment Cell Melanoma Res 38(4):e70032
- Title: "SASH1 Mutations and Hereditary Disorders of Pigmentation: Review of Literature."
- Quotes: "we found 22 different SASH1 mutations, most inherited in an autosomal dominant manner."; "an autosomal recessive syndromic form with alopecia, palmoplantar keratoderma, and increased risk of malignancies"; "SASH1 acts as both a tumor suppressor and a pro-melanogenic factor."

**5. EXT_ID:18462451**
- PMID 18462451; Stuhrmann M; 2008; Clin Genet 73(6):566-572
- Title: "Dyschromatosis universalis hereditaria: evidence for autosomal recessive inheritance and identification of a new locus on chromosome 12q21-q23."
- Quotes: "we have identified a new locus for dyschromatosis on chromosome 12q21-q23"; "A second locus for dyschromatosis was mapped on chromosome 6q24.2-q25.2"
- This is a Bedouin family with a locus, not a SASH1 variant paper.

**6. EXT_ID:23519333**
- PMID 23519333; Zhang C; 2013; J Invest Dermatol 133(9):2221-2228
- Title: "Mutations in ABCB6 cause dyschromatosis universalis hereditaria."
- Quotes: "we investigated a large five-generation Chinese family with DUH"; "Exome sequencing identified a c.1067T>C (p.Leu356Pro) mutation in exon 3 of ABCB6"; "disease-causing mutations of ABCB6 resulted in its retention in the Golgi apparatus"
- This is an ABCB6 paper, not SASH1.

**7. SASH1 MAP2K2 ERK1/2 CREB hyperpigmentation** (3 of 3 returned)
- Top hit: PMID 28382689; Zhou D; 2017; J Cell Mol Med 21(10):2465-2480
- Title: "p53 regulates ERK1/2/CREB cascade via a novel SASH1/MAP2K2 crosstalk to induce hyperpigmentation."
- Quotes: "SASH1 binds with MAP2K2 and is induced by p53-POMC-MC1R signal cascade"; "is induced by mutated SASH1 alleles" (this follows "increase in phosphorylated ERK1/2 and CREB levels")
- Other hits: 32582980 (see query 8) and PMC5618681, which is a journal issue-information item, not an article.

**8. "Mutated SASH1 promotes Mitf expression"**: query failed. The record below came from query 7's results.
- PMID 32582980; Xu Z; 2020; Int J Mol Med 46(3):1118-1134
- Title: "Mutated SASH1 promotes Mitf expression in a heterozygous mutated SASH1 knock-in mouse model."
- Quotes: "the human SASH1 c.1654 T>G (p. Tyr 551Asp, Y551D) mutation was knocked in"; "the upregulation of Mitf is the bona fide effector of the Y551D SASH1"
- This is the knock-in mouse model with Y551D.

**9. Shellman SASH1 autosomal dominant lentiginous** (3 of 6 returned)
- Top hit: PMID 42589701; Clements CM; 2026; Int J Mol Sci 27(15):7052
- Title: "SASH1 as a Context-Dependent Multi-Docking Scaffold Linking Receptor Signaling to Cytoskeletal Dynamics."
- Quote: "We propose that SASH1 functions as a context-dependent multi-docking scaffold that organizes signaling architecture."
- This is a review. The Shellman lentiginous paper was not among the returned results.
- Also returned: PMID 40584949 (see query 14) and PMID 34174894 (see query 16).

**10. Courcet SASH1 autosomal recessive genodermatosis: failed.** No record retrieved (timeout, retried once).

**11. SASH1 Ser510Asn dyschromatosis universalis hereditaria: failed.** No record retrieved (timeout, retried once). Ser510Asn appears as p.S510N in PMID 34174894 (query 16).

**12. SASH1 I586T dyschromatosis: failed.** No record retrieved (timeout, retried once).

**13. SASH1 Y551D sporadic dyschromatosis Wang Li Deng**
- PMID 40115815; Wang T; 2025; Front Genet 16:1414129
- Title: "Case report: Clinicopathological characteristics of SASH1 mutation-related dyschromatosis: a rethinking of the classification of dyschromatosis."
- Quote: "This research also presents a case study of a sporadic patient with dyschromatosis caused by SASH1 mutations"
- The abstract does not name Y551D. That variant is in PMID 32582980 (query 8).

**14. dyschromatosis universalis hereditaria SASH1 picosecond laser: failed.** No record from this query. The relevant paper was returned by query 9 and is listed here:
- PMID 40584949; Yuan L; 2025; Skin Health Dis 5(3):191-195
- Title: "Dyschromatosis universalis hereditaria with SASH1 mutation improved with picosecond laser treatment."
- Quotes: "a heterozygous SASH1 mutation (c.1529G > A; exon13, NM_015278.5)"; "subsequent picosecond laser treatment led to significant improvement"

**15. SASH1 Ser587Arg dyschromatosis**
- PMID 34028087; Liu JW; 2021; J Clin Lab Anal 35(6):e23803
- Title: "Two novel SASH1 mutations in Chinese families with dyschromatosis universalis hereditaria."
- Quotes: "Genetic screening revealed a heterozygous SASH1 c.1547G>A (p.Ser516Asn) mutation for patients in family 1"; "SASH1 c.1547G>T (p.Ser516Ile) for family 2"
- No Ser587Arg appears in this record. The variants reported are Ser516Asn and Ser516Ile.

**16. Xing 2003 dyschromatosis 6q24.2-q25.2** (3 of 6 returned)
- Top hit: PMID 34174894; Cao L; 2021; BMC Med Genomics 14(1):168
- Title: "Novel missense mutation of SASH1 in a Chinese family with dyschromatosis universalis hereditaria."
- Quotes: "A novel missense mutation, c.1529G>A, in the SASH1 gene was identified"; "the p.S510N mutation was highly conserved during evolution"
- The Xing 2003 paper itself was not returned. The other two returned records were PMIDs 32849825 and 27885802, already listed above.

**17. SASH1 dyschromatosis universalis hereditaria (top 10 by relevance; hitCount 30)**

The response was split. The first part was read verbatim, which gave these seven records in order:
1. 41283180; Wang XL; 2025; World J Clin Cases. "Preventing transmission of dyschromatosis universalis hereditaria through preimplantation genetic testing: A case report."
2. 41284354; Cui H; 2025; Pigment Cell Melanoma Res. "SASH1 Modulates Melanin Synthesis and Melanoma Cell Metastasis via Suppression of the TGF-β Signaling Pathway."
3. 40511878; Bishnoi A; 2025. Title as in query 4.
4. 40584949; Yuan L; 2025. Title as in query 14.
5. 40115815; Wang T; 2025. Title as in query 13.
6. 40756745; Czyz S; 2025. "A rare presentation of dyschromatosis symmetrica hereditaria in a Canadian context: A case report."
7. 41127964; Okamura K; 2026; J Dermatol. "Genetic Pigmentary Disorders: From Molecular Mechanisms to Clinical Manifestations."

The rest of the response was truncated. A model-generated summary of that tail listed three more: PMID 42589701 (title as in query 9), a preprint with no PMID titled "SASH1 impairs melanin synthesis and metastasis by down-regulating the TGF-β signaling pathway", and PMID 40792575 titled "Familial Amyloidosis Cutis Dyschromica with GPNMB mutation: A Case Report and Literature Review." That summary also said only 4 records were returned, which contradicts hitCount 30, so treat the last three as unverified.

Summary of what is not confirmed: 23333244, the Courcet, I586T, and Mitf-query records, and any Ser587Arg or I586T variant. The Y551D finding came from the knock-in paper (32582980), not from its own query.

# Dyschromatosis Universalis Hereditaria 1 (DUH1; MONDO:0024524; OMIM 127500): Research Report

**Scope.** This report covers the disorder identified by MONDO:0024524 / OMIM:127500, which is caused by heterozygous variants in **SASH1** (SAM and SH3 domain containing 1; hgnc:19182 (SASH1), 6q24.3). It excludes DUH3 (ABCB6, OMIM 615402) and the DUH2 locus at 12q21–q23, except where they are needed for differential diagnosis.

**How the sources were checked.** PubMed pages were blocked by a browser check. The NCBI, HGNC REST, MeSH and Orphanet servers refused proxy connections. Abstracts were therefore retrieved through the Europe PMC REST API and web search, and ontology IDs through EBI OLS4.

**Caveats on the evidence**
- Quotes marked "abstract" were retrieved verbatim.
- Claims without a PMID come from search-result summaries and are marked as unverified.
- Sections with little or no disease-specific data say so.

---

## 1. Disease Information

**Overview**
- DUH is a rare autosomal dominant genodermatosis. It presents in infancy or early childhood as asymptomatic, irregular hyper- and hypopigmented macules that are widespread rather than confined to the hands and feet. This distinguishes it from dyschromatosis symmetrica hereditaria (DSH, OMIM 127400; summary from the MedGen C2675711 search result, https://ncbi.nlm.nih.gov/medgen/C2675711).
- DUH has been divided into three types by linkage region: **DUH1 at 6q24.2–q25.2**, DUH2 at 12q21–q23 and DUH3 at 2q35. DUH1 and DUH3 are autosomal dominant and DUH2 is autosomal recessive (Cao 2021, BMC Med Genomics, PMID 34174894, https://link.springer.com/10.1186/s12920-021-01014-w).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0024524 (dyschromatosis universalis hereditaria 1) | Verified (OLS) |
| MONDO parent | MONDO:0000736 (dyschromatosis universalis hereditaria) | Verified (OLS) |
| OMIM | 127500 | Given in the brief |
| MedGen | C2675711 | From search result |
| KEGG | H02350 (lists DUH1 – SASH1 [HSA:23328]) | https://www.kegg.jp/entry/H02350 |
| MeSH | Supplementary concept C535730 | Seen in search results; label not retrieved |
| Orphanet / ICD-10 / ICD-11 | Not retrieved | Orphanet site refused the connection |

**Synonyms:** DUH1, dyschromatosis universalis hereditaria type 1. Some of the earliest 6q24 families were first published as DSH and later reclassified as DUH (see §4).

**Data provenance:** The information comes from aggregated disease-level resources (OMIM, MedGen, KEGG) and published family and case reports. It does not come from EHR data.

---

## 2. Etiology

**Primary cause:** Germline heterozygous, mostly missense, variants in SASH1, inherited as autosomal dominant.
- Bishnoi 2025 (review, Pigment Cell Melanoma Res; PMID 40511878), abstract: *"we found 22 different SASH1 mutations, most inherited in an autosomal dominant manner."*
- The same review notes a separate *"autosomal recessive syndromic form with alopecia, palmoplantar keratoderma, and increased risk of malignancies."* That recessive form is a different SASH1 phenotype, not DUH1.

**Genetic risk factors:** A pathogenic SASH1 variant in a parent gives a 50% transmission risk, as expected for AD inheritance. No susceptibility loci, GWAS associations or modifier genes have been reported.

**Environmental risk factors:**
- None have been established as causal.
- Lentigo-type macules in a related SASH1-dominant lentiginous family were "most prominent on sun-exposed skin." That family was reported by Shellman et al., J Invest Dermatol 2015;135:3192–3194, doi:10.1038/jid.2015.292 (PMC4648645; PMID not retrieved). UV exposure may therefore modify how visible the lesions are, but this is inferred and unproven for DUH1.

**Protective factors:** None reported, genetic or environmental.

**Gene–environment interactions:**
- No data are specific to DUH1.
- Mechanistically, SASH1 sits downstream of the UV-responsive p53/POMC/α-MSH axis (Zhou 2017, PMID 27885802). This suggests a plausible link between UV, p53 and SASH1 signalling, but it has not been tested in patients.

---

## 3. Phenotypes

| Phenotype | Suggested HPO term | Type | Onset | Frequency | Course | Source |
|---|---|---|---|---|---|---|
| Generalized mottled hyper- and hypopigmentation | HP:0001070 (Mottled pigmentation) | Clinical sign | Infancy / early childhood | Defining feature (~100%) | Stable or slowly extending | MedGen; PMID 32849825 |
| Hyperpigmented macules | HP:0001034 (Hypermelanotic macule); also HP:0011509 (Macular hyperpigmentation) | Clinical sign | Infancy | Very frequent | Lifelong | PMID 32849825; PMID 34174894 |
| Hypopigmented macules | HP:0020073 (Hypopigmented macule); HP:0001010 (Hypopigmentation of the skin) | Clinical sign | Infancy | Frequent | Lifelong | MedGen summary |
| Generalized hyperpigmentation (some patients) | HP:0007440 (Generalized hyperpigmentation) | Clinical sign | Childhood | Variable | Stable | PMID 32849825 (genotype–phenotype analysis) |
| Lentigines / lentigo-like macules (SASH1 lentiginous spectrum) | HP:0001003 (Multiple lentigines) | Clinical sign | First decade | Subset of SASH1 carriers | Accumulate over time | Shellman 2015 (PMC4648645); PMID 40584949 (facial/labial lentigines treated) |
| Freckle-like macules | HP:0001480 (Freckling) | Clinical sign | Childhood | Occasional | — | Bishnoi 2025, PMID 40511878 (spectrum) |
| Café-au-lait-like macules | HP:0000957 (Cafe-au-lait spot) | Clinical sign | Childhood | Occasional (reported in the SASH1 spectrum; exact frequency not retrieved) | — | PMID 40511878 |
| Nail abnormalities (reported in some DUH patients) | HP:0001597 (Abnormal nail morphology) | Physical finding | — | Rare; not quantified for SASH1 | — | Not verified for SASH1 specifically |
| Palmoplantar keratoderma (recessive SASH1 syndrome only, not DUH1) | HP:0000982 (Palmoplantar keratoderma) | Clinical sign | — | Recessive form only | — | PMID 40511878 |

**Genotype–phenotype data**
- Wu 2020 (Front Genet; PMID 32849825), abstract: *"A novel heterozygous missense mutation p.Q518P in SASH1 gene was detected in this family"* and *"A majority of patients with SASH1 mutations presented as a distinct clinical phenotype."*
- The same paper (PMC7417341) tallies 11 heterozygous missense SASH1 mutations at that time: 7 with a DUH phenotype and 4 with multiple lentigines.

**Quality of life**
- The condition is asymptomatic and causes no systemic disease.
- Its burden is cosmetic and psychosocial. Patients seek laser treatment, which signals cosmetic concern (PMID 40584949).
- No EQ-5D, DLQI or SF-36 data specific to DUH1 were found.

---

## 4. Genetic / Molecular Information

**Causal gene**
- SASH1, hgnc:19182 (SASH1), "SAM and SH3 domain containing 1".
- KEGG lists HSA:23328, so the NCBI Gene ID is 23328 (from KEGG; NCBI was not directly accessible).
- Location 6q24.3. Reference transcript NM_015278.5 (PMID 40584949).

**Locus history**
- Xing et al. 2003 mapped a locus to 6q24.2–q25.2 in two Chinese families (multipoint Zmax 7.84; 10.2-Mb interval between D6S1703 and D6S1708; PMC1180374; PMID not retrieved). The families were originally labelled DSH and later reclassified as DUH.
- Stuhrmann 2008 (Clin Genet; PMID 18462451), abstract: *"A second locus for dyschromatosis was mapped on chromosome 6q24.2-q25.2"*. This paper also mapped a new recessive locus at 12q21–q23 in a Bedouin family.
- SASH1 was identified as the DUH1 gene by Zhou et al. (Cell Signal 2013; PMID 23333244). They found *"three heterozygous mutations that cause amino acid substitutions in the SASH1 gene in individuals with a kind of dyschromatosis"* (abstract text from the search result).

**Reported DUH-associated SASH1 variants**

All are heterozygous germline missense variants. Most cluster in the region around and N-terminal to the first SAM domain, at roughly residues 510–590.

| Variant | Family / origin | PMID |
|---|---|---|
| c.1529G>A, p.Ser510Asn | Chinese family; conserved residue; absent from population databases | 34174894; also 40584949 (picosecond laser case) |
| c.1547G>A, p.Ser516Asn | Chinese family 1 | 34028087 |
| c.1547G>T, p.Ser516Ile | Chinese family 2 | 34028087 |
| p.Gln518Pro | Four-generation Chinese family | 32849825 |
| c.1654T>G, p.Tyr551Asp | Original Chinese DUH family; also the knock-in mouse | 23333244 / 32582980 |
| c.1757T>C, p.Ile586Thr | Two-generation Chinese family; co-segregated in 3 affected members (2023 case report, PMC10402963) | PMID not retrieved |
| Sporadic patient | Variant absent in parents and sibling, i.e. apparently de novo | 40115815 |

- Liu 2021 (J Clin Lab Anal; PMID 34028087), abstract: *"Genetic screening revealed a heterozygous SASH1 c.1547G>A (p.Ser516Asn) mutation for patients in family 1"* and *"SASH1 c.1547G>T (p.Ser516Ile) for family 2."*
- Cao 2021 (PMID 34174894), abstract: *"the p.S510N mutation was highly conserved during evolution."*

**Other variant attributes**
- **ACMG classification / ClinVar:** Not retrieved; ClinVar was not accessible.
- **Population frequency:** Reported variants are absent or ultra-rare in population databases, per the authors of PMID 34174894. No gnomAD values were retrieved.
- **Origin:** Germline. Somatic SASH1 alterations occur in cancers, where SASH1 is a candidate tumour suppressor (PMID 40511878), but they are unrelated to DUH1.
- **Functional consequence:**
  - Mutant proteins show enhanced binding to partners (IQGAP1, Gαs) and increased melanocyte migration and melanogenesis (PMIDs 23333244, 27885802, 28382689).
  - This argues for gain-of-function or altered function rather than simple haploinsufficiency (inferred).
  - By contrast, biallelic presumed loss-of-function variants cause the recessive syndrome (Courcet et al., Eur J Hum Genet 2015, doi:10.1038/ejhg2014213; PMID not retrieved).

**Modifier genes, epigenetics, chromosomal abnormalities:**
- No modifier genes or DUH1-specific epigenetic studies were found.
- No cytogenetic abnormalities were found. 6q deletions are not a recognised cause.

---

## 5. Environmental Information

There are no established environmental, lifestyle or infectious causes. UV exposure may accentuate lentigo-type lesions (Shellman 2015), but this is inferred. No CTD or toxicogenomic links were identified.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A **heterozygous germline missense variant in SASH1** (e.g., p.Tyr551Asp, p.Gln518Pro, p.Ser510Asn) **results in** a SASH1 scaffold protein with altered partner binding. *Demonstrated in vitro:* mutants bind IQGAP1 and Gαs more strongly (PMID 23333244).
2. **Branch A (migration).** Increased binding of SASH1 to Gαs and IQGAP1 **leads to** disruption of the IQGAP1–E-cadherin adhesion module (the "Gαs–SASH1–IQGAP1–E-cadherin" pathway, PMID 23333244). This **results in** abnormal transepithelial migration of melanocytes. Melanocytes were seen above the basal layer in patient epidermis (in vitro plus human tissue; 2011 preprint and PMID 23333244).
3. **Branch B (melanogenesis).**
   - SASH1 is induced by the p53–POMC–α-MSH–MC1R–Gαs cascade (PMID 27885802, abstract: *"SASH1 is regulated by a novel p53/POMC/α-MSH/Gαs/SASH1 cascade to mediate melanogenesis"*).
   - Mutant SASH1 **leads to** a positive feedback loop that amplifies this cascade (demonstrated in cell models).
   - SASH1 binds MAP2K2, which **leads to** increased phosphorylated ERK1/2 and CREB. Zhou 2017b (PMID 28382689), abstract: *"SASH1 binds with MAP2K2 and is induced by p53-POMC-MC1R signal cascade"*; the increase *"is induced by mutated SASH1 alleles."*
4. CREB activation **results in** MITF upregulation. This was demonstrated in vivo in the Y551D knock-in mouse. Xu 2020 (PMID 32582980), abstract: *"the upregulation of Mitf is the bona fide effector of the Y551D SASH1."*
5. **Branch C (paracrine).** Mutant SASH1 suppresses TGF-β1 secretion by melanocytes, including via THBS1 downregulation. This **leads to** increased melanin synthesis and migration (Cui 2020, Int J Biol Sci, PMID 32174800, in vitro; follow-up Cui 2025, PMID 41284354).
6. MITF-driven melanogenesis and the abnormal distribution of melanocytes **result in** focal excess of epidermal melanin, seen clinically as hyperpigmented macules.
7. **Hypopigmented macules.** The mechanism is *not demonstrated*. Uneven melanocyte redistribution caused by abnormal migration is a plausible inference.

### Detail and ontology suggestions

- **Pathways:**
  - Melanocortin / MC1R–Gαs–cAMP signalling.
  - MAPK (MAP2K2–ERK1/2) leading to CREB, then MITF.
  - p53 signalling.
  - TGF-β signalling.
  - Cadherin-mediated adhesion.
- **GO terms:** GO:0097324 (melanocyte migration), GO:0030334 (regulation of cell migration), GO:0042438 (melanin biosynthetic process), GO:0043473 (pigmentation), GO:0032402 (melanosome transport; possible involvement, not demonstrated).
- **Cell types:** CL:1000458 (melanocyte of skin) is primary. CL:0000312 (keratinocyte) is involved in the epidermal and paracrine context.
- **Protein:**
  - SASH1 is a multi-domain scaffold (SLY, SH3 and two SAM domains).
  - A 2026 review (Clements; PMID 42589701) proposes that *"SASH1 functions as a context-dependent multi-docking scaffold that organizes signaling architecture."*
  - No PDB structure of the variant region was retrieved.
- **Not involved or not reported:** immune involvement, tissue destruction, metabolic changes and epigenetic changes.
- **Omics:** Bioinformatic or transcriptomic analysis in mutant-SASH1 melanocytes implicated THBS1 and TGF-β1 (PMID 32174800). No single-cell, spatial, proteomic or metabolomic data were found.

---

## 7. Anatomical Structures Affected

- **Organ and system:** Skin only (integumentary system), UBERON:0002097 (skin of body).
  - Nails are occasionally involved in DUH generally, UBERON:0001705 (nail); this is not confirmed for SASH1.
  - No secondary organ involvement has been reported in dominant DUH1.
- **Tissue:** Epidermis, especially UBERON:0002025 (stratum basale of epidermis), where melanocytes reside. In patients, melanocytes are seen ectopically in the suprabasal layers (PMID 23333244).
- **Cell:** CL:1000458 (melanocyte of skin).
- **Subcellular:** SASH1 is a cytoplasmic scaffold, GO:0005737 (cytoplasm), acting at adhesion and signalling complexes.
- **Distribution:** Generalized ("universalis") on the trunk, limbs and face, usually bilateral and roughly symmetric. Palms and soles may be spared or involved; no quantitative data were retrieved.

---

## 8. Temporal Development

- **Onset:** Infancy or early childhood (MedGen). Lentigo-type lesions in the SASH1 spectrum begin in the first decade (Shellman 2015).
- **Course:** Chronic and lifelong. Lesions may increase in the first decades, then stabilise.
  - There is no staging system.
  - No spontaneous remission has been reported.
  - Laser therapy induces only local, cosmetic clearance (PMID 40584949; Nogita 2011 JAAD, no PMID retrieved).
- **Critical periods:** None identified. Prenatal and preimplantation stages are the only windows for genetic intervention (§13).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, HP:0000006 (Autosomal dominant inheritance). De novo sporadic cases occur (PMID 40115815).
- **Penetrance:** Appears high or complete in reported pedigrees. Co-segregation was seen in all affected members in PMIDs 32849825 and 34174894, but there is no formal estimate.
- **Expressivity:** Variable. The same gene causes a DUH phenotype in some families and multiple lentigines in others (PMC7417341; PMID 40511878).
- **Anticipation, germline mosaicism, consanguinity:** No anticipation. No germline mosaicism reported. Consanguinity is not relevant for the dominant form; it is relevant for the recessive SASH1 syndrome and DUH2 (PMID 18462451).
- **Epidemiology:**
  - Prevalence is unknown. Orphanet-derived data list "no data available" for prevalence of the parent grouping (Phenodis, https://iegext02.helmholtz-munich.de/phenodis/disease/show/2698).
  - The 1.5/100,000 figure in the literature refers to DSH in Japan, not DUH.
- **Populations:**
  - Most SASH1-DUH families reported are Chinese (PMIDs 23333244, 32849825, 34174894, 34028087, 40115815).
  - SASH1 lentiginous families have been reported from the USA (Shellman 2015) and Europe (Courcet 2015, recessive).
  - No founder variant has been established. Codon 516 is recurrently hit (p.Ser516Asn and p.Ser516Ile).
- **Sex ratio:** About 1:1, as expected for an autosomal trait. No registry data exist.

---

## 10. Diagnostics

- **Clinical diagnosis:** Generalized, mottled hyper- and hypopigmented macules from early childhood, with a dominant family history.
- **Histopathology:**
  - Hyperpigmented lesions show increased basal melanin.
  - In SASH1 patients, melanocytes are present in suprabasal layers, up to the stratum granulosum or lucidum (2011 preprint, npre.2011.5629.1; PMID 23333244).
  - Wang 2025 (PMID 40115815) argues that SASH1-related dyschromatosis has distinctive clinicopathological features and calls for *"a rethinking of the classification of dyschromatosis."*
- **Laboratory and imaging:** No specific biomarkers. Routine labs and imaging are not indicated.
- **Genetic testing:**
  - **Recommended approach:** A genodermatosis or pigmentation multigene panel, or exome sequencing. It should cover SASH1, ABCB6 (DUH3) and ADAR1 (DSH). Exome sequencing identified the variants in PMIDs 34174894, 34028087 and 23519333.
  - Single-gene SASH1 sequencing is appropriate for cascade testing of a known family variant.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - **DUH3 (ABCB6):** clinically similar. Zhang 2013 (PMID 23519333), abstract: *"Exome sequencing identified a c.1067T>C (p.Leu356Pro) mutation in exon 3 of ABCB6"*; the mutants are *"retention in the Golgi apparatus."*
  - **DUH2:** 12q21–q23 locus, autosomal recessive (PMID 18462451).
  - **DSH (ADAR1):** acral distribution.
  - **Recessive SASH1 syndrome:** pigmentation plus alopecia, palmoplantar keratoderma and skin carcinoma.
  - **Other conditions:** familial progressive hyper- and hypopigmentation (FPHH, KITLG), xeroderma pigmentosum, dyskeratosis congenita, Naegeli–Franceschetti–Jadassohn syndrome, amyloidosis cutis dyschromica (GPNMB), and LEOPARD/Noonan syndrome with multiple lentigines.
- **Screening:** No population or newborn screening. Cascade testing applies within families.

---

## 11. Outcome / Prognosis

- **Survival:** Normal life expectancy is expected. No mortality has been attributed to the condition. This is inferred from its skin-limited nature; there are no survival studies.
- **Cancer risk:** Malignancy risk is described for the *recessive* SASH1 syndrome (PMID 40511878), not for dominant DUH1. Because SASH1 is a tumour-suppressor candidate, periodic skin examination is reasonable, but this is expert inference.
- **Morbidity:** Cosmetic and psychosocial only. There is no disability and no validated QoL data.
- **Prognostic factors and biomarkers:** None identified.

---

## 12. Treatment

There is no disease-modifying therapy. All reported treatment is cosmetic and comes from single case reports.

| Intervention | Evidence | Suggested NCIT term |
|---|---|---|
| Picosecond laser | 11-year-old boy with SASH1 c.1529G>A. Intense pulsed light failed; *"subsequent picosecond laser treatment led to significant improvement"* (Yuan 2025, PMID 40584949) | Not retrieved |
| Q-switched alexandrite laser (755 nm) | Clearance of facial and labial lentigines in a Japanese woman (Nogita, JAAD 2011); forearm lentigines (JAAD Case Rep 2017/18, PMC5771732). PMIDs not retrieved | Not retrieved |
| Q-switched Nd:YAG laser | Successful in a 15-year-old Korean girl (Korean J Dermatol 2009) | Not retrieved |
| Photoprotection | Rationale only (UV accentuation of lentigines) | NCIT:C851 (Sunscreen) |
| Camouflage cosmetics | Supportive; no data | — |
| Topical depigmenting agents (e.g., hydroquinone, CHEBI:17594 (hydroquinone)) | No DUH-specific data. Risk of exogenous ochronosis with long-term use | — |

- **Advanced therapeutics:** No gene, cell, RNA or targeted therapies exist or are in trials. No ClinicalTrials.gov entries were identified.
- **Pharmacogenomics:** Not applicable.
- **Experimental pathway targets:** MEK/ERK, MITF and TGF-β are preclinical rationale only (PMIDs 28382689, 32582980, 32174800).

---

## 13. Prevention

- **Primary prevention:** Genetic counseling, NCIT:C15240 (Genetic Counseling), with a 50% recurrence risk per pregnancy for an affected parent.
- **Preimplantation genetic testing:** Used successfully to prevent transmission. Wang 2025 (World J Clin Cases; PMID 41283180) is titled "Preventing transmission of dyschromatosis universalis hereditaria through preimplantation genetic testing: A case report." Its abstract text was not retrieved.
- **Prenatal testing:** Technically feasible once the familial variant is known.
- **Secondary and tertiary prevention:**
  - Cascade testing of relatives.
  - Photoprotection.
  - Skin surveillance, as a reasonable but unvalidated measure.
- **Not applicable:** Vaccines, public-health interventions and prophylaxis.

---

## 14. Other Species / Natural Disease

- No naturally occurring SASH1-related pigmentation disease was identified in animals. OMIA was not searched successfully.
- **Orthologs:** Mouse *Sash1* (NCBITaxon:10090 (Mus musculus)) and zebrafish *sash1a* (NCBITaxon:7955 (Danio rerio)). Their NCBI Gene IDs were not retrieved.
- **Zebrafish data:** *sash1a* knockdown and CRISPR work examined brain and glial development, not pigmentation (ZFIN ZDB-PUB-231002-92).
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

- **Knock-in mouse (heterozygous human Y551D).**
  - Xu 2020 (Int J Mol Med; PMID 32582980), abstract: *"the human SASH1 c.1654 T>G (p. Tyr 551Asp, Y551D) mutation was knocked in"*.
  - The mice *"recapitulated some molecular pathological phenotypes in the epithelial tissues of the tails"* (search snippet), with Mitf upregulation as the effector.
  - **Limitations:** The human generalized mottled phenotype was only partly reproduced; changes were molecular and seen in tail skin. Mice also differ from humans in having mostly follicular rather than interfollicular epidermal melanocytes.
- **Cellular models:** A375 melanoma cells, normal human melanocytes and keratinocyte co-culture expressing mutant SASH1 (PMIDs 23333244, 27885802, 28382689, 32174800). They model migration, melanogenesis and signalling.
- **Zebrafish *sash1a* loss-of-function:** Not a pigmentation model.
- **Resources:** MGI (OMIM:127500 disease page, https://informatics.jax.org/disease/OMIM:127500) and ZFIN.

---

## Key references (PMIDs verified via Europe PMC unless noted)

- 23333244: Zhou D et al., Cell Signal 2013. Gαs–SASH1–IQGAP1–E-cadherin pathway; first SASH1 DUH mutations. Title and abstract text were seen via search only.
- 27885802: Zhou D et al., J Cell Mol Med 2017. p53/POMC/Gαs/SASH1 feedback loop.
- 28382689: Zhou D et al., J Cell Mol Med 2017. SASH1/MAP2K2–ERK1/2–CREB.
- 32582980: Xu Z et al., Int J Mol Med 2020. Y551D knock-in mouse.
- 32174800: Cui H et al., Int J Biol Sci 2020. TGF-β1 suppression.
- 41284354: Cui H et al., Pigment Cell Melanoma Res 2025. TGF-β pathway follow-up.
- 32849825: Wu N et al., Front Genet 2020. p.Q518P; genotype–phenotype analysis.
- 34174894: Cao L et al., BMC Med Genomics 2021. p.S510N.
- 34028087: Liu JW et al., J Clin Lab Anal 2021. p.S516N and p.S516I.
- 40115815: Wang T et al., Front Genet 2025. Sporadic case; classification.
- 40584949: Yuan L et al., Skin Health Dis 2025. Picosecond laser.
- 41283180: Wang XL et al., World J Clin Cases 2025. Preimplantation genetic testing.
- 40511878: Bishnoi A et al., Pigment Cell Melanoma Res 2025. Review of 22 SASH1 mutations.
- 42589701: Clements CM et al., Int J Mol Sci 2026. SASH1 scaffold review.
- 18462451: Stuhrmann M et al., Clin Genet 2008. DUH loci.
- 23519333: Zhang C et al., J Invest Dermatol 2013. ABCB6 (DUH3), for differential diagnosis.
- Without verified PMID:
  - Shellman et al., J Invest Dermatol 2015 (doi:10.1038/jid.2015.292).
  - Courcet et al., Eur J Hum Genet 2015 (doi:10.1038/ejhg2014213).
  - Xing et al. 2003 (PMC1180374).
  - The p.I586T case report (PMC10402963).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 6 |
| References weighed for topical relevance | 19 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ejhg2014213` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 33 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 31 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0024524` (4 mentions) - the report calls it "mondo: dyschromatosis universalis hereditaria 1", "dyschromatosis universalis hereditaria 1"; MONDO calls it **dyschromatosis universalis hereditaria 1**
- `MONDO:0000736` (2 mentions) - the report calls it "mondo: dyschromatosis universalis hereditaria", "dyschromatosis universalis hereditaria"; MONDO calls it **dyschromatosis universalis hereditaria**
- `HP:0011509` (2 mentions) - the report calls it "hp: Hyperpigmented macule"; HP calls it **Macular hyperpigmentation**
- `HP:0020073` (2 mentions) - the report calls it "hp: Hypopigmented macule"; HP calls it **Hypopigmented macule**
- `HP:0007440` (2 mentions) - the report calls it "hp: Generalized hyperpigmentation", "Generalized hyperpigmentation"; HP calls it **Generalized hyperpigmentation**
- `HP:0001070` (2 mentions) - the report calls it "hp: Mottled pigmentation", "Mottled pigmentation"; HP calls it **Mottled pigmentation**
- `HP:0100643` (1 mention) - the report calls it "hp: Abnormality of the nail"; HP calls it **Abnormality of nail color**
- `HP:0001010` (2 mentions) - the report calls it "hp: Hypopigmentation of the skin"; HP calls it **Hypopigmentation of the skin**
- `HP:0012060` (1 mention) - the report calls it "hp: Lentigines"; HP calls it **Acral lentiginous melanoma**
- `HP:0000006` (2 mentions) - the report calls it "hp: Autosomal dominant inheritance", "Autosomal dominant inheritance"; HP calls it **Autosomal dominant inheritance**
- `HP:0001480` (2 mentions) - the report calls it "hp: Freckling", "Freckling"; HP calls it **Freckling**
- `HP:0000957` (2 mentions) - the report calls it "hp: Cafe-au-lait spot", "Cafe-au-lait spot"; HP calls it **Cafe-au-lait spot**
- `HP:0000982` (2 mentions) - the report calls it "hp: Palmoplantar keratoderma", "Palmoplantar keratoderma"; HP calls it **Palmoplantar keratoderma**
- `GO:0097324` (2 mentions) - the report calls it "go: melanocyte migration", "melanocyte migration"; GO calls it **melanocyte migration**
- `GO:0030334` (2 mentions) - the report calls it "go: regulation of cell migration", "regulation of cell migration"; GO calls it **regulation of cell migration**
- `GO:0042438` (2 mentions) - the report calls it "go: melanin biosynthetic process", "melanin biosynthetic process"; GO calls it **melanin biosynthetic process**
- `GO:0043473` (2 mentions) - the report calls it "go: pigmentation", "pigmentation"; GO calls it **pigmentation**
- `GO:0032402` (2 mentions) - the report calls it "go: melanosome transport", "melanosome transport; possible involvement, not demonstrated"; GO calls it **melanosome transport**
- `GO:0005737` (2 mentions) - the report calls it "go: cytoplasm", "cytoplasm"; GO calls it **cytoplasm**
- `CL:1000458` (3 mentions) - the report calls it "cl: melanocyte of skin", "melanocyte of skin"; CL calls it **melanocyte of skin**
- `CL:0000312` (2 mentions) - the report calls it "cl: keratinocyte", "keratinocyte"; CL calls it **keratinocyte**
- `UBERON:0002097` (2 mentions) - the report calls it "uberon: skin of body", "skin of body"; UBERON calls it **skin of body**
- `UBERON:0002025` (3 mentions) - the report calls it "uberon: epidermis", "uberon: stratum basale of epidermis", "stratum basale of epidermis"; UBERON calls it **stratum basale of epidermis**, and lists "basal layer of epidermis" among its other names
- `UBERON:0001705` (2 mentions) - the report calls it "uberon: nail", "nail"; UBERON calls it **nail**
- `CHEBI:89634` (1 mention) - the report calls it "chebi: melanin"; CHEBI calls it **Melanin**
- `CHEBI:17594` (2 mentions) - the report calls it "chebi: hydroquinone", "hydroquinone"; CHEBI calls it **hydroquinone**, and lists "p-Hydroquinone" among its other names
- `NCIT:C15240` (2 mentions) - the report calls it "ncit: Genetic Counseling", "Genetic Counseling"; NCIT calls it **Genetic Counseling**
- `NCIT:C851` (2 mentions) - the report calls it "ncit: Sunscreen", "Sunscreen"; NCIT calls it **Sunscreen**
- `NCBITaxon:9606` (1 mention) - the report calls it "ncbitaxon: Homo sapiens"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:10090` (2 mentions) - the report calls it "ncbitaxon: Mus musculus", "Mus musculus"; NCBITaxon calls it **Mus musculus**
- `NCBITaxon:7955` (2 mentions) - the report calls it "ncbitaxon: Danio rerio", "Danio rerio"; NCBITaxon calls it **Danio rerio**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0024524` - called "mondo: dyschromatosis universalis hereditaria 1", "dyschromatosis universalis hereditaria 1"
- `MONDO:0000736` - called "mondo: dyschromatosis universalis hereditaria", "dyschromatosis universalis hereditaria"
- `HP:0007440` - called "hp: Generalized hyperpigmentation", "Generalized hyperpigmentation"
- `HP:0001070` - called "hp: Mottled pigmentation", "Mottled pigmentation"
- `HP:0000006` - called "hp: Autosomal dominant inheritance", "Autosomal dominant inheritance"
- `HP:0001480` - called "hp: Freckling", "Freckling"
- `HP:0000957` - called "hp: Cafe-au-lait spot", "Cafe-au-lait spot"
- `HP:0000982` - called "hp: Palmoplantar keratoderma", "Palmoplantar keratoderma"
- `GO:0097324` - called "go: melanocyte migration", "melanocyte migration"
- `GO:0030334` - called "go: regulation of cell migration", "regulation of cell migration"
- `GO:0042438` - called "go: melanin biosynthetic process", "melanin biosynthetic process"
- `GO:0043473` - called "go: pigmentation", "pigmentation"
- `GO:0032402` - called "go: melanosome transport", "melanosome transport; possible involvement, not demonstrated"
- `GO:0005737` - called "go: cytoplasm", "cytoplasm"
- `CL:1000458` - called "cl: melanocyte of skin", "melanocyte of skin"
- `CL:0000312` - called "cl: keratinocyte", "keratinocyte"
- `UBERON:0002097` - called "uberon: skin of body", "skin of body"
- `UBERON:0002025` - called "uberon: epidermis", "uberon: stratum basale of epidermis", "stratum basale of epidermis"
- `UBERON:0001705` - called "uberon: nail", "nail"
- `CHEBI:17594` - called "chebi: hydroquinone", "hydroquinone"
- `NCIT:C15240` - called "ncit: Genetic Counseling", "Genetic Counseling"
- `NCIT:C851` - called "ncit: Sunscreen", "Sunscreen"
- `NCBITaxon:10090` - called "ncbitaxon: Mus musculus", "Mus musculus"
- `NCBITaxon:7955` - called "ncbitaxon: Danio rerio", "Danio rerio"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:23333244` (1 mention), reported as "failed.** No record retrieved"
- `EXT_ID:27885802` (1 mention)
- `EXT_ID:32849825` (1 mention)
- `EXT_ID:40511878` (1 mention)
- `EXT_ID:18462451` (1 mention)
- `EXT_ID:23519333` (1 mention)
- `OMIM:127500` (4 mentions)
- `HSA:23328` (2 mentions)

34 of 42 terms resolved to a current term; the rest could not be looked up either way.