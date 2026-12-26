---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:28:46.487107'
end_time: '2026-12-24T00:35:11.596328'
duration_seconds: 385.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ALG10-congenital disorder of glycosylation
  mondo_id: MONDO:0100589
  category: Mendelian
  causal_genes: ALG10
  omim_id: not recorded
  synonyms: ALG10-CDG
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
  web_search_requests: 7
  num_turns: 21
  total_cost_usd: 1.480428935
  session_id: 44050a53-6367-4c4f-918a-b98a3d7e1606
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 52
  retrieval_calls: 48
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 16
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 13
  not_configured: 1
  not_configured_terms:
  - NC_000012.12:34
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ALG10-congenital disorder of glycosylation
- **MONDO ID:** MONDO:0100589 (if available)
- **Causal gene(s):** ALG10
- **OMIM:** not recorded
- **Synonyms:** ALG10-CDG
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ALG10-congenital disorder of glycosylation** covering all of the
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

I have the two key primary sources. Let me retrieve their content and the ontology terms.

The web search gave specific details (variant, patient) that I must verify against the paper itself. Let me fetch the open-access copy.

# Research Report: ALG10-Congenital Disorder of Glycosylation (ALG10-CDG)

**MONDO:0100589 (ALG10-congenital disorder of glycosylation) · Causal gene: ALG10 (HGNC:23162)**

## Interpretation note and overall evidence caveat

This report concerns the disease catalogued as `MONDO:0100589 (ALG10-congenital disorder of glycosylation)`, whose sole causal gene is **ALG10** (`HGNC:23162`), encoding the endoplasmic-reticulum α-1,2-glucosyltransferase that adds the terminal (third) glucose to the dolichol-linked oligosaccharide precursor of N-linked glycosylation. Do **not** confuse this with the gene's alias **KCR1**/cardiac literature (hERG/Long-QT modulation) or with the paralog **ALG10B** (`HGNC:31088`), which are discussed only where relevant.

**ALG10-CDG is one of the most thinly documented entities in the CDG family.** As of this search, essentially two primary human reports exist: (1) a single proband within a progressive-myoclonus-epilepsy (PME) cohort (Courage et al., *Am J Hum Genet* 2021; PMID 33798445; PMC8059372), and (2) a 2024 medRxiv preprint (Gill et al.; DOI 10.1101/2024.12.11.24318624) describing one additional subject plus model-organism work. There is no GeneReviews chapter, no established OMIM phenotype MIM, no Orphanet prevalence, and no treatment literature specific to this gene. A striking point made in the 2024 preprint is that **"to date, no CDG has been described for ALG10"** — i.e., the disease status of ALG10 remains provisional/candidate.

**Retrieval limitation (important for provenance):** The primary full texts (PMC, ScienceDirect, medRxiv, NCBI Gene HTML) were blocked in this session by bot-gates or proxy refusals. I verified **identifiers and metadata directly** via the Europe PMC and NCBI E-utilities and EBI OLS4 APIs (these loaded successfully). The **specific variant nomenclature and the proband's clinical features** below were obtained from multiple consistent web-search summaries of the Courage 2021 full text, **not** from a verbatim read of the article; I flag each such claim as "**[per secondary summary of PMID 33798445]**." Where I could not confirm something, I say so rather than fill it in.

---

## 1. Disease Information

**Overview.** ALG10-CDG is an autosomal-recessive congenital disorder of N-linked glycosylation (a "CDG-I"/assembly-type defect) arising from deficiency of ALG10 α-1,2-glucosyltransferase, the enzyme catalyzing the last of the three glucosylation steps in building the Glc₃Man₉GlcNAc₂-PP-dolichol precursor in the endoplasmic reticulum. The only human phenotype reported to date is a **progressive myoclonus epilepsy**-type neurological presentation; the 2024 preprint adds epilepsy with brain atrophy and sleep abnormalities. Biochemically it belongs to the dolichol-dependent protein-glycosylation pathway disorders (Courage et al. 2021, PMID 33798445: *"All three genes are involved in dolichol-dependent protein glycosylation, a pathway not previously implicated in PME"* — the three being NUS1, DHDDS and ALG10).

