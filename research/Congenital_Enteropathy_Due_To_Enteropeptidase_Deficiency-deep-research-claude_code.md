---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:43.053258'
end_time: '2026-12-23T22:35:42.992391'
duration_seconds: 419.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Enteropathy Due To Enteropeptidase Deficiency
  mondo_id: MONDO:0009173
  category: Mendelian
  causal_genes: TMPRSS15
  omim_id: OMIM:226200
  synonyms: congenital enterokinase deficiency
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
  num_turns: 23
  total_cost_usd: 1.615804045
  session_id: b34b1e1a-6daa-424e-a2d4-45e29f31fa78
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 68
  retrieval_calls: 65
  assistant_text_blocks: 1
citation_count: 0
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 10
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 23
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 21
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0005903
    reported_labels:
    - brush border
    - Subcellular level:** apical **plasma membrane / brush border
    ontology_label: brush border
  not_configured: 3
  not_configured_terms:
  - OMIM:226200
  - ORPHA:168601
  - MGI:1197523
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Enteropathy Due To Enteropeptidase Deficiency
- **MONDO ID:** MONDO:0009173 (if available)
- **Causal gene(s):** TMPRSS15
- **OMIM:** OMIM:226200
- **Synonyms:** congenital enterokinase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Enteropathy Due To Enteropeptidase Deficiency** covering all of the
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

# Research Report: Congenital Enteropathy Due to Enteropeptidase Deficiency (Enterokinase Deficiency)

**MONDO:0009173 · OMIM:226200 · Orphanet ORPHA:168601 · Causal gene: *TMPRSS15* (formerly *PRSS7 / ENTK*, encoding proenteropeptidase/proenterokinase)**

*Scope and interpretation note:* This report concerns the autosomal-recessive digestive disorder caused by biallelic loss-of-function variants in **TMPRSS15** on chromosome 21q21.1 — the gene encoding enteropeptidase (enterokinase), the brush-border enzyme that activates pancreatic trypsinogen. The synonym "congenital enterokinase deficiency" and the newer preferred name "congenital enteropathy due to enteropeptidase deficiency" refer to the same entity; the two gene names *PRSS7* (older OMIM usage) and *TMPRSS15* (current HGNC symbol) denote one gene. This is an ultra-rare Mendelian disorder (~10 molecularly or biochemically documented cases worldwide), so for many template sections (proteomics, metabolomics, epigenetics, GWAS, single-cell/spatial omics, large-cohort epidemiology, formal QoL instruments, veterinary natural disease) **no disease-specific data exist**, and those sections say so rather than being filled from general knowledge.

A persistent proxy block prevented direct retrieval of OMIM, MedGen, PMC full texts (behind reCAPTCHA), Orphanet, and PhenoDis pages during this session. Primary evidence below comes from the Frontiers in Genetics 2020 full text (PMC7517701), NCBI E-utilities PubMed abstracts (public domain), and web-search summaries of OMIM/Orphanet/KEGG. Claims resting only on a search-engine summary (not a retrieved primary document) are flagged.

---

## 1. Disease Information

Enterokinase deficiency (EKD) / congenital enteropeptidase deficiency is **"a rare autosomal recessively inherited disorder mainly characterized by diarrhea, hypoproteinemia and failure to thrive in infancy"** (Wang et al. 2020, *Front Genet*, PMID 33061943; PMC7517701). It results from deficient activity of **enteropeptidase (enterokinase, EC 3.4.21.9)**, the intestinal brush-border serine protease that activates pancreatic trypsinogen to trypsin; the loss of this activating step produces a generalized failure of pancreatic protease activation and consequent protein (and secondarily fat) maldigestion (PMC7517701).

**Key identifiers:**
- MONDO: MONDO:0009173
- OMIM: 226200 (disease); gene OMIM 606635 (*PRSS7/TMPRSS15*)
- Orphanet: ORPHA:168601 (prevalence listed as "no data available"; rare; autosomal recessive; neonatal onset) *(web-search summary of Orphanet mirror)*
- ICD-10: K90.8; ICD-11: DA96.0.Y *(per KEGG DISEASE H00988, web-search summary)*
- KEGG DISEASE: H00988
- MedGen: Concept C0268416 / UID 82802
- NCBI Gene: 5651 (human *TMPRSS15*)

**Synonyms / alternative names:** congenital enterokinase deficiency; enterokinase deficiency (EKD); congenital enteropeptidase deficiency; enteropeptidase deficiency; proenteropeptidase deficiency.

