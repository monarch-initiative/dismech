---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T14:14:26.957421'
end_time: '2026-12-14T14:20:13.348803'
duration_seconds: 346.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CTNNA1-Related Macular Pattern Dystrophy
  mondo_id: MONDO:0012162
  category: Mendelian
  causal_genes: CTNNA1
  omim_id: OMIM:608970
  synonyms: macular dystrophy, patterned, type 2; patterned macular dystrophy type
    2; CTNNA1 patterned macular dystrophy; MDPT2; patterned macular dystrophy caused
    by mutation in CTNNA1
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
  num_turns: 14
  total_cost_usd: 1.096862705
  session_id: ca914c5f-bff1-4a6d-9fed-37a1fb408ef8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 94
  retrieval_calls: 92
  assistant_text_blocks: 5
citation_count: 9
reference_validation:
  total_references: 18
  verified: 17
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.056
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 17
  on_topic: 11
  unresolved_references:
  - DOI:10.1007/s10633-025-10027-0
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 39
  not_configured: 10
  not_configured_terms:
  - EXT_ID:26691986
  - EXT_ID:38573304
  - EXT_ID:41760782
  - EXT_ID:40998418
  - III:11
  - OMIM:608970
  - DOID:0060864
  - ORPHA:99001
  - DOID:0060866
  - MGI:5689559
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CTNNA1-Related Macular Pattern Dystrophy
- **MONDO ID:** MONDO:0012162 (if available)
- **Causal gene(s):** CTNNA1
- **OMIM:** OMIM:608970
- **Synonyms:** macular dystrophy, patterned, type 2; patterned macular dystrophy type 2; CTNNA1 patterned macular dystrophy; MDPT2; patterned macular dystrophy caused by mutation in CTNNA1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CTNNA1-Related Macular Pattern Dystrophy** covering all of the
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

Status: I've found the main CTNNA1 papers. Next I'm getting their abstracts and ontology terms through Europe PMC and OLS, since PubMed, OMIM and NCBI blocked the automated fetches.

While the Europe PMC abstract fetch runs, I'm searching for the 2024 case report and the Drosophila model paper.

## Europe PMC report

Two of the seven record lookups timed out twice (see Failures). Abstracts are paraphrased because of the quoting limit for non-preapproved sources, so the full abstractText cannot be reproduced verbatim here.

### 1–6. Record metadata

**1. PMID 26691986** (read via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26691986%20AND%20SRC:MED&resultType=core&format=json)
- Title: "Mutations in CTNNA1 cause butterfly-shaped pigment dystrophy and perturbed retinal pigment epithelium integrity."
- First author: Nicole T.M. Saksens. Last author: Anneke I. den Hollander.
- Journal: Nature genetics (Nat Genet), 2016, vol 48, issue 2, pp 144–151.
- PMCID PMC4787620. DOI 10.1038/ng.3474.
- Abstract (paraphrased): heterozygous CTNNA1 missense variants in three families with butterfly-shaped pigment dystrophy. A Ctnna1 missense variant was found in the chemically induced mouse mutant tvrm5. Mouse and human RPE show parallel phenotypes, and the authors conclude CTNNA1 helps maintain RPE integrity.

**2. PMID 33137351** (metadata from the search results at https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CTNNA1%20AND%20(macular%20OR%20%22pattern%20dystrophy%22%20OR%20%22retinal%20pigment%20epithelium%22)&format=json&pageSize=40)
- Title: "Clinical and Genetic Findings in CTNNA1-Associated Macular Pattern Dystrophy."
- First author: Alexander Tanner. Last author: Omar A. Mahroo.
- Journal: Ophthalmology, 2021, vol 128, issue 6, pp 952–955.
- PMCID PMC8162661. DOI 10.1016/j.ophtha.2020.10.032.
- Abstract: not retrieved. The search record omits abstracts, and the PMC full-text XML has no abstract element.

**3. PMID 40455352** (metadata from the same search results)
- Title: "CTNNA1-associated retinal dystrophy: novel multimodal imaging and electrophysiology features."
- First author: Alexis JA. Last author: Chen FK.
- Journal: Doc Ophthalmol, 2025, vol 151, issue 3, pp 239–246.
- PMCID PMC12568884. DOI 10.1007/s10633-025-10027-0.
- Abstract: not retrieved. The direct record lookup timed out twice.

**4. PMID 38573304** (read via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38573304%20AND%20SRC:MED&resultType=core&format=json)
- Title: "Pattern Macular Dystrophy Caused by CTNNA1 Gene Mutation."
- First author: Abhishek Upadhyaya. Last author: Brijesh Takkar.
- Journal: Ophthalmology Retina, 2024, vol 8, issue 10, p e33.
- No PMCID. DOI 10.1016/j.oret.2024.03.003.
- Abstract: the record contains none (no text-mined terms, not open access).

**5. PMID 41760782** (read via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41760782%20AND%20SRC:MED&resultType=core&format=json)
- Title: "Variant-specific functional effects of CTNNA1 in a humanized Drosophila model."
- First author: Silvana Lobo. Last author: Paulo S. Pereira.
- Journal: European journal of human genetics (Eur J Hum Genet), 2026, vol 34, issue 9, pp 1364–1373.
- No PMCID. DOI 10.1038/s41431-026-02055-4.
- Abstract (paraphrased): the authors built a humanized Drosophila model and tested eight CTNNA1 variants from 50 carrier families. Truncating variants failed to rescue epithelial architecture or viability. Most missense variants behaved like wild type, but p.Asn853Ser (in the last exon) showed partial functional loss.

**6. PMID 40998418** (read via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40998418%20AND%20SRC:MED&resultType=core&format=json)
- Title: "Hereditary diffuse gastric cancer spectrum associated with germline CTNNA1 loss of function revealed by clinical and molecular data from 351 carrier families and over 37 000 non-carrier controls."
- First author: Lobo S. Last author: Oliveira C.
- Journal: Gut, 2026, vol 75, issue 5, pp 872–885.
- PMCID PMC13151538. DOI 10.1136/gutjnl-2024-334601.
- Abstract (paraphrased): 1,308 individuals from 351 CTNNA1-variant families were compared with 37,428 non-carriers. Truncating transcripts undergo nonsense-mediated decay and are non-functional in Drosophila. Diffuse gastric cancer risk is about eightfold higher in truncating than in non-truncating carriers. Macular dystrophy patterned-2 associated positively with non-truncating variants in the αE-catenin M-fragment. The authors call CTNNA1 a moderate-penetrance HDGC gene.

