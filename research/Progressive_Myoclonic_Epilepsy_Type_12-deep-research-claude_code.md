---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T08:18:19.378240'
end_time: '2026-12-23T08:25:10.030837'
duration_seconds: 410.65
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Progressive Myoclonic Epilepsy Type 12
  mondo_id: MONDO:0030936
  category: Mendelian
  causal_genes: SLC7A6OS
  omim_id: OMIM:619191
  synonyms: EPM12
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
  web_search_requests: 2
  num_turns: 14
  total_cost_usd: 1.1447336300000002
  session_id: c6f60f06-24ff-4cd6-8ae9-29bd14eb3aae
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 112
  retrieval_calls: 110
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 57
  labels_matching: 57
  not_configured: 3
  not_configured_terms:
  - OMIM:619191
  - ECO:0000250
  - MGI:1916951
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Progressive Myoclonic Epilepsy Type 12
- **MONDO ID:** MONDO:0030936 (if available)
- **Causal gene(s):** SLC7A6OS
- **OMIM:** OMIM:619191
- **Synonyms:** EPM12
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Progressive Myoclonic Epilepsy Type 12** covering all of the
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

Found the core papers (Mazzola 2021, PMID 33085104; Grinton 2026, PMID 42757560; zebrafish model, PMID 25803583). Next I'm pulling the OMIM, MONDO and HPO records, and abstract quotes.

# Progressive Myoclonic Epilepsy Type 12 (EPM12; SLC7A6OS-related progressive myoclonus epilepsy): research report

**How I read the request.** This report covers the disease identified by MONDO:0030936 (epilepsy, progressive myoclonic, 12) / OMIM:619191. Its causal gene is **SLC7A6OS** (HGNC:25807, "solute carrier family 7 member 6 opposite strand", 16q22.1). The gene is also called **IWR1**, after its yeast orthologue Iwr1, which carries RNA polymerase II into the nucleus. I followed these identifiers throughout. No other gene is involved under this disease number.

**Limits of the evidence (please read first).**
- Only **two peer-reviewed human papers** describe this disease:
  - Mazzola et al. 2021 (PMID 33085104), the gene discovery paper.
  - Grinton et al. 2026 (PMID 42757560), which dates the founder variant.
- One conference abstract adds a seventh patient (American Epilepsy Society [AES] 2023).
- I could not open the full texts of either paper (Wiley returned 403; neither paper is in PMC). OMIM, Orphanet, NCBI Gene and ZFIN also blocked automated access.
- Clinical detail therefore comes from four places: the paper abstracts, the HPO annotation table for OMIM:619191 (frequencies cited to PMID 33085104), the MedGen definition (which is derived from OMIM), and the AES abstract.
- Where a section cannot be supported, it says so.

---

## 1. Disease information

