---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T00:58:18.114710'
end_time: '2026-12-23T01:09:03.700060'
duration_seconds: 645.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Polyhydramnios, Megalencephaly, and Symptomatic Epilepsy
  mondo_id: MONDO:0012611
  category: Mendelian
  causal_genes: STRADA
  omim_id: OMIM:611087
  synonyms: PMSE syndrome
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
  web_search_requests: 18
  num_turns: 39
  total_cost_usd: 2.2348411099999996
  session_id: 53588382-cdfc-43f9-b378-45df7182f889
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 235
  retrieval_calls: 233
  assistant_text_blocks: 5
citation_count: 46
reference_validation:
  total_references: 37
  verified: 24
  not_found: 2
  unverifiable: 11
  confabulation_rate: 0.077
  quotes_checked: 13
  quotes_valid: 12
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:28658095
  quotes_not_checkable: 12
  relevance_assessed: 24
  on_topic: 15
  off_topic: 3
  off_topic_references:
  - PMID:12805220
  - PMID:14517248
  - PMID:18256292
  unresolved_references:
  - PMID:19892943
  - DOI:10.1093/braincomms/fcab222&resultType=core&format=json
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 86
  verified: 86
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 75
  labels_matching: 71
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: UBERON:0004023
    reported_labels:
    - ganglionic eminence, the interneuron source modelled by ventral organoids
    ontology_label: ganglionic eminence
  - term_id: UBERON:0000948
    reported_labels:
    - heart; atrial septal defect
    ontology_label: heart
  - term_id: GO:0005634
    reported_labels:
    - nucleus; abnormal LKB1 accumulation
    ontology_label: nucleus
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Polyhydramnios, Megalencephaly, and Symptomatic Epilepsy
- **MONDO ID:** MONDO:0012611 (if available)
- **Causal gene(s):** STRADA
- **OMIM:** OMIM:611087
- **Synonyms:** PMSE syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Polyhydramnios, Megalencephaly, and Symptomatic Epilepsy** covering all of the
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

## Verification first

- **PMC7225313 is the wrong article.** The Europe PMC fullTextXML for PMC7225313 is *Frontiers in Microbiology* 2020;11:845, "PE_PGRS31-S100A9 Interaction Promotes Mycobacterial Survival in Macrophages" (M. tuberculosis Rv1768). It has nothing on PMSE. Dang 2020 is PMC7227375.
- **Dang 2020:** PMID 32457579 maps to PMC7227375 (verified in search JSON and full-text XML).
- **Dang 2021:** PMID 33619909 maps to PMC8364481. The full-text fetch returned HTTP 500, so I read only the abstract from the search JSON.
- **Pan 2025:** PMC12132401 is a bioRxiv preprint (doi 10.1101/2025.05.13.653911, PMID 40462897, "Delayed forebrain excitatory and inhibitory neurogenesis in STRADA-related megalencephaly via mTOR hyperactivity"). Its XML lists a later Stem Cell Reports 2026;21(4):102833 version (PMC13083799, PMID 41791387). I did not fetch that version.
- **Orlova 2010:** PMID 20424326 maps to PMC2860905 (J Clin Invest 2010;120(5):1591-1602, "STRADalpha deficiency results in aberrant mTORC1 signaling during corticogenesis in humans and mice"). Its full-text fetch returned HTTP 500, so I have the abstract only.

Two full-text fetches (PMC8364481 and PMC2860905) returned HTTP 500. Under my fetch rules that is a permanent failure, so I did not retry or try the NCBI efetch variant. Resending the same URLs would fail the same way. You can decide whether to try efetch.

Quotes below are kept under 125 characters. Anything from the model-extracted summaries is paraphrased and labeled as such.

## 1. Dang 2020, Front Cell Neurosci 14:122 (PMC7227375)

Verbatim abstract and early text unless marked "summary."

**Models:**
- CRISPR *Strada* mouse N2a cells.
- Germline *Strada* KO mice, C57BL/6N, with the human founder deletion (exon 9–13, 6200 bp) engineered in.
- iPSC-derived neurons from PS patients (summary: 2 patients, 2 controls).

**Mouse quantitative phenotypes:**
- Perinatal mortality: no percentage given. The abstract says "out of more than 100 litters yielding both WT and heterozygous pups, only eight Strada−/− animals survived past P5."
- Summary: the eight survivors came from eight litters, and four reached adulthood. Causes of death are not defined.
- Neuropathology (n = 5): "normal gross brain organization and lamination" but all had ventriculomegaly. Ectopic neurons were in the subcortical white matter in all five.
- Summary: brain enlargement was reported. The abstract does not say this, so treat it as unverified.
- Hypotonic and tremulous mice (abstract).
- Seizures: not observed in the sample, which the authors call too small to assess (summary).
- Renal: not reported.
- Germline KO perinatal lethality is also cited from prior work as death "on or around post-natal day 2" (intro).

**Mechanism:**
- "Strada KO in vitro leads to enhanced mTOR signaling" (abstract).
- Summary: p-S6 (S235/236) increased in PS neurons, and p-S6 increased in *Strada*−/− brains.
- iPSC neurons showed increased soma area, higher input resistance, a more depolarized resting potential, and "decreased threshold for action potential (AP) generation" (abstract).
- Summary: cells were mostly glutamatergic (VGLUT1+), with rare GABAergic neurons.
- LKB1: discussed as background only. Cilia: not mentioned.

**Rapamycin:** not tested here. The intro cites prior work (Parker 2013) reporting that rapamycin prevents the seizures and cell-polarity defects seen after STRADA knockdown.

**Limitations:** very small KO sample; seizures not assessable; 2D cultures without interneurons (summary); a small number of PS lines; undefined cause of perinatal death.

**Human PMSE background (intro, verbatim unless noted):**
- "a homozygous founder deletion spanning exons 9–13" in all Mennonite individuals.
- Non-founder variants reported in an Asian pedigree (c.842dupA, p.D281fs) and a Turkish pedigree (c.891dupC; p.C298Lfs*).
- Single post-mortem brain study (Puffenberger 2007): enlarged brain, enlarged cortical neurons, and heterotopic neurons in white matter, paraphrased.
- Summary: two PS patients, one a 4-year-old who is non-verbal with recurrent seizures, the other with intractable seizures and severe intellectual disability. These are not verbatim.
- Patient numbers, feature frequencies, mortality, and renal findings: not provided.

## 2. Dang 2021, Dev Neurobiol 81(5):696-709 (PMC8364481) — abstract only

Full text not retrieved (HTTP 500).

- Model: human cortical organoids (hCOs) from PMSE iPSCs. The abstract does not specify the number of lines.
- "PMSE hCOs enlarged more rapidly than controls" over the first 2 weeks.
- "an abnormal Wnt pathway-dependent increase in neural rosette structures."
- Also reported: delayed neurogenesis, decreased SVZ progenitors, increased proliferation and cell death, and "an abnormal architecture of primary cilia."
- "At week 8, PMSE hCOs had fewer deep layer neurons." By week 12, neurogenesis had recovered and outer radial glia were increased.
- Rapamycin, quantitative counts, and human clinical data: not in the abstract, so I cannot report them.

## 3. Pan 2025 preprint (PMC12132401)

Read the first ~40k characters verbatim. The last ~76k characters were not read, so the summary below is partly unverified and may miss the later discussion and limitations.

**Models:**
- Four iPSC lines from male foreskin fibroblasts. The CRISPR edits target exon 9. The verbatim text says "two STRADA mutant lines (M1, M2) and two wildtype (WT) isogenic control lines (C1, C2)." The variant details come from the summary.
- Dorsal (dhCO) and ventral (vhCO) forebrain organoids.
- No mouse data in this text.

