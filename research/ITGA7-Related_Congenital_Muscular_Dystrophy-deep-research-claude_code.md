---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:22:06.693787'
end_time: '2026-12-25T06:31:28.447479'
duration_seconds: 561.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ITGA7-Related Congenital Muscular Dystrophy
  mondo_id: MONDO:0013177
  category: Mendelian
  causal_genes: ITGA7
  omim_id: OMIM:613204
  synonyms: ITGA7 congenital muscular dystrophy; congenital muscular dystrophy caused
    by mutation in ITGA7; congenital muscular dystrophy with ITGA7 deficiency; congenital
    muscular dystrophy with integrin alpha-7 deficiency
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
  - claude-opus-5-6
  web_search_requests: 4
  num_turns: 31
  total_cost_usd: 2.130670865
  session_id: 3d9d91ad-baa6-4907-b322-8e8e57738d54
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 238
  retrieval_calls: 236
  assistant_text_blocks: 2
citation_count: 66
reference_validation:
  total_references: 41
  verified: 34
  not_found: 2
  unverifiable: 5
  confabulation_rate: 0.056
  quotes_checked: 16
  quotes_valid: 16
  relevance_assessed: 34
  on_topic: 19
  unresolved_references:
  - PMID:23990247
  - DOI:10.3389/fgene.2021.706823
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 85
  verified: 79
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 60
  not_configured: 3
  not_configured_terms:
  - OMIM:613204
  - MGI:2153005
  - MGI:102700
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ITGA7-Related Congenital Muscular Dystrophy
- **MONDO ID:** MONDO:0013177 (if available)
- **Causal gene(s):** ITGA7
- **OMIM:** OMIM:613204
- **Synonyms:** ITGA7 congenital muscular dystrophy; congenital muscular dystrophy caused by mutation in ITGA7; congenital muscular dystrophy with ITGA7 deficiency; congenital muscular dystrophy with integrin alpha-7 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ITGA7-Related Congenital Muscular Dystrophy** covering all of the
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

## 1) ClinVar counts (ITGA7 [gene])

- **Pathogenic** (`"clinsig pathogenic"[Properties]`): **48**. All 48 IDs were returned: 4726824, 4714719, 3711857, 3689579, 3607673, 3242261, 2997928, 2911826, 2891692, 2873714, 2824329, 2780776, 2753782, 2424369, 2415506, 2154907, 1949025, 1456806, 1454083, 1452654, 1394724, 1324591, 1324590, 1324589, 1076785, 1072841, 1072319, 971915, 936675, 844274, 842929, 838697, 815528, 638329, 537990, 537989, 470565, 470560, 441984, 441983, 422959, 268075, 152934, 150740, 129291, 9051, 9050, 9049.
- **Likely pathogenic** (`"clinsig likely path"[Properties]`): **not resolved.** The count of 0 is not a real zero. ClinVar returned `PhraseNotFound: clinsig likely path[Properties]`, so the property term is invalid. I did not guess a corrected term.
- **VUS** (`"clinsig vus"[Properties]`): **512**.
- **ITGA7 alone**: **1174**.

## 2) Pathogenic IDs (first 40 of the 48), esummary

Condition is "Congenital muscular dystrophy with integrin alpha-7 deficiency" (OMIM 613204) unless noted.

Source key: **V** = read verbatim from the page. **S** = from the model-extracted summary of the page, not verbatim, so treat as unverified. **U** = not read.