**Key identifiers (verified via APIs):**
- **Mondo:** `MONDO:0100589 (ALG10-congenital disorder of glycosylation)`; exact synonym "ALG10-CDG" (EBI OLS4).
- **Gene OMIM:** 618355 (ALG10) (NCBI Gene record, id 84920). A dedicated **phenotype** MIM for ALG10-CDG was **not found** in this session.
- **HGNC:** `HGNC:23162` (ALG10).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No ALG10-CDG–specific code was retrieved. CDG collectively is MeSH "Congenital Disorders of Glycosylation." (Not confirmed for ALG10 specifically.)
- **NCBI Gene:** 84920; **Ensembl:** ENSG00000139133.

**Synonyms / alternative names:** ALG10-CDG. (Gene aliases ALG10A, DIE2, KCR1 — NCBI Gene.)

**Data source type:** Information is from individual patient reports aggregated into cohort/research publications (human clinical + functional yeast/model-organism), not from EHR-scale or disease-registry resources.

---

## 2. Etiology

**Causal factor:** Biallelic (homozygous or compound-heterozygous) loss-of-function variants in **ALG10**, producing deficient α-1,2-glucosyltransferase activity and a defect in protein N-glycosylation. Courage et al. (PMID 33798445) report *"a homozygous variant in ALG10, with no previous disease associations,"* functionally validated.

**Genetic risk factors:**
- Primary: homozygous **ALG10 frameshift c.1170_1171delAA, p.(Lys391Valfs*35)** in the index PME proband **[per secondary summary of PMID 33798445]**.
- Consanguinity is a strong contextual risk factor: the PME cohort had ~24% (19/78) estimated consanguineous families (FEstim) **[per secondary summary]**; the 2024 preprint subject arose from a **consanguineous marriage** (Gill et al. 2024 abstract, DOI 10.1101/2024.12.11.24318624).
- **Modifier/di-genic consideration:** The 2024 preprint subject was **homozygous for variants in both ALG10 and ALG10B**, and the authors suggest compromised function of *both* paralogs may be required for disease to manifest — a potential explanation for the rarity and for incomplete establishment of ALG10 as a solo disease gene (Gill et al. 2024; and **[per secondary summary]** of PMID 33798445, where an ALG10B variant was deemed a possible hypomorphic contributor).

**Environmental risk factors / protective factors / gene-environment interactions:** **No data.** None reported for this Mendelian disorder.

---

## 3. Phenotypes

Human phenotype data derive from **two subjects**. Frequencies therefore cannot be meaningfully quantified (effectively n=1 per report).

From the index PME proband ("PME50") **[all per secondary summaries of PMID 33798445]**:
- **Myoclonus / myoclonic seizures**, frequent, onset ~age 13 — `HP:0032794 (Myoclonic seizure)`; disease context `HP:0002123 (Generalized myoclonic seizure)` (OLS lists "Myoclonic epilepsy, progressive" as a related synonym).
- **Tonic-clonic seizures**, rare — (`HP:0001250 (Seizure)` as the general parent; a specific GTCS term was not looked up).
- **Ataxia**, by ~age 16.
- **Mild cognitive dysfunction.**
- **Scoliosis.**
- Overall picture: **progressive myoclonus epilepsy**.

From the 2024 preprint subject (Gill et al.):
- **Epilepsy.**
- **Brain atrophy** — `HP:0002059 (Cerebral atrophy)` (closest confirmed term; the preprint says "brain atrophy").
- **Sleep abnormalities** — `HP:0002360 (Sleep disturbance)` (closest confirmed general term).

- **Age of onset:** adolescence (~13 y) in the PME proband; onset not specified for the preprint subject.
- **Severity/progression:** progressive (PME phenotype worsening from myoclonus to added ataxia and cognitive decline).
- **Quality-of-life data:** **None available.**

---

## 4. Genetic / Molecular Information

**Causal gene:** `HGNC:23162` **ALG10** (NCBI Gene 84920; OMIM 618355; Ensembl ENSG00000139133). Chromosome **12p11.1**; GRCh38 **NC_000012.12:34,022,376–34,028,301**; **5 exons** (NCBI Gene esummary). NCBI gene description: "ALG10 alpha-1,2-glucosyltransferase." Aliases: ALG10A, DIE2, KCR1.

