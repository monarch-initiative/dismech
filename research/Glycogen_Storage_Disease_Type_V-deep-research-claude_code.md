---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:45:13.104064'
end_time: '2026-12-09T19:50:13.347699'
duration_seconds: 300.24
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Glycogen Storage Disease Type V
  mondo_id: MONDO:0009293
  category: Mendelian
  causal_genes: PYGM
  omim_id: not recorded
  synonyms: McArdle disease; Myophosphorylase deficiency; Muscle glycogen phosphorylase
    deficiency; GSD due to muscle glycogen phosphorylase deficiency; GSD type V; GSD
    type 5; Glycogenosis type V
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
  web_search_requests: 45
  num_turns: 54
  total_cost_usd: 2.01955622
  session_id: ae9addce-3be5-4316-883f-70b4981e3da4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 85
  retrieval_calls: 83
  assistant_text_blocks: 3
citation_count: 44
reference_validation:
  total_references: 41
  verified: 32
  not_found: 0
  unverifiable: 9
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 7
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:17630210
  - DOI:10.1073/pnas.1703338114
  - PMID:33234167
  quotes_not_checkable: 4
  relevance_assessed: 32
  on_topic: 26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 18
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 12
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009293
    reported_labels:
    - if available
    - glycogen storage disease V
    ontology_label: glycogen storage disease V
  labels_variant: 3
  not_configured: 4
  not_configured_terms:
  - ORPHA:368
  - DOID:2746
  - MGI:97830
  - OMIA:001139
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glycogen Storage Disease Type V
- **MONDO ID:** MONDO:0009293 (if available)
- **Causal gene(s):** PYGM
- **OMIM:** not recorded
- **Synonyms:** McArdle disease; Myophosphorylase deficiency; Muscle glycogen phosphorylase deficiency; GSD due to muscle glycogen phosphorylase deficiency; GSD type V; GSD type 5; Glycogenosis type V
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glycogen Storage Disease Type V** covering all of the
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

Fetch tools are blocked by the proxy here, so I'm switching to web search alone to gather sources and identifiers for the McArdle disease report.

Still gathering sources (only web search works here). One more round covers diagnostics, mechanism details and a few ontology IDs, then I'll write the report.

# Glycogen Storage Disease Type V (McArdle disease): research report

**Scope and method.** This report covers MONDO:0009293, glycogen storage disease type V, also called McArdle disease. It is caused by biallelic loss-of-function variants in **PYGM** (HGNC:9726 (PYGM)), the gene for muscle glycogen phosphorylase (myophosphorylase).

In this session, direct database access (PubMed, OLS, OMIM, Orphanet, ClinVar, ClinicalTrials.gov, GeneReviews) was blocked by the network proxy. All facts below come from web-search snippets of those resources and of the primary papers.

- **PMIDs.** Each PMID is given as it appeared in a PubMed or PubMed-mirror URL. Where a PMID came only from a third-party link (e.g., QxMD), it is marked "(PMID per QxMD; unverified)".
- **Quotes.** Quoted text is abstract text as returned by search snippets.
- **Ontology IDs.** IDs are given only where a search result showed the ID–label pair. Many requested terms could not be verified and are left without an ID. No NCIT term could be verified.

---

## 1. Disease information

**Overview.** McArdle disease is a pure skeletal-muscle glycogenosis. The muscle isoform of glycogen phosphorylase (GP-MM) is missing, so muscle cannot break glycogen down to glucose-1-phosphate. This blocks glycogen-derived glycolytic ATP during exercise.

OMIM's mirrored text describes GSD5 as "an autosomal recessive metabolic disorder characterized by onset of exercise intolerance and muscle cramps in childhood or adolescence" ([OMIM 232600 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/232600)). MedGen/GeneReviews describe "exercise intolerance manifested by rapid fatigue, myalgia, and cramps in exercising muscles", and say that most patients improve their exercise tolerance through the "second-wind" phenomenon ([MedGen 5341](https://ncbi.nlm.nih.gov/medgen/5341)).