| # | uid | Accession | Variant (NM_ title) | Consequence | Classification (last evaluated) | Review status | Src |
|---|---|---|---|---|---|---|---|
| 1 | 4726824 | VCV004726824.1 | NM_002206.3(ITGA7):c.246del (p.Gln83fs) | frameshift; intron; 5' UTR | Pathogenic (2025/09/08) | criteria provided, single submitter | V |
| 2 | 4714719 | VCV004714719.1 | c.866_869del (p.Asn289fs) | frameshift; 5' UTR | Pathogenic (2025/03/13) | single submitter | V |
| 3 | 3711857 | VCV003711857.2 | c.1559dup (p.Thr521fs) | frameshift | Pathogenic (2024/02/08) | single submitter | V |
| 4 | 3689579 | VCV003689579.2 | c.1173_1182del (p.Asn392fs) | frameshift; 5' UTR | Pathogenic (2024/03/16) | single submitter | V |
| 5 | 3607673 | VCV003607673.3 | c.1068T>A (p.Tyr356Ter) | nonsense | P/LP (2025/09/02) | multiple submitters, no conflicts | V |
| 6 | 3242261 | VCV003242261.1 | c.97_98insTG (p.Ala33fs) | frameshift | Pathogenic (last evaluated is placeholder 1/01/01) | no assertion criteria provided | V |
| 7 | 2997928 | VCV002997928.3 | c.2491C>T (p.Gln831Ter) | nonsense | Pathogenic (2023/07/19) | single submitter | V |
| 8 | 2911826 | VCV002911826.3 | c.1327_1328del (p.Leu443fs) | frameshift; intron | Pathogenic (2023/10/13) | single submitter | V |
| 9 | 2891692 | VCV002891692.3 | c.1966del (p.Thr656fs) | frameshift | Pathogenic (2023/10/28) | single submitter | V |
| 10 | 2873714 | VCV002873714.3 | c.2749dup (p.Glu917fs) | not read | not read | not read | V (title only) |
| 11 | 2824329 | VCV002824329 | c.2276del (p.Gln759fs) | frameshift | Pathogenic (2022/12/26) | single submitter | S |
| 12 | 2780776 | VCV002780776 | c.2817del (p.Ala940fs) | frameshift | Pathogenic (2023/04/09) | single submitter | S |
| 13 | 2753782 | VCV002753782 | c.1767del (p.Ile589fs) | frameshift | Pathogenic (2023/11/25) | single submitter | S |
| 14 | 2424369 | VCV002424369 | NC_000012.11:g.(?_56091458)_(56093230_?)del (genomic, no NM_ name) | none listed | Pathogenic (2022/08/22) | single submitter | S |
| 15 | 2415506 | VCV002415506 | c.2670del (p.Gln891fs) | frameshift | Pathogenic (2022/08/22) | single submitter | S |
| 16 | 2154907 | VCV002154907 | c.2446C>T (p.Gln816Ter) | nonsense | Pathogenic (2022/11/08) | single submitter | S |
| 17 | 1949025 | VCV001949025 | c.2710del (p.Leu904fs) | frameshift | Pathogenic (2025/12/01) | single submitter | S |
| 18 | 1456806 | VCV001456806 | c.187C>T (p.Gln63Ter) | nonsense | Pathogenic (2022/07/11) | single submitter | S |
| 19 | 1454083 | VCV001454083 | c.445C>T (p.Arg149Ter) | nonsense | P/LP (2024/11/19) | multiple, no conflicts | S |
| 20 | 1452654 | VCV001452654 | c.34dup (p.Ala12fs) | frameshift | P/LP (2025/09/06) | multiple, no conflicts | S |
| 21 | 1394724 | VCV001394724 | c.2331_2344del (p.Glu777fs) | frameshift | Pathogenic (2021/08/01) | single submitter | S |
| 22 | 1324591 | VCV001324591 | c.1705C>T (p.Arg569Ter) | nonsense | P/LP (2024/05/13) | multiple, no conflicts | S |
| 23 | 1324590 | VCV001324590 | c.1810C>T (p.Arg604Ter) | nonsense | P/LP (2025/04/07) | multiple, no conflicts | S |
| 24 | 1324589 | VCV001324589 | c.226C>T (p.Gln76Ter) | nonsense; 5' UTR | P/LP (2022/11/01) | multiple, no conflicts | S |
| 25 | 1076785 | VCV001076785 | c.247C>T (p.Gln83Ter) | nonsense; 5' UTR | P/LP (2025/07/14) | multiple, no conflicts | S |
| 26 | 1072841 | VCV001072841 | c.2098C>T (p.Gln700Ter) | nonsense | Pathogenic (2022/10/05) | single submitter | S |
| 27 | 1072319 | VCV001072319 | c.517del (p.Arg173fs) | frameshift; 5' UTR | Pathogenic (2022/07/12) | single submitter | S |
| 28 | 971915 | VCV000971915 | c.29G>A (p.Trp10Ter) | nonsense | Pathogenic (2019/10/23) | single submitter | S |
| 29 | 936675 | VCV000936675 | c.3075C>G (p.Tyr1025Ter) | nonsense | P/LP (2022/02/09) | multiple, no conflicts | S |
| 30 | 844274 | VCV000844274 | c.2392C>T (p.Arg798Ter) | nonsense | P/LP (2025/10/02) | multiple, no conflicts | S |
| 31 | 842929 | VCV000842929 | c.2169_2171del (p.Tyr723_Ser724delinsTer) | nonsense | Pathogenic (2025/10/02) | single submitter | S |
| 32 | 838697 | VCV000838697 | c.207G>A (p.Trp69Ter) (protein W69* verbatim; NM_ name from summary) | nonsense; 5' UTR; intron | Pathogenic (2019/12/08) | single submitter | V (tail) |
| 33 | 815528 | VCV000815528.1 | Copy number gain, GRCh37 12q13.2-14.1 (chr12:55552371-62126304) x3. Multi-gene CNV; ITGA7 is one of many listed genes | n/a | Pathogenic (2018/06/05) | no assertion criteria | V |
| 34 | 638329 | VCV000638329.14 | c.427C>T (p.Arg143Ter) | nonsense; 5' UTR | P/LP (2025/12/22) | multiple, no conflicts | V |
| 35 | 537990 | VCV000537990.9 | c.1072dup (p.Tyr358fs) | frameshift; 5' UTR | Pathogenic (2025/06/09) | single submitter | V |
| 36 | 537989 | VCV000537989.6 | c.1456C>T (p.Arg486Ter) | nonsense | Pathogenic (2017/10/17) | single submitter | V |
| 37 | 470565 | VCV000470565.10 | c.1446_1453del (p.Ile483fs) | frameshift | P/LP (2026/09/07) | multiple, no conflicts | V |
| 38 | 470560 | VCV000470560.4 | NC_000012.12:g.(?_55697675)_(55698937_?)del (genomic, no NM_ name) | not verified | Pathogenic (2021/08/12), from summary only; mapping to this record uncertain | single submitter | V (title) / S |
| 39 | 441984 | VCV000441984.3 | GRCh37 12p13.33-q24.33 (chr12:173787-133777902). Multi-gene CNV; ITGA7 is among the listed genes | n/a | Pathogenic (2015/07/14) | no assertion criteria | S |
| 40 | 441983 | not read | not read | not read | not read | not read | U |

Notes:
- Multi-gene CNVs: uids 815528 and 441984 (above). Several records also list a second gene, LOC126861535, which is a non-coding locus, not a CNV: 2154907, 1072841, 844274, 842929, 2997928, 1394724, 2824329.
- The 8 IDs after the first 40 (422959, 268075, 152934, 150740, 129291, 9051, 9050, 9049) were not summarized.

## 3) c.2644G>A (p.Glu882Lys), NM_002206.3

**Ensembl VEP** (HTTP 200):
- rsID: **rs144983062**. Most severe consequence: missense_variant, E/K, codons Gag/Aag, protein position 882, on NM_002206.3 (canonical). SIFT tolerated (0.19); PolyPhen possibly_damaging (0.54).
- Colocated ClinVar summary: clin_sig list is uncertain_significance, benign, likely_benign. The allele-level entry reads "conflicting_classifications_of_pathogenicity; benign; likely_benign".
- gnomAD frequencies, VEP allele key "A" (coding-strand allele):
  - Exomes (gnomade): overall 0.003587. By population: afr 0.001075, amr 0.002571, asj 0.02816, eas 2.519e-05, fin 0.0007488, mid 0.01994, nfe 0.003268, sas 0.002667, remaining 0.005563.
  - Genomes (gnomadg): overall 0.003429. By population: afr 0.0007705, amr 0.004054, asj 0.03082, eas 0, fin 0.0004716, nfe 0.003999, sas 0.002283, mid 0.01361, ami 0.008772, remaining 0.009943.
  - Other VEP fields: af 0.0012, afr 0, amr 0.0029, eas 0, eur 0.003, sas 0.001.

**ClinVar search** `ITGA7[gene] AND Glu882Lys` returned **2 hits**: 1005128 and 94041.
- **94041 = VCV000094041.65**, NM_002206.3(ITGA7):c.2644G>A (p.Glu882Lys), rs144983062. Classification: **Conflicting classifications of pathogenicity** (last evaluated 2026/06/01, "criteria provided, conflicting classifications"). Conditions include "ITGA7-related disorder", "not specified", "not provided", and CMD with ITGA7 deficiency. ClinVar-reported gnomAD values: 0.00330, 0.00347, 0.00350 (exomes), 0.00426 (exomes). Also 1000 Genomes 0.00120, TOPMed 0.00383, ExAC 0.00401, ESP 0.00277.
- **1005128 = VCV001005128.7**, NM_002206.3(ITGA7):c.2983G>A (p.Glu995Lys), rs765253422. A different variant that matched the text search. Uncertain significance (2024/12/05), multiple submitters, no conflicts.

## 4) Other VEP calls and ClinVar search