**Information source type:** Disease-level knowledge here is **aggregated from individual published case reports and small case series** (approximately 10 documented patients since 1969) plus gene/variant databases — not from EHR-scale datasets or registries. There is no disease registry.

---

## 2. Etiology

**Primary cause (genetic):** Biallelic (homozygous or compound heterozygous) **loss-of-function variants in *TMPRSS15*** are the molecular cause. Holzinger et al. (2002, *Am J Hum Genet* 70:20–25, PMID 11719902) provided the first molecular proof, concluding that **"proenteropeptidase-gene mutations are the primary cause of congenital enteropeptidase deficiency."** They characterized the gene (25 exons, ~88 kb) and found, in three patients from two families, compound heterozygous nonsense mutations **S712X/R857X** in two affected siblings, and a nonsense (**Q261X**) plus frameshift (**FsQ902**) allele in the third — **"all four alleles were predicted null"** (PMID 11719902).

**Risk factors:**
- *Genetic:* The only established risk factor is inheritance of two pathogenic *TMPRSS15* alleles. No susceptibility loci or GWAS associations exist (the disorder is monogenic/Mendelian). **Consanguinity** and being born to two carriers raise risk, as for any autosomal-recessive condition (general AR principle; no disease-specific consanguinity study retrieved).
- *Environmental / demographic:* None established as causal. However, **intercurrent factors can unmask or worsen the phenotype** — Wang et al. (2020) attributed their patient's severe, fatal course to **infection, breast-milk withdrawal (switch to formula), and delayed trypsin therapy**, proposing these as decompensating triggers rather than causes (PMC7517701). Age (infancy) and the dietary protein load are modifying contexts. Sex is not a risk factor (AR; both sexes affected).

**Protective factors:**
- *Genetic:* No validated protective alleles. Of note, c.1921G>A was found **homozygous in 3 individuals in gnomAD v2.1.1**, which Wang et al. interpreted as evidence that some alleles retain **residual enzyme activity** sufficient to avoid overt disease (PMC7517701) — i.e., residual activity is functionally "protective" against the severe phenotype.
- *Environmental:* **Pancreatic enzyme replacement** and adequate protein nutrition prevent manifestations (treatment, not primary prevention). No dietary/lifestyle protective factor is otherwise established.

**Gene–environment interactions:** No formal GxE studies. The clinical literature implies a genotype × dietary-protein-load × intercurrent-illness interaction determining severity and timing of decompensation (PMC7517701). Evidence is inferential (single-case reasoning), not demonstrated.

---

## 3. Phenotypes

Phenotype frequencies below are summarized from Wang et al. (2020), who aggregated the ~10 reported patients: **"All the reported patients presented with diarrhea, hypoproteinemia and no increase in weight… and 50% of the affected children had vomiting, edema and anemia"** (PMC7517701). Onset is typically **neonatal/early infancy** ("almost all the patients presented at birth," per OMIM review via web-search summary).

| Phenotype | Type | Frequency | Onset / course | Suggested HPO term |
|---|---|---|---|---|
| Chronic/watery diarrhea | symptom/sign | ~100% | neonatal onset; chronic, can be episodic with feeds/illness | HP:0002028 (Chronic diarrhea); HP:0002014 (Diarrhea) |
| Failure to thrive / poor weight gain | sign | ~100% | neonatal–infancy; progressive if untreated | HP:0001508 (Failure to thrive) |
| Hypoproteinemia (incl. hypoalbuminemia) | lab abnormality | ~100% (most consistent lab finding) | infancy | HP:0003075 (Hypoproteinemia); HP:0003073 (Hypoalbuminemia) |
| Edema (often generalized / hypoproteinemic) | sign | ~50% | infancy; resolves with treatment | HP:0000969 (Edema) |
| Vomiting | symptom | ~50% | infancy | HP:0002013 (Vomiting) |
| Anemia | lab abnormality | ~50% | infancy | HP:0001903 (Anemia) |
| Fat malabsorption / steatorrhea | sign/lab | variable (reported) | infancy | HP:0002570 (Steatorrhea); HP:0002024 (Malabsorption) |
| Electrolyte disturbance (e.g., hypokalemia, hyponatremia), metabolic acidosis, dehydration | lab/sign | case-level | acute decompensations | HP:0002900 (Hypokalemia); HP:0001942 (Metabolic acidosis) |

