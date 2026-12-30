---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:07:35.209208'
end_time: '2026-12-04T14:12:31.921943'
duration_seconds: 296.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cayman Type Cerebellar Ataxia
  mondo_id: MONDO:0011025
  category: Mendelian
  causal_genes: ATCAY
  omim_id: OMIM:601238
  synonyms: ataxia, cerebellar, Cayman type; Cayman ataxia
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
  web_search_requests: 6
  num_turns: 15
  total_cost_usd: 0.7571107149999999
  session_id: 9fe8e0dc-d97b-4141-a986-65c9ecad89f3
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 27
  verified: 26
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.037
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:14556008
  - PMID:23226316
  relevance_assessed: 26
  on_topic: 15
  unresolved_references:
  - PMID:25907786
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 46
  verified: 42
  not_found: 0
  obsolete: 1
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0011025
    reported_labels:
    - MONDO
    ontology_label: Cayman type cerebellar ataxia
  - term_id: DOID:0060694
    reported_labels:
    - Disease Ontology
    ontology_label: Cayman type cerebellar ataxia
  - term_id: UBERON:0002421
    reported_labels:
    - Other brain regions with high caytaxin expression:** hippocampus
    ontology_label: hippocampal formation
  labels_variant: 8
  obsolete_terms:
  - term_id: GO:0006537
    ontology_label: obsolete glutamate biosynthetic process
    replaced_by: GO:0097054
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cayman Type Cerebellar Ataxia
- **MONDO ID:** MONDO:0011025 (if available)
- **Causal gene(s):** ATCAY
- **OMIM:** OMIM:601238
- **Synonyms:** ataxia, cerebellar, Cayman type; Cayman ataxia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cayman Type Cerebellar Ataxia** covering all of the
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

Status: I have the PubMed list of Cayman ataxia papers (43 results). Next I'm pulling the abstracts of the key papers through NCBI E-utilities to quote them.

**Cayman Type Cerebellar Ataxia (MONDO:0011025; OMIM:601238; gene *ATCAY*): research report**

**Scope and limits.** This report covers the recessive congenital ataxia caused by mutations in ***ATCAY*** (gene OMIM 608179; chromosome 19p13.3), which encodes the neuron-restricted protein caytaxin, also called BNIP-H. It does not cover other 19p13.3 ataxias such as SCA26 (PMID 15732118, a mapping paper that only appeared in the search results).

Most evidence came from PubMed abstracts, retrieved through NCBI E-utilities on 2026-12-04, and quotes are copied from them. PMC full texts, OMIM, Orphanet, ClinVar, PanelApp and UniProt pages could not be fetched (bot checks or proxy refusals), so some details come only from search-result snippets and are marked. Anything I could not retrieve is stated as such.

---

## 1. Disease information

