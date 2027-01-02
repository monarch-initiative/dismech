---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2027-01-01T22:37:24.319468'
end_time: '2027-01-01T22:47:32.158105'
duration_seconds: 607.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune
    Dysregulation
  mondo_id: MONDO:0013944
  category: Mendelian
  causal_genes: PLCG2
  omim_id: OMIM:614878
  synonyms: APLAID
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
  web_search_requests: 13
  num_turns: 44
  total_cost_usd: 2.19509616
  session_id: 7f85c0cb-3f01-4c47-94cb-4a30d8db64ec
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  tool_calls: 250
  retrieval_calls: 245
  assistant_text_blocks: 2
citation_count: 46
reference_validation:
  total_references: 41
  verified: 40
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.024
  quotes_checked: 11
  quotes_valid: 8
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:23000145
  - PMC:PMC3484656
  - DOI:10.3389/fimmu.2021.667430
  relevance_assessed: 40
  on_topic: 33
  unresolved_references:
  - DOI:10.3389/fimmu.2023.1014150
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 120
  verified: 100
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 54
  labels_matching: 54
  not_configured: 2
  not_configured_terms:
  - ORPHA:324530
  - MGI:3577720
  service_unreachable: 17
  obsolescence_unchecked: 11
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune Dysregulation
- **MONDO ID:** MONDO:0013944 (if available)
- **Causal gene(s):** PLCG2
- **OMIM:** OMIM:614878
- **Synonyms:** APLAID
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune Dysregulation** covering all of the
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

## Martín-Nalda 2020 (PMC7505877; J Clin Immunol 2020;40:987-1000)

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7505877/fullTextXML. The first attempt timed out and a retry succeeded. Verbatim text covers the abstract, methods, patient descriptions, Tables 1-3, and the start of the PLC and inflammasome results (about the first 80k of 168k characters). The Discussion, rest of the Figure 4 legend, and supplements were only seen as a model summary, so those parts are not verified. This paper is about **PLCG2** (APLAID), not NLRP3. The NLRP3 mention is a CAPS control group (NLRP3 p.Arg260Trp, n=2).

**Patients and variants**
- Family 1, Patient 1: female, now 16 years old at publication. Onset at birth. Heterozygous de novo PLCG2 c.2533_2544del, p.(Leu845_Leu848del).
- Family 2, Patient 2: male, 9 years old at publication. Onset in the first week of life (table: 5th day). Heterozygous de novo PLCG2 c.2122G>C, p.(Ala708Pro).
- Both variants are absent from 1000 Genomes, ExAC and gnomAD. Classified pathogenic under ACMG criteria.

**Clinical features**
- Patient 1: skin lesions from day 1, vesiculopustular, ulcerative, and granulomatous, later with hyperpigmentation and cutis laxa. Eye disease (corneal erosions, limbitis, nodules, conjunctivitis, episcleritis). Bronchiectasis with recurrent hemoptysis requiring embolization at about age 4; right middle lobe surgically excised at 13. Recurrent sinopulmonary, skin and herpetic stomatitis infections.
- Patient 2: erythematous macules, papules and plaques from the first week, some urticaria-like, vesicular, pustular or ulcerated. Cutis laxa and residual hyperpigmentation. Bilateral red eye, corneal limbitis, episcleritis. Viral bronchitis from 2 months; more than 10 ear infections and 4 pneumonias from age 4, mild bronchiectasis.
- Skin histology: not in the text I read.

**Labs (Table 2, verbatim values)**
- Patient 1 CD19+ B cells: 35, 17, 6 and 13 cells/µL at ages 3y8m, 4y3m, 5y11m and 11y6m (reference 390-1400, or 270-860 at 11y6m). Total lymphocytes and CD3+, CD4+, CD8+ and NK counts normal.
- Patient 1 immunoglobulins: IgG 125 mg/dL at 9 months (reference 217-904). IgA 11 mg/dL at 9 months. IgM 4 mg/dL at 9 months. IgA and IgM below 10 mg/dL at 5y11m and 11y6m. IgG 638 mg/dL at 11y6m, on IVIG. IgE below detection at several points.
- Patient 2 CD19+ B cells: 330, 246, 62, 44 and 31 cells/µL at ages 5m, 1y1m, 3y7m, 4y7m and 5y6m. Low against reference at every point after the first.
- Patient 2 immunoglobulins: IgG 173 mg/dL at 5 months (reference 172-814), then 537, 732, 696 and 819 mg/dL, all within reference. IgM 8.2 mg/dL at 5 months, 82.9 at 1y1m, then 26, 21 and 31.5 mg/dL (low). IgA normal from 1y1m.
- Pneumovax, diphtheria and tetanus titres: negative at 5y6m in patient 2. Not done or not valuable in patient 1.
- Autoantibodies: negative in both patients.
- Bone marrow (patient 1, once): B-lineage 6.2% of leukocytes, 28.4% of lymphocytes, all stages present, immature B-cell stage reduced versus controls.
- Laboratory note: patient 2's inflammatory markers (CRP, platelets) were raised and haemoglobin low in both patients (text).

**Treatments and responses**
- Patient 1: antibiotics, retinoids, corticosteroids, etanercept (25 mg weekly for 5 years), anakinra (100 mg daily for 1.5 years). Partial skin control, with no improvement in eye disease or immune defects. Mean CRP was lower during etanercept and anakinra than off them (6.86 and 0.10 mg/L versus 13.32 mg/L). IVIG 400 mg/kg every 3 weeks, started after the first year and continuing.
- Patient 2: oral or topical corticosteroids (1 mg/kg daily) and partial response to dapsone. Lesions healed leaving cutis laxa patches. IVIG 500 mg/kg every 3 weeks from January 2016, with fewer respiratory infections and better health.
- Tocilizumab, MMF, ruxolitinib, and HSCT: not found in the text I read. The model summary of the unread part says HSCT is "raised as a possible option" but that it was not done. I could not verify this.

**Functional studies**
- PLC activity (COS-7 cells, IP1 HTRF assay, expression-matched): both variants increased PLCγ2 activity over wild type, basal and EGF-stimulated. p.Ala708Pro showed the larger increase.
- Ca2+ flux: patient 2 showed higher Ca2+ release after IgM crosslinking than controls. Patient 1 was inconclusive because of almost no circulating B cells.
- NLRP3/inflammasome: LPS-primed PBMCs from APLAID patients released more TNF-α, IL-1α, IL-1β, IL-1Ra and IL-18, similar to CAPS. ASC speck formation and caspase-1 activation were increased in LPS-treated monocytes. Canonical activation with ATP or nigericin gave ASC specking and IL-1β release similar to healthy controls. BAPTA-AM and U73122 reduced LPS-induced IL-1β release and caspase-1 activation in APLAID PBMCs.