**Encoded protein:** ER-membrane–associated dolichyl-pyrophosphate Glc₂Man₉GlcNAc₂ α-1,2-glucosyltransferase that transfers the terminal glucose from dolichyl-phosphate-glucose onto Glc₂Man₉GlcNAc₂-PP-dolichol (RefSeq summary via NCBI Gene).

**Pathogenic variant (index proband) [per secondary summary of PMID 33798445]:**
- **c.1170_1171delAA, p.(Lys391Valfs*35)** — a small deletion **frameshift** predicted to produce a premature stop and loss of function.
- **Zygosity:** homozygous (germline); parents heterozygous carriers who reportedly also showed an abnormal glycosylation pattern.
- **Variant class:** frameshift / predicted loss-of-function.
- **Allele frequency:** reported as absent/very rare (no confirmed gnomAD figure retrieved).
- **Functional consequence:** **loss of function** (deficient α-1,2-glucosyltransferase activity).
- **ACMG classification:** not confirmed verbatim; reported as "functionally validated" in Courage et al.

**Preprint subject variants (Gill et al. 2024):** homozygous variants in **both ALG10 and ALG10B**; exact c./p. nomenclature **not provided** in the retrievable abstract.

**Modifier genes:** **ALG10B** (`HGNC:31088`) is a candidate modifier/di-genic partner (see §2).

**Epigenetics / chromosomal abnormalities:** **No data.** No methylation-signature, CNV, or structural-variant findings reported for ALG10-CDG.

**Relevant GO annotations:** `GO:0006487 (protein N-linked glycosylation)`; `GO:0006488 (dolichol-linked oligosaccharide biosynthetic process)`. (A specific GO term "dolichyl pyrophosphate Glc₂Man₉GlcNAc₂ α-1,2-glucosyltransferase activity" was **not found** in OLS4; the nearest returned term was α-1,3 — I am not asserting it, to avoid a wrong ID.)

---

## 5. Environmental Information

**Not applicable / no data.** ALG10-CDG is a monogenic inborn error of metabolism with no reported toxic, lifestyle, or infectious contributors.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic loss-of-function ALG10 variant** (e.g., frameshift p.Lys391Valfs*35) → loss of functional ER α-1,2-glucosyltransferase. **[Demonstrated genetically; enzyme loss inferred from frameshift + yeast rescue.]**
2. **Loss of enzyme activity** → failure to add the **terminal (third) glucose** onto the dolichol-linked oligosaccharide, so the precursor stalls at **Glc₂Man₉GlcNAc₂-PP-dolichol** instead of the mature Glc₃Man₉GlcNAc₂. *Leads to* a hypoglucosylated/truncated lipid-linked oligosaccharide (LLO). **[Mechanistically inferred from enzyme role; supported by yeast complementation — see below.]**
3. Incompletely glucosylated LLO → **reduced efficiency of oligosaccharyltransferase (OST) transfer** of the glycan to nascent proteins → **protein N-hypoglycosylation**. *Results in* abnormal glycosylation of many secretory/membrane glycoproteins. **[Inferred; the terminal glucose is the OST recognition signal — a recent modeling study, Tropea & Fadda, *Glycobiology* 2026, PMID 42949109, addresses how the terminal glucoside affects OST catalytic efficiency.]**
4. Protein N-hypoglycosylation → **cell-type-specific dysfunction, particularly in neurons** → altered neuronal firing/excitability. *Leads to* epilepsy/myoclonus and (with time) cerebellar/cerebral involvement (ataxia, atrophy, cognitive decline) and sleep dysregulation. **[Branch; mechanism largely inferred and supported by model-organism data in Gill et al. 2024.]**

**Functional validation (yeast):** Courage et al. used a **yeast *alg10*-deletion strain**; both yeast and human ALG10 **complemented** the deletion (restoring mainly the mature form of carboxypeptidase Y, CPY, as the glycosylation readout), confirming ALG10 acts in LLO/N-glycosylation **[per secondary summary of PMID 33798445]**. In the same work the human **ALG10B** variant complemented less efficiently, suggesting a hypomorph.

**Model-organism mechanism (Gill et al. 2024):** *"Modeling Alg10 loss in Drosophila, we identify an essential role for the N-glycosylation pathway"* linked to **neuronal firing, healthy sleep, seizure prevention, and cardiovascular homeostasis**; zebrafish and nematode models were used to test neurological findings, and *Arabidopsis* to confirm conserved biochemical N-glycosylation roles; quantitative **glycoproteomics** in the fly identified candidate molecular targets.