- *Severity / progression:* Highly variable — from fatal infantile decompensation (Wang et al. 2020 proband died ~2 weeks after discharge when trypsin therapy was not given in time) to good growth on enzyme replacement with near-normal later childhood (Ghishan et al. 1983, PMID 6347801). Some patients **relapsed in adolescence and improved with increased enzyme dose** (Hadorn 1975). Characteristically, **in adulthood patients have normal body weight and no GI symptoms even off enzyme supplements** (Holzinger 2002 / OMIM, web-search summary).
- *2025 case (Li et al., PMID 39944319):* a 2-month-old female with **chronic diarrhea, vomiting, pallor, edema, skin lesions, poor weight gain, anemia, hypoalbuminemia, and multiorgan damage.**
- *Quality-of-life impact:* No formal QoL instrument data (EQ-5D/SF-36/PROMIS) exist for this ultra-rare disease. Untreated, the protein-energy malnutrition is life-threatening and affects growth and (per one report) development; with timely enzyme replacement, QoL and development normalize (Ghishan 1983; Li 2025).

---

## 4. Genetic / Molecular Information

**Causal gene:** *TMPRSS15* (transmembrane serine protease 15; prior symbols *PRSS7*, *ENTK*), chromosome **21q21.1**; gene OMIM 606635; NCBI Gene 5651. Per Wang et al. (2020): gene **"total length of 134.54 kb, containing 25 exons and encoding 1019 amino acids"** (PMC7517701) — note Holzinger (2002) cited 25 exons / ~88 kb (PMID 11719902); the discrepancy reflects differing boundary definitions. *(The HGNC CURIE could not be verified online this session and is therefore not asserted.)*

**Encoded protein:** enteropeptidase, **"a type II transmembrane serine protease, which is expressed only at the brush border of the proximal small intestine"** (PMC7517701). It comprises a transmembrane anchor, a heavy chain with multiple domains (SEA, LDLR-class A, C1r/s, MAM, MSCR/SRCR repeats), and a C-terminal light chain **serine protease domain with the His/Asp/Ser catalytic triad** (PMC7517701).

**Pathogenic variants reported (literature/HGMD/ClinVar):** Wang et al. note **"only four variants have been described in the TMPRSS15 gene"** in HGMD, with ClinVar adding **c.151_155del and c.1428+2T>G** (no clinical data) (PMC7517701); a later review cited by the 2025 report counts ~12 HGMD variants, predominantly nonsense/frameshift (web-search summary). Documented alleles (HGVS as reported):

| Variant (cDNA) | Protein | Type | Source |
|---|---|---|---|
| c.2135C>G | p.Ser712* (S712X) | nonsense | Holzinger 2002 (PMID 11719902); Zheng 2009 — per PMC7517701 |
| c.2569C>T | p.Arg857* (R857X) | nonsense | Holzinger 2002 (PMID 11719902) |
| c.781C>T | p.Gln261* (Q261X) | nonsense | Kitamoto 1994 / Holzinger 2002 — per PMC7517701 |
| c.2707_2708del | p.Val903Phefs*29 (FsQ902) | frameshift | Kitamoto / Holzinger 2002 — per PMC7517701 |
| c.1921G>A | p.Glu641Lys; functionally a **splice-donor disruptor → exon 16 skipping → in-frame p.Ala594_Pro640del** | splice/missense | Wang 2020 (PMC7517701); rs2273204, gnomAD v2.1.1 355/282,370, 3 homozygotes |
| c.2396T>A | p.Val799Asp (serine-protease domain) | missense | Wang 2020 (PMC7517701); rs764937713, gnomAD 2/251,488 |
| c.2611C>T | p.Arg871Ter | nonsense | Li 2025 (PMID 39944319) |
| c.1584_1585insCTTT | p.Glu529LeufsTer2 | frameshift | Li 2025 (PMID 39944319) |
| c.151_155del; c.1428+2T>G | — | del / splice | ClinVar, per PMC7517701 |

**Variant classification:** Predominantly **pathogenic null alleles** — Holzinger: **"all four alleles were predicted null… a gene product not containing the active site of the enzyme"** (PMID 11719902). Wang et al. applied ACMG/AMP criteria but the retrieved text did not list final codes.

**Functional consequences (loss of function):** Wang et al.'s minigene assay showed c.1921G>A causes **exon-16 skipping** ("Minigene_TMPRSS15_ex16-MUT yielded only one smaller RT-PCR product (estimated 263 bp) corresponding to exon exclusion"), producing a 47-aa in-frame deletion in the LDLR domain; and p.Val799Asp **"caused a 29% decrease in total EK expression"** with **"activities of EK_Val_799_Asp decreased by 37%, compared with that of EK_WT"** (PMC7517701). Mechanism = **loss of function** (reduced/absent trypsinogen-activating protease activity).

