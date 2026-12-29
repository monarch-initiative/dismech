---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T11:48:25.128790'
end_time: '2026-12-29T11:52:27.720752'
duration_seconds: 242.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined ApoA-I and ApoC-III Deficiency
  mondo_id: MONDO:0100188
  category: Mendelian
  causal_genes: APOA1, APOC3
  omim_id: not recorded
  synonyms: apolipoprotein A-I and C-III deficiency; familial apoA-I/C-III deficiency;
    familial deficiency of apolipoproteins A-I and C-III; apoA-I/C-III deficiency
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
  num_turns: 18
  total_cost_usd: 0.9419186450000002
  session_id: c6139566-0dba-4d8c-beb6-b2d3a63acf60
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 69
  retrieval_calls: 67
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 1
  not_configured_terms:
  - GARD:0026076
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined ApoA-I and ApoC-III Deficiency
- **MONDO ID:** MONDO:0100188 (if available)
- **Causal gene(s):** APOA1, APOC3
- **OMIM:** not recorded
- **Synonyms:** apolipoprotein A-I and C-III deficiency; familial apoA-I/C-III deficiency; familial deficiency of apolipoproteins A-I and C-III; apoA-I/C-III deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined ApoA-I and ApoC-III Deficiency** covering all of the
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

I'm collecting the core literature on the APOA1/APOC3 inversion. Next I'll check the review table, ClinVar and the Forte study.

# Combined ApoA-I and ApoC-III Deficiency (MONDO:0100188): Research Report

**Scope and caveats.** This report covers MONDO:0100188 (combined ApoA-I and ApoC-III deficiency). It is caused by a single germline rearrangement of the adjacent **APOA1** (HGNC:600) and **APOC3** (HGNC:610) genes on chromosome 11q23.3.

- **Few patients.** The published literature is essentially one US kindred from the 1980s: two homozygous sisters and their heterozygous relatives.
- **Some abstracts were not read.** PubMed, OMIM, ClinVar and rarediseases.org blocked automated access. Wherever I could not read a primary abstract myself, the claim is marked as coming from a secondary source.
- **Unverified identifiers.** I did not retrieve every PMID. Where one is missing, the citation gives the journal reference instead.
- **Ontology terms.** All of them were checked against EBI OLS4 or HGNC in this session.

---

## 1. Disease Information

