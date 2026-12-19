---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:05:24.536041'
end_time: '2026-12-04T01:08:31.107772'
duration_seconds: 186.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 18
  mondo_id: MONDO:0032932
  category: Mendelian
  causal_genes: SLC25A21
  omim_id: OMIM:618811
  synonyms: MTDPS18; mitochondrial oxodicarboxylate carrier deficiency; SLC25A21 deficiency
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
  web_search_requests: 14
  num_turns: 21
  total_cost_usd: 0.942511635
  session_id: 21d8dc1f-30c0-48e1-9773-a9f6c3998e01
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 3
citation_count: 30
reference_validation:
  total_references: 10
  verified: 6
  not_found: 0
  unverifiable: 4
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:29517768
  quotes_not_checkable: 6
  relevance_assessed: 6
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 35
  not_found: 0
  obsolete: 2
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0032932
    reported_labels:
    - MONDO
    ontology_label: mitochondrial DNA depletion syndrome 18
  - term_id: DOID:0070449
    reported_labels:
    - shown on the OMIM search-result page
    ontology_label: mitochondrial DNA depletion syndrome 18
  labels_variant: 2
  obsolete_terms:
  - term_id: GO:0006554
    ontology_label: obsolete lysine catabolic process
    replaced_by: GO:0019477
  - term_id: GO:0000002
    ontology_label: obsolete mitochondrial genome maintenance
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  service_unreachable: 3
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 18
- **MONDO ID:** MONDO:0032932 (if available)
- **Causal gene(s):** SLC25A21
- **OMIM:** OMIM:618811
- **Synonyms:** MTDPS18; mitochondrial oxodicarboxylate carrier deficiency; SLC25A21 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 18** covering all of the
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

I'm collecting the primary sources now: the 2018 Genetics in Medicine paper, its PubMed record and the OMIM entries.

Fetching the source pages is blocked by the network proxy, so I'm collecting the details through targeted searches instead.

**Interpretation:** This report covers MONDO:0032932 / OMIM 618811, **mitochondrial DNA depletion syndrome 18 (MTDPS18)**. It is caused by recessive loss of function of **SLC25A21**, the gene for the mitochondrial oxodicarboxylate carrier (ODC). It should not be confused with other numbered mitochondrial DNA depletion syndromes, or with DHTKD1-related 2-aminoadipic/2-oxoadipic aciduria (OMIM 204750).

**How the sources were read:** The direct page fetcher could not reach PubMed, PMC, OMIM, Nature or CORE; the requests were refused or blocked by a browser check. Every finding below therefore comes from web-search excerpts of those sources, mainly the Boczonadi et al. 2018 paper (PMID 29517768, PMC6004311). Quotes are given only where the excerpt reproduced the source text, and details I could not retrieve are marked "not retrieved".

---

## 1. Disease Information

