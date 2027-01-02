---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:07.137021'
end_time: '2026-12-23T19:57:09.430078'
duration_seconds: 542.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CHAMP1-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0014699
  category: Mendelian
  causal_genes: CHAMP1
  omim_id: OMIM:616579
  synonyms: CHAMP1-related intellectual disability-facial dysmorphism-behavioral abnormalities
    syndrome; MRD40; NEDHILD; intellectual developmental disorder, autosomal dominant
    40; intellectual disability, autosomal dominant 40; mental retardation, autosomal
    dominant 40; mental retardation, autosomal dominant type 40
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
  web_search_requests: 4
  num_turns: 26
  total_cost_usd: 1.8556844600000002
  session_id: db9468a4-fb22-4cda-94c6-0ccf290ed29c
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Read
  tool_calls: 104
  retrieval_calls: 97
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 33
  verified: 32
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.03
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 32
  on_topic: 24
  unresolved_references:
  - DOI:10.1007/s00439-023-02578-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 5
  not_configured_terms:
  - OMIM:616579
  - ORPHA:692193
  - ORDO:692193
  - NC_000013.11:114
  - MGI:1196398
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CHAMP1-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0014699 (if available)
- **Causal gene(s):** CHAMP1
- **OMIM:** OMIM:616579
- **Synonyms:** CHAMP1-related intellectual disability-facial dysmorphism-behavioral abnormalities syndrome; MRD40; NEDHILD; intellectual developmental disorder, autosomal dominant 40; intellectual disability, autosomal dominant 40; mental retardation, autosomal dominant 40; mental retardation, autosomal dominant type 40
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CHAMP1-Related Neurodevelopmental Disorder** covering all of the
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

I'll research this disease comprehensively. Let me start by loading my search tools and running initial queries.

I'll begin research with several parallel searches covering the key sources.

I have a strong foundation. Let me now fetch the key primary sources in detail and gather more specifics on phenotype frequencies, mechanism, and ontology IDs.

WebFetch is hitting bot challenges on PMC/PubMed. Let me check the proxy guidance and use NCBI E-utilities and Europe PMC APIs instead, which are more reliable.

Bash needs approval. Let me use the web-fetch agent against API endpoints (NCBI E-utilities and Europe PMC) that return structured text rather than bot-challenged HTML.

Citations are now solid. Let me get full-text phenotype details from the open-access review and Garrity cohort, plus look up ontology IDs via EBI's OLS and MONDO/HGNC APIs.

Good data. Let me resolve the remaining ontology labels (GO terms, HPO terms via OLS) and the NCBI gene record in a final round.

One more targeted fetch for the mouse model and DNA-repair mechanism papers, then I'll write the report.

I now have comprehensive, well-sourced material across all domains. Here is the report.

---

# CHAMP1-Related Neurodevelopmental Disorder — Comprehensive Research Report

**Interpretation note:** This report covers the Mendelian neurodevelopmental disorder caused by heterozygous variants in the **CHAMP1 gene** (Chromosome Alignment-Maintaining Phosphoprotein 1; `HGNC:20311`), corresponding to `MONDO:0014699` and `OMIM:616579`. CHAMP1 (aliases CAMP, C13orf8, ZNF828, CHAMP, MRD40, NEDHILD) sits on chromosome 13q34. Several serial-numbered synonyms ("intellectual developmental disorder, autosomal dominant 40" / MRD40) and the acronym NEDHILD all refer to this same CHAMP1 entity; I verified the gene identity against the NCBI Gene record (Gene ID 283489) and MONDO/ORDO entries rather than relying on the names.

A methodological caveat applies throughout: this is a rare disorder described in a cumulative published literature of roughly 40–60 individuals. Cohorts are small (5–16 patients each), there is no formal prevalence estimate, no disease-specific therapy, and no clinical trials. Where I could not retrieve a figure, I say so rather than inventing one. PMC/PubMed HTML was bot-blocked during research; citations and quotes were retrieved through the NCBI E-utilities and Europe PMC REST APIs and EBI OLS4, so a few long verbatim abstract quotes are necessarily short excerpts.

---

## 1. Disease Information

CHAMP1-related neurodevelopmental disorder is an autosomal dominant Mendelian condition characterized by global developmental delay, moderate-to-severe intellectual disability with disproportionately severe speech/language impairment, muscular hypotonia, a recognizable facial gestalt, and a complex neurobehavioral profile (autism spectrum features, ADHD, repetitive and sensory behaviors). It was first delineated in 2015 by Hempel et al., who "establish[ed] deleterious de novo mutations in CHAMP1 as a cause of intellectual disability" (PMID 26340335, *Am J Hum Genet* 2015;97(3):493–500).