**Molecular pathway / cellular compartment / metabolism:** N-linked glycosylation / dolichol-linked oligosaccharide assembly in the **ER membrane** (`GO:0005789 (endoplasmic reticulum membrane)`); substrate chemistry involves `CHEBI:15812 (dolichyl beta-D-glucosyl phosphate)` as glucose donor and `CHEBI:17634 (D-glucose)` as the transferred residue.

**Immune involvement, oxidative stress, fibrosis, detailed omics in human tissue:** **No disease-specific data.**

---

## 7. Anatomical Structures Affected

- **Organ level:** Primarily the **central nervous system / brain** — `UBERON:0000955 (brain)`; reported cerebral/cerebellar involvement (atrophy, ataxia) and cortical hyperexcitability (epilepsy). The 2024 preprint also implicates **cardiovascular** homeostasis (model-organism level; human cardiac phenotype not established). Skeletal involvement (scoliosis) noted in the proband.
- **Body systems:** nervous system (principal); possibly cardiovascular; musculoskeletal (scoliosis).
- **Cell level:** **neurons** — `CL:0000540 (neuron)` (firing/excitability defects implicated in models).
- **Subcellular:** **endoplasmic reticulum membrane** — `GO:0005789 (endoplasmic reticulum membrane)` (site of ALG10 enzyme and LLO assembly).
- **Lateralization:** epilepsy/atrophy described as generalized/bilateral; not formally characterized.

---

## 8. Temporal Development

- **Onset:** Though termed "congenital" by classification, the only dated human onset is **adolescent** (myoclonus ~13 y in the proband) **[per secondary summary of PMID 33798445]**; onset for the preprint subject not specified.
- **Pattern:** chronic, **progressive** (myoclonus → ataxia → cognitive decline), consistent with a progressive myoclonus epilepsy course.
- **Stages / rate / remission / critical periods:** **No formal natural-history data** (too few cases).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (biallelic ALG10 LoF; homozygosity in both reported subjects; consistent with the overwhelmingly AR inheritance of CDGs). A possible **di-genic ALG10+ALG10B** contribution is raised (Gill et al. 2024).
- **Penetrance / expressivity / anticipation / mosaicism / founder effects / carrier frequency:** **No data** (insufficient cases).
- **Epidemiology — prevalence/incidence:** **Not established.** Ultra-rare; literally a handful of reported individuals. No Orphanet prevalence retrieved.
- **Population demographics:** Reported individuals arose in a **consanguineous** context (index proband described as Turkish **[per secondary summary]**; 2024 subject from a consanguineous marriage). **Sex ratio / age distribution:** not determinable.

---

## 10. Diagnostics

**No disease-specific diagnostic guideline exists.** By analogy to N-glycosylation CDG-I workup and the actual case reports:
- **Biochemical screening:** serum **transferrin isoform analysis** (CDG screen) and **plasma N-glycan profiling** are the standard first-line CDG tests (e.g., high-sensitivity FI-ESI-QTOF N-glycan profiling, Chen et al. *Clin Chem* 2019, PMID 30770376). Abnormal glycosylation was demonstrable in **carrier parents' samples** and in fibroblast/yeast assays in Courage et al. **[per secondary summary of PMID 33798445]**. Whether a standard transferrin test is reliably abnormal in ALG10-CDG specifically is **not confirmed**.
- **Genetic testing (definitive):** **whole-exome sequencing** identified the ALG10 variant in the PME cohort (Courage et al., PMID 33798445). WES/WGS or a dolichol/CDG/epilepsy gene panel including ALG10 and ALG10B is the practical route; single-gene testing is reasonable only with strong prior suspicion. **Functional confirmation** (yeast complementation; glycosylation assays) was needed to support pathogenicity, reflecting the gene's unproven clinical status.
- **Imaging:** brain MRI (to assess atrophy); not standardized.
- **Differential diagnosis:** other progressive myoclonus epilepsies (e.g., Lafora disease/NHLRC1, Unverricht-Lundborg, and other dolichol-pathway genes **NUS1, DHDDS** from the same cohort), and other N-glycosylation CDGs (ALG1-, ALG3-, DPM1-CDG, etc.).
- **Omics-based / screening programs:** none specific; ALG10-CDG is **not** on newborn-screening panels.