| Input | rsID | Consequence (NM_002206.3) | gnomAD frequencies | ClinVar |
|---|---|---|---|---|
| c.1088dup | none returned (no colocated variants) | frameshift_variant, protein 363, codons ggt/gGgt | none returned | not searched |
| c.2712+2T>C | rs774985604 | splice_donor_variant | none returned | see below |
| c.1506-2A>G | rs1565627745 | splice_acceptor_variant | exomes only: overall 6.944e-07; nfe 9.079e-07; other populations 0. No genome fields. | RCV000009616 / VCV000009049, pathogenic |
| c.2357+1G>A | rs200402328 | splice_donor_variant | exomes: overall 9.987e-05; nfe 0.0001205. Genomes: overall 5.256e-05; nfe 0.0001176. | RCV004748600, RCV000804582, RCV000149980 / VCV000162572 (mixed: uncertain, likely pathogenic, pathogenic) |
| c.806_818del | rs781047570 | frameshift_variant | exomes only: overall 1.369e-06; sas 2.321e-05; others 0 | not returned by VEP |

**ClinVar search** `ITGA7[gene] AND c.2712+2T>C`: 1 hit, **ID 9050**. The query translation was mangled (`c0x2e27120x2b2T0x3eC[All Fields]`), so this search is not a reliable match. Esummary on 9050 confirms **VCV000009050.1**, NM_002206.3(ITGA7):c.2712+2T>C, rs774985604. Classification Pathogenic (last evaluated 1998/05/01), "no assertion criteria provided", splice donor variant. VEP's ClinVar cross-reference points to the same VCV.

## Failures and caveats

- **Glu882Lys ClinVar search**: the first attempt returned HTTP 429 with Retry-After: 2. I retried once and it succeeded.
- **"clinsig likely path" search**: invalid property term (PhraseNotFound), so no likely-pathogenic count was obtained.
- **Esummary (40 IDs)**: the response was 436,587 characters. Only records 1–9 (and the tail of record 32) were read verbatim. Records 10–31 and 39 come from a model-extracted summary of that part of the page, so they are unverified. Record 40 (441983) was not read. Rows marked S or U should be checked against the live record.
- **Glu882Lys hit 1005128** is a different variant (c.2983G>A), not the target.
- **c.2712+2T>C ClinVar search** used a garbled query, as noted above.
- Frequency field names (gnomade = exomes, gnomadg = genomes) follow VEP's naming. I did not verify them against separate gnomAD documentation.

## URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=100&term=ITGA7%5Bgene%5D+AND+%22clinsig+pathogenic%22%5BProperties%5D
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=100&term=ITGA7%5Bgene%5D+AND+%22clinsig+likely+path%22%5BProperties%5D
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=100&term=ITGA7%5Bgene%5D+AND+%22clinsig+vus%22%5BProperties%5D
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=100&term=ITGA7%5Bgene%5D
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.2644G>A?content-type=application/json&refseq=1
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ITGA7%5Bgene%5D+AND+Glu882Lys (second attempt)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=(40 pathogenic IDs), read at offset 0 and offset 139612
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=1005128,94041,9050
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.1088dup?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.2712+2T>C?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.1506-2A>G?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.2357+1G>A?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.806_818del?content-type=application/json&refseq=1
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ITGA7%5Bgene%5D+AND+c.2712%2B2T>C

# ITGA7-Related Congenital Muscular Dystrophy (MONDO:0013177; OMIM 613204): Disease Characteristics Report

**Scope.** This report covers the autosomal recessive disease caused by biallelic variants in **ITGA7** (integrin subunit alpha 7; HGNC:6143 (ITGA7)). It does not cover the much commoner *secondary* loss of integrin α7 staining seen in other muscle diseases, except where the two can be confused.

**How to read the evidence**
- The human evidence is very small: a handful of families, mostly single case reports. Frequencies below are raw counts, not population estimates.
- Many papers were read as PubMed abstracts. Full text was read for Esposito 2013, Xia 2021, Bugiardini 2022, Yu 2017, Cicala 2026 and Soltani 2026. The supplements of these papers were not read.
- OMIM and Orphanet web pages, OMIA, and the full AAN guideline could not be retrieved. Orphanet data come from the Orphadata API.
- Quotes are short exact excerpts. Statements marked *Inference* are mine.

**Key findings**
1. **The best-supported cause is biallelic loss of function.** Two unrelated families lack sarcolemmal α7 protein and carry truncating or canonical splice variants ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)).
2. **The phenotype is wider than "congenital muscular dystrophy".** It ranges from infantile motor delay to adult-onset conduction disease and respiratory failure with little limb weakness ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)).
3. **Absent α7 staining is not diagnostic.** In one series, α7 was absent in 12 of 45 patients studied, and ITGA7 mutations were excluded in all 12 ([PMID 18160674](https://pubmed.ncbi.nlm.nih.gov/18160674/)).
4. **One published "causal" missense variant is doubtful.** c.2644G>A (p.Glu882Lys) is too common for a highly penetrant ultra-rare disease (Section 4).

---

## 1. Disease Information

**Overview.** Congenital muscular dystrophy due to integrin alpha-7 deficiency is a rare inherited muscle disease. Mondo describes early motor delay and weakness with mild creatine kinase (CK) elevation. It may progress to mainly proximal weakness and atrophy, motor regression, scoliosis and respiratory insufficiency ([Mondo via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013177)). The first human report called it a congenital myopathy: "Our results demonstrate that mutations in ITGA7 are involved in a form of congenital myopathy." ([Hayashi 1998, PMID 9590299](https://pubmed.ncbi.nlm.nih.gov/9590299/))

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013177 (congenital muscular dystrophy due to integrin alpha-7 deficiency) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013177) |
| OMIM disease / gene | 613204 / 600536 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/ITGA7) |
| Orphanet | 34520 | OLS |
| ICD-10 | G71.2 (Orphanet entity is narrower) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/34520) |
| ICD-11 | 8C70.6 (Orphanet entity is narrower) | Orphadata |
| MeSH / UMLS | C567709 / C2750786 | OLS |
| DOID / GARD / MedGen | 0110639 / 0012587 / 413044 | OLS |

**Synonyms:** ITGA7 congenital muscular dystrophy; congenital muscular dystrophy caused by mutation in ITGA7; congenital muscular dystrophy with ITGA7 deficiency; congenital muscular dystrophy with integrin alpha-7 deficiency ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013177)).

**Parent class:** MONDO:0019950 (congenital muscular dystrophy).

**Source of information:** Published case reports and small families, plus aggregated resources (Mondo, Orphanet, HPO, ClinVar). No EHR-derived cohort was found.

---

## 2. Etiology

**Causal factor.** The cause is genetic: biallelic germline ITGA7 variants. PanelApp lists the inheritance as biallelic and rates the gene Green (high evidence) for congenital muscular dystrophy ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/ITGA7)).

**Strength of the gene–disease link**
- ClinGen "has not yet published curations for ITGA7". The gene is listed as in scope or under active curation ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:6143)).
- GenCC entries shown on that page are 2 Strong, 1 Moderate and 2 Supportive.
- PanelApp ratings vary by panel: Green for congenital muscular dystrophy and DDG2P, Amber for intellectual disability, Red for arthrogryposis and fetal anomalies ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/entities/ITGA7)).