**Key identifiers (verified this session):**
- **MONDO:** `MONDO:0014699` — "neurodevelopmental disorder with hypotonia, impaired language, and dysmorphic features" (EBI OLS4)
- **OMIM:** 616579 (disease/phenotype); 616327 (CHAMP1 gene) (NCBI Gene 283489)
- **Orphanet/ORDO:** `ORPHA:692193` / `ORDO:692193` — "CHAMP1-related intellectual disability-facial dysmorphism-behavioral abnormalities syndrome" (EBI OLS4)
- **HGNC (gene):** `HGNC:20311` (CHAMP1) (NCBI Gene, EBI OLS4)
- **ICD-10/ICD-11/MeSH:** No CHAMP1-specific code was retrievable; the condition maps to generic categories (e.g., ICD-10 F79 unspecified intellectual disability / Q87-type congenital malformation syndromes). *Not retrieved — treat as not established.*

**Synonyms (from MONDO/ORDO):** NEDHILD; MRD40; CHAMP1 disorder; intellectual developmental disorder, autosomal dominant 40; intellectual disability, autosomal dominant 40; CHAMP1-related intellectual disability-facial dysmorphism-behavioral abnormalities syndrome.

**Data provenance:** Evidence is a mix of individual-patient data (case reports and prospectively phenotyped cohorts enrolled through Simons Searchlight) aggregated into disease-level reviews — not population EHR datasets. This is individual-patient–derived knowledge aggregated into disease descriptions.

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by heterozygous, almost always *de novo* variants in CHAMP1. In the founding series, trio whole-exome sequencing "identified de novo deleterious mutations in CHAMP1 in five unrelated individuals" (Hempel et al., PMID 26340335). Subsequent series (Tanaka et al., PMID 27148580; Isidor et al. 2016 *Hum Mutat*; Garrity et al. 2021, PMID 34021018) confirmed recurrent *de novo* truncating variants.

**Genetic risk factors.** The causal variants themselves are the risk determinant; there are no reported susceptibility loci or modifier genes established for this Mendelian disorder. The gene is intolerant to loss-of-function: Hempel et al. reported ExAC contained no loss-of-function CHAMP1 variant among >110,000 alleles, and none of their variants appeared in dbSNP, ExAC, or 1000 Genomes.

**Environmental risk factors.** None identified. Because variants are overwhelmingly *de novo*, advanced parental age is a plausible general contributor to *de novo* mutation rate, but no CHAMP1-specific parental-age or environmental association has been reported. *Not established — treat as not applicable.*

**Protective factors / gene–environment interactions.** No genetic or environmental protective factors, and no gene–environment interactions, have been reported for this disorder. *Not applicable / not retrieved.*

---

## 3. Phenotypes

Frequencies below are primarily from Garrity et al. 2021 (n=14 prospectively assessed; PMID 34021018, PMC8327885) and the Hempel 2015 founding cohort (n=5), with behavioral percentages from Levy et al. 2022 (n=11; PMID 35271727, *Hum Mol Genet* 31(15):2582–2594). "GDD/ID" denotes global developmental delay / intellectual disability.

| Phenotype | Frequency | Source | Suggested HPO term |
|---|---|---|---|
| Intellectual disability / developmental delay (moderate–severe) | 14/14 (100%); 5/5 | Garrity; Hempel | `HP:0001249` (Intellectual disability), `HP:0001263` (Global developmental delay) |
| Muscular hypotonia | 14/14 (100%); 5/5 | Garrity; Hempel | `HP:0001252` (Hypotonia) |
| Impaired/absent speech | 5/5 (no speech in 2/5) | Hempel | `HP:0000750` (Delayed speech and language development), `HP:0001344` (Absent speech) |
| Ophthalmologic abnormality | 13/14 (92.9%) | Garrity | — |
| Hyperopia | 8/14 (57.1%); 4/5 | Garrity; Hempel | `HP:0000540` (Hypermetropia) |
| Strabismus | 8/14 (57.1%) | Garrity | `HP:0000486` (Strabismus) |
| Nystagmus | 3/14 (21.4%) | Garrity | — |
| Constipation | 9/14 (64.3%) | Garrity | `HP:0002019` (Constipation) |
| Gastroesophageal reflux (GERD) | 8/14 (57.1%) | Garrity | `HP:0002020` (Gastroesophageal reflux) |
| Feeding difficulties | 6/14 (42.9%); 4/5 neonatal | Garrity; Hempel | `HP:0011968` (Feeding difficulties) |
| Otitis media (recurrent) | 11/14 (78.6%) | Garrity | — |
| Microcephaly | 8/14 (57.1%) table; text 21.4% congenital + 21.4% acquired; 3/5 | Garrity; Hempel | `HP:0000252` (Microcephaly) |
| Autism spectrum disorder | 5/14 (35.7%); 33% | Garrity; Levy | `HP:0000729` (Autistic behavior) |
| ADHD | ~60% | Levy | `HP:0007018` (Attention deficit hyperactivity disorder) |
| Seizures/epilepsy | 5/14 (35.7%); "30–50% or higher" | Garrity; Xu review | `HP:0001250` (Seizure) |
| Urinary incontinence | 5/14 (35.7%) | Garrity | — |
| Fecal incontinence | 4/14 (28.6%) | Garrity | — |
| Skeletal abnormalities (incl. scoliosis) | 4/14 (28.6%) | Garrity | — |
| Short philtrum | 5/5 | Hempel | `HP:0000322` (Short philtrum) |
| Hypertelorism | common (no %) | Garrity | `HP:0000316` (Hypertelorism) |