---

## 11. Outcome / Prognosis

**No systematic prognostic data.** Qualitatively, the reported course is a **chronic, progressive neurological disorder** (progressive myoclonus epilepsy with ataxia, cognitive decline; brain atrophy in the second subject). Survival, mortality, disability metrics, QoL measures, and prognostic biomarkers are **not reported**.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists, and none has been studied for ALG10-CDG.** Management would be **symptomatic/supportive**, following general PME and CDG principles:
- **Anti-seizure medication** for myoclonus and tonic-clonic seizures (choice per PME practice; drugs that worsen myoclonus, e.g., certain sodium-channel blockers, are generally avoided — general PME principle, not ALG10-specific).
- **Rehabilitation** (physical/occupational therapy) for ataxia; orthopedic management of scoliosis.
- No gene therapy, substrate/sugar-supplementation (e.g., the way mannose is used in MPI-CDG), enzyme therapy, or clinical trials (no NCT identifiers) are reported for ALG10-CDG.
- NCIT intervention terms were not looked up for this session; none is asserted.

---

## 13. Prevention

- **No primary prevention** (monogenic disorder).
- **Genetic counseling / cascade & carrier testing:** relevant for consanguineous families with a known ALG10 (± ALG10B) variant; **prenatal/preimplantation testing** is theoretically possible once biallelic pathogenic variants are confirmed in a family. These are general AR-CDG recommendations, **not** ALG10-specific published guidance.
- **Screening programs / immunization / public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **ALG10 orthologs are evolutionarily conserved** across eukaryotes; the enzyme's role is functionally conserved from yeast to plants to humans. (Yeast **ALG10/*alg10*** complementation by human ALG10 — Courage et al., PMID 33798445; **KCR1/ALG10** homology to yeast α-1,2-glucosyltransferase — Nakajima et al. JBC 2007, PMID 17189275.)
- **Plant (*Arabidopsis thaliana*):** ALG10 is an ER α-1,2-glucosyltransferase required for efficient N-glycosylation and leaf growth (Farid et al., *Plant J* 2011, PMID 21707802; and Trempel et al. *BMC Plant Biol* 2016, PMID 26822404, linking altered glycosylation to immune signaling).
- **Mouse (paralog ALG10B):** a point mutation in mouse *Alg10b* causes **nonsyndromic hearing impairment** (Probst et al., *PLoS One* 2013, PMID 24303013) — relevant to the paralog, not ALG10 proper.
- **Naturally occurring ALG10-CDG in companion animals/wildlife, zoonotic potential:** **none reported / not applicable.** (NCBITaxon CURIEs were not looked up and are therefore omitted.)

---

## 15. Model Organisms

- **Yeast (*Saccharomyces cerevisiae*):** the **Δ*alg10* / *alg10*-deletion** strain is the key functional assay; human ALG10 (and, less efficiently, variant ALG10B) complements the glycosylation defect, read out via mature vs hypoglycosylated **CPY** (Courage et al., PMID 33798445 **[per secondary summary]**).
- **Fruit fly (*Drosophila melanogaster*):** **Alg10 loss** model shows an essential N-glycosylation role affecting neuronal firing, sleep, seizure susceptibility, and cardiovascular homeostasis; used for quantitative glycoproteomics (Gill et al. 2024, DOI 10.1101/2024.12.11.24318624).
- **Zebrafish and *C. elegans*:** used to test the neurological/conserved findings (Gill et al. 2024).
- **Mouse:** an *Alg10b* point-mutant hearing-loss model exists (Probst 2013, PMID 24303013), but it models the **paralog**, with limited direct recapitulation of human ALG10-CDG neurology.
- **Model limitations:** No published mouse model of *Alg10* itself; human phenotype (epilepsy, ataxia, atrophy) is only partially captured, and the di-genic ALG10/ALG10B question complicates modeling.

---

## Consolidated Evidence & Identifier Table