**Allele frequencies:** c.1921G>A (rs2273204) 355/282,370 in gnomAD v2.1.1 with 3 homozygotes; c.2396T>A (rs764937713) 2/251,488 (PMC7517701). Others are private/novel.

**Somatic vs germline:** All germline. Not a somatic/cancer gene in this context.

**Modifier genes:** None identified. Residual enteropeptidase activity of hypomorphic alleles is the main severity modifier (PMC7517701).

**Epigenetics / chromosomal abnormalities:** No disease-specific methylation/histone data; no recurrent chromosomal abnormality (point mutations/indels only). **Not applicable / no data.**

Suggested ontology: **GO:0004252 (serine-type endopeptidase activity)**; **GO:0031638 (zymogen activation)**.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation / occupational exposure:** None causal — this is a monogenic disorder. **Not applicable.**
- **Lifestyle factors:** Not applicable to disease causation. Dietary **protein load** and feeding type (breast milk vs formula) modulate symptom expression; breast-milk withdrawal was a proposed decompensation trigger in one fatal case (PMC7517701).
- **Infectious agents:** No infectious cause. **Intercurrent infection can precipitate acute decompensation** (PMC7517701), but is a trigger, not an etiologic agent.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. Biallelic loss-of-function *TMPRSS15* variants (nonsense, frameshift, splice, or activity-reducing missense) **lead to** absent or markedly reduced functional enteropeptidase protein at the small-intestinal brush border (demonstrated: predicted null alleles, Holzinger 2002 PMID 11719902; reduced expression/activity, Wang 2020 PMC7517701).
2. Deficient brush-border enteropeptidase **results in** failure to cleave the trypsinogen activation peptide (the Asp-Asp-Asp-Asp-Lys / DDDDK motif) — i.e., trypsinogen is not converted to active trypsin (enzymatic step established for enteropeptidase; Yang et al. 2022 *Nat Commun* s41467-022-34364-9; Lu et al. 1999 *J Mol Biol*, PDB 1EKB).
3. Absent trypsin **leads to** failure of the downstream activation cascade: trypsin normally autoactivates more trypsinogen and activates **chymotrypsinogen, proelastase, procarboxypeptidase A/B, and prolipase/colipase** (PMC7517701). Hence a near-global deficiency of active pancreatic proteases (and, functionally, impaired lipase activation).
4. Loss of luminal protease activity **results in** severe **protein maldigestion/malabsorption** (and secondary fat maldigestion → steatorrhea).
5. Protein malabsorption **leads to** hypoproteinemia/hypoalbuminemia → reduced plasma oncotic pressure → **edema**; and to protein-energy malnutrition → **failure to thrive**; osmotic/maldigestive **diarrhea**; and **anemia** (multifactorial, nutritional) (PMC7517701; OMIM review).
6. In decompensation (infection, feeding change, no therapy), the chain **results in** dehydration, electrolyte/acid–base derangement, multiorgan dysfunction, and potentially death (Wang 2020 proband; Li 2025 described "multiorgan damage").

*Branch / therapeutic bypass:* Exogenous **pancreatic enzyme replacement supplies active trypsin and other proteases downstream of the block**, restoring digestion and reversing steps 4–6 — explaining why "the reported patients responded well to pancreatic enzyme replacement therapy" (PMC7517701; Ghishan 1983).

**Molecular pathway / biochemistry:** The defect is a specific **enzyme deficiency** in the proteolytic zymogen-activation cascade of digestion (upstream = enteropeptidase loss; downstream = inactive pancreatic protease pool). Suggested **GO:0031638 (zymogen activation)**, **GO:0006508 (proteolysis)**, **GO:0004252 (serine-type endopeptidase activity)**.

**Protein dysfunction:** loss of function via truncation (no catalytic serine-protease light chain), in-frame domain deletion (LDLR domain), or reduced expression/catalytic activity of the serine-protease domain (PMC7517701). Structural basis of normal catalysis: a basic exosite (Lys99 in bovine enzyme) binds the tetra-aspartate of the trypsinogen activation peptide — **"a unique basic exosite… has evolved to facilitate the cleavage of its physiological substrate, trypsinogen"** (Lu et al. 1999, PDB 1EKB).

