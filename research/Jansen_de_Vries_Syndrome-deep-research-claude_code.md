---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:46:24.743550'
end_time: '2026-12-24T16:53:33.719089'
duration_seconds: 428.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Jansen de Vries Syndrome
  mondo_id: MONDO:0044318
  category: Mendelian
  causal_genes: PPM1D
  omim_id: OMIM:617450
  synonyms: Jansen-de Vries syndrome; JdVS; IDDGIP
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
  web_search_requests: 14
  num_turns: 33
  total_cost_usd: 1.871830615
  session_id: 9e9e5c60-9c52-4b18-80ee-de3c30dad5ce
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - Read
  tool_calls: 73
  retrieval_calls: 65
  assistant_text_blocks: 6
citation_count: 12
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  relevance_assessed: 13
  on_topic: 5
  unresolved_references:
  - DOI:10.1016/j.ajhg.2017.02.005
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 3
  not_configured_terms:
  - ORPHA:653767
  - MGI:1858214
  - MGI:2179128
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Jansen de Vries Syndrome
- **MONDO ID:** MONDO:0044318 (if available)
- **Causal gene(s):** PPM1D
- **OMIM:** OMIM:617450
- **Synonyms:** Jansen-de Vries syndrome; JdVS; IDDGIP
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Jansen de Vries Syndrome** covering all of the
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

The PMC full-text fetches hit a CAPTCHA. Let me check the proxy README for the recommended fix, and gather more data meanwhile.

The README needs permission I can't self-grant. Let me route around the PMC CAPTCHA using alternate open-access hosts (ICR repository, Europe PMC, bioRxiv) and gather remaining data.

Let me try the README once more and route around via the EBI Europe PMC REST API (different host) plus the open bioRxiv and Frontiers full texts.

Let me use the web-fetch agent for the EBI Europe PMC REST API and the open-access bioRxiv/Frontiers texts.

I have strong bibliographic and clinical data. Let me verify a set of ontology term IDs (HPO/GO/UBERON/CL/CHEBI) via the EBI OLS API so I only cite looked-up identifiers.

I now have enough verified material to write the report. Note that the full texts of the two primary papers (PMC), a bioRxiv iPSC preprint, and a clinical database page were blocked by CAPTCHA/proxy refusal; I worked from their abstracts (via the Europe PMC/EBI API), from PubMed-indexed metadata, reviews, and authoritative summary resources, and I flag sections where primary-text detail was therefore unavailable.

---

# Research Report: Jansen–de Vries Syndrome (PPM1D)

**Interpretation note:** This report covers the neurodevelopmental disorder caused by germline truncating variants in **PPM1D** (gene MIM 605100), catalogued as **MONDO:0044318**, OMIM #617450. Its formal MONDO/OMIM label is "intellectual developmental disorder with gastrointestinal difficulties and high pain threshold" (IDDGIP); "Jansen–de Vries syndrome" (JdVS) is the eponymous clinical name. The causal gene throughout is **PPM1D** (HGNC:9277), also known as WIP1/PP2Cδ. This is distinct from PPM1D's well-known role as a *somatic* oncogene/clonal-hematopoiesis gene; the two settings share the same exon-6 mutation hotspot but differ in origin (see §4 and §6).

A repeating theme, important for the whole entry: the germline JdVS-causing variants, the germline cancer-predisposition variants, and the somatic clonal-hematopoiesis variants are **the same class of C-terminal truncating mutations in exons 5–6** of PPM1D, producing a stable, catalytically active, gain-of-function truncated protein.

---

## 1. Disease Information