**Facial dysmorphism.** Recurrent features: short philtrum (5/5 Hempel), everted/thin tented upper lip (5/5), long face, upslanting palpebral fissures, epicanthic folds, low-set ears, pointed chin (each 3/5 Hempel), and hypertelorism and broad nasal bridge (Garrity). An open-mouth appearance with drooling (4/5) reflects orofacial hypotonia.

**Behavioral phenotype (Levy 2022).** "60% of participants met the criteria for attention-deficit/hyperactivity disorder (ADHD)"; ASD in 33%; prominent repetitive behaviors and sensory-seeking symptoms; treatment rates for ADHD were described as low. A notable, consistently reported trait is a friendly/sociable demeanor (5/5 in Hempel) alongside decreased pain sensation (4/5 Hempel; "high pain tolerance" ~41.7% Garrity).

**Characteristics.** Onset is congenital/neonatal (hypotonia, feeding problems apparent in first months). Severity is moderate-to-severe for ID and typically severe for expressive language. Course is non-progressive/static (developmental, not neurodegenerative) — Garrity explicitly reported no developmental regression. Motor milestones are markedly delayed: independent walking at a mean of ~33.9 months (range to 48 months), first words ~35 months.

**Quality-of-life impact.** Adaptive functioning is globally low: Garrity reported a mean Vineland Adaptive Behavior Composite of 53.1 (communication 56.4, daily living 54.5, socialization 56.2). Per-phenotype QoL instruments (EQ-5D/SF-36) have not been applied to this disorder. *Formal QoL metrics not retrieved.*

---

## 4. Genetic / Molecular Information