**Outcomes and complications**
- Patient 1: lobe resection at 13; recurrent hemoptysis. Eye disease persistent. No death reported in the text I read.
- Patient 2: ear and chest infections reduced on IVIG. No death reported.

**Previously reported patients (Table 1, verbatim)**
- Zhou et al.: 2 patients (II-1 and III-2), PLCG2 p.Ser707Tyr, onset in infancy, interstitial pneumonitis, B cells normal or low.
- Neves et al.: 1 patient, p.Leu848Pro, onset in the first week of life.
- Morán-Villaseñor et al.: 1 patient, p.Leu848Pro, onset on day 3.
- Total: 4 previously reported patients in 3 families. Table 1 counts are the source.

**Verbatim abstract quotes (all under 125 characters)**
1. "Whole-exome sequencing detected a novel, de novo heterozygous PLCG2 variant in each patient"
2. "a severe decrease of immunoglobulins and B cells, especially class-switched memory B cells"
3. "both PLCG2 variants activate the NLRP3-inflammasome through the alternative pathway instead of the canonical pathway"
4. "toward more severe phenotypes than previously reported including dominantly inherited agammaglobulinemia"

## Neves 2018 (Front Immunol 2018;9:2863)

URL read: https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full (HTTP 200). The page was truncated at about 40k of 72k characters. The remaining part (Table 2, rest of the case and discussion) was only seen as a model summary, which I did not fully trust. Parts of that summary contradicted the verbatim text I read: the summary says "no other treatments are described" and that immunoglobulin data are only in images. The verbatim text has those treatments and a data table. I have used the verbatim text.

**Patient and variant**
- Girl, 11 years old at publication, second daughter of non-consanguineous parents of Portuguese origin.
- Heterozygous, de novo PLCG2 missense p.Leu848Pro (L848P), in the split PH domain. c. notation not in the text I read.
- Absent from gnomAD. The authors state SIFT and MutationTaster scores of 0.99.

**Clinical course (verbatim)**
- Severe vesiculopustular rash in the first week of life. Biopsy: dermal CD68+, CD163+, S100-, CD1a- histiocytes, presumed juvenile xanthogranuloma. This is the only skin histology in the text I read.
- Bloody diarrhoea at 2 months, early-onset IBD diagnosed by endoscopy and histology. Improved on prednisolone and azathioprine.
- Recurrent blistering rash and chest infections. Recurrent eye inflammation with ocular hypertension from age 3.
- Suspected systemic xanthogranuloma: treated with vinblastine, 6-mercaptopurine, methotrexate and steroids, without resolution.
- Infections: acute otitis media, recurrent sinusitis, recurrent pneumonia, and one pulmonary Aspergillus infection that responded to itraconazole.
- Cutis laxa from age 6. Progressive sensorineural deafness from age 7, requiring a hearing aid. Deafness causality is uncertain because of earlier ototoxic drugs (per the summary).

**Labs (Table 1, verbatim)**
- At about 6 years: absolute lymphocytes 3,600/µL; CD3+ 1,685; CD4+ 985; CD8+ 640; CD16/56+ 100.
- CD19+ B cells 55/µL at 6 years and 143/µL at 10 years (reference 270-860).
- Switched memory B cells (CD19+CD27+IgD-) 0.5% and then 0%. Naive IgD+IgM+ fraction 90% and 95%. Transitional cells 50% and 64%.
- IgM and IgA 0 at both time points. IgG printed as 3,563 at 6 years and 10.5 on IRT at 10 years. The table labels IgG in g/L, which makes 3,563 implausible, so treat the unit or value as a probable typo.
- Anti-diphtheria and anti-tetanus titres 0 at 6 years. 2.4 and 1.5 on IRT at 10 years.
- T-cell proliferation to PHA (stimulation index 133) and PMA+ionomycin (75) preserved at 6 years. Not done at 10 years.
- Autoantibodies: none found.
- Whole-blood assays: reduced IFN-γ and IL-17 after polyclonal T-cell stimulation. Reduced IL-10 and IL-1β after LPS. Significant innate induction of IL-6 and TNF-α with TLR agonists.

**Treatments and responses (verbatim)**
- Prophylactic co-trimoxazole, immunoglobulin replacement, low-dose steroids (5 mg every other day), and hydroxychloroquine, with substantial improvement.
- From age 10: repeated relapses of eye inflammation, skin rash and interstitial pneumonitis, partly responsive to high-dose steroids.
- Anakinra and canakinumab: no effect.
- Ruxolitinib was decided on "very recently" as a bridge to HSCT. The outcome of this is not in the text I read.
- IVIG is mentioned only as immunoglobulin replacement. No HSCT, tocilizumab, MMF or anti-TNF in the text I read.

**Functional studies (verbatim)**
- COS-7 inositol phosphate assay: L848P increased basal and EGF-stimulated PLCγ2 activity in vitro.
- Whole-blood IL-1β after LPS reduced. The authors argue this argues against NLRP3 hyperactivation as the main mechanism.
- NLRP3, ASC and IL-18 results: not in the text I read.

**Previously reported patients**
- The introduction (verbatim) states 27 PLAID patients with in-frame PLCG2 deletions, and 2 APLAID patients with S707Y from one family.
- The Table 2 comparison was not read verbatim.

**Outcome and death**
- The text I read ends with the ruxolitinib plan. No death is reported in the verbatim text. The unread remainder may contain the outcome.

**Verbatim quotes (all under 125 characters)**
1. "we found a unique de novo heterozygous missense L848P mutation in the PLCG2 gene"
2. "Reduced IL-1β levels and the lack of clinical response to treatment with IL-1 blockers argue against"
3. "Her disease has been refractory to most treatments, including IL1 blockers"
4. "suggest cutis laxa as a possible clinical manifestations of the APLAID syndrome"
5. "Anakinra (IL1-receptor antagonist) and canakinumab (IL1β monoclonal antibody) were tried without any effect."
6. "treat the patient with ruxolitinib as a bridge to hematopoietic stem cell transplantation"

## Notes for the caller
- Both papers are non-preapproved sources, so quotes above are capped at 125 characters and everything else is paraphrased.
- Neither paper is about NLRP3 variants. NLRP3 is studied only as a comparator (Martín-Nalda, CAPS controls) or as a mechanism (both papers).
- Unverified items: Martín-Nalda Discussion and supplements; Neves Table 2 and the unread remainder of the case report and discussion.

# Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune Dysregulation (APLAID): Disease Characteristics Report

**Scope.** This report covers APLAID, MONDO:0013944 (autoinflammation-PLCG2-associated antibody deficiency-immune dysregulation), OMIM 614878. The causal gene is **PLCG2** (HGNC:9066 (PLCG2)), which encodes phospholipase Cγ2. The allelic cold-urticaria disorder PLAID/FCAS3 is used only for comparison. Papers that use "PLAID" as an umbrella term are flagged.