**Cellular/tissue, immune, metabolic:** Primary cellular site = **enterocyte brush border** of proximal small intestine. Secondary tissue injury = villous atrophy/injury from prolonged diarrhea/malnutrition (Wang et al. invoked "villus injury"). No autoimmune/inflammatory primary mechanism; inflammation is secondary. Metabolic consequence = protein-energy malnutrition. No oxidative-stress/fibrosis mechanism established.

**Molecular profiling / advanced technologies (transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, CRISPR/RNAi screens, multi-omics):** **No disease-specific datasets available.** The only functional "omics-adjacent" work is the targeted minigene splicing assay and enzyme-activity/expression assays in Wang et al. 2020 (PMC7517701).

Cell type: **CL:0019033 (enterocyte)**. Anatomy: **UBERON:0012424 (brush border layer)**; cellular component **GO:0005903 (brush border)**.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** **Small intestine, proximal (duodenum/jejunum)** — the brush border where enteropeptidase is normally expressed (PMC7517701). **UBERON:0002114 (duodenum)**; **UBERON:0002108 (small intestine)**. Secondary/body-system effects are systemic (nutritional): growth, hematologic (anemia), and fluid balance (edema). Primary body system: **digestive**.
- **Secondary organ involvement:** multiorgan dysfunction in severe decompensation (Li 2025, PMID 39944319). The pancreas is structurally and functionally normal (pancreatic zymogens are produced but not activated) — this is a **downstream** functional failure, not pancreatic disease.
- **Tissue/cell level:** intestinal **epithelium**; specifically **enterocytes (CL:0019033)** and their **brush border / microvillar apical membrane**. Villous injury (secondary) affects the **intestinal villus (UBERON:0001213)**.
- **Subcellular level:** apical **plasma membrane / brush border (GO:0005903)**; enteropeptidase is a type II transmembrane protein that **"colocalized with the Na+/K+-ATPase (a plasma membrane marker)"** (PMC7517701).
- **Localization / lateralization:** Diffuse along the proximal small-bowel mucosa; **not lateralized** (bilaterality not applicable to a midline tubular organ).

---

## 8. Temporal Development

- **Onset:** **Congenital / neonatal–early-infantile.** OMIM review: nearly all patients present at birth with diarrhea and failure to thrive (web-search summary); the 2025 case presented at **2 months** (PMID 39944319); the 2020 case had diarrhea in the second year of life (later, atypical; PMC7517701). Pattern: typically **chronic from birth**, with acute decompensations.
- **Progression:** Without treatment, **progressive** malnutrition, hypoproteinemia, and (potentially fatal) decompensation. With enzyme replacement, rapid improvement.
- **Course pattern:** chronic with episodic/relapsing exacerbations (e.g., adolescent relapse improved by dose increase — Hadorn 1975, per PMC7517701).
- **Duration / natural history:** Characteristically **improves with age** — **in adulthood, normal body weight and no GI symptoms even off pancreatic supplements** (Holzinger 2002/OMIM, web-search summary); Ghishan 1983 infant was "normal… and no longer needs pancreatic extract" at 44 months (web-search summary).
- **Remission:** **Treatment-induced** symptom remission on enzyme replacement; apparent **spontaneous attenuation** with maturation (older children/adults). Critical window = infancy, when prompt diagnosis and enzyme replacement prevent death and growth failure.

---

## 9. Inheritance and Population

- **Epidemiology:** Ultra-rare. Orphanet prevalence: **"no data available"** (ORPHA:168601, web-search summary). Literature counts: **"approximately 10 cases have been reported worldwide thus far"** (Wang et al. 2020, PMC7517701); Ghishan (1983) reviewed **8 previously reported patients** (PMID 6347801). No reliable incidence/prevalence per 100,000.
- **Inheritance pattern:** **Autosomal recessive** (OMIM 226200; Holzinger 2002, PMID 11719902).
- **Penetrance / expressivity:** Presumed high penetrance for biallelic null genotypes; **expressivity is variable** (from fatal infantile disease to milder, age-attenuating courses), likely driven by residual enzyme activity and environmental triggers (PMC7517701).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects:** None reported; no established founder mutation. Carrier frequency not formally estimated (consistent with rarity; some alleles like rs2273204 are relatively common in gnomAD but likely hypomorphic).
- **Consanguinity:** Expected to increase risk (AR); not quantified in a disease-specific study.
- **Population demographics:** Reported across Western European, Japanese, and Chinese patients — no established ethnic predilection. **Geographic distribution:** sporadic, worldwide. **Sex ratio:** affects both sexes (reported patients include males and females); no sex bias expected (AR, autosome 21). **Age distribution:** predominantly infants/young children at diagnosis.

