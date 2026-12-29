---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-17T19:14:03.712583'
end_time: '2026-12-17T19:21:27.275156'
duration_seconds: 443.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Persistent Hyperplastic Primary Vitreous
  mondo_id: MONDO:0009097
  category: Mendelian
  causal_genes: ATOH7
  omim_id: OMIM:221900
  synonyms: PHPVAR; nonsyndromic congenital retinal nonattachment; NCRNA; ATOH7-associated
    persistent hyperplastic primary vitreous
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
  web_search_requests: 5
  num_turns: 13
  total_cost_usd: 1.2887266149999999
  session_id: df482bde-e845-4a02-9294-b4be6cf78867
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 77
  retrieval_calls: 75
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 25
  on_topic: 14
  off_topic: 1
  off_topic_references:
  - PMID:40050705
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Persistent Hyperplastic Primary Vitreous
- **MONDO ID:** MONDO:0009097 (if available)
- **Causal gene(s):** ATOH7
- **OMIM:** OMIM:221900
- **Synonyms:** PHPVAR; nonsyndromic congenital retinal nonattachment; NCRNA; ATOH7-associated persistent hyperplastic primary vitreous
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Persistent Hyperplastic Primary Vitreous** covering all of the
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

Still researching: I've confirmed the main ATOH7/PHPV papers and am now pulling abstracts and PMIDs from Europe PMC, because PMC pages are blocked by the proxy.

# Autosomal recessive persistent hyperplastic primary vitreous (PHPVAR / NCRNA): a disease research report on ATOH7

**How this report was built.** The disease researched is MONDO:0009097 (persistent hyperplastic primary vitreous, autosomal recessive), OMIM 221900. The causal gene is **ATOH7** (HGNC:13907), a basic helix-loop-helix (bHLH) transcription factor also called Math5 in mouse and Ath5 in zebrafish. Following the disease's listed synonyms, the report treats ATOH7-related autosomal recessive PHPV and nonsyndromic congenital retinal nonattachment (NCRNA) as one disease entity.

**Limits on the sources.** PMC full-text pages were blocked by the network proxy. Most evidence therefore comes from PubMed and Europe PMC abstract records and from web search snippets. I could not reach OMIM, Orphanet, ClinVar or gnomAD pages directly. Where a section depends on those resources, it says so. Direct quotes are short excerpts taken from the abstracts that were retrieved.

---

## 1. Disease information

**Overview.** Autosomal recessive PHPV and NCRNA are congenital vitreoretinal malformations caused by biallelic loss of ATOH7 function. ATOH7 is required to make retinal ganglion cells (RGCs) and the optic nerve.

