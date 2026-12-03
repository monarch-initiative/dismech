---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T23:01:42.213531'
end_time: '2026-12-02T23:07:28.501820'
duration_seconds: 346.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SLC25A42-Related Mitochondrial Encephalomyopathy
  mondo_id: MONDO:0032736
  category: Mendelian
  causal_genes: SLC25A42
  omim_id: OMIM:618416
  synonyms: not recorded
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
  web_search_requests: 8
  num_turns: 17
  total_cost_usd: 1.0033577599999999
  session_id: 295ad0d6-f80f-481e-8247-130aa5b59d45
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 38
  retrieval_calls: 36
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 18
  verified: 17
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.056
  quotes_checked: 8
  quotes_valid: 8
  quotes_not_checkable: 1
  relevance_assessed: 17
  on_topic: 9
  unresolved_references:
  - DOI:10.1111/cge.70021
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 5
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0032736
    reported_labels:
    - MONDO
    ontology_label: metabolic crises, recurrent, with variable encephalomyopathic
      features and neurologic regression
  - term_id: CHEBI:7916
    reported_labels:
    - unverified
    ontology_label: pantothenic acid
  labels_variant: 7
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SLC25A42-Related Mitochondrial Encephalomyopathy
- **MONDO ID:** MONDO:0032736 (if available)
- **Causal gene(s):** SLC25A42
- **OMIM:** OMIM:618416
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SLC25A42-Related Mitochondrial Encephalomyopathy** covering all of the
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


## Output

I'm pulling full abstracts for the key SLC25A42 papers from Europe PMC, because the PMC and PubMed pages are blocked.

# SLC25A42-related mitochondrial encephalomyopathy (MONDO:0032736; OMIM:618416): research report

**How this report was built:** I read the 2016 index paper (Shamseldin et al.) in full. I read the full text of Aldosary 2021 and Heckmann 2024 through the Europe PMC API, though the later part of each came back only as a machine summary. For the other papers (Almannai 2018, Iuso 2019, Fiermonte 2009, Alatawi 2025/26, Liu 2025) I had only titles, metadata and abstract fragments. OMIM, Orphanet and the PubMed article pages were blocked. Anything marked **[unverified]** was not retrieved in this session and should be checked before it goes into the database. Because of copyright limits, quotations are short excerpts, not full abstracts.

---

## 1. Disease information