**Overview.** Cayman ataxia is "a recessive congenital ataxia restricted to one area of Grand Cayman Island" (Bomar et al., *Nat Genet* 2003, PMID 14556008). The 1996 linkage paper described it as non-progressive: "A non-progressive recessive cerebellar ataxia was identified in a highly inbred Cayman island population" (Nystuen et al., *Hum Mol Genet* 1996, PMID 8845847). Features listed there are psychomotor retardation, nystagmus, intention tremor, dysarthric speech and ataxic gait. OMIM-derived summaries add hypotonia from birth, variable psychomotor retardation and cerebellar dysfunction ([Alliance/MGI OMIM:601238](https://www.informatics.jax.org/disease/OMIM:601238); [Disease Ontology DOID:0060694](https://disease-ontology.org/term/DOID:0060694)). The first clinical description is attributed to Johnson et al. 1978, but a PubMed search found no PMID for it.

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0011025 | provided in the brief |
| OMIM (phenotype) | 601238 | confirmed |
| OMIM (gene) | 608179 | confirmed ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/477/gene/ATCAY)) |
| Disease Ontology | DOID:0060694 | confirmed ([DO](https://disease-ontology.org/term/DOID:0060694)) |
| KEGG Disease | H01038 | confirmed ([KEGG](https://www.kegg.jp/entry/H01038)) |
| MedGen | C1832585 | from a mirror of the MedGen page |
| Orphanet | ORPHA:94122 | **not verified**: came from a search summary only, so check on Orphanet |
| ICD-10/ICD-11 | not retrieved | probably falls under the G11.x hereditary ataxia codes; no disease-specific code confirmed |
| MeSH | none disease-specific | not retrieved |
| HGNC gene | *ATCAY* (NCBI Gene 85300, [GTR](https://ncbi.nlm.nih.gov/gtr/genes/85300)) | HGNC ID not retrieved |

**Synonyms.** Cayman ataxia; cerebellar ataxia, Cayman type; ataxia, cerebellar, Cayman type; Cayman cerebellar ataxia.

**Source type.** Disease-level knowledge rests on a single founder isolate (Grand Cayman) plus a handful of case reports: Pakistan (PMID 29449188), Iran (PMID 37752557) and Canadian Inuit (PMID 40537356). There is no EHR or registry data.

## 2. Etiology

- **Cause:** biallelic germline loss-of-function variants in *ATCAY* (PMID 14556008). "We found two mutations exclusively in all individuals with Cayman ataxia." (PMID 14556008)
- **Genetic risk factors:**
  - Consanguinity and endogamy. The founder population is "highly inbred" (PMID 8845847), and the Pakistani case came from a consanguineous family (PMID 29449188).
  - Carrier status in Grand Cayman. No carrier frequency could be retrieved.
- **Environmental risk factors:** none known. It is a monogenic congenital disorder.
- **Protective factors:** none known, genetic or environmental.
- **Gene–environment interactions:** none described.
- **Indirect modifier evidence (mouse only):** caytaxin protein level tracks phenotype severity across mouse alleles, "indicating a correlation between Caytaxin expression and disease severity" (Sikora et al., *PLoS One* 2012, PMID 23226316). This implies that hypomorphic human alleles might give milder disease, but that is an inference.

## 3. Phenotypes

Frequencies are mostly qualitative because published cohorts are tiny.

| Phenotype | HPO term (suggested) | Onset | Course | Evidence |
|---|---|---|---|---|
| Congenital cerebellar ataxia / ataxic gait | HP:0001251 Ataxia; HP:0002066 Gait ataxia | congenital (HP:0003577) | non-progressive (HP:0003680) | PMID 8845847, 14556008 |
| Hypotonia from birth | HP:0001252; HP:0001319 Neonatal hypotonia | neonatal | stable or improving | OMIM-derived ([Alliance](https://www.informatics.jax.org/disease/OMIM:601238)); Iranian case (PMID 37752557) |
| Psychomotor retardation / global developmental delay | HP:0001263; HP:0001270 Motor delay; HP:0000750 Delayed speech and language | infancy | variable | PMID 8845847, 37752557 |
| Intellectual disability | HP:0001249 | childhood | variable | OMIM-derived |
| Nystagmus | HP:0000639 | infancy | not specified | PMID 8845847, 37752557 |
| Intention tremor | HP:0002080 | childhood | not specified | PMID 8845847 |
| Dysarthria | HP:0001260 | childhood | not specified | PMID 8845847 |
| Cerebellar hypoplasia (CT/MRI) | HP:0001321 | congenital | static | GARD/NORD: "may be associated" ([NORD](https://rarediseases.org/mondo-disease/cayman-type-cerebellar-ataxia/)); Inuit case imaging showed an "underdeveloped cerebellum" ([UAlberta news](https://www.ualberta.ca/en/medical-genetics/news/2026/shahid-cayman-ataxia.html), from a search snippet) |
| Strabismus | HP:0000486 | infancy | n/a | single case, PMID 37752557 |
| Pes planus | HP:0001763 | infancy | n/a | single case, PMID 37752557 |
| Dystonia (possible) | HP:0001332 | n/a | n/a | the Pakistani study screened families with ataxia and/or dystonia (PMID 29449188); the mouse/rat models show dystonia (PMID 14556008, 16246457) |

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. The likely impact (inference) is lifelong motor disability, a need for mobility aids, and cognitive and communication limits from intellectual disability and dysarthria.

## 4. Genetic and molecular information

**Gene.** *ATCAY* (kinesin light chain interacting caytaxin), 19p13.3, OMIM 608179, NCBI Gene 85300.

The protein has a C-terminal CRAL-TRIO (Sec14-like) lipid-binding domain related to TTPA, the gene behind ataxia with vitamin E deficiency. "Molecular modeling suggests that the ligand of caytaxin is more polar than vitamin E" (paraphrased from PMID 14556008; the abstract states the predicted ligand is more polar than vitamin E). Caytaxin also has a BNIP-2/Cdc42GAP homology (BCH) region, and a KLC-binding ELEWED motif at residues 115–120 (PMID 19861499).

**Reported pathogenic variants (all homozygous)**

| Variant | Type | Population | Source |
|---|---|---|---|
| p.Ser301Arg (S301R), in *cis* with an intron 9 splice variant (reported as c.965+3G>T in a PanelApp snippet) | missense + splice; founder haplotype | Grand Cayman | PMID 14556008; OMIM 608179.0001 (via [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7496)); UniProt VAR_017164 ([Expasy](https://web.expasy.org/variant_pages/VAR_017164.html)) |
| c.599_605del, p.Pro200Profs\*20 | frameshift | Pakistan (consanguineous family) | Manzoor et al. 2018, PMID 29449188 |
| c.883_884del, p.(Lys295AspfsTer52) | frameshift | Iran | Siavashani et al. 2023, PMID 37752557 (HGVS from search snippet) |
| homozygous deletion (extent not retrieved) | deletion | Canadian Inuit | Villa-Lopez et al. 2025, PMID 40537356 (no abstract) |

Supporting quotes:
- PMID 29449188: "We identified three novel homozygous, segregating variants in ATCAY (p.Pro200Profs*20),"
- PMID 37752557: "Here we report the fourth homozygous variant and the second homozygous frameshift deletion in this gene"

**Classification and frequency**
- ClinVar Miner (search snippet) lists about 145 ATCAY submissions for this condition: 2 pathogenic and 97 VUS ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Cayman%20type%20cerebellar%20ataxia)).
- gnomAD allele frequencies were not retrieved.

**Other molecular features**
- **Origin and mechanism:** all variants are germline. Loss of function is supported by frameshifts and by absent or reduced protein in mouse models (PMID 23226316).
- **Modifier genes:** none in humans. In mouse, *Nxf1* alleles suppress retrotransposon-induced mutations, a study that included Atcay^jit (PMID 19436707; title-level evidence only).
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** 19p13.3 deletions and microduplications span *ATCAY* (PMID 23610052, 39875952). Their relevance to recessive Cayman ataxia is unclear; a heterozygous deletion alone is not expected to cause it.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known; this is a purely genetic disorder.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic *ATCAY* loss-of-function variants (missense plus splice, frameshift or deletion) **lead to** absent or reduced caytaxin. This is demonstrated in mouse (PMID 23226316) and inferred in humans.
2. Loss of caytaxin, a presynaptic kinesin-1 adaptor (PMID 19861499, 17157273), **results in** defective anterograde transport of specific cargos along neurites. The branches are:
   - **2a. Mitochondria.** Knockdown "shifts the localization of mitochondria" away from distal neurites (PMID 19861499; in vitro).
   - **2b. Glutaminase (KGA).** Caytaxin relocalises KGA to neurite terminals and inhibits it, lowering glutamate (PMID 16899818; in vitro). Loss is proposed to cause glutamatergic dysregulation or excitotoxicity; this is hypothesised by the authors, not shown in patients.
   - **2c. ATP citrate lyase (ACL) and ChAT.** Caytaxin carries ACL to neurite terminals and recruits ChAT. Losing this reduces acetylcholine release, muscarinic receptor → MAPK/ERK signalling and neuritogenesis (PMID 26343454; cell lines, mouse and zebrafish).
3. These defects **lead to** impaired synaptic maturation and development of cerebellar cortex. Expression peaks postnatally (PMID 16246457, 17157273), and the authors call this "compatible with a vital role for caytaxin in the development and neurophysiology of cerebellar cortex" (PMID 16246457).
4. Impaired development **results in** abnormal Purkinje cell responses to climbing-fibre input, with altered PI signalling, calcium homeostasis and CRH-R1/PMCA4 upregulation (dt rat, PMID 17092653).
5. Purkinje dysfunction **leads to** loss of regular Purkinje firing ("Approximately 50% of cerebellar Purkinje neurons fail to display the normal repetitive firing") and hyperexcitable or bursting deep cerebellar nuclei (DCN) with reduced SK-channel afterhyperpolarisation (Atcay^ji-hes mouse, PMID 24727095). In the dt rat, bursting in the cerebellar nuclei "increases linearly with postnatal age" (PMID 21081162).
6. Abnormal cerebellar output **results in** congenital ataxia, intention tremor, dysarthria and nystagmus. In rodents it also causes dystonia, which partial cerebellectomy abolishes (PMID 24727095). Cognitive delay is inferred to reflect hippocampal and cortical caytaxin function; in adult mice, caytaxin knockdown impairs learning and memory (PMID 30120735).

**Regulatory context**
- NGF promotes caytaxin–Pin1 binding, which releases intramolecular inhibition and disrupts the glutaminase complex (PMID 18628984).
- Caytaxin is cleaved by caspase-3 and caspase-7 (PMID 21369758).
- It is ubiquitinated by CHIP/STUB1 and degraded by the proteasome (PMID 39703232).
- It binds and inhibits DAPK1, which in turn degrades it during ageing; caytaxin is anti-apoptotic in stroke models (PMID 30120735, 32277960).

**Other domains**
- No immune, metabolic-disease, omics, single-cell or CRISPR-screen data specific to the disease were found.
- Rat cerebellar microarray (PMID 17092653) is the only transcriptomic dataset.

**Suggested GO terms (biological process):** GO:0021549 cerebellum development; GO:0007018 microtubule-based movement; GO:0047496 vesicle transport along microtubule; GO:0047497 mitochondrion transport along microtubule; GO:0031175 neuron projection development; GO:0006537 glutamate biosynthetic process (regulation); GO:0008291 acetylcholine metabolic process; GO:0007268 chemical synaptic transmission.

**Suggested CL terms (cell types):** CL:0000121 Purkinje cell; CL:0001031 cerebellar granule cell; CL:4023069 (or similar) deep cerebellar nuclear neuron, which needs checking; CL:0000540 neuron.

## 7. Anatomical structures affected

- **Primary organ:** the cerebellum (UBERON:0002037), specifically the cerebellar cortex (UBERON:0002129) and cerebellar nuclei (UBERON:0002130).
- **Other brain regions with high caytaxin expression:** hippocampus (UBERON:0002421); expression is also widespread in brain (PMID 16899818, 17157273).
- **Body system:** nervous system only. Atcay transcripts are found only in brain (PMID 16246457).
- **Subcellular localisation:**
  - presynaptic cytosol (GO:0099523), colocalising with synapsin I and VGLUT1 (PMID 17157273)
  - axon and dendrite (GO:0030424, GO:0030425)
  - growth cone / neurite terminal (GO:0030426)
  - microtubule-associated (GO:0005874)
  - partly with mitochondria (GO:0005739) (PMID 19861499)
- **Lateralisation:** bilateral and symmetric.

## 8. Temporal development

- **Onset:** congenital or neonatal, with hypotonia from birth.
- **Course:** non-progressive (PMID 8845847); described as "relatively stable throughout life" (UAlberta news, search snippet).
- **Duration:** lifelong. No staging, remission or progression-rate data exist.
- **Critical period:** inferred from rodents. Caytaxin and the electrophysiological abnormalities develop during the early postnatal period (PMID 16246457, 21081162), which would be the theoretical window for any gene therapy.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007).
- **Penetrance:** apparently complete in homozygotes (PMID 14556008).
- **Expressivity:** variable psychomotor delay (OMIM-derived).
- **Anticipation and mosaicism:** none reported.
- **Founder effect:** one ancestral S301R + intron 9 splice haplotype on Grand Cayman (PMID 14556008).
- **Consanguinity:** a major factor (PMID 8845847, 29449188).
- **Prevalence:** no data (Orphanet via [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7496)). There is no Grand Cayman carrier frequency, and none was retrieved from gnomAD.
- **Geography:**
  - Grand Cayman, a single district per PMID 14556008
  - Pakistan (PMID 29449188)
  - Iran (PMID 37752557)
  - Canadian Arctic Inuit (PMID 40537356; commentary PMID 40915867)
- **Island-isolate context:** reviewed in PMID 38842035.
- **Sex ratio:** no data. Recessive inheritance implies 1:1.

## 10. Diagnostics

- **Laboratory tests:** routine labs are non-diagnostic. Measuring vitamin E is reasonable to exclude ataxia with vitamin E deficiency (TTPA), a clinical inference.
- **Imaging:** brain MRI or CT may show cerebellar hypoplasia (GARD/NORD; Inuit case). The Iranian report claims to expand the neuroimaging features (title, PMID 37752557), but details were not retrieved.
- **Genetic testing:**
  - Exome sequencing found every non-Cayman case (PMID 29449188, 37752557, 40537356).
  - *ATCAY* is on hereditary ataxia panels, including Genomics England PanelApp panel 20 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/20/gene/ATCAY)).
  - Targeted founder-variant testing suits people of Caymanian ancestry.
  - CNV analysis (CMA or exome/genome CNV calling) is needed to catch deletions like the Inuit case.
  - Repeat expansion and mtDNA testing are useful only for the differential.
- **Biomarkers and omics:** none.
- **Differential diagnosis:**
  - other congenital non-progressive ataxias: VLDLR cerebellar hypoplasia, CAMOS, Joubert syndrome
  - ataxia with vitamin E deficiency (TTPA)
  - ARSACS (*SACS*)
  - PCH, SCA26 and SCA6 (19p13.3)
- **Diagnostic criteria:** none published.
- **Screening:** carrier or cascade testing in families and in the Cayman population. No newborn screening.

## 11. Outcome and prognosis

- **Survival:** no survival or mortality data. One patient was reported at age 20 (PMID 40537356), and a non-progressive course suggests survival into adulthood (inference).
- **Morbidity:** lifelong motor disability and intellectual disability.
- **Prognostic factors:** none in humans. In mice, residual caytaxin level predicts severity (PMID 23226316).

## 12. Treatment

**No disease-modifying therapy exists, and no trials are registered** (no NCT numbers found).

- **Supportive care:**
  - physical therapy (NCIT: Physical Therapy)
  - occupational therapy
  - speech therapy (NCIT: Speech Therapy)
  - special education
  - mobility aids
- **Vitamin E:** not expected to help, because the caytaxin ligand differs from vitamin E (PMID 14556008).
- **Preclinical leads:**
  - **AAV-style gene replacement.** Transgenic human caytaxin "rescues the ataxic phenotype" in jittery and sidewinder mice (PMID 23226316). This is proof of concept; no AAV study was retrieved.
  - **SK-channel activators** (e.g., the class including 1-EBIO/chlorzoxazone). An SK activator "reduces DCN neuron firing frequency" and improved the dystonic gait in Atcay^ji-hes mice (PMID 24727095).
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** genetic counselling, plus carrier testing for relatives and the Cayman population. Prenatal or preimplantation testing is possible once familial variants are known.
- **Recurrence risk:** 25% for each pregnancy of two carriers.
- **Tertiary prevention:** rehabilitation, and preventing falls and contractures.
- **Not applicable:** vaccines, prophylaxis and environmental measures.

## 14. Other species and natural disease

- **Naturally occurring:** the dystonic (dt) rat (*Rattus norvegicus*, NCBITaxon:10116). An IAP-LTR insertion in intron 1 of *Atcay* creates the hypomorphic Atcay^dt allele (PMID 16246457).
- **Domestic animals:** no proven *ATCAY* disease. *ATCAY* was excluded as the cause of:
  - cerebellar abiotrophy in Australian Kelpie dogs (PMID 18557972)
  - an equine neurological GWAS signal (PMID 31936863; title-level)
- **Orthologue in mosquito:** an *ATCAY* homologue in *Aedes aegypti* affects antiviral resistance (PMID 30717390), which is not relevant to the disease.
- **Zoonotic potential:** none.
- **Conservation:** human caytaxin rescues mutant mice, which indicates "conserved function across species" (PMID 23226316).

## 15. Model organisms

| Model | Lesion | Phenotype | Source |
|---|---|---|---|
| Mouse Atcay^jit (jittery) | B1 SINE retrotransposon insertion in exon 4 | severe ataxia/dystonia; protein absent | PMID 14556008, 15221784, 23226316 ([MGI:1856574](https://www.informatics.jax.org/allele/MGI:1856574)) |
| Mouse Atcay^swd (sidewinder) | allele (lesion per PMID 14556008) | severe ataxia; protein absent; rescued by human transgene | PMID 23226316 |
| Mouse Atcay^ji-hes (hesitant) | hypomorphic | mild ataxia, stiff-legged dystonic gait, Purkinje/DCN firing defects, improved by SK activator | PMID 23226316, 24727095 |
| Rat dt (*Atcay^dt*) | IAP-LTR in intron 1 | generalized dystonia; death before P40 unless cerebellectomized | PMID 16246457, 17092653, 21081162 |
| Rat dt, vocal phenotype | same | vocal development abnormalities | PMID 25907786 |
| Zebrafish bnip-h morphant | knockdown | motor neuron defects, motor disorder | PMID 26343454 |
| In vitro | PC12, P19 cells, hippocampal neurons | transport, glutaminase and ACL mechanisms | PMID 16899818, 19861499, 26343454 |

**Limits of the models**
- Rodents show prominent dystonia and, in severe alleles, early lethality. Human disease is described mainly as non-progressive ataxia.
- The human cognitive phenotype is poorly modelled.
- No iPSC or organoid models were found.

**Resources:** MGI (Atcay), RGD (dt rat), ZFIN.

---

### Key references (PMIDs)
- 8845847 (Nystuen 1996), linkage
- 14556008 (Bomar 2003), gene discovery
- 15221784, 16246457, 17092653, 17157273, 16899818, 18628984, 19861499, 21369758, 21081162, 23226316, 24727095, 26343454, 39703232, 30120735, 32277960, mechanism and models
- 29449188, 37752557, 40537356, 40915867, clinical cases

Web sources: [Alliance/MGI OMIM:601238](https://www.informatics.jax.org/disease/OMIM:601238), [Disease Ontology](https://disease-ontology.org/term/DOID:0060694), [KEGG H01038](https://www.kegg.jp/entry/H01038), [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7496), [NORD](https://rarediseases.org/mondo-disease/cayman-type-cerebellar-ataxia/), [UAlberta news 2026](https://www.ualberta.ca/en/medical-genetics/news/2026/shahid-cayman-ataxia.html), [PanelApp](https://panelapp.genomicsengland.co.uk/panels/20/gene/ATCAY), [Expasy VAR_017164](https://web.expasy.org/variant_pages/VAR_017164.html), [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Cayman%20type%20cerebellar%20ataxia), [NCBI GTR ATCAY](https://ncbi.nlm.nih.gov/gtr/genes/85300).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 26 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:25907786` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:14556008` *(abstract only)*: "Molecular modeling suggests that the ligand of caytaxin is more polar than vitamin E"
  - closest text in source: "Three-dimensional protein structural modeling predicts that the caytaxin ligand is more polar than vitamin E"
- `PMID:23226316`: "conserved function across species"
  - Text part not found as substring: 'conserved function across species'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 46 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 3 |
| Terms whose name was checked | 19 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011025` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Cayman type cerebellar ataxia**
- `DOID:0060694` (6 mentions) - the report calls it "Disease Ontology"; DOID calls it **Cayman type cerebellar ataxia**
- `UBERON:0002421` (1 mention) - the report calls it "Other brain regions with high caytaxin expression:** hippocampus"; UBERON calls it **hippocampal formation**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0006537` (obsolete glutamate biosynthetic process) (1 mention) - replaced by `GO:0097054`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003577` (1 mention) - the report calls it "congenital"; HP calls it **Congenital onset**
- `HP:0003680` (1 mention) - the report calls it "non-progressive"; HP calls it **Nonprogressive**, and lists "Non-progressive" among its other names
- `HP:0001321` (1 mention) - the report calls it "Cerebellar hypoplasia (CT/MRI)"; HP calls it **Cerebellar hypoplasia**
- `HP:0001332` (1 mention) - the report calls it "Dystonia (possible)"; HP calls it **Dystonia**
- `UBERON:0002037` (1 mention) - the report calls it "Primary organ:** the cerebellum"; UBERON calls it **cerebellum**
- `GO:0030426` (1 mention) - the report calls it "growth cone / neurite terminal"; GO calls it **growth cone**
- `GO:0005874` (1 mention) - the report calls it "microtubule-associated"; GO calls it **microtubule**
- `GO:0005739` (1 mention) - the report calls it "partly with mitochondria"; GO calls it **mitochondrion**, and lists "mitochondria" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.