---

## 10. Diagnostics

**Functional/biochemical gold standard:** Demonstration of **absent or very low enteropeptidase/trypsin activity in duodenal (intestinal) fluid or mucosal biopsy**, with intact pancreatic exocrine output otherwise. Ghishan (1983): **"nondetectable trypsin activity in the duodenal fluid should alert the physician to the possibility of isolated enterokinase deficiency"** (PMID 6347801). A classic confirmatory test is correction of duodenal proteolytic activity after **addition of exogenous enterokinase** to the sample.

**Laboratory findings supporting diagnosis:** hypoproteinemia/hypoalbuminemia (most consistent), anemia, electrolyte disturbances; fecal fat may be increased (steatorrhea). LOINC-type analytes: serum total protein, serum albumin (quantitative), fecal fat. Suggested HPO: HP:0003075, HP:0003073.

**Distinguishing normal results (rule-outs):** **Normal sweat chloride** (excludes cystic fibrosis) and **normal small-intestinal histology** with undetectable duodenal trypsin point to enterokinase deficiency (Ghishan 1983, PMID 6347801). Abdominal imaging and routine histopathology are typically unremarkable (Wang 2020: "no obvious abnormality" on CT or pathology; PMC7517701).

**Genetic testing:** **Molecular confirmation of biallelic *TMPRSS15* variants** by sequencing. **Whole-exome sequencing (WES)** diagnosed the 2025 case (Li et al., PMID 39944319), and the authors emphasize **"genetic analysis may aid early diagnosis when zymogen activation testing is unavailable"** (PMID 39944319). WES/WGS or a **single-gene / congenital-diarrhea–enteropathy gene panel** including *TMPRSS15* are appropriate. Karyotype, FISH, CMA, mtDNA, and repeat-expansion testing are **not indicated** (point mutations/indels in a single nuclear gene).

**Omics-based diagnostics:** Not applicable beyond the WES approach above; no proteomic/metabolomic/epigenomic clinical assay exists for this disorder.

**Clinical criteria / differential diagnosis:** No formal society diagnostic criteria. Differentials include **cystic fibrosis** (sweat chloride normal here), **primary pancreatic exocrine insufficiency / Shwachman-Diamond**, **congenital trypsinogen deficiency**, other **congenital diarrheas and enteropathies** and protein-losing enteropathies, cow's-milk protein allergy, and infectious/immunodeficiency-related chronic diarrhea. The combination of neonatal failure to thrive, hypoproteinemia/edema, diarrhea, **normal sweat chloride, normal intestinal histology, and absent duodenal trypsin corrected by added enterokinase** is characteristic (Ghishan 1983, PMID 6347801).

**Screening:** Not part of newborn screening. **Carrier/cascade testing** of relatives is possible once the familial *TMPRSS15* variants are known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Generally **good with timely treatment**, but **untreated/decompensated infantile disease can be fatal** — the Wang et al. (2020) proband **died ~2 weeks after discharge** after trypsin therapy was suspended (PMC7517701). No formal 5-/10-year survival statistics (too few cases).
- **Morbidity/function:** Without treatment, severe protein-energy malnutrition, growth failure, and (in at least one report) developmental delay. With treatment, morbidity is low.
- **Disease course / recovery:** Marked recovery on pancreatic enzyme replacement — Li et al. 2025: **"The clinical symptoms dramatically improved following pancreatic enzyme replacement"**, with **normal development and no recurrence at one-year follow-up** (PMID 39944319). Ghishan (1983): all reported patients responded to enzyme replacement (PMID 6347801). The disorder tends to **attenuate with age**, with normal adult weight and no symptoms even off supplements (Holzinger 2002/OMIM, web-search summary).
- **Prognostic factors:** Timeliness of diagnosis and enzyme replacement; presence/absence of intercurrent illness; residual enzyme activity (genotype). No molecular prognostic biomarker validated.
- **QoL measures:** No disease-specific or standardized instrument data.

---

## 12. Treatment