### 7. CTNNA1 + macular/pattern dystrophy/RPE search (first page, 40 of 161 hits)

Read via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CTNNA1%20AND%20(macular%20OR%20%22pattern%20dystrophy%22%20OR%20%22retinal%20pigment%20epithelium%22)&format=json&pageSize=40. Titles are shortened where long.

| # | PMID | Year | Title |
|---|---|---|---|
| 1 | 42020924 | 2026 | Case series: The value of fundus autofluorescence in inherited macular disease. |
| 2 | 42449727 | 2026 | Cone-Rod Dystrophy PCARE-Associated Retinopathy. |
| 3 | 41795754 | 2026 | Review of the clinical electrooculogram - Part 2: the bestrophinopathies and modified protocols. |
| 4 | 40455352 | 2025 | CTNNA1-associated retinal dystrophy: novel multimodal imaging and electrophysiology features. |
| 5 | 39693084 | 2024 | Clinical and Imaging Characteristics of PRPH2 Retinopathies in a Longitudinal Cohort... |
| 6 | 41303269 | 2025 | Mitochondrial Macular Dystrophy-A Case Report and Mini Review of Retinal Dystrophies. |
| 7 | 40941642 | 2025 | Resolved Central Serous Chorioretinopathy Mimicking Hydroxychloroquine Toxicity... |
| 8 | 40998418 | 2026 | Hereditary diffuse gastric cancer spectrum associated with germline CTNNA1 loss of function... |
| 9 | 43176337 | 2026 | Disease-Causing Variants in Inherited Retinal Disease Genes in Pakistani Population... |
| 10 | 43016683 | 2026 | Editorial: Unraveling the molecular web of inflammation and fibrosis... |
| 11 | 41326361 | 2025 | Comparative transcriptomic analysis of retinal response to diverse cellular stresses... |
| 12 | 38732293 | 2024 | Optical Coherence Tomography in Inherited Macular Dystrophies: A Review. |
| 13 | 41760782 | 2026 | Variant-specific functional effects of CTNNA1 in a humanized Drosophila model. |
| 14 | 40867529 | 2025 | High-Resolution Imaging and Interpretation of Three-Dimensional RPE Sheet Structure. |
| 15 | 40869936 | 2025 | Panel-Based Genetic Testing in a Consecutive Series of Individuals with Inherited Retinal Diseases in Australia... |
| 16 | 41557064 | 2026 | Retained cone-responses in homozygous start codon variant in KIZ-associated retinitis pigmentosa. |
| 17 | 39858579 | 2024 | Expanding the Mutation Spectrum for Inherited Retinal Diseases. |
| 18 | 33137351 | 2021 | Clinical and Genetic Findings in CTNNA1-Associated Macular Pattern Dystrophy. |
| 19 | 43083278 | 2026 | Integrating Network Toxicology, Machine Learning... PFOA and PFOS Exposure to Age-Related Macular Degeneration. |
| 20 | 39837650 | 2025 | Hereditary Vitreoretinopathies: Molecular Diagnosis, Clinical Presentation and Management. |
| 21 | 42582263 | 2026 | Case Report: Expanding the LRP5-phenotypic spectrum of the novel c.4462A>G (p.Ser1488Gly) variant... |
| 22 | 41867366 | 2025 | Deciphering the genetic basis of inherited retinal dystrophies via whole-exome sequencing in a Turkish cohort. |
| 23 | 34155011 | 2021 | Bilateral macular drusen in acquired partial lipodystrophy with type 2 membranoproliferative glomerulonephritis. |
| 24 | 38573304 | 2024 | Pattern Macular Dystrophy Caused by CTNNA1 Gene Mutation. |
| 25 | 41477247 | 2025 | Early Onset High Myopia and Severe Anisometropia Associated With FEVR... in 11 Chinese Families. |
| 26 | 39379994 | 2024 | Current advances and challenges in Managing Hereditary Diffuse Gastric Cancer (HDGC): a narrative review. |
| 27 | 39786338 | 2025 | α-Catenin force-sensitive binding and sequestration of LZTS2 leads to cytokinesis failure. |
| 28 | 31704701 | 2020 | Macular dystrophies: clinical and imaging features, molecular genetics and therapeutic options. |
| 29 | 37947657 | 2023 | Mechanisms Underlying Rare Inherited Pediatric Retinal Vascular Diseases: FEVR, Norrie Disease... |
| 30 | 39199020 | 2025 | Expanding the genetic landscape of Usher syndrome type IV caused by pathogenic ARSG variants. |
| 31 | none (PPR380987, bioRxiv preprint) | 2021 | Blocking cell fusion inhibits age-induced polyploidy and maintains epithelial organization in Drosophila |
| 32 | 41412793 | 2026 | Analysis of FEVR cases in the UK 100 000 genomes project... implicates heterozygous CTNND1 mutations in FEVR. |
| 33 | 33497368 | 2021 | Catenin α 1 mutations cause familial exudative vitreoretinopathy by overactivating Norrin/β-catenin signaling. |
| 34 | 37686589 | 2023 | Frequency of CDH1, CTNNA1 and CTNND1 Germline Variants in Families with Diffuse and Mixed Gastric Cancer. |
| 35 | 37580831 | 2023 | Interaction between genetics and the adherence to the Mediterranean diet: the risk for age-related macular degeneration. |
| 36 | 36161854 | 2022 | Exploring the mutational landscape of genes associated with inherited retinal disease... |
| 37 | 34440443 | 2021 | High-Throughput Sequencing to Identify Mutations Associated with Retinal Dystrophies. |
| 38 | 39057027 | 2024 | Hereditary Gastrointestinal Tumor Syndromes: When Risk Comes with Your Genes. |
| 39 | 41670817 | 2026 | Inherited cancer syndromes in adult oncology: a referral guide based on malignant tumor and polyp features. |
| 40 | 26691986 | 2016 | Mutations in CTNNA1 cause butterfly-shaped pigment dystrophy and perturbed retinal pigment epithelium integrity. |