**Quantitative phenotypes (verbatim):**
- Dorsal organoid size: β = 0.72 at day 35 (95% CI 0.4–1.04, p < 0.01). Ventral: β = 0.42 (95% CI 0.20–0.64).
- Day 35 dorsal SOX2 increased and MAP2ab decreased (p < 0.0001).
- EOMES+ intermediate progenitors increased at days 35 and 56.
- HOPX+ outer radial glia increased at day 77.
- BCL11B+ deep-layer neurons increased at day 77. SATB2+ upper-layer neurons did not change.
- KO ventral organoids showed reduced GAD67.
- Summary: at day 77, fewer SST, CALB1, and CALB2 interneurons and more NPY+ interneurons. Parvalbumin+ cells were not seen at days 56 or 77.

**Mechanism (verbatim):**
- Increased p-S6 and p-4EBP1 in KO organoids by western blot and immunostaining.
- Cytomegaly in KO organoids (MAP2 outlined). Proliferation increased and cell death decreased.
- Mechanistic interpretation: mTORC1 hyperactivity is the proposed driver. Cell types affected are SOX2+, OLIG2+, and LHX6+ progenitors, HOPX+ oRG, and interneurons.
- LKB1/AMPK appear only as a possible mTOR-independent effect in the summary. Cilia are not mentioned.

**Rapamycin rescue:**
- Verbatim: chronic rapamycin from day 12 "significantly reduced organoid size in STRADA KO" (p < 0.0001).
- Verbatim: rapamycin restored p-S6 and p-4EBP1 to control levels and rescued cytomegaly, proliferation, and the day 35 PAX6/NKX2.1 increase.
- Verbatim: rapamycin did not rescue the reduction in cell death.
- Summary: rapamycin 20 nM. It partially rescued SOX2 and MAP2ab, and the day 56 SST deficit. The summary also says the early cell death reduction was not rescued.

**Limitations (summary, unverified):** patient-derived lines not tested; few differentiation replicates; only rapamycin tested as a rescue; possible mTOR-independent LKB1/AMPK effects; organoids lack full architecture.

**Human PMSE clinical background:**
- Verbatim: "A single post-mortem neuropathological study of a 7-month-old infant with PMSE" showed neuronal cytomegaly, increased p-S6, white matter vacuolization, and astrocytosis.
- Verbatim: PMSE is "most frequently seen in the Old Order Mennonite population," caused by biallelic loss-of-function STRADA variants.
- Abstract: biallelic variants result in "megalencephaly, drug-resistant epilepsy, and severe intellectual disability."
- Summary only: one patient's brain cells all carry the variant, but the patient had no surgical indication for megalencephaly.
- Patient numbers, feature frequencies, and mortality: not provided in the text I read.

## 4. Orlova 2010, J Clin Invest 120(5):1591-1602 (PMC2860905) — abstract only

Full text not retrieved (HTTP 500).

- Human: a PMSE brain showed "cytomegaly, neuronal heterotopia, and aberrant activation of mTORC1 signaling."
- "neurons in human PMSE cortex exhibited abnormal nuclear localization of LKB1."
- Mouse: shRNA knockdown of STRADα in mNPCs in vitro and in developing cortex in vivo. The knockdown gave cortical malformation, enhanced mTORC1 activation, and nuclear LKB1.
- "STRADalpha-deficient mNPCs were cytomegalic and showed aberrant rapamycin-dependent activation of mTORC1."
- The authors propose that nuclear accumulation of LKB1 drives mTORC1 hyperactivation and disrupted lamination.
- Quantitative data, mortality, seizures, cilia, renal findings, and human clinical counts: not in the abstract.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:32457579&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:33619909&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:20424326&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7225313/fullTextXML (wrong article, not used)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7227375/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12132401/fullTextXML (partially read)
- Failed with HTTP 500, not retried: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8364481/fullTextXML and https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2860905/fullTextXML

Most of the primary papers are in. I'm now collecting clinical feature frequencies and ClinVar data before writing the report.

The review's full text was truncated at about 40k of 291k characters, so I'll read the STRADA/PMSE sections separately below. ClinVar's esummary is also truncated, and only the first 16 records were read verbatim. I'll fetch the remaining IDs in smaller batches so each response is read in full.

## Report: mTORopathy review, ClinVar, trials, and literature (STRADA/PMSE)

Verbatim quotes are from pages the tool flagged as non-preapproved, so each is kept under 125 characters. Anything marked "model-extracted" came from the tool's summary of an unread section, not from the page text, and should be treated as unverified.

### 1. Review: Moloney et al., Brain Commun 2021;3(4):fcab222
- **IDs:** PMID 34632383, PMCID PMC8495134, open access (CC BY), 2021. Europe PMC lists 98 citations.
- **Full text:** I read the STRADA/PMSE sections verbatim (Table 1, Box 1, Section 5, Section 6, Section 8.1, Table 2). I did not read the reference list or the rest of the review.

**PMSE / STRADA content (verbatim unless noted)**
- **Classification and clinical features:** Section 8.1 says PMSE is a "very rare autosomal recessive multisystem disorder" with "infantile-onset DRE, severe cognitive impairment, skeletal deformity and craniofacial dysmorphism." Box 1 adds "Polyhydramnios, facial dysmorphism, intellectual disability, skeletal deformity, cardiac anomalies."
- **Genotype:** "all cases caused by a homozygous truncating deletion of exons 9 to 13 in the STRADA gene." Table 1 lists STRADA as "Inhibition" with "Germline STRADA (AR)", phenotype "PMSE syndrome (infantile-onset DEE)", and malformation "Megalencephaly; subependymal dysplasia."
- **Case counts:** "In total, 16 patients carrying the homozygous STRADA deletion of exons 9 to 13 have been reported." Also "six phenotypically similar cases with novel STRADA variants have been described."
- **Epilepsy:** Seizure types are not specified. The only epilepsy descriptor is "infantile-onset DRE."
- **Imaging:** No MRI description. Imaging-related items are the Table 1 entries "Megalencephaly" and "subependymal dysplasia." The review also cites post-mortem neuropathology: "subcortical heterotopic neurons, cytomegalic cells and rapamycin-sensitive aberrant mTORC1 signalling." The mouse knockdown shows "ventricular heterotopic neurons."
- **Treatment:** "Five patients with PMSE from the Old Order Mennonite community were treated with sirolimus before the onset of epilepsy (started at a mean age of 4.8 months)." Outcome: "All patients had reduced seizures and improved receptive language compared with a cohort of historical controls." This is ref 21 (Parker et al., Sci Transl Med 2013, PMID 23616120). Everolimus outcomes for PMSE are not reported. Table 2 lists PMSE under sirolimus "Other indications."

**Close differentials (brief, from Table 1 and Section 8.2)**
- **TSC:** Epilepsy is "seen in 80–90% of cases that come to clinical attention." "Nearly two-thirds of patients with epilepsy had seizure onset within the first year of life." Seizure types include focal, epileptic spasms, and generalized onset. "DRE is common, occurring in two-thirds of patients with TSC." Imaging shows cortical and subcortical tubers. "Cyst-like tubers are seen in almost half of individuals with TSC." In EXIST-3, 40% of high-exposure everolimus patients had ">50% reduction" versus 15% on placebo.
- **PTEN (germline):** Table 1 gives "Focal epilepsy with structural cause." Seizure rates are "Bannayan-Riley-Ruvalcaba syndrome (seizures in 25% of cases)," "Cowden syndrome (rare seizures)," and "ASD and macrocephaly syndrome (rare seizures)." Malformations are FCD, HME, megalencephaly, and polymicrogyria. Section 5 says conditional Pten knockout mice had "rapamycin-responsive seizures."
- **AKT3 (germline):** "MPPH syndrome (seizures in 47% of cases)." Malformations are polymicrogyria and megalencephaly. Somatic AKT3 causes FCD II and HME.
- **PIK3CA (germline):** "MCAP syndrome (seizures in 20% of cases)." Malformations are megalencephaly and polymicrogyria. Somatic PIK3CA causes FCD II, HME, and megalencephaly.
- **MTOR (germline):** "Smith–Kingsmore syndrome (seizures in 73.9% of cases)," with HME and megalencephaly. Germline MTOR can also cause "focal epilepsy with no structural cause."
- **HME:** The review describes it as "characterized by enlargement of part or all of one hemisphere," at the severe end of the FCD II spectrum.