**Causal gene.** CHAMP1 — "chromosome alignment maintaining phosphoprotein 1" (NCBI Gene 283489; `HGNC:20311`; gene-OMIM 616327). Location: chromosome 13q34; GRCh38 `NC_000013.11:114,314,502–114,327,321` (plus strand); **3 exons**; Ensembl `ENSG00000198824`; principal transcript RefSeq `NM_032436.4`, protein `NP_115812`; UniProt `Q96JM3` (verified via NCBI Gene efetch/esummary; UniProt accession from the gene record's cross-reference list).

**Pathogenic variants.**
- **Variant class:** Overwhelmingly truncating — nonsense and frameshift — producing premature termination codons (PTCs). Garrity's 14 patients carried 11 nonsense + 3 frameshift variants, "all of which were de novo and predicted to result in nonsense-mediated decay." As of the 2023 literature, no missense variant had been clinically established as pathogenic for the classic phenotype, though Amenta/Zollino et al. 2023 (PMID 36797464) reported a missense variant proposed to cause a distinct severe-epilepsy phenotype.
- **Representative HGVS nomenclature** (verified): Hempel 2015 — c.1866_1867delCA p.(Asp622Glufs*8); c.1768C>T p.(Gln590*); c.1192C>T p.(Arg398*) *(recurrent, 2 individuals)*; c.635delC p.(Pro212Leufs*7). Garrity 2021 — recurrent c.1489C>T p.(Arg497*) (4–5 individuals), c.542_543delCT p.(Ser181Cysfs*5), c.2127T>G p.(Tyr709*), c.1002G>A p.(Trp334*), c.1969C>T p.(Gln657*), among others. Okamoto 2017 — de novo frameshift p.(Glu690Serfs*5) (PMID 28944241).
- **Variant classification:** Reported variants are classified pathogenic/likely pathogenic by ACMG criteria (de novo occurrence, predicted LoF, absence from population databases).
- **Allele frequency:** Essentially absent from population databases; Hempel noted no CHAMP1 LoF variant in >110,000 ExAC alleles. CHAMP1 is a constrained gene (high LoF intolerance).
- **Origin:** Germline *de novo* in nearly all cases. One somatic/germline cancer-associated observation exists (Garrity reported leukemia in one individual with a germline p.(Arg497*) — "the first report of cancer found in a patient who has a germline CHAMP1 variant").
- **Functional consequence:** Debated between haploinsufficiency (loss of function) and dominant-negative/gain-of-function — see §6.

**Modifier genes / epigenetics.** No disease modifier genes established. No CHAMP1 DNA-methylation episignature was retrieved (a 2026 study on POGZ/White-Sutton syndrome episignatures appeared in searches but concerns POGZ, not CHAMP1). *Episignature for CHAMP1: not established.*

**Chromosomal abnormalities.** Whole-gene deletions of CHAMP1 occur as part of **13q34 deletion syndrome** and produce a milder phenotype than intragenic truncating variants — a central mechanistic observation (Levy 2023, PMID 37454340; Amenta/Zollino 2023, PMID 36797464). Suggested CMA/DECIPHER context: 13q34 microdeletion.

---

## 5. Environmental Information

No environmental, lifestyle, toxic, or infectious contributing factors have been identified for this Mendelian, predominantly *de novo* disorder. This section is **not applicable** on current evidence; no CTD/EPA/NHANES associations were retrievable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo heterozygous truncating variant** in CHAMP1 (13q34) introduces a premature termination codon → **leads to** either nonsense-mediated mRNA decay (NMD) reducing functional protein toward ~50% of normal, or production of a stable C-terminally truncated protein lacking the zinc-finger domains (Hempel: variants "predicted to lead to the loss of the functionally important zinc-finger domains in the C terminus"; Garrity: variants "predicted to result in nonsense-mediated decay").
2. Reduced/altered CHAMP1 → **results in** impaired CHAMP1 function in **kinetochore–microtubule attachment and chromosome alignment** during mitosis (CHAMP1 "encodes a protein regulating kinetochore-microtubule attachment and chromosome segregation," Okamoto 2017).
3. Defective kinetochore–microtubule attachment → **leads to** chromosome missegregation, and (demonstrated in patient lymphoblastoid cells and CHAMP1-depleted cells) **increased centrosome number and multipolar spindle formation**, "presumably because of cytokinesis failure" (Okamoto 2017). *[Branch A — mitotic/cell-division arm.]*
4. **Branch B — DNA-repair arm (inferred contributor):** Reduced CHAMP1 → impairs CHAMP1's role in **homologous-recombination (HR) repair**. CHAMP1 binds REV7/FANCV via the REV7 seatbelt and interacts with POGZ in a heterochromatin complex to promote HR (Li 2022, PMID 36044844). PTC mutations cause an HR defect; Yoshizaki 2024 (PMID 39738383) concluded the PTC mutations "cause a homologous recombination defect through haploinsufficiency."
5. Impaired cell division and/or HR repair in neural progenitors → **results in** altered neuronal development: in Champ1-knockout mice, mitotic cells are increased in the cerebral cortex and neuronal differentiation of neural stem cells is delayed (Nagai 2022, PMID 36106092).
6. Altered neurodevelopment → **leads to** the clinical phenotype of developmental delay, intellectual disability, language impairment, and behavioral features; Nagai's transcriptomics showed downregulation of neurotransmitter-transport and neurodevelopmental-disorder genes in embryonic knockout brains.

### Branch point — competing functional mechanisms (upstream determinant of severity)

The literature actively debates *how* coding mutations act, and this governs genotype–phenotype correlation:
- **Haploinsufficiency** (true loss of function): supported by milder phenotypes in whole-gene deletions, by Yoshizaki 2024 (PTC mutants did not act dominant-negatively — they failed to restore HR only when WT was absent, interpreted as "loss-of-function mutations"), and by heterozygous CHAMP1 depletion causing HR defects in DLD-1 cells.
- **Dominant-negative / gain-of-function**: favored by the observation that intragenic truncating variants are *more severe* than whole-gene deletions, implying the truncated protein "may interfere with wild-type CHAMP1 function via dominant-negative effects or acquire toxic gain-of-function properties" (Xu 2025 review, PMID 41111978). Levy 2023 titled their study "coding mutations may not act through haploinsufficiency," finding mutation carriers had "significantly lower adaptive functioning across all domains" than deletion carriers. Amenta/Zollino 2023 proposed distinct nosological categories: truncating variants → dominant-negative; deletions → haploinsufficiency with "borderline ID with negligible consequences on the quality of life"; rare missense → gain-of-function with severe epilepsy.

This remains unresolved; the mitotic arm and the DNA-repair arm have not been fully reconciled ("it remains unknown how the mitotic chromosome alignment function and the DNA repair pathway-switching function of CHAMP1 are coordinated").

### Molecular/cellular detail & ontology suggestions
- **Protein:** zinc-finger phosphoprotein; CHAMP1/CAMP contains repeat motifs (WK, SPE, FPE); the FPE region governs spindle/kinetochore localization; kinetochore localization is CDK1-phosphorylation–dependent; CENP-E and CENP-F act downstream (Itoh et al. 2011, *EMBO J* 30(1):130–144, PMID 21063390).
- **GO biological process:** `GO:0007059` (chromosome segregation), `GO:0000070` (mitotic sister chromatid segregation), `GO:0031134` (sister chromatid biorientation), `GO:0051315` (attachment of mitotic spindle microtubules to kinetochore), `GO:0034501` (protein localization to kinetochore), `GO:0035372` (protein localization to microtubule).
- **GO cellular component:** `GO:0000776` (kinetochore), `GO:0005819` (spindle), `GO:0000793` (condensed chromosome), `GO:0005654` (nucleoplasm), `GO:0005634` (nucleus).
- **GO molecular function:** `GO:0005515` (protein binding — the IPI-evidenced annotation).
- **Cell types:** `CL:0000540` (neuron); neural stem/progenitor cells (affected in mouse cortex).

**Metabolic/immune/metabolomic/proteomic/lipidomic/single-cell profiling:** No disease-specific metabolomics, lipidomics, proteomics, immune, or spatial/single-cell datasets for CHAMP1 patients were retrieved. The only functional-genomics/omics data are the mouse embryonic-brain transcriptomics (Nagai 2022) above. **Not available** for the other omics layers.

---

## 7. Anatomical Structures Affected

- **Organ/system (primary):** Central nervous system — brain (`UBERON:0000955`), with cerebral cortex (`UBERON:0000956`) implicated by the mouse model (increased cortical mitotic cells, delayed neuronal differentiation; Nagai 2022). Body system: nervous system.
- **Secondary organ involvement / systems:** gastrointestinal (constipation, GERD, feeding difficulties), ophthalmologic (hyperopia, strabismus, nystagmus), musculoskeletal (hypotonia, scoliosis/skeletal abnormalities), genitourinary (urinary/fecal incontinence), and ENT (recurrent otitis media). Brain MRI is frequently normal but has shown mild generalized atrophy, cerebellar cortical dysplasia, delayed myelination, dysplastic corpus callosum, or cerebellar asymmetry in individual cases (Hempel; Garrity).
- **Tissue/cell level:** neural tissue; neurons (`CL:0000540`) and neural stem/progenitor cells.
- **Subcellular compartments (GO cellular component):** kinetochore (`GO:0000776`), mitotic spindle (`GO:0005819`), condensed chromosome (`GO:0000793`), nucleus/nucleoplasm (`GO:0005634`/`GO:0005654`).
- **Localization/lateralization:** CNS involvement is bilateral/generalized; dysmorphic features are midline/symmetric. No consistent lateralization reported.

---

## 8. Temporal Development

- **Onset:** Congenital/neonatal. Hypotonia, feeding difficulties, and developmental delay are apparent within the first months of life (Hempel: hypotonia/delay at ~3 months in index cases). Onset pattern is insidious/developmental rather than acute.
- **Progression:** Static/non-progressive neurodevelopmental course — developmental rather than neurodegenerative; **no developmental regression** reported (Garrity). Delays persist lifelong; language impairment is the most persistent and severe deficit.
- **Stages:** No formal staging exists (not a staged/oncologic disease). Disease duration is chronic and lifelong.
- **Remission:** None; this is a fixed developmental disorder. Seizures, when present, are managed pharmacologically (valproate and levetiracetam reported most effective in Garrity).
- **Critical periods:** Early childhood is the window for developmental/rehabilitative intervention (speech, OT, PT), inferred from the developmental nature of the condition. *No controlled intervention-window data retrieved.*

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, nearly always *de novo* heterozygous (Hempel 2015; Garrity 2021). Recurrence risk for unaffected parents is low but non-zero due to possible gonadal mosaicism (general principle; no CHAMP1-specific germline-mosaicism case was retrieved).
- **Penetrance/expressivity:** Penetrance appears complete for a neurodevelopmental phenotype in reported pathogenic-variant carriers; expressivity is variable (ID severity moderate→severe; variable seizures, autism, GI involvement). Genotype influences severity (truncating > deletion; missense → distinct severe-epilepsy phenotype per Amenta/Zollino 2023).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effects / consanguinity / carrier frequency:** Not applicable — the disorder arises *de novo*; no founder haplotype, and consanguinity is not a factor. Carrier screening is not relevant.
- **Epidemiology:** **No formal prevalence or incidence estimate is available.** The disorder is considered rare and likely underdiagnosed because CHAMP1 is absent from some clinical NDD/ASD gene panels. Total published cases number roughly 40–60. *Prevalence/incidence: not retrieved — treat as not established.*
- **Demographics:** Reported worldwide across diverse populations (European, Japanese, Lebanese, North American cohorts); no ethnic predilection. Sex ratio: both sexes affected — Garrity's cohort was 8 female / 6 male; no strong sex bias established. Age distribution of reported individuals spans ~2 to ~26 years (Garrity) with at least one 21-year-old adult (Abi Raad 2023).

---

## 10. Diagnostics

- **Genetic testing is the definitive diagnostic modality.** The disorder is diagnosed by detecting a heterozygous pathogenic CHAMP1 variant:
  - **Trio whole-exome sequencing (WES)** is the principal route by which the disorder was discovered and continues to be diagnosed (Hempel 2015; Tanaka 2016; Garrity 2021). Trio testing establishes *de novo* status.
  - **Whole-genome sequencing (WGS)** and **multigene NDD/ID/epilepsy panels** that include CHAMP1 are appropriate; underdiagnosis is attributed partly to CHAMP1's absence from some panels.
  - **Chromosomal microarray (CMA)** detects 13q34 deletions encompassing CHAMP1 (the milder deletion phenotype).
  - Single-gene testing/Sanger confirmation is used to verify variants and parental segregation.
  - Karyotype/FISH/mtDNA/repeat-expansion testing are **not applicable** to the typical intragenic-variant presentation.
- **Laboratory/biomarkers:** No specific biochemical biomarker exists. Research-grade cellular assays (multipolar spindles/supernumerary centrosomes in patient lymphoblastoid cells, Okamoto 2017; HR-repair defect in patient fibroblasts, Yoshizaki 2024) are not clinical diagnostics.
- **Imaging:** Brain MRI is supportive but often normal or shows nonspecific findings (see §7). EEG is indicated when seizures are suspected (nocturnal frontotemporal epilepsy reported).
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential includes other monogenic ID/autism syndromes with hypotonia and speech impairment — notably POGZ-related White-Sutton syndrome (mechanistically linked via the CHAMP1–POGZ heterochromatin interaction), and other 13q34 disorders. Diagnosis rests on molecular confirmation.
- **Screening:** No newborn or carrier screening (de novo disorder). Cascade testing of parents is for recurrence-risk counseling, not screening.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Life expectancy is not reported to be shortened in the typical presentation; individuals survive into adulthood (e.g., a 21-year-old with 20-year follow-up, Abi Raad 2023; cohort ages to 26 years). The homozygous-lethal mouse (perinatal death) does not reflect the heterozygous human condition. No disease-specific mortality figure was retrieved.
- **Morbidity/function:** Substantial lifelong disability — moderate-to-severe intellectual disability, severe expressive-language impairment, and globally low adaptive functioning (mean Vineland composite ~53; Garrity). Most individuals are non-verbal or minimally verbal and require lifelong support.
- **Complications:** Epilepsy (~35–50%), recurrent otitis media (78.6%), chronic constipation/GERD, incontinence (urinary 35.7%, fecal 28.6%), scoliosis, and visual problems. One germline-variant individual developed leukemia (single report; causality to the DNA-repair role is speculative).
- **Prognostic factors:** Genotype class is the main prognostic determinant — whole-gene deletions give a milder/borderline phenotype, truncating intragenic variants a more severe one, and rare missense variants a distinct severe early-onset epileptic phenotype (Amenta/Zollino 2023; Levy 2023; Xu 2025 review). No molecular prognostic biomarker beyond genotype.
- **Recovery:** Static developmental disorder — developmental gains occur slowly with intervention but the underlying deficit is permanent; no regression.

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy.** Management is entirely supportive, symptomatic, and multidisciplinary. No pharmacogenomic, gene-therapy, cell-therapy, RNA-based, targeted, or immunotherapy approaches exist for this disorder, and no clinical trials were identified (ClinicalTrials.gov — none retrieved).

- **Anti-seizure medication:** For the ~35–50% with epilepsy; valproate and levetiracetam reported as most effective (Garrity); carbamazepine used for nocturnal frontotemporal epilepsy (Hempel). (NCIT clinical-intervention concept: anticonvulsant/antiepileptic therapy.)
- **Gastrointestinal management:** laxatives/bowel regimens for constipation, anti-reflux measures for GERD, feeding support for neonatal feeding difficulties.
- **Rehabilitative/developmental therapies:** speech-language therapy (central, given severe language impairment), occupational therapy, physical therapy for hypotonia and motor delay, and special education.
- **Behavioral/psychiatric:** management of ADHD, autism-related, repetitive and sensory behaviors; Levy noted ADHD treatment rates were low despite ~60% meeting criteria, suggesting under-treatment.
- **Ophthalmologic and ENT care:** correction of refractive error (hyperopia), strabismus management, and treatment/surveillance of recurrent otitis media.
- **Surveillance:** seizure monitoring; the single leukemia report prompted a suggestion to consider malignancy awareness, though routine cancer surveillance is not established.

Treatment response rates, adverse-event data, formal algorithms, and combination/personalized-medicine strategies: **none retrieved / not established** for this disorder.

---

## 13. Prevention

- **Primary prevention:** Not possible for a *de novo* genetic disorder. No vaccine or modifiable risk factor applies.
- **Secondary prevention:** Early molecular diagnosis (trio WES/WGS) enabling early developmental intervention; early identification and treatment of seizures, feeding/GI issues, and visual/hearing deficits.
- **Tertiary prevention:** Management of complications (seizure control, constipation/GERD management, scoliosis monitoring, otitis media treatment, incontinence management) to limit secondary morbidity.
- **Genetic counseling:** Recommended for families. Recurrence risk is low given *de novo* origin but counseling should address possible gonadal mosaicism; prenatal/preimplantation testing is feasible in a future pregnancy if the familial variant is known.
- **Screening/public health/immunization/prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Mouse ortholog *Champ1* (MGI:1196398; `NCBITaxon:10090`, *Mus musculus*). CHAMP1 is evolutionarily conserved as a kinetochore/mitotic regulator (CAMP/ZNF828 lineage).
- **Natural disease in other species:** No naturally occurring CHAMP1 disease in companion animals or wildlife (e.g., OMIA) was retrieved. **Not reported.**
- **Comparative biology:** Functional conservation is demonstrated through engineered mouse models rather than spontaneous animal disease (see §15). The protein's mitotic and DNA-repair roles are conserved in cultured human and rodent cells.
- **Zoonotic/cross-species transmission:** Not applicable (non-infectious genetic disorder).

---

## 15. Model Organisms

- **Mouse (primary model):** Nagai et al. 2022 (*Brain Commun* 4(5):fcac220; PMID 36106092) generated a **Champ1 knockout mouse**.
  - **Homozygous Champ1⁻/⁻:** slightly smaller than wild type and die soon after birth on a pure C57BL/6J background (perinatal lethality) — a key divergence from the viable heterozygous human condition.
  - **Heterozygous Champ1⁺/⁻ (adults):** mild phenotype — "mild memory defects," altered social interaction, and depression-like behaviors.
  - **Developmental/cellular findings:** no gross brain malformation, but increased mitotic cells in the cerebral cortex and delayed neuronal differentiation of neural stem cells; embryonic knockout brains showed downregulation of neurotransmitter-transport and neurodevelopmental-disorder genes.
  - **Recapitulation:** Partial — the authors conclude "CHAMP1-deficient mice resemble some aspects of individuals with CHAMP1 mutations." **Limitations:** homozygous perinatal lethality precludes adult homozygous study; the heterozygous behavioral phenotype is mild relative to the severe human ID; the model is a knockout (haploinsufficiency) and therefore may not capture any dominant-negative effect of human truncating alleles.
- **In vitro / cellular models:** 
  - Patient-derived EBV-transformed lymphoblastoid cells and fibroblasts (Okamoto 2017; Yoshizaki 2024).
  - CHAMP1-depleted (siRNA/knockdown) cultured human cells — reproduced supernumerary centrosomes and multipolar spindles (Okamoto 2017) and kinetochore/alignment defects (Itoh 2011).
  - U2OS and DLD-1 engineered cell systems for HR-repair and haploinsufficiency assays (Yoshizaki 2024).
- **Genetic model types available:** constitutive knockout mouse; cellular knockdown/depletion; mutant overexpression systems. No conditional, humanized, zebrafish, Drosophila, or iPSC/organoid CHAMP1 model was retrieved.
- **Research applications:** neuronal differentiation and cortical neurogenesis; mitotic chromosome segregation/kinetochore biology; homologous-recombination DNA repair and PARP-inhibitor response; behavioral neuroscience of the heterozygous state.
- **Resources:** MGI:1196398 (mouse *Champ1*). IMPC/KOMP-specific allele data not retrieved this session.

---

## Key References (retrieved this session)

1. Hempel M, et al. De Novo Mutations in CHAMP1 Cause Intellectual Disability with Severe Speech Impairment. *Am J Hum Genet.* 2015;97(3):493–500. **PMID 26340335** / PMC4564986. doi:10.1016/j.ajhg.2015.08.003.
2. Tanaka AJ, et al. De novo pathogenic variants in CHAMP1 are associated with global developmental delay, intellectual disability, and dysmorphic facial features. *Cold Spring Harb Mol Case Stud.* 2016;2(1):a000661. **PMID 27148580**. doi:10.1101/mcs.a000661.
3. Garrity M, et al. Neurodevelopmental phenotypes in individuals with pathogenic variants in CHAMP1. *Cold Spring Harb Mol Case Stud.* 2021. **PMID 34021018** / PMC8327885.
4. Levy T, et al. CHAMP1 disorder is associated with a complex neurobehavioral phenotype including autism, ADHD, repetitive behaviors and sensory symptoms. *Hum Mol Genet.* 2022;31(15):2582–2594. **PMID 35271727** / PMC9396938. doi:10.1093/hmg/ddac018.
5. Levy T, et al. Prospective phenotyping of CHAMP1 disorder indicates that coding mutations may not act through haploinsufficiency. *Hum Genet.* 2023;142(9):1385–1394. **PMID 37454340** / PMC10449971. doi:10.1007/s00439-023-02578-6.
6. Amenta S, Marangi G, … Nigro V, Zollino M, et al. CHAMP1-related disorders: pathomechanisms triggered by different genomic alterations define distinct nosological categories. *Eur J Hum Genet.* 2023;31(6):648–653. **PMID 36797464** / PMC10250409. doi:10.1038/s41431-023-01305-z.
7. Abi Raad S, et al. CHAMP1-Related Disorder: Sharing 20 Years of Deep Clinical Follow-Up and Review of the Literature. *Genes (Basel).* 2023;14(8):1546. **PMID 37628598**. doi:10.3390/genes14081546.
8. Xu Z, et al. Clinical characteristics, molecular mechanisms, and exploration of association with gastrointestinal symptoms in CHAMP1 gene variation-related neurodevelopmental disorders. *Front Neurol.* 2025;16:1664776. **PMID 41111978** / PMC12527885.
9. Okamoto N, et al. Disturbed chromosome segregation and multipolar spindle formation in a patient with CHAMP1 mutation. *Mol Genet Genomic Med.* 2017;5(5):585–591. **PMID 28944241** / PMC5606869. doi:10.1002/mgg3.303.
10. Itoh G, et al. CAMP (C13orf8, ZNF828) is a novel regulator of kinetochore-microtubule attachment. *EMBO J.* 2011;30(1):130–144. **PMID 21063390** / PMC3020106. doi:10.1038/emboj.2010.276.
11. Nagai M, et al. Deficiency of CHAMP1, a gene related to intellectual disability, causes impaired neuronal development and a mild behavioural phenotype. *Brain Commun.* 2022;4(5):fcac220. **PMID 36106092** / PMC9465530. doi:10.1093/braincomms/fcac220.
12. Yoshizaki Y, et al. CHAMP1 premature termination codon mutations … cause a homologous recombination defect through haploinsufficiency. *Sci Rep.* 2024;14(1):31904. **PMID 39738383** / PMC11686235.
13. Li F, et al. CHAMP1 binds to REV7/FANCV and promotes homologous recombination repair. *Cell Rep.* 2022;40(9):111297. **PMID 36044844** / PMC9472291.
- Ontology identifiers verified via EBI OLS4 (MONDO, ORDO, GO, HP, UBERON, CL, NCBITaxon) and NCBI Gene (Gene ID 283489; `ENSG00000198824`; `NM_032436.4`).

**Principal evidence gaps (not retrievable this session):** formal prevalence/incidence; ICD-10/11 and MeSH codes; CHAMP1 DNA-methylation episignature; disease-specific metabolomics/proteomics/lipidomics/single-cell data; QoL instrument scores; any clinical trial or disease-modifying therapy; naturally occurring animal disease. These are flagged as not established rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 32 |
| On topic | 24 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s00439-023-02578-6` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616579` (1 mention)
- `ORPHA:692193` (1 mention)
- `ORDO:692193` (1 mention)
- `NC_000013.11:114` (1 mention)
- `MGI:1196398` (2 mentions), reported as "mouse *Champ1"

33 of 39 terms resolved to a current term; the rest could not be looked up either way.