**Overview.** This is an autosomal recessive mitochondrial disorder caused by biallelic variants in **SLC25A42**, the inner mitochondrial membrane carrier that brings coenzyme A (CoA) into mitochondria. In the first patient, SLC25A42 was described as importing "Coenzyme A into the mitochondrial matrix" (Shamseldin et al., Hum Genet 2016; PMID 26541337; https://pmc.ncbi.nlm.nih.gov/articles/PMC4900140/).

Severity varies greatly:
- Some people have only lactic acidosis without symptoms.
- Some have myopathy, with weakness, fatigue and dysarthria.
- Others have recurrent metabolic or encephalopathic crises after fever, with dystonia, damage to the putamen, developmental regression and epilepsy (Almannai et al., Clin Genet 2018; PMID 29327420).
- The 2025/26 review concluded the disorder is "associated with extremely variable severity" (Alatawi et al., Clin Genet 2026;109:77–85; PMID 40631575; DOI 10.1111/cge.70021).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0032736 | given in the request |
| OMIM phenotype | 618416 | given in the request |
| OMIM title | "Metabolic crises, recurrent, with variable encephalomyopathic features and neurologic regression" (MECREN) | a search snippet only; omim.org returned 403 |
| OMIM gene | 610823 | [unverified], 403 |
| Orphanet | — | no ORPHA code found |
| ICD-10 | E88.4 (mitochondrial metabolism disorders) | generic code, [unverified] |
| ICD-11 | 5C53.2 | generic code, [unverified] |
| MeSH | "Mitochondrial Encephalomyopathies" (D017237) | generic heading, [unverified] |

**Synonyms used in the literature:**
- SLC25A42-associated mitochondrial encephalomyopathy (PMID 29327420; PMID 34258143)
- SLC25A42-related mitochondrial disorder (PMID 40631575)
- SLC25A42-associated disorders (PMID 39512436)
- Mitochondrial myopathy due to SLC25A42 mutation (PMID 26541337)
- Metabolic crises, recurrent, with variable encephalomyopathic features and neurologic regression (MECREN; OMIM, snippet only)

**Source of evidence.** All knowledge comes from published case reports and case series (individual patients). There are no registries or electronic health record cohorts.

## 2. Etiology

- **Cause.** Germline biallelic loss-of-function (or hypomorphic) variants in SLC25A42. These cause a shortage of CoA inside mitochondria and so impair oxidative metabolism (PMID 39512436; PMID 40925986).
- **Genetic risk factors:**
  - Parental consanguinity: first cousins, second cousins, or the same tribe in Aldosary 2021 (PMID 34258143).
  - Arab, especially Saudi, ancestry, through the founder variant c.871A>G (p.Asn291Asp). Of the first 15 reported people, "14 of them were of Saudi origin and share the same founder variant" (Aldosary et al., JIMD Rep 2021;60:75–87; PMID 34258143; PMC8260478).
- **Triggers (environmental modifiers).** Febrile infections repeatedly set off decompensation:
  - The German patient fell into a comatose metabolic crisis on day 5 of a febrile upper airway infection (Iuso et al., JIMD Rep 2019;44:1–7; PMID 29923093).
  - In Heckmann 2024, Case 1 deteriorated after a bronchopulmonary infection at 6 months and died at 7 years after a febrile illness (41.4 °C) with lactate 13.5 mmol/L. Case 2 became symptomatic after a febrile infection at age 11 (PMID 39512436).
- **Protective factors.** None are established.
  - Pantothenic acid (vitamin B5, the precursor of CoA) raised CoA in patient fibroblasts and was linked to clinical stabilization in one patient (PMID 39512436). This is a candidate protective or therapeutic factor, not a proven one.
  - No protective genetic variants are known.
- **Gene-environment interaction.**
  - Infection or fever raises energy and CoA demand. In a CoA-limited mitochondrion this unmasks the defect. The idea is supported by Seahorse data showing normal basal but reduced maximal respiration, worst on palmitate (PMID 39512436).
  - Heckmann et al. raised the possibility that differences in gut microbiome contribute to variability between siblings, citing Drosophila data. This is a hypothesis.
  - No entries were found in the Comparative Toxicogenomics Database (CTD) or GxE databases.

## 3. Phenotypes

The pooled cohort is about 47 people:
- 24 people from 16 families reported before the 2025 review;
- 23 more from 19 families in Alatawi 2025/26 (PMID 40631575).

I could not obtain the review's pooled frequency table. The frequencies below come from the series I could read: Aldosary (n=6), Heckmann (n=3), Shamseldin (n=1) and Iuso (n=1).

| Phenotype | HPO (suggested) | Type | Onset / course | Frequency / evidence |
|---|---|---|---|---|
| Lactic acidosis / raised lactate | HP:0003128 Lactic acidosis; HP:0002151 Increased serum lactate | Lab | Infancy onward; episodic, worse with fever | Near-universal. Index patient 4.2–8.7 mmol/L (PMID 26541337). Heckmann up to 13.5 mmol/L (PMID 39512436). Asymptomatic lactic acidosis is part of the range (PMID 29327420) |
| Infantile hypotonia | HP:0008947 | Sign | Infancy | 6/6 in Aldosary (PMID 34258143). Mild hypotonia in Iuso (PMID 29923093) |
| Dystonia / dystonic posturing | HP:0001332 | Sign | Infancy to childhood; can be disabling | 6/6 in Aldosary. Dystonic-ataxic movements and choreoathetosis in Heckmann (PMID 39512436) |
| Choreoathetosis, orolingual dyskinesia | HP:0001266; HP:0002310 Orofacial dyskinesia | Sign | Infancy | Heckmann Case 3 |
| Developmental (motor and speech) delay | HP:0001263; HP:0000750 | Sign | Infancy | Severe speech delay in 5/6 (Aldosary). Motor delay in index patient (sat at 24 months, walked at 3 years) |
| Developmental regression after normal early development | HP:0002376 | Sign | 6–14 months, often after illness | 3/6 (Aldosary). Heckmann Case 1 |
| Acute encephalopathy / metabolic crisis | HP:0006846 Acute encephalopathy; HP:0001942 Metabolic acidosis | Episodic | Neonatal to adolescence | 3/6 (Aldosary). Iuso (coma on day 5) |
| Seizures / epilepsy | HP:0001250 | Sign | Childhood | Present in severe cases (PMID 29327420; Iuso title "epileptic encephalopathy"). In Aldosary only 1–2/6, and that count comes from the machine summary [unverified] |
| Myopathy, proximal weakness, exercise intolerance, fatigue | HP:0003198; HP:0003701; HP:0003546; HP:0012378 | Symptom/sign | Index patient from age 3 | Index patient: "frequent falling and fatigue after walking," mild proximal weakness (4/5), facial weakness (PMID 26541337) |
| Dysarthria | HP:0001260 | Sign | Childhood | Index patient. Speech disorder in Heckmann Case 3 |
| Feeding or swallowing difficulty | HP:0011968; HP:0002015 | Sign | Infancy | 4–5/6 (one fed by nasogastric tube) in Aldosary. Heckmann Cases 2–3 |
| Growth failure | HP:0001510 | Sign | Childhood | Weight or height below the 3rd centile in 5/6 (Aldosary) |
| Rhabdomyolysis, high CK | HP:0003201; HP:0003236 | Lab | During crisis | Iuso: CK 12,000 U/L |
| Hypoglycemia | HP:0001943 | Lab | During crisis | Iuso: 30 mg/dL |
| Hyperammonemia | HP:0001987 | Lab | During crisis | Iuso: 300 µmol/L |
| Ketonuria | HP:0002919 | Lab | Episodic | Heckmann Cases 1–2 |
| Bilateral putaminal T2/FLAIR hyperintensity | HP:0012751 Abnormal basal ganglia MRI signal intensity [ID unverified] | Imaging | Can develop between scans | All 4 Aldosary families. Heckmann Cases 1 and 3 (normal at 1 year, abnormal at 11 years) |
| Ragged-red fibers, COX-deficient fibers | HP:0003200; HP:0003688 [unverified] | Biopsy | — | Index patient (PMID 26541337) |
| Behavioral disorder (impulsivity, aggression) | HP:0000708 | Behavioral | Childhood | Iuso patient |
| Scoliosis, myopia | HP:0002650; HP:0000545 | Sign | Adolescence | Index patient |
| Multi-organ failure, DIC, cerebral edema (fatal) | HP:0002098 [check]; HP:0005521 | Complication | Crisis | Heckmann Case 1 |

- **Not involved:** vision and hearing were normal in 6/6 in Aldosary 2021. Echocardiography was normal in the index patient and in Heckmann Case 2.
- **Quality of life:** No EQ-5D, SF-36 or other formal measurements exist. From the case reports:
  - wheelchair dependence and never speaking (Heckmann Case 1);
  - needing a full-time school integration worker, with IQ 88 (Heckmann Case 3);
  - "life altering dystonia" that led to deep brain stimulation (PMID 34258143);
  - chronic fatigue that limits activity (PMID 26541337).

## 4. Genetic and molecular information

**Gene.** SLC25A42 (solute carrier family 25 member 42), on chromosome 19p13.11 [unverified].
- HGNC ID: HGNC:28380 [unverified].
- OMIM gene: 610823 [unverified].
- Reference transcript: NM_178526 (PMIDs 26541337, 34258143, 39512436).
- The gene was first catalogued among "Fourteen novel human members of mitochondrial solute carrier family 25 (SLC25) widely expressed in the central nervous system" (Haitina et al., Genomics 2006; PMID 16949250).

**Reported pathogenic variants** (all germline, biallelic):

| Variant (NM_178526) | Type | Zygosity / population | Evidence |
|---|---|---|---|
| c.871A>G, p.Asn291Asp | Missense at a conserved residue (PolyPhen 1, SIFT 0, CADD 29.4); absent from ExAC and about 700 in-house exomes | Homozygous; Arab/Saudi **founder** | PMID 26541337; 29327420; 34258143; 40631575 |
| c.380+2T>A | Canonical splice donor | Homozygous; German | PMID 29923093 |
| c.523_526del (4-bp deletion, p.Ile175Alafs*8 as cited by Heckmann) | Frameshift; reduced protein | Homozygous; Saudi | PMID 34258143. The notation differs within the paper (c.522_524delCATC in the table, c.523_526delCATC in the Methods), so check the original |
| c.395G>A, p.Trp132* | Nonsense | Compound heterozygous with c.682G>A; German siblings | PMID 39512436 |
| c.682G>A, p.Glu228Lys | Missense; gnomAD 4/124,370 alleles (~0.003%) | Same siblings; RT-PCR showed no exon skipping | PMID 39512436 |
| Further variants in 23 new people | Not retrieved | — | PMID 40631575 |

- **Classification:** ClinVar classifications were not retrieved. All variants are presumed loss-of-function or hypomorphic.
- **Functional consequence:** loss of function.
  - Lower SLC25A42 protein (deletion patient).
  - Lower total CoA in patient fibroblasts (PMIDs 29923093, 39512436).
  - The p.Asn291Asp RNA could not rescue zebrafish morphants (PMID 26541337).
- **Not reported or not applicable:** modifier genes, epigenetic findings, chromosomal abnormalities. The gene appears in an autozygome confirmation study (Maddirevula et al., Genet Med 2019; PMID 30237576).
- **Carrier frequency:** not established. No gnomAD carrier frequency for the founder allele was retrieved.

## 5. Environmental information

- **Infection and fever** are the main documented triggers of decompensation (PMIDs 29923093, 39512436).
- **Toxins, lifestyle factors, infectious causes:** none known.
- **CTD:** no relevant entries found.

## 6. Mechanism and pathophysiology

**Causal chain:**
1. Biallelic SLC25A42 variants **lead to** loss or reduction of the inner-membrane CoA carrier (protein shown to be reduced in the deletion patient, PMID 34258143).
2. Loss of the carrier **results in** less CoA import into the matrix. SLC25A42 exchanges CoA for intramitochondrial (deoxy)adenine nucleotides and adenosine 3′,5′-diphosphate (PAP) (Fiermonte et al., J Biol Chem 2009;284:18152–9; PMID 19429682). Most CoA is made in the cytosol, and SLC25A42 and SLC25A16 import free CoA to support the TCA cycle and fatty-acid oxidation (Liu et al., Nat Metab 2025;7:1871–1888; PMID 40925986). Total fibroblast CoA is mildly reduced (PMIDs 29923093, 39512436).
3. Low matrix CoA **leads to** reduced flux through CoA-dependent reactions:
   - pyruvate dehydrogenase (PDH) to acetyl-CoA;
   - α-ketoglutarate dehydrogenase to succinyl-CoA;
   - β-oxidation.

   Each of these is *inferred* for this disease. Patient cells show reduced maximal respiration, especially on palmitate (PMID 39512436). PDH activity in one patient's fibroblasts was reportedly normal (Aldosary, machine summary only [unverified]).
4. Reduced TCA cycle and β-oxidation flux **results in** less NADH/FADH₂ supply. Patient cells show lower oxygen consumption and ATP production (PMID 34258143), and muscle ATP production was 15% of the lowest control in Heckmann Case 1. Respiratory chain enzyme activities are inconsistent across samples, ranging from multiple deficiencies to normal, which suggests a substrate-supply defect rather than a primary OXPHOS defect.
5. **Branch A (systemic):** pyruvate builds up and NADH/NAD⁺ shifts, which **leads to** lactic acidosis, ketonuria and, in crisis, hypoglycemia, hyperammonemia and rhabdomyolysis (PMID 29923093). Fever or infection raises demand beyond capacity, which **leads to** episodic decompensation.
6. **Branch B (skeletal muscle):** chronic energy shortfall **leads to** mitochondrial proliferation, ragged-red and COX-deficient fibers, weakness and fatigue (PMID 26541337). In zebrafish morphants, muscle disorganization and swollen mitochondria with fragmented inner membranes are seen (PMID 26541337, model organism).
7. **Branch C (brain):** energy failure in the high-demand putamen and basal ganglia **leads to** bilateral putaminal lesions, dystonia, choreoathetosis, regression and seizures (PMIDs 34258143, 39512436). The selective vulnerability of the putamen is *inferred*, by analogy with Leigh-like disorders.

**Supporting details:**
- **Pathways:** Reactome / GO "coenzyme A transmembrane transport", TCA cycle, fatty acid β-oxidation, pyruvate metabolism.
- **GO terms (suggested; IDs [unverified]):**
  - GO:0015880 coenzyme A transport
  - GO:0015228 coenzyme A transmembrane transporter activity
  - GO:0006099 tricarboxylic acid cycle
  - GO:0006635 fatty acid beta-oxidation
  - GO:0006119 oxidative phosphorylation
  - GO:0005743 mitochondrial inner membrane
- **Cell types:** skeletal muscle fiber (CL:0008002), medium spiny neuron of the striatum (CL:1001474), fibroblast (CL:0000057; studied in vitro).
- **Not reported:** immune involvement (beyond infection as a trigger), epigenetic changes, transcriptomic or single-cell data.
- **Metabolomics:** the pan-chain acyl-CoA profiling method (PMID 40925986) is the relevant platform, but it has not been applied to patient cells.

## 7. Anatomical structures affected

- **Organs and systems:**
  - Primary: skeletal muscle (UBERON:0001134) and brain, especially the putamen (UBERON:0001874) and caudate tail (part of UBERON:0001873).
  - Secondary, during crisis: liver (transaminases up to 6,525 U/L) and multi-organ failure (PMID 39512436).
  - Body systems: nervous, muscular, metabolic.
- **Laterality:** basal ganglia lesions are bilateral and symmetric, typically posterior or posterolateral putamen (PMID 34258143).
- **Subcellular:** mitochondrial inner membrane (GO:0005743) and mitochondrial matrix (GO:0005759).

## 8. Temporal development

- **Onset:**
  - Neonatal: day-5 crisis (PMID 29923093).
  - Infancy, most often: 6–14 months in Aldosary (PMID 34258143).
  - Early childhood: myopathy at 3 years (PMID 26541337).
  - Adolescence: age 11 (Heckmann Case 2).
  - Never: asymptomatic lactic acidosis (PMID 29327420).
- **Course:** chronic, with episodic decompensations during febrile illness, sometimes followed by stepwise regression. Myopathic forms have been described as non-progressive (PMID 26541337). Some patients improve slowly (Heckmann Case 3 sat at 3 years, ran at 4–5 years and spoke in sentences at 8 years). Putaminal lesions can appear between scans.
- **Critical periods:** infancy and febrile illnesses. These are the windows for preventive management (inferred).
- **Staging and remission:** no formal staging. No spontaneous remission beyond lactate returning to normal after an episode.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Parents are heterozygous carriers (PMIDs 26541337, 39512436).
- **Penetrance and expressivity:** penetrance of a clinical phenotype appears incomplete, since asymptomatic homozygotes have lactic acidosis only (PMID 29327420). Expressivity is highly variable, including between siblings with the same genotype (PMIDs 39512436, 40631575).
- **Not reported:** anticipation, germline mosaicism.
- **Population:**
  - Strong Arab/Saudi founder effect for p.Asn291Asp. Most people in the 2025 review are "of Arab descent" (PMID 40631575).
  - Outside Arabia: two German families (PMIDs 29923093, 39512436).
  - A Lebanese neuromuscular cohort (PMID 34602496) came up in searches for SLC25A42, but I did not confirm a case there.
- **Prevalence and incidence:** unknown. About 47 people have been reported (PMID 40631575). No sex bias is evident (both sexes in Aldosary and Heckmann).

## 10. Diagnostics

- **Laboratory tests:**
  - Blood lactate (raised, may be intermittent).
  - Urine lactate/creatinine ratio (up to 55.6 in Heckmann Case 3).
  - Blood gases (metabolic acidosis).
  - CK, glucose and ammonia during a crisis.
  - Urine ketones.
  - Plasma acylcarnitines and urine organic acids: findings not well documented.
- **Imaging:** brain MRI showing bilateral symmetric putaminal T2/FLAIR hyperintensity, sometimes with atrophy. An early scan may be normal, so repeat imaging is useful (PMIDs 34258143, 39512436).
- **Muscle biopsy:**
  - Ragged-red fibers, subsarcolemmal mitochondrial accumulation, COX-deficient fibers (PMID 26541337).
  - Reduced ATP production or substrate oxidation in fresh muscle; variable respiratory chain enzyme deficiency (PMID 39512436).
- **Functional tests in fibroblasts:** total CoA, Seahorse oxygen consumption rate (maximal respiration on palmitate), SLC25A42 western blot.
- **Genetic testing:** exome or genome sequencing is the route used in every reported case (PMIDs 26541337, 29923093, 39512436).
  - Mitochondrial or nuclear-gene panels that include SLC25A42.
  - Targeted testing for c.871A>G in people of Arab ancestry.
  - mtDNA testing is useful only to exclude other causes.
  - Chromosomal microarray, karyotype, FISH and repeat-expansion testing are not relevant.
- **When to suspect it:** Aldosary et al. advise considering SLC25A42 in patients with "unexplained motor and speech delay, recurrent encephalopathy with metabolic acidosis, intermittent or persistent dystonia, lactic acidosis, basal ganglia lesions and, especially, of Arab ethnicity" (PMID 34258143).
- **Differential diagnosis (from general knowledge, not sourced in this session):**
  - Leigh syndrome from other genes (e.g., SURF1, PDHA1, ECHS1, HIBCH);
  - pantothenate kinase-associated neurodegeneration (PANK2) and COASY disorders (CoA-pathway disorders with basal ganglia involvement but iron deposition);
  - SLC25A19 (thiamine pyrophosphate carrier) bilateral striatal necrosis;
  - organic acidemias (glutaric aciduria type 1);
  - fatty acid oxidation disorders.
- **Screening:** no newborn screening. Cascade or carrier testing is feasible in families and founder populations.

## 11. Outcome and prognosis

- **Mortality:** death is documented — Heckmann Case 1 died at 7 years of multi-organ failure and brain edema during a febrile crisis (PMID 39512436). Many others survive into adolescence or adulthood (ages 21 and 21 in Aldosary). No survival statistics exist.
- **Morbidity:** dystonia, wheelchair dependence, absent or limited speech, feeding problems, growth failure. Some people have near-normal lives: the index patient was attending school at 16, and Heckmann Case 2 reportedly "lives an almost normal life" (machine summary).
- **Prognostic factors:** early-infantile onset with crises and regression appears more severe (inferred). Genotype does not predict outcome, since the founder variant spans the whole range (PMID 29327420). There are no prognostic biomarkers.

## 12. Treatment

**There is no approved disease-specific therapy.**

- **Pantothenic acid (vitamin B5; CHEBI:46905 / CHEBI:7916 [unverified])**
  - 500 µM raised CoA in patient fibroblasts in vitro (PMID 39512436).
  - Given orally in one patient, it was linked to "clinical stabilization." Dose reportedly 250 mg twice daily; lactate fell and cramps stopped (machine summary [unverified]).
  - There was no reversal of the phenotype. Evidence level: a single patient.
  - NCIT: "Pantothenic Acid" [verify code].
- **Mitochondrial supplements:** carnitine, coenzyme Q10, B vitamins, vitamin C (Heckmann Case 1, during crisis), plus biotin, thiamine and riboflavin. No clear benefit was reported (Aldosary, machine summary [unverified]).
  - NCIT: "Levocarnitine", "Ubidecarenone", "Thiamine" [verify codes].
- **Crisis management:** fluids or glucose, bicarbonate for acidosis, antipyretics, treating infection (PMID 39512436). Avoiding long fasting and starting early sick-day management are inferred from general mitochondrial care.
- **Deep brain stimulation:** bilateral globus pallidus internus DBS in one patient improved dystonia (machine summary). The authors recommend DBS for "life altering dystonia" (PMID 34258143).
  - NCIT: "Deep Brain Stimulation" [verify code].
- **Supportive care:** physiotherapy, occupational and speech therapy, feeding support or a nasogastric tube, antiseizure medication.
- **Not available:** gene, cell or RNA therapies. No ClinicalTrials.gov entries were found. Pharmacogenomic data are not available.

## 13. Prevention

- **Primary prevention:** genetic counseling (25% recurrence risk for carrier parents), carrier testing in families and consanguineous founder populations, prenatal or preimplantation genetic testing once the familial variants are known.
- **Secondary prevention:** early genetic diagnosis in infants with unexplained lactic acidosis or dystonia. No population screening.
- **Tertiary prevention:**
  - Sick-day emergency protocols during fever.
  - Vaccination to reduce febrile infections (inferred).
  - Possibly pantothenic acid (experimental).
- **Vaccines and public-health measures:** not applicable.

## 14. Other species and natural disease

- **Orthologs:**
  - Mouse *Slc25a42*: NCBI Gene 73095, annotated by inference to the mitochondrial inner membrane and CoA biosynthesis (https://ncbi.nlm.nih.gov/gene/73095).
  - Zebrafish *slc25a42* (ZFIN ZDB-PUB-151107-3).
  - The Drosophila mitochondrial dephospho-CoA transporter (PMID 27836698).
  - Plant mitochondrial CoA transporters in maize and Arabidopsis (PMID 23590975). The CoA carrier function is evolutionarily conserved.
- **Natural disease:** none found in OMIA. Not zoonotic.

## 15. Model organisms

- **Zebrafish (*Danio rerio*, NCBI Taxon 7955):**
  - Translation-blocking and splice-blocking morpholino knockdowns caused dorsal curvature, bent tails, hypotonia and motor defects.
  - Hatching rate fell from 89.9% to 8.1%. Human wild-type RNA rescued it (70.5%), but N291D RNA did not (13.3%).
  - Electron microscopy showed swollen mitochondria with fragmented inner membranes.
  - The model recapitulates the myopathy.
  - Limitations: transient knockdown, no brain or basal ganglia phenotype studied, no CoA measurements (PMID 26541337).
- **Cell models:**
  - Patient fibroblasts (PMIDs 29923093, 34258143, 39512436).
  - Engineered SLC25A42/SLC25A16 knockout human cell lines (PMID 40925986).
  - Recombinant protein in proteoliposomes for transport assays (PMID 19429682).
- **Mouse:** no published knockout phenotype was found (the IMPC/MGI records were not checked in detail).

---

## Key references (PMIDs)

- **26541337:** Shamseldin et al., Hum Genet 2016. First patient; zebrafish model.
- **29327420:** Almannai et al., Clin Genet 2018. 12 founder-variant cases; phenotype spectrum.
- **29923093:** Iuso et al., JIMD Rep 2019. Splice variant; metabolic crisis; CoA in fibroblasts.
- **34258143:** Aldosary et al., JIMD Rep 2021. 6 Saudi patients; deletion; cell bioenergetics; DBS.
- **39512436:** Heckmann et al., JIMD Rep 2024. Compound heterozygous siblings; pantothenic acid. Correction published 2025 (PMID 39936003).
- **40631575:** Alatawi et al., Clin Genet 2026. 23 new cases; literature review.
- **19429682:** Fiermonte et al., J Biol Chem 2009. Transport function.
- **40925986:** Liu et al., Nat Metab 2025. SLC25A42/SLC25A16 import CoA.
- **16949250:** Haitina et al., Genomics 2006. Gene identification.
- **30237576:** Maddirevula et al., Genet Med 2019. Autozygome confirmation of candidate genes, including SLC25A42.

Sources used: https://pmc.ncbi.nlm.nih.gov/articles/PMC4900140/ · https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8260478/fullTextXML · https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11540568/fullTextXML · https://pubmed.ncbi.nlm.nih.gov/40631575/ · https://onlinelibrary.wiley.com/doi/10.1111/cge.70021 · https://doaj.org/article/ced1ad9d333f46d5ab7a3cd2c977283d · https://doaj.org/article/48917f01742c4d66a01fabd9bebcdbd0 · https://push-zb.helmholtz-munich.de/deliver.php?id=23843 · https://zendy.io/title/10.1111/cge.13210 · https://zfin.org/ZDB-PUB-151107-3 · https://ncbi.nlm.nih.gov/gene/73095 · https://pubmed.ncbi.nlm.nih.gov/?term=SLC25A42

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 17 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/cge.70021` (3 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1111/cge.70021`: "associated with extremely variable severity"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 14 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032736` (2 mentions) - the report calls it "MONDO"; MONDO calls it **metabolic crises, recurrent, with variable encephalomyopathic features and neurologic regression**
- `CHEBI:7916` (1 mention) - the report calls it "unverified"; CHEBI calls it **pantothenic acid**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008947` (1 mention) - the report calls it "Infantile hypotonia"; HP calls it **Floppy infant**, and lists "Infantile hypotonia" among its other names
- `HP:0002376` (1 mention) - the report calls it "Developmental regression after normal early development"; HP calls it **Developmental regression**
- `HP:0001250` (1 mention) - the report calls it "Seizures / epilepsy"; HP calls it **Seizure**, and lists "Seizures" among its other names
- `HP:0000708` (1 mention) - the report calls it "Behavioral disorder (impulsivity, aggression)"; HP calls it **Atypical behavior**, and lists "Behavioral disorders" among its other names
- `GO:0005743` (2 mentions) - the report calls it "Subcellular:** mitochondrial inner membrane"; GO calls it **mitochondrial inner membrane**
- `CL:0008002` (1 mention) - the report calls it "Cell types:** skeletal muscle fiber"; CL calls it **skeletal muscle fiber**
- `UBERON:0001134` (1 mention) - the report calls it "Primary: skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001332` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001263` (1 mention)
- `HP:0000750` (1 mention)
- `HP:0002376` (1 mention)
- `HP:0001942` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.