- Without RGCs and the signals they send, the fetal (hyaloid) vessels of the primary vitreous fail to regress. The intrinsic retinal blood vessels also fail to form.
- The result is PHPV / persistent fetal vasculature, vitreoretinal dysplasia, retinal nonattachment or detachment, and optic nerve hypoplasia or aplasia. Vision is severely reduced or absent from birth.
- Prasov et al. 2012 (PMID 22645276) gives the mechanism: in Atoh7 mutant mice, loss of RGC-secreted trophic factors blocks intrinsic retinal vasculature and fetal vessel regression, causing PHPV. The same paper states: *"Our results strongly suggest that autosomal recessive persistent hyperplastic primary vitreous is caused by N46H"*. The authors also describe the trait as related in cause to NCRNA.
- NCRNA (Ghiasvand et al. 2011, PMID 21441919) causes total blindness from birth.

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0009097 (persistent hyperplastic primary vitreous, autosomal recessive). The parent term is MONDO:0019631 (persistent hyperplastic primary vitreous). |
| OMIM | 221900 (PHPVAR). Gene entry: ATOH7 *609875 ([NCBI Gene 220202](https://www.ncbi.nlm.nih.gov/gene/220202)). Prasov 2012 also cites MIM 611311. The separate autosomal dominant form is PHPVAD, 611308. |
| MedGen / GTR | [MedGen 370100](https://www.ncbi.nlm.nih.gov/medgen/370100); [GTR C1969783](https://ncbi.nlm.nih.gov/gtr/conditions/C1969783) |
| KEGG Disease | [H02112](https://www.kegg.jp/entry/H02112) (persistent hyperplastic primary vitreous) |
| HPO (phenotype) | HP:0007968 (Remnants of the hyaloid vascular system). "Persistent hyperplastic primary vitreous" and "persistent fetal vasculature" are exact synonyms of this term. |
| Orphanet, ICD-10/ICD-11, MeSH | Not retrieved in this session. ICD-10 Q14.0 (congenital malformation of vitreous humour) is the usual code for PHPV, but I did not verify it here. |

**Synonyms:** PHPVAR; nonsyndromic congenital retinal nonattachment (NCRNA); ATOH7-associated PHPV; persistent fetal vasculature (PFV), autosomal recessive.

**Evidence base:** The information comes from individual families and case series (mostly consanguineous pedigrees), plus aggregated catalogues: OMIM, MedGen, KEGG and the Genomics England PanelApp entry, which rates ATOH7 green with two families and an animal model ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/509/gene/ATOH7)).

---

## 2. Etiology

**Causal factors.** The disease is genetic. It is caused by biallelic germline ATOH7 variants of two kinds:
- **Coding variants** in the bHLH domain (missense, frameshift, in-frame deletion).
- **Non-coding loss of a distal "shadow" enhancer.** A 6,523-bp deletion about 20 kb upstream of ATOH7 is described in Ghiasvand 2011 (PMID 21441919): *"The disease afflicts ∼1% of Kurdish people living in a group of neighboring villages in North Khorasan, Iran."*

**Genetic risk factors**
- **Consanguinity.** Almost all reported families are consanguineous: Pakistani families in PMIDs 22645276, 22068589, 28192794 and 40881441, and an Iranian Kurdish village cluster in PMID 21441919.
- **Founder haplotype.** Fine mapping of NCRNA in 106 individuals narrowed the locus to a small 10q21 interval carried on a single founder haplotype (Ghiasvand 2000, PMID 10817658). This comes from an abstract summary, not a verbatim read.
- **Locus heterogeneity of NCRNA.** In 21 consanguineous Pakistani NCRNA families, known retinal genes explained 13 (Keser 2017, PMID 28192794):

  | Gene | Families |
  |---|---|
  | ATOH7 | 3 |
  | LRP5 | 6 |
  | TSPAN12 | 2 |
  | NDP | 2 |

  So ATOH7 is one of several causes of the broader NCRNA phenotype.

**Environmental risk factors:** None identified.

**Protective factors:** None documented. The mouse enhancer studies suggest a related idea: redundant (shadow) enhancers make Atoh7 expression robust (Miesfeld 2020, PMID 32817515). This is not an established protective factor in humans.

**Gene–environment interactions:** None reported.

---

## 3. Phenotypes

Frequencies are qualitative because the patient numbers are small (fewer than about 10 families reported). Onset is congenital in all cases.

| Phenotype | HPO term | Notes and evidence |
|---|---|---|
| Persistent hyperplastic primary vitreous / persistent fetal vasculature | HP:0007968 (Remnants of the hyaloid vascular system) | Core feature of the N46H family (PMID 22645276). Also present in the E49V and P18RfsX69 families (PMID 22068589). |
| Retinal detachment / congenital retinal nonattachment | HP:0000541 (Retinal detachment) | Defining feature of NCRNA (PMID 21441919). Falciform folds or total detachment in in-frame deletion patients (PMID 35389970). |
| Vitreoretinal / retinal dysplasia | HP:0007973 (Retinal dysplasia) | "Severe vitreoretinal dysplasia" (PMID 22068589). |
| Optic nerve hypoplasia | HP:0000609 (Optic nerve hypoplasia) | Bilateral on MRI in all 3 in-frame deletion patients (PMID 35389970). Also in PMIDs 22068589, 31696227 and 40881441. |
| Optic nerve aplasia | HP:0012521 (Optic nerve aplasia) | NCRNA: "optic nerve aplasia and total blindness" (PMID 32817515). |
| Blindness / severe visual impairment from infancy | HP:0000618 (Blindness) | Total blindness from birth in NCRNA (PMID 21441919). Poor vision since infancy (PMID 35389970). |
| Nystagmus | HP:0000639 (Nystagmus) | PMIDs 22068589, 40881441. |
| Microphthalmia | HP:0000568 (Microphthalmia) | PMIDs 22068589, 40881441. |
| Congenital cataract | HP:0000519 (Developmental cataract) | PMID 22068589. |
| Microcornea | HP:0000482 (Microcornea) | PMID 22068589. |
| Corneal opacity | HP:0007957 (Corneal opacity) | PMIDs 22068589, 40881441. Keratopathy is also reported in PMID 40881441. |
| Foveal hypoplasia | HP:0007750 (Hypoplasia of the fovea) | In compound heterozygous ATOH7 optic nerve hypoplasia siblings (PMID 31696227). This is the milder end of the spectrum. |
| Retinal vascular abnormalities resembling FEVR | No term assigned | Excess retinal vessel branching and leakage on fluorescein angiography (PMID 35389970). "Vascular abnormalities" also in PMID 31696227. |
| Leukocoria; secondary glaucoma | HP:0000555 (Leukocoria); HP:0000501 (Glaucoma) | Typical presenting sign and complication of PHPV in general. Not specifically documented for ATOH7 cases in the retrieved abstracts. |

- **Severity:** severe; the eyes are often blind. ATOH7 genotypes in compound heterozygous form (e.g., p.Ala59Thr/p.Ala59Val) give a milder picture, mainly bilateral optic nerve hypoplasia (PMID 31696227).
- **Progression:** largely a stable congenital malformation. Secondary complications can progress (see section 11).
- **Quality of life:** profound lifelong visual disability. No EQ-5D, SF-36 or other quality-of-life data were found.
- **Systemic features:** Absent. The disease is non-syndromic.
- **Circadian effects (inferred, not reported in patients):** Math5-null mice are "clock-blind" because they lack RGC input to the suprachiasmatic nucleus (from search results). A related case report describes tasimelteon treatment of a sleep–wake disorder in a patient with optic nerve hypoplasia (PMID 38033548), but that patient's genotype is not stated.

---

## 4. Genetic and molecular information

**Gene:** ATOH7, HGNC:13907, chromosome 10q21.3; OMIM *609875; NCBI Gene 220202. It encodes a bHLH proneural transcription factor that heterodimerizes with E proteins (E47) and binds E-box DNA motifs.

**Reported variants.** Classification is shown as stated by the authors. ClinVar and ACMG classifications were not retrieved.

| Variant | Type | Zygosity / phenotype | Functional data | PMID |
|---|---|---|---|---|
| p.N46H (p.Asn46His) | Missense, basic domain | Homozygous; large autosomal recessive PHPV family linked to 10q21 | No DNA binding and no transactivation (EMSA, luciferase). Fails to rescue RGC development in Atoh7−/− retinal explants. Loss of function. | 22645276 |
| p.E49V | Missense, bHLH | Homozygous; global eye developmental defects with PFV | Not stated in the retrieved abstract | 22068589 |
| p.P18RfsX69 | Frameshift | Homozygous; same phenotype as above | Presumed loss of function | 22068589 |
| ~6.5-kb deletion about 20 kb upstream (shadow enhancer) | Non-coding structural deletion | Homozygous; NCRNA (Iranian Kurdish founder) | Loss of enhancer leads to reduced ATOH7 expression | 21441919 |
| p.(Arg41_Arg48del) | In-frame deletion, basic domain | NCRNA/FEVR-like phenotype; the Japanese families in PMIDs 26933893 and 35389970 carry an in-frame deletion | Mislocalization (rescued by E47), proteasomal degradation, reduced dimerization, DNA binding and transactivation; inhibits E47 activity | 35162975 |
| c.175G>A p.(Ala59Thr) + c.176C>T p.(Ala59Val) | Missense, compound heterozygous | Bilateral optic nerve hypoplasia with foveal hypoplasia | Reduced stability, dimerization and DNA binding; total loss of transactivation | 31696227 |
| NM_145178.4:c.91del p.(Gly31Glyfs*55) | Frameshift | Severe optic nerve hypoplasia with microphthalmia (2 Pakistani families) | Predicted truncated, non-functional protein | 40881441 |
| p.R65G | Missense | Heterozygous, in 1 of 5 sporadic optic nerve aplasia patients | Wild-type-like activity; judged not causal | 22645276 |

Caveat on the in-frame deletion rows: the abstract of PMID 35389970 says only "a known in-frame ATOH7 deletion". That it is the same p.(Arg41_Arg48del) is likely but was not confirmed in the retrieved text.

- **Mechanism:** loss of function throughout. There is no evidence of gain of function or dominant-negative effects. The exception is that the Arg41_Arg48del protein sequesters E47 in vitro (PMID 35162975).
- **Origin:** germline.
- **Allele frequencies:** gnomAD data were not retrieved.
- **Modifier genes:** none established in humans. In the optic nerve aplasia cohort, a CNTN4 duplication and an OTX2 deletion were found, but these represent separate genetic causes rather than modifiers (PMID 22645276). Related NCRNA and FEVR genes (LRP5, TSPAN12, NDP, FZD4) cause phenocopies (PMID 28192794).
- **Epigenetics and regulation:** ATOH7 is controlled by a promoter-adjacent primary enhancer and a remote shadow enhancer. Deleting the murine shadow enhancer reduces Atoh7 mRNA about fivefold but does not recapitulate optic nerve loss (PMID 32817515). A distal cis-regulatory module also controls RGC axonogenesis genes, including Robo3 (PMID 38823017).
- **Chromosomal abnormalities:** none beyond the enhancer deletion.

---

## 5. Environmental information

No environmental, lifestyle or infectious causes are known. Retrieved sources give no evidence of any.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic ATOH7 loss.** Coding variants or deletion of the remote shadow enhancer **lead to** absent or non-functional ATOH7 protein in early retinal progenitors (PMIDs 22645276, 21441919, 35162975).
2. **Failed transcription.** Loss of ATOH7–E47 heterodimer DNA binding and transactivation **results in** failure to switch on RGC competence genes, such as BRN3B/POU4F2. In Math5−/− mice, retinal Brn3b expression is abolished (PMID 11156601). In human ATOH7-knockout organoids, 469 targets are dysregulated, enriched for axon guidance and Notch signaling (PMID 38994994).
3. **RGC genesis fails.** This **leads to** RGC agenesis, with fewer than about 5–20% of RGCs remaining. Progenitors switch fate to cones and amacrine cells (PMIDs 11493566, 11156601).
4. **Two consequences follow from the missing RGCs (branch point):**
   - **4a. No RGC axons** **lead to** optic nerve aplasia or hypoplasia, no chiasm, and blindness (PMIDs 11493566, 21441919).
   - **4b. No RGC-derived signals** **lead to** failed astrocyte colonization of the retina (PMID 28722174) and absent primary retinal vasculature (PMID 22200487). They also **lead to** failed regression of the hyaloid vasculature; this persistent hyaloid vasculature is PHPV (PMID 22645276, mouse evidence). The step "RGC trophic factor loss leads to hyaloid persistence" is inferred mainly from mouse work. The specific factors involved (e.g., VEGF or Norrin/Wnt-pathway interplay, PMID 22068589) are not fully defined.
5. **Hyaloid vessels take over (mouse).** Persistent hyaloid vessels invade the retina instead, alongside Müller glia abnormalities and inner limiting membrane disruption (PMID 22200487).
6. **Fibrovascular tissue forms.** Persistent fibrovascular tissue in the vitreous, together with abnormal retinal vasculature, **results in** traction, retinal folds, retinal nonattachment or detachment, and a FEVR-like vascular picture (PMID 35389970). This step is inferred from clinical observation.
7. **Anterior segment involvement.** This variably **leads to** anterior segment features: cataract, microphthalmia, microcornea, corneal opacity (PMID 22068589). The mechanism is uncertain.

### Mechanism checklist

- **Molecular pathways:**
  - bHLH proneural transcription network: ATOH7 is upstream of POU4F2/BRN3B.
  - Notch signaling and axon guidance (Robo3) among ATOH7 targets (PMIDs 38994994, 38823017).
  - Overlap with Norrin/β-catenin (Wnt) vascular signaling (PMID 22068589).
- **Protein dysfunction:** loss of DNA binding, nuclear localization, dimerization and stability, plus increased proteasomal degradation (PMIDs 22645276, 31696227, 35162975).
- **Cell types:**
  - CL:0000740 (retinal ganglion cell) is the primary lesion.
  - CL:0000573 (retinal cone cell) is over-produced.
  - CL:4033015 (retinal astrocyte) and CL:0000636 (Mueller cell) are secondarily abnormal.
- **GO terms:**
  - GO:0021554 (optic nerve development)
  - GO:1990384 (hyaloid vascular plexus regression)
  - GO:0001228 (DNA-binding transcription activator activity, RNA polymerase II-specific)
  - GO:0005634 (nucleus)
  - The OLS search did not return a verified GO term for "retinal ganglion cell differentiation", so none is assigned.
- **Immune, metabolic and epigenetic factors:** no metabolic or immune involvement is described. The only epigenetic angle is the cis-regulatory one (enhancer deletion).
- **Omics:**
  - Human iPSC-derived retinal organoids with ATOH7 knockout, studied by CUT&RUN-seq, RNA-seq and scRNA-seq (PMID 38994994).
  - Transcriptome of zebrafish lakritz (atoh7 mutant) embryos (PMID 32676583).

---

## 7. Anatomical structures affected

- **Primary organ:** the eye, bilaterally. No other body systems are involved.
- **Sites:**
  - UBERON:0001798 (vitreous body)
  - UBERON:0000966 (retina)
  - UBERON:0000941 (cranial nerve II), i.e., the optic nerve
  - UBERON:0002270 (hyaloid artery), the persistent fetal vessel
  - The anterior segment (lens and cornea) is involved in some families.
- **Cells:** RGCs (primary); astrocytes, Müller glia and vascular endothelium (secondary).
- **Subcellular:** GO:0005634 (nucleus), where the transcription factor acts. The in-frame deletion impairs nuclear import (PMID 35162975).
- **Lateralization:** bilateral in the recessive ATOH7 form. Optic nerve hypoplasia was bilateral in all reported in-frame deletion patients (PMID 35389970). By contrast, common sporadic PHPV is typically unilateral ([MedGen 370100](https://www.ncbi.nlm.nih.gov/medgen/370100)). This is a useful distinguishing feature.

---

## 8. Temporal development

- **Onset:** congenital (prenatal). The critical period is embryonic retinal neurogenesis, when the first wave of RGCs is born, and fetal hyaloid regression (PMIDs 11430806, 11493566).
- **Course:** a static malformation with possible secondary progression, such as retinal detachment and glaucoma risk in PHPV generally (MedGen notes an increased risk of retinal detachment). Lifelong.
- **Remission:** none.
- **Stages and natural history data:** not available.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Heterozygous carriers are unaffected (inferred from pedigrees).
- **Penetrance:** appears complete for biallelic null or severe alleles.
- **Expressivity:** variable across alleles, ranging from total NCRNA blindness to optic nerve hypoplasia with foveal hypoplasia (PMIDs 21441919, 31696227).
- **Anticipation and mosaicism:** not reported.
- **Founder effects:**
  - Iranian Kurdish NCRNA enhancer deletion, affecting about 1% of villagers in North Khorasan (PMID 21441919; founder haplotype in PMID 10817658).
  - Pakistani consanguineous families (PMIDs 22645276, 22068589, 28192794, 40881441).
- **Other populations:** Japanese patients (PMIDs 26933893, 35389970). An Egyptian microphthalmia/anophthalmia cohort included an ATOH7 family (PMID 41953648).
- **Prevalence:** global prevalence is unknown and very rare (fewer than about 15 families published). The only quantitative figure is the roughly 1% local prevalence in the Kurdish founder population.
- **Carrier frequency and sex ratio:** carrier frequency was not retrieved. No sex bias is expected or reported.

---

## 10. Diagnostics

- **Clinical examination:** dilated fundus examination; leukocoria assessment; B-scan ultrasound showing a stalk from the optic disc to the lens or retinal detachment. Fluorescein angiography shows FEVR-like peripheral vascular anomalies (PMID 35389970).
- **Imaging:** MRI of the orbits and brain to document optic nerve and chiasm hypoplasia or aplasia (PMID 35389970).
- **Electrophysiology:** ERG and VEP are expected to be reduced or absent. No ATOH7-specific data were retrieved.
- **Laboratory biomarkers:** none.
- **Genetic testing:**
  - Inherited retinal disease or vitreoretinopathy panels that include ATOH7. ATOH7 is green on Genomics England panels 307 and 509.
  - Exome or genome sequencing. WGS or targeted analysis is needed to detect the **non-coding upstream enhancer deletion**, which a standard exome will miss.
  - Autozygosity mapping in consanguineous families (PMIDs 22068589, 28192794).
  - Copy-number analysis is relevant because ONH/ONA phenocopies include CNTN4 duplication and OTX2 deletion (PMID 22645276).
- **Differential diagnosis:**
  - Sporadic unilateral PHPV/PFV.
  - FEVR and NCRNA from LRP5, TSPAN12, NDP or FZD4 variants (PMID 28192794).
  - Norrie disease (NDP).
  - Retinopathy of prematurity and syndromic vitreoretinopathies that mimic it, such as LRRC32 or DOCK6 (PMID 43169993).
  - Retinoblastoma (leukocoria).
  - Septo-optic dysplasia and other causes of optic nerve hypoplasia (e.g., OTX2).
- **Screening:** there is no newborn screening. Cascade carrier testing applies to consanguineous kindreds.

---

## 11. Outcome and prognosis

- **Survival:** no known effect on survival. The disease is non-syndromic.
- **Morbidity:** lifelong severe or total visual impairment. Secondary complications typical of PHPV include retinal detachment, glaucoma and phthisis. Enucleation is sometimes needed: one infant PHPV case with complete detachment was managed by enucleation (PMID 41376732), but that case was not genotyped.
- **Prognostic factors:** genotype. Null and basic-domain alleles cause NCRNA or blindness, while some missense alleles cause milder optic nerve hypoplasia (inferred from PMIDs 21441919, 31696227). Visual potential is limited by optic nerve aplasia regardless of surgery (inference).
- **Quality-of-life and disability data:** none found.

---

## 12. Treatment

- **No disease-modifying pharmacotherapy or gene therapy exists.** No ATOH7 clinical trials were found.
- **Surgery (supportive or cosmetic; applies to PHPV/PFV generally, not ATOH7-specific):**
  - Lensectomy and vitrectomy, NCIT:C50837 (Vitrectomy).
  - Enucleation for a painful blind eye, NCIT:C48601 (Enucleation).
  - In a retrospective series of 51 PFV eyes, surgery was associated with greater axial length growth (PMID 36982910; abstract summary).
  - In ATOH7 disease, the visual benefit is constrained by optic nerve aplasia.
- **Supportive care:** low-vision services, blind rehabilitation and educational support. Melatonin-agonist management of circadian disruption is speculative; the only related report is a case of optic nerve hypoplasia of unstated genotype treated with tasimelteon (PMID 38033548).
- **Experimental:**
  - RGC replacement and regeneration strategies are under preclinical review (PMID 42228681).
  - AAV-delivered proneural factors can generate neurons from Müller glia (PMID 40050705).
  - Neither is tested in ATOH7 disease. ATOH7-knockout organoids provide a platform for testing (PMID 38994994).
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 25% per pregnancy for carrier parents.
- **Reproductive and population options:**
  - Carrier testing in consanguineous or founder communities, e.g., testing for the Kurdish enhancer deletion (PMID 21441919).
  - Prenatal or preimplantation diagnosis once familial variants are known (standard practice; no ATOH7-specific report found).
- **Tertiary prevention:** monitoring for glaucoma or retinal detachment, and timely management of complications.
- **Vaccines and public health measures:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring ATOH7 disease in domestic animals was found. OMIA was not queried successfully.
- **Orthologs:** mouse Atoh7/Math5 (NCBITaxon:10090 (Mus musculus)) and zebrafish atoh7/ath5, the *lakritz* mutant (NCBITaxon:7955 (Danio rerio)). The human gene is in NCBITaxon:9606 (Homo sapiens).
- **Conservation:** ATOH7 is a homolog of Drosophila *atonal*, which is required for R8 photoreceptor formation (PMID 11493566). The human shadow enhancer is active in zebrafish (PMID 21441919). Zoonotic transmission is not applicable.

---

## 15. Model organisms

| Model | Phenotype | Fit to human disease | PMID |
|---|---|---|---|
| Math5/Atoh7−/− mouse (targeted knockout) | *"Math5 mutant mice are fully viable, yet lack RGCs and optic nerves."* Cones increase (RGC-to-cone fate switch). | Recapitulates optic nerve aplasia | 11493566 |
| Math5 deletion mouse (Wang) | *"Targeted deletion of math5 blocks the initial differentiation of 80% of RGCs"*; Brn3b lost; amacrine cells increase | RGC agenesis | 11156601 |
| Math5−/− vasculature studies | About 95% RGC loss; *"The primary retinal vessels did not develop post-natally"*; hyaloid vessels invade the retina; Müller glia and inner limiting membrane defects | Recapitulates PFV/PHPV-like persistent hyaloid vasculature | 22200487, 22645276 |
| Atoh7 mutant mouse astrocytes | Astrocytes fail to colonize the peripheral retina | Explains the vascular defect | 28722174 |
| Shadow enhancer deletion mouse; SE-del/KO trans-heterozygotes | SE-del: about fivefold less mRNA but optic nerves preserved. Trans-heterozygotes: thin optic nerves. | Models the NCRNA allele; shows species differences in enhancer redundancy | 32817515 |
| Atoh7 cis-regulatory module deletion mouse | RGC deficiency, optic nerve hypoplasia, retinal vascular abnormalities, Robo3 derepression | Models the non-coding human deletion | 38823017 |
| Zebrafish *lakritz* (ath5) | Earliest RGCs absent; excess amacrine, bipolar and Müller cells | RGC agenesis | 11430806 |
| Adult atoh7 zebrafish | No RGCs, nerve fiber layer or optic nerve; fully blind; smaller optic tectum; darker pigmentation; shorter body | Long-term blindness model | 39565303 |
| Human iPSC ATOH7-KO retinal organoids | Fewer RGCs, no axon sprouting, 469 dysregulated targets | Human cellular model | 38994994 |

**Limitations of the models:**
- Mouse knockouts have grossly normal eyes apart from the optic nerve and vasculature. The severe human retinal nonattachment and anterior segment features are only partly modeled.
- Mouse enhancer redundancy differs from human (PMID 32817515).

**Resources:** MGI (Atoh7 alleles) and ZFIN (*lakritz*) were not queried directly.

---

### Gaps
- No ClinVar, gnomAD or Orphanet data, no ICD or MeSH codes, and no quality-of-life or natural-history data could be retrieved.
- The Kondo 2016 letter (PMID 26933893) has no abstract, so its variant details are unverified.

### Key sources
PMIDs 22645276, 21441919, 22068589, 26933893, 28192794, 31696227, 32817515, 35162975, 35389970, 38823017, 38994994, 39565303, 40881441, 11493566, 11156601, 11430806, 22200487, 28722174, 10817658. Web pages:
- [MedGen 370100](https://www.ncbi.nlm.nih.gov/medgen/370100)
- [KEGG H02112](https://www.kegg.jp/entry/H02112)
- [PanelApp ATOH7](https://panelapp.genomicsengland.co.uk/panels/509/gene/ATOH7)
- [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/node/1918)
- [NCBI Gene 220202](https://www.ncbi.nlm.nih.gov/gene/220202)
- Europe PMC REST API and EBI OLS4, used for abstracts and ontology terms

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 14 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40050705` (1 mention) - AAV-mediated expression of proneural factors stimulates neurogenesis from adult Müller glia in vivo.
  - shared terms: retinal

Weighed against this report's own most characteristic terms: `atoh7`, `retinal`, `nerve`, `optic`, `phpv`, `deletion`, `hypoplasia`, `disease`, `ncrna`, `enhancer`, `primary`, `gene`, `aplasia`, `abstract`, `familie`, `hyaloid`, `detachment`, `vascular`, `persistent`, `loss`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

35 of 36 terms resolved to a current term; the rest could not be looked up either way.