### 2. ClinVar (STRADA)
- **Search count:** esearch returned 48 IDs. The query's "likely pathogenic[clinsig]" phrase was not found, so the filter did not apply. The query became STRADA[gene] AND pathogenic[All Fields]. The gene-only count was 464. The 48 include variants of uncertain significance and records with no classification, so the filter is not a clean P/LP set.
- **Coverage:** I read 37 of the 48 records verbatim. Five more (433135, 433134, 433133, 374250, 395646) came only from a model summary. Six (58702, 57282, 2186, 685257, 625756, 441816) were not read because the response was truncated.
- **Excluded CNVs:** 3391860, 441815, 253549, 148363 (multi-gene copy-number gains, all pathogenic).

**Single-gene STRADA records read verbatim (33)**

Review status key: "single" = criteria provided, single submitter; "multi" = multiple submitters, no conflicts; "none" = no assertion criteria; "conf" = conflicting classifications. All traits are PMSE unless marked.

| uid | HGVS (NM_001003787.4) | Type | Classification (review) | Condition |
|---|---|---|---|---|
| 4772793 | c.95-2A>C | SNV, splice acceptor | Likely pathogenic (single) | PMSE |
| 4689952 | c.359A>G (p.His120Arg) | Missense | VUS (single) | not provided |
| 4425358 | c.37-39G>T | SNV, intronic | no classification | none |
| 4425357 | c.227-25G>A | SNV, intronic | no classification | none |
| 4425346 | c.1143+40G>A | SNV, 3' UTR/intronic | no classification | none |
| 4282368 | c.891dup (p.Cys298fs) | Duplication | Pathogenic (single) | not provided |
| 3689518 | c.457+1G>T | SNV, splice donor | Likely pathogenic (single) | PMSE |
| 3663344 | c.526del (p.Leu176fs) | Deletion | Pathogenic (single) | PMSE |
| 3649917 | c.54del (p.Lys18fs) | Deletion | Pathogenic (single) | PMSE |
| 3644079 | c.828_853del (p.Val277fs) | Deletion | Pathogenic (single) | PMSE |
| 3243064 | NC_000017.10:g.(?_61805674)_(61805729_?)del | Deletion, boundaries uncertain | Pathogenic (single) | PMSE |
| 2790856 | c.751C>T (p.Gln251Ter) | Nonsense | Pathogenic (single) | PMSE |
| 2749405 | c.630C>G (p.Tyr210Ter) | Nonsense | Pathogenic (single) | PMSE |
| 2704723 | c.156del (p.Phe53fs) | Deletion | Pathogenic (single) | PMSE |
| 2700850 | c.101del (p.Pro34fs) | Deletion | Pathogenic (single) | PMSE |
| 2501394 | c.748CAG[1] (p.Gln251del) | In-frame deletion | VUS (single) | not provided |
| 2501328 | c.1150C>T (p.Arg384Ter) | Nonsense | VUS (single) | not provided |
| 2074680 | c.207C>G (p.Tyr69Ter) | Nonsense | Pathogenic (single) | PMSE |
| 2024937 | c.458-1G>A | SNV, splice acceptor | Likely pathogenic (single) | PMSE |
| 1468781 | c.901G>T (p.Asp301Tyr) | Missense | VUS (multi) | not provided; PMSE |
| 1452310 | c.491del (p.Met164fs) | Deletion | Pathogenic (single) | PMSE |
| 1338027 | c.1205A>G (p.Asn402Ser) | Missense | VUS (multi) | not specified; not provided; PMSE |
| 1303462 | c.1107T>G (p.Ser369Arg) | Missense | VUS (multi) | not provided; PMSE |
| 1068097 | c.36+1G>A | SNV, splice donor | Likely pathogenic (multi) | not provided; PMSE |
| 952543 | c.28C>T (p.Arg10Ter) | Nonsense | Pathogenic (single) | PMSE |
| 942810 | c.140C>G (p.Ser47Ter) | Nonsense | Conflicting (conf) | not provided; PMSE |
| 856509 | c.254_255del (p.Val85fs) | Deletion | Pathogenic (single) | PMSE |
| 842228 | c.682C>T (p.Arg228Ter) | Nonsense | Pathogenic (multi) | not provided; PMSE |
| 800960 | c.1101-1G>C | SNV, splice acceptor | Likely pathogenic (none) | PMSE |
| 663375 | c.37-1G>C | SNV, splice acceptor | Likely pathogenic (multi) | not provided; PMSE |
| 536756 | c.1036C>T (p.Arg346Ter) | Nonsense | Pathogenic (single) | PMSE |
| 452292 | c.412A>G (p.Ile138Val) | Missense | VUS (multi; last evaluated 2026/01/05) | not provided; PMSE |
| 254243 | c.842dup (p.Asp281fs) | Duplication | Pathogenic (none) | PMSE |

**Tally of the 33 verbatim single-gene records:** 16 Pathogenic, 6 Likely pathogenic, 7 VUS, 1 conflicting, 3 with no classification.

**Model-extracted only (unverified):** 433135 (c.179G>T, p.Ser60Ile, VUS), 433134 (c.190C>T, p.Pro64Ser, Pathogenic, trait "Rolands Epilepsy"), 433133 (c.403G>A, p.Ala135Thr, Pathogenic, trait "Rolands Epilepsy"), 374250 (c.792T>A, p.Ser264Arg, details cut off), and 395646 (multi-gene CNV).

**Not read:** 58702, 57282, 2186, 685257, 625756, 441816.

### 3. ClinicalTrials.gov
- **Result:** The request failed with "proxy refused the connection." This is a permanent failure for this host, so I did not retry. No trial results were obtained. Trials for STRADA, PMSE, or "Pretzel syndrome" remain unchecked.

### 4. Europe PMC literature

**"Pretzel syndrome" phrase search** (hitCount 35; all 35 returned on one page). Titles are verbatim. Relevance to PMSE is judged from titles only. I cannot confirm the phrase appears in the text of the other hits.

PMSE/STRADA-specific:
- 42596944: "Antenatal diagnosis and maternal sirolimus treatment of polyhydramnios, megalencephaly, and symptomatic epilepsy (PMSE) syndrome" (2026, PMC13344308, open access)
- 41791387: "Delayed forebrain excitatory and inhibitory neurogenesis in STRADA-related megalencephaly via mTOR hyperactivity" (2026, PMC13083799)
- 42946146: "STRADA deficiency impairs cortical interneuron development in humans and mice" (2026, Neurobiol Dis; not in PMC)
- 33619909: "STRADA-mutant human cortical organoids model megalencephaly and exhibit delayed neuronal differentiation" (2021, PMC8364481)
- 32457579: "Multimodal Analysis of STRADA Function in Brain Development" (2020, PMC7227375)
- 23616120: "Rapamycin prevents seizures after depletion of STRADA in a rare neurodevelopmental disorder" (2013, PMC3720125)
- 20424326: "STRADalpha deficiency results in aberrant mTORC1 signaling during corticogenesis in humans and mice" (2010, PMC2860905)
- 33605605: "Homozygous missense STRADA mutation in a patient with polyhydramnios, megalencephaly and symptomatic epilepsy syndrome" (2021; not in PMC)
- 27170158: "Whole exome sequencing identifies the first STRADA point mutation in a patient with polyhydramnios, megalencephaly, and symptomatic epilepsy syndrome (PMSE)" (2016; not in PMC)
- 30311510: "Novel Homozygous Deletion in STRADA Gene Associated With Polyhydramnios, Megalencephaly, and Epilepsy in 2 Siblings" (2018; not in PMC)
- 33247513: "Two further cases of polyhydramnios, megalencephaly, and symptomatic epilepsy syndrome, caused by a truncating variant in STRADA" (2021; not in PMC)
- 37722301: "Electroclinical Features in Two Novel STRADA Patients and a Functional Yeast Assay..." (2023; not in PMC)