**Overview.** This is an autosomal recessive form of severe HDL deficiency, also called hypoalphalipoproteinemia.
- MONDO defines it as *"A hypoalphalipoproteinemia that is has its basis in the disruption of ApoA-I and ApoC-III"* (OLS4, MONDO:0100188; the definition cites PMID:20616715, which I could not retrieve).
- It was first described by Norum et al. (N Engl J Med 1982;306:1513–1519, PMID 7078608, https://pubmed.ncbi.nlm.nih.gov/7078608/).
- The two index sisters, aged 29 and 31, had:
  - HDL cholesterol essentially absent;
  - apoA-I and apoC-III undetectable in plasma;
  - planar, skin and tendon xanthomas;
  - corneal clouding;
  - severe coronary atherosclerosis in young adulthood.

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0100188 (combined ApoA-I and ApoC-III deficiency) | Verified (OLS4) |
| GARD | GARD:0026076 | MONDO cross-reference |
| OMIM (phenotype) | 618463, "ApoA-I and apoC-III deficiency, combined" | From LOVD (https://databases.lovd.nl/shared/diseases/06145); omim.org returned 403, so not checked directly |
| OMIM (genes) | APOA1 *107680; APOC3 *107720 | Verified (HGNC) |
| ClinVar | RCV000019509 | Via search summary (https://www.ncbi.nlm.nih.gov/clinvar/RCV000019509) |
| Orphanet, ICD-10, ICD-11, MeSH | No disease-specific entry retrieved | Likely grouped under familial HDL deficiency or hypoalphalipoproteinemia (not verified) |

**Synonyms:** apolipoprotein A-I and C-III deficiency; familial apoA-I/C-III deficiency; familial deficiency of apolipoproteins A-I and C-III; apoA-I/C-III deficiency; ClinVar's "Apolipoproteins A-I and C-III, combined deficiency of". The MONDO record itself lists no synonyms.

**Data source type:** Knowledge comes from individual patient and family case reports (human clinical) plus aggregated database entries. There are no registries or EHR cohorts.

---

## 2. Etiology

**Causal factor (genetic, monogenic).** The cause is an inversion of about 6 kb within the APOA1/APOC3/APOA4 cluster.
- Karathanasis, Ferris & Haddad (PNAS 1987;84:7198–7202, PMID 3118360, PMC299257) report: *"the rearrangement…is an inversion of a 6.0-kb DNA segment containing portions of the 3′ sequences in the genes for apoAI and apoCIII including the DNA region between these genes."*
- The breakpoints lie *"within the fourth exon of the apoAI gene and the first intron of the apoCIII gene."*
- **History of the variant description:**
  - Karathanasis et al. 1983 (Nature 301:718) first described it as a polymorphism of the apoA-I gene locus that segregated with disease. Both probands were homozygous.
  - Karathanasis, Zannis & Breslow 1983 (Nature 305:823) described it as *"an at least 6.5-kilobase (kb) DNA insertion in the coding region of the apo A-I gene"* (PMIDs not retrieved).
  - Forte et al. 1984 noted that the inserted sequence appeared to be missing from its normal position in the apoC-III promoter region.
  - The 1987 paper re-interpreted the lesion as an inversion. That is the current description (ClinVar: NM_000040.3(APOC3):c.-14+307_0inv).

**Genetic risk factors:** Homozygosity for the inversion causes the disease. Heterozygotes have roughly 50% of normal HDL-C, apoA-I and apoC-III (Norum 1982 kindred, as summarized in secondary sources). No modifier genes have been reported.

**Environmental risk factors:** None are known for disease occurrence. Smoking, diet and other conventional risk factors for coronary disease plausibly change when atherosclerosis appears, but this is inference only.

**Protective factors:** None are known for occurrence. On the apoC-III side, heterozygous APOC3 loss of function on its own is protective in the general population:
- Crosby et al. (TG and HDL Working Group, NEJM 2014;371:22–31, PMID 24941081): carriers had triglycerides 39% lower and apoC-III 46% lower than noncarriers, and coronary risk was 40% lower (odds ratio 0.60).
- Pollin et al. (Science 2008, PMC2673993): the R19X null allele, carried by about 5% of the Lancaster Amish, was linked to lower triglycerides, higher HDL-C and less coronary calcification.

This contrast matters for interpretation. In this disease, apoC-III loss does not offset the atherogenic effect of complete apoA-I/HDL loss.

**Gene–environment interactions:** None documented.

---

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset | Frequency (homozygotes, n=2) | Source |
|---|---|---|---|---|---|
| Near-absent HDL-C (<5 mg/dL) | HP:0003233 (Decreased circulating HDL-C concentration) | Laboratory | Congenital/lifelong | 2/2 | Santos 2008 Table 2 (PMID 21291740, PMC6942923); Forte 1984 |
| Undetectable plasma apoA-I | HP:0031799 (Decreased circulating apolipoprotein A-I concentration) | Laboratory | Lifelong | 2/2 | Norum 1982; Santos 2008 |
| Undetectable plasma apoC-III | No exact HPO term found | Laboratory | Lifelong | 2/2 | Norum 1982 |
| Decreased triglycerides (31 and 51 mg/dL) | HP:0012153 (Hypotriglyceridemia) | Laboratory | Lifelong | 2/2 | Forte 1984 (PMID 6501564); Santos 2008 |
| Normal LDL-C | — | Laboratory | — | 2/2 | Santos 2008 |
| Planar xanthomas | HP:0000991 (Xanthomatosis); no exact "planar xanthoma" term | Clinical sign (skin) | By the third decade | 2/2 | Norum 1982; Santos 2008 ("Planar xanthomas: Positive"; "Tubero-eruptive xanthomas: Negative") |
| Tendon xanthomas | HP:0010874 (Tendon xanthomatosis) | Clinical sign | Adult | Reported in Norum 1982 | Norum 1982 |
| Corneal clouding, mild | HP:0007957 (Corneal opacity) | Clinical sign (eye) | Adult | Reported | Norum 1982; secondary sources describe it as "mild" |
| Premature coronary atherosclerosis | HP:0005181 (Premature coronary artery atherosclerosis); HP:0001677 (Coronary artery atherosclerosis) | Clinical; severe and progressive | Ages 29–31 | 2/2 | Norum 1982 |
| Angina or MI | HP:0001681 (Angina pectoris); HP:0001658 (Myocardial infarction) | Symptoms | Young adult | Not quantified in the material retrieved | Inferred from "precocious coronary-artery disease" |
| Fat malabsorption | — | Absent | — | 0/2 | This distinguishes it from apoA-I/C-III/A-IV deficiency (Santos 2008) |

- **Heterozygotes:** about half-normal HDL-C, apoA-I and apoC-III. Their coronary risk is not quantified.
- **Quality of life:** No quality-of-life data exist. The main burden is symptomatic coronary disease and the possible need for revascularization, which is an inference.

---

## 4. Genetic and Molecular Information

**Genes:** APOA1 (HGNC:600, OMIM 107680, 11q23.3) and APOC3 (HGNC:610, OMIM 107720, 11q23.3), per HGNC. The two genes sit "foot-to-foot", with their 3′ ends about 2.5 kb apart, and are transcribed toward each other (OMIM 107680 text, via mirrored copy).

**Pathogenic variant**
- **Name:** NM_000040.3(APOC3):c.-14+307_0inv, a 6.0 kb structural inversion spanning APOA1 exon 4 to APOC3 intron 1.
- **ClinVar:** RCV000019509, pathogenic, germline, one submission, "no assertion criteria provided". This is the OMIM-derived record. The figures come from a search summary because the page itself was CAPTCHA-blocked.
- **Consequence:** reciprocal gene fusion (5′ APOA1–3′ APOC3 and 5′ APOC3–3′ APOA1). In PMID 3118360, *"expression of these fusions in cultured mammalian cells yields stable mRNA transcripts,"* yet neither normal protein appears in plasma. The net effect is biallelic loss of function of both genes.
- **Allele frequency:** none reported in gnomAD. Structural inversions are poorly captured by short-read data, and the variant is private to one kindred.
- **Origin:** germline.
- **Modifier genes, epigenetics, other chromosomal abnormalities:** none reported.

**Related allelic disorders (differential).**
- A larger rearrangement or deletion of the whole APOA1/C3/A4 cluster causes apoA-I/C-III/A-IV deficiency, which adds fat malabsorption and lacks xanthomas (Santos 2008).
- Isolated APOA1 null alleles cause apoA-I deficiency.

---

## 5. Environmental Information

There are no environmental, lifestyle or infectious causes. Lifestyle factors such as smoking, diet and exercise are expected to affect coronary progression, but this is not studied in this disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A homozygous 6 kb inversion in APOA1 exon 4 and APOC3 intron 1 **results in** disrupted coding sequence of both genes and expression of fusion transcripts (PMID 3118360; shown in vitro and in patient DNA).
2. The disrupted genes **lead to** absence of plasma apoA-I and apoC-III proteins (human clinical; PMID 7078608). Why the fusion proteins are absent, whether through instability or failed secretion, has not been shown.
3. **Branch A (apoA-I loss):** without apoA-I there is little HDL particle assembly. GO:0034380 (high-density lipoprotein particle assembly) and GO:0034364 (high-density lipoprotein particle) are affected, and HDL-C falls below 5 mg/dL.
   - Small residual HDL2b and HDL3b particles remain, and HDL3a is absent.
   - The HDL are spherical with cholesteryl-ester cores, *"which suggests that lecithin/cholesterol acyltransferase was functional in the absence of apo AI"* (Forte 1984, PMID 6501564).
   - This is notable because apoA-I is the usual LCAT activator (GO:0060228, phosphatidylcholine-sterol O-acyltransferase activator activity).
4. Low HDL **is thought to lead to** less cholesterol efflux and reverse cholesterol transport from arterial macrophages (GO:0033344, cholesterol efflux; GO:0043691, reverse cholesterol transport). This **results in** cholesterol build-up in macrophage foam cells and tissues:
   - coronary atheroma;
   - planar and tendon xanthomas;
   - corneal lipid deposition (clouding).

   This step is inferred from HDL biology and was not shown in the patients.
5. **Branch B (apoC-III loss):** apoC-III normally inhibits lipoprotein lipase (GO:0051005, negative regulation of lipoprotein lipase activity). Its absence **leads to** faster lipolysis and clearance of triglyceride-rich particles (GO:0071830, triglyceride-rich lipoprotein particle clearance), and therefore:
   - very low VLDL/IDL (GO:0034361, very-low-density lipoprotein particle);
   - low plasma triglycerides;
   - possibly faster LDL formation.

   Forte 1984 says: *"The absence of apo CIII may result in accelerated catabolism of triglyceride-rich particles and an increased rate of LDL formation."* LDL was *"within normal range…35% greater than that of controls."* This mechanism is a hypothesis.
6. Branch A outweighs any benefit from Branch B. The result is precocious coronary atherosclerosis by about age 30 (human clinical).

Forte et al. summarize: *"The simultaneous deficiency of apo AI and apo CIII suggests a dual defect in lipoprotein metabolism."*

**Cell types:** CL:0000182 (hepatocyte) and CL:0019033 (enterocyte) are the sites of apoA-I/apoC-III synthesis. CL:0000235 (macrophage), CL:0000891 (foam cell) and CL:0000115 (endothelial cell) are in the arterial wall.

**Chemicals:** CHEBI:16113 (cholesterol), CHEBI:17002 (cholesteryl ester), CHEBI:17855 (triglyceride).

**Immune involvement, epigenetics, omics, single-cell or CRISPR data:** none available for this disease.

---

## 7. Anatomical Structures Affected

- **Primary (biochemical):**
  - UBERON:0001969 (blood plasma): the lipoproteins are abnormal.
  - UBERON:0002107 (liver) and UBERON:0002108 (small intestine): these produce the apolipoproteins.
- **Secondary:**
  - UBERON:0001621 (coronary artery): cardiovascular system.
  - UBERON:0002097 (skin of body): xanthomas.
  - UBERON:0000964 (cornea): bilateral clouding is expected for a systemic lipid deposit, but laterality was not specifically documented.
  - Tendons.
- **Subcellular:** extracellular lipoprotein particles (GO:0034364, GO:0034361).

---

## 8. Temporal Development

- **Onset:** the biochemical defect is present from birth. Xanthomas and corneal clouding appear by young adulthood, and coronary disease becomes clinical in the third or fourth decade (ages 29–31 in the index cases).
- **Course:** chronic, lifelong and progressive atherosclerosis. There is no remission.
- **Critical window:** cardiovascular risk management from childhood or adolescence is the plausible intervention window. This is an inference, not studied.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
  - Homozygotes have the full phenotype.
  - Obligate heterozygotes have roughly 50% of normal levels, which makes the disease semi-dominant at the biochemical level.
- **Penetrance and expressivity:** complete in the two homozygotes. Other features are not determinable with so few patients.
- **Anticipation and mosaicism:** none.
- **Founder effect and consanguinity:** the variant is private to the original US kindred. Consanguinity was not confirmed in the sources I retrieved.
- **Prevalence:** fewer than 10 affected individuals reported, all from one family. Carrier frequency is unknown.
- **Sex:** both reported homozygotes are female; no sex bias is expected.

---

## 10. Diagnostics

**Laboratory tests**
- Lipid panel:
  - HDL-C below 5 mg/dL;
  - low triglycerides;
  - normal LDL-C;
  - total cholesterol about 120–130 mg/dL.
- Apolipoprotein immunoassays: apoA-I and apoC-III undetectable, apoA-IV present (Santos 2008 Table 2; Forte 1984).
- Gradient gel electrophoresis or ultracentrifugation: abnormal HDL subclasses.

**Genetic testing**
- The variant is a structural inversion, so standard exome or panel sequencing of APOA1/APOC3 may miss it.
- Methods that detect structural variants are better suited (inference):
  - long-read or whole-genome sequencing;
  - Southern blot, as used originally;
  - breakpoint PCR.
- Lipid-disorder gene panels normally include APOA1, ABCA1 and LCAT.

**Imaging:** coronary angiography, CT calcium scoring and carotid ultrasound to assess atherosclerosis. Slit-lamp examination for corneal opacity.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| Isolated apoA-I deficiency | apoC-III present; normal triglycerides; can have tubero-eruptive xanthomas |
| ApoA-I/C-III/A-IV deficiency | apoA-IV absent; fat malabsorption; no xanthomas |
| Tangier disease (ABCA1) | Orange tonsils; neuropathy |
| LCAT deficiency or fish-eye disease | Severe corneal opacity; renal failure; no premature coronary disease |
| Secondary low HDL | Acquired causes |

The apoA-I-deficiency and LCAT rows follow Santos 2008. The review says LCAT-deficiency corneal opacification *"is much more striking than that reported for Tangier disease or the ApoA-I deficiency states."*

**Screening:** cascade lipid and apolipoprotein testing of relatives. There is no newborn screening.

---

## 11. Outcome / Prognosis

- **Survival:** no survival data exist. The main threat is very premature coronary disease, with severe coronary atherosclerosis by about age 30 (PMID 7078608).
- **Complications:** myocardial infarction, angina and the need for revascularization (inferred).
- **Prognostic factors:** none established. Conventional cardiovascular risk factors are presumably relevant.

---

## 12. Treatment

No disease-specific therapy or trial was found.
- **Standard approach (inference from management of HDL-deficiency states):** aggressive control of LDL and other risk factors with statins (NCIT term not looked up). Santos 2008 notes, for an apoA-I-deficient patient, that *"Statin therapy was effective in this patient in lowering LDL cholesterol."*
- **Other care:** antiplatelet therapy and coronary revascularization as clinically indicated.
- **Not studied in this disease:** apoA-I mimetics, infusions or gene replacement.
- **Pharmacogenomics:** none.
- **Clinical trials:** no NCT trials found for this disease.

---

## 13. Prevention

- **Primary:** genetic counseling. The recurrence risk is 25% for carrier parents (autosomal recessive).
- **Secondary:** cascade testing of relatives, plus early lipid and coronary assessment of homozygotes.
- **Tertiary:** aggressive cardiovascular risk management, not smoking and a heart-healthy lifestyle (general recommendations, not disease-specific evidence).
- **Vaccination and public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal equivalent was found; I did not check OMIA directly.
- APOA1 and APOC3 are conserved in mammals, and the Apoa1/Apoc3/Apoa4 cluster is conserved in Mus musculus (NCBITaxon:10090).
- There is no zoonotic potential.

---

## 15. Model Organisms

No mouse with the same inversion, and no Apoa1/Apoc3 double knockout, was found in my searches.

| Model | Key findings | Recapitulation |
|---|---|---|
| **Apoa1 knockout mouse** (Williamson et al., PNAS 1992, PMID 1496008) | "Marked reduction of HDL cholesterol"; total cholesterol about one-third of normal and HDL-C about one-fifth (search summary) | Shows the HDL deficiency. Crossing with Ldlr knockouts showed *"the mere absence of plasma apoA-I does not necessarily lead to greater atherosclerosis"* (search summary), unlike the human disease |
| **Apoc3 knockout mouse** (Maeda et al., J Biol Chem 1994;269:23610–23616; PMID not verified) | Hypotriglyceridemia, protection from postprandial hypertriglyceridemia, faster chylomicron clearance | Shows the low triglycerides |
| **Apoa1/Apoc3/Apoa4 cluster knockout** (described in a search summary; citation not retrieved) | "Marked hypoalphalipoproteinemia" | Closest model to the related three-gene deficiency |

- **Limitations:** mice carry most cholesterol in HDL, lack CETP and are naturally resistant to atherosclerosis. As a result, atherosclerosis and xanthomas are poorly modeled.
- **Resources:** MGI and IMSR, for Apoa1 and Apoc3 alleles.

---

## Sources

- Norum RA et al. N Engl J Med 1982, PMID 7078608 — https://pubmed.ncbi.nlm.nih.gov/7078608/
- Karathanasis SK, Ferris E, Haddad IA. PNAS 1987, PMID 3118360 — https://pubmed.ncbi.nlm.nih.gov/3118360/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC299257
- Karathanasis SK et al. Nature 1983;301:718 — https://www.nature.com/articles/301718a0
- Karathanasis SK, Zannis VI, Breslow JL. Nature 1983;305:823 — https://www.nature.com/articles/305823a0.pdf
- Forte TM, Nichols AV, Krauss RM, Norum RA. J Clin Invest 1984, PMID 6501564 — https://pmc.ncbi.nlm.nih.gov/articles/PMC425337/
- Santos RD et al. J Clin Lipidol 2008, PMID 21291740 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6942923/
- ClinVar RCV000019509 — https://www.ncbi.nlm.nih.gov/clinvar/RCV000019509
- OMIM 107680 (mirror) — https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/107680
- LOVD disease #06145 — https://databases.lovd.nl/shared/diseases/06145
- Crosby J et al. NEJM 2014, PMID 24941081 — https://pubmed.ncbi.nlm.nih.gov/24941081/
- Pollin TI et al. Science 2008 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2673993
- Williamson R et al. PNAS 1992, PMID 1496008 — https://pubmed.ncbi.nlm.nih.gov/1496008/
- EBI OLS4 (MONDO, HP, GO, CL, UBERON, CHEBI, NCBITaxon) — https://www.ebi.ac.uk/ols4/ ; HGNC REST — https://rest.genenames.org/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0026076` (1 mention), reported as "GARD"

35 of 38 terms resolved to a current term; the rest could not be looked up either way.