The disease was first described by Brian McArdle at Guy's Hospital in a 30-year-old man whose blood lactate did not rise after exercise ([McArdle 1951 PDF, Clin Sci](https://neuromuscular.wustl.edu/pics/people/patients/McArdle1951.pdf); PMID not retrieved). The enzyme defect was identified in 1959 by Mommaerts et al. and separately by Schmid and Mahler ([PMC2949320](https://pmc.ncbi.nlm.nih.gov/articles/PMC2949320)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0009293 (glycogen storage disease V) | [MedGen 5341](https://ncbi.nlm.nih.gov/medgen/5341) |
| OMIM (disease) | 232600, "Glycogen storage disease V; GSD5" | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/232600) |
| OMIM (gene) | *608455 PYGM | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/608455) |
| Orphanet | ORPHA:368 | [MedGen](https://ncbi.nlm.nih.gov/medgen/5341), [OMIM](https://https.ncbi.nlm.nih.gov/omim/232600) |
| ICD-10-CM | E74.04 (parent E74.0) | [Disease Ontology DOID:2746](https://disease-ontology.org/term/DOID:2746); [Socialstyrelsen](https://socialstyrelsen.se/kunskapsstod-och-regler/omraden/sallsynta-halsotillstand/om-kunskapsdatabasen/sok-bland-sallsynta-halsotillstand/mcardles-sjukdom/) |
| ICD-11 | 5C51.3 | [KEGG H01762](https://www.kegg.jp/entry/H01762) |
| SNOMED CT | 55912009 | [OMIM](https://https.ncbi.nlm.nih.gov/omim/232600) |
| Disease Ontology | DOID:2746 | [DO](https://disease-ontology.org/term/DOID:2746) |
| MeSH | Glycogen Storage Disease Type V. The descriptor ID was not retrieved. | — |

**Synonyms.** McArdle disease; myophosphorylase deficiency; muscle glycogen phosphorylase deficiency; GSD V / GSD5; glycogenosis type V.

**Data provenance.** The knowledge base draws on aggregated disease-level resources (OMIM, Orphanet, GeneReviews, MONDO). It also draws on patient-level registries:

- the Spanish national registry (239 cases to 2010; PMID 22250184);
- the EUROMAC European registry (269 GSD V patients; PMID 33234167);
- case series.

---

## 2. Etiology

**Causal factor.** The disease is genetic (monogenic). It is caused by biallelic pathogenic PYGM variants and inherited as an autosomal recessive trait ([MedlinePlus](https://medlineplus.gov/genetics/condition/glycogen-storage-disease-type-v)). The Spanish registry found two mutant PYGM alleles in 99.6% of cases (PMID 22250184; via secondary summary).

**Genetic risk factors / causal variants**

- **p.Arg50Ter (c.148C>T; historically "R49X"/codon 49).** Tsujino et al. 1993 (PMID 8316268) reported that "the most common mutation is the substitution of thymine for cytosine at codon 49". In their series, 18 patients were homozygous for this stop codon ([search summary](https://www.qxmd.com/r/8316268)). ClinVar classifies it as pathogenic (Variation ID 2298). It accounts for about 43–78% of alleles in European cohorts and is rare in Asian populations ([PMC8958908](https://pmc.ncbi.nlm.nih.gov/articles/PMC8958908)).
- **Spanish 2016 update.** About 55% of mutated alleles were p.R50X, about 10% p.W798R and about 9% p.G205S (Santalla et al. 2017, BMC Genomics 18(Suppl 8):819, DOI 10.1186/s12864-017-4188-2; PMID not retrieved).
- **EUROMAC.** The registry identified 16 novel pathogenic variants not in HGMD (PMID 33234167).

**Modifier genes**

- **ACE insertion/deletion (I/D) polymorphism.** This is the best-supported modifier.
  - Martinuzzi et al. 2003 (n=47) found "a highly significant (p < 0.01) association between ACE genotype and clinical severity", with severity correlating with the number of D alleles (PMID per QxMD 12666117; unverified).
  - Rubio et al. 2007 (Spanish cohort, n=99) found a "significant correlation… (exact two-sided P<0.0001) between the number of D alleles of the ACE gene and the disease severity score" ([PMID 17630210](https://www.pubmed.gov/17630210/)).
- **Residual activity from splice variants.** Splice mutations that preserve some myophosphorylase activity ameliorate the phenotype ([PMID 19433441](https://pubmed.ncbi.nlm.nih.gov/19433441/)). Haller & Vissing showed that a patient with 3% residual activity "virtually eliminates" the spontaneous second wind (PMID per QxMD 12223025).

**Environmental and other risk factors.** Disease occurrence is entirely genetic. Symptoms and complications are triggered by:

- intense isometric or dynamic exercise;
- physical inactivity and deconditioning;
- possibly fasting or low-carbohydrate status (inferred from the effects of carbohydrate feeding).

Sex: Rubio 2007 reported that "disease severity was significantly worse in women" (PMID 17630210). The larger Spanish registry, however, found that presentation was "similar in men and women and worsened with age" (PMID 22250184).

**Protective factors**

- Regular aerobic conditioning (PMID 16718692; PMID 35320153).
- Carbohydrate intake before exercise (PMID 14695410).
- The ACE I allele (inverse of the D-allele effect).
- Residual enzyme activity from splice alleles (PMID 19433441).

No GWAS-level protective variants were found.

**Gene–environment interaction.** Genotype is necessary but not sufficient for complications. Physically active patients were "more likely to report an improvement after a 4-year period in the clinical course of the disease than their inactive peers" (Santalla 2017). This is a GxE effect: the inherited enzyme block interacts with activity level and fuel availability.

---

## 3. Phenotypes

| Phenotype | Suggested HPO term | Type | Frequency / characteristics | Source |
|---|---|---|---|---|
| Exercise intolerance (rapid fatigue, tachycardia in first minutes of exercise) | HP:0003546 (Exercise intolerance) | Symptom | Essentially universal; childhood onset, often diagnosed in adulthood; episodic, triggered by exercise | [MedGen](https://ncbi.nlm.nih.gov/medgen/5341) |
| "Second wind" (symptoms ease after ~7–10 min of exercise) | No verified term | Sign | Seen in all GSD V patients; HR falls 35±3 bpm between minutes 7 and 15 | Vissing & Haller 2003, Ann Neurol 54:539 (DOI 10.1002/ana.10725) |
| Exercise-induced cramps / contractures | HP:0003710 (Exercise-induced muscle cramps); HP:0003394 (Muscle spasm) | Symptom | Very common; episodic | [PMC8958908 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8958908/table/MCS006173THOTB1) |
| Myalgia | HP:0003326 (Myalgia) | Symptom | Very common | [MedGen](https://ncbi.nlm.nih.gov/medgen/5341) |
| Rhabdomyolysis | HP:0003201 (Rhabdomyolysis) | Sign / lab | About 50% | [MedlinePlus](https://medlineplus.gov/genetics/condition/glycogen-storage-disease-type-v) |
| Myoglobinuria (burgundy urine) | HP:0002913 (Myoglobinuria) | Sign | ~50% (Spanish registry 50–51%) | PMID 22250184; [PMC11421864](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11421864/) |
| Acute renal failure | No verified HP ID ("Acute kidney injury" could not be confirmed) | Complication | 4–6% in Spanish data. MedlinePlus says half of those with myoglobinuria develop kidney failure, which looks like an overestimate compared with registry data. | Santalla 2017; [MedlinePlus](https://medlineplus.gov/genetics/condition/glycogen-storage-disease-type-v) |
| Elevated serum CK at rest | HP:0003236 (Elevated circulating creatine kinase concentration) | Lab | Most patients; normal in a minority | PMID 33234167 |
| Fixed (permanent) weakness, mainly proximal / paraspinal | HP:0009073 (Progressive proximal muscle weakness) | Sign | 51.4% in EUROMAC; increases with age | PMID 33234167; PMID 35853747 |
| Post-exertional malaise / fatigue | HP:0030973 (Postexertional malaise) | Symptom | Common; severe fatigue scores in EUROMAC Dutch subset | [Karazi 2023 OJRD](https://link.springer.com/10.1186/s13023-023-02825-z) |
| Flat lactate with exaggerated ammonia rise on forearm exercise | No verified term | Lab | ~100% sensitivity | PMID per QxMD 25740218 (unverified) |
| Exercise-induced hyperuricemia ("myogenic hyperuricemia") | No verified term | Lab | Frequent; purine degradation | [JCI 1985](https://www.jci.org/articles/view/112006/version/1/pdf/render.pdf) |
| Fatal infantile form: hypotonia, progressive weakness, respiratory insufficiency | No verified term | Signs | Ultra-rare (case reports) | 1978 Neurology case (PMID per QxMD 101896, unverified); 1989 J Child Neurol (PMID per QxMD 2768781, unverified) |

**Severity and course.** Severity is variable. In the Spanish 2016 update, 8% of patients were "asymptomatic during normal daily life", and there was "no association between PYGM genotype and phenotype" (Santalla 2017). Symptoms are episodic and triggered by exercise. Fixed weakness progresses slowly with age (PMID 22250184).

**Quality of life**

- Peak VO₂ in patients averaged 57% below normative values. SF-36 physical-component scores were clinically lower than in the general population, and fitness correlated with physical QoL ([PMID 25058326](https://www.pubmed.gov/25058326/); attributed to Munguía-Izquierdo et al. 2015).
- In EUROMAC, nearly all participants reported difficulty climbing stairs and severe fatigue (Karazi 2023, DOI 10.1186/s13023-023-02825-z).
- An international patient survey found low HRQoL and a strong emotional impact at diagnosis ([PMID 38108358](https://pubmed.ncbi.nlm.nih.gov/38108358/); Karazi 2024, J Neuromuscul Dis).

---

## 4. Genetic and molecular information

**Causal gene.** PYGM, "glycogen phosphorylase, muscle associated", HGNC:9726 (PYGM); OMIM *608455; NCBI Gene 5837 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/5837); [MedlinePlus](https://medlineplus.gov/genetics/gene/pygm)).

- **Location and structure.** Chromosome 11q13.1, 20 exons ([Wikipedia/Myophosphorylase](https://www.wikipedia.com/wiki/Myophosphorylase); MedlinePlus gives 11q12–q13.2).
- **Transcripts.** NM_005609.4 / NP_005600.1 (isoform 1) and NM_001164716.1 (isoform 2).
- **Molecular function.** GO:0008184 (glycogen phosphorylase activity): "glycogen + phosphate = maltodextrin + alpha-D-glucose 1-phosphate". Biological process: GO:0005980 (glycogen catabolic process), annotated to human PYGM with evidence codes IMP (PMID 8316268) and IDA ([MGI GO graph](https://www.informatics.jax.org/marker/gograph/MGI:97830); [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/5837)).

**Pathogenic variants**

- **Types.** Variants are of all types: nonsense (p.Arg50Ter), missense (p.Gly205Ser, p.Trp798Arg), splice (preserving partial activity; PMID 19433441), frameshift and small indels. Hundreds of variants have been reported. EUROMAC added 16 novel variants (PMID 33234167).
- **Classification.** p.Arg50Ter (c.148C>T) is pathogenic in ClinVar (Variation 2298) ([PMC8958908](https://pmc.ncbi.nlm.nih.gov/articles/PMC8958908)). ClinVar counts for P/LP PYGM variants could not be retrieved.
- **Population frequency.**
  - De Castro et al. estimated McArdle prevalence from exome carrier frequencies and concluded that "the currently accepted prevalence of McArdle disease is an underestimate and that some of the currently considered pathogenic variants are likely benign" ([PMID 25741863](https://www.qxmd.com/r/25741863); [PMC4561039](https://pmc.ncbi.nlm.nih.gov/articles/PMC4561039)).
  - Their predicted prevalence ranged from 1/7,650 to 1/80,478. A later reanalysis using all reported pathogenic variants suggested about 1/6,000 for biallelic genotypes ([Genet Med correspondence](https://www.nature.com/articles/gim201580)).
  - gnomAD allele frequencies were not retrieved directly.
- **Origin.** Germline. No somatic role is known.
- **Functional consequence.** Loss of function. Homozygous p.R50X knock-in mice have no detectable GP-MM protein or activity (PMID 22730558).

**Modifier genes.** ACE I/D (above). The role of AMPD1 is not established in the retrieved sources.

**Epigenetics.** No disease-specific methylation or histone data were found.

**Chromosomal abnormalities.** Not a feature of this disease. No large structural rearrangements were found in the retrieved literature.

---

## 5. Environmental information

- **Environmental or toxic factors.** None cause the disease.
- **Drug-related precipitants.** The international guidelines cover drug interactions (Lucia et al. 2021, Neuromuscul Disord 31:1296, DOI 10.1016/j.nmd.2021.10.006; PMID not retrieved). Specific drug lists could not be retrieved this session.
- **Lifestyle factors.** Exercise type and intensity (isometric and high-intensity work), physical inactivity and diet modify symptoms (see §§2, 12).
- **Infectious agents.** Not applicable.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic loss-of-function PYGM variants (e.g., p.Arg50Ter) **lead to** absent or non-functional GP-MM protein in skeletal muscle. This is demonstrated in humans and knock-in mice (PMID 8316268; PMID 22730558).
2. Absent GP-MM activity **results in** failure to cleave glycogen to glucose-1-phosphate (GO:0005980 (glycogen catabolic process) is blocked). Muscle glycogen therefore accumulates, typically in subsarcolemmal deposits (PMID 22730558).
3. The block in glycogenolysis **leads to** loss of glycogen-derived pyruvate and lactate. This is shown by the absence of a lactate rise on exercise (McArdle 1951; PMID per QxMD 12210784).
   - Effect on oxidation: this restricts substrate supply to the TCA cycle. Oxidative capacity in the first minutes of exercise is therefore limited by blood-borne fuel delivery. The "pathophysiology of exercise intolerance… is mostly due to a block of aerobic glycolysis" ([PMC8774685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8774685)).
   - Effect on ATP: glycolytic ATP generation is also lost. This **leads to** "a chronically low ATP reservoir during exercise" and a rise in ADP and AMP ([Wikipedia summary](https://wikipedia.com/wiki/McArdle_disease); primary evidence below).
4. The rise in AMP **drives** the purine nucleotide cycle (AMP deaminase). The result is excess ammonia, IMP, and then hypoxanthine and inosine. These are degraded via xanthine oxidase to uric acid, causing exercise-induced hyperammonemia and myogenic hyperuricemia. "Excess purine degradation occurred in the exercising muscles of patients with glycogen storage disease types V and VII" ([JCI 1985](https://www.jci.org/articles/view/112006/version/1/pdf/render.pdf)). Metabolomics shows raised urea-cycle intermediates "attributable to increased ammonia production" (PNAS 2017, DOI 10.1073/pnas.1703338114).
5. Energy failure plus reduced Na⁺/K⁺-ATPase content **contributes to** sarcolemmal failure, premature fatigue, and electrically silent contractures (cramps). Na⁺,K⁺ pump levels are "low in MD patients", and "limitation of potassium reuptake could contribute to sarcolemmal failure" ([RegionH abstract](https://research.regionh.dk/da/publications/reduced-levels-of-skeletal-muscle-nak-atpase-in-mcardle-disease/)). The contracture mechanism is partly inferred.
6. Continued exertion during an energy crisis **results in** muscle fibre necrosis (rhabdomyolysis). Myoglobin and CK are released, **leading to** myoglobinuria and, in a minority, acute kidney injury from pigment nephropathy. This step is a clinical association; the mechanism is inferred from general rhabdomyolysis physiology.
7. **Compensation branch (second wind).** After about 7–10 minutes, rising blood glucose and free fatty acid delivery plus increased muscle blood flow **lead to** a "substrate-dependent increase in muscle oxidative capacity" (PMID per QxMD 12223025). This produces the second wind and the drop in heart rate (Vissing & Haller 2003). Oral glucose or sucrose produces a "second second wind" (PMID 14695410).
8. **Chronic branch.** Repeated episodes of necrosis and regeneration, and possibly chronic energy deficit, **lead to** fatty replacement of muscle, especially paraspinal and shoulder-girdle muscles. This results in fixed proximal weakness, seen in 51.4% of EUROMAC patients (PMID 35853747; PMID 33234167). The mechanism is inferred.
9. **Regulatory branch (mouse data).** In McArdle mice, total glycogen synthase is reduced while its inactive phosphorylated form is increased. Glycogen content was highest in fast-twitch EDL muscle. Glycolytic muscles fatigue prematurely (PMID 25873271; PMID 27030740).

**Detail by category**

- **Pathways.** Glycogenolysis leading into glycolysis, the TCA cycle and oxidative phosphorylation; the purine nucleotide cycle; uric acid synthesis.
- **Protein dysfunction.** Loss of function of a pyridoxal-phosphate-dependent, AMP-allosterically regulated dimeric enzyme. Llavero et al. 2019 review the regulation of GP and molecular insights beyond simple enzyme loss ([PMC6929006](https://pmc.ncbi.nlm.nih.gov/articles/PMC6929006); PMID 31775340).
- **Cell type.** CL:0008002 (skeletal muscle fiber). Glycolytic, fast-twitch fibres are most affected in the mouse model (PMID 27030740).
- **Immune involvement.** None is primary.
- **Isoform compensation.** Regenerating fibres transiently re-express the brain (PYGB) and liver (PYGL) isoforms. This is the rationale for valproate studies (PMC4415898).
- **Omics.** Plasma metabolomics shows elevated xanthine, hypoxanthine and inosine (PNAS 2017). No single-cell, spatial, or CRISPR-screen data were found.

---

## 7. Anatomical structures affected

- **Primary organ and tissue.** Skeletal muscle: UBERON:0001134 (skeletal muscle tissue), part of UBERON:0014892 (skeletal muscle organ); parent tissue UBERON:0002036 (striated muscle tissue).
  - MRI shows most fat replacement in the paraspinal muscles. Thigh and calf changes are modest: composite fat fraction 12.0±5.6 vs 8.8±2.7 at the thigh and 13.1±6.7 vs 9.1±2.9 at the calf, compared with controls ([PMID 35853747](https://read.qxmd.com/read/35853747/muscle-mri-in-mcardle-disease-a-european-multicenter-observational-study)).
  - Muscle groups involved: shoulder girdle and proximal limb muscles; distribution is bilateral and largely symmetric.
- **Secondary organ.** Kidney (acute renal failure from myoglobinuria). The UBERON ID was not verified.
- **Cardiac and liver.** Not involved, because the heart and liver express other GP isoforms. This is inferred from isoform biology. EUROMAC reported comorbid coronary heart disease and hypothyroidism but did not show causation (PMID 33234167).
- **Cell.** CL:0008002 (skeletal muscle fiber).
- **Subcellular.** Cytosol and sarcoplasm, as glycogen granules with subsarcolemmal accumulation. GO cellular-component IDs were not verified.

---

## 8. Temporal development

- **Onset.** Symptoms usually begin in childhood (OMIM). Diagnosis is typically delayed: EUROMAC reports a median age at diagnosis of 30 years (range 5–79) (PMID 33234167). A fatal infantile form is ultra-rare.
- **Course.** Lifelong. Acute episodes are triggered by exercise and resolve with rest. A slowly progressive fixed weakness develops in about half of patients, and the clinical picture "worsened with age" (PMID 22250184).
- **Stages.** No formal staging exists. A severity score (classes 0–3) has been used in the Spanish and ACE studies (PMID 17630210).
- **Remission.** No spontaneous remission. Training improves the clinical course (Santalla 2017; PMID 35320153).
- **Critical windows.** Early diagnosis and counselling may prevent rhabdomyolysis episodes and deconditioning. Many patients receive no rehabilitation before diagnosis (PMID 38108358).

---

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive (OMIM; MedlinePlus). Penetrance is high for biallelic null genotypes. Expressivity is variable, including asymptomatic individuals (8%) (Santalla 2017). Anticipation does not occur. Germline mosaicism was not reported in the retrieved sources.
- **Prevalence estimates**

  | Setting | Estimate | Source |
  |---|---|---|
  | USA | ~1/100,000 (classical estimate) | [PMC8958908](https://pmc.ncbi.nlm.nih.gov/articles/PMC8958908) |
  | Spain (2012) | ~1/167,000 | PMID 22250184 |
  | Spain (2016 update) | ~1/139,543 | Santalla 2017 |
  | Netherlands | ~1/350,000 | [PMC8958908](https://pmc.ncbi.nlm.nih.gov/articles/PMC8958908) |
  | Exome-predicted (biallelic genotypes) | 1/7,650 – 1/80,478 | PMID 25741863 |

- **Founder and population variants.** p.R50X predominates in Europeans. p.W798R and p.G205S are relatively common in Spain. p.R50X is rare in Asian populations (PMC8958908).
- **Sex ratio.** Roughly 1:1 (EUROMAC: 142 men, 127 women; PMID 33234167).
- **Age of the affected population.** EUROMAC ages ranged from 8 to 82 years (median 46).
- **Carrier frequency.** From exome data, the carrier frequency is implied to be higher than classical estimates (PMID 25741863). An exact gnomAD figure was not retrieved.

---

## 10. Diagnostics

- **Exercise tests**
  - The *non-ischemic forearm exercise test* shows a flat lactate rise with a normal or exaggerated ammonia rise. In the original study, "No patient experienced cramps in the non-ischemic test", and it matched the ischemic test (PMID per QxMD 12210784; Kazemi-Esfarjani 2002). In 1,226 patients the test showed sensitivity of 100% and specificity of 99.7% (PMID per QxMD 25740218; Hogrel 2015).
  - In the *diagnostic cycle test*, heart rate "consistently decreased by 35 ± 3 beats per minute from the 7th to the 15th minute", whereas it rose in all 42 controls (Vissing & Haller 2003, Ann Neurol 54:539, DOI 10.1002/ana.10725). A 12-minute walk test is also used.
- **Laboratory.** Resting CK is usually elevated but is normal in a minority. "A normal CK should not rule out the diagnosis" (PMID 33234167). Exercise causes hyperuricemia and hyperammonemia.
- **Biopsy.** Absent myophosphorylase on histochemistry, subsarcolemmal glycogen accumulation and low or absent enzyme activity. These features are shared by the knock-in mouse (PMID 22730558).
- **Imaging.** Muscle MRI shows paraspinal-predominant fatty replacement (PMID 35853747).
- **Genetic testing**
  - *Targeted testing for p.R50X* (± p.G205S) is a reasonable first step in Europeans. Tsujino suggested diagnosis from leukocyte DNA in about 90% of patients, "avoiding the need for muscle biopsy" (PMID 8316268).
  - *Full PYGM sequencing* or a metabolic myopathy/rhabdomyolysis gene panel is the next step.
  - *WES/WGS* is useful for atypical presentations.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis.**
  - Other glycolytic defects: GSD VII (Tarui; PFKM), which has no spontaneous second wind ([RegionH](https://research.regionh.dk/da/publications/spontaneous-second-wind-and-glucose-induced-second-second-wind-in/)) and shows haemolysis; phosphoglycerate mutase deficiency.
  - Fatty acid oxidation disorders (e.g., CPT2 deficiency).
  - Mitochondrial myopathies.
  - Dystrophinopathies and limb-girdle muscular dystrophies with hyperCKemia.
  - Statin myopathy.
- **Screening.** No newborn screening exists. Cascade carrier testing is possible in families.

---

## 11. Outcome and prognosis

- **Survival.** Life expectancy is essentially normal. MedlinePlus states that people with GSD V "can live a normal life" with diet and activity management ([MedlinePlus](https://medlineplus.gov/ency/article/000329.htm)). Mortality is limited to rare complications (acute renal failure, compartment syndrome) and the ultra-rare infantile form. Quantitative mortality data were not found.
- **Morbidity.**
  - Physical: VO₂peak is 57% below normative values (PMID 25058326); 51.4% of patients have fixed weakness (PMID 33234167).
  - Quality of life: SF-36 physical scores are reduced (§3).
  - Psychological: diagnosis has a strong emotional impact (PMID 38108358).
- **Prognostic factors.**
  - Physical activity level is associated with improvement (Santalla 2017).
  - The ACE D/D genotype is associated with greater severity (PMID 17630210).
  - Residual enzyme activity is associated with milder disease (PMID 19433441).
  - Age is associated with worsening (PMID 22250184).
- **Recovery.** Rhabdomyolysis episodes usually resolve. Fixed weakness is chronic.

---

## 12. Treatment

No disease-modifying therapy is approved. NCIT IDs could not be verified for any of the interventions below.

| Intervention | Evidence | Key data |
|---|---|---|
| **Oral sucrose before exercise** (CHEBI:17992 (sucrose)) | RCT crossover, n=12 (PMID 14695410) | 75 g of sucrose raised plasma glucose by about 2 mmol/L and produced "a marked improvement in exercise tolerance in all patients". A later 37 g dose taken 5 min before exercise had a more sustained effect. Repeated dosing during prolonged exercise is not recommended. Cochrane notes it is "not practical for day-to-day living". |
| **Aerobic conditioning** | Open trial, n=8: 30–40 min/day, 4 days/week for 14 weeks at 60–70% of max HR (PMID 16718692). Long-term programme, n=17 (PMID 35320153) | "Moderate aerobic exercise is an effective means of improving exercise capacity". The 2-year programme was "safe and induces major benefits". |
| **Carbohydrate-rich diet** | Cochrane CD003458 | Better exercise performance than a protein-rich diet. |
| **Modified ketogenic diet** | RCT crossover, analysed n=14 (Løkken 2023; [PMID 37769369](https://www.pubmed.gov/37769369/), link may correspond to this trial); [NCT04044508](https://clinicaltrials.gov/study/NCT04044508) | No change in heart rate during constant-load cycling; about 20% increase in maximal capacity and better patient-reported outcomes. A 6-month 3:1 LCKD RCT (n=21) was published in 2025 ([PMC12528355](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12528355/); [NCT04292938](https://clinicaltrials.gov/study/NCT04292938)). |
| **Oral ketone ester** | Crossover, n=8 | "Cannot be recommended". |
| **Low-dose creatine; ramipril** | Cochrane CD003458 (13 RCTs, 85 participants) | Minimal benefit, only in ACE D/D patients. High-dose creatine worsened myalgia. No benefit from D-ribose, glucagon, verapamil, vitamin B6, BCAA or dantrolene. |
| **Triheptanoin** | [NCT02919631](https://clinicaltrials.gov/study/NCT02919631), double-blind crossover (19/22 completed; [PMC6801166](https://pmc.ncbi.nlm.nih.gov/articles/PMC6801166)); [NCT02432768](https://clinicaltrials.gov/study/NCT02432768) | "No effect on exercise capacity or oxidative metabolism". |
| **Sodium valproate** (re-expression of the brain isoform, PYGB) | Mouse myotubes: brain-isoform GP (GP-BB) induced and glycogen reduced (PMC4415898). Open-label human trial, n=16, 20 mg/kg/day for 6 months ([NCT03112889](https://clinicaltrials.gov/study/NCT03112889); Scalco 2020, DOI 10.1016/j.nmd.2020.04.009) | "Ineffective in stimulating the expression of the brain glycogen phosphorylase"; further research "discouraged". |
| **Gene therapy** (AAV/adenovirus) | Sheep model (Howell 2008, Neuromuscul Disord 18:248) | Up to ~10× increase in phosphorylase expression. Non-muscle isoforms also reappear in regenerating fibres. No human trials found. |

- **Acute management and rehabilitation.** The international guidelines (Lucia 2021, DOI 10.1016/j.nmd.2021.10.006) cover physical activity, nutrition, pain, medical emergencies (rhabdomyolysis), rehabilitation, drug interactions, surgery and obstetrics.
- **Pharmacogenomics.** No CPIC or PharmGKB guidance exists. ACE genotype may predict response to ramipril or creatine (Cochrane).
- **Personalised approach.** Exercise prescription is tailored to each patient's second-wind physiology.

---

## 13. Prevention

- **Primary prevention.** None, apart from genetic counselling and reproductive options (carrier testing, PGT/prenatal testing for known familial variants). This follows from autosomal recessive inheritance; no specific guideline was retrieved.
- **Secondary prevention.** Early diagnosis (non-ischemic forearm test, cycle test, PYGM genotyping) in patients with exercise intolerance or recurrent myoglobinuria. McArdle disease "should be considered in the differential diagnosis of rhabdomyolysis" ([PMC11421864](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11421864/)).
- **Tertiary prevention.**
  - Avoid intense isometric or anaerobic exertion; warm up gradually to reach the second wind.
  - Take pre-exercise sucrose when appropriate (PMID 14695410).
  - Do regular aerobic training (PMID 16718692).
  - Take emergency precautions for rhabdomyolysis, including hydration and monitoring renal function.
  - Follow peri-operative and anaesthetic precautions per the 2021 guidelines.
- **Vaccines and public health.** Not applicable.

---

## 14. Other species and natural disease

- **Cattle** (NCBITaxon:9913 (Bos taurus)), OMIA:001139-9913 ([OMIA](https://www.omia.org/OMIA001139/9913/)).
  - *Charolais*: PYGM c.1468C>T, p.(R490W) (reported as "codon 489"). It was first described in six related calves (PMID 7783763). The cDNA was cloned and the mutation identified in 1996 (PMID 8845714). Genetic tests were published in 1998 (PMID 9522942) and as PCR-RFLP in 2002 (PMID 12227470). A New Zealand herd showed heterozygous sires and dams (PMID 15768143). The allele was absent from Czech breeds (PMID 17523960).
  - *Red Angus composite cattle*: "An autosomal recessive variant in PYGM causes myophosphorylase deficiency in Red Angus composite cattle" (PMID 38678201).
- **Sheep** (Ovis aries; the NCBITaxon ID was not verified), OMIA:001139-9940, Merino breed. A G>A change at the 3′ splice site of intron 19 removes 8 bp of exon 20. Tan et al. 1997: "This ovine model of McArdle's disease is now available for therapeutic trials" ([PMID 9267848](https://pubmed.ncbi.nlm.nih.gov/9267848/)).
- **Cats and dogs.** No naturally occurring feline or canine cases were found.
- **Zoonotic potential.** None (genetic disease).
- **Comparative biology.** Cattle and sheep share exercise intolerance, raised CK and absent myophosphorylase with humans. Regenerating fibres re-express non-muscle isoforms (Howell 2008).

---

## 15. Model organisms

- **Mouse knock-in** (Pygm p.R50X; MGI:97830 is the Pygm gene page).
  - Homozygotes lack GP-MM, accumulate massive glycogen, have raised CK and show poor exercise performance (Nogales-Gadea 2012, Brain 135:2048; PMID 22730558, from a RIKEN linked-data record).
  - Treadmill capacity is reduced by about 48% in homozygotes and about 18% in heterozygotes. Glycogen synthase changes and fibre-type differences were described; the line was backcrossed to C57BL/6J (PMID 25873271).
  - Glycolytic muscles fatigue prematurely "as occurs in the muscles of McArdle disease patients" (PMID 27030740).
  - Limitations: there are species differences in muscle involvement (PMID 27030740), and the heterozygote phenotype is not seen in humans.
- **Sheep (Merino) and cattle (Charolais).** Large-animal natural models, used for AAV and adenovirus gene transfer and for valproate studies (PMID 9267848; Howell 2008).
- **Cellular models.** Primary myotubes from knock-in mice were used for valproate screening (PMC4415898). Patient and sheep myoblast cultures were transduced with a vector that restored phosphorylase activity (Murdoch reports).
- **Review.** Villarreal-Salazar et al. 2021, "Preclinical Research in McArdle Disease: A Review of Research Models and Therapeutic Strategies" ([PMC8774685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8774685)).
- **Other models.** No zebrafish, Drosophila or iPSC models were identified in this session's searches.

---

### Gaps to fill when databases are reachable

- **PMIDs still missing:**
  - Lucia 2021 guidelines (DOI 10.1016/j.nmd.2021.10.006)
  - Santalla 2017 (DOI 10.1186/s12864-017-4188-2)
  - Vissing & Haller 2003 cycle test (DOI 10.1002/ana.10725)
  - Scalco 2020 (DOI 10.1016/j.nmd.2020.04.009)
  - Howell 2008 (DOI 10.1016/j.nmd.2007.10.006)
  - McArdle 1951
- **PMIDs that came only from QxMD:** 12666117, 12223025, 12210784, 25740218, 2768781, 101896.
- **Ontology IDs still needed:** HP terms for acute kidney injury, autosomal recessive inheritance and childhood onset; NCBITaxon IDs for sheep and mouse; all NCIT intervention terms; GO cellular-component terms; CHEBI terms beyond glycogen and sucrose.
- **Other data not retrieved:** GeneReviews (NBK1344) full text, ClinVar P/LP counts and gnomAD carrier frequency.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 9 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 32 |
| On topic | 26 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17630210` *(abstract only)*: "significant correlation… (exact two-sided P<0.0001) between the number of D alleles of the ACE gene and the disease severity score"
  - closest text in source: "Significant correlation was observed (exact two-sided P<0.0001) between the number of D alleles of the ACE gene and the disease severity score"
- `DOI:10.1073/pnas.1703338114` *(abstract only)*: "attributable to increased ammonia production"
  - Text part not found as substring: 'attributable to increased ammonia production' (note: only abstract available for DOI:10.1073/pnas.1703338114, full text may contain this excerpt)
- `PMID:33234167` *(abstract only)*: "A normal CK should not rule out the diagnosis"
  - closest text in source: "Normal serum creatine kinase in a minority of patients stresses the need to not discard a diagnosis of McArdle disease even though creatine kinase is normal and episodes of myoglobinuria are absent."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC4561039`: "the currently accepted prevalence of McArdle disease is an underestimate and that some of the currently considered pathogenic variants are likely benign"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC8774685`: "pathophysiology of exercise intolerance… is mostly due to a block of aerobic glycolysis"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC11421864`: "should be considered in the differential diagnosis of rhabdomyolysis"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC8774685`: "Preclinical Research in McArdle Disease: A Review of Research Models and Therapeutic Strategies"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 16 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009293` (3 mentions) - the report calls it "if available", "glycogen storage disease V"; MONDO calls it **glycogen storage disease V**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003236` (1 mention) - the report calls it "Elevated circulating creatine kinase concentration"; HP calls it **Elevated circulating creatine kinase activity**, and lists "Elevated creatine kinase concentration" among its other names
- `HP:0030973` (1 mention) - the report calls it "Postexertional malaise"; HP calls it **Postexertional symptom exacerbation**, and lists "Postexertional malaise" among its other names
- `UBERON:0014892` (1 mention) - the report calls it "skeletal muscle organ"; UBERON calls it **skeletal muscle organ, vertebrate**, and lists "skeletal muscle" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0009293` - called "if available", "glycogen storage disease V"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:368` (1 mention), reported as "Orphanet"
- `DOID:2746` (4 mentions), reported as "Disease Ontology"
- `MGI:97830` (2 mentions)
- `OMIA:001139` (2 mentions)