Probably relevant, title not explicit: 25346642, "Rational therapy from bench to bedside for a rare epilepsy" (2014, PMC4189645). Not verified.

General mTOR, mTORopathy, or MCD reviews (not PMSE-specific): 36675042, 41696790, 37056118, 33052752, 38791606, 40358185, 40426219, 37221133, 36226315, 26060899, 38540392, 31752127, 35774229, 25833943, 28658095, 30505235, 25948650, 31085953, 27330441, 29246093, 29259984, 26235615, 41444656, 25911067, 34200511, 28397067, 20146692. Non-relevant hits: 38076236, 29371850, 29371854.

**"STRADA AND (PMSE OR megalencephaly)"** (hitCount 75; page 1 of 50 read; a next cursor exists and page 2 was not read). The STRADA/PMSE-specific hits are the same as in the list above, plus:
- PPR1216752: bioRxiv preprint of the 2026 interneuron paper (doi 10.64898/2026.03.30.715326)
- PPR1020326: bioRxiv 2025 preprint "Delayed forebrain excitatory and inhibitory neurogenesis in STRADA-related megalencephaly via mTOR hyperactivity" (doi 10.1101/2025.05.13.653911)
- 41768596: "Mechanistic Target of Rapamycin and Megalencephaly: Novel Research Strategies for Therapeutic Discovery" (2026, PMC12945743). STRADA is not in the title, so its relevance is unconfirmed.
- 32332694: "Sevoflurane Postconditioning... Targets the STRADA Gene by Upregulating microRNA-107" (2020). This is a cardiomyocyte study, not PMSE.

Other general hits on this page include megalencephaly, mTORopathy, and organoid reviews, and 43035524 (2026, "Status epilepticus in mTORopathies"). Not reviewed in detail.

### Final URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1093/braincomms/fcab222&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8495134/fullTextXML (offsets 0 and 39914 read verbatim)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=STRADA[gene]+AND+(pathogenic[clinsig]+OR+likely+pathogenic[clinsig])&retmode=json&retmax=100
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar (three ID batches; first 16 IDs and the 11-ID batch fully read, 6 more read verbatim, the rest partial)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Pretzel%20syndrome%22&format=json&pageSize=50&resultType=lite
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=STRADA%20AND%20(PMSE%20OR%20megalencephaly)&format=json&pageSize=50&resultType=lite
- ClinicalTrials.gov API: failed at the proxy, not retried.

# Polyhydramnios, Megalencephaly, and Symptomatic Epilepsy (PMSE; STRADA deficiency): Disease Characteristics Report

**Overview.** PMSE, also called Pretzel syndrome, is an ultra-rare autosomal recessive neurodevelopmental disorder caused by biallelic loss of function of **STRADA** (formerly *LYK5*) at 17q23.3. This matches MONDO:0012611 and OMIM 611087.

**Scope and access limits**
- Many facts come from PubMed abstracts and NCBI/Europe PMC records.
- I read the following only in part: Parker 2013, Dang 2020, Dang 2021, the Pan preprint and the mTORopathy and megalencephaly reviews. The maternal sirolimus case report was read more fully.
- The full text of the original 2007 cohort paper, Orlova 2010, and most case reports was not available.
- Direct access to OMIM, Orphanet, ClinicalTrials.gov, GTR and gnomAD failed or was not obtained. OMIM statements below come from search extracts of the entry and are marked **[OMIM extract]**.
- Counts are small and cohorts overlap, so treat percentages as approximate.

---

## 1. Disease Information

PMSE combines fetal polyhydramnios, preterm labour, distinctive facial features, large head, infantile-onset drug-resistant epilepsy and severe psychomotor disability. The defining report states: "Affected children had large heads, infantile-onset intractable multifocal seizures and severe psychomotor retardation" ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/), Brain 2007). It is classed as an mTORopathy, a disorder of excess mTOR signalling ([PMID 34632383](https://pubmed.ncbi.nlm.nih.gov/34632383/), 2021).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0012611 (polyhydramnios, megalencephaly, and symptomatic epilepsy) |
| OMIM | 611087 (phenotype); 608626 (STRADA gene) |
| Orphanet | 500533 |
| MeSH | C567020 (supplementary concept) |
| UMLS / MedGen | C1970203 / 370203 |
| GARD / DOID | 0012913 / 0070511 |
| ICD-10 / ICD-11 | No specific code found |

Cross-references are from the [Mondo record in OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012611). The Orphanet mapping is Mondo's and was not checked on Orphanet itself.

**Synonyms:** PMSE; PMSE syndrome; Pretzel syndrome; LYK5 deficiency; STRADA-related megalencephaly. "Pretzel" refers to the posture: "The affected child lies in a particular position termed a 'Pretzel-like posture'" ([PMID 28658095](https://pubmed.ncbi.nlm.nih.gov/28658095/), 2017).

**Source of information:** published cases and one founder cohort, plus aggregated resources (Mondo, MedGen, ClinVar). It is not derived from EHR data.

---

## 2. Etiology

**Causal factor.** The cause is genetic: biallelic germline STRADA variants. The founder allele is a deletion of about 7.3 kb removing exons 9–13 ([PMID 23616120](https://pubmed.ncbi.nlm.nih.gov/23616120/)).

**Risk factors**
- **Genetic:** two carrier parents. Old Order Mennonite ancestry greatly raises prior risk, since about 4% of individuals in Ohio, Pennsylvania and New York are carriers ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)).
- **Consanguinity:** reported in the Indian-descent family ([PMID 30311510](https://pubmed.ncbi.nlm.nih.gov/30311510/)) and, per a secondary search extract, the Turkish family.
- **Environmental:** none identified.

**Protective factors and gene–environment interactions.** I found no protective variants, modifier alleles or gene–environment interactions. Sirolimus is a treatment rather than a natural protective factor.

---

## 3. Phenotypes

Frequencies are given only where a source stated them. "Listed" means the feature is annotated in [MedGen 370203](https://www.ncbi.nlm.nih.gov/medgen/370203) without a frequency.

### Prenatal and perinatal

| Feature | HPO term | Frequency / notes |
|---|---|---|
| Polyhydramnios | HP:0001561 (Polyhydramnios) | All affected pregnancies in the founder cohort [OMIM extract]; about 80% across cases per [PMID 28658095](https://pubmed.ncbi.nlm.nih.gov/28658095/) |
| Preterm labour / birth | HP:0001622 (Premature birth) | Associated in founder cohort ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)); frequency not retrieved |

### Neurological and developmental

| Feature | HPO term | Onset, severity, course, frequency |
|---|---|---|
| Seizures | HP:0001250 (Seizure) | Onset at 3–7 months in all founder-cohort patients [OMIM extract]; intractable in 100% (n = 16) of historical controls ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)) |
| Focal seizures | HP:0007359 (Focal-onset seizure) | Complex partial seizures in historical controls (same source) |
| Tonic-clonic seizures | HP:0002069 (Bilateral tonic-clonic seizure) | Same source |
| Infantile spasms | HP:0012469 (Infantile spasms) | About 16% of historical controls (same source); also in the Indian patient ([PMID 27170158](https://pubmed.ncbi.nlm.nih.gov/27170158/)) |
| Status epilepticus | HP:0002133 (Status epilepticus) | Recognised cause of death ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)) |
| Severe developmental delay | HP:0011344 (Severe global developmental delay) | All founder-cohort patients [OMIM extract] |
| Intellectual disability | HP:0010864 (Severe intellectual disability) | Lifelong, severe |
| Absent speech | HP:0001344 (Absent speech) | "all PMSE patients are mute" ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)) |
| Inability to walk | HP:0002540 (Inability to walk) | Four patients learned assisted walking, then regressed (search extract of the 2007 paper) |
| Hypotonia | HP:0001252 (Hypotonia) | Listed; also reported in non-founder cases |
| Megalencephaly / macrocephaly | HP:0001355 (Megalencephaly); HP:0000256 (Macrocephaly) | Macrocephaly in all but one founder-cohort child [OMIM extract] |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | Found at the single autopsy ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)); listed |
| Hydrocephalus | HP:0000238 (Hydrocephalus) | Noted in the MedGen definition |