| Item | Value | Source (verified route) |
|---|---|---|
| Disease | `MONDO:0100589 (ALG10-congenital disorder of glycosylation)`, syn. ALG10-CDG | EBI OLS4 |
| Gene | `HGNC:23162` ALG10; NCBI Gene 84920; OMIM 618355; Ensembl ENSG00000139133; 12p11.1; GRCh38 NC_000012.12:34,022,376–34,028,301; 5 exons; aliases ALG10A, DIE2, KCR1 | NCBI E-utilities esummary |
| Paralog/modifier | `HGNC:31088` ALG10B | EBI OLS4 |
| Primary human report | Courage C, Oliver KL, et al. *Am J Hum Genet* 2021;108(4):722–738 | Europe PMC — **PMID 33798445**, PMC8059372, DOI 10.1016/j.ajhg.2021.03.013 |
| Variant (index) | c.1170_1171delAA, p.(Lys391Valfs*35), homozygous, Turkish PME proband | **[secondary summary of PMID 33798445]** — not read verbatim |
| Second human report | Gill S, Mandigo TR, et al. "A conserved role for ALG10/ALG10B and the N-glycosylation pathway in the sleep-epilepsy axis," medRxiv 2024 | Europe PMC core — DOI 10.1101/2024.12.11.24318624 (PPR954775) |
| OST/terminal-glucose modeling | Tropea & Fadda, *Glycobiology* 2026 | Europe PMC — PMID 42949109 |
| N-glycan diagnostic method | Chen J, et al. *Clin Chem* 2019 | Europe PMC — PMID 30770376 |
| KCR1/ALG10 hERG homology | Nakajima et al. JBC 2007 | web search — PMID 17189275 (not independently API-verified) |
| Plant ALG10 | Farid et al. *Plant J* 2011 | PMID 21707802 |
| Mouse Alg10b hearing | Probst et al. *PLoS One* 2013 | Europe PMC — PMID 24303013 |

**Ontology terms used (looked up this session):** `MONDO:0100589`, `HGNC:23162` (ALG10), `HGNC:31088` (ALG10B), `GO:0006487 (protein N-linked glycosylation)`, `GO:0006488 (dolichol-linked oligosaccharide biosynthetic process)`, `GO:0005789 (endoplasmic reticulum membrane)`, `HP:0032794 (Myoclonic seizure)`, `HP:0002123 (Generalized myoclonic seizure)`, `HP:0002059 (Cerebral atrophy)`, `HP:0001250 (Seizure)`, `HP:0002360 (Sleep disturbance)`, `CHEBI:15812 (dolichyl beta-D-glucosyl phosphate)`, `CHEBI:17634 (D-glucose)`, `UBERON:0000955 (brain)`, `CL:0000540 (neuron)`. (A GO term for the specific α-1,2-glucosyltransferase activity and NCBITaxon IDs were **not** confirmed and are deliberately omitted.)

**Sources:**
- [Courage et al. 2021, Am J Hum Genet (PMC8059372)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059372/) · [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0002929721000975)
- [Gill et al. 2024, medRxiv preprint](https://www.medrxiv.org/content/10.1101/2024.12.11.24318624v1.full)
- [NCBI Gene ALG10 (84920)](https://www.ncbi.nlm.nih.gov/gene/84920)
- [EBI OLS4 — MONDO:0100589](https://www.ebi.ac.uk/ols4/ontologies/mondo/classes?iri=http://purl.obolibrary.org/obo/MONDO_0100589)
- [Farid et al. 2011, Plant J (Arabidopsis ALG10)](https://pubmed.ncbi.nlm.nih.gov/21707802/)
- [Probst et al. 2013, PLoS One (mouse Alg10b)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3841196/)
- [Chen et al. 2019, Clin Chem (N-glycan CDG diagnostics)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886244/)
- [Ng et al. 2024, Mol Genet Metab (CDG nosology)](https://pubmed.ncbi.nlm.nih.gov/38653092/)

**Bottom line for the knowledge base:** ALG10-CDG should be entered as a **provisional/candidate autosomal-recessive N-glycosylation CDG-I** with a **progressive myoclonus epilepsy** neurological phenotype, based on ≈2 reported subjects; most template fields (epidemiology, prognosis, treatment, QoL, penetrance) are genuinely **"no data available,"** and the gene's clinical disease status is still being established (notably, the 2024 preprint states no CDG had previously been described for ALG10 and raises a possible di-genic ALG10/ALG10B requirement).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 16 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 13 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NC_000012.12:34` (2 mentions)

13 of 16 terms resolved to a current term; the rest could not be looked up either way.