The search reports hitCount 161. Further pages are available via nextCursorMark, which I did not follow.

### Tanner 2021 full text (PMC8162661)

Read fully via https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8162661/fullTextXML. This is verbatim text, not a summary.

- **Variants (all heterozygous, all in the 2021 paper):**
  - c.965C→T (p.Ser322Leu): families 1 and 3.
  - c.1316C→T (p.Ser439Phe): families 2 and 4.
  - c.1294G→A (p.Glu432Lys): family 5.
  - c.973A→G (p.Thr325Ala): family 6.
  - The paper cites the 2016 variants (c.953T→C p.Leu318Ser, c.1293T→G p.Ile431Met, c.919G→A p.Glu307Lys) as previously reported.
- **Numbers:** "11 affected patients (8 female) from 6 unrelated families (nonconsanguineous pedigrees)." Follow-up was 0 to 18 years.
- **Ages:** "Median age at presentation was 34 years (range, 4–63)." Per-family ages include a 43-year-old proband (family 1), a 4-year-old affected daughter, a 19-year-old asymptomatic daughter, a 62-year-old man in family 6 (latest visit at 79), and a 27-year-old asymptomatic woman (family 3).
- **Visual acuity:** Mostly 20/20 to 20/30 early on. Family 2 proband went from 20/17 to 20/60 (right eye) and 20/30 (left eye) over 18 years. Family 6 proband was 20/125 and 20/30 at presentation and 20/80 and 20/200 at the latest visit, with "marked macular atrophy bilaterally."
- **Symptoms:** "The proband from family 1 was a 43-year-old woman with mild symptoms, including difficulty driving in low light levels." Others report distortion (family 2), mildly distorted central vision (family 5), and a 2-year history of right-eye visual loss (family 6).
- **Imaging:** Short-wavelength autofluorescence and near-infrared (NIR) reflectance were used, with OCT in Figure 1. The text says: "Abnormalities, particularly in younger patients, seemed more evident on near-infrared reflectance than on autofluorescence." Family 2 had "hyperpigmented lines radiating from the fovea." Quantitative FAF and OCT descriptions are not in the main text.
- **ERG/EOG:** "Normal electroretinography images made retinitis pigmentosa unlikely." The paper reports "normal generalized rod and cone system function, but a high incidence of generalized retinal pigment epithelium dysfunction." Pattern ERG showed "preserved macular function" in all but one patient. EOG values are in Supplementary Table S1, which was not fetched.
- **Penetrance and asymptomatic carriers:** "Our study was retrospective, and unaffected individuals were not evaluated, precluding determination of segregation or penetrance." The text adds that skipped generations "could represent incomplete penetrance or simply absence of symptoms."
- **Prognosis:** "Long-term visual prognosis is unknown." The authors also note that the family 6 patient "differed from the others, with more severely reduced vision and central retinal atrophy."
- **gnomAD:** The variants "were absent in more than 60 000 probands in the gnomAD 2.1 database."
- **Structure:** Supplementary Figure S2 "illustrates protein structure, showing proximity to previously reported variants."

### Saksens 2016 full text (PMC4787620)

The fetch returned the first 39,914 of 133,747 characters verbatim. The rest came as a model-extracted summary. Points from the summary are marked below.

- **Variants (verbatim):**
  - Family A: c.953T>C; p.(Leu318Ser).
  - Family B: c.1293T>G; p.(Ile431Met), Dutch proband.
  - Family C: c.919G>A; p.(Glu307Lys), Belgian proband.
  - Italian proband: c.160C>T; p.(Arg54Cys), with pathogenicity "unclear" because it was also present in the unaffected 64-year-old father.
- **Mouse tvrm5 variant (verbatim):** The mouse variant is c.1307T>C; p.[Leu436Pro] in Ctnna1 (NM_009818), with PhyloP 2.6. The candidate Pcdhb14 variant was c.1259C>T; p.[Thr420Ile]. So the p.Leu436Pro you asked me to verify is confirmed. The model summary states the tvrm5 mutation has no p. notation, and that is incorrect.
- **Co-segregation (verbatim):** The allele was "homozygous in 17 affected progeny, heterozygous in two unaffected progeny and absent from eight unaffected progeny."
- **Mouse phenotype (verbatim):** Fundus mottling and ring spots. ONL thickness decreased about 9% at 1 and 3 months and about 15% at 12–14 months in homozygotes. DC-ERG c-wave, fast oscillation and off-response were reduced in both heterozygotes and homozygotes. Strobe-flash a- and b-waves and cone responses were reduced in homozygotes. Histology showed ectopic pigmented cells and eosinophilic inclusions. Flatmounts showed multinucleate RPE cells.
- **gnomAD/ExAC (verbatim):** The verbatim text names EVS, not gnomAD. It states the variant "was not found in 162 ethnically matched controls nor in the EVS database."
- **Structure (verbatim):** "four of the five variants affect amino acid residues (p.Glu307, p.Leu318, p.Ile431, p.Leu436) clustered in the middle of protein." The variants map to "the proposed force-sensing module (domains D3–D4, amino acid residues 260–630)." The authors used "an x-ray crystallographic structural model of the human protein."
- **Mechanism (verbatim):** "RPE defects were also observed in heterozygous mutants, implying a gene-dosage effect." The authors also state that "the mutations did not affect the interaction" of CTNNA1 with VCL.
- **From the summary only (not verified verbatim):**
  - Family A had nine affected individuals. Overall, 14 affected and 12 unaffected people were included.
  - Ages: A-III:11 imaged at 36, B-II:1 at 62, C-II:1 at 33 and 23.
  - EOG and ERG in 11 affected subjects, with ISCEV-protocol EOG in 6.
  - The structural model is PDB 4IGG.
  - The summary says gnomAD/ExAC are not mentioned in the text. I did not see that part, so this is unverified.
  - Quotes such as "We propose that RPE shedding is an initial event leading to focal RPE thickening."