### Craniofacial and musculoskeletal

All are listed in MedGen without frequency:
- HP:0000276 (Long face)
- HP:0000316 (Hypertelorism)
- HP:0000431 (Wide nasal bridge)
- HP:0000154 (Wide mouth)
- HP:0000194 (Open mouth)
- HP:0000179 (Thick lower lip vermilion)
- HP:0000215 (Thick upper lip vermilion)
- HP:0012371 (Hyperplasia of midface)
- HP:0000297 (Facial hypotonia)
- HP:0000486 (Strabismus)
- HP:0001533 (Slender build)
- HP:0001382 (Joint hypermobility), also described as marked laxity in the Indian boy ([PMID 27170158](https://pubmed.ncbi.nlm.nih.gov/27170158/))

Parker et al. also note "congenital absence of the anterior cruciate ligaments" as limiting gross motor function ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)).

### Systemic

| Feature | HPO term | Notes |
|---|---|---|
| Atrial septal defect | HP:0001631 (Atrial septal defect) | **Sources conflict:** 4 patients (25%) per a search extract of the 2007 paper; "one-third" per [PMID 28658095](https://pubmed.ncbi.nlm.nih.gov/28658095/). Can cause fatal heart failure |
| Diabetes insipidus | HP:0000873 (Diabetes insipidus) | Can cause fatal hypernatraemic dehydration ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)); frequency not retrieved |
| Nephrocalcinosis | HP:0000121 (Nephrocalcinosis) | Listed; also in the family with a frameshift variant ([PMID 28688840](https://pubmed.ncbi.nlm.nih.gov/28688840/)) |
| Feeding difficulty | HP:0011968 (Feeding difficulties) | Listed; tube feeding to day 40 in one neonate ([PMID 42596944](https://pubmed.ncbi.nlm.nih.gov/42596944/)) |
| Failure to thrive | HP:0001508 (Failure to thrive) | Indian patient ([PMID 27170158](https://pubmed.ncbi.nlm.nih.gov/27170158/)) |

**Quality of life.** I found no formal quality-of-life instrument data. The functional burden is severe. One child nearly 5 years old was non-ambulatory and nonverbal and needed 24-hour skilled nursing ([PMC13344308](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344308/)).

---

## 4. Genetic / Molecular Information

**Causal gene:** hgnc:30172 (STRADA); NCBI Gene 92335; OMIM 608626; 17q23.3; aliases LYK5, STRAD, STLK5, NY-BR-96 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/92335)).

### Published disease variants

| Variant | Type | Patients / ancestry | Source |
|---|---|---|---|
| Exons 9–13 deletion (~7.3 kb), homozygous | Truncating deletion | 16 Old Order Mennonite children in the original cohort | [PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/) |
| c.842dupA (p.D281fs), homozygous | Frameshift | 4-year-old Indian boy | [PMID 27170158](https://pubmed.ncbi.nlm.nih.gov/27170158/) |
| c.891dupC (p.C298Lfs*), homozygous | Frameshift | Turkish pedigree (variant details as cited in [PMC7227375](https://pmc.ncbi.nlm.nih.gov/articles/PMC7227375/)) | [PMID 28688840](https://pubmed.ncbi.nlm.nih.gov/28688840/) |
| Exons 7–9 deletion, homozygous | Deletion | Two sisters, nonconsanguineous parents | [PMID 30311510](https://pubmed.ncbi.nlm.nih.gov/30311510/) |
| Truncating variant (HGVS not retrieved) | Truncating | Two cases, Saudi centre | [PMID 33247513](https://pubmed.ncbi.nlm.nih.gov/33247513/) |
| c.792T>A (p.Ser264Arg), homozygous | Missense | One female patient | [PMID 33605605](https://pubmed.ncbi.nlm.nih.gov/33605605/) |
| p.(Ser264Arg); and a separate truncating variant | Missense; truncating | Two further patients | [PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/) |

A 2025 conference abstract reports a Mennonite fetus with homozygous c.471-1974_1047+2194del ([Genet Med Open, P853](https://www.gimopen.org/article/S2949-7744(25)01261-0/fulltext); search extract only). I could not confirm whether this is the founder deletion under different nomenclature.

### ClinVar

A STRADA search returned 48 records, which is not a clean pathogenic-only set. Of the 33 single-gene records I could check:
- 16 were pathogenic
- 6 were likely pathogenic
- 7 were variants of uncertain significance
- 1 was conflicting
- 3 had no classification

The pathogenic group is dominated by nonsense and frameshift variants. Examples are c.682C>T (p.Arg228Ter), c.1036C>T (p.Arg346Ter) and c.28C>T (p.Arg10Ter). Likely pathogenic entries are canonical splice variants, for example c.36+1G>A and c.37-1G>C. Most have a single submitter ([ClinVar query](https://www.ncbi.nlm.nih.gov/clinvar/?term=STRADA%5Bgene%5D)).

### Functional consequence and genotype–phenotype

- The mechanism is **loss of function**, and all reported disease variants are germline.
- p.(Ser264Arg) "impaired SPS1 function" when modelled in the yeast homolog ([PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/)).
- That report describes "a peculiar electroclinical phenotype with a relatively mild epilepsy course" with the missense variant. An earlier patient with the same variant was described as typical PMSE ([PMID 33605605](https://pubmed.ncbi.nlm.nih.gov/33605605/)). Any milder missense effect is therefore unproven.

**Not available:** gnomAD allele frequencies (not retrieved); modifier genes and disease-specific epigenetic changes (none found). Large chromosomal abnormalities are not a recognised cause.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause was identified. This is a monogenic disorder, so these categories are not applicable to causation.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic STRADA loss-of-function variants** lead to absent or non-functional STRADα pseudokinase. *Demonstrated genetically.*
2. **Loss of STRADα** results in failure to hold LKB1 (STK11) in the cytoplasm, causing abnormal nuclear LKB1. *Demonstrated in human PMSE cortex and mouse cells* ([PMID 20424326](https://pubmed.ncbi.nlm.nih.gov/20424326/)).
3. **Mislocalised LKB1** leads to reduced restraint of mTORC1, presumably through weaker LKB1–AMPK–TSC signalling. *The AMPK–TSC link is inferred here; I did not retrieve direct proof in patient tissue.*
4. **mTORC1 hyperactivity** results in raised phospho-S6, phospho-4EBP1 and p70S6K signalling. *Demonstrated in human brain and organoids.*
5. **The mechanism then branches:**
   - **5a. Progenitor branch:** leads to excess neural stem cell expansion, delayed neurogenesis and more outer radial glia, which results in megalencephaly. *Demonstrated in organoids; inferred for the fetus.*
   - **5b. Cell growth branch:** leads to enlarged neurons (cytomegaly), which adds to brain overgrowth. *Demonstrated.*
   - **5c. Migration branch:** leads to heterotopic neurons and disrupted cortical layering. *Demonstrated in mouse; seen in human tissue.*
   - **5d. Interneuron branch:** leads to fewer cortical inhibitory interneurons and more in the striatum. *Demonstrated in mice and one human brain.*
   - **5e. Excitability branch:** leads to a lower action-potential threshold. *Demonstrated in patient-derived neurons.*
6. **Branches 5b–5e** lead to infantile-onset drug-resistant epilepsy. *Inferred, but supported by the seizure response to sirolimus.*
7. **Abnormal circuits plus ongoing seizures** result in severe developmental disability. *Inferred.*
8. **Separate systemic branch:** STRADA loss leads to polyhydramnios, diabetes insipidus, nephrocalcinosis and atrial septal defect. *Mechanism unknown. A renal tubular or fetal polyuria basis for polyhydramnios is plausible but not demonstrated in anything I retrieved.*

### Evidence by step

**Protein function (in vitro)**
- STRAD is a STE20-like pseudokinase that activates LKB1 and moves it from nucleus to cytoplasm ([PMID 12805220](https://pubmed.ncbi.nlm.nih.gov/12805220/)).
- "MO25alpha enhances the formation of the LKB1-STRADalpha complex in vivo, stimulating the catalytic activity of LKB1 approximately 10-fold" ([PMID 14517248](https://pubmed.ncbi.nlm.nih.gov/14517248/)).
- Structurally, "STRADalpha adopts a closed conformation typical of active protein kinases and binds LKB1 as a pseudosubstrate" ([PMID 19892943](https://pubmed.ncbi.nlm.nih.gov/19892943/)).
- "STRADalpha inhibits import of LKB1 by competing with importin-alpha for binding to LKB1". It also links LKB1 to the exporters CRM1 and exportin-7 ([PMID 18256292](https://pubmed.ncbi.nlm.nih.gov/18256292/)).
- "STRADalpha, but not STRADbeta, is responsible for LKB1 protein stability" ([PMID 24594058](https://pubmed.ncbi.nlm.nih.gov/24594058/)). This may explain why the paralog does not compensate (my inference).

**mTORC1 activation (human tissue and mouse)**
- "the aberrant nuclear accumulation of LKB1 caused by STRADalpha deficiency contributes to hyperactivation of mTORC1 signaling" ([PMID 20424326](https://pubmed.ncbi.nlm.nih.gov/20424326/)).
- Autopsy showed abundant phospho-S6 labelling in frontal cortex, basal ganglia, hippocampus and spinal cord ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)).

**Progenitor expansion (patient-derived organoids)**
- "megalencephaly in PMSE arises from the expansion of neural stem cells in early corticogenesis" ([PMID 33619909](https://pubmed.ncbi.nlm.nih.gov/33619909/)).
- PMSE organoids were about 35% larger by day 12. Ki67+ cells were 13.7% versus 8.9% in controls. Primary cilia were abnormal, and the rosette increase depended on Wnt pathway activation ([PMC8364481](https://pmc.ncbi.nlm.nih.gov/articles/PMC8364481/)).
- STRADA-knockout dorsal and ventral organoids confirmed delayed neurogenesis and expanded outer radial glia: "Inhibition of the mTOR pathway with rapamycin rescues most phenotypes" ([PMID 41791387](https://pubmed.ncbi.nlm.nih.gov/41791387/), 2026).
- **The two organoid studies conflict on cell death.** Patient lines showed more (12.6% vs 5.4% active caspase-3+), whereas knockout organoids showed less, and rapamycin did not correct it ([preprint, PMC12132401](https://pmc.ncbi.nlm.nih.gov/articles/PMC12132401/)).

**Migration**
- Rapamycin or the p70S6K inhibitor PF-4708671 prevented the migration defect in mouse neural progenitors. Rapamycin also rescued layering and heterotopia in mouse cortex ([PMID 23616120](https://pubmed.ncbi.nlm.nih.gov/23616120/)).

**Interneurons and transcriptomics (2026)**
- Strada-/- mice and one human PMSE brain showed "a reduction of multiple IN subtypes in the cerebral cortex and a corresponding increase in the striatum" ([PMID 42946146](https://pubmed.ncbi.nlm.nih.gov/42946146/)).
- RNA-seq in that study showed raised interneuron genes such as *Dlx2* in striatum. *Lamp5* and *Cryab* were altered in developing cortex.

**Excitability**
- Patient iPSC-derived neurons were larger, with higher input resistance, a depolarised resting potential and a lower action-potential threshold ([PMID 32457579](https://pubmed.ncbi.nlm.nih.gov/32457579/)).

**Tissue damage**
- The single published autopsy showed white-matter vacuolisation and astrocytosis ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)).

**Not found:** primary immune involvement, metabolic enzyme defect, proteomics, metabolomics, lipidomics, spatial transcriptomics, or disease-specific CRISPR screens.

### Suggested ontology terms

- **Biological process:**
  - GO:0038202 (TORC1 signaling)
  - GO:1904262 (negative regulation of TORC1 signaling)
  - GO:0006611 (protein export from nucleus)
  - GO:0008361 (regulation of cell size)
  - GO:0022008 (neurogenesis)
  - GO:0001764 (neuron migration)
  - GO:0021853 (cerebral cortex GABAergic interneuron migration)
  - GO:0021987 (cerebral cortex development)
  - GO:0030010 (establishment of cell polarity)
  - GO:0060070 (canonical Wnt signaling pathway)
  - GO:0060271 (cilium assembly)
- **Cell types:**
  - CL:0011020 (neural progenitor cell)
  - CL:0000681 (radial glial cell)
  - CL:0010012 (cerebral cortex neuron)
  - CL:0000679 (glutamatergic neuron)
  - CL:0010011 (cerebral cortex GABAergic interneuron)
  - CL:0000127 (astrocyte)
- **Interacting genes:** hgnc:11389 (STK11); hgnc:20292 (CAB39, encoding MO25α); hgnc:3942 (MTOR)

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain), especially UBERON:0000956 (cerebral cortex) and UBERON:0002316 (white matter).
- **Other brain sites:** UBERON:0000369 (corpus striatum), UBERON:0002285 (telencephalic ventricle), UBERON:0014940 (cerebral cortex subventricular zone) and UBERON:0004023 (ganglionic eminence, the interneuron source modelled by ventral organoids).
- **Secondary organs:** UBERON:0000948 (heart; atrial septal defect) and UBERON:0002113 (kidney; nephrocalcinosis).
- **Pregnancy compartment:** UBERON:0000173 (amniotic fluid).
- **Body systems:** nervous, cardiovascular, renal/endocrine water balance, and musculoskeletal.
- **Subcellular:** GO:0005634 (nucleus; abnormal LKB1 accumulation), GO:0005737 (cytoplasm) and GO:0005929 (cilium).
- **Lateralisation:** the germline cause and generalised megalencephaly imply bilateral, diffuse involvement. This is inferred; I found no formal lateralisation study.

---

## 8. Temporal Development

- **Onset:** prenatal. Polyhydramnios and preterm labour come first, and seizures typically begin at 3–7 months [OMIM extract]. One case report mentions neonatal seizures ([PMID 35131504](https://pubmed.ncbi.nlm.nih.gov/35131504/)).
- **Course:** chronic and lifelong. No formal staging exists. A practical sequence is a fetal phase, an infantile epilepsy phase, then chronic severe disability with possible motor regression.
- **Remission:** before sirolimus, "no PMSE patient in the Mennonite community had achieved freedom from seizures" ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)).
- **Critical window:** cortical defects arise during fetal neurogenesis. Pan et al. conclude that "mTOR inhibition during fetal brain development could be a potential therapeutic strategy in STRADA deficiency" ([PMID 41791387](https://pubmed.ncbi.nlm.nih.gov/41791387/)). For epilepsy, the first months of life before seizure onset are the tested window.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** appears complete in founder homozygotes, but it has not been formally measured.
- **Expressivity:** largely homogeneous. Epilepsy severity may vary with the missense variant.
- **Prevalence and incidence:** no measured figure was found. A 2026 report states "Fewer than 100 individuals with PMSE have been identified worldwide" ([PMC13344308](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344308/)). A search extract of the GARD record shows a US estimate of 1,000 patients, which looks inconsistent with this and should not be relied on.
- **Carrier frequency:** 4 of 100 healthy Lancaster County Old Order Mennonite controls carried the deletion [OMIM extract]. Under random mating, a 4% carrier rate implies about 1 affected birth in 2,500 within that community. *This is my calculation, not a published figure.*
- **Founder effect:** strong, for the exon 9–13 deletion.
- **Geography:** Mennonite communities in Ohio, Pennsylvania and New York, plus Canada ([PMID 35131504](https://pubmed.ncbi.nlm.nih.gov/35131504/)). Sporadic families have been reported in Indian, Turkish and Saudi settings and elsewhere.
- **Sex ratio:** no sex bias is expected for an autosomal recessive disorder. I found no formal ratio.
- **Anticipation and germline mosaicism:** not reported; anticipation is not expected with this mechanism.

---

## 10. Diagnostics

**Clinical suspicion.** Consider PMSE with otherwise unexplained polyhydramnios, a large head and infantile epilepsy, especially with Mennonite ancestry. No consensus diagnostic criteria were found.

**Imaging**
- Prenatal ultrasound shows polyhydramnios. Fetal NCIT:C16809 (Magnetic Resonance Imaging) in one case showed macrocephaly and an enlarged cavum septum pellucidum of 14 mm ([PMC13344308](https://pmc.ncbi.nlm.nih.gov/articles/PMC13344308/)).
- Postnatal imaging may show megalencephaly and ventriculomegaly.
- Echocardiography and renal ultrasound are reasonable given the cardiac and renal findings. *This is my inference, not a guideline.*

**Laboratory.** Serum sodium and osmolality monitoring is logical given deaths from hypernatraemic dehydration (inference). No validated blood biomarker was found.

**EEG.** Seizures are described as multifocal. I could not retrieve specific EEG patterns.

**Pathology.** Findings are cytomegaly, heterotopic neurons, white-matter vacuolisation, astrocytosis and phospho-S6 positivity.

**Genetic testing**
1. **Known founder ancestry:** targeted testing for the exon 9–13 deletion. Targeted parental testing shortened the diagnostic process and lowered cost in one Mennonite family ([PMID 35131504](https://pubmed.ncbi.nlm.nih.gov/35131504/)).
2. **Unknown ancestry:** NCIT:C101295 (Whole Exome Sequencing) or an epilepsy/megalencephaly panel, with **copy-number analysis**, because two published alleles are multi-exon deletions.
3. **Chromosomal microarray:** may show homozygosity across 17q rather than the small deletion itself. This happened in the 2026 prenatal case. Array CGH was normal in both patients in [PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/) (search extract).
4. **NCIT:C101294 (Whole Genome Sequencing):** useful when exome testing is negative or for deletion breakpoints (inference).
5. **Missense variants:** functional support such as the yeast SPS1 assay may help.

Exome yield is very low outside founder groups. No other biallelic case was seen in about 6,000 consecutive clinical exomes ([PMID 27170158](https://pubmed.ncbi.nlm.nih.gov/27170158/)). Mitochondrial, repeat-expansion, FISH and karyotype tests have no specific role.

**Differential diagnosis** (seizure rates from [PMID 34632383](https://pubmed.ncbi.nlm.nih.gov/34632383/))

| Condition | Distinguishing points |
|---|---|
| MONDO:0001734 (tuberous sclerosis) | Cortical tubers; epilepsy in 80–90% of clinically ascertained cases |
| MONDO:0017623 (PTEN hamartoma tumor syndrome) | Seizures uncommon in Cowden syndrome, about 25% in Bannayan-Riley-Ruvalcaba syndrome |
| MONDO:0019375 (megalencephaly-polymicrogyria-postaxial polydactyly-hydrocephalus syndrome) | Polymicrogyria; seizures in 47% (AKT3) |
| Megalencephaly-capillary malformation syndrome (PIK3CA) | Megalencephaly with polymicrogyria; seizures in 20% |
| Smith-Kingsmore syndrome (germline MTOR) | Megalencephaly; seizures in 73.9% |

**Screening.** Cascade and carrier testing are feasible in founder communities. I found no evidence of inclusion in routine newborn screening.

---

## 11. Outcome / Prognosis

- **Mortality:** "Thirty-eight percent (N = 16) of affected children died during childhood (ages 7 months to 6 years)" ([PMID 17522105](https://pubmed.ncbi.nlm.nih.gov/17522105/)). This equals 6 of 16. One review gives "4 (38%)", which is arithmetically inconsistent.
- **Causes of death:** status epilepticus, congestive heart failure due to atrial septal defect, and hypernatraemic dehydration due to diabetes insipidus (same source).
- **Survival into adulthood:** documented. Historical patients ranged from 7 months to 28 years ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/)). No formal life expectancy or 5- or 10-year survival figure exists.
- **With sirolimus:** no deaths among five treated children, but numbers and follow-up were small.
- **Disability:** severe, with absent speech and limited mobility. Seizure control improves more than development does.
- **Prognostic factors:** no validated model. Plausible factors are cardiac defect, water-balance disturbance, status epilepticus and early sirolimus (inference).

---

## 12. Treatment

### Sirolimus (mTORC1 inhibitor): the main targeted therapy

Terms: NCIT:C1212 (Sirolimus); CHEBI:9168 (sirolimus).

**Postnatal cohort** ([PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/); five Mennonite children, compared with 16 historical controls)

| Item | Finding |
|---|---|
| Mean start age | 4.8 ± 2.2 months (range 3–8) |
| Target trough | 5–15 ng/ml |
| Seizures | Stopped in 4 of 5 in the previous 12 months (P < 0.001) |
| Infantile spasms | None, versus about 16% of controls |
| Antiseizure drugs | One or two, versus at least three in controls |
| Development | Better receptive language; "no clear effect on expressive language, gross motor function, or adaptive learning" |
| Safety | "well tolerated without serious adverse events causing cessation of therapy" |

*Limits:* very small, non-randomised, and the controls were older.

**Supporting reports.** One of two siblings improved ([PMID 30311510](https://pubmed.ncbi.nlm.nih.gov/30311510/)). Another patient had "a favorable response to early treatment with sirolimus" ([PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/)).

**Prenatal use (single case, 2026)** ([PMID 42596944](https://pubmed.ncbi.nlm.nih.gov/42596944/))
- Maternal sirolimus began at 35+6 weeks with a 20 mg load, then 6–8 mg/day.
- Amniotic fluid index fell from 36.1 to 26.2 cm. Head circumference fell from the 89th to the 35th percentile.
- Birth was at 39+1 weeks. Cord sirolimus was 3.9 mcg/L versus 3.4 mcg/L in the mother.
- The first seizure came at 4.5 months, "coincident with subtherapeutic trough levels".
- At nearly 5 years the child had severe delay. The authors call the neurological outcome "unchanged from the natural history of PMSE".
- They propose a Phase I/II trial starting at 20–24 weeks. Causality is not established.

### Other management

| Treatment | Term | Notes |
|---|---|---|
| Antiseizure drugs | NCIT:C64172 (Anticonvulsant Therapy) | Insufficient alone in historical patients |
| Oxcarbazepine | NCIT:C47643 (Oxcarbazepine); CHEBI:7824 (oxcarbazepine) | Used in the 2026 case |
| Valproate | NCIT:C29536 (Valproic Acid); CHEBI:39867 (valproic acid) | Used for breakthrough seizures at age 4 |
| Therapeutic amniotic fluid removal | No NCIT term found | 1,200 mL removed in the 2026 case |
| Supportive care | NCIT:C15747 (Supportive Care) | Feeding, hydration, nursing |
| Rehabilitation | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) | Reasonable by need; no PMSE trials found |

**Practical points (inference, not guideline):** give early attention to fluid balance, screen the heart and kidneys, and monitor sirolimus troughs alongside interacting antiseizure drugs.

**Not found:** gene, cell or RNA therapy; immunotherapy; PMSE-specific everolimus outcomes (CHEBI:68478, everolimus); epilepsy surgery outcomes; PMSE pharmacogenomics; a treatment guideline. ClinicalTrials.gov could not be accessed, so the absence of an NCT number here does **not** mean no trial exists.

---

## 13. Prevention

- **Primary:** carrier testing and NCIT:C15240 (Genetic Counseling). Carrier couples have a 25% risk per pregnancy under standard autosomal recessive inheritance. Prenatal diagnosis by NCIT:C52009 (Amniocentesis) has been done ([PMID 42596944](https://pubmed.ncbi.nlm.nih.gov/42596944/)). Preimplantation testing is possible in principle, but I found no PMSE report.
- **Secondary:** early molecular diagnosis, ideally before seizures start. In the Canadian family, prenatal recognition led to early treatment of neonatal seizures ([PMID 35131504](https://pubmed.ncbi.nlm.nih.gov/35131504/)).
- **Tertiary:** preventing status epilepticus, dehydration and heart failure, since these are the documented causes of death.
- **Prophylaxis:** pre-symptomatic sirolimus is promising but rests on very small numbers.
- **Immunisation, behavioural and environmental measures:** no disease-specific role found.

---

## 14. Other Species / Natural Disease

- I found no naturally occurring PMSE in animals. OMIA was not searched, so this is not a confirmed absence.
- **Orthologs:** mouse *Strada*, NCBI Gene 72149, chromosome 11 (NCBITaxon:10090, Mus musculus). The yeast homolog used in functional work is *SPS1*.
- **Conservation:** mouse and human loss both produce mTORC1 hyperactivity, abnormal LKB1 location and migration defects ([PMID 20424326](https://pubmed.ncbi.nlm.nih.gov/20424326/)). The Ser264 position is conserved in yeast (search extract of [PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/)).
- **Zoonotic or cross-species transmission:** not applicable.

---

## 15. Model Organisms

| Model | Recapitulates | Does not capture / limits | Source |
|---|---|---|---|
| Germline *Strada*-/- mouse (founder-equivalent deletion) | Ventriculomegaly (5/5), ectopic white-matter neurons (5/5), hypotonia, tremor, perinatal death | Gross layering normal; seizures not seen, sample too small; "only eight Strada-/- animals survived past P5" from more than 100 litters | [PMID 32457579](https://pubmed.ncbi.nlm.nih.gov/32457579/) |
| *Strada*-/- mouse, interneuron study | Fewer cortical and more striatal interneurons | Rescue not reported in the abstract | [PMID 42946146](https://pubmed.ncbi.nlm.nih.gov/42946146/) |
| In utero shRNA knockdown, mouse cortex | Malformation, mTORC1 activation, nuclear LKB1; rapamycin rescue | Focal and acute, not germline | [PMID 20424326](https://pubmed.ncbi.nlm.nih.gov/20424326/), [PMID 23616120](https://pubmed.ncbi.nlm.nih.gov/23616120/) |
| CRISPR *Strada* N2a cells | Enhanced mTOR signalling | Cell line only | [PMID 32457579](https://pubmed.ncbi.nlm.nih.gov/32457579/) |
| Patient iPSC-derived neurons | Cytomegaly, mTOR activation, altered excitability | Few patient lines | [PMID 32457579](https://pubmed.ncbi.nlm.nih.gov/32457579/) |
| Patient cortical organoids | Overgrowth, delayed neurogenesis, cilia defects | Two patients; both lines carried acquired or other copy-number gains (3q, 12p), a possible confounder | [PMC8364481](https://pmc.ncbi.nlm.nih.gov/articles/PMC8364481/) |
| Isogenic STRADA-knockout dorsal/ventral organoids | Overgrowth, outer radial glia expansion, interneuron shift; rapamycin rescue of most features | No full brain architecture or systemic organs | [PMID 41791387](https://pubmed.ncbi.nlm.nih.gov/41791387/) |
| Patient fibroblasts | Migration defect rescued by rapamycin | Non-neuronal | [PMC3720125](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720125/) |
| Yeast *SPS1* assay | Tests missense pathogenicity | No tissue phenotype | [PMID 37722301](https://pubmed.ncbi.nlm.nih.gov/37722301/) |

**Best uses:** organoids for megalencephaly timing and drug windows, mice for migration and interneurons, and yeast for variant interpretation. I found no model that explains the polyhydramnios, diabetes insipidus, cardiac or renal features. MGI and IMSR were not searched for strain availability.

---

## Key Uncertainties for Curation

1. **Feature frequencies** rest on 16 founder-cohort patients. The sources disagree on atrial septal defect (25% vs one-third) and polyhydramnios (100% vs about 80%).
2. **Name versus phenotype.** Evers et al. question "if the current designation as PMSE depicts the most important clinical features" ([PMID 28688840](https://pubmed.ncbi.nlm.nih.gov/28688840/)).
3. **The sirolimus benefit is best supported for seizures.** Developmental benefit is limited and unproven.
4. **The AMPK–TSC step and the entire systemic branch are inferred.** Annotate them as such.
5. **Items to verify at source before entry:** the OMIM extracts, gnomAD frequencies, Orphanet prevalence, ClinicalTrials.gov, and full-text clinical tables from PMIDs 17522105, 30311510 and 33247513.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 11 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 12 |
| References weighed for topical relevance | 24 |
| On topic | 15 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:19892943` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1093/braincomms/fcab222&resultType=core&format=json` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28658095` *(abstract only)*: "The affected child lies in a particular position termed a 'Pretzel-like posture'"
  - Text part not found as substring: 'The affected child lies in a particular position termed a 'Pretzel-like posture'' (note: only abstract available for PMID:28658095, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:12805220` (3 mentions) - Activation of the tumour suppressor kinase LKB1 by the STE20-like pseudokinase STRAD.
  - shared terms: cell, gene
- `PMID:14517248` (3 mentions) - MO25alpha/beta interact with STRADalpha/beta enhancing their ability to bind, activate and localize LKB1 in the cytoplasm.
  - shared terms: cell
- `PMID:18256292` (3 mentions) - STRADalpha regulates LKB1 localization by blocking access to importin-alpha, and by association with Crm1 and exportin-7.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `pmse`, `strada`, `patient`, `seizure`, `variant`, `found`, `megalencephaly`, `epilepsy`, `feature`, `brain`, `sirolimus`, `extract`, `cell`, `gene`, `neuron`, `polyhydramnio`, `cause`, `deletion`, `mtorc1`, `severe`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC13344308`: "Antenatal diagnosis and maternal sirolimus treatment of polyhydramnios, megalencephaly, and symptomatic epilepsy (PMSE) syndrome"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13083799`: "Delayed forebrain excitatory and inhibitory neurogenesis in STRADA-related megalencephaly via mTOR hyperactivity"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC8364481`: "STRADA-mutant human cortical organoids model megalencephaly and exhibit delayed neuronal differentiation"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC7227375`: "Multimodal Analysis of STRADA Function in Brain Development"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC3720125`: "Rapamycin prevents seizures after depletion of STRADA in a rare neurodevelopmental disorder"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC2860905`: "STRADalpha deficiency results in aberrant mTORC1 signaling during corticogenesis in humans and mice"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC4189645`: "Rational therapy from bench to bedside for a rare epilepsy"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC12945743`: "Mechanistic Target of Rapamycin and Megalencephaly: Novel Research Strategies for Therapeutic Discovery"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC3720125`: "all PMSE patients are mute"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMID:19892943`: "STRADalpha adopts a closed conformation typical of active protein kinases and binds LKB1 as a pseudosubstrate"
  - Reference did not resolve, so the quote could not be checked
- `PMC:PMC3720125`: "no PMSE patient in the Mennonite community had achieved freedom from seizures"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13344308`: "Fewer than 100 individuals with PMSE have been identified worldwide"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 86 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 75 |
| Terms named correctly | 71 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0004023` (1 mention) - the report calls it "ganglionic eminence, the interneuron source modelled by ventral organoids"; UBERON calls it **ganglionic eminence**
- `UBERON:0000948` (1 mention) - the report calls it "heart; atrial septal defect"; UBERON calls it **heart**
- `GO:0005634` (1 mention) - the report calls it "nucleus; abnormal LKB1 accumulation"; GO calls it **nucleus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002113` (1 mention) - the report calls it "kidney; nephrocalcinosis"; UBERON calls it **kidney**