**Overview.** Jansen–de Vries syndrome is a rare autosomal dominant syndromic neurodevelopmental disorder caused by de novo (or, less often, inherited) truncating variants in the last two exons (exons 5 and 6) of *PPM1D*. The core picture is global developmental delay/intellectual disability with speech delay, infantile hypotonia and feeding problems, a characteristic behavioral profile (hypersocial/outgoing affect with prominent anxiety), gastrointestinal difficulties (constipation, cyclic vomiting), a high pain threshold, hyperacusis, and a recognizable facial gestalt ([MedlinePlus, Jansen–de Vries syndrome](https://medlineplus.gov/genetics/condition/jansen-de-vries-syndrome); Jansen et al. 2017, PMID 28343630; Wojcik et al. 2023, PMID 37183572).

It was first delineated in 2017 by Jansen et al. in 14 individuals and initially termed "intellectual developmental disorder with gastrointestinal difficulties and high pain threshold" (IDDGIP), later renamed Jansen–de Vries syndrome (Jansen et al., *Am J Hum Genet* 2017;100(4):650–658, PMID 28343630, DOI 10.1016/j.ajhg.2017.02.005).

**Key identifiers (retrieved this session):**
- OMIM (disease): **617450**
- MONDO: **MONDO:0044318** — label "intellectual developmental disorder with gastrointestinal difficulties and high pain threshold"; exact synonym "Jansen de Vries syndrome" (EBI OLS4 MONDO record)
- Orphanet: **ORPHA:653767** (MONDO xref)
- GARD: **0025892**; MedGen: **C1385744 / 1385744**; UMLS: **C4479517** (MONDO xrefs)
- Causal gene: **PPM1D**, HGNC:9277, gene MIM 605100
- ICD-10/ICD-11: a specific code was **not retrieved** in this session; MONDO's record did not list an ICD xref. (Likely coded under a generic ICD-11 neurodevelopmental category; not confirmed here.)
- MeSH: a dedicated MeSH descriptor was **not retrieved**.

**Synonyms:** Jansen–de Vries syndrome; JdVS; IDDGIP; intellectual developmental disorder with gastrointestinal difficulties and high pain threshold ([MedlinePlus](https://medlineplus.gov/genetics/condition/jansen-de-vries-syndrome); MONDO:0044318).

**Information source type.** Current knowledge is derived from **aggregated individual patient data** in two small clinical case series (14 individuals in 2017; 37 individuals from 34 families in 2023), plus supporting cell/mouse biology — not from population registries or EHR-scale datasets (Jansen 2017, PMID 28343630; Wojcik 2023, PMID 37183572).

---

## 2. Etiology

**Primary cause (genetic).** Monogenic. JdVS is caused by heterozygous **truncating (nonsense/frameshift) variants in exons 5–6 (the penultimate and last exons) of PPM1D**. Variants are predominantly **de novo**; a minority are inherited (autosomal dominant transmission documented in 4 of 34 families in the 2023 cohort) (Jansen 2017, PMID 28343630; Wojcik 2023, PMID 37183572).

**Genetic risk factors.** The causal variants themselves are the risk determinant; no separate susceptibility loci or modifier genes have been established. Because most cases are de novo, **advanced parental age** is a theoretical contributor to de novo mutation rate generally, but this has **not** been specifically demonstrated for PPM1D (not retrieved).

**Environmental risk factors.** None established. JdVS is a Mendelian disorder with no known environmental trigger (no evidence retrieved).

**Protective factors.** None described (not applicable/not retrieved).

**Gene–environment interactions.** None established for the germline neurodevelopmental disorder. Of note, in the *somatic* setting the homologous exon-6 truncating mutations in blood expand preferentially under the **selective pressure of chemotherapy** (a gene–environment interaction relevant to clonal hematopoiesis, not to JdVS neurodevelopment) ([Somatic mosaic truncating mutations of PPM1D in blood, PMC6594580](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6594580/)).

---

## 3. Phenotypes

Frequencies below are chiefly from the 2023 cohort of 37 individuals/34 families (Wojcik et al., *Am J Med Genet A* 2023;191(7):1900–1910, PMID 37183572, DOI 10.1002/ajmg.a.63226) and the 2017 series of 14 (Jansen et al., PMID 28343630). Both are small series; frequencies are estimates.

| Phenotype | Frequency | Type | HPO term (retrieved) |
|---|---|---|---|
| Global developmental delay | 35/36 (~97%) | developmental | HP:0001263 (Global developmental delay) |
| Intellectual disability (mild→severe) | common/near-universal | cognitive | HP:0001249 (Intellectual disability) |
| Hypotonia (infantile) | 25/34 (~74%) | clinical sign | HP:0001252 (Hypotonia) |
| Feeding difficulties (infancy) | common | clinical sign | HP:0011968 (Feeding difficulties) |
| Constipation | 22/31 (~71%) | GI symptom | HP:0002019 (Constipation) |
| Cyclic vomiting | 6/35 (~17%) | GI symptom | (no HPO match retrieved for "cyclic vomiting"; related: vomiting) |
| Short stature | 14/33 (~42%) | physical | HP:0004322 (Short stature) |
| Hypersocial / outgoing affect | 21/31 (~68%) | behavioral | (no specific term retrieved) |
| Anxiety (moderate–severe) | 18/28 (~64%) | behavioral | HP:0000739 (Anxiety) |
| Autistic behavior / ASD | present in subset | behavioral | HP:0000729 (Autistic behavior) |
| ADHD | present in subset | behavioral | HP:0007018 (Attention deficit hyperactivity disorder) |
| Hyperacusis (sound sensitivity) | reported | sensory | HP:0010780 (Hyperacusis) |
| High pain threshold | reported (defining) | sensory | (no HPO match retrieved for "high pain threshold") |
| Brachydactyly / small hands | ~10/14 in 2017 | physical | HP:0001156 (Brachydactyly) |
| Broad-based gait | reported | clinical sign | HP:0002136 (Broad-based gait) |
| Broad forehead (facial gestalt) | characteristic | dysmorphism | HP:0000337 (Broad forehead) |
| Thin/tented upper lip | characteristic | dysmorphism | HP:0000219 (Thin upper lip vermilion) |
| Fever episodes | reported (2017) | symptom | (not retrieved) |
| Seizures | variable/subset | neurologic | HP:0001250 (Seizure) |

**Phenotype characteristics.**
- **Age of onset:** congenital/neonatal to early-childhood onset; hypotonia and feeding problems present in infancy; developmental delay recognized in early childhood (Jansen 2017; Wojcik 2023).
- **Severity:** variable; intellectual disability ranges from **mild to severe** (Jansen 2017, abstract: "mild to severe intellectual disability and/or developmental delay").
- **Progression:** The neurodevelopmental deficit is **stable/non-progressive** (a developmental, not neurodegenerative, disorder); cyclic vomiting is **episodic**. Full natural history is not yet defined (Wojcik 2023 explicitly notes the natural history "remain[s] to be defined").
- **Facial gestalt:** most recognizable between **18 and 48 months** of age; features include broad forehead and thin, tented upper lip (Wojcik 2023, abstract).

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) were retrieved. Functional impact is driven by intellectual disability/speech delay, anxiety, GI symptoms (constipation, cyclic vomiting), and feeding problems — all affecting daily functioning and caregiving burden (Wojcik 2023; MedlinePlus). Per-phenotype QoL quantification is **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene.** **PPM1D** (protein phosphatase, Mg²⁺/Mn²⁺-dependent 1D; aka WIP1, PP2Cδ). HGNC:9277; NCBI Gene **8493**; gene MIM **605100**; location **17q23.2**; GRCh38 coordinates ~chr17:60,600,193–60,666,280 ([NCBI Gene 8493](https://www.ncbi.nlm.nih.gov/gene/8493); [GeneCards PPM1D](https://www.genecards.org/card/PPM1D)).

**Pathogenic variants.**
- **Gene/location:** exons 5 and 6 — the **penultimate and last exons** (Jansen 2017, PMID 28343630).
- **Variant type/class:** **truncating** — nonsense and frameshift variants predicted to produce a C-terminally truncated protein. "All mutations were located in the last or penultimate exon, suggesting escape from nonsense-mediated mRNA decay" (Jansen 2017, abstract).
- **Classification (ACMG/AMP):** JdVS-causing truncating variants in this hotspot are generally classified **pathogenic/likely pathogenic**; I did **not** retrieve specific ClinVar accession numbers this session.
- **Functional consequence:** **Gain of function.** The truncated transcript escapes nonsense-mediated decay and yields a **stable truncated protein** ("Both PPM1D expression analysis and cDNA sequencing … support the presence of a stable truncated transcript," Jansen 2017). Because truncations lie downstream of the catalytic domain and remove a C-terminal **degradation domain**, the enzyme retains phosphatase activity and is stabilized, increasing total WIP1 activity (Kleiblova et al. 2013, PMID 23649806; [review PMC9437564](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437564)).
- **Allele frequency:** these are rare pathogenic/de novo alleles; specific gnomAD counts were **not retrieved**. (In the gnomAD-style constraint sense, the disease arises from GoF truncations rather than simple haploinsufficiency.)
- **Germline vs somatic origin:** In JdVS the variants are **germline (constitutional)**, usually de novo. Strikingly, **the same exon-6 truncations occur somatically** in clonal hematopoiesis and in solid tumors (breast, ovarian, colorectal) — a somatic/germline overlap at a shared ~370-bp hotspot in the final exon ([Somatic mosaic PPM1D, PMC6594580](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6594580/); Kleiblova 2013, PMID 23649806; [MedlinePlus PPM1D gene](https://medlineplus.gov/genetics/gene/ppm1d)).

**Modifier genes.** None established (not retrieved).

**Epigenetic information.** No disease-specific DNA-methylation signature ("episignature") for JdVS was retrieved; not established as of the sources reviewed.

**Chromosomal abnormalities.** JdVS is a single-gene (point/indel) disorder; large structural rearrangements are not the typical mechanism (Jansen 2017). Note that *somatic* 17q23 **amplification** of PPM1D is a separate cancer mechanism, not JdVS.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation:** None causal for JdVS (Mendelian disorder; no evidence retrieved).
- **Lifestyle factors:** None established.
- **Infectious agents:** Not applicable.

(Contextual note: PPM1D is a DNA-damage–response phosphatase, so ionizing radiation is relevant to PPM1D *biology* — WIP1 is induced after irradiation — but radiation is not an etiologic factor for the germline syndrome. See §6.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo (or inherited) truncating variant arises in exon 5 or 6 of PPM1D** (the penultimate/last exons) — the initiating lesion (Jansen 2017, PMID 28343630).
2. This **leads to** a premature stop downstream of the catalytic domain; because it is in the last/penultimate exon, the mRNA **escapes nonsense-mediated decay**, so the transcript is **not degraded** ("suggesting escape from nonsense-mediated mRNA decay," Jansen 2017).
3. This **results in** translation of a **C-terminally truncated WIP1 protein that lacks its C-terminal degradation domain** but retains the intact N-terminal **PP2C catalytic domain** (~residues G67–T368 of the 605-aa protein) (Kleiblova 2013, PMID 23649806; [review PMC9437564](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437564)).
4. Loss of the degradation domain **leads to** a **more stable, longer-lived, enzymatically active phosphatase** → **increased total WIP1 phosphatase activity** in the cell = **gain of function** (Kleiblova 2013, PMID 23649806; [JCB commentary "Making short work of p53"](https://rupress.org/jcb/article/201/4/491/37312/Making-short-work-of-p53)).
5. Excess WIP1 activity **results in** excess **dephosphorylation of DNA-damage-response / stress-response substrates** — p53 (Ser15), ATM, CHK1, CHK2, γH2AX, p38 MAPK — and **stimulation of p53's negative regulators MDM2/MDMX**, i.e. **dampening of p53 and DDR signaling** ([PPM1D dephosphorylates Chk1 and p53, Genes Dev 2005](https://genesdev.cshlp.org/content/19/10/1162.abstract); reviews [PMC2362138], [PMC3508688]).
6. In proliferating cells this **impairs the p53-dependent G1 checkpoint** (demonstrated for the truncation mutants: siRNA against the truncated form restored the checkpoint) (Kleiblova 2013, PMID 23649806).
7. **Branch — neurodevelopment (inferred):** altered WIP1/DDR–p53 tone during neurodevelopment is proposed to perturb neuronal/glial function, **leading to** developmental delay, intellectual disability, hypotonia, behavioral and GI phenotypes. **This step is inferred, not mechanistically demonstrated** — the 2017 study found **normal p53 activation after irradiation** in patient cells yet a **cell-growth disadvantage**, indicating the downstream neurodevelopmental mechanism is not a simple p53-activation defect (Jansen 2017, PMID 28343630).
8. **Branch — oncogenesis (separate, somatic):** the same GoF truncations arising somatically in blood/solid tissue **lead to** blunted checkpoint control and a proliferative/clonal advantage (clonal hematopoiesis, tumorigenesis) — not part of JdVS neurodevelopment per se (Kleiblova 2013; [PMC6594580](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6594580/)).

### Checklist detail
- **Molecular pathways:** p53 signaling / DNA-damage response (ATM–ATR–CHK1/CHK2–p53 axis); MDM2/MDMX–p53 axis; p38 MAPK stress signaling. Suggested GO: **GO:0006974 (DNA damage response)**, **GO:0006470 (protein dephosphorylation)**, **GO:1901797 (negative regulation of signal transduction by p53 class mediator)**, **GO:0043518 (negative regulation of DNA damage response, signal transduction by p53 class mediator)**, **GO:0007095 (mitotic G2 DNA damage checkpoint signaling)** (terms retrieved via OLS).
- **Cellular processes:** cell-cycle checkpoint control (G1 and G2/M), proliferation; a **cell-growth disadvantage** was observed in patient cells (Jansen 2017).
- **Protein dysfunction:** stabilized, catalytically active **truncated gain-of-function** WIP1 (PP2C Ser/Thr phosphatase); loss of C-terminal degradation domain; it remains an **open question whether the truncation is purely hypermorphic or also neomorphic** (altered interactors) ([review PMC9437564](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437564)). Chemical entity dephosphorylated: **CHEBI:26020 (phosphate)** group.
- **Metabolic changes:** none specific retrieved.
- **Immune involvement:** not central to JdVS; in Ppm1d-null mice there is impaired T/B-cell function and increased pathogen susceptibility (mouse data; [Choi et al. phenotype via MGI](https://www.informatics.jax.org/marker/MGI:1858214)).
- **Molecular profiling / advanced tech:** A **bioRxiv iPSC study** ("Proteomics and phosphoproteomics profiling in glutamatergic neurons and microglia in an iPSC model of Jansen de Vries Syndrome," [biorxiv 2023.07.08.548192](https://www.biorxiv.org/content/10.1101/2023.07.08.548192)) exists and uses patient-relevant cell types — **its full text could not be retrieved this session** (proxy-blocked), so specific proteomic/phosphoproteomic findings are **not available** here beyond the title/scope. Cell types studied: glutamatergic neurons **CL:0000679 (glutamatergic neuron)** and microglia **CL:0000129 (microglial cell)**.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** central nervous system / **brain** (UBERON:0000955), with cognition, behavior, and tone affected; involvement of **cerebral cortex** (UBERON:0000956) inferred from the cognitive/behavioral phenotype (not lesion-localized imaging-confirmed in the sources retrieved).
- **Body systems:** nervous system (developmental delay, ID, hypotonia, anxiety, altered pain/sound processing); **gastrointestinal system** (constipation, cyclic vomiting); musculoskeletal/growth (short stature, brachydactyly, broad-based gait); craniofacial (dysmorphism) (Jansen 2017; Wojcik 2023).
- **Tissue/cell level:** neurons (glutamatergic neurons, CL:0000679) and microglia (CL:0000129) are the cell types used in the iPSC disease model (bioRxiv 2023, title). Specific affected neuronal populations in patients were **not retrieved**.
- **Subcellular level:** WIP1 acts in the **nucleus** (on p53, γH2AX, checkpoint kinases) and cytoplasm; specific GO cellular-component CURIEs were **not independently retrieved** this session.
- **Localization / lateralization:** generalized/bilateral (a systemic developmental disorder); no lateralization described.

---

## 8. Temporal Development

- **Onset:** congenital/neonatal to infantile — hypotonia and feeding difficulty in infancy; developmental delay in early childhood. Onset pattern: **chronic/insidious**, developmental (Jansen 2017; Wojcik 2023).
- **Progression:** The neurodevelopmental deficit is **non-progressive/stable** (a static encephalopathy pattern); GI cyclic vomiting is **episodic**. No defined staging. Disease course is **chronic/lifelong** (Wojcik 2023).
- **Natural history:** explicitly stated to be **incompletely defined** — the 2023 cohort (ages 8 months to 62 years) is among the first to describe the lifespan picture (Wojcik 2023, PMID 37183572).
- **Critical window:** the facial gestalt is most recognizable at **18–48 months** (a diagnostic window) (Wojcik 2023).
- **Remission:** not applicable (developmental disorder).

---

## 9. Inheritance and Population

**Epidemiology.**
- **Prevalence/incidence:** Not formally established; **ultra-rare**. MedlinePlus states **"fewer than 100 affected individuals have been described in the medical literature"** ([MedlinePlus](https://medlineplus.gov/genetics/condition/jansen-de-vries-syndrome)). Published cohorts: 14 (2017) and 37 from 34 families (2023). No population prevalence rate per 100,000 was retrieved.

**Genetics.**
- **Inheritance pattern:** **Autosomal dominant** (MONDO:0044318 definition; MedlinePlus). Most cases **de novo**; AD transmission documented in **4/34 families** (Wojcik 2023).
- **Penetrance / expressivity:** Penetrance appears high in reported families; **expressivity is variable** (ID ranges mild→severe; variable facial, GI, and behavioral features) (Jansen 2017; Wojcik 2023). Formal penetrance estimates **not retrieved**.
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** not specifically documented in the retrieved sources (note: somatic mosaicism of the same variants occurs in *blood* in the CHIP setting).
- **Founder effects / consanguinity / carrier frequency:** not applicable / not relevant (dominant, mostly de novo); none retrieved.

**Population demographics.**
- **Sex ratio:** In the 2023 cohort, **27 male : 10 female** (~2.7:1 male predominance) — whether this reflects true bias or ascertainment is unknown (Wojcik 2023).
- **Age distribution:** reported ages span **8 months to 62 years** (median **8.75 years**) (Wojcik 2023).
- **Ethnic/geographic distribution:** no predilection reported; cases described across multiple countries/centers (international cohort author list, Wojcik 2023). No variant-specific geographic clustering retrieved.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis is molecular: identification of a truncating PPM1D variant in exon 5/6. In the 2023 cohort, **32 of 34 probands were diagnosed by exome sequencing** (Wojcik 2023, PMID 37183572).
  - **WES/WGS:** exome sequencing is the main diagnostic route; genome sequencing also applicable. 
  - **Gene panels / single-gene testing:** PPM1D is included on intellectual disability/neurodevelopmental NGS panels; targeted sequencing of exons 5–6 confirms. 
  - **CMA/karyotype/FISH/mtDNA/repeat testing:** generally **not** diagnostic (single-nucleotide/indel disorder).
  - **Interpretation caveat:** because the same truncating variants occur as **somatic clonal-hematopoiesis events in blood**, a low-level/mosaic PPM1D truncation detected in a blood sample should be interpreted carefully (germline JdVS vs acquired CHIP) — the shared exon-6 hotspot makes this distinction clinically important ([PMC6594580](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6594580/)).
- **Clinical/laboratory tests:** No specific diagnostic biomarker, enzyme assay, or imaging finding defines JdVS; functional cell assays (e.g., truncated-transcript detection, checkpoint assays) are research tools, not clinical diagnostics (Jansen 2017; Kleiblova 2013).
- **Clinical recognition:** supported by the **characteristic personality (hypersocial + anxious) and facial gestalt** (most recognizable 18–48 months) plus GI features (Wojcik 2023).
- **Differential diagnosis:** other syndromic intellectual-disability/neurodevelopmental disorders; overlap with **autism spectrum disorder and ADHD** causes diagnostic delay ([MedlinePlus](https://medlineplus.gov/genetics/condition/jansen-de-vries-syndrome)). Specific gene-by-gene differentials were not enumerated in retrieved sources.
- **Omics-based diagnostics / episignature:** none established/retrieved.
- **Screening:** no population or newborn screening; **cascade testing** of relatives is appropriate once a familial variant is identified (standard for AD disorders).

---

## 11. Outcome / Prognosis

- **Survival/mortality/life expectancy:** No evidence that JdVS shortens life expectancy; it is a non-degenerative developmental disorder, and the oldest reported individual was **62 years** (Wojcik 2023). Formal survival/mortality statistics were **not retrieved** (none appear to exist given rarity).
- **Morbidity/function:** Lifelong morbidity from intellectual disability/speech delay, anxiety, GI symptoms, feeding difficulties; functional outcomes vary with ID severity (mild→severe) (Jansen 2017; Wojcik 2023). Formal disability/QoL scores not retrieved.
- **Complications:** cyclic vomiting episodes (and attendant dehydration risk), chronic constipation, feeding problems; the authors flagged the **cyclic-vomiting association for further study** (Wojcik 2023).
- **Prognostic factors:** degree of intellectual disability is the main functional determinant; no validated molecular prognostic biomarker retrieved.
- **Theoretical oncologic consideration:** Because PPM1D truncations are oncogenic somatically, whether individuals with *germline* JdVS variants carry altered cancer risk is a biologically reasonable question, but **no established cancer-surveillance recommendation for JdVS was retrieved**, and one source notes germline variants had "not, to its knowledge, been reported in cancer patients" ([MedlinePlus PPM1D gene](https://medlineplus.gov/genetics/gene/ppm1d)). This remains **an open question**, not a guideline.

---

## 12. Treatment

**No disease-modifying or targeted therapy exists; management is supportive/symptomatic** (no curative treatment reported in retrieved sources).

- **Pharmacotherapy:** symptom-directed only — e.g., laxatives/bowel regimen for **constipation**; antiemetic/abortive and prophylactic strategies for **cyclic vomiting**; standard agents for **anxiety/ADHD** as clinically indicated. No PPM1D-specific or disease-specific drug exists; no pharmacogenomic guidance retrieved. (Specific drug/NCIT terms not independently retrieved this session.)
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none approved or in trials specifically for JdVS (none retrieved). *Research context:* selective **WIP1/PPM1D inhibitors** are under development as **anticancer** agents (targeting GoF WIP1) — these are oncology tools, not JdVS therapies ([review PMC9437564](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437564)).
- **Surgical/interventional:** none specific.
- **Supportive/rehabilitative:** early intervention; special education; **speech therapy** (for speech delay); **physical/occupational therapy** (hypotonia, gait); behavioral/mental-health support for anxiety; nutritional/feeding support in infancy (standard of care for syndromic neurodevelopmental disorders; consistent with phenotype in Jansen 2017 / Wojcik 2023).
- **Experimental trials:** no JdVS-specific NCT trials were retrieved.
- **Treatment outcomes / adverse events / algorithms:** not formally studied; care is individualized and multidisciplinary.

*(NCIT clinical-intervention CURIEs were not independently retrieved this session and are therefore not asserted.)*

---

## 13. Prevention

- **Primary prevention:** Not possible for de novo variants. For known carrier families, **genetic counseling** and reproductive options apply.
- **Secondary prevention / early detection:** Early molecular diagnosis enables early developmental intervention; recognition aided by the 18–48-month facial gestalt (Wojcik 2023).
- **Genetic counseling / reproductive options:** For a parent carrying a pathogenic PPM1D variant, autosomal dominant recurrence risk is ~50%; **prenatal testing and preimplantation genetic testing** are theoretically available once a familial variant is known (standard for AD disorders; de novo cases carry low but non-zero recurrence risk from possible parental germline mosaicism). Specific society guidance for JdVS was **not retrieved**.
- **Immunization / public-health / environmental / prophylaxis:** not applicable.
- **Tertiary prevention:** proactive management of constipation, cyclic-vomiting dehydration, feeding, and anxiety to prevent complications (supportive-care inference from phenotype).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human PPM1D (NCBI Gene 8493). **Mouse** ortholog **Ppm1d** (MGI:1858214; [MGI](https://www.informatics.jax.org/marker/MGI:1858214)). **Zebrafish** has two related genes, **ppm1da** and **ppm1db**, sharing ~**58–59% protein identity** with human PPM1D, treated as co-orthologs/paralogs (Alliance of Genome Resources / ZFIN; homology table retrieved). *(Standard NCBI Taxon IDs — human 9606, mouse 10090, zebrafish 7955 — were not independently re-verified via ontology lookup this session.)*
- **Natural disease in other species:** No naturally occurring animal JdVS counterpart was retrieved (no OMIA entry retrieved). Not a known veterinary disease.
- **Comparative biology:** PP2C/WIP1 phosphatase function and the p53–DDR regulatory role are **evolutionarily conserved** (PP2C catalytic domain conserved across the PPM family) ([GeneCards PPM1D](https://www.genecards.org/card/PPM1D); ZFIN InterPro annotations).
- **Transmission / zoonosis:** not applicable (genetic disorder).

---

## 15. Model Organisms

- **Mouse (primary model):** *Ppm1d* **knockout (Wip1-null) mice** are extensively characterized (gene MGI:1858214; targeted null allele **MGI:2179128**; The Jackson Laboratory lists ~33 Ppm1d strains/lines). Phenotype of null mice: **viable** but with postnatal abnormalities — male runting/smaller body, reproductive-organ atrophy and reduced male fertility, lower IGF-1, reduced male survival (and some homozygous-null male embryonic lethality per MGI), impaired T/B-cell function and increased infection susceptibility, slower MEF proliferation, and **resistance to spontaneous tumors**; after irradiation, null mice show **increased p53, and increased phosphorylation of p38 MAPK, p53, Chk1, Chk2** (consistent with WIP1 as a DDR brake). Crossing onto *Atm*-deficient background partially rescues Atm phenotypes ([null-mice phenotype, PubMed 16652371](https://pubmed.ncbi.nlm.nih.gov/16652371/); [MGI:1858214](https://www.informatics.jax.org/marker/MGI:1858214)).
  - **Important caveat:** The **knockout (loss-of-function)** mouse models WIP1 *deficiency*, whereas JdVS is caused by a **stabilized gain-of-function truncation** — so the null mouse is informative for WIP1/DDR biology but **does not recapitulate the JdVS genetic mechanism**. Overexpression transgenic mice (modeling increased WIP1, e.g., cancer) are a separate, also-imperfect proxy ([PMC8582939](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8582939/)).
- **Human iPSC model (most JdVS-faithful to date):** patient/engineered-truncation **iPSC-derived glutamatergic neurons (CL:0000679) and microglia (CL:0000129)** used for proteomic/phosphoproteomic profiling ([bioRxiv 2023.07.08.548192](https://www.biorxiv.org/content/10.1101/2023.07.08.548192)). This models the correct cell types and the actual GoF truncation; **specific findings could not be retrieved** (source text blocked this session).
- **In vitro cell studies:** EBV-transformed patient lymphoblastoid cell lines demonstrated the stable truncated transcript and a cell-growth disadvantage (Jansen 2017, PMID 28343630); U2OS cells with exon-6 truncations demonstrated impaired p53-dependent G1 checkpoint, rescued by siRNA against the truncated form (Kleiblova 2013, PMID 23649806).
- **Zebrafish/Drosophila/C. elegans:** zebrafish orthologs exist (ppm1da/ppm1db); **no published JdVS zebrafish, fly, or worm disease model was retrieved**.
- **Model limitations:** no single model fully captures the gain-of-function truncation plus the human neurodevelopmental/behavioral/GI phenotype; iPSC-derived systems are the most mechanism-faithful but cannot model systemic/behavioral features.

---

## Key references (retrieved this session)

1. **Jansen S, et al.** De Novo Truncating Mutations in the Last and Penultimate Exons of PPM1D Cause an Intellectual Disability Syndrome. *Am J Hum Genet.* 2017;100(4):650–658. **PMID 28343630**; PMC5384016; DOI 10.1016/j.ajhg.2017.02.005.
2. **Wojcik MH, et al.** Jansen–de Vries syndrome: Expansion of the PPM1D clinical and phenotypic spectrum in 34 families. *Am J Med Genet A.* 2023;191(7):1900–1910. **PMID 37183572**; PMC10330231; DOI 10.1002/ajmg.a.63226.
3. **Kleiblova P, et al.** Gain-of-function mutations of PPM1D/Wip1 impair the p53-dependent G1 checkpoint. *J Cell Biol.* 2013;201(4):511–521. **PMID 23649806**; DOI 10.1083/jcb.201210031.
4. [MedlinePlus Genetics — Jansen–de Vries syndrome](https://medlineplus.gov/genetics/condition/jansen-de-vries-syndrome) and [PPM1D gene](https://medlineplus.gov/genetics/gene/ppm1d).
5. [NCBI Gene 8493 (PPM1D)](https://www.ncbi.nlm.nih.gov/gene/8493); [GeneCards PPM1D](https://www.genecards.org/card/PPM1D); EBI OLS4 MONDO:0044318 record.
6. [PPM1D dephosphorylates Chk1 and p53 (Genes Dev 2005)](https://genesdev.cshlp.org/content/19/10/1162.abstract); WIP1 reviews [PMC2362138], [PMC3508688], [PMC9437564].
7. Somatic/CHIP context: [PMC6594580](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6594580/); mouse models [MGI:1858214](https://www.informatics.jax.org/marker/MGI:1858214), [PubMed 16652371](https://pubmed.ncbi.nlm.nih.gov/16652371/).

### Retrieval gaps (flagged honestly)
- Full texts of Jansen 2017, Wojcik 2023, the bioRxiv iPSC proteomics preprint, and humandiseasegenes.nl were **blocked** (PMC CAPTCHA / proxy refusal); clinical frequencies and molecular details come from their **abstracts/metadata (via the Europe PMC/EBI API)**, reviews, and curated summaries — not verbatim primary text.
- Not retrieved: ICD-10/ICD-11 and MeSH codes; gnomAD allele counts/ClinVar accessions; formal prevalence/incidence, penetrance, survival, and QoL statistics; a JdVS-specific cancer-surveillance guideline; specific iPSC proteomic findings; NCIT treatment CURIEs. These are marked "not available/not retrieved" in context rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2017.02.005` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:653767` (1 mention)
- `MGI:1858214` (9 mentions)
- `MGI:2179128` (1 mention)

26 of 30 terms resolved to a current term; the rest could not be looked up either way.