### Failures
- Detail lookup for PMID 33137351 via the EXT_ID URL: timed out twice ("No data for 30s"). Metadata came from the search results instead.
- Detail lookup for PMID 40455352 via the EXT_ID URL: timed out twice. Metadata came from the search results. Abstract not retrieved.

Sending either EXT_ID URL again is unlikely to help given the repeated timeouts, but a later retry could succeed.

I have the Tanner 2021 and Saksens 2016 full texts. One last fetch: the 2025 Doc Ophthalmol full text and the CTNNA1–FEVR abstract.

**Interpretation:** This report covers MONDO:0012162 (patterned macular dystrophy 2, OMIM:608970). The causal gene is **CTNNA1** (HGNC:2509), which encodes αE-catenin (α-catenin 1). The report does not cover CTNNA1-related diffuse gastric cancer (MONDO:0100256) or CTNNA1-related familial exudative vitreoretinopathy (FEVR). They come up only where they bear on genotype–phenotype or differential diagnosis.

**Retrieval limits:**
- PubMed, PMC HTML, OMIM, NCBI Gene, UniProt, HGNC REST and Orphanet pages were blocked by bot checks or the proxy.
- Primary data therefore come from Europe PMC (records and full-text XML) and EBI OLS4 (ontology IDs).
- Abstracts were not returned verbatim. Quotes below are taken from full-text XML (Saksens 2016, Tanner 2021, Alexis 2025) or from abstract snippets the tools returned.
- Claims I could not retrieve are marked as such.

---

## 1. Disease information

**Overview.** CTNNA1-related macular pattern dystrophy is a rare, autosomal dominant dystrophy of the macular retinal pigment epithelium (RPE). It is caused by heterozygous missense variants in CTNNA1. It belongs to the "pattern dystrophy" group and often looks like a butterfly-shaped pigment dystrophy.
- MONDO defines it as "Any patterned macular dystrophy in which the cause of the disease is a mutation in the CTNNA1 gene" (OLS4, MONDO:0012162).
- The gene–disease link was first shown by Saksens et al., "Mutations in CTNNA1 cause butterfly-shaped pigment dystrophy and perturbed retinal pigment epithelium integrity" (Nat Genet 2016;48:144–151; PMID 26691986; DOI 10.1038/ng.3474; PMC4787620).

**Identifiers** (OLS4 MONDO record unless noted):

| Resource | ID |
|---|---|
| MONDO | MONDO:0012162 (patterned macular dystrophy 2); parent group MONDO:0020381 (patterned macular dystrophy); related MONDO:0100466 (butterfly-shaped pigment dystrophy) |
| OMIM | 608970 |
| DOID | DOID:0060864 (patterned macular dystrophy 2; its definition cites heterozygous CTNNA1 on 5q31) |
| GARD | 0018238 |
| MedGen | 332348 |
| UMLS | C1837029 |
| Orphanet | No direct xref on the MONDO term. The umbrella entity is ORPHA:99001, "Butterfly-shaped pigment dystrophy" (OLS4 ORDO hit) |
| SNOMED CT | 725590001, "Butterfly-shaped pigmentary macular dystrophy" (umbrella) |
| MeSH | C536309, "Patterned dystrophy of retinal pigment epithelium" (supplementary concept, umbrella) |
| ICD-10/ICD-11 | Not retrieved. No disease-specific code is known to me from retrieved sources. |