- **Mainstay — pancreatic enzyme replacement therapy (PERT):** Oral **pancreatic extract/pancrelipase** supplies exogenous proteases (trypsin, chymotrypsin) and lipase, bypassing the enteropeptidase block. Uniformly effective in reported patients (Ghishan 1983, PMID 6347801; Li 2025, PMID 39944319; PMC7517701). Suggested NCIT: **NCIT:C29345 (Pancrelipase)**. Some patients need **dose escalation** (e.g., adolescent relapse improved on higher dose — Hadorn 1975, per PMC7517701).
- **Supportive/nutritional care:** correction of dehydration, electrolytes and acid–base; protein/caloric repletion; treatment of anemia; management of intercurrent infection; in acute illness, hydrolyzed/elemental formula and IV nutrition were used (PMC7517701). Early, adequate protein nutrition plus enzymes drives catch-up growth.
- **Pharmacogenomics / targeted / gene / cell / RNA / immunotherapy:** **None applicable or reported.** No gene therapy, ASO, or disease-modifying molecular therapy exists; PERT is enzyme-substitution therapy.
- **Surgical/interventional:** None specific (one patient coincidentally had infant anal-stenosis surgery; unrelated to EKD mechanism — PMC7517701).
- **Experimental / clinical trials:** No EKD-specific registered trials identified.
- **Adverse events:** PERT carries the general class risks (e.g., high-dose fibrosing colonopathy in pancreatic insufficiency); no EKD-specific adverse-event dataset.
- **Treatment strategy:** Suspected diagnosis → start PERT with nutritional support → titrate to control diarrhea/restore growth and serum protein → taper as tolerated with age. Personalized/genotype-guided dosing is not established.

---

## 13. Prevention