**Evidence limits**
- The evidence is mostly single case reports. A 2025 review found only 30 APLAID cases ([PMID:41114771](https://pubmed.ncbi.nlm.nih.gov/41114771/), 2025).
- OMIM and Orphanet pages could not be opened. Their content is cited through mirrors.
- Several full texts were only partly readable, and these are marked where it matters.
- Quotes are short because only short verbatim excerpts could be retrieved. Everything else is paraphrased.

## Summary

- **Cause:** heterozygous, usually de novo, gain-of-function *PLCG2* variants that release PLCγ2 from autoinhibition.
- **Presentation:** neonatal or infantile vesiculopustular or blistering rash. Recurrent sinopulmonary infection, eye inflammation, enterocolitis and low class-switched memory B cells are also characteristic.
- **Mechanism:** the NLRP3/IL-1β axis contributes, but in the mouse model G-CSF is the dominant driver.
- **Treatment:** no standard therapy exists. Steroids help partially, and responses to IL-1 and TNF blockade are inconsistent. Immunoglobulin replacement is used for antibody deficiency.
- **Newer findings (2024–2026):** cerebral vasculopathy with seizures, first transplants, single-patient sirolimus and TNF-inhibitor responses, and a proposal to merge APLAID into a wider PLAID spectrum.

---

## 1. Disease Information

**Overview.** APLAID is a rare autosomal dominant disorder combining systemic autoinflammation with mild humoral immunodeficiency. MedGen's OMIM-derived summary describes recurrent blistering skin lesions with dense inflammatory infiltrates. It also notes variable joint, eye and gut involvement, and sinopulmonary infections without circulating autoantibodies ([MedGen 766875](https://www.ncbi.nlm.nih.gov/medgen/766875)). It was defined in 2012 in an affected father and daughter ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/), Oct 2012).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013944 (autoinflammation-PLCG2-associated antibody deficiency-immune dysregulation) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013944) |
| OMIM | 614878 (gene 600220) | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/PLCG2) |
| Orphanet | ORPHA:324530 | OLS, MedGen |
| UMLS / MedGen / GARD / DOID | C3553961 / 766875 / 0017486 / 0070615 | OLS |
| SNOMED CT | 778004006 | MedGen |
| ICD-11 | 4A60.Y | [KEGG H01743](https://www.kegg.jp/entry/H01743) |
| ICD-10, MeSH | No specific code found | – |

**Synonyms:** APLAID; autoinflammation, antibody deficiency, and immune dysregulation, PLCG2-associated.

**Naming.** Baysac et al. proposed "PLAID" as the umbrella name for all PLCG2-associated immune dysregulation, because autoinflammatory and infectious features cross functional classes ([PMID:37769878](https://www.jacionline.org/article/S0091-6749(23)01200-9/fulltext), Jan 2024; naming detail from search extracts). Kutukculer et al. had earlier argued that PLAID, APLAID and FCAS3 are aspects of one condition ([PMID:33936634](https://pubmed.ncbi.nlm.nih.gov/33936634/), 2021).

**Data type.** Identifiers come from aggregated resources. Clinical content comes from individual case reports and small series, not from EHR cohorts.

---

## 2. Etiology

**Causal factor.** The cause is monogenic: germline gain-of-function *PLCG2* variants. In the founding family, c.2120C>A (p.Ser707Tyr) arose de novo in the father and segregated to his affected daughter. It was absent from 744 controls ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)).

**Genetic risk factors.** The main risk is an affected parent (see Section 9). No validated modifier loci were found. Allelic expression bias is a plausible modifier. In a family with a different *PLCG2* lesion (exon 19 deletion, a PLAID-type allele), antibody deficiency tracked with selective mutant-allele expression in B cells ([PMID:39743591](https://pubmed.ncbi.nlm.nih.gov/39743591/), Jan 2025). This has not been shown in APLAID.

**Environmental risk and gene–environment interaction**
- In the founding family, skin lesions worsened with heat and sun ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)).
- S707Y is not activated by cold, unlike PLAID deletion mutants ([PMID:30344948](https://pubmed.ncbi.nlm.nih.gov/30344948/), 2018, in vitro).

**Protective factors.** None were found, genetic or environmental. *PLCG2* P522R is protective in neurodegeneration ([PMID:38061598](https://pubmed.ncbi.nlm.nih.gov/38061598/)), but this is not evidence of protection against APLAID.

---

## 3. Phenotypes

### Frequencies

The best denominator is the 11-patient review by Wu et al. ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full), May 2021).

**Data caution.** The percentages in that paper's text do not fully match its own table. The counts below are **my tallies from the table**. The authors' stated figures are given where they differ.

| Phenotype | HPO term | Tally | Notes |
|---|---|---|---|
| Vesiculopustular rash | HP:0200039 (Pustule); HP:0200037 (Skin vesicle) | 10/11 | Skin involvement of any type: 11/11 (authors) |
| Recurrent sinopulmonary infection | HP:0005425 (Recurrent sinopulmonary infections) | 10/11 | Authors: lung 10/11 |
| Eye inflammation | HP:0000554 (Uveitis); HP:0100534 (Episcleritis); HP:0000509 (Conjunctivitis) | 7/11 | Authors state 5/11 |
| Enterocolitis | HP:0004387 (Enterocolitis) | 6/11 | Authors: GI tract 8/11 |
| Arthralgia/arthritis | HP:0002829 (Arthralgia) | 6/11 | Authors: joints 8/11 |
| Cutaneous granulomas | HP:6000070 (Cutaneous granuloma) | 4/11 | Welzel also scores the Neves patient positive |
| Cutis laxa | HP:0000973 (Cutis laxa) | 3/11 | Often follows inflamed skin |
| Interstitial pneumonitis | HP:0006515 (Interstitial pneumonitis) | 3/11 | Welzel also scores one M1141K patient positive |
| Recurrent fever | HP:0001954 (Recurrent fever) | 2/11 | Less prominent than in many autoinflammatory diseases |
| Headache | HP:0002315 (Headache) | 2/11 | |
| Sensorineural deafness | HP:0000407 (Sensorineural hearing impairment) | 1/11 | Possible ototoxic drug contribution |
| Low IgM | HP:0002850 (Decreased circulating IgM concentration) | 10/11 | Authors: 10/10 literature cases |
| Low IgA | HP:0002720 (Decreased circulating IgA concentration) | 8/11 | Two cases had no data |
| Low IgG | HP:0004315 (Decreased circulating IgG concentration) | 6/11 | Two cases had no data |
| Low B-cell count | HP:0010976 (Decreased total B cell count) | 8/11 | |
| Raised ESR/CRP | HP:0011227 (Elevated circulating C-reactive protein concentration) | 4/4 with data | Seven cases had no data |
| Raised IgE | HP:0003212 (Increased circulating IgE concentration) | 1 case | Few tested |

Two of the 11 patients carry variants with weak functional support (I169V and H193Q; Section 4). Their features may dilute the "true" APLAID profile.

**Other characteristic findings**
- HP:0030388 (Decreased class-switched memory B cell proportion): the founding family had "near complete absence of class-switched memory B cells" ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)). This was also reduced in the Neves, Morán-Villaseñor and Novice patients ([PMID:35955991](https://www.mdpi.com/2077-0383/11/15/4369), Table 2, 2022).
- HP:0032140 (Decreased specific antibody response to vaccination): seen in patient 2 of Martín-Nalda et al. and in the Neves patient ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/); [PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)).
- Autoantibodies were negative in all patients with data in the Welzel table.

### Detail by system

| System | Onset | Course and severity | Additional HPO terms |
|---|---|---|---|
| Skin | Birth to infancy | The founding family had an epidermolysis bullosa-like eruption. It evolved into recurrent plaques and vesiculopustules, sometimes with cellulitis ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)). | HP:0008066 (Abnormal blistering of the skin); HP:0025474 (Erythematous plaque); HP:0100658 (Cellulitis); HP:0200042 (Skin ulcer) |
| Eye | Infancy to childhood | The daughter had corneal blisters at 8 months. These progressed to erosions, ulceration, ocular hypertension and cataract (same source). | HP:0200020 (Corneal erosion); HP:0007906 (Ocular hypertension); HP:0000518 (Cataract) |
| Gut | From 2–6 months | Bloody diarrhoea. Severe cases include a rectoperineal fistula and colitis needing colostomy ([PMID:36776842](https://www.frontiersin.org/articles/10.3389/fimmu.2023.1014150/full), 2023). | HP:0025085 (Bloody diarrhea); HP:0002583 (Colitis); HP:0002027 (Abdominal pain); HP:0005218 (Anoperineal fistula) |
| Lung | Childhood | Bronchiectasis and haemoptysis, with lobectomy at 13 in one patient ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)). | HP:0002110 (Bronchiectasis) |
| Brain and vessels | 16 months to 4 years | All three patients in one series had seizures and cerebrovascular tortuosity, and two had cerebral ischaemia ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867), Aug 2026). An earlier boy had CNS vasculitis ([PMID:31465591](https://pubmed.ncbi.nlm.nih.gov/31465591/), 2019). | HP:0001250 (Seizure); HP:0002637 (Cerebral ischemia); HP:0005116 (Arterial tortuosity); HP:0002633 (Vasculitis) |

**Emerging or single-case associations**
- HP:0025452 (Pyoderma gangrenosum) ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)).
- Arrhythmogenic dilated cardiomyopathy, HP:0001644 (Dilated cardiomyopathy) ([PMID:38243104](https://pubmed.ncbi.nlm.nih.gov/38243104/), 2024; title only, no abstract).
- HP:0002097 (Emphysema) ([PMID:41537131](https://pubmed.ncbi.nlm.nih.gov/41537131/), 2025). Pulmonary bullae also occurred in an E1139del patient ([PMID:40170866](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2025.1556372/full), Mar 2025).
- Cherubism: two patients with gain-of-function *PLCG2* variants and PLAID-like features ([PMID:39197752](https://pubmed.ncbi.nlm.nih.gov/39197752/), Dec 2024).

**Quality of life.** No study using EQ-5D, SF-36 or PROMIS was found. Likely burdens, inferred from the case reports, are scarring or blistering skin disease, visual and hearing loss, chronic lung disease, colostomy and steroid toxicity.

---

## 4. Genetic/Molecular Information

**Gene.** *PLCG2*, HGNC:9066 (PLCG2), at 16q24.1; NCBI Gene 5336; UniProt P16885 ([HGNC](https://rest.genenames.org/fetch/symbol/PLCG2)).

### Reported variants (NM_002661)

| Variant | Domain | Origin | Functional evidence | ClinVar status |
|---|---|---|---|---|
| c.2120C>A, p.Ser707Tyr | C-terminal SH2 (cSH2) | De novo, then dominant | GOF: raised IP3/IP1, Ca²⁺ and pERK ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)) | Pathogenic, no criteria provided ([VCV000039696](https://www.ncbi.nlm.nih.gov/clinvar/variation/39696/)) |
| c.2122G>C, p.Ala708Pro | cSH2 | De novo | GOF ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)) | Pathogenic, multiple submitters ([VCV000954960](https://www.ncbi.nlm.nih.gov/clinvar/variation/954960/)) |
| c.2119T>C, p.Ser707Pro | cSH2 | De novo | Classed likely pathogenic by authors ([PMID:34768012](https://pubmed.ncbi.nlm.nih.gov/34768012/)) | Not retrieved |
| c.2533_2544del, p.Leu845_Leu848del | Split PH region | De novo | GOF ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)) | Not retrieved |
| c.2534T>C, p.Leu845Ser | Split PH | De novo | In silico; no functional assay seen in the text read ([PMID:36776842](https://www.frontiersin.org/articles/10.3389/fimmu.2023.1014150/full)) | Likely pathogenic ([VCV001693266](https://www.ncbi.nlm.nih.gov/clinvar/variation/1693266/)) |
| c.2543T>C, p.Leu848Pro | Split PH | De novo in Neves patient | GOF ([PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)); possible hot spot ([PMID:31465591](https://pubmed.ncbi.nlm.nih.gov/31465591/)) | Not retrieved* |
| p.Asp993Tyr | Catalytic core; disrupts the autoinhibitory interface | De novo | GOF; activates MAPK, NF-κB and NFAT ([PMID:38965708](https://pubmed.ncbi.nlm.nih.gov/38965708/), Nov 2024) | Not found |
| c.3422T>A, p.Met1141Lys | C2 | Familial | GOF; platelet hyper-reactivity ([PMID:31853824](https://pubmed.ncbi.nlm.nih.gov/31853824/), 2020) | Conflicting ([VCV000540103](https://www.ncbi.nlm.nih.gov/clinvar/variation/540103/)) |
| c.3420T>A, p.Asp1140Glu | Not stated in text read | De novo | Not stated in text read ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867)) | Not retrieved |
| c.2312A>G, p.Gln771Arg | Not stated | Not stated | Called GOF by authors ([PMID:43148108](https://pubmed.ncbi.nlm.nih.gov/43148108/), Dec 2026) | Not retrieved |

*ClinVar VCV000445522 (p.Leu848**Phe**) is benign/likely benign and should not be confused with L848**Pro**.

**Variants to treat cautiously**
- p.Ile169Val: the authors wrote "we were not able to carry out functional studies" ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)).
- p.His193Gln, homozygous: no functional test is listed ([PMID:32014489](https://pubmed.ncbi.nlm.nih.gov/32014489/); [PMID:35955991](https://www.mdpi.com/2077-0383/11/15/4369), Table 3).
- p.Thr26Met: conflicting classifications, including benign ([PMID:35955991](https://www.mdpi.com/2077-0383/11/15/4369)).

**Variant class and consequence.** Most variants are missense, with rare small in-frame deletions. The effect is gain of function. In a 60-variant screen, "Thirteen variants led to gain of function (GOF)". Most functional variants were monoallelic loss-of-function, which cause a different phenotype ([PMID:37769878](https://pubmed.ncbi.nlm.nih.gov/37769878/)). Variant presence alone is therefore not diagnostic.

**Population frequency.** A708P, L845_L848del and L848P were absent from gnomAD according to the reporting papers. I did not query gnomAD directly.

**Somatic versus germline.** APLAID is germline. S707Y also occurs somatically in chronic lymphocytic leukaemia with ibrutinib resistance ([PMID:30344948](https://pubmed.ncbi.nlm.nih.gov/30344948/)).

**Modifier genes, epigenetics and chromosomal abnormalities.** No APLAID-specific data were found. No recurrent chromosomal abnormality is reported.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** no toxin, occupational or lifestyle cause was found. Heat and sun are reported aggravators in one family (Section 2).
- **Infectious agents:** infections are a consequence, not a cause. Reported examples include pulmonary *Aspergillus* infection ([PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)) and herpetic stomatitis ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A heterozygous *PLCG2* variant in a regulatory or interface region **disrupts** the intramolecular contacts that autoinhibit PLCγ2. *(Demonstrated in vitro for several variants; structurally supported.)*
2. Loss of autoinhibition **leads to** raised basal and receptor-stimulated phospholipase activity. *(Demonstrated in transfected cells.)*
3. Excess PIP2 hydrolysis **results in** more IP3, and by enzymatic logic more diacylglycerol. *(IP3/IP1 demonstrated; diacylglycerol inferred.)*
4. IP3 **causes** Ca²⁺ release from the ER and greater Ca²⁺ flux. *(Demonstrated in patient PBMCs and B cells.)*
5. Ca²⁺ and related signals **activate** ERK/MAPK, NF-κB and NFAT. *(ERK shown in patient B cells; all three shown in cell lines for D993Y.)*
6. The pathway then branches:
   - **6a. Inflammasome branch.** Raised Ca²⁺ **promotes** NLRP3 activation, which **leads to** IL-1β and IL-18 release. *(Demonstrated ex vivo in some patients, contradicted in one.)*
   - **6b. G-CSF branch.** Mutant haematopoietic cells **induce** G-CSF, mostly from non-haematopoietic cells. This **drives** excess myelopoiesis and neutrophil and macrophage infiltration. *(Demonstrated in mice; raised G-CSF confirmed in patients. The link from PLCγ2 to G-CSF is unresolved.)*
   - **6c. B-cell branch.** Abnormal B-cell receptor signalling **results in** loss of class-switched memory B cells and low immunoglobulins. *(Association demonstrated; exact step inferred.)*
7. Branches 6a and 6b **cause** neutrophil-rich inflammation of skin, lung, gut and eye. *(Demonstrated in mouse skin and lung; eye involvement is not reproduced in mice.)*
8. Branch 6c **leads to** recurrent sinopulmonary infection, which **contributes to** bronchiectasis. *(Inferred from clinical association.)*
9. Repeated dermal inflammation **may lead to** elastic fibre damage and cutis laxa. *(Inferred. Elastic fibre curling and rupture were seen in an E1139del patient, [PMID:40170866](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2025.1556372/full).)*
10. Vasculopathy, neuroinflammation or thrombosis **may cause** seizures and infarcts. *(Hypothesis of the case-series authors, [PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867).)*

### Supporting detail

**Protein dysfunction.** Autoinhibition of PLC-γ isozymes depends on the X/Y linker, chiefly the cSH2 domain, and is released by tyrosine phosphorylation ([PMID:20807769](https://pubmed.ncbi.nlm.nih.gov/20807769/), 2010). A preprint with crystal and cryo-EM structures reports that the split PH domain contacts the TIM barrel and the cSH2 domain contacts the C2 domain. Most disease variants map to this inhibitory region ([bioRxiv 2023.09.07.556539](https://www.biorxiv.org/content/10.1101/2023.09.07.556539.full.pdf), 2023, not peer reviewed). S707Y's enhanced activity was not seen in a cell-free system, which suggests a cellular cofactor matters ([PMID:30344948](https://pubmed.ncbi.nlm.nih.gov/30344948/)).

**Conflicting evidence on IL-1β**

| Evidence | Finding | Source |
|---|---|---|
| For | LPS priming alone triggered IL-1β release in S707Y PBMCs. A PLC inhibitor or Ca²⁺ blockers reduced it. | [PMID:25418813](https://pubmed.ncbi.nlm.nih.gov/25418813/), 2015 |
| For | "both PLCG2 variants activate the NLRP3-inflammasome through the alternative pathway instead of the canonical pathway" | [PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/), 2020 |
| Against | The L848P patient had reduced IL-1β, and anakinra and canakinumab had no effect. | [PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full), 2018 |
| Against | In mice, infiltrates were "only partially ameliorated by removing inflammasome function via the deletion of caspase-1" | [PMID:36997670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154231/), 2023 |

My reading is that inflammasome activation is real but secondary, and may vary by variant.

**G-CSF.** Mulazzani et al. report "increased granulocyte colony-stimulating factor (G-CSF) levels as the most distinct feature in mice and individuals with APLAID" ([PMID:36997670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154231/), May 2023).

**Molecular profiling**
- **Mouse bulk RNA-seq:** mutant neutrophils resembled G-CSF-treated cells. Data are in GEO GSE211109 ([PMID:36997670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154231/)).
- **Single-cell RNA-seq, one L845S patient:** fewer B cells and more monocytes. Myeloid dendritic cells were 1/µL (reference 10–107) ([PMID:36776842](https://www.frontiersin.org/articles/10.3389/fimmu.2023.1014150/full)).
- **Plasma cytokine array, same patient:** 30 of 40 cytokines differed, 24 of them lower. He had received thalidomide before sampling.
- **iPSC-derived microglia:** S707Y raised enzyme activity but reduced phagocytosis and cytokine secretion ([PMID:38061598](https://pubmed.ncbi.nlm.nih.gov/38061598/), 2024).
- **Not found for APLAID:** metabolomics, lipidomics, spatial transcriptomics, epigenomics or CRISPR screens.

### Suggested ontology terms

- **Molecular function:** GO:0004435 (phosphatidylinositol-4,5-bisphosphate phospholipase C activity)
- **Signalling:** GO:0032959 (inositol trisphosphate biosynthetic process); GO:0051209 (release of sequestered calcium ion into cytosol); GO:0019722 (calcium-mediated signaling); GO:0050853 (B cell receptor signaling pathway); GO:0070371 (ERK1 and ERK2 cascade); GO:0007249 (canonical NF-kappaB signal transduction); GO:0033173 (calcineurin-NFAT signaling cascade)
- **Inflammation:** GO:0044546 (NLRP3 inflammasome complex assembly); GO:0032611 (interleukin-1 beta production); GO:0071611 (granulocyte colony-stimulating factor production); GO:0030593 (neutrophil chemotaxis); GO:0030099 (myeloid cell differentiation)
- **B-cell maturation:** GO:0045190 (isotype switching)
- **Chemicals:** CHEBI:16595 (1D-myo-inositol 1,4,5-trisphosphate); CHEBI:18348 (1-phosphatidyl-1D-myo-inositol 4,5-bisphosphate); CHEBI:49172 (1,2-diglyceride); CHEBI:29108 (calcium(2+))

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0002097 (skin of body); UBERON:0002048 (lung); UBERON:0000970 (eye); UBERON:0000160 (intestine); UBERON:0000982 (skeletal joint) |
| Emerging organs | UBERON:0000955 (brain); UBERON:0016565 (cerebral blood vessel); heart and great vessels in single patients |
| Specific sites | UBERON:0002067 (dermis); UBERON:0000964 (cornea); UBERON:0001773 (sclera); UBERON:0001155 (colon); UBERON:0001825 (paranasal sinus) |
| Haematopoietic | UBERON:0002371 (bone marrow); UBERON:0002106 (spleen), the latter in mice |
| Adaptive immune cells | CL:0000236 (B cell); CL:0000972 (class switched memory B cell) |
| Innate immune cells | CL:0000775 (neutrophil); CL:0000235 (macrophage); CL:0000576 (monocyte); CL:0000771 (eosinophil); CL:0000782 (myeloid dendritic cell) |
| Other cells | CL:0000233 (platelet), hyper-reactive with M1141K |
| Subcellular (inferred from PLCγ2 biology) | GO:0005886 (plasma membrane); GO:0005783 (endoplasmic reticulum); GO:0005829 (cytosol) |

**Lateralization.** One severe patient had bilateral eye disease ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)). The infarct was right parietal in one neurological case ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867)). No systematic pattern is established.

---

## 8. Temporal Development

- **Onset:** HP:0003623 (Neonatal onset) or HP:0003593 (Infantile onset) is typical. The severe cases began at birth or in the first week ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)). Onset at 5 and 8 years was reported only for the weaker variants I169V and H193Q ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)).
- **Course:** chronic and relapsing. In the 11-patient review, "no patient had a complete recovery and all of them suffered from disease relapse" (same source).
- **Typical sequence in severe disease (L848P patient):** rash in week 1, colitis at 2 months, eye disease from age 3, cutis laxa from 6, hearing loss from 7 ([PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)).
- **Immune decline:** in one patient B cells fell from 330/µL at 5 months to 31/µL at 5.5 years ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)). A single normal early count does not exclude later deficiency.
- **Stages and critical windows:** no formal staging exists. Early treatment before structural lung, eye or skin damage is a reasonable inference but untested.

---

## 9. Inheritance and Population

- **Prevalence:** below 1 in 1,000,000, citing Orphanet ([PMID:35955991](https://www.mdpi.com/2077-0383/11/15/4369)). Incidence is unknown. About 30 cases were identified by 2025 ([PMID:41114771](https://pubmed.ncbi.nlm.nih.gov/41114771/)).
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance), often de novo. One homozygous case from Iran was proposed as recessive ([PMID:32014489](https://pubmed.ncbi.nlm.nih.gov/32014489/), 2020), but functional proof is lacking.
- **Penetrance:** not formally estimated. It was complete in the small S707Y family.
- **Expressivity:** variable. S707Y caused infantile disease in the founding family. It was also found in a 36-year-old man with familial Mediterranean fever whose main APLAID feature was recurrent pustular eruptions ([PMID:41114771](https://pubmed.ncbi.nlm.nih.gov/41114771/)).
- **Genotype–phenotype correlation:** none clear across the 30 reviewed cases (same source).
- **Sex ratio:** 4 male to 7 female in 11 patients ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)). This is too small to infer a bias.
- **Geography:** cases come from the Americas, Europe, the Middle East, and South and East Asia. No founder effect was found.
- **Anticipation, germline mosaicism and carrier frequency:** no data. Carrier frequency is not meaningful for a dominant disorder.

---

## 10. Diagnostics

No validated diagnostic criteria were found. Diagnosis rests on a compatible phenotype plus a functionally credible *PLCG2* variant.

**Laboratory tests**
- Immunoglobulins, vaccine titres, and lymphocyte subsets including switched memory B cells.
- CRP/ESR, blood count and autoantibodies (expected negative).
- G-CSF is a candidate biomarker supported by mouse data and very few patients. It is not validated, and it may not be specific.

**Biopsy**
- Founding family: "a dense infiltrate of neutrophils, eosinophils, histiocytes, and lymphocytes" with karyorrhectic debris ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)). Suggested term: HP:0031234 (Neutrophilic infiltration of the skin).
- A histiocyte-rich infiltrate was initially read as juvenile xanthogranuloma and treated with cytotoxic drugs without resolution ([PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)).

**Imaging and functional tests (suggested by reported complications)**
- Chest CT and lung function.
- Endoscopy for gut symptoms.
- Eye examination and audiometry.
- Neurological monitoring: "We recommend all patients with APLAID undergo monitoring for neurologic manifestations" ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867)). Vascular imaging is a reasonable extension given the tortuosity and infarcts.

**Genetic testing**
- NCIT:C101295 (Whole Exome Sequencing), ideally as a trio, found the variant in most reports. Gene panels for autoinflammatory disease or immunodeficiency that include *PLCG2* are a reasonable alternative.
- Whole-genome sequencing or cDNA analysis helps detect splice or deletion alleles, which cause the allelic cold-urticaria form ([PMID:39667583](https://pubmed.ncbi.nlm.nih.gov/39667583/), Mar 2025).
- Functional testing matters for new variants. Published assays include inositol phosphate production, Ca²⁺ flux and pERK.
- Microarray, karyotype, FISH, mitochondrial and repeat-expansion testing have no specific role.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| PLAID/FCAS3: MONDO:0013766 (familial cold autoinflammatory syndrome 3) | Cold urticaria, in-frame deletions, frequent autoimmunity ([PMID:22236196](https://pubmed.ncbi.nlm.nih.gov/22236196/), 2012) |
| PLCG2 haploinsufficiency | Severe herpesvirus infection and NK-cell defect with intact B-cell function ([PMID:37714437](https://pubmed.ncbi.nlm.nih.gov/37714437/), 2024) |
| MONDO:0006541 (epidermolysis bullosa) | Mimicked in infancy ([PMID:33625737](https://pubmed.ncbi.nlm.nih.gov/33625737/), 2021); lacks immune features |
| MONDO:0015517 (common variable immunodeficiency) | Overlaps; M1141K presented this way in a child ([PMID:31853824](https://pubmed.ncbi.nlm.nih.gov/31853824/)) |
| MONDO:0016168 (cryopyrin-associated periodic syndrome) | Shares inflammasome activation; *NLRP3* variant |
| MONDO:0018088 (familial Mediterranean fever) | *MEFV*-related; can coexist ([PMID:41114771](https://pubmed.ncbi.nlm.nih.gov/41114771/)) |

MONDO:0008523 (Blau syndrome), very-early-onset IBD and juvenile xanthogranuloma are also sensible considerations, based on the granulomatous skin, eye and gut overlap.

**Screening.** No newborn screening evidence was found. Cascade testing of relatives is appropriate after a pathogenic variant is found.

---

## 11. Outcome/Prognosis

**Survival.** No survival rates or life-expectancy estimates exist. Some patients reach adulthood. Reported deaths are:
- A 5-year-old boy with a severe epidermolysis bullosa-like phenotype ([PMID:33625737](https://pubmed.ncbi.nlm.nih.gov/33625737/)).
- One transplant recipient, who died of adenovirus infection about six weeks after transplant ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867); full-text detail from search extracts).

**Complications**
- Bronchiectasis and haemoptysis, corneal damage, hearing loss, fistulising colitis, cutis laxa, stroke and seizures (Section 3).
- EBV-positive T-cell lymphoma developed about 2 months after starting adalimumab in the I169V patient, who had also received other immunosuppressants ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)). Suggested term: HP:0002665 (Lymphoma). Causality is unproven.

**Prognostic factors.** None are validated. Neonatal onset with strongly activating variants (A708P, L845_L848del) was associated with "more severe phenotypes than previously reported including dominantly inherited agammaglobulinemia" ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)).

---

## 12. Treatment

No approved therapy, guideline or controlled trial was found. All evidence below is from case reports, except where marked as mouse data.

| Treatment | NCIT term | Evidence |
|---|---|---|
| Systemic corticosteroids | NCIT:C122080 (Systemic Corticosteroid Therapy); NCIT:C770 (Prednisone) | Used in 8/11; partial improvement in 5/11; toxicity limited dose or duration in 2/11 ([PMID:34093563](https://www.frontiersin.org/articles/10.3389/fimmu.2021.667430/full)) |
| Immunoglobulin replacement | NCIT:C2701 (Therapeutic Immune Globulin) | 500 mg/kg every 3 weeks reduced respiratory infections in one patient ([PMID:32671674](https://pubmed.ncbi.nlm.nih.gov/32671674/)) |
| Antibiotic prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis) | Co-trimoxazole used in the L848P patient ([PMID:30619256](https://www.frontiersin.org/articles/10.3389/fimmu.2018.02863/full)) |
| IL-1 blockade | NCIT:C38717 (Anakinra); NCIT:C80971 (Canakinumab) | Mixed. No effect in L848P. Long-term skin control at 100 mg daily in an S707Y/FMF adult ([PMID:41114771](https://pubmed.ncbi.nlm.nih.gov/41114771/)) |
| TNF blockade | NCIT:C2381 (Etanercept); NCIT:C1789 (Infliximab); NCIT:C65216 (Adalimumab) | Mixed. Failed in the founding family and in L845S. The D993Y patient responded ([PMID:38965708](https://pubmed.ncbi.nlm.nih.gov/38965708/)) |
| mTOR inhibition | NCIT:C1212 (Sirolimus); CHEBI:9168 (sirolimus) | One 4-year-old (Q771R): fever and lymphadenopathy resolved ([PMID:43148108](https://pubmed.ncbi.nlm.nih.gov/43148108/), Dec 2026) |
| JAK1/2 inhibition | NCIT:C77888 (Ruxolitinib) | Planned as a bridge to transplant in L848P. Mulazzani et al. describe poor response to JAK1/2 blockade in APLAID |
| Dapsone, hydroxychloroquine | NCIT:C415 (Dapsone); NCIT:C557 (Hydroxychloroquine) | Partial skin benefit; hydroxychloroquine only as part of a combination |
| Methotrexate | NCIT:C642 (Methotrexate) | Used in several patients; no clear independent benefit |
| Stem cell transplant | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | First two reported cases: one early death from infection, one stable at day +135 ([PMID:42902271](https://pmc.ncbi.nlm.nih.gov/articles/PMC13681867), 2026; from search extracts) |
| Colostomy | NCIT:C15211 (Colostomy) | Needed for severe colitis in L845S ([PMID:36776842](https://www.frontiersin.org/articles/10.3389/fimmu.2023.1014150/full)) |

**Experimental: anti-G-CSF.** In mice, "treatment with a G-CSF antibody completely reversed established disease in APLAID mice" ([PMID:36997670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154231/)). Healthy-donor marrow also rescued them. No report of G-CSF blockade in a patient was found.

**BTK inhibitors.** Gain-of-function *PLCG2* variants, including S707Y, mediate ibrutinib resistance in leukaemia ([PMID:30344948](https://pubmed.ncbi.nlm.nih.gov/30344948/)). They are therefore mechanistically unpromising, though this is an inference.

**Clinical trials.** A ClinicalTrials.gov search for "APLAID OR PLCG2" returned 15 studies, none listing APLAID as a condition; nearly all were leukaemia or lymphoma trials ([query](https://clinicaltrials.gov/api/v2/studies?query.term=APLAID+OR+PLCG2&pageSize=50&fields=NCTId,BriefTitle,OverallStatus,Condition)). No gene therapy or RNA therapy, and no pharmacogenomic guidance, was found.

**Practical approach (synthesis, not a guideline)**
1. Start immunoglobulin replacement and antimicrobial prophylaxis when antibody deficiency or recurrent infection is present.
2. Use corticosteroids for flares at the lowest effective dose.
3. Trial a targeted agent (IL-1 or TNF blockade, or sirolimus) with predefined stopping rules. Monitor for infection and lymphoproliferation.
4. Discuss transplant at an expert centre for refractory disease. Whether it lowers neurological risk is unknown.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo variants.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 50% for children of an affected heterozygote, as for any autosomal dominant condition. Prenatal or preimplantation testing is feasible in principle once the variant is known. No APLAID-specific reports were found.
- **Secondary prevention:** cascade testing of relatives and early sequencing of infants with unexplained neonatal pustular or blistering rash plus infections or colitis.
- **Tertiary prevention:** immunoglobulin replacement, antimicrobial prophylaxis, and surveillance of eyes, hearing, lungs and nervous system.
- **Immunization:** NCIT:C15346 (Vaccination). Influenza and pneumococcal vaccines were given in one E1139del patient ([PMID:40170866](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2025.1556372/full)). Vaccine responses may be poor. Live vaccines need specialist advice in immunosuppressed patients. No APLAID-specific vaccine data were found.
- **Behavioural and public health measures:** limiting heat and sun exposure is reasonable where these are triggers. No population-level measures apply.

---

## 14. Other Species / Natural Disease

- **Natural disease:** none found. OMIA lists no phene record for *PLCG2* ([OMIA search](https://omia.org/results/?search_type=advanced&gene_symbol=PLCG2)). No breed association applies.
- **Orthologues (NCBI Gene):** mouse *Plcg2* 234779, NCBITaxon:10090 (Mus musculus); rat 29337; zebrafish 561747; dog 489692; cat 101080675.
- **Conservation:** Ser707 is highly conserved (GERP 4.64) ([PMID:23000145](https://pmc.ncbi.nlm.nih.gov/articles/PMC3484656/)). Gain-of-function *Plcg2* mutations cause dominant inflammation in both humans and mice.
- **Transmission:** not applicable; the disease is genetic and not zoonotic.

---

## 15. Model Organisms

| Model | Type | Recapitulates | Limitations | Source |
|---|---|---|---|---|
| *Plcg2* S707Y/+ mouse | Knock-in, C57BL/6 | Flaky skin at birth, then paw, ear and tail inflammation; neutrophil and macrophage infiltrates in skin and lung; splenomegaly; reduced bone mass; raised G-CSF; death typically within 6 weeks | No inflammatory eye disease; no marked immunoglobulin loss | [PMID:36997670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154231/), 2023 |
| S707Y × *Il6*⁻/⁻, *Casp1*⁻/⁻ or *Tnf*⁻/⁻ | Compound mutants | Skin disease persists in all three; TNF loss extended life by about 12 days | Shows no single one of these pathways is sufficient | Same |
| *Ali5* (D993G) | ENU mutant, C3HeB/FeJ, dominant | Spontaneous inflammation and autoimmunity; excess external Ca²⁺ entry in B cells | Immune-complex autoimmunity is not typical of APLAID | [PMID:15845450](https://pubmed.ncbi.nlm.nih.gov/15845450/), 2005; [MGI:3577720](https://www.informatics.jax.org/allele/MGI:3577720) |
| *Ali14* (Y495C) | ENU mutant, dominant | Hind-paw inflammation; metabolic changes | High T:B ratio and *raised* immunoglobulins, unlike patients | [PMID:21305534](https://pubmed.ncbi.nlm.nih.gov/21305534/), 2011 |
| S707Y iPSC-derived microglia | Human cellular | Hyperactive enzyme with impaired phagocytosis | Not a model of systemic disease | [PMID:38061598](https://pubmed.ncbi.nlm.nih.gov/38061598/), 2024 |
| DT40, COS-7, HEK293T, THP-1 lines | In vitro | Ca²⁺ flux, inositol phosphate and ERK readouts for variant classification | Overexpression artefacts possible | [PMID:37769878](https://pubmed.ncbi.nlm.nih.gov/37769878/); [PMID:38965708](https://pubmed.ncbi.nlm.nih.gov/38965708/) |

*Ali5* affects the same residue as the human D993Y variant, which supports cross-species relevance.

---

## Key Gaps and Curation Cautions

1. **Frequencies are fragile.** Denominators are 11 or fewer, and Wu et al.'s text and table disagree. Broad categories such as "frequent" or "occasional" are safer than percentages.
2. **Variant quality varies.** Phenotypes from I169V, H193Q and T26M carriers should carry lower confidence.
3. **The boundary with PLAID is contested.** Record the functional class (gain of function) alongside the APLAID label.
4. **Inflammasome claims need qualification.** Evidence conflicts, and G-CSF has stronger in vivo support.
5. **Single-patient treatment claims are not response rates.** This applies to sirolimus, adalimumab and anakinra.
6. **Full-text checks still needed:** the 2026 neurological series (transplant details), Baysac et al. (features by functional class), and the human-patient section of Mulazzani et al.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 40 |
| On topic | 33 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fimmu.2023.1014150` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23000145` *(abstract only)*: "near complete absence of class-switched memory B cells"
  - closest text in source: "Whole-exome sequencing was performed in a family affected by dominantly inherited inflammatory disease characterized by recurrent blistering skin lesions, bronchiolitis, arthralgia, ocular inflammation, enterocolitis, absence of autoantibodies, and mild immunodeficiency"
- `PMC:PMC3484656` *(abstract only)*: "near complete absence of class-switched memory B cells"
  - closest text in source: "Whole-exome sequencing was performed in a family affected by dominantly inherited inflammatory disease characterized by recurrent blistering skin lesions, bronchiolitis, arthralgia, ocular inflammation, enterocolitis, absence of autoantibodies, and mild immunodeficiency"
- `DOI:10.3389/fimmu.2021.667430` *(abstract only)*: "we were not able to carry out functional studies"
  - Text part not found as substring: 'we were not able to carry out functional studies' (note: only abstract available for DOI:10.3389/fimmu.2021.667430, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 120 |
| Resolved | 100 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 54 |
| Terms named correctly | 54 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:324530` (1 mention), reported as "Orphanet"
- `MGI:3577720` (3 mentions)

### Terms the ontology service could not be reached for

17 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001644` (1 mention)
- `GO:0051209` (1 mention)
- `CL:0000972` (1 mention)
- `CL:0000775` (1 mention)
- `CL:0000233` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0005783` (1 mention)
- `GO:0005829` (1 mention)
- `HP:0000006` (1 mention)
- `HP:0031234` (1 mention)
- `NCIT:C38717` (1 mention)
- `NCIT:C80971` (1 mention)
- `NCIT:C2381` (1 mention)
- `NCIT:C65216` (1 mention)
- `NCIT:C1212` (1 mention)
- `NCIT:C46089` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

11 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0005116` (1 mention)
- `HP:0025452` (1 mention)
- `GO:0007249` (1 mention)
- `CHEBI:16595` (1 mention)
- `UBERON:0001773` (1 mention)
- `MONDO:0013766` (1 mention)
- `MONDO:0018088` (1 mention)
- `NCIT:C2701` (1 mention)
- `NCIT:C1789` (1 mention)
- `CHEBI:9168` (1 mention)
- `NCIT:C15211` (1 mention)

100 of 120 terms resolved to a current term; the rest could not be looked up either way.