**Synonyms:**
- From MONDO: macular dystrophy, patterned, type 2; patterned macular dystrophy type 2; CTNNA1 patterned macular dystrophy; MDPT2; patterned macular dystrophy caused by mutation in CTNNA1.
- From the literature: CTNNA1-associated macular pattern dystrophy (PMID 33137351); CTNNA1-associated retinal dystrophy (PMID 40455352); butterfly-shaped pigmentary macular dystrophy 2 (Arizona eye-disorders database, https://disorders.eyes.arizona.edu/category/alternate-names/butterfly-shaped-pigmentary-macular-dystrophy-2).

**Source of information.** All knowledge comes from family-based case series and case reports:
- 3 families in Saksens 2016
- 6 families / 11 patients in Tanner 2021
- 1 family / 3 patients in Alexis 2025
- 1 case in Upadhyaya 2024 (PMID 38573304; image report, no abstract retrieved)
- one large aggregated carrier dataset (Lobo 2026, PMID 40998418)

There are no EHR or registry studies.

---

## 2. Etiology

**Causal factors.** The disease is monogenic. It is caused by heterozygous germline missense variants in CTNNA1 that cluster in the middle (M) domain of αE-catenin.
- Saksens 2016 (full text): "four of the five variants affect amino acid residues (p.Glu307, p.Leu318, p.Ile431, p.Leu436) clustered in the middle of protein." The variants fall in "the proposed force-sensing module (domains D3–D4, amino acid residues 260–630)."
- Lobo et al. 2026 (Gut, PMID 40998418; 351 carrier families, >37,000 controls) found that macular dystrophy patterned-2 associated with **non-truncating** variants in the αE-catenin M-fragment. Truncating (loss-of-function) variants instead associate with hereditary diffuse gastric cancer (abstract, paraphrased by the retrieval tool).

**Genetic risk factors.** The only established risk factor is carrying a pathogenic CTNNA1 missense allele (see §4). No GWAS loci and no modifier genes have been identified.
- Tanner 2021 suggested that the one patient with more severe disease might reflect "the variant, age, or other modifiers." No modifier was identified (PMID 33137351).

**Environmental risk factors.** None reported. No data were retrieved.

**Protective factors (genetic or environmental).** None reported.

**Gene–environment interactions.** None reported.

---

## 3. Phenotypes

The phenotype is limited to the eye. Frequencies come from small series and are approximate.

| Phenotype | HPO term | Type | Onset / severity / course | Frequency and evidence |
|---|---|---|---|---|
| Macular pattern dystrophy, often butterfly-shaped pigment | HP:0007754 (Macular dystrophy); HP:0007963 (Abnormal fundus autofluorescence pattern; synonym "Pattern dystrophy of the retina") | Sign | Adult (median presentation 34 y, range 4–63); usually mild; slowly progressive | Defining feature in all reported cases (PMIDs 26691986, 33137351, 40455352) |
| Hyperautofluorescent macular lesions (stippled or linear) | HP:0030631 (Hyperautofluorescent macular lesion) | Imaging sign | — | Proband in Alexis 2025: "stippled and linear hyperautofluorescence resembling a butterfly-shaped pigment dystrophy" |
| Macular hyperpigmentation / radiating pigment lines | HP:0011509 (Macular hyperpigmentation) | Sign | — | Tanner family 2: "hyperpigmented lines radiating from the fovea" |
| RPE mottling, focal RPE thickening, elevated lesions | HP:0007814 (Retinal pigment epithelial mottling) | Sign | — | Saksens 2016 (human and tvrm5 mouse) |
| Subretinal hyperreflective deposits on OCT | HP:0031528 (Subretinal deposits) | Imaging sign | — | Alexis 2025 proband |
| Abnormal EOG (reduced light rise) | HP:0030454 (Abnormal electrooculogram) | Electrophysiology | — | Alexis 2025: Arden ratio "reduced to below 1.7 (normal range 1.7 to 4.3) in one or both eyes in all three patients." Tanner 2021: "a high incidence of generalized retinal pigment epithelium dysfunction." |
| Peripheral reticular pigmentation (annular zone) | HP:0007937 (Reticular pigmentary degeneration) | Sign | — | 3/3 in the p.(Leu318Ser) family (Alexis 2025). The authors call this a "unique peripheral retinal phenotype." Frequency in other genotypes is unknown. |
| Mild rod dysfunction on dark-adapted ERG | HP:0008323 (Abnormal light- and dark-adapted electroretinogram) is the nearest term; no DA-only term was looked up | Electrophysiology | — | Alexis 2025: delayed DA responses, "mild rod photoreceptor dysfunction." Tanner 2021, by contrast, reported "normal generalized rod and cone system function." |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Symptom | Usually mild (20/20–20/30). Rarely severe (20/80–20/200 by age 79) | Mild or absent symptoms in most. Tanner: visual symptoms "mild or absent" in all but one patient |
| Metamorphopsia (distortion) | HP:0012508 (Metamorphopsia) | Symptom | — | Tanner families 2 and 5 |
| Difficulty seeing in low light | No term looked up | Symptom | — | Tanner family 1 proband: "difficulty driving in low light levels" |
| Paracentral / central scotoma | HP:0000603 (Central scotoma) | Sign | Progressive over 2 y in one eye | Alexis 2025 proband (microperimetry) |
| Macular atrophy | HP:0007401 (Macular atrophy) | Late sign | Late, severe | 1/11 in Tanner (family 6: "marked macular atrophy bilaterally"). Alexis 2025 notes reports of "pigment epithelial detachment, subretinal fluid and extensive macular RPE atrophy" in other cases |
| Abnormal pattern ERG | HP:0030467 (Abnormal pattern electroretinogram) | Electrophysiology | — | Usually **normal**. Pattern ERG showed "preserved macular function" in all but one Tanner patient |
| Choroidal neovascularization | HP:0011506 (Choroidal neovascularization) | Complication | — | **Not reported** in the retrieved CTNNA1 sources. Listed only as a theoretical pattern-dystrophy complication; no evidence retrieved |

**Inheritance and onset terms:** HP:0000006 (Autosomal dominant inheritance); HP:0003581 (Adult onset); HP:0003829 (Typified by incomplete penetrance), possible only per Tanner; HP:0003828 (Variable expressivity).

**Quality of life.** No validated QoL or PROM data (e.g. EQ-5D, NEI-VFQ-25) were retrieved. Reported functional effects:
- difficulty driving in low light
- distortion
- in the rare atrophic case, loss of central vision severe enough to impair reading and driving. The last point is inferred from the acuity of 20/80–20/200.

---

## 4. Genetic / molecular information

**Causal gene.**
- **CTNNA1**, HGNC:2509 (OLS4 hgnc).
- Chromosome 5q31, per the DOID:0060864 definition.
- Gene OMIM 116805. I could not open this entry.
- Protein: αE-catenin, an adherens-junction protein that links the cadherin–β-catenin complex to F-actin.
- NCBI Gene and UniProt records could not be retrieved, so their IDs are not given.

**Reported variants:**

| Variant (NM_001903) | Protein | Source | Classification / notes |
|---|---|---|---|
| c.953T>C | p.(Leu318Ser) | Saksens 2016 family A; Alexis 2025 family | ClinVar: pathogenic. Alexis: likely pathogenic (ACMG/AMP). Franklin: VUS leaning likely pathogenic (as reported by Alexis 2025) |
| c.1293T>G | p.(Ile431Met) | Saksens 2016 family B (Dutch) | Reported causal |
| c.919G>A | p.(Glu307Lys) | Saksens 2016 family C (Belgian) | Reported causal |
| c.160C>T | p.(Arg54Cys) | Saksens 2016, Italian proband | Pathogenicity "unclear"; also present in the unaffected 64-year-old father |
| c.965C>T | p.(Ser322Leu) | Tanner 2021 families 1 and 3 | Novel in 2021 |
| c.1316C>T | p.(Ser439Phe) | Tanner 2021 families 2 and 4 | Novel |
| c.1294G>A | p.(Glu432Lys) | Tanner 2021 family 5 | Novel |
| c.973A>G | p.(Thr325Ala) | Tanner 2021 family 6 (severe phenotype) | Novel |

- **Variant class:** missense only. No truncating, splice or structural variants have been reported for this phenotype.
- **Allele frequency:** Tanner 2021: the variants "were absent in more than 60 000 probands in the gnomAD 2.1 database." Saksens 2016: a variant "was not found in 162 ethnically matched controls nor in the EVS database."
- **Origin:** germline, segregating as autosomal dominant. Somatic CTNNA1 variants occur in cancers, which is not relevant here.
- **Functional consequence:** probably a heterozygous change of function or dominant-negative effect rather than simple haploinsufficiency (inferred).
  - Truncating LoF alleles cause diffuse gastric cancer without reported macular disease (Lobo 2026, PMID 40998418).
  - Most missense variants behaved like wild type in a humanized *Drosophila* epithelial assay, whereas truncating variants failed to rescue (Lobo 2026, Eur J Hum Genet, PMID 41760782).
  - In vitro, M-domain mutants "promote cytokinesis failure and binucleation" (Wang 2025, J Cell Biol, PMID 39786338).
  - Saksens 2016 found the mutations "did not affect the interaction" with vinculin (VCL).
  - Saksens 2016 also saw "RPE defects … in heterozygous mutants, implying a gene-dosage effect" (tvrm5 mouse).
- **Allelic disorders of CTNNA1:**
  - FEVR: p.F72S, p.R376Cfs*27, p.P893L, via "overactivation of Norrin/β-catenin signaling" (Zhu 2021, J Clin Invest, PMID 33497368).
  - Hereditary diffuse gastric cancer: LoF alleles, moderate penetrance (PMID 40998418).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported (no CTD or epidemiological data retrieved). The condition is not infectious.

---

## 6. Mechanism / pathophysiology

**Causal chain.** Steps are human genetics unless marked as mouse, cell or inferred.

1. A heterozygous missense variant in the M-domain of CTNNA1 (force-sensing module, residues ~260–630) changes αE-catenin conformation. Structural mapping in Saksens 2016 supports this. The conformational consequence is **inferred**.
2. This leads to abnormal force-sensitive behaviour of αE-catenin at adherens junctions. Binding to vinculin is preserved (Saksens 2016). M-domain mutants alter conformation-sensitive partner binding, for example sequestering LZTS2 (MDCK cells, PMID 39786338).
3. The result branches:
   - **3a.** Reduced RPE intercellular adhesion leads to increased RPE cell shedding (tvrm5 mouse). Saksens et al. propose "that RPE shedding is an initial event leading to focal RPE thickening." This quote comes from a model-generated summary of the full text and was not verified verbatim.
   - **3b.** Cytokinesis failure leads to binucleated or multinucleated RPE cells. This was shown in tvrm5 RPE flatmounts and in MDCK M-domain mutants, which "promote cytokinesis failure and binucleation" (PMID 39786338).
4. Disrupted RPE monolayer integrity leads to:
   - focal RPE thickening, pigment migration ("ectopic pigmented cells") and elevated lesions (mouse and human)
   - the clinical picture of pattern pigment and hyperautofluorescence
5. Generalized RPE dysfunction results in a reduced EOG light rise and, in mice, reduced DC-ERG c-wave, fast oscillation and off-response, including in heterozygotes. Human EOG data: PMIDs 33137351 and 40455352.
6. Secondary photoreceptor involvement follows (**inferred as secondary**):
   - ellipsoid-zone disruption and subretinal deposits (human)
   - mild rod dysfunction (Alexis 2025)
   - ONL thinning in homozygous mice (about 9% at 1–3 months and about 15% at 12–14 months)
7. In a minority, this progresses to macular RPE atrophy, PED or subretinal fluid and central vision loss (Tanner family 6; Alexis 2025 literature summary).

**Separate branch, not this disease:** endothelial loss of αE-catenin overactivates Norrin/β-catenin signalling and causes FEVR (PMID 33497368). This shows that CTNNA1 phenotypes are allele- and tissue-specific.

**Checklist:**
- **Pathways:** cadherin–catenin adherens-junction mechanotransduction. Canonical Wnt/β-catenin is implicated only for FEVR, not MDPT2.
- **GO terms:**
  - GO:0005912 (adherens junction)
  - GO:0016342 (catenin complex)
  - GO:0098609 (cell-cell adhesion)
  - GO:0090136 (epithelial cell-cell adhesion)
  - GO:0034332 (adherens junction organization)
  - GO:0051015 (actin filament binding)
  - GO:0030036 (actin cytoskeleton organization)
  - GO:0000910 (cytokinesis)
  - GO:0035329 (hippo signaling): αE-catenin is linked to Hippo signalling generally, but no MDPT2 evidence was retrieved
- **Cells:**
  - CL:0002586 (retinal pigment epithelial cell), the primary cell type
  - CL:0000210 (photoreceptor cell), secondary
- **Protein structure:** variants were mapped on an X-ray structural model of human αE-catenin. The model summary named PDB 4IGG, which I did not verify.
- **Metabolic, immune and epigenetic mechanisms:** no evidence.
- **Omics, single-cell, spatial or CRISPR-screen data:** none specific to this disease retrieved.

---

## 7. Anatomical structures affected

- **Organ and system:**
  - UBERON:0000970 (eye)
  - UBERON:0000966 (retina)
  - Visual system only. No extraocular involvement has been reported in MDPT2 families.
- **Primary site:**
  - UBERON:0001782 (pigmented layer of retina), i.e. the RPE
  - UBERON:0000053 (macula lutea)
  - UBERON:0001786 (fovea centralis)
- **Secondary sites:**
  - UBERON:0001789 (outer nuclear layer of retina) (mouse ONL thinning; human ellipsoid-zone disruption)
  - the mid-peripheral retina (annular reticular pigmentation, temporal retinoschisis in one patient; PMID 40455352)
- **Cells:** CL:0002586 (retinal pigment epithelial cell); CL:0000210 (photoreceptor cell). Rods are implicated by the DA-ERG findings; no CL term for rods was looked up.
- **Subcellular:** GO:0005912 (adherens junction); GO:0016342 (catenin complex); the actin cytoskeleton.
- **Laterality:** bilateral, often asymmetric. Acuity can differ between eyes, e.g. 20/80 vs 20/200 (Tanner family 6).

---

## 8. Temporal development

- **Onset:**
  - Usually adult and insidious. In Tanner 2021, "Median age at presentation was 34 years (range, 4–63)."
  - Signs can be found in childhood (an affected 4-year-old). Asymptomatic carriers with fundus findings are often found through family screening.
- **Progression:**
  - Slow. Most patients keep near-normal acuity for years: "visual acuity of 20/25 or better throughout 2–4 years of follow-up" (Alexis 2025).
  - Over 18 years, one Tanner proband went from 20/17 to 20/60.
  - Severe atrophic progression is rare (1/11 in Tanner).
- **Stages:** no formal staging. A descriptive sequence is: subclinical EOG/NIR changes → pattern pigment → (rarely) RPE atrophy, PED or SRF.
  - Tanner noted that "Abnormalities, particularly in younger patients, seemed more evident on near-infrared reflectance than on autofluorescence."
- **Remission:** none; the disease is lifelong.
- **Critical periods:** none defined.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (heterozygous missense; HP:0000006).
- **Penetrance:** apparently high, but not formally determined.
  - Tanner: "unaffected individuals were not evaluated, precluding determination of segregation or penetrance." Skipped generations "could represent incomplete penetrance or simply absence of symptoms."
  - The p.(Arg54Cys) carrier father was unaffected.
- **Expressivity:** variable, even within one family. In the p.(Leu318Ser) family, the sister had a normal macula while her brother had a butterfly pattern (PMID 40455352).
- **Anticipation, mosaicism, consanguinity:** none reported. Tanner families were "nonconsanguineous."
- **Founder effects:** none established. p.(Ser322Leu) and p.(Ser439Phe) each occurred in two Tanner families; whether these share a haplotype was not assessed in the retrieved text.
- **Prevalence and incidence:** unknown. About 10–12 families have been published in total.
  - Lobo 2026 reports MDPT2 within a large CTNNA1 carrier dataset. I did not retrieve figures from it.
- **Geography:**
  - Netherlands and Belgium (Saksens)
  - Italy (variant of uncertain significance)
  - UK cohort (Tanner; Moorfields/UCL authorship)
  - Australia (Alexis; Chen FK)
  - India (Upadhyaya 2024)
- **Sex ratio:** in Tanner, 8 of 11 patients were female. This is too small a sample to infer any sex bias.
- **Carrier frequency:** pathogenic MDPT2 alleles were absent from gnomAD 2.1.

---

## 10. Diagnostics

- **Imaging:**
  - Multimodal imaging is central: colour or ultra-widefield fundus photography, fundus autofluorescence (NCIT:C162465, Fundus Autofluorescence Imaging), NIR reflectance, and optical coherence tomography (NCIT:C20828, Optical Coherence Tomography).
  - Tanner found NIR more sensitive than FAF in young patients.
  - Ultra-widefield imaging can show the peripheral reticular annulus (Alexis 2025).
- **Electrophysiology:**
  - Electrooculography (NCIT:C190539, Electrooculography) usually shows a reduced Arden ratio.
  - Full-field ERG is normal or shows mild DA delay.
  - Pattern ERG is usually normal.
  - mfERG and microperimetry are optional.
  - Alexis 2025: "Reduced EOG light-rise and peripheral reticular pigmentation should raise suspicion of" CTNNA1.
- **Lab tests, biomarkers, biopsy, omics:** none apply.
- **Genetic testing** (NCIT:C15709, Genetic Testing):
  - Inherited-retinal-disease gene panels or exome/genome sequencing that include CTNNA1.
  - Single-gene or familial-variant testing is used for cascade testing.
  - Karyotype, CMA, FISH, mtDNA and repeat-expansion testing are not indicated.
  - **Incidental-finding caution (inferred):** because CTNNA1 is also a diffuse-gastric-cancer gene, labs and counsellors must separate M-domain missense (MDPT2) from truncating alleles (cancer risk) (PMID 40998418).
  - Tanner reported that other genes were excluded as explanations for the phenotype.
- **Differential diagnosis** (distinguishing features are from general knowledge unless cited; specific pages were not retrieved):
  - PRPH2 pattern dystrophy (MONDO:0008210, patterned macular dystrophy 1; DOID:0060866 names PRPH2). Distinguishing it requires genetic testing.
  - Best vitelliform macular dystrophy. The Alexis proband was "referred with suspected Best's disease," and both conditions show a reduced EOG.
  - Other pattern dystrophies: MONDO:0014920 (patterned macular dystrophy 3); MONDO:0020383 (fundus pulverulentus).
  - Acquired mimics such as central serous chorioretinopathy and drug toxicity. Not sourced to CTNNA1 papers.
  - The Tanner observation that normal ERGs "made retinitis pigmentosa unlikely" is the only differential exclusion stated in a CTNNA1 source.
- **Screening:** no population or newborn screening. Cascade testing and fundus/EOG examination of first-degree relatives is reasonable (inferred).

---

## 11. Outcome / prognosis

- **Survival and mortality:** not affected. No systemic disease has been reported.
- **Visual prognosis:** generally good. Tanner: "Long-term visual prognosis is unknown," but most patients had 20/20–20/30 acuity.
  - A minority develop atrophy: the family 6 proband went from 20/125 and 20/30 to 20/80 and 20/200 by age 79.
- **Complications:**
  - macular atrophy (HP:0007401)
  - PED and subretinal fluid (cited by Alexis 2025 from other reports)
  - an early posterior subcapsular cataract in one patient, of uncertain relation
  - CNV not documented in the retrieved sources
- **Prognostic factors:** possibly age and the specific variant. p.(Thr325Ala) was seen in the severe case, but this is a single observation (Tanner). There are no biomarkers.
- **QoL instruments:** no data.

---

## 12. Treatment

- **No disease-specific pharmacological, gene, cell or RNA therapy exists.** No ClinicalTrials.gov entries for CTNNA1 macular dystrophy were found by my searches, though I did not query ClinicalTrials.gov directly.
- **Supportive care (inferred standard of care, not CTNNA1-specific evidence):**
  - periodic monitoring with OCT and FAF
  - low-vision rehabilitation if atrophy develops
  - genetic counselling (NCIT:C15240, Genetic Counseling)
- **If CNV ever arises:** intravitreal anti-VEGF would be the standard approach. This is inferred; no CTNNA1 case was retrieved. The nearest NCIT hit, NCIT:C93259 (VEGFR Tyrosine Kinase Inhibitor), is not the correct anti-VEGF antibody class, and no proper term was found.
- **Gene therapy considerations (inferred):** the probable dominant-negative or altered-function mechanism and the RPE-specific phenotype would favour allele-specific silencing over gene augmentation. No preclinical work was retrieved.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** none. Reproductive options (prenatal testing or PGT for a known familial variant) can be discussed in counselling. This is general practice, not a disease-specific guideline.
- **Secondary prevention:** cascade genotyping or phenotyping of relatives. Baseline EOG and NIR imaging may detect subclinical carriers (supported by Tanner's NIR observation).
- **Tertiary prevention:** monitoring for atrophy, PED or SRF.
- **Counselling:**
  - 50% recurrence risk to offspring under autosomal dominant inheritance.
  - Counsellors should consider whether the CTNNA1 allele type carries diffuse gastric cancer implications. Current data link HDGC risk mainly to truncating alleles and MDPT2 to non-truncating M-domain alleles (PMID 40998418).
- **Vaccines, public health and environmental measures:** not applicable.

---

## 14. Other species / natural disease

- No naturally occurring animal disease was found. OMIA was not retrieved.
- **Orthologue:** mouse *Ctnna1* (NM_009818), *Mus musculus* (NCBITaxon:10090). The Gene ID was not verified.
- The cadherin–catenin adherens-junction machinery is conserved, and a *Drosophila melanogaster* (NCBITaxon:7227) humanized α-catenin model exists (PMID 41760782).
- Not zoonotic.

---

## 15. Model organisms

**tvrm5 mouse.**
- Origin: ENU-induced (chemically induced) *Ctnna1* c.1307T>C; p.[Leu436Pro] (Saksens 2016).
- MGI lists patterned macular dystrophy 2 models Ctnna1^Tvrm5/+ and Ctnna1^Tvrm5/Ctnna1^Tvrm5 on C57BL/6J (MGI disease model table, https://www.informatics.jax.org/disease/modelTab/DOID:0060864; allele MGI:5689559 page).
- **Co-segregation:** the allele was "homozygous in 17 affected progeny, heterozygous in two unaffected progeny and absent from eight unaffected progeny."
- **Phenotype:**
  - fundus mottling and ring spots
  - ectopic pigmented cells
  - eosinophilic inclusions
  - multinucleate RPE
  - increased RPE shedding
  - reduced DC-ERG c-wave, fast oscillation and off-response in both heterozygotes and homozygotes
  - reduced a- and b-waves in homozygotes
  - ONL thinning (about 9% at 1–3 months, about 15% at 12–14 months)
- **Recapitulation:** good for RPE pigmentary lesions, focal thickening and RPE electrophysiological dysfunction, which parallel the reduced human EOG.
- **Limitations:**
  - The mouse lacks a macula.
  - The clear phenotype is in homozygotes, whereas human disease is heterozygous; heterozygous mice show only fine mottling (MGI).
  - The variant differs from known human alleles, though it lies in the same region as p.Ile431.

**Endothelial *Ctnna1* conditional knockout and compound F72S/deletion mice** model FEVR, not MDPT2 (PMID 33497368).

**In vitro and invertebrate models:**
- MDCK αE-catenin knockout/reconstitution with M-domain mutants: cytokinesis failure and binucleation (PMID 39786338). These are canine kidney cells, not RPE.
- Humanized *Drosophila* epithelial rescue assay for variant classification (PMID 41760782).
- No iPSC-RPE or organoid models were found.

**Resources:** MGI (tvrm5 alleles); JAX Translational Vision Research Models program (mouseion.jax.org records stfb2015/220 and stfb2016/22).

---

## Key references (retrieved this session)

- Saksens NTM, …, den Hollander AI. *Nat Genet* 2016;48(2):144–151. PMID 26691986. DOI 10.1038/ng.3474. PMC4787620.
- Tanner A, …, Mahroo OA. *Ophthalmology* 2021;128(6):952–955. PMID 33137351. DOI 10.1016/j.ophtha.2020.10.032. PMC8162661.
- Upadhyaya A, …, Takkar B. *Ophthalmol Retina* 2024;8(10):e33. PMID 38573304. DOI 10.1016/j.oret.2024.03.003. Content not retrieved.
- Alexis JA, Ramakrishnan P, …, Chen FK. *Doc Ophthalmol* 2025;151(3):239–246. PMID 40455352. DOI 10.1007/s10633-025-10027-0. PMC12568884.
- Wang Y, …, Gottardi CJ. *J Cell Biol* 2025;224(3):e202308124. PMID 39786338.
- Zhu X, …, Yang Z. *J Clin Invest* 2021;131(6):e139869. PMID 33497368 (CTNNA1-FEVR).
- Lobo S, …, Oliveira C. *Gut* 2026;75(5):872–885. PMID 40998418.
- Lobo S, …, Pereira PS. *Eur J Hum Genet* 2026;34(9):1364–1373. PMID 41760782.
- Ontology IDs: EBI OLS4 (https://www.ebi.ac.uk/ols4/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s10633-025-10027-0` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 10 |
| Terms whose name was checked | 39 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:2509` - called "CTNNA1", "OLS4 hgnc"
- `HP:0007401` - called "Macular atrophy", "macular atrophy"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:26691986` (2 mentions)
- `EXT_ID:38573304` (2 mentions)
- `EXT_ID:41760782` (2 mentions)
- `EXT_ID:40998418` (2 mentions)
- `III:11` (1 mention)
- `OMIM:608970` (1 mention)
- `DOID:0060864` (4 mentions), reported as "patterned macular dystrophy 2; its definition cites heterozygous CTNNA1 on 5q31"
- `ORPHA:99001` (1 mention)
- `DOID:0060866` (1 mention)
- `MGI:5689559` (1 mention)

51 of 62 terms resolved to a current term; the rest could not be looked up either way.