**Overview.** MTDPS18 is "an autosomal recessive mitochondrial disorder characterized by early-onset progressive weakness and atrophy of the distal limb muscles, loss of ambulation, and atrophy of the intrinsic hand muscles with clawed hands. Muscle biopsy shows mitochondrial respiratory chain deficiencies involving complexes I and IV, associated with mtDNA depletion" (OMIM 618811 summary text, reproduced in [Abcam's SLC25A21 page](https://www.abcam.com/en-us/targets/slc25a21/7358) and [OMIM 618811](https://https.ncbi.nlm.nih.gov/omim/618811)). Disease-causing variants are in **SLC25A21** (HGNC symbol; OMIM gene *607571), which encodes the mitochondrial 2-oxodicarboxylate carrier.

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0032932 | [MedGen C5394140](https://https.ncbi.nlm.nih.gov/medgen/C5394140) |
| OMIM (phenotype) | 618811 | [OMIM](https://https.ncbi.nlm.nih.gov/omim/618811) |
| OMIM (gene) | 607571 (SLC25A21) | [OMIM 607571](https://omim.org/entry/607571) |
| MedGen | C5394140 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/C5394140) |
| DOID | DOID:0070449 (shown on the OMIM search-result page) | [OMIM 618811](https://https.ncbi.nlm.nih.gov/omim/618811) |
| MGI disease page | OMIM:618811 | [MGI](https://informatics.jax.org/disease/OMIM:618811) |
| Orphanet | No MTDPS18-specific ORPHA code was retrieved. The parent term "mitochondrial DNA depletion syndrome" is ORPHA:35698 / MONDO:0018158, as reported in search results; do not merge the two. | — |
| ICD-10 / ICD-11 / MeSH | No specific codes were retrieved. Inferred, not verified: E88.4x (mitochondrial metabolism disorders, ICD-10-CM) and MeSH "Mitochondrial Diseases" would be the likely parent mappings. | — |

**OMIM inconsistency:** Search excerpts of OMIM 618811 show internal inconsistencies. The text refers to "MTDPS17" in one place, and the gene is given at 14q11 in one place and 14q13.3 in another. The MTDPS18 name and the SLC25A21 link are consistent across sources. Fiermonte et al. 2001 originally mapped the gene to 14q11.2; the current hg38 position of the patient variant is chr14:36,684,834, which lies in 14q13 ([GeneBe](https://genebe.net/variant/hg38/14-36684834-T-C)).

**Synonyms:** MTDPS18; mitochondrial oxodicarboxylate carrier deficiency; SLC25A21 deficiency; "SLC25A21 (ODC) deficiency" ([Palmieri et al. 2020, Biomolecules, PMC7226361](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7226361/)).

**Type of data:** Disease-level knowledge comes almost entirely from a **single published patient** (case-report data), aggregated in OMIM and MedGen. OMIM states that one such patient has been reported.

---

## 2. Etiology

- **Cause:** Germline, homozygous loss-of-function variants in SLC25A21. The only published variant is c.695A>G, p.(Lys232Arg). Transport assays showed that "the mutation renders SLC25A21 dysfunctional and, consequently, 2-oxoadipate cannot be imported into the mitochondrial matrix" (Boczonadi et al. 2018, PMID [29517768](https://pubmed.ncbi.nlm.nih.gov/29517768/); [PMC6004311](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004311)).
- **Genetic risk factors:** Biallelic SLC25A21 variants. **Parental consanguinity** is the main contextual risk factor: the index patient was born to consanguineous Pakistani parents ([Nature/GIM](https://www.nature.com/articles/gim2017251); [OMIM 607571](https://www.ncbi.nlm.nih.gov/omim/607571)).
- **Modifier genes:** None known. TK2, RRM2B and POLG were screened in the patient and showed no candidate pathogenic variants ([PMC6004311](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004311/)).
- **Environmental risk factors, protective factors and gene–environment interactions:** None reported. Dietary lysine and tryptophan load could plausibly modulate how much 2-oxoadipate and quinolinic acid accumulate, but this is **inferred and untested**.
- **Protective variants:** None reported.

---

## 3. Phenotypes

Evidence base: **n = 1**, a woman evaluated at 19 years. Frequencies therefore cannot be estimated (1/1).

| Phenotype | Type | Suggested HPO | Onset / course | Evidence |
|---|---|---|---|---|
| Distal muscle weakness in hands and feet | Sign | HP:0002460 Distal muscle weakness | Early onset, progressive | "Distal muscle weakness and atrophy in both hands and feet," with proximal strength preserved ([GIM 2018](https://www.nature.com/articles/gim2017251)) |
| Distal limb muscle atrophy | Sign | HP:0003693 Distal amyotrophy | Progressive | OMIM summary |
| Atrophy of intrinsic hand muscles | Sign | HP:0009130 Hand muscle atrophy | Progressive | OMIM summary |
| Clawed hands | Physical sign | HP:0001218 Clawed hands (in recent HPO versions this may be an alias of a related term) | Progressive | OMIM summary |
| Loss of ambulation | Functional | HP:0002505 Progressive inability to walk | Later course | OMIM summary. I could not confirm from the case report that the patient uses a wheelchair. |
| Spinal muscular atrophy-like (lower motor neuron) phenotype; neurogenic muscle | Sign / histology | HP:0007373 Motor neuron atrophy (approximate); HP:0003202 Skeletal muscle atrophy | — | "developed spinal muscular atrophy and mitochondrial myopathy" (abstract) |
| Mitochondrial myopathy | Histology | HP:0003737 Mitochondrial myopathy | Biopsy at 8 years | Abstract |
| COX-deficient muscle fibres | Lab / histology | HP:0003688 Cytochrome C oxidase-negative muscle fibers | Age 8 | "numerous cytochrome c oxidase (COX) deficient fibres" ([PMC6004311](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004311/)) |
| Neurogenic pattern on biopsy: grouping of small, mostly type I fibres; increased adipose tissue | Histology | HP:0003223 Decreased muscle fiber size (or a "neurogenic changes" term); HP:0012224 Fiber-type grouping (verify the ID) | Age 8 | PMC6004311 |
| mtDNA depletion in muscle (<10% of age-matched controls) | Lab | HP:0003689 Mitochondrial DNA depletion (verify) | — | "significant decrease in quantitative mtDNA levels (<10% of aged-matched controls)" (PMC6004311) |
| Complex I and IV deficiency | Lab | HP:0011923 Decreased activity of mitochondrial complex I; HP:0008347 Decreased activity of mitochondrial complex IV | — | OMIM summary |
| Raised 2-oxoadipate, pipecolic acid and quinolinic acid in serum and urine | Lab | HP:0003112 Abnormal circulating amino acid concentration (no specific HPO term; consider a new-term request) | — | Targeted metabolomics (abstract) |

**Quality of life:** No validated QoL measures (EQ-5D, SF-36) have been reported. Distal hand weakness with clawing and loss of ambulation imply significant limits on fine motor function and mobility; this is inferred.

**Not reported:** cardiac, ophthalmologic, hearing, cognitive and hepatic involvement, and lactate or CK values (not retrieved).

---

## 4. Genetic / Molecular Information

**Gene:** SLC25A21. The HGNC ID was not retrieved; it is listed in HGNC as SLC25A21. NCBI Gene ID 89874 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/?term=89874)); UniProt Q9BQT8 ([DrugBank polypeptide Q9BQT8](https://go.drugbank.com/polypeptides/Q9BQT8)); OMIM *607571. The protein is a member of the mitochondrial carrier (SLC25) family in the inner mitochondrial membrane.

**Protein function (Fiermonte et al. 2001, *J Biol Chem* 276:8225–30, doi:10.1074/jbc.M009607200; PMID not retrieved)** ([summary](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........ac0a35868372c74ca4d122d10fc65fc1); [Wikipedia](https://en.wikipedia.org/wiki/Mitochondrial_2-oxodicarboxylate_carrier)):
- "Both the human and yeast ODCs catalyzed the transport of the oxodicarboxylates 2-oxoadipate and 2-oxoglutarate by a counter-exchange mechanism."
- "Adipate, glutarate, and to a lesser extent, pimelate, 2-oxopimelate, 2-aminoadipate, oxaloacetate, and citrate were also transported by the human ODC."
- The gene is expressed in all tissues examined.
- The authors proposed that ODC defects could cause 2-oxoadipate acidemia.

**Pathogenic variant**

| Field | Value |
|---|---|
| HGVS | NM_030631.4(SLC25A21):c.695A>G, p.(Lys232Arg); exon 8 of 10 (MANE) |
| Genomic | chr14:36684834 T>C (hg38) |
| Type | Missense. The authors call it a conservative substitution that nonetheless abolishes transport. |
| Zygosity / origin | Homozygous, germline. Segregation: only the affected patient was homozygous among the tested relatives (both parents and an unaffected sister). |
| ClinVar | VariationID 827876, "Pathogenic", no assertion criteria (0 stars) ([GeneBe](https://genebe.net/variant/hg38/14-36684834-T-C)) |
| gnomAD | About 2.74×10⁻⁶ (about 4 alleles out of 1,461,832), no homozygotes; South Asian exome frequency about 3.3×10⁻⁵, per GeneBe (not verified directly in gnomAD) |
| UniProt variant | VAR_083870 ([Expasy](https://web.expasy.org/variant_pages/VAR_083870.html)) |
| Functional consequence | Loss of function: no 2-oxoadipate transport in reconstituted proteoliposomes. SLC25A21 protein is also reduced in patient fibroblasts on immunoblot. |
| ACMG interpretation (my assessment) | Likely Pathogenic to Pathogenic. PS3 (functional), PM2 (rare), PP1 limited (segregation), PP4 (metabolite profile). |

- **Gene–disease validity:** Rated "Limited" with AR inheritance (shown on the GeneBe gene page, [GeneBe SLC25A21](https://genebe.net/gene/hg38/SLC25A21)).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. No contiguous-gene deletions involving SLC25A21 have been described in connection with MTDPS18. The neighbouring gene **PAX9** lies 3′ of the mouse Slc25a21 locus (relevant to the mouse models in §15).

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been described. Not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic SLC25A21 c.695A>G (p.Lys232Arg)** → **leads to** a carrier protein that cannot transport its substrates, with reduced protein in fibroblasts (demonstrated: proteoliposome transport assays and immunoblot; PMID 29517768).
2. Loss of ODC transport → **results in** failure to import **2-oxoadipate** (and, inferred from the substrate range, 2-aminoadipate) from the cytosol into the mitochondrial matrix. There, 2-oxoadipate would normally be oxidatively decarboxylated to glutaryl-CoA (by the DHTKD1-containing complex; [PMC3516599](https://pmc.ncbi.nlm.nih.gov/articles/PMC3516599)).
3. Blocked mitochondrial step in **lysine, hydroxylysine and tryptophan catabolism** → **leads to** accumulation of upstream intermediates. This was predicted by MitoCore flux modelling: "impaired transport of oxodicarboxylate disrupts the pathways of lysine and tryptophan degradation" (PMC6004311).
   - **3a. Lysine branch:** pipecolic acid accumulation (demonstrated in serum and urine).
   - **3b. Tryptophan/kynurenine branch:** **quinolinic acid** accumulation (demonstrated in serum and urine). Quinolinic acid is a known NMDA-receptor excitotoxin; this pharmacological property is general knowledge, not shown in this study.
   - **3c.** 2-oxoadipate accumulates (demonstrated).
4. Raised 2-oxoadipate and quinolinic acid → **result in** loss of OXPHOS complexes and apoptosis in **neuronal** cells. In SH-SY5Y cells, 5 µM 2-oxoadipate plus 50 µM quinolinic acid for 4 days produced "significantly reduced levels affecting all five OXPHOS complexes" and induced apoptosis; fibroblasts were not affected (demonstrated in vitro; PMC6004311).
5. Mitochondrial dysfunction → **associated with** mtDNA depletion (<10% in muscle) and complex I/IV deficiency. **How a carrier defect causes mtDNA loss is not established**; it may be secondary to metabolite toxicity or altered matrix 2-oxoglutarate/nucleotide homeostasis (inferred).
6. Selective vulnerability of motor neurons, which are more sensitive than fibroblasts → **leads to** lower motor neuron degeneration. This is inferred from the neurogenic biopsy and the SMA-like phenotype.
7. → **Branch A:** denervation atrophy, i.e. fibre-type grouping and distal amyotrophy. **Branch B:** a primary mitochondrial myopathy with COX-deficient fibres.
8. → Clinical result: progressive distal weakness, clawed hands and loss of ambulation.

### Supporting detail

- **Pathways:** lysine degradation (KEGG hsa00310); tryptophan metabolism / kynurenine pathway (hsa00380); oxidative phosphorylation (hsa00190).
- **Suggested GO terms:**
  - Biological process: GO:0015742 alpha-ketoglutarate transport; GO:1990550 mitochondrial alpha-ketoglutarate transmembrane transport (verify); GO:0006554 lysine catabolic process; GO:0006569 tryptophan catabolic process; GO:0000002 mitochondrial genome maintenance; GO:0006119 oxidative phosphorylation; GO:0006915 apoptotic process.
  - Molecular function: GO:0015139 alpha-ketoglutarate transmembrane transporter activity.
  - Cellular component: GO:0005743 mitochondrial inner membrane.
- **Protein dysfunction:** Loss of function of a six-transmembrane SLC25 carrier. Lys232 is a conserved residue; the excerpts did not state its structural role.
- **Immune involvement:** None reported.
- **Chemical entities (CHEBI, verify IDs):** 2-oxoadipic acid (CHEBI:15753), pipecolic acid (CHEBI:17964), quinolinic acid (CHEBI:16675), 2-aminoadipic acid (CHEBI:37023), 2-oxoglutarate (CHEBI:16810), glutaryl-CoA (CHEBI:15524).
- **Omics:** Targeted serum/urine metabolomics and the MitoCore constraint-based model are the only omics data. No transcriptomic, proteomic, single-cell or CRISPR datasets exist.
- **Cell types (CL):** CL:0000100 motor neuron; CL:0000188 cell of skeletal muscle; CL:0000057 fibroblast (patient cells, unaffected OXPHOS).

---

## 7. Anatomical Structures Affected

- **Primary:**
  - skeletal muscle (UBERON:0001134), especially distal limb muscles;
  - intrinsic muscles of the hand (UBERON:0001500 muscle of manus, approximate);
  - foot muscles;
  - lower motor neurons in the spinal cord anterior horn (UBERON:0002257 ventral horn of spinal cord). Anterior horn involvement is inferred from the SMA-like phenotype; there is no autopsy.
- **Systems:** neuromuscular (nervous and musculoskeletal).
- **Subcellular:** mitochondrial inner membrane (GO:0005743); mitochondrial nucleoid / mtDNA (GO:0042645).
- **Laterality:** bilateral and symmetric (both hands and feet).

---

## 8. Temporal Development

- **Onset:** Childhood ("early-onset", OMIM). A muscle biopsy at age 8 already showed neurogenic and mitochondrial changes. The exact age at first symptoms was not retrieved.
- **Pattern:** Insidious and **progressive**, eventually leading to loss of ambulation (OMIM). The patient was evaluated at 19 years.
- **Duration and stages:** Lifelong. No formal stages, remissions or natural history data exist.
- **Critical periods:** Not defined.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive.
- **Penetrance and expressivity:** Unknown (n = 1). Heterozygous parents and the sister were unaffected (the sister's genotype was not stated in the excerpt).
- **Anticipation and mosaicism:** Not applicable / not reported.
- **Consanguinity:** Present in the index family (Pakistani).
- **Founder effect:** Not established. The variant's slightly higher South Asian frequency is suggestive but not proven.
- **Prevalence:** Ultra-rare, with one reported patient. The authors' searches of RD-CONNECT, GeneMatcher and Matchmaker Exchange found no further matching patients. My searches found **no additional cases published up to 2026**.
- **Sex ratio and age distribution:** Unknown. The one reported patient is female.

---

## 10. Diagnostics

- **Genetic testing:** Exome or genome sequencing is the practical route, since SLC25A21 is unlikely to be on many panels. It can also be included in mtDNA-depletion and mitochondrial nuclear-gene panels. The index diagnosis followed negative screening of TK2, RRM2B and POLG.
- **Mitochondrial DNA testing:** Quantify muscle mtDNA by qPCR; the patient had less than 10% of control levels.
- **Muscle biopsy:** Neurogenic grouping of small type I fibres, adipose replacement, numerous COX-deficient fibres, and complex I/IV deficiency.
- **Fibroblasts:** Reduced SLC25A21 protein on immunoblot; OXPHOS complexes in fibroblasts were not significantly decreased, so fibroblast testing is a poor screen.
- **Biomarkers:** Raised **2-oxoadipate, pipecolic acid and quinolinic acid** in serum and urine (targeted metabolomics). Urine organic acid and kynurenine-pathway analysis could support the diagnosis, but this has not been validated.
- **Electrophysiology and imaging:** EMG/nerve conduction study and MRI findings were not retrieved.
- **Functional confirmation:** Use a proteoliposome transport assay. The yeast *yhm2Δ odc1Δ odc2Δ* triple-deletion strain was proposed as "suitable in complementation studies aimed at assessing the pathogenic potential of human SLC25A21 (ODC) mutations" (PMID [28784321](https://www.pubmed.gov/28784321/)).
- **Differential diagnosis:**
  - 5q SMA (SMN1) and distal hereditary motor neuropathies;
  - other mtDNA depletion syndromes (TK2, POLG, RRM2B, etc.);
  - **DHTKD1-related 2-aminoadipic/2-oxoadipic aciduria (OMIM 204750)**, which shares 2-oxoadipate elevation but has a variable, often benign phenotype (PMID [23141293](https://pubmed.ncbi.nlm.nih.gov/23141293/), [26141459](https://www.pubmed.gov/26141459/));
  - glutaric aciduria type 1 (GCDH).
- **Screening:** No newborn screening. Carrier testing and cascade testing are possible in families with known variants.

---

## 11. Outcome / Prognosis

- **Survival and life expectancy:** Unknown. The patient was alive at 19 years.
- **Morbidity:** Progressive distal motor disability and loss of ambulation.
- **QoL measures, complications, prognostic factors and biomarkers:** Not reported. Respiratory and cardiac complications are not documented.

---

## 12. Treatment

There is **no disease-specific therapy** and no clinical trials; none were found.

- **Supportive care (inferred from general mitochondrial-myopathy and SMA practice):**
  - physiotherapy and occupational therapy, hand orthoses for clawing (NCIT: Physical Therapy C16808 / Occupational Therapy C16879; verify);
  - mobility aids;
  - orthopaedic follow-up.
- **Rational but untested ideas:**
  - limiting dietary lysine or tryptophan to reduce 2-oxoadipate and quinolinic acid;
  - a mitochondrial "cocktail" (coenzyme Q10, riboflavin, carnitine).

  There is no evidence that either helps.
- **Gene, cell and RNA therapy; pharmacogenomics:** None.

---

## 13. Prevention

- **Primary and secondary prevention:** Genetic counselling for consanguineous families. Couples who both carry the variant have a 25% recurrence risk per pregnancy. Carrier testing, prenatal diagnosis and PGT are possible once the familial variants are known.
- **Tertiary prevention:** Rehabilitation and orthotic management to limit contractures and deformity.
- **Vaccines, public-health and environmental measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** None reported in OMIA searches (no hits).
- **Orthologues:**
  - mouse *Slc25a21*, MGI:2445059 ([MGI](https://www.informatics.jax.org/marker/MGI:2445059));
  - zebrafish *slc25a21* (database entry only);
  - *S. cerevisiae* **ODC1/ODC2**, functional homologues (2-oxoadipate / 2-oxoglutarate export; [SGD ODC2](https://yeastgenome.org/locus/ODC2));
  - orthologues in *C. elegans* and *Drosophila* (Fiermonte 2001).
- **Conservation:** Substrates differ between species. Human ODC carries 2-aminoadipate but not malate, whereas the yeast carriers do the reverse.
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

- **Mouse (Maguire et al. 2014, PLoS One; PMC3958370; PMID 24642684):**
  - The *Slc25a21^tm1a(KOMP)Wtsi^* allele reduced Slc25a21 expression by 71.3%. "Unexpectedly, no 2-oxoadipate acidaemia-like symptoms were observed."
  - The dental, orofacial and otitis media/hearing phenotypes of tm1a mice were due to off-target down-regulation of **Pax9**, probably caused by the selection cassette.
  - The tm1b and tm1d null alleles "were normal for all parameters tested" ([PMC3958370](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3958370/)).
  - The IMPC lists phenotypes for this gene ([IMPC](https://mousephenotype.org/data/genes/MGI:2445059)); interpret them with the Pax9 caveat in mind.
  - **Limitation:** No mouse model reproduces the motor neuron disease, myopathy or mtDNA depletion. This may reflect redundancy (for example, the 2-oxoglutarate carrier or other carriers) or species differences.
- **Yeast:** The *yhm2Δ odc1Δ odc2Δ* triple knockout grows poorly on glucose/ammonia minimal medium. Glutamate rescues growth, but glutamine does not. Single and double mutants are normal (PMID 28784321). The model is useful for complementation tests of human variants.
- **Cellular models:**
  - patient fibroblasts;
  - SH-SY5Y neuroblastoma cells (CVCL_0019) exposed to the accumulating metabolites;
  - a commercial HAP1 *SLC25A21* knockout line ([Horizon](https://www.horizondiscovery.com/human-slc25a21-knockout-cell-line-hzghc89874)).

  No iPSC-derived motor neuron, zebrafish or *Drosophila* disease models have been reported.

---

### Evidence gaps for curation

- The whole disease concept rests on one patient (PMID 29517768); the gene-curation summary shown on GeneBe rates the gene–disease link "Limited".
- The mechanism linking a carrier defect to mtDNA depletion has not been shown.
- The mouse null alleles have no phenotype.
- Verify these items directly before final curation: OMIM text, Orphanet code, HGNC ID, exact onset age, EMG/MRI findings, metabolite concentrations, and the Fiermonte 2001 PMID.

### Sources
- [Boczonadi et al. 2018, Genet Med — PubMed 29517768](https://pubmed.ncbi.nlm.nih.gov/29517768/) · [PMC6004311](https://pmc.ncbi.nlm.nih.gov/articles/PMC6004311/) · [Nature](https://www.nature.com/articles/gim2017251) · [Cambridge repository](https://www.repository.cam.ac.uk/handle/1810/271725) · [Newcastle ePrints](https://eprints.ncl.ac.uk/252979) · [Metabolic modelling abstract](https://www.repository.cam.ac.uk/handle/1810/279109)
- [OMIM 618811](https://https.ncbi.nlm.nih.gov/omim/618811) · [OMIM 607571](https://www.ncbi.nlm.nih.gov/omim/607571) · [MedGen C5394140](https://https.ncbi.nlm.nih.gov/medgen/C5394140) · [MGI disease](https://informatics.jax.org/disease/OMIM:618811)
- [Fiermonte 2001 record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........ac0a35868372c74ca4d122d10fc65fc1) · [Wikipedia: mitochondrial 2-oxodicarboxylate carrier](https://en.wikipedia.org/wiki/Mitochondrial_2-oxodicarboxylate_carrier)
- [Palmieri et al. 2020 review, PMC7226361](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7226361/)
- [Maguire et al. 2014, PMC3958370](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3958370/) · [IMPC](https://mousephenotype.org/data/genes/MGI:2445059) · [MGI marker](https://www.informatics.jax.org/marker/MGI:2445059)
- [Yeast triple-knockout study, PMID 28784321](https://www.pubmed.gov/28784321/) · [SGD ODC2](https://yeastgenome.org/locus/ODC2)
- [GeneBe variant page](https://genebe.net/variant/hg38/14-36684834-T-C) · [GeneBe gene page](https://genebe.net/gene/hg38/SLC25A21) · [Expasy VAR_083870](https://web.expasy.org/variant_pages/VAR_083870.html) · [DrugBank Q9BQT8](https://go.drugbank.com/polypeptides/Q9BQT8) · [NCBI Gene 89874](https://ncbi.nlm.nih.gov/gene/?term=89874)
- [DHTKD1 aciduria, PMID 23141293](https://pubmed.ncbi.nlm.nih.gov/23141293/) · [PMC3516599](https://pmc.ncbi.nlm.nih.gov/articles/PMC3516599) · [PMID 26141459](https://www.pubmed.gov/26141459/)
- [Abcam SLC25A21 page](https://www.abcam.com/en-us/targets/slc25a21/7358) · [Horizon HAP1 knockout line](https://www.horizondiscovery.com/human-slc25a21-knockout-cell-line-hzghc89874)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 4 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 6 |
| References weighed for topical relevance | 6 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:29517768`: "the mutation renders SLC25A21 dysfunctional and, consequently, 2-oxoadipate cannot be imported into the mitochondrial matrix"
  - closest text in source: "Transport assays show that the mutation renders SLC25A21 dysfunctional and 2-oxoadipate cannot be imported into the mitochondrial matrix"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC7226361`: "SLC25A21 (ODC) deficiency"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6004311`: "the mutation renders SLC25A21 dysfunctional and, consequently, 2-oxoadipate cannot be imported into the mitochondrial matrix"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6004311`: "numerous cytochrome c oxidase (COX) deficient fibres"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6004311`: "significant decrease in quantitative mtDNA levels (<10% of aged-matched controls)"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6004311`: "impaired transport of oxodicarboxylate disrupts the pathways of lysine and tryptophan degradation"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC3958370`: "were normal for all parameters tested"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 6 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032932` (2 mentions) - the report calls it "MONDO"; MONDO calls it **mitochondrial DNA depletion syndrome 18**
- `DOID:0070449` (1 mention) - the report calls it "shown on the OMIM search-result page"; DOID calls it **mitochondrial DNA depletion syndrome 18**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0006554` (obsolete lysine catabolic process) (1 mention) - replaced by `GO:0019477`
- `GO:0000002` (obsolete mitochondrial genome maintenance) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005743` (2 mentions) - the report calls it "Subcellular:** mitochondrial inner membrane"; GO calls it **mitochondrial inner membrane**
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002505` (1 mention)
- `GO:1990550` (1 mention)
- `CL:0000100` (1 mention)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001218` (1 mention)
- `HP:0011923` (1 mention)
- `GO:0015742` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.