**Overview.** EPM12 is a very rare autosomal recessive progressive myoclonus epilepsy (PME) caused by biallelic loss-of-function variants in *SLC7A6OS*.
- MedGen (OMIM-derived) describes it as an "autosomal recessive neurologic disorder characterized by onset of tonic-clonic seizures and/or myoclonus in the second decade of life." The same definition lists:
  - cerebellar ataxia;
  - progressive cerebral and cerebellar atrophy on imaging;
  - eventual wheelchair dependence in most patients;
  - variable mild cognitive dysfunction or psychiatric features (depression, anxiety).
  - Source: [MedGen 1778162](https://www.ncbi.nlm.nih.gov/medgen/1778162).
- Discovery paper abstract (PMID 33085104): *"Our results suggest that biallelic loss-of-function variants in SLC7A6OS are a novel genetic cause of progressive myoclonus epilepsy."*

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0030936 (epilepsy, progressive myoclonic, 12) | OLS4 |
| OMIM (disease) | 619191 | MedGen; HPO/JAX |
| OMIM (gene) | 619192 | HGNC |
| MedGen / UMLS | 1778162 / C5543069 | MedGen |
| GARD | 25665 | MedGen |
| Orphanet | No disease-specific ORPHA code confirmed. MedGen lists none, and orpha.net blocked access. | — |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. Generic PME and epilepsy codes would apply, but I did not verify specific codes. | — |

**Synonyms:** EPM12; Epilepsy, progressive myoclonic, 12; SLC7A6OS-related PME; SLC7A6OS-PME (term used by Grinton 2026).

**Data provenance.** All data come from published case-level reports aggregated into disease-level resources (OMIM, HPO, MedGen). No EHR or registry cohort exists.

---

## 2. Etiology

- **Causal factor.** The disease is purely genetic: biallelic (homozygous) loss-of-function variants in *SLC7A6OS*.
  - PMID 33085104: *"Affected individuals from both families shared a rare, homozygous c.191A > G variant affecting a splice site in SLC7A6OS."*
- **Genetic risk factors.**
  - The recurrent founder allele NM_032178.3:c.191A>G is the only well-established causal variant. Details are in §4.
  - Being from a family descended from the ancestral haplotype is effectively a risk factor. Known carriers trace back to the eastern Mediterranean, Iberia and Puerto Rico (PMID 42757560).
- **Environmental risk factors.** None are known to cause the disease. Reported triggers that worsen symptoms (single case, AES 2023 abstract):
  - myoclonus worsened after pregnancy at age 20;
  - the patient named menstruation as a seizure trigger.
- **Protective factors and modifier genes.** None reported. One sequenced patient also carried a heterozygous *NPRL3* variant of uncertain significance, NM_001077350.3:c.1516A>T (p.Asn506Tyr). The authors judged it "likely incidental" (AES 2023).
- **Gene–environment interactions.** No data. CTD has no relevant curated interactions that I could find.

---

## 3. Phenotypes

The frequencies below come from the HPO annotation of OMIM:619191, which cites the 6 patients in PMID 33085104 ([JAX HPO API](https://ontology.jax.org/api/network/annotation/OMIM:619191)).

| Phenotype | HPO term | Frequency | Type | Notes |
|---|---|---|---|---|
| Myoclonus | HP:0001336 (Myoclonus) | 6/6 | Sign | Progressive; becomes multiple daily jerks of upper and lower limbs (AES case) |
| Ataxia | HP:0001251 (Ataxia) | 6/6 | Sign | Cerebellar ataxia (MedGen) |
| Gait disturbance | HP:0001288 (Gait disturbance) | 6/6 | Sign | Leads to wheelchair use; about two-thirds use a wheelchair before age 30 (AES summary of Mazzola) |
| Bilateral tonic-clonic seizures | HP:0002069 (Bilateral tonic-clonic seizure) | 5/6 | Sign | Usually the first symptom, starting at ages 11–21; often occur during sleep |
| Dysarthria | HP:0001260 (Dysarthria) | 4/6 | Sign | |
| Mental deterioration | HP:0001268 (Mental deterioration) | 3/6 | Cognitive | Mild cognitive dysfunction (MedGen) |
| Dysmetria | HP:0001310 (Dysmetria) | 3/6 | Sign | |
| Depression | HP:0000716 (Depression) | 2/6 | Behavioral | |
| Anxiety | HP:0000739 (Anxiety) | 1/6 | Behavioral | |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | 1/6 | Behavioral | |
| Juvenile onset | HP:0003621 (Juvenile onset) | 4/6 | Onset | |
| Young adult onset | HP:0011462 (Young adult onset) | 2/6 | Onset | |
| Autosomal recessive | HP:0000007 (Autosomal recessive inheritance) | — | Inheritance | |

**Other features, with suggested terms (frequency unknown):**
- Cerebellar atrophy: HP:0001272 (Cerebellar atrophy). Cerebral atrophy: HP:0002059 (Cerebral atrophy). Both described as progressive (MedGen).
- Myoclonic seizures: HP:0032794 (Myoclonic seizure). Action myoclonus: HP:0034360 (Action myoclonus) — this is a suggested term typical of PME; the EPM12 sources do not say "action" explicitly.
- EEG with generalized polyspike-and-wave discharges (AES case). Closest verified terms: HP:0012001 (EEG with generalized polyspikes) or HP:0002392 (EEG with polyspike wave complexes).
- Learning disability (AES case). The closest verified term is HP:0001256 (Mild intellectual disability). Use this with caution.
- Photosensitivity: I found no EPM12 data. Testing is suggested because many PMEs are photosensitive; the relevant term would be HP:0020216 (Visually-induced seizure).

**Severity and course.** Severe and progressive.
- Seizures in the AES case were refractory to 7 antiseizure medications (ASMs).
- Loss of independent walking is the main driver of reduced quality of life.
- No formal quality-of-life studies (EQ-5D, SF-36) exist.

---

## 4. Genetic and molecular information

**Gene: SLC7A6OS**
- HGNC:25807; Entrez 84138; Ensembl ENSG00000103061; UniProt Q96CW6 (309 aa); MANE Select NM_032178.3 / ENST00000263997.11; OMIM 619192; chromosome 16q22.1.
- Aliases: FLJ13291, Iwr1 ([HGNC](https://rest.genenames.org/fetch/symbol/SLC7A6OS)).
- UniProt Q96CW6 names the protein "Probable RNA polymerase II nuclear localization protein SLC7A6OS".
  - Function: "Directs RNA polymerase II nuclear import" (ECO:0000250, i.e. inferred by similarity).
  - Location: cytoplasm and nucleus.
  - Family: "Belongs to the IWR1/SLC7A6OS family."

**Pathogenic variant: NM_032178.3:c.191A>G**
- Protein notation: p.Gln64Arg (CAG→CGG), but the main effect is on splicing.
- rs190706099; GRCh38 NC_000016.10:g.68310736T>C; ClinVar VCV000973432.
- **ClinVar classification:** "Conflicting classifications of pathogenicity" (criteria provided; last evaluated 2024-03-22). Submissions:
  - Likely pathogenic (single submitter; generalized myoclonic seizure);
  - Pathogenic (literature only; EPM12, PMID 33085104);
  - Uncertain significance (single submitter).
- **Variant type:** exonic single-nucleotide change that disrupts a splice site.
  - PMID 33085104: *"Analysis of cDNA from lymphoblastoid cells demonstrated partial splice site abolition and the creation of an abnormal isoform. Quantitative reverse transcriptase polymerase chain reaction and Western blot showed a marked reduction of protein expression."*
  - The AES abstract summarizes the reduction as about 50% in transcript and protein.
- **Functional consequence:** partial (hypomorphic) loss of function.
- **Origin:** germline, homozygous.
- **Population allele frequency** (calculated from dbSNP allele counts):

  | Source | Alt alleles / total | Frequency |
  |---|---|---|
  | gnomAD genomes v4 | 10/149,278 | ≈6.7×10⁻⁵ |
  | TOPMed | 15/264,690 | ≈5.7×10⁻⁵ |
  | 1000 Genomes 30× | 3/6,404 | ≈4.7×10⁻⁴ |

  The higher 1000 Genomes figure probably reflects admixed American samples, which fits the Puerto Rican founder. This is an inference; I did not verify which populations carry the allele.
- **Founder haplotype.**
  - PMID 33085104: *"Haplotype analysis identified a ~0.85cM shared genomic region on chromosome 16q encompassing the c.191A > G variant, consistent with a distant ancestor common to both families."*
  - PMID 42757560: *"Shared haplotypes suggest all five families inherited the SLC7A6OS variant from a common ancestor about 1100 years ago."*
- **Other variants.** ClinVar lists about 50 *SLC7A6OS* VUS (for example c.596A>G p.Asp199Gly and c.317T>C p.Leu106Pro). In the records read, none is classified P/LP and none is linked to EPM12. The P/LP ClinVar entries overlapping the gene are large 16q copy-number variants; they are not EPM12 alleles.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported for EPM12.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Reported aggravating factors are pregnancy and menses, from a single case (AES 2023). This is not applicable as an etiological factor.

---

## 6. Mechanism and pathophysiology

**Causal chain** (demonstrated = shown in human cells or tissue; inferred = extrapolated from yeast or zebrafish, or not tested):

1. A homozygous *SLC7A6OS* c.191A>G change disrupts the normal splice site. This **results in** partial loss of correct splicing and an abnormal transcript isoform. *(Demonstrated in patient lymphoblastoid cells; PMID 33085104.)*
2. Aberrant splicing **leads to** markedly reduced SLC7A6OS mRNA and protein, roughly 50%. *(Demonstrated by qRT-PCR and Western blot; PMID 33085104.)*
3. Less SLC7A6OS/IWR1 **is expected to impair** RNA polymerase II nuclear import. *(Inferred.)* The basis is yeast: *"Pol II nuclear import requires the protein Iwr1"*, and *"Iwr1 function is Pol II specific, transcription independent, and apparently conserved from yeast to human"* (Czeko et al. 2011, PMID 21504834). The UniProt function annotation for the human protein is also by similarity only.
4. Less nuclear Pol II **is predicted to** disturb transcription of genes needed by neurons. *(Inferred.)* In zebrafish, knockdown changed expression of the CNS genes *pax2a* and *neurod* (PMID 25803583).
   - **Branch (developmental):** zebrafish morphants show CNS defects and immotility, which mRNA injection rescues (PMID 25803583). This suggests a developmental role in the nervous system. Human patients, however, develop normally before adolescence (AES case: walked at an appropriate age).
   - **Branch (degenerative):** in humans the partial loss of function probably allows normal development, followed by progressive neuronal dysfunction or loss, which shows as cerebral and cerebellar atrophy. *(Inferred from imaging; no neuropathology is available.)*
5. Cortical and cerebellar neuronal dysfunction **results in** cortical hyperexcitability (myoclonus, generalized tonic-clonic seizures, generalized polyspike-wave EEG) and cerebellar signs (ataxia, dysarthria, dysmetria). This progresses to wheelchair dependence and mild cognitive decline. *(The clinical correlation is demonstrated; the cellular link is inferred.)*

**By category**
- **Molecular pathway:** RNA polymerase II biogenesis and nuclear import. The pathway involves karyopherin α: Iwr1 *"uses an N-terminal bipartite nuclear localization signal"* (PMID 21504834). No KEGG or Reactome pathway is specific to SLC7A6OS.
- **Protein dysfunction:** reduced amount of protein (hypomorph). The p.Gln64Arg missense effect on any residual normally spliced protein has not been characterized.
- **Immune, metabolic, lysosomal-storage or oxidative mechanisms:** none reported. Skin or muscle biopsy findings, if any, were not retrievable.
- **Molecular profiling (omics, single-cell, CRISPR screens):** none published for EPM12.

**Suggested GO terms**
- GO:0006606 (protein import into nucleus)
- GO:0006366 (transcription by RNA polymerase II)
- GO:0005665 (RNA polymerase II, core complex)
- GO:0007417 (central nervous system development), from the zebrafish data
- GO:0005634 (nucleus); GO:0005737 (cytoplasm)

**Suggested CL terms** (inferred from the clinical phenotype, not shown experimentally):
- CL:0000540 (neuron)
- CL:0000121 (Purkinje cell)
- CL:0001031 (cerebellar granule cell)
- CL:0008031 (cortical interneuron); CL:0000617 (GABAergic neuron)

---

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0000955 (brain), within UBERON:0001017 (central nervous system). Body system: nervous.
- **Regions:** UBERON:0002037 (cerebellum), which accounts for ataxia and atrophy, and UBERON:0000956 (cerebral cortex), which accounts for myoclonus and seizures. Both show progressive atrophy (MedGen).
- **Secondary involvement:** musculoskeletal effects of immobility. These are not documented; I list them only as an expected consequence.
- **Subcellular:** GO:0005737 (cytoplasm) and GO:0005634 (nucleus), where SLC7A6OS is predicted to shuttle (UniProt, by similarity).
- **Lateralization:** generalized and bilateral (bilateral tonic-clonic seizures; generalized EEG discharges).

---

## 8. Temporal development

- **Onset:** second decade of life (MedGen). Bilateral tonic-clonic seizures begin at ages 11–21 (AES summary of Mazzola). HPO: juvenile onset in 4/6 patients, young adult onset in 2/6. Development before onset appears normal (AES case: normal walking milestones).
- **Pattern:** insidious, chronic and progressive. Generalized tonic-clonic seizures come first, and myoclonus becomes the dominant symptom over time (AES summary).
- **Stages (informal):**
  1. Adolescent onset of generalized tonic-clonic seizures;
  2. Increasing myoclonus and ataxia;
  3. Loss of walking, with wheelchair dependence usually before age 30 (about two-thirds of patients);
  4. Variable mild cognitive decline.
- **Remission:** none reported.
- **Duration:** lifelong. Patients are reported surviving into their 30s (AES case, age 34, wheelchair-dependent for 10 years).

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007).
- **Prevalence and incidence:** unknown. Only about 7–8 families have been reported: 2 families with 6 patients (Mazzola 2021); a total of 5 families (Grinton 2026, which adds 3 US probands); and the AES 2023 case. The AES case could overlap with the US probands — I could not verify this.
- **Founder effect:** strong. PMID 42757560: *"The c.191A>G variant, first discovered in two families from Türkiye and Portugal,"* was later found in US probands of Puerto Rican ancestry. Dating estimates *"were consistent with migration patterns between the eastern Mediterranean,"* Iberia and Puerto Rico.
- **Penetrance and expressivity:** homozygotes appear fully penetrant for PME. Expressivity varies (cognitive and psychiatric features range from 1/6 to 3/6).
- **Consanguinity, anticipation, germline mosaicism:** details not retrievable. Anticipation is not expected for this kind of variant.
- **Carrier frequency:** the gnomAD v4 genomes allele frequency of about 6.7×10⁻⁵ implies roughly 1 in 7,500 carriers worldwide (my calculation, assuming Hardy–Weinberg). The rate is probably higher in Puerto Rican and Iberian/Turkish founder populations, but this has not been measured.
- **Sex ratio:** not reported. Females are among the cases.

---

## 10. Diagnostics

- **Genetic testing (definitive).**
  - Exome sequencing found the variant in the discovery families: *"Exome sequencing was performed in 2 unrelated families with progressive myoclonus epilepsy"* (PMID 33085104). Genome sequencing found it in the AES case.
  - Suggested NCIT terms: NCIT:C101295 (Whole Exome Sequencing); NCIT:C101294 (Whole Genome Sequencing).
  - PME gene panels should include *SLC7A6OS*. The variant sits near an exon boundary and acts on splicing, so splice-aware interpretation matters.
  - Targeted testing for c.191A>G is reasonable in PME patients of Puerto Rican, Portuguese or Turkish ancestry.
  - Repeat-expansion testing is relevant only for the differential diagnosis (see below); it does not detect EPM12.
- **Functional confirmation:** RNA analysis (cDNA from lymphoblastoid cells or blood) and Western blot showing loss of the normal isoform (PMID 33085104).
- **EEG:** video EEG showing myoclonic jerks and bilateral clonic seizures with generalized polyspike-and-wave discharges (AES case).
- **MRI:** progressive cerebral and cerebellar atrophy (MedGen).
- **Biochemical biomarkers:** none known.
- **Differential diagnosis:**
  - Other PMEs:
    - Unverricht–Lundborg disease (*CSTB*; diagnosed by repeat-expansion testing);
    - Lafora disease (*EPM2A* / *NHLRC1*; inclusion bodies on biopsy);
    - neuronal ceroid lipofuscinoses;
    - MERRF;
    - sialidosis;
    - DRPLA;
    - other EPM types.
  - Juvenile myoclonic epilepsy: an early EPM12 misdiagnosis, as in the conference case summarized in search results.
  - A CGG repeat expansion in *CSNK1E* was recently reported to cause PME (PMID 40751262).
- **Screening:** no newborn screening exists. Cascade carrier testing is possible in affected families.

---

## 11. Outcome and prognosis

- **Survival and mortality:** no data. Patients are reported alive into their 30s.
- **Morbidity:** progressive motor disability, with wheelchair use before age 30 in about two-thirds of patients. Seizures are refractory to drugs. Some patients have mild cognitive decline and psychiatric comorbidity.
- **Recovery:** none expected.
- **Prognostic factors and biomarkers:** none identified.

---

## 12. Treatment

- **No disease-specific therapy exists.** Treatment is symptomatic with ASMs.
- **Drugs tried in the AES case:** valproate, levetiracetam, lacosamide, clobazam, topiramate, cannabidiol and cenobamate. Outcome: seizures *"were refractory to various ASM."*
- **Options extrapolated from Unverricht–Lundborg disease,** suggested by the AES abstract authors: ketogenic diet, ropinirole, intravenous immunoglobulin (IVIg), and other ASMs.
- **Suggested NCIT and CHEBI terms:**
  - NCIT:C264 (Anticonvulsant Agent)
  - NCIT:C29536 (Valproic Acid) / CHEBI:39867 (valproic acid)
  - NCIT:C47581 (Levetiracetam) / CHEBI:6437 (levetiracetam)
  - NCIT:C28935 (Clonazepam) / CHEBI:3756 (clonazepam)
  - NCIT:C75029 (Perampanel) / CHEBI:71013 (perampanel)
  - NCIT:C65270 (Brivaracetam)
  - NCIT:C174837 (Cenobamate)
  - CHEBI:32010 (Piracetam)
  - NCIT:C173168 (Ketogenic Diet)
  - NCIT:C15302 (Physical Therapy)
  - Clonazepam, perampanel, brivaracetam and piracetam are general PME-class antimyoclonic options; I found no EPM12-specific evidence for them.
- **Drugs to avoid (general PME practice, not EPM12-specific evidence):** sodium-channel blockers that can worsen myoclonus.
- **Pharmacogenomics, gene therapy, ASOs, cell therapy:** none reported for SLC7A6OS. The hypomorphic splice mechanism makes splice-correcting antisense oligonucleotides conceivable, but this has not been tested.
- **Clinical trials:** ClinicalTrials.gov lists no EPM12 trials. Related PME trials:
  - NCT00368251 and NCT00357669: brivaracetam in Unverricht–Lundborg disease, Phase 3, completed.
  - NCT00639119: ropinirole, Phase 2.
  - NCT03351569: IVIG in Unverricht–Lundborg disease.
  - NCT06593951: EPM1 natural history registry.
- **Supportive care:** physiotherapy, mobility aids, and psychiatric support for depression and anxiety.

---

## 13. Prevention

- **Primary prevention:** none beyond reproductive genetic options.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)): the recurrence risk is 25% per pregnancy for carrier parents. Carrier testing of relatives, prenatal diagnosis and preimplantation genetic testing can be offered once both familial variants are known.
- **Targeted carrier screening:** could be considered in founder populations (Puerto Rico, Portugal, Türkiye). This is an inference from PMID 42757560 and is not a published recommendation.
- **Tertiary prevention:** seizure control, fall prevention, and avoiding triggers (possibly menses and pregnancy, based on a single case).
- **Vaccination and public-health measures:** not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** none found. The OMIA search was inconclusive because the result list was truncated.
- **Orthologues:**
  - Mouse *Slc7a6os*: MGI:1916951, NCBI Gene 66432, in NCBITaxon:10090 (Mus musculus).
  - Zebrafish *slc7a6os*: ZDB-GENE-041114-32 (ZFIN ID as cross-referenced by MGI, not checked on ZFIN), in NCBITaxon:7955 (Danio rerio).
  - Yeast *IWR1*: in NCBITaxon:4932 (Saccharomyces cerevisiae).
- **Conservation:** the zebrafish protein is 326 aa with 46% identity to the human protein and 14% to yeast Iwr1 (PMID 25803583). Yeast Iwr1 *"specifically binds RNA pol II, interacts with the basal transcription machinery"* (PMID 25803583).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

- **Zebrafish morpholino knockdown** (PMID 25803583; in vivo):
  - *"Zebrafish slc7a6os is a maternal gene that is expressed throughout development"*, most prominently in the CNS.
  - Splice-blocking morphants show CNS defects at 24 hpf and are immotile at 28 hpf.
  - Expression of *pax2a* and *neurod* is altered.
  - *"The co-injection of embryos with synthetic slc7a6os mRNA, rescues the morphant phenotype."*
  - Limitations: transient knockdown with severe early developmental effects; seizures and myoclonus were not assessed.
- **Mouse** ([MGI](https://www.informatics.jax.org/marker/MGI:1916951), [IMPC](https://www.mousephenotype.org/data/genes/MGI:1916951)):
  - 9 alleles exist (2 targeted, 4 gene-trap, 3 endonuclease-mediated).
  - The IMPC knockout shows significant impact only in "Mortality/aging". The specific term (for example lethality) could not be read. 14 other physiological systems showed no significant impact.
  - No mouse model of a hypomorphic EPM12 allele has been reported.
- **Yeast:** *iwr1* mutants define the Pol II nuclear import mechanism (PMID 21504834). They are a mechanistic model, not a disease model.
- **Cellular:** patient lymphoblastoid cell lines (PMID 33085104). No iPSC or organoid models have been reported.
- **Research gaps:** neuronal (iPSC-derived) models, a hypomorphic knock-in mouse, and direct evidence that the patient variant impairs Pol II nuclear import in human cells.

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 33085104 | Mazzola L, et al. Progressive Myoclonus Epilepsy Caused by a Homozygous Splicing Variant of SLC7A6OS. *Ann Neurol* 2021;89(2):402–407. doi:10.1002/ana.25941 | Human genetic, in vitro (lymphoblastoid cells) |
| 42757560 | Grinton BE, et al. SLC7A6OS Founder Mutation: A Rare Cause of Progressive Myoclonus Epilepsy Dated to 1100 Years Ago. *Mov Disord* 2026 (epub Sep 18). doi:10.1002/mds.70516 | Human genetic and clinical |
| 25803583 | Benini A, et al. slc7a6os gene plays a critical role in defined areas of the developing CNS in zebrafish. *PLoS One* 2015;10(3):e0119696 | Model organism |
| 21504834 | Czeko E, et al. Iwr1 directs RNA polymerase II nuclear import. *Mol Cell* 2011;42(2):261–266. doi:10.1016/j.molcel.2011.02.033 | Yeast, biochemical |
| 40751262 | CGG repeat expansion in CSNK1E associated with PME. *Mov Disord* 2025 | Differential diagnosis |
| — | Abrams A, Skinner H, Dasouki M. Progressive Myoclonic Epilepsy Type 12 (AES 2023 abstract 1.443) — [aesnet.org](https://aesnet.org/abstractslisting/progressive-myoclonic-epilepsy-type-12) | Human case report (not peer-reviewed) |

**Databases used:** [MedGen 1778162](https://www.ncbi.nlm.nih.gov/medgen/1778162); [HPO annotations for OMIM:619191](https://ontology.jax.org/api/network/annotation/OMIM:619191); [HGNC SLC7A6OS](https://rest.genenames.org/fetch/symbol/SLC7A6OS); UniProt Q96CW6; ClinVar VCV000973432; dbSNP rs190706099; [MGI](https://www.informatics.jax.org/marker/MGI:1916951); [IMPC](https://www.mousephenotype.org/data/genes/MGI:1916951); ClinicalTrials.gov; EBI OLS4 for all ontology IDs.

**Sources not retrievable:** OMIM entries 619191 and 619192, Orphanet, NCBI Gene 84138 and ZFIN (all blocked), and the full texts of Mazzola 2021 and Grinton 2026. Because of this, the following are missing from this report: per-patient ages, family consanguinity status, detailed EEG and MRI descriptions, photosensitivity, biopsy results, the drug-response tables in the primary papers, and the refined phenotype in Grinton 2026.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 57 |
| Terms named correctly | 57 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619191` (7 mentions), reported as "frequencies cited to PMID 33085104"
- `ECO:0000250` (1 mention)
- `MGI:1916951` (7 mentions)

57 of 61 terms resolved to a current term; the rest could not be looked up either way.