**Risk factors**
- *Genetic:* Having two carrier parents. Consanguinity was present in two reported families ([PMID 34552617](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2021.706823/full); [PMID 23800289](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3695851/fullTextXML)).
- *Environmental:* None were found.

**Protective factors and gene–environment interactions:** No human evidence was found. In mice, raising laminin-111 or α7 levels modifies muscle disease (Section 12), but these are experimental interventions, not natural protective factors.

---

## 3. Phenotypes

### 3a. Published human cases

| Report | Genotype | Main findings |
|---|---|---|
| Hayashi 1998, patient 1 (M, onset 15 mo)* | c.1506-2A>G / c.2712+2T>C | Delayed milestones, could not jump or run, few words, intellectual disability; CK 528 IU/L; mild fibre-size variation; 65% type 1 fibres |
| Hayashi 1998, patient 2 (F, onset 2 mo)* | c.2712+2T>C / c.1205delG | Hip dislocation, torticollis, Gowers sign, waddling gait, normal cognition; CK 236; marked fatty replacement |
| Hayashi 1998, patient 3 (M, onset 8 mo)* | No coding variant; marked mRNA deficiency | Hypotonia, torticollis, delayed milestones, normal cognition; CK 163 |
| Esposito 2013 (F, birth) | Homozygous ITGA7 c.2644G>A **and** homozygous MYH7B c.2668C>T | Hypotonia, poor suck, hip dislocation, facial weakness, scoliosis, areflexia, normal CK, left ventricular non-compaction; sudden death at 11 y |
| Xia 2021 (M, onset 3 y, age 10 y) | Homozygous c.1088dupG (p.H364Sfs*15) | Slowly progressive proximal weakness and atrophy, tiptoe and waddling gait; CK 286 U/L; normal heart and breathing; no biopsy |
| Bugiardini 2022, family 1 (2 brothers) | Proband homozygous c.806_818del (p.S269fs) | Stridor at birth from vocal cord paresis; adult conduction disease, atrial flutter, ventricular arrhythmia, respiratory failure |
| Bugiardini 2022, family 2 (3 sisters) | c.2357+1G>A + c.2278-1G>A | Respiratory failure in their 40s–50s; heart block; mild ankle or limb-girdle weakness |

*Patient-level details for Hayashi 1998 come from the review table in [Xia 2021](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2021.706823/full). The other rows come from the full text of [Esposito 2013](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3695851/fullTextXML), Xia 2021 and [Bugiardini 2022](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML).

**Data-quality notes**
- Xia 2021 contradicts itself. The text gives the proband's CK as 286 U/L (normal 24–195), while its table says CK was normal.
- Xia 2021 also cites a patient from "Yu 2017" with two ITGA7 missense variants. Yu's main text classes its ITGA7 finding as a variant of uncertain significance and does not list those variants ([PMID 28403181](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5389788/fullTextXML)). I did not count this patient.
- Xia 2021 cites a "Karaca 2018" family with a complex brain and kidney phenotype. No nucleotide change is given, so I did not count it either.

### 3b. Childhood neuromuscular phenotypes

The counts out of 3 are HPO annotations, mostly sourced to Hayashi 1998 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:613204)).

| Phenotype | HPO term | Type | Frequency and notes |
|---|---|---|---|
| Motor delay | HP:0001270 (Motor delay) | Sign | 3/3 |
| Muscle weakness | HP:0001324 (Muscle weakness) | Symptom/sign | 3/3 |
| Proximal weakness | HP:0003701 (Proximal muscle weakness) | Sign | Reported in Xia 2021; slowly progressive |
| Hypotonia | HP:0001252 (Hypotonia) | Sign | 1/3, congenital |
| Torticollis | HP:0000473 (Torticollis) | Sign | 2/3 |
| Congenital hip dislocation | HP:0001374 (Congenital hip dislocation) | Sign | Hip dislocation in Hayashi patient 2; congenital in the Esposito patient |
| Gowers sign | HP:0003391 (Gowers sign) | Sign | 1/3 |
| Waddling gait | HP:0002515 (Waddling gait) | Sign | Hayashi patient 2; Xia proband |
| Muscle atrophy | HP:0003202 (Skeletal muscle atrophy) | Sign | Xia proband |
| Tiptoe gait | HP:0030051 (Tip-toe gait) | Sign | Xia proband |
| Scoliosis | HP:0002650 (Scoliosis) | Sign | Listed without a frequency; seen in the Esposito patient and the Xia proband's brother (brother's genotype not stated) |
| Intellectual disability | HP:0001249 (Intellectual disability) | Neurodevelopmental | 1/3; not a consistent feature |
| Raised CK | HP:0003236 (Elevated circulating creatine kinase activity) | Laboratory | 2/3, mild |
| Fibre-size variation | HP:0003557 (Increased variability in muscle fiber diameter) | Biopsy | 3/3 |
| Fatty replacement | HP:0012548 (Fatty replacement of skeletal muscle) | Biopsy | Hayashi patient 2 |
| Type 1 fibre predominance | HP:0003803 (Type 1 muscle fiber predominance) | Biopsy | Hayashi patient 1; Esposito patient (76%) |

