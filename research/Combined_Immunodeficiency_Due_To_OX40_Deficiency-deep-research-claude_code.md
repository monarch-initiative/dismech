---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:42:23.079464'
end_time: '2026-12-16T17:47:00.920609'
duration_seconds: 277.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Immunodeficiency Due to OX40 Deficiency
  mondo_id: MONDO:0014268
  category: Mendelian
  causal_genes: TNFRSF4
  omim_id: OMIM:615593
  synonyms: immunodeficiency type 16; combined immunodeficiency with childhood-onset
    Kaposi sarcoma; combined immunodeficiency with impaired immunity to HHV-8; combined
    immunodeficiency with impaired immunity to human herpes virus 8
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
  web_search_requests: 11
  num_turns: 19
  total_cost_usd: 0.9276773749999998
  session_id: 206903fa-46e8-438e-96f8-3baf995e6f9e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 84
  retrieval_calls: 82
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 7
  verified: 6
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.143
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23897980
  quotes_not_checkable: 1
  relevance_assessed: 6
  on_topic: 4
  unresolved_references:
  - DOI:10.1084/jem.20130592
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 43
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:431149
  - OMIM:615593
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Immunodeficiency Due to OX40 Deficiency
- **MONDO ID:** MONDO:0014268 (if available)
- **Causal gene(s):** TNFRSF4
- **OMIM:** OMIM:615593
- **Synonyms:** immunodeficiency type 16; combined immunodeficiency with childhood-onset Kaposi sarcoma; combined immunodeficiency with impaired immunity to HHV-8; combined immunodeficiency with impaired immunity to human herpes virus 8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Immunodeficiency Due to OX40 Deficiency** covering all of the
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

I'm collecting the primary sources now: the Byun 2013 discovery paper, OMIM/Orphanet, ClinVar, and the mouse OX40 knockout studies.

# Combined Immunodeficiency Due to OX40 Deficiency (IMD16): Research Report

**Scope.** This report covers MONDO:0014268 (combined immunodeficiency due to OX40 deficiency), OMIM 615593. It is caused by biallelic loss-of-function variants in **TNFRSF4**, HGNC:11918 (TNFRSF4), the gene that encodes OX40/CD134. This is not the same as other numbered "immunodeficiency" entries.

**Evidence base.** Only **one patient** has been published. Every human clinical statement below comes from that single case. Most sections therefore say that data are not available.

**Retrieval limits.** I could not do everything I planned:
- **OMIM:** omim.org returned HTTP 403, so OMIM content comes from NCBI MedGen and secondary aggregators.
- **PubMed:** I could not query PubMed directly. PMIDs were taken from pages that showed them: Byun 2013 = 23897980; Jackson 2016 = 26469702; Sahin 2010 = 20156905; Kopf 1999 = 10626892.
- **Discovery paper:** The Byun 2013 full text was readable through the Results section only. Items marked "(full-text summary, unverified)" came from a model summary of later sections and could not be checked against verbatim text.

---

## 1. Disease Information