- **Primary prevention:** Not possible for the genetic defect. Relevant preventive care = **genetic counseling** for at-risk couples, carrier testing, and (where desired) **prenatal or preimplantation genetic testing** once familial *TMPRSS15* variants are known (standard AR counseling; no disease-specific guideline retrieved).
- **Secondary prevention (early detection):** Prompt recognition of neonatal diarrhea + hypoproteinemia/edema → early biochemical/genetic diagnosis → early PERT prevents malnutrition and death. Not part of population newborn screening.
- **Tertiary prevention:** Adequate PERT dosing and nutrition, prompt treatment of intercurrent infections and feeding changes to prevent decompensation (lesson of the fatal 2020 case, PMC7517701).
- **Immunization / public-health / environmental interventions / prophylactic drugs:** Not applicable (non-infectious, non-environmental monogenic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Enteropeptidase is conserved across vertebrates; orthologs characterized in **mouse (*Tmprss15/Prss7*, MGI:1197523)**, cattle (bovine enteropeptidase — the classic biochemistry/structure model, PDB 1EKB, Lu et al. 1999), and others. Human gene NCBI 5651; mouse ortholog function: "proteolytically activates the pancreatic proenzyme trypsinogen, converting it into trypsin" (web-search summary; MGI/IMPC). *(Species NCBITaxon CURIEs not independently verified this session and so not asserted.)*
- **Natural disease in other species:** **No naturally occurring enteropeptidase-deficiency disease is documented** in companion animals or wildlife in the retrieved sources (no OMIA entry retrieved). **Not applicable / no data.**
- **Comparative biology:** The trypsinogen-activation function is evolutionarily conserved; bovine enteropeptidase is the historical model for the enzyme's mechanism and the DDDDK cleavage specificity (Lu 1999). Cross-species substrate recognition differs (human vs bovine enteropeptidase show species-specific activation-peptide requirements, per cryo-EM/mutagenesis work, Yang 2022).
- **Zoonotic / transmission:** Not applicable (non-communicable).

---

## 15. Model Organisms

- **Mouse (*Tmprss15/Prss7*; MGI:1197523):** Knockout resources exist via **IMPC/KOMP** — alleles **Tmprss15^tm1a(KOMP)Wtsi** and **Tmprss15^tm2a(KOMP)Wtsi** (reporter-tagged, conditional-ready) (mousephenotype.org, MGI:1197523; web-search summary). IMPC phenotyping reportedly found significant impact in 4 of ~24 physiological systems, with reported phenotypes including **decreased body weight, increased circulating amylase, and increased blood urea nitrogen** (web-search summary) — directionally consistent with maldigestion/malnutrition, though not a published disease-recapitulation study.
- **Model types available:** knockout/conditional (IMPC); the enzyme is also extensively studied **in vitro** (recombinant human/bovine enteropeptidase; minigene splicing assays and activity assays in HEK/A549/HeLa, Wang 2020, PMC7517701). No zebrafish/Drosophila/C. elegans disease model retrieved.
- **Phenotype recapitulation / limitations:** No peer-reviewed study was retrieved that formally characterizes a *Tmprss15*-null mouse as a faithful model of the human infantile enteropathy; IMPC data are high-throughput screen-level. The age-dependent attenuation seen in humans and the dependence on dietary/environmental triggers may not be captured. Treat model-based mechanism claims as **in vitro / screen-level**, not validated in-vivo disease models.
- **Resources:** MGI (MGI:1197523), IMPC/KOMP (mousephenotype.org). Historical mouse enterokinase characterization: Yuan X et al., *Am J Physiol* 1998 (cited in MGI as J:45786; not independently retrieved).

---

## Evidence Summary & Key Citations

| PMID / ID | Citation | Evidence type |
|---|---|---|
| 11719902 | Holzinger A, et al. *Am J Hum Genet.* 2002;70(1):20–25. Mutations in the proenteropeptidase gene are the molecular cause of congenital enteropeptidase deficiency. (PMC384888; DOI 10.1086/338456) | Human genetic (causal gene proof: S712X, R857X, Q261X, FsQ902) |
| 33061943 | Wang L, et al. *Front Genet.* 2020;11:538778. Novel Compound Heterozygous TMPRSS15 Gene Variants Cause Enterokinase Deficiency. (PMC7517701; DOI 10.3389/fgene.2020.538778) | Human genetic + in vitro functional (splicing, expression −29%, activity −37%) |
| 39944319 | Li Y, Li R, et al. *Front Pediatr.* 2025;13:1484208. Enterokinase deficiency associated with novel TMPRSS15 gene mutations: a case report. (PMC11814156; DOI 10.3389/fped.2025.1484208) | Human clinical + WES (c.2611C>T/p.Arg871Ter; c.1584_1585insCTTT/p.Glu529LeufsTer2) |
| 6347801 | Ghishan FK, et al. *Gastroenterology.* 1983;85(3):727–731. Isolated congenital enterokinase deficiency. Recent findings and review. | Human clinical + literature review (8 prior cases; diagnostic criteria) |
| 1999 (Lu) | Lu D, et al. *J Mol Biol.* 1999 (PDB 1EKB) | Structural/biochemical (bovine enteropeptidase, DDDDK exosite) |
| 2022 (Yang) | Yang J, et al. *Nat Commun.* 2022;13:s41467-022-34364-9 | Structural (full-length human enteropeptidase cryo-EM, trypsinogen complex) |

*Historical sources cited within the above but not independently retrieved this session: Hadorn et al. 1969 (first description); Haworth et al. 1971, 1975 (families later genotyped by Holzinger); Kitamoto et al. 1994/1995; Zheng et al. 2009. PMIDs circulating in secondary summaries for these were not verified and are therefore not asserted here.*

**Ontology terms suggested (verified via EBI OLS this session unless noted):** MONDO:0009173; HP:0002014 (Diarrhea), HP:0002028 (Chronic diarrhea), HP:0001508 (Failure to thrive), HP:0003075 (Hypoproteinemia), HP:0003073 (Hypoalbuminemia), HP:0000969 (Edema), HP:0002013 (Vomiting), HP:0001903 (Anemia), HP:0002570 (Steatorrhea), HP:0002024 (Malabsorption), HP:0002900 (Hypokalemia), HP:0001942 (Metabolic acidosis); GO:0031638 (zymogen activation), GO:0004252 (serine-type endopeptidase activity), GO:0006508 (proteolysis), GO:0005903 (brush border); UBERON:0002114 (duodenum), UBERON:0002108 (small intestine), UBERON:0012424 (brush border layer), UBERON:0001213 (intestinal villus); CL:0019033 (enterocyte); NCIT:C29345 (Pancrelipase). *(HGNC CURIE for TMPRSS15 and NCBITaxon CURIEs could not be verified online this session and are intentionally omitted rather than guessed.)*

**Principal gaps / "no data" for this disease:** formal prevalence/incidence; penetrance/carrier-frequency estimates; GWAS/modifier loci; epigenetics; transcriptomic/proteomic/metabolomic/lipidomic/single-cell/spatial profiling; validated QoL instruments; registered clinical trials; naturally occurring animal disease (OMIA); and a published in-vivo disease-recapitulating animal model.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 22 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0005903` (3 mentions) - the report calls it "brush border", "Subcellular level:** apical **plasma membrane / brush border"; GO calls it **brush border**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005903` - called "brush border", "Subcellular level:** apical **plasma membrane / brush border"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:226200` (1 mention)
- `ORPHA:168601` (3 mentions), reported as "prevalence listed as "no data available"; rare; autosomal recessive; neonatal onset"
- `MGI:1197523` (4 mentions), reported as "Resources:** MGI"