UniProt states that patients often have joint contractures ([UniProt Q13683](https://rest.uniprot.org/uniprotkb/Q13683.txt)). I found little direct support for this in the primary ITGA7 case reports.

### 3c. Adult cardiac and respiratory phenotypes

All are from [Bugiardini 2022, PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML).

| Phenotype | HPO term | Where seen |
|---|---|---|
| Atrial flutter | HP:0004749 (Atrial flutter) | Both probands |
| AV block | HP:0001678 (Atrioventricular block) | Both probands: first-degree and intermittent Mobitz I in one, high-grade in the other |
| First-degree AV block | HP:0011705 (First degree atrioventricular block) | Family 1 proband, age 37 |
| Left bundle branch block | HP:0011713 (Left bundle branch block) | Family 2 proband |
| Premature ventricular beats | HP:0006682 (Premature ventricular contraction) | Family 1 proband, >3,000 per 24 h |
| Non-sustained ventricular tachycardia | HP:0004756 (Ventricular tachycardia) | Family 1 proband |
| Localised LV hypertrophy | HP:0001712 (Left ventricular hypertrophy) | Family 1 proband (15 mm); mild in his brother |
| Myocardial fibrosis | HP:0001685 (Myocardial fibrosis) | Family 1 proband (inferolateral); limited in his brother |
| Respiratory insufficiency | HP:0002093 (Respiratory insufficiency) | Family 1 proband and all three family 2 sisters (one had restrictive lung disease and died of respiratory insufficiency) |
| Nocturnal hypoventilation | HP:0002877 (Nocturnal hypoventilation) | Family 1 proband, early 50s |
| Vocal cord paresis | HP:0001604 (Vocal cord paresis) | Family 1 proband, neonatal |
| Limb-girdle weakness | HP:0003325 (Limb-girdle muscle weakness) | One sister, family 2 |

**Left ventricular noncompaction** (HP:0030682 (Left ventricular noncompaction)) should not be attributed to ITGA7. In the only reported family it tracked with the MYH7B variant ([PMID 23800289](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3695851/fullTextXML)).

**Quality of life.** No ITGA7-specific data (EQ-5D, SF-36 or similar) were found. Reported functional limits include difficulty running, climbing, jumping and squatting, and later dependence on nocturnal ventilation.

---

## 4. Genetic and Molecular Information

**Gene**

| Item | Detail |
|---|---|
| Symbol / ID | ITGA7, HGNC:6143 (ITGA7); NCBI Gene 3679; UniProt Q13683 ([HGNC](https://rest.genenames.org/fetch/symbol/ITGA7)) |
| Location | 12q13.2; GRCh38 chr12:55,684,568–55,716,400 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:6143)) |
| MANE Select transcript | NM_002206.3 (ClinGen) |
| Structure | "at least 27 exons spanning a region of about 22.5 kb" ([PMID 10403775](https://pubmed.ncbi.nlm.nih.gov/10403775/)) |
| Protein | 1,181 aa, single-pass membrane protein; pairs with integrin β1; six named splice isoforms ([UniProt](https://rest.uniprot.org/uniprotkb/Q13683.txt)) |
| Constraint | pLI 0, LOEUF 0.74 (gnomAD v4.0, via ClinGen). *Inference:* this fits a recessive gene in which heterozygous loss is tolerated |

**Key published variants (NM_002206.3)**

| Variant | Type | gnomAD (Ensembl VEP) | Assessment |
|---|---|---|---|
| c.1506-2A>G | Splice acceptor | 6.9×10⁻⁷ | ClinVar pathogenic |
| c.2712+2T>C | Splice donor | None returned | ClinVar pathogenic, but no assertion criteria (1998 submission) |
| c.1205delG (p.Gly402Valfs*104) | Frameshift | Not looked up | Published with c.2712+2T>C |
| c.806_818del (p.S269fs) | Frameshift | 1.4×10⁻⁶ | Homozygous; protein absent |
| c.2357+1G>A | Splice donor | 1.0×10⁻⁴ (exomes) | Protein absent; mixed ClinVar classifications |
| c.2278-1G>A | Splice acceptor | None reported in the paper | Protein absent |
| c.1088dupG (p.H364Sfs*15) | Frameshift | None returned | Homozygous; protein not tested |
| **c.2644G>A (p.Glu882Lys)** | Missense | **3.6×10⁻³ (exomes); 2.8×10⁻² in Ashkenazi Jewish exomes** | **ClinVar: conflicting; treat as doubtful** |

Sources: [Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_002206.3:c.2644G>A?content-type=application/json&refseq=1); [ClinVar VCV000094041](https://www.ncbi.nlm.nih.gov/clinvar/variation/94041/); and the case reports above.

**Why c.2644G>A is doubtful.** *Inference:* at an allele frequency of about 2.8%, roughly 1 in 1,300 Ashkenazi Jewish individuals would be homozygous. That cannot be reconciled with a highly penetrant disease affecting fewer than 1 in 1,000,000 people. The original support was *in silico* only, with no protein or splicing data from the family ([PMID 23800289](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3695851/fullTextXML)).

**ClinVar overview.** A search returned 1,174 ITGA7 records, including 48 tagged pathogenic and 512 of uncertain significance ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar?term=ITGA7)). The pathogenic records reviewed were mostly frameshift or nonsense variants, usually from single submitters. A few were large multi-gene copy-number variants.

**Origin and consequence.** Variants are germline. The mechanism is loss of function: "The complete absence of the integrin α7 protein in muscle supports the ITGA7 mutations are pathogenic." ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)). No gain-of-function or dominant-negative mechanism was found.

**Modifier genes.** None are established. Esposito 2013 proposed a digenic effect with MYH7B (HGNC:15906 (MYH7B)): "The severe phenotype of the proband is most likely due to a synergic effect of these two mutations." ([PMID 23800289](https://pubmed.ncbi.nlm.nih.gov/23800289/)). Given the frequency of the ITGA7 variant, this needs caution.

**Epigenetics and chromosomal abnormalities.** No disease-specific epigenetic data were found. No recurrent chromosomal abnormality is known to cause this disease.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause or trigger was found. This is a monogenic disorder. One sister in family 2 developed respiratory failure after surgery ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)). *Inference:* this suggests perioperative vulnerability, but it is one case.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic ITGA7 truncating or splice variants** lead to **absent functional integrin α7**. *Demonstrated in human muscle* ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)).
2. **Absent α7** results in **loss of the α7β1 laminin receptor, with reduced β1D at the sarcolemma**. *Demonstrated in both human probands; laminin α2 was normal in the one tested* (same source).
3. **Loss of α7β1** leads to **a weakened link between the muscle fibre and the extracellular matrix, separate from the dystrophin complex**. *Demonstrated in mice:* "alpha 7 beta 1 integrin represents an indispensable linkage between the muscle fibre and the extracellular matrix" ([PMID 9354797](https://pubmed.ncbi.nlm.nih.gov/9354797/)).

From step 3 the mechanism branches:

- **Branch A: junction failure**
  - 4A. The weakened link causes **abnormal muscle–tendon junctions**. In mice these "lose their interdigitations", and myofilaments retract from the membrane ([PMID 10616209](https://pubmed.ncbi.nlm.nih.gov/10616209/)).
  - 5A. Junction failure results in **progressive fibre damage**. In mice, matrix changes at the junction precede the dystrophy ([PMID 12588796](https://pubmed.ncbi.nlm.nih.gov/12588796/)).
  - 6A. This leads to **weakness and motor delay**. *Inferred for humans.*
- **Branch B: impaired repair**
  - 4B. Loss of α7 causes **delayed satellite-cell activation and defective regeneration** after injury in mice ([PMID 19074617](https://pubmed.ncbi.nlm.nih.gov/19074617/)).
  - 5B. Poor repair contributes to **fibre-size variation and fatty replacement**. *Inferred for humans.*
- **Branch C: respiratory muscle**
  - 4C. Loss of α7 leads to **diaphragm fibrosis** in mice, worse than in the gastrocnemius ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)).
  - 5C. This results in **late respiratory insufficiency**. *Inferred; human diaphragm was not examined.*
- **Branch D: heart**
  - 4D. Loss of α7 causes **connexin-43 to move from intercalated discs to the lateral membrane** in mouse heart (same source).
  - 5D. This is proposed to result in **slowed conduction and reduced contraction**. Both are present in mice, but the causal step is *inferred*.
  - 6D. This leads to **heart block, arrhythmia and dysfunction** in adults. *Observed in patients; mechanism inferred.*

### Supporting detail

- **Signalling.** The best direct evidence comes from *raising* α7, not losing it. In dystrophin/utrophin-deficient mice, extra α7β1 acts "through the activation of the ILK, AKT" pathway and was associated with fewer dying cells ([PMID 21216283](https://pubmed.ncbi.nlm.nih.gov/21216283/)). Deleting integrin-linked kinase (HGNC:6040 (ILK)) in mouse muscle gives a similar dystrophy, and ILK "may act as a cytoplasmic effector of alpha 7 beta1-integrin" ([PMID 18055553](https://pubmed.ncbi.nlm.nih.gov/18055553/)).
- **Relationship to laminin-α2.** α7β1D integrins are "the de facto receptors for merosin in skeletal muscle" ([PMID 9312189](https://pubmed.ncbi.nlm.nih.gov/9312189/)). Removing both molecules in mice "did not exacerbate the severe phenotype" of laminin-α2 loss ([PMID 26355035](https://pubmed.ncbi.nlm.nih.gov/26355035/)), consistent with a shared pathway.
- **Relationship to dystrophin.** α7 rises in Duchenne patients and *mdx* mice, probably as compensation ([PMID 9427295](https://pubmed.ncbi.nlm.nih.gov/9427295/)). Losing both α7 and dystrophin kills mice within weeks ([PMID 16684813](https://pubmed.ncbi.nlm.nih.gov/16684813/)).
- **Matrix remodelling.** Laminin α5 was upregulated on the myofibre basal lamina in the family 2 proband and in null mouse diaphragm ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)). *Inference:* this may be compensatory.
- **Calcium handling.** In mouse heart cells, α7β1D overexpression limited mitochondrial calcium overload, and β1D bound the RyR2 calcium channel ([PMID 24091324](https://pubmed.ncbi.nlm.nih.gov/24091324/)). A role in patients is speculative.
- **Blood vessels.** α7-null mice had abnormal vascular smooth muscle, and some null embryos had cerebral haemorrhage ([PMID 16003770](https://pubmed.ncbi.nlm.nih.gov/16003770/)). I found no equivalent report in patients.
- **Immune and metabolic changes, omics, single-cell, spatial and CRISPR data.** No patient-based ITGA7 studies were found.

### Suggested ontology terms

| Category | Terms |
|---|---|
| GO, process | GO:0007160 (cell-matrix adhesion); GO:0007229 (integrin-mediated signaling pathway); GO:0043403 (skeletal muscle tissue regeneration); GO:0046716 (muscle cell cellular homeostasis); GO:0061337 (cardiac conduction); GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction) |
| GO, function | GO:0043236 (laminin binding) |
| CL | CL:0008002 (skeletal muscle fiber); CL:0000594 (skeletal muscle satellite cell); CL:0000056 (myoblast); CL:0000746 (cardiac muscle cell); CL:0000359 (vascular associated smooth muscle cell), mouse evidence only |

---

## 7. Anatomical Structures Affected

| Level | Structure | Evidence |
|---|---|---|
| Primary organ/tissue | UBERON:0001134 (skeletal muscle tissue) | Human biopsies |
| Primary organ | UBERON:0000948 (heart) | Human adults and mice |
| Conduction tissue | UBERON:0002350 (conducting system of heart) | Human ECG findings; mice |
| Respiratory muscle | UBERON:0001103 (diaphragm) | Fibrosis in mice; inferred in humans |
| Secondary | UBERON:0001130 (vertebral column) | Scoliosis |
| Subcellular | GO:0042383 (sarcolemma); GO:0034677 (integrin alpha7-beta1 complex); GO:0005927 (muscle tendon junction); GO:0005604 (basement membrane); GO:0014704 (intercalated disc); GO:0031594 (neuromuscular junction) | Human and mouse |

**Body systems:** musculoskeletal, cardiovascular and respiratory. Central nervous system involvement is uncertain; intellectual disability was reported in 1 of the 3 original patients.

**Lateralisation:** The family 2 proband had bilateral ankle weakness and the Xia proband had weakness in both limbs. No consistent asymmetry was reported.

---

## 8. Temporal Development

- **Onset:** Orphanet lists neonatal and infantile onset ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/34520)). HPO records infantile onset in 2/3 and HP:0003577 (Congenital onset) in 1/3 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:613204)). Weakness began at age 3 in the Xia proband. The adult families came to attention with cardiac or respiratory disease.
- **Pattern:** Insidious, chronic and lifelong.
- **Progression:** Slow in the Xia proband. No formal staging system was found.
- **Cardiac timeline:** "The patients exhibited cardiac dysrhythmia and dysfunction from the third decade of life" ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)). In the family 1 proband, documented cardiac findings date from age 37, with respiratory failure from his early 50s.
- **Remission:** None reported.
- **Critical period:** *Inference:* cardiac and respiratory surveillance matters most from early adulthood, even in people with mild limb weakness.

---

## 9. Inheritance and Population

| Item | Finding |
|---|---|
| Prevalence | <1 per 1,000,000, validated ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/34520)) |
| Incidence | Not available |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) |
| Penetrance | Listed as complete in [PanelApp](https://panelapp.genomicsengland.co.uk/panels/207/gene/ITGA7); not tested in a cohort |
| Expressivity | Variable: childhood weakness to adult cardiorespiratory disease |
| Carriers | Heterozygous parents were asymptomatic in the Xia family |
| Anticipation, germline mosaicism | No evidence found |
| Founder effect | None proven. c.2712+2T>C was shared by two of the unrelated Hayashi patients |
| Consanguinity | Xia family and Esposito family |
| Carrier frequency | No overall figure. *Inference:* c.2357+1G>A alone implies about 1 carrier in 5,000 |
| Sex ratio | Both sexes affected; numbers too small for a ratio |
| Geography | Reported families include a Chinese family, a family from Kashmir and a family from the Netherlands; no endemic area known |

**Rarity in large cohorts**
- A UK study of 1,927 unrelated individuals made 553 genetic diagnoses across 59 genes. ITGA7 was on the gene panel but was not reported as a diagnosis ([Cicala 2026, PMID 41836883](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12983527/fullTextXML)).
- A 2026 Iranian exome study lists ITGA7 in its abstract. The person carried a single heterozygous frameshift and was classed as a carrier, so this is not an affected case ([Soltani 2026, PMID 42553504](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13434219/fullTextXML)).

---

## 10. Diagnostics

### Clinical tests

| Test | Reported findings | Comment |
|---|---|---|
| CK | 163–528 IU/L in childhood cases; normal in the Esposito patient | A normal CK does not exclude the disease |
| EMG | Xia proband: mostly described as neurogenic | Unusual for a muscle disease; single patient |
| Muscle biopsy: NCIT:C51895 (Muscle Biopsy) | Fibre-size variation, type 1 predominance, fatty replacement; one report notes no necrosis | Often mild and non-specific |
| Immunostaining | Absent α7, reduced β1D, normal laminin α2 | Supportive, not diagnostic alone |
| ECG and Holter: NCIT:C38053 (Electrocardiography) | AV block, bundle branch block, atrial flutter, ventricular ectopy | Relevant even with mild weakness |
| Echo and cardiac MRI: NCIT:C16525 (Echocardiography Test) | Localised hypertrophy, late-enhancement fibrosis | Family 1 |
| Respiratory tests | Hypercapnia, nocturnal hypoventilation | Numeric FVC not given in the text read |
| Brain MRI | Normal in Hayashi patient 1 and the Esposito patient | |

### Pitfalls of α7 staining

- **Secondary loss is common.** α7 was reduced in 35 of 210 patients with unexplained dystrophy or myopathy. Of 30 screened, only one had a missense variant, and no second allele was found ([PMID 12057917](https://pubmed.ncbi.nlm.nih.gov/12057917/)).
- **It can be secondary to laminin-α2 deficiency.** Sarcolemmal α7B was reduced in six such patients ([PMID 10371075](https://pubmed.ncbi.nlm.nih.gov/10371075/)).
- **Age matters.** In normal human muscle, α7B "was first detected at 2 years of age" (same source). *Inference:* absent staining in an infant may be normal.

### Genetic testing

*Suggested approach (inference from the evidence above):*
1. Use a congenital muscular dystrophy or myopathy gene panel, or NCIT:C101295 (Whole Exome Sequencing). ITGA7 is on the [NHS/Genomics England panel](https://panelapp.genomicsengland.co.uk/panels/207/gene/ITGA7).
2. Look for two loss-of-function alleles, confirm they are in trans by testing parents, and include copy-number analysis.
3. Confirm missense or uncertain splice variants with protein or RNA studies.
4. Look for a second diagnosis if the only finding is c.2644G>A.

Bugiardini 2022 recommends ITGA7 screening in genetically unexplained myopathy, especially with predominant respiratory involvement. Karyotype, FISH, mitochondrial DNA and repeat-expansion tests do not detect the known ITGA7 variants; they are relevant only to other diagnoses. No validated RNA, protein, metabolite or liquid-biopsy test was found.

### Clinical criteria and differential diagnosis

No ITGA7-specific diagnostic criteria were found. The 2015 AAN/AANEM guideline covers congenital muscular dystrophy generally ([PMID 25825463](https://pubmed.ncbi.nlm.nih.gov/25825463/)).

| Condition | Distinguishing point |
|---|---|
| MONDO:0011925 (congenital merosin-deficient muscular dystrophy 1A) | Laminin α2 is deficient; α7 loss is secondary |
| MONDO:0000355 (Ullrich congenital muscular dystrophy) | Collagen VI abnormality |
| MONDO:0009711 (congenital fiber-type disproportion myopathy) | Overlapping biopsy pattern (type 1 fibre changes) |
| MONDO:0010679 (Duchenne muscular dystrophy) | α7 is increased, not absent |
| Alpha-dystroglycan-related dystrophies | Abnormal alpha-dystroglycan staining; found in 25% of one congenital dystrophy series ([PMID 18160674](https://pubmed.ncbi.nlm.nih.gov/18160674/)) |

**Screening:** No newborn screening programme specific to this disease was found. Cascade testing of siblings is reasonable once both family variants are known.

---

## 11. Outcome / Prognosis

- **Survival rates and life expectancy:** Not available. Survival into the 50s and 60s is documented.
- **Reported deaths:** One sister in family 2 died of respiratory insufficiency at age 55 ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)). The Esposito patient died suddenly at 11, but had ventricular non-compaction and an MYH7B variant, so the death cannot be assigned to ITGA7.
- **Morbidity:** Proximal weakness in childhood; arrhythmia, heart block and ventilatory failure in adults.
- **Complications:** Scoliosis, respiratory failure, right heart failure with pulmonary hypertension (one sister), conduction disease needing a device.
- **Recovery:** No spontaneous recovery reported.
- **Prognostic markers:** None validated. Limb weakness appears to be a poor guide to cardiorespiratory risk, since the adult patients had "relatively mild limb muscle involvement" ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)).

---

## 12. Treatment

**No approved disease-specific treatment was found.** Care is supportive.

### Treatments used in reported patients

| Treatment | NCIT term | Evidence |
|---|---|---|
| Physiotherapy and rehabilitation | NCIT:C15302 (Physical Therapy); NCIT:C15315 (Rehabilitation) | Xia family; response not measured |
| Bilevel ventilation | NCIT:C171457 (Non-Invasive Mechanical Ventilation) | Family 1 proband |
| Atrial flutter ablation | NCIT:C100068 (Cardiac Ablation) | Family 1 proband |
| Implantable defibrillator | NCIT:C93238 (Implantable Cardioverter-Defibrillator) | Family 1 proband: progressive conduction disease, ventricular tachycardia, presyncope |
| Pacemaker | NCIT:C94198 (Cardiac Pacemaker) | Family 2 proband: high-grade AV block |

In the Xia family, the proband's brother was said to improve after vitamin B12. His genotype was not stated, and he had limb pain and red-cell abnormalities. This is not evidence of B12 treating ITGA7 disease.

### General standards of care

- The guideline states: "Multidisciplinary care by experienced teams is important for diagnosing and promoting the health of children with CMD." ([PMID 25825463](https://pubmed.ncbi.nlm.nih.gov/25825463/))
- It also found insufficient evidence to judge specific respiratory, orthopaedic and nutritional interventions.
- An international consensus covers seven care areas, including pulmonology, cardiology, orthopaedics and palliative care ([PMID 21078917](https://pubmed.ncbi.nlm.nih.gov/21078917/)).
- Other applicable terms: NCIT:C15747 (Supportive Care); NCIT:C121351 (Occupational Therapy); NCIT:C157986 (Spinal Fusion) if scoliosis requires it. I found no ITGA7-specific surgical outcomes.

### Experimental approaches (animal evidence only)

| Approach | Model | Result | Relevance |
|---|---|---|---|
| Laminin-111 protein | **α7-null mice** | "restored myogenic repair and muscle regeneration in alpha7 integrin-null muscle to wild-type levels" ([PMID 19074617](https://pubmed.ncbi.nlm.nih.gov/19074617/)) | Most direct evidence for this disease |
| AAV-ITGA7: NCIT:C15238 (Gene Therapy) | Dystrophin/utrophin-deficient mice | "significantly extended longevity" ([PMID 26076707](https://pubmed.ncbi.nlm.nih.gov/26076707/)) | Shows delivery is feasible; not tested here in α7-null disease |
| AAV-ITGA7, limb delivery | *mdx* mice | About 50% of fibres overexpressed α7 in two muscles; less force loss after injury ([PMID 23319059](https://pubmed.ncbi.nlm.nih.gov/23319059/)) | As above |
| CHEBI:38940 (sunitinib) | *mdx* mice | Described as "a potent α7 integrin enhancer" ([PMID 30806670](https://pubmed.ncbi.nlm.nih.gov/30806670/)) | *Inference:* unlikely to help patients with two null alleles |
| SU9516 | *mdx* mice | Raised α7β1 and improved pathology ([PMID 28391962](https://pubmed.ncbi.nlm.nih.gov/28391962/)) | Same limitation |

**Clinical trials.** Searching ClinicalTrials.gov for "ITGA7" returned one study: the observational Congenital Muscle Disease registry, [NCT01403402](https://clinicaltrials.gov/study/NCT01403402). It is recruiting and lists this disease by name. No interventional ITGA7 trial was found.

**Pharmacogenomics, cell therapy, RNA therapy, immunotherapy:** No ITGA7-disease-specific data were found.

---

## 13. Prevention

- **Primary:** The disease cannot be prevented by lifestyle or environmental change. Options are NCIT:C15240 (Genetic Counseling), carrier testing of relatives, and prenatal or preimplantation testing once both family variants are known. By standard recessive inheritance, each child of two carriers has a 25% risk.
- **Secondary:** Test siblings early and begin cardiac and respiratory surveillance before symptoms. Bugiardini 2022 highlights the need for long-term cardiac monitoring ([PMID 36444867](https://pubmed.ncbi.nlm.nih.gov/36444867/)).
- **Tertiary:** *Reasonable measures by extension from general congenital muscular dystrophy care:* periodic ECG, Holter and echocardiography; lung function including overnight assessment; spine monitoring; and careful anaesthetic planning. No ITGA7-specific schedule was found.
- **Immunisation, public health and drug prophylaxis:** No disease-specific guidance was found.

---

## 14. Other Species / Natural Disease

**Orthologues**

| Species | Gene ID (NCBI) | Ensembl |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | 16404 | ENSMUSG00000025348 |
| Rat | 81008 | ENSRNOG00000007905 |
| NCBITaxon:9615 (Canis lupus familiaris) | 481097 | ENSCAFG00845005303 |
| NCBITaxon:7955 (Danio rerio) | 100006255 | ENSDARG00000109859 |

All four are one-to-one orthologues of human ITGA7 ([Ensembl](https://rest.ensembl.org/homology/symbol/human/ITGA7?content-type=application/json&type=orthologues&format=condensed)). Only the mouse NCBI record was opened to confirm its symbol; the others are single search hits.

- **Natural disease:** I found no naturally occurring ITGA7 disease in animals, but the OMIA query failed, so this is not a confirmed absence.
- **Comparative biology:** Mouse and human findings agree on absent α7, reduced β1D, conduction defects and respiratory muscle involvement or failure. Vascular and embryonic defects are reported only in mice.
- **Transmission:** Not applicable; this is a genetic disorder with no zoonotic potential.

---

## 15. Model Organisms

### α7-null mice

MGI lists Itga7<sup>tm1Umr</sup> (MGI:2153005) as a model of this disease ([MGI](https://www.informatics.jax.org/marker/MGI:102700)).

| Human feature | Mouse finding | Match |
|---|---|---|
| Progressive muscle disease | Progressive dystrophy from soon after birth, varying between muscles; "viable and fertile" ([PMID 9354797](https://pubmed.ncbi.nlm.nih.gov/9354797/)) | Good |
| Conduction disease | Longer P, PR, QRS and QT at 10 months (8 null, 10 wild type) ([PMID 36444867](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9851448/fullTextXML)) | Good |
| Cardiac dysfunction | Reduced ejection fraction and cardiac output (12 per group) (same source) | Partial |
| Myocardial fibrosis | No difference from wild type (same source) | **Not reproduced** |
| Respiratory failure | Diaphragm fibrosis at 8 months (same source) | Partial |
| Weak muscle | Little change in one limb muscle at 19 days unless dystrophin was also absent ([PMID 23990247](https://pubmed.ncbi.nlm.nih.gov/23990247/)) | Mild |
| Not reported in patients | Partial embryonic lethality, vascular and placental defects ([PMID 16003770](https://pubmed.ncbi.nlm.nih.gov/16003770/); [PMID 17904217](https://pubmed.ncbi.nlm.nih.gov/17904217/)) | Mouse only |

The original null strain was described as viable, while a separate LacZ knock-in line showed partial embryonic lethality. *Inference:* allele or genetic background may explain the difference.

### Combined models

| Model | Outcome |
|---|---|
| α7 + dystrophin null | "died at 2-4 weeks of age" ([PMID 16684813](https://pubmed.ncbi.nlm.nih.gov/16684813/)); a second group reported death within 24–28 days ([PMID 16476707](https://pubmed.ncbi.nlm.nih.gov/16476707/)) |
| α7 + utrophin null | "ninefold reduction in endurance and 1.6-fold decrease in muscle strength" ([PMID 19729483](https://pubmed.ncbi.nlm.nih.gov/19729483/)) |
| α7 + γ-sarcoglycan null | Death "before one month of age" ([PMID 15252120](https://pubmed.ncbi.nlm.nih.gov/15252120/)) |
| α7 + laminin α2 null | No worse than laminin α2 loss alone ([PMID 26355035](https://pubmed.ncbi.nlm.nih.gov/26355035/)) |

### Other systems

- **Cells:** C2C12 myoblasts with extra α7 adhere better to laminin and resist apoptosis ([PMID 18045857](https://pubmed.ncbi.nlm.nih.gov/18045857/)).
- **Zebrafish, dog, patient iPSC or organoid models of ITGA7 loss:** None found in my searches.

**Best uses:** studying muscle–tendon junction failure, regeneration, conduction disease and laminin-based or gene-replacement therapy.
**Main limits:** mild limb phenotype, no myocardial fibrosis, vascular effects not reported in patients, and no model of the cognitive findings.

---

## Evidence Gaps and Curation Advice

1. **Do not use absent α7 staining as sole proof** of this diagnosis. Require biallelic ITGA7 variants.
2. **Do not curate c.2644G>A as clearly pathogenic**, and keep left ventricular non-compaction out of the ITGA7 phenotype.
3. **Add adult cardiac and respiratory phenotypes.** They are absent or incomplete in the current HPO annotations. Note that they rest on two families.
4. **Record frequencies as counts** (for example 3/3), not percentages.
5. **Treat Hayashi patient 3 as genetically unconfirmed**, because no coding variant was found.
6. **Check the sources I could not open** before finalising: OMIM 613204, the Orphanet clinical summary, OMIA, and the Bugiardini 2022 supplementary patient table.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 5 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 34 |
| On topic | 19 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:23990247` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.3389/fgene.2021.706823` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 85 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 60 |
| Terms named correctly | 60 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613204` (3 mentions)
- `MGI:2153005` (1 mention)
- `MGI:102700` (2 mentions)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000473` (1 mention)
- `HP:0002515` (1 mention)
- `HP:0003202` (1 mention)
- `GO:0061337` (1 mention)
- `CL:0000594` (1 mention)
- `CL:0000359` (1 mention)

79 of 85 terms resolved to a current term; the rest could not be looked up either way.