**Overview.** IMD16 is an autosomal recessive inborn error of immunity. The discovery report describes "autosomal recessive OX40 deficiency in an otherwise healthy adult with childhood-onset classic KS" (Byun et al., J Exp Med 2013;210(9):1743–1759, DOI 10.1084/jem.20130592, PMID 23897980; [JEM](https://rupress.org/jem/article/210/9/1743/45719/Inherited-human-OX40-deficiency-underlying-classic); [Weill Cornell record, pubid 23897980](https://vivo.weill.cornell.edu/display/pubid23897980)).

MedGen carries OMIM's definition: "an autosomal recessive primary immunodeficiency associated with classic Kaposi sarcoma of childhood and poor T-cell recall immune responses due to complete functional OX40 deficiency" ([MedGen C3810053](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C3810053/index.html)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0014268 (combined immunodeficiency due to OX40 deficiency) | OLS4 |
| OMIM | 615593 (phenotype); 600315 (TNFRSF4 gene) | MedGen; [OMIM 600315](https://omim.org/entry/600315) |
| Orphanet | ORPHA:431149 | MedGen; [MGI disease page](https://www.informatics.jax.org/disease/OMIM:615593) |
| MedGen | C3810053 (UID 816383) | MedGen |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved. The general combined immunodeficiency codes would apply; not verified. | — |

**Synonyms:** immunodeficiency 16 (IMD16); OX40 deficiency; combined immunodeficiency with childhood-onset Kaposi sarcoma; combined immunodeficiency with impaired immunity to HHV-8 (MedGen; [MalaCards](https://www.malacards.org/card/immunodeficiency_16)).

**Data source type.** All knowledge comes from one deeply studied patient (case-level data), aggregated by OMIM, Orphanet and MedGen. The patient was first described as "case 3" in a Turkish childhood classic KS series (Sahin et al., Pediatrics 2010;125:e704–e708, PMID 20156905; [Pasteur record](https://research.pasteur.fr/en/b/9ex)).

**Gene–disease validity.** GenCC lists TNFRSF4 as **Limited** evidence for this disease (reported in one proband; reviewed January 2025) ([GenCC HGNC:11918](https://thegencc.org/genes/HGNC:11918)).

## 2. Etiology

- **Causal factors.** Two things are needed together:
  - **Genetic:** homozygous germline loss of function of TNFRSF4.
  - **Infectious:** infection with NCBITaxon:37296 (Human gammaherpesvirus 8), i.e. HHV-8/KSHV. Kaposi sarcoma is "an endothelial tumor caused by HHV-8" that develops in only a minority of infected people. The authors' working hypothesis was that "inborn errors of immunity to HHV-8 might underlie classic KS in childhood" (Byun 2013, PMID 23897980).
- **Genetic risk factors.** Biallelic TNFRSF4 loss-of-function variants, so far only p.Arg65Cys (Section 4).
  - The Byun methods estimated the frequency of biallelic loss-of-function genotypes in the population at about 9.5 × 10⁻⁸, citing C31R and T62M as the only public loss-of-function variants (full-text summary, unverified).
  - In the source cohort, the parents were first cousins (Sahin 2010, PMID 20156905).
- **Environmental risk factors.**
  - HHV-8 exposure is required. It is endemic in the Mediterranean basin, where classic KS of childhood clusters: "only 30 children living around or originating from the Mediterranean basin have been reported with classic KS since 1960" (Sahin 2010).
  - Age, sex and lifestyle factors: none known.
- **Protective factors.** None identified, genetic or environmental. Absence of HHV-8 infection would logically prevent KS (inferred).
- **Gene–environment interaction.** This is the central feature of the disease. The genotype appears to cause clinical disease mainly in the presence of HHV-8. The patient's parents and sibling were HHV-8 seropositive heterozygotes without KS (Byun 2013), which shows that one normal allele is enough. The authors conclude that OX40 "confers apparently selective protective immunity against HHV-8 infection in endothelial cells" (Byun 2013 abstract).

## 3. Phenotypes

All frequencies are n = 1 (1/1 patient) unless stated.

| Phenotype | Type | HPO term | Onset / course | Evidence |
|---|---|---|---|---|
| Classic Kaposi sarcoma, childhood onset; visceral and widespread skin lesions | Clinical sign / neoplasm | HP:0100726 (Kaposi's sarcoma); also HP:5210331 (Unusual HHV8 infection) | Diagnosed at 14 years; visceral lesions regressed with therapy, while skin lesions on arms and legs persisted (full-text summary, unverified) | Byun 2013 |
| Combined immunodeficiency (mild and selective) | Disease category | HP:0005387 (Combined immunodeficiency) | Lifelong | Byun 2013; MedGen |
| Low effector memory CD4⁺ T cells | Laboratory | HP:0025624 (Decreased effector memory CD4+ T cell proportion) | Observed at age 19 | Byun 2013 abstract: "low proportion of effector memory CD4+ T cells in the peripheral blood" |
| Impaired CD4⁺ T-cell recall responses (absent or weak IFN-γ/IL-10 to PPD, tetanus toxoid, CMV, VZV, HSV-1, EBV) | Laboratory | No exact HPO term found. The closest is HP:0031379 (Abnormal T cell proliferation), but recall-antigen proliferation was not specifically tested; OX40L-driven proliferation was absent | — | Byun 2013 abstract; detail from full-text summary, unverified |
| Low memory B cells (CD27⁺) with intact specific antibody responses | Laboratory | HP:0030374 (Decreased memory B cell proportion) | — | Byun 2013 abstract |
| Visceral leishmaniasis at 9 years, cured | Infection | HP:5210131 (Severe Leishmania infection); "visceral leishmaniasis" is an exact synonym | Childhood, self-limited after treatment | Byun 2013 Results (verbatim) |
| Splenomegaly, pancytopenia, Coombs-positive hemolytic anemia | Clinical / laboratory | HP:0001744 (Splenomegaly); HP:0001876 (Pancytopenia); HP:0001890 (Autoimmune hemolytic anemia) | Not described | Listed only in Orphanet/MedGen HPO annotations ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C3810053/index.html); [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12265)). I could not trace them to the primary paper; they may reflect the leishmaniasis episode. Treat with caution. |

**Notable absences.** The patient "remained otherwise healthy": there were no opportunistic or recurrent bacterial infections. Immunoglobulin levels were normal, and tetanus boosting raised specific IgG (Byun 2013; detail from full-text summary, unverified).

**Quality of life.** No formal measures (EQ-5D, SF-36) exist. The main burden is chronic, disfiguring skin KS on the limbs and the toxicity of chemotherapy (inferred).

**Other HPO terms:** HP:0000007 (Autosomal recessive inheritance); HP:0011463 (Childhood onset).

## 4. Genetic / Molecular Information

- **Gene.** TNFRSF4 is HGNC:11918 (TNFRSF4), also called OX40 or CD134. It is at chromosome 1p36.33, NCBI Gene 7293, OMIM *600315 (MedGen).
  - Its ligand is TNFSF4 (OX40L/CD252), HGNC:11934 (TNFSF4).
- **Pathogenic variant**

| Field | Detail |
|---|---|
| Name | NM_003327.4(TNFRSF4):c.193C>T, p.(Arg65Cys); rs587777075 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_003327.4%28TNFRSF4%29%3Ac.193C%3ET%20%28p.Arg65Cys%29); [GeneBe](https://genebe.net/variant/hg38/rs587777075)) |
| Location | Exon 2, in the first of four extracellular cysteine-rich domains (CRD1) |
| Type | Missense; germline; homozygous |
| Origin | Turkish consanguineous kindred. Parents and two siblings were heterozygous. |
| Absent from | 185 Turkish controls and 973 HGDP-CEPH individuals |
| In silico | Predicted damaging by PolyPhen-2 and SIFT |
| ClinVar | **Pathogenic** — one literature-only submission from 2013, no assertion criteria |
| GeneBe | Uncertain significance (automated ACMG) |
| gnomAD | About 2 × 10⁻⁵ |
| Effect | **Loss of function** (null for ligand binding); not dominant negative, since heterozygotes were normal |

- **Functional evidence (in vitro).** "The mutant OX40 protein was poorly expressed on the cell surface and failed to bind OX40L, resulting in complete functional OX40 deficiency" (Byun 2013 abstract). Further points from the full-text summary (unverified):
  - Most of the mutant protein was an immature, about 35 kDa, endoglycosidase H–sensitive intracellular form.
  - There was no unfolded protein response.
  - OX40L binding was abolished in patient T cells and reduced 16-fold in transfected Jurkat cells.
  - OX40L-dependent proliferation was absent, while proliferation to anti-CD3 and PHA was normal.
  - An R65A substitution behaved normally, which implicates an aberrant extra cysteine.
- **Other variants.** Other ClinVar entries for this condition (e.g. p.Ile165Thr, p.Ala217Thr) are VUS, benign or conflicting ([ClinVar RCV000694602](https://www.ncbi.nlm.nih.gov/clinvar/RCV000694602/); [RCV000899635](https://www.ncbi.nlm.nih.gov/clinvar/RCV000899635/)).
- **Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities. A rare OXA1L missense variant in the patient was judged non-contributory (full-text summary, unverified).

## 5. Environmental Information

- **Infectious agent:** NCBITaxon:37296 (Human gammaherpesvirus 8). This is the necessary trigger. HHV-8 viremia was undetectable in the patient's blood cells (full-text summary, unverified).
- **Other infections:** NCBITaxon:5661 (Leishmania donovani complex) caused visceral leishmaniasis. The exact Leishmania species was not reported.
- **Serologies** (full-text summary, unverified): EBV, CMV, HSV and VZV IgG-positive, without disease from these viruses.
- **Toxins, lifestyle, occupational exposures:** no data, and none are expected to be relevant.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Homozygous TNFRSF4 c.193C>T (p.Arg65Cys) introduces an unpaired cysteine into CRD1. This **leads to** abnormal disulfide pairing and impaired glycosylation and maturation: an immature 35 kDa form accumulates (shown in vitro).
2. Defective maturation **results in** low surface OX40 on activated T cells, and the mutant protein cannot bind OX40L. Together these make OX40 **completely non-functional** (shown in patient cells and cell lines).
3. Loss of OX40–OX40L signalling **removes** a late costimulatory survival signal for activated CD4⁺ T cells.
   - In mice, OX40 promotes Bcl-xL and Bcl-2 expression and is essential for long-term survival of CD4 T cells (Rogers et al., Immunity 2001;15:445–455; DOI 10.1016/S1074-7613(01)00191-1; PMID not retrieved).
   - In the patient this step is *inferred*: it was not directly measured.
4. Poor survival and accumulation of antigen-experienced CD4⁺ T cells **leads to** a reduced effector memory CD4⁺ T-cell pool, fewer Tregs and CXCR3⁺ (Th1) cells, and weak recall responses. A milder CD8⁺ effector memory deficit and fewer memory B cells follow downstream (shown in the patient).
5. **Branch:**
   - **(a) Most pathogens:** humoral immunity, CD8⁺ T cells and innate immunity largely compensate, so the patient stays clinically healthy apart from leishmaniasis. This matches mice (step 6).
   - **(b) HHV-8:** endothelial cells infected with HHV-8 are not contained. The authors propose that OX40L on endothelium is needed for OX40⁺ CD4⁺ T cells to give protective immunity at those sites.
     - OX40L "was abundantly expressed in KS lesions" (Byun 2013 abstract).
     - It is expressed on lymphatic and blood endothelial cells, and it was lower in LANA⁺ (HHV-8-infected) cells (full-text summary, unverified).
     - That OX40 acts *specifically* at endothelial sites is a hypothesis, not proven.
6. Uncontrolled latent and lytic HHV-8 in endothelial and spindle cells **results in** Kaposi sarcoma at age 14, in skin (limbs) and viscera.

The mouse work in step 5a fits the human picture. In OX40⁻/⁻ mice, "CD4+ T cell proliferation and the number of IFN-gamma-producing CD4+ T cells were reduced," while germinal centres, antibody responses and CTL responses to LCMV and influenza were preserved (Kopf et al., Immunity 1999;11:699–708, PMID 10626892).

**Annotations**

- **Pathways and processes (GO):**
  - GO:0005031 (tumor necrosis factor receptor activity)
  - GO:0033209 (tumor necrosis factor-mediated signaling pathway)
  - GO:0031295 (T cell costimulation)
  - GO:0043379 (memory T cell differentiation)
  - GO:0043382 (positive regulation of memory T cell differentiation)
  - GO:0043066 (negative regulation of apoptotic process)
  - GO:0043123 (positive regulation of canonical NF-kappaB signal transduction). The NF-κB link comes from general OX40 biology and was not measured in the patient.
- **Cell types (CL):**
  - CL:0000624 (CD4-positive, alpha-beta T cell)
  - CL:0000897 (CD4-positive, alpha-beta memory T cell)
  - CL:0000905 (effector memory CD4-positive, alpha-beta T cell)
  - CL:0000625 (CD8-positive, alpha-beta T cell)
  - CL:0000815 (regulatory T cell)
  - CL:0000787 (memory B cell)
  - CL:0000115 (endothelial cell)
  - CL:0000071 (blood vessel endothelial cell)
  - CL:0002138 (endothelial cell of lymphatic vessel)
- **Protein dysfunction:** misfolding or maturation defect leading to receptor loss of function. Not a metabolic disorder; no metabolic changes are reported.
- **Not available:** transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data specific to this disease.

## 7. Anatomical Structures Affected

- **Primary:**
  - Skin: UBERON:0002097 (skin of body), with lesions on UBERON:0002102 (forelimb) and UBERON:0002103 (hindlimb), i.e. arms and legs. Distribution appeared bilateral and widespread (full-text summary, unverified).
  - Viscera: the specific organs were not retrieved.
- **Immune system:** UBERON:0000178 (blood), where the T- and B-memory deficits were measured, and UBERON:0000029 (lymph node). UBERON:0002106 (spleen) is involved only according to the HPO annotations.
- **Subcellular:** GO:0005886 (plasma membrane) and GO:0009986 (cell surface), where mutant OX40 is deficient. Immature protein is retained intracellularly, consistent with the ER/Golgi (inferred from endoH sensitivity).

## 8. Temporal Development

- **Onset:** Visceral leishmaniasis at 9 years; KS diagnosed at 14 years (Byun 2013). The immune defect is presumably congenital (inferred).
- **Course:** KS partially responded to therapy: visceral lesions regressed, but skin lesions remained at age 19 (full-text summary, unverified).
  - The Jackson review table lists the TNFRSF4 patient's outcome as "complete remission," which conflicts with the full-text summary. Later follow-up may explain the difference (Jackson et al., Pediatr Blood Cancer 2016;63:392–397, PMID 26469702; [PMC4984265](https://pmc.ncbi.nlm.nih.gov/articles/PMC4984265)).
- **Duration:** lifelong genotype; KS appears to be treatable.
- **Critical period:** childhood and adolescence after HHV-8 infection (inferred).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** fewer than 1 in 1,000,000. One reported patient, with no newer cases found in searches up to 2025. OMIM states one patient has been reported.
- **Penetrance:** unknown. KS likely requires HHV-8 infection.
- **Carriers:** heterozygous carriers are clinically and functionally normal. Anticipation and mosaicism: not applicable or unknown.
- **Consanguinity:** first-cousin parents.
- **Population:** Turkish. The variant's geography matches the Mediterranean area where HHV-8 is endemic. No founder effect has been established.
- **Sex ratio:** not assessable (1 female).

## 10. Diagnostics

- **Immunophenotyping:**
  - Low CD4⁺ effector memory, Treg and CXCR3⁺ subsets.
  - Low CD27⁺ memory B cells.
  - Normal immunoglobulins and normal vaccine responses.
- **Functional tests:**
  - Surface OX40 staining on PHA- or anti-CD3-activated T cells.
  - OX40L-Fc binding assay.
  - OX40L-costimulated proliferation.
  - Recall-antigen cytokine responses.
- **Virology:** HHV-8 serology (anti-LANA/lytic); HHV-8 PCR.
- **Biopsy:** KS histology with LANA (HHV-8) immunohistochemistry.
- **Genetic testing:**
  - Whole-exome sequencing plus linkage identified the variant in the index case.
  - Inborn-error-of-immunity panels or WES are appropriate. A TNFRSF4 single-gene test applies in known families.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis** (other monogenic causes of childhood classic KS, per Jackson 2016, PMID 26469702):
  - WAS (X-linked)
  - IFNGR1 deficiency (AR; fatal progression)
  - STIM1 deficiency (AR; fatal)
  - Acquired causes: HIV infection (epidemic KS) and iatrogenic immunosuppression
- **Clinical criteria:** none standardized. Screening: no newborn screening, and TREC levels would be expected to be normal (inferred).

## 11. Outcome / Prognosis

- **Survival:** the single patient was alive at 19 years of age.
- **Morbidity:** mainly KS and its treatment.
- **No data:** survival statistics, quality-of-life data and prognostic biomarkers.

## 12. Treatment

- **What the patient received** (full-text summary, unverified):
  - NCIT:C225 (Recombinant Interferon Alfa)
  - NCIT:C930 (Vinblastine), CHEBI:748218 (vinblastine)
  - NCIT:C491 (Etoposide), CHEBI:4911 (etoposide)
  - NCIT:C1555 (Pegylated Liposomal Doxorubicin Hydrochloride), CHEBI:28748 (doxorubicin)
  - Together these fall under NCIT:C15632 (Chemotherapy).
  - Response: partial (visceral lesions regressed).
- **Not reported:** hematopoietic stem cell transplantation, NCIT:C15431 (Hematopoietic Cell Transplantation). It is theoretically curative but has not been reported, and the mild phenotype may not justify it.
- **Gene therapy, trials, pharmacogenomics:** none.
- **Caution (inferred):** OX40 agonist antibodies being developed in oncology would not work in this patient, because the receptor cannot bind its ligand.

## 13. Prevention

- **No vaccine** exists for HHV-8.
- **Possible measures (inferred):** genetic counselling and cascade testing in consanguineous families; carrier testing; prenatal or preimplantation diagnosis.
- **Surveillance (inferred):** HHV-8 serology and skin surveillance in genotype-positive relatives.
- **No guidelines** exist.

## 14. Other Species

- **Naturally occurring disease:** none found.
- **Orthologs:** mouse Tnfrsf4. The NCBI Gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Ox40⁻/⁻ knockout** in NCBITaxon:10090 (Mus musculus) (Kopf 1999, PMID 10626892):
  - CD4⁺ proliferation and IFN-γ⁺ CD4⁺ cells are reduced, and fewer CD4⁺ T cells reach the lungs in influenza.
  - B-cell responses, germinal centres and CTL responses are normal.
  - The Byun discussion reportedly notes that the patient's immunology "largely overlaps" with OX40-deficient mice, and that these mice fail to clear chronic LCMV clone 13 (full-text summary, unverified).
- **OX40-deficient T-cell survival:** OX40-deficient T cells cannot maintain Bcl-xL/Bcl-2 and die by apoptosis after expansion (Rogers 2001, Immunity 15:445–455).
- **Ox40l⁻/⁻ mice:** antigen-presenting cell defects (Chen et al., Immunity 1999;11:689–698).
- **Limitation:** mice are not naturally infected by HHV-8, so the KS phenotype cannot be modelled. Murine gammaherpesvirus-68 would be a possible surrogate (inferred).
- **Resources:** MGI lists OMIM:615593 ([MGI](https://www.informatics.jax.org/disease/OMIM:615593)).

---

## Key References

- Byun M, et al. Inherited human OX40 deficiency underlying classic Kaposi sarcoma of childhood. *J Exp Med* 2013;210:1743–59. PMID 23897980. https://rupress.org/jem/article/210/9/1743/45719
- Sahin G, et al. Classic Kaposi sarcoma in 3 unrelated Turkish children born to consanguineous kindreds. *Pediatrics* 2010;125:e704–8. PMID 20156905.
- Jackson CC, et al. Kaposi Sarcoma of Childhood: Inborn or Acquired Immunodeficiency to Oncogenic HHV-8. *Pediatr Blood Cancer* 2016;63:392–7. PMID 26469702. https://pmc.ncbi.nlm.nih.gov/articles/PMC4984265
- Kopf M, et al. OX40-deficient mice are defective in Th cell proliferation but are competent in generating B cell and CTL responses after virus infection. *Immunity* 1999;11:699–708. PMID 10626892.
- Rogers PR, et al. OX40 promotes Bcl-xL and Bcl-2 expression and is essential for long-term survival of CD4 T cells. *Immunity* 2001;15:445–55. DOI 10.1016/S1074-7613(01)00191-1.
- Databases: GenCC https://thegencc.org/genes/HGNC:11918; ClinVar Miner (p.Arg65Cys); MedGen C3810053; MalaCards https://www.malacards.org/card/immunodeficiency_16

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 6 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1084/jem.20130592` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:23897980`: "inborn errors of immunity to HHV-8 might underlie classic KS in childhood"
  - closest text in source: "We hypothesized that inborn errors of immunity to HHV-8 might underlie the exceedingly rare development of classic KS in childhood"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1084/jem.20130592`: "autosomal recessive OX40 deficiency in an otherwise healthy adult with childhood-onset classic KS"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 44 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:5661` (1 mention) - the report calls it "Leishmania donovani complex"; NCBITaxon calls it **Leishmania donovani**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:431149` (1 mention), reported as "Orphanet"
- `OMIM:615593` (4 mentions)

49 of 53 terms resolved to a current term; the rest could not be looked up either way.