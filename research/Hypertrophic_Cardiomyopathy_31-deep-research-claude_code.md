---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-03T02:23:32.732814'
end_time: '2026-12-03T02:33:42.526770'
duration_seconds: 609.79
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypertrophic Cardiomyopathy 31
  mondo_id: MONDO:0979573
  category: Mendelian
  causal_genes: TRIM63
  omim_id: OMIM:621270
  synonyms: CMH31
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 2
  num_turns: 19
  total_cost_usd: 3.573191270000001
  session_id: 36e67c82-4466-4597-bb16-01a411fc7492
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 172
  retrieval_calls: 170
  assistant_text_blocks: 4
citation_count: 26
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 21
  quotes_valid: 19
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:32451364
  - PMID:41202888
  relevance_assessed: 36
  on_topic: 19
  off_topic: 1
  off_topic_references:
  - PMID:11927605
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 5
  labels_mismatched: 17
  mislabelled_terms:
  - term_id: HP:0001712
    reported_labels:
    - "Max wall thickness 19.2 \xB1 5.6 mm; >25 mm in 15%; ECG LVH 13/16 (81%)"
    - "Up to 40 mm (PMID 41202888) and 48\u201350 mm (PMID 35273634)"
    ontology_label: Left ventricular hypertrophy
  - term_id: HP:0001685
    reported_labels:
    - 10/12 (83%), transmural and multi-segment; extensive in 5/5 imaged Italian cases
    ontology_label: Myocardial fibrosis
  - term_id: HP:0025168
    reported_labels:
    - Progressive to restrictive filling (PMID 35273634); at least moderate in all
      Italian cases
    ontology_label: Left ventricular diastolic dysfunction
  - term_id: HP:0005110
    reported_labels:
    - 3/20 (15%) vs 0/40 in heterozygous/wild-type relatives
    ontology_label: Atrial fibrillation
  - term_id: HP:0001297
    reported_labels:
    - 4/20 (20%), none disabling
    ontology_label: Stroke
  - term_id: HP:0031295
    reported_labels:
    - "LA 43 \xB1 5 mm vs 32 \xB1 5 mm in relatives"
    ontology_label: Left atrial enlargement
  - term_id: HP:0002094
    reported_labels:
    - Presenting feature in 15%
    ontology_label: Dyspnea
  - term_id: HP:0005184
    reported_labels:
    - "QTc 480\u2013563 ms in case reports (PMIDs 35273634, 24436435)"
    ontology_label: Prolonged QTc interval
  - term_id: HP:0032092
    reported_labels:
    - 0/20; one Italian case reached 80 mmHg with Valsalva
    ontology_label: Left ventricular outflow tract obstruction
  - term_id: HP:0001667
    reported_labels:
    - Case report (PMID 35273634)
    ontology_label: Right ventricular hypertrophy
  - term_id: HP:0001635
    reported_labels:
    - 2/6 Italian cases became hypokinetic-dilated
    ontology_label: Congestive heart failure
  - term_id: HP:0003236
    reported_labels:
    - label differs; verify
    ontology_label: Elevated circulating creatine kinase activity
  - term_id: HP:0003701
    reported_labels:
    - Single cases (PMIDs 30372688, 25801283)
    ontology_label: Proximal muscle weakness
  - term_id: NCIT:C263
    reported_labels:
    - Used in 25%
    ontology_label: Anticoagulant Agent
  - term_id: NCIT:C93238
    reported_labels:
    - label hyphenated; verify
    ontology_label: Implantable Cardioverter-Defibrillator
  - term_id: NCIT:C15246
    reported_labels:
    - One transplanted or listed case (PMID 41202888)
    ontology_label: Heart Transplantation
  - term_id: NCIT:C15240
    reported_labels:
    - Recommended
    ontology_label: Genetic Counseling
  labels_variant: 6
  unresolvable_prefixes:
  - OMIM
  - GARD
  - MGI
  - RGD
  service_unreachable: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypertrophic Cardiomyopathy 31
- **MONDO ID:** MONDO:0979573 (if available)
- **Causal gene(s):** TRIM63
- **OMIM:** OMIM:621270
- **Synonyms:** CMH31
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypertrophic Cardiomyopathy 31** covering all of the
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

Still gathering sources: PubMed/PMC pages are blocking direct fetches, so I'm pulling the key TRIM63 papers through Europe PMC instead.

One background lookup (ClinVar, gnomAD, and several full texts) is still running; meanwhile I'm fetching the Italian and Israeli cohort details and the HCM management guidelines.

## Summary

Five of six items returned usable data. The one gap is item 3: the Ruhrman Shahar full text is not available from either source. Item 5 has only the abstract, with no ages, wall thickness, LGE, or arrhythmia numbers.

## 1. ClinVar TRIM63

**Total TRIM63 records:** 182 (esearch `TRIM63[gene]`, retmode=json: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=TRIM63%5Bgene%5D&retmode=json).

**Caveat on the filtered search:** the query returned 30 IDs. The "likely pathogenic" phrase was not found, so the effective query was `TRIM63[gene] AND pathogenic[All Fields]`. The 30 records therefore include VUS, conflicting, and benign records, plus six large copy-number records. The 30 IDs were fully resolved from three esummary batches.

Of the 24 small TRIM63 variants: 7 are P/LP, 6 are conflicting, 9 are VUS, and 2 are benign/likely benign.

| Variant ID (VCV) | Name | Classification (last evaluated) | Review status | Condition(s) | Consequence |
|---|---|---|---|---|---|
| 4985146 (VCV004985146) | c.2T>G (p.Met1Arg) | VUS (2026-05-12) | single submitter | TRIM63-related disorder | missense; initiator codon |
| 4820381 (VCV004820381) | c.855-1G>A | Likely pathogenic (2025-09-15) | single submitter | Cardiovascular phenotype | splice acceptor |
| 4819209 (VCV004819209) | "Single allele" duplication, chr1 ~25.7–26.8 Mb (GRCh38), multi-gene | VUS (2023-05-01) | single submitter | Intellectual disability, AD 14 | region-level, not TRIM63-specific |
| 4540935 (VCV004540935) | c.159+1G>A | Likely pathogenic (2026-04-09) | multiple submitters, no conflicts | not provided; TRIM63-related disorder | splice donor |
| 4526186 (VCV004526186) | c.263G>C (p.Gly88Ala) | VUS (2025-07-28) | single submitter | not specified | missense |
| 4057308 (VCV004057308) | L37V | Pathogenic (2025-07-18) | no assertion criteria | Cardiomyopathy, familial hypertrophic, 31 | not listed (cDNA not given) |
| 4057303 (VCV004057303) | c.956T>C (p.Leu319Pro) | Pathogenic (2025-07-18) | no assertion criteria | Cardiomyopathy, familial hypertrophic, 31 | missense |
| 3907295 (VCV003907295) | c.695C>T (p.Thr232Met) | VUS (2025-06-09) | single submitter | not specified | missense |
| 3895049 (VCV003895049) | c.713del (p.Lys238fs) | Likely pathogenic (2023-04-05) | single submitter | Cardiovascular phenotype | frameshift |
| 3895048 (VCV003895048) | c.434G>A (p.Cys145Tyr) | Conflicting (2026-05-12) | conflicting classifications | Hypertrophic cardiomyopathy; Cardiovascular phenotype | missense |
| 3363120 (VCV003363120) | c.68G>A (p.Cys23Tyr) | Conflicting (2026-07-09) | conflicting classifications | Inborn genetic diseases; Cardiovascular phenotype | missense |
| 3237389 (VCV003237389) | c.437_442delinsCC (p.Lys146fs) | VUS (2024-04-04) | single submitter | not provided | frameshift |
| 3062228 (VCV003062228) | c.277C>T (p.Gln93Ter) | Pathogenic (2024-03-21) | single submitter | Idiopathic cardiomyopathy | nonsense |
| 2664871 (VCV002664871) | GRCh38 1p36.33-35.1 copy-number gain (x3) | Pathogenic (2023-12-12) | single submitter | Trisomy 12p | large CNV, not TRIM63-specific |
| 1805291 (VCV001805291) | c.1051+1G>A | VUS (2021-05-06) | single submitter | Hypertrophic cardiomyopathy | splice donor |
| 1699159 (VCV001699159) | c.335G>A (p.Arg112Gln) | VUS (2025-04-09) | multiple submitters, no conflicts | Hypertrophic cardiomyopathy; others | missense |
| 1699157 (VCV001699157) | c.427T>C (p.Ser143Pro) | VUS (2023-07-17) | single submitter | Hypertrophic cardiomyopathy | missense |
| 1314830 (VCV001314830) | c.888del (p.Lys297fs) | VUS (2020-01-17) | single submitter | not provided | frameshift |
| 1285214 (VCV001285214) | c.*2G>A | Benign/Likely benign (2025-09-17) | multiple submitters, no conflicts | not specified; not provided | 3' UTR |
| 1284939 (VCV001284939) | c.1052-21_1052-20del | Likely benign (2023-12-04) | single submitter | not specified | intronic |
| 1072550 (VCV001072550) | GRCh37 deletion, g.(?_25870180)_(26795632_?) | Pathogenic (2020-08-14) | single submitter | Hypercholesterolemia, familial, 4 | large deletion, not TRIM63-specific |
| 985254 (VCV000985254) | c.481_482del (p.Ser161fs) | P/LP (2026-06-08) | multiple submitters, no conflicts | Cardiomyopathy, familial hypertrophic, 31; TRIM63-related disorder | frameshift (microsatellite) |
| 978746 (VCV000978746) | c.390C>G (p.Ile130Met) | Conflicting (2026-10-24) | conflicting classifications | Hypertrophic cardiomyopathy; others | missense |
| 442387 (VCV000442387) | GRCh37 1p36.33-q44 copy-number gain | Pathogenic (2015-07-14) | no assertion criteria | See cases | large CNV |
| 442386 (VCV000442386) | GRCh37 1p36.33-q44 copy-number gain (x3) | Pathogenic (2014-12-02) | no assertion criteria | See cases | large CNV |
| 373560 (VCV000373560) | c.206C>T (p.Ser69Phe) | VUS (2016-12-05) | single submitter | not specified | missense |
| 222849 (VCV000222849) | c.739C>T (p.Gln247Ter), rs148395034 | Conflicting (2026-07-06) | conflicting classifications | TRIM63-related disorder; Primary familial HCM; HCM; others | nonsense (Q247*) |
| 222847 (VCV000222847) | c.224G>A (p.Cys75Tyr), rs200811483 | Conflicting (2026-08-10) | conflicting classifications | TRIM63-related disorder; HCM; others | missense |
| 180559 (VCV000180559) | c.143C>T (p.Ala48Val) | Conflicting (2026-05-26) | conflicting classifications | Cardiovascular phenotype; not specified | missense |
| 149963 (VCV000149963) | GRCh38 1p36.11-34.2 copy-number gain (x3) | Pathogenic (2012-06-01) | no assertion criteria | See cases | large CNV |

Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar (three batches, all 30 IDs). The esummary responses were very large, so the records were read from the verbatim JSON portions.

## 2. gnomAD frequencies (Ensembl REST, GRCh38)

Alleles are given on the genomic plus strand. TRIM63 is on the minus strand, so the coding change is the complement.

**rs148395034 (c.739C>T, p.Gln247Ter; genomic G>A).** Alt allele A.
- Exomes (gnomADe) ALL: 734 alleles, frequency 0.0005021.
- By population (A allele, count, frequency): afr 1 (2.99e-05); amr 20 (4.47e-04); asj 190 (7.27e-03); fin 31 (5.80e-04); mid 4 (6.94e-04); nfe 433 (3.89e-04); remaining 51 (8.44e-04); sas 4 (4.64e-05); eas none observed.
- Genomes (gnomADg) ALL: 84 (5.52e-04); asj 24 (6.92e-03); amr 14 (9.15e-04); fin 11 (1.04e-03); nfe 32 (4.70e-04).
- The Ensembl record also lists a second alt allele C (17 alleles in gnomADe).
- Source: https://rest.ensembl.org/variation/human/rs148395034?content-type=application/json;pops=1

**rs200811483 (c.224G>A, p.Cys75Tyr; genomic C>T).** Alt allele T.
- Exomes (gnomADe) ALL: 122, frequency 8.35e-05. Global MAF in Ensembl: 0.000196.
- By population: afr 2 (5.97e-05); amr 21 (4.70e-04); mid 8 (1.39e-03); nfe 80 (7.20e-05); remaining 8 (1.33e-04); sas 3 (3.48e-05); asj, eas, fin none.
- Genomes (gnomADg) ALL: 10 (6.57e-05); mid 1 (3.40e-03); nfe 5 (7.35e-05); sas 1 (2.07e-04).
- Source: https://rest.ensembl.org/variation/human/rs200811483?content-type=application/json;pops=1

**rs540072010 (c.481_482del, p.Ser161fs; deleted allele CT, reference CTCT).** This matches ClinVar 985254.
- Exomes (gnomADe) ALL: CT 220, frequency 1.51e-04.
- By population: nfe 205 (1.84e-04); asj 5 (1.91e-04); remaining 9 (1.49e-04); afr 1 (2.99e-05); amr, eas, fin, mid, sas none.
- Genomes (gnomADg) ALL: 5 (3.28e-05); nfe 4 (5.88e-05); afr 1 (2.41e-05).
- ESP6500 EA 28 (3.39e-03); ESP6500 AA 7 (1.64e-03).
- Source: https://rest.ensembl.org/variation/human/rs540072010?content-type=application/json;pops=1

## 3. Ruhrman Shahar et al. 2025 (PMID 39866098)

- **Full text: not obtained.** https://www.ahajournals.org/doi/10.1161/CIRCGEN.124.004864 returned **HTTP 403 Forbidden**. This is a permanent refusal, so I did not retry it.
- **Europe PMC record:** https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:39866098&resultType=core&format=json. It has no PMCID (`inPMC: N`, `isOpenAccess: N`), so the PMC full-text XML step does not apply. The record has no abstract text.
- **Metadata from the record:** title "Mono and Biallelic Variants in TRIM63 Are Frequently Associated With a Unique Form of Hypertrophic Cardiomyopathy." Journal Circ Genom Precis Med 2025 Feb, volume 18, e004864. Publication type is "Letter". Keywords are Heterozygote, Cardiomyopathy hypertrophic, Arabs, Exome, Jewish, Trim63. Cited by 5.
- **Not available:** cohort size, mono- and biallelic carrier counts, variants, founder status, phenotypes, and numbers.

## 4. Pu et al. 2024, Eur Heart J (DOI 10.1093/eurheartj/ehae607)

- **Source read:** https://academic.oup.com/eurheartj/article/45/42/4546/7811181 (HTTP 200). This is a Cardiovascular Flashlight, not a full article.
- **Title:** "A similar severe fibrosis pattern in a monozygotic twin pair with the TRIM63 variant manifesting as hypertrophic cardiomyopathy." Authors Lutong Pu, Jie Wang, Yucheng Chen. Eur Heart J 2024, volume 45, issue 42, pages 4546–4547, published 4 Oct 2024.
- **doi.org:** https://doi.org/10.1093/eurheartj/ehae607 returned a 302 redirect to https://academic.oup.com/eurheartj/article/45/42/4546/7811088. I did not follow it, because the caller's URL had already returned the article.
- **Case details:**
  - Two monozygotic male twins, both aged 54. Quote: "A pair of 54-year-old male monozygotic twins presented with palpitation and chest pain for more than 20 years."
  - Zygosity: homozygous for TRIM63 c.107T>C (p.Ile36Thr), found by whole-exome and Sanger sequencing.
  - Troponin T: 37.1 ng/L (twin A) and 19.2 ng/L (twin B); reference 0–14.
  - ECG: normal sinus rhythm in both.
  - Echo LVEF: 40% (A) and 45% (B).
  - CMR maximum wall thickness: 26 mm (A) and 25 mm (B), symmetric hypertrophy.
  - LGE extent: 20.3% (A) and 19.4% (B), diffuse fibrosis in septum and apex with free-wall sparing.
  - Native T1: 1362 ms (A) and 1346 ms (B). ECV: 36.4% (A) and 31.7% (B).
  - Treatment and outcome are not described in the text.

## 5. Bonanni et al. 2026, Int J Cardiol (PMID 41202888)

- **Source read:** https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:41202888%20AND%20src:med&resultType=core&format=json
- **Record:** "Autosomal recessive hypertrophic cardiomyopathy associated with variants in TRIM63." Bonanni F, Ballerini A, ... Girolami F. Int J Cardiol 2026, volume 444, article 134010. Epub 5 Nov 2025. License CC BY. Not in PMC.
- **Abstract content (paraphrased, with short quotes):**
  - Background: HCM is usually linked to dominant sarcomeric variants. TRIM63 has "recently emerged as potential causes of recessive HCM."
  - Methods and results: among 517 adult patients with clinical HCM who had next-generation sequencing, six index cases carried biallelic TRIM63 variants, described as "four homozygous and two compound heterozygous."
  - Phenotype: early-onset disease, marked concentric hypertrophy, diffuse myocardial fibrosis, and progressive LV dysfunction.
  - Outcome: one patient underwent heart transplantation. No cardiac disease was found in heterozygous relatives.
  - Conclusion: TRIM63-related HCM is rare but clinically distinct, and homozygous and compound heterozygous carriers warrant proactive surveillance.
- **Not in the abstract:** ages, wall thickness, LGE, arrhythmia, LVEF numbers, and specific variant names. Full text is not in Europe PMC, so these could not be retrieved.

## 6. Allouba et al. 2023, Eur Heart J (PMID 37431535; PMCID PMC10733735)

- **Europe PMC record:** https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:37431535&resultType=core&format=json. PMCID PMC10733735, CC BY, open access.
- **Full text read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10733735/fullTextXML (read in chunks, including the TRIM63 section).
- **Title:** "Ethnicity, consanguinity, and genetic architecture of hypertrophic cardiomyopathy." Eur Heart J 2023;44(48):5146–5158.
- **Everything the article says about TRIM63:**
  - Section 2.7 heading: "Higher prevalence of TRIM63 biallelic variants in the Egypt hypertrophic cardiomyopathy cohort compared with Europeans."
  - Main result: "We identified seven homozygous and one compound heterozygous TRIM63 variants in the Egypt HCM cohort (total = 8/374, 2.14%)." The text does not explain why the denominator is 374 rather than the cohort size of 514.
  - Controls: "No biallelic TRIM63 variants were identified in the Egypt control cohort."
  - Most frequent variants, both homozygous: c.224G>A (p.Cys75Tyr) at 1.34% and c.739C>T (p.Gln247Ter) at 0.53%. The text says these are "Similar to the recent study" (ref. 41, Salazar-Mendiguchiá et al. 2020).
  - Cys75Tyr heterozygosity in controls: 0.5% (2/400) of Egyptian controls. Also seen in two North African individuals in the Greater Middle Eastern variome, in heterozygous and homozygous states.
  - Comparisons: 2.14% vs 0.16% in the UK HCM cohort (P = 0.0019) and vs 0.4% in the European-ancestry enriched cohort (P = 5.8 × 10⁻⁵).
  - Founder variants: none described. The word "founder" is not used for TRIM63.
  - Consanguinity: 28.4% of Egyptian HCM patients with family data reported first-cousin parents (Table 1). No consanguinity figure is given specifically for TRIM63 carriers.
  - Phenotype: not described for TRIM63 carriers.
  - Discussion: the authors say the cohort's high consanguinity "enabled us to validate recent findings reporting the association of the recessive gene TRIM63 to HCM."
  - Conclusion: "a higher prevalence of biallelic TRIM63 variants in Egyptian patients." The authors suggest recessive inheritance is more likely in consanguineous populations.
- The supplementary Table S13, which lists the TRIM63 variant details, is not in the text and was not read.

## Failed or incomplete fetches

- **AHA full text (item 3):** HTTP 403, permanent. Not retried.
- **doi.org for Pu et al. (item 4):** 302 redirect to https://academic.oup.com/eurheartj/article/45/42/4546/7811088, not followed.
- **Europe PMC full text for Ruhrman Shahar (item 3):** not attempted, because the record has no PMCID.
- **ClinVar esummary (item 1):** the responses were very large, and the model-extracted summaries returned for the truncated portions were not usable. All 30 records were resolved from the verbatim JSON sections.

## Sources read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=TRIM63%5Bgene%5D+AND+(pathogenic%5BClinical+significance%5D+OR+likely+pathogenic%5BClinical+significance%5D)&retmax=100&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=TRIM63%5Bgene%5D&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=4985146,4820381,4819209,4540935,4526186,4057308,4057303,3907295,3895049,3895048,3363120,3237389,3062228,2664871,1805291,1699159,1699157,1314830,1285214,1284939,1072550,985254,978746,442387,442386,373560,222849,222847,180559,149963&retmode=json (partial verbatim reads; remaining IDs covered by two smaller esummary requests)
- https://rest.ensembl.org/variation/human/rs148395034?content-type=application/json;pops=1
- https://rest.ensembl.org/variation/human/rs200811483?content-type=application/json;pops=1
- https://rest.ensembl.org/variation/human/rs540072010?content-type=application/json;pops=1
- https://www.ahajournals.org/doi/10.1161/CIRCGEN.124.004864 (HTTP 403)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:39866098&resultType=core&format=json
- https://academic.oup.com/eurheartj/article/45/42/4546/7811181
- https://doi.org/10.1093/eurheartj/ehae607 (302 redirect, not followed)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:41202888%20AND%20src:med&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:37431535&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10733735/fullTextXML (three chunks read: offsets 0, 39913, 79826, and 139913)

# Hypertrophic Cardiomyopathy 31 (CMH31; TRIM63-related autosomal recessive HCM): Disease Characteristics Report

**Scope and interpretation.** This report covers MONDO:0979573 / OMIM:621270, the autosomal recessive hypertrophic cardiomyopathy caused by biallelic variants in **TRIM63** (HGNC:16007), which encodes the muscle-specific E3 ubiquitin ligase MuRF1. It does not cover other numbered CMH entries.

**Retrieval caveats.**
- OMIM, PubMed/PMC pages, GeneReviews and the AHA journal site blocked automated access. OMIM content was obtained indirectly through MedGen and PanelApp.
- Abstracts came from Europe PMC. Full text was read for Salazar-Mendiguchía 2020, Andreeva 2022, Allouba 2023 and Bonanni 2026.
- The Ruhrman Shahar 2025 letter (PMID 39866098) has no abstract and its full text was inaccessible. Its numbers below come only from the institutional press release.
- Quotes are short exact excerpts. Where a quote could not be retrieved, the finding is paraphrased and marked as such.

---

## 1. Disease Information

**Overview.** CMH31 is a rare autosomal recessive form of HCM caused by homozygous or compound heterozygous variants in *TRIM63* (1p36.11). MedGen's OMIM-derived definition describes an "autosomal recessive condition characterized by moderate to severe hypertrophy, high incidence of ventricular arrhythmias, extensive fibrosis, and frequent left ventricular dysfunction" ([MedGen 1876513](https://www.ncbi.nlm.nih.gov/medgen/?term=621270), summarising PMID 32451364).

The defining paper concluded: "TRIM63 appears to be an uncommon cause of HCM inherited in an autosomal-recessive manner and associated with concentric LVH and a high rate of LV dysfunction" (PMID 32451364).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0979573 "cardiomyopathy, familial hypertrophic, 31"; parent MONDO:0024573 (familial hypertrophic cardiomyopathy) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0979573) |
| OMIM (phenotype) | 621270 | MONDO xref, PanelApp |
| OMIM (gene) | 606131 | [HGNC](https://rest.genenames.org/fetch/symbol/TRIM63) |
| MedGen / UMLS | 1876513 / C6012754 | MedGen |
| GARD | GARD:0028120 | MONDO xref |
| Gene | HGNC:16007; NCBI Gene 84676; ENSG00000158022; UniProt Q969Q1; MANE NM_032588.4 | HGNC, ClinGen |
| Orphanet, ICD-10/11, MeSH | No disease-specific code retrieved. HCM-level codes were not verified in this session. | n/a |

**Synonyms.** CMH31; cardiomyopathy, familial hypertrophic, 31; TRIM63-related HCM; autosomal recessive HCM due to TRIM63. Gene aliases are MURF-1, IRF, SMRZ and RNF28 (HGNC).

**Data provenance.** All knowledge is aggregated from published case series, cohort sequencing studies and case reports. No EHR-derived or registry-level data exist. PanelApp records that the OMIM entry was in place by 18 December 2025 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/49/gene/TRIM63/)).

---

## 2. Etiology

**Causal factor.** The cause is biallelic, germline, presumed loss-of-function variants in *TRIM63*.

**Gene-disease validity.**
- ClinGen classifies TRIM63 as "disputed for autosomal dominant but moderate for autosomal recessive" HCM (PMID 39971408; [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:16007), AR curation dated 06/06/2024).
- Genomics England PanelApp rates it Green, biallelic.

**Genetic risk factors.**
- Recurrent alleles are p.Gln247Ter (c.739C>T), p.Cys75Tyr (c.224G>A), p.Cys23Tyr, p.Ser161fs (c.481_482del) and p.Gln93Ter (c.277C>T).
- Parental consanguinity is a major risk factor (see section 9).
- Heterozygous status is debated:
  - Chen et al. originally proposed dominant causation (PMID 22821932).
  - Ploski et al. countered: "The p.Q247X variant in TRIM63 is not likely to be a highly penetrant variant causing hypertrophic cardiomyopathy" (PMID 24436435).
  - In family studies, "all heterozygous family members were healthy" (PMID 32451364) and "No cardiac disease was found in heterozygous relatives" (PMID 41202888).
  - An Israeli cohort reportedly found monoallelic variants enriched 8.2-fold in HCM patients (PMID 39866098; press release only, [EurekAlert](https://www.eurekalert.org/news-releases/1081451)). Heterozygosity may therefore act as a low-penetrance risk or modifier allele.
- Modifier evidence: "rare variants in MuRF1 and MuRF2 are associated with higher penetrance and more severe clinical manifestations of HCM" (PMID 24865491). In that study 19 of 34 carriers also had sarcomere mutations.
- Digenic TRIM63 plus TRIM54 (MuRF3): "only the homozygous TRIM63 null mutation in combination with the heterozygous TRIM54 mutation" caused a protein-aggregate myopathy with HCM (PMID 25801283).

**Environmental risk factors.** None are established. Both patients in one report were competitive athletes (weightlifter, soccer player) and one had untreated hypertension (PMID 35273634). This is anecdotal; a causal contribution of haemodynamic or exercise load is a hypothesis consistent with mouse data (section 15).

**Protective factors.** None identified, genetic or environmental.

**Gene-environment interaction.** There are no human data. In mice, MuRF1 deficiency exaggerates hypertrophy under pressure overload (PMID 24526353), which suggests load-dependent expression. This is an inference for humans.

---

## 3. Phenotypes

Frequencies are from Salazar-Mendiguchía 2020 Table 1 (n=20 biallelic individuals; full text of PMID 32451364) unless stated. The abstract of that paper reports 16 index cases (15 HCM, 1 restrictive cardiomyopathy), while Table 1 describes 20 biallelic individuals. I could not fully reconcile these counts.

| Phenotype | Type | Frequency / detail | HPO |
|---|---|---|---|
| Hypertrophic cardiomyopathy | Sign | 19/20 (95%) | HP:0001639 |
| Concentric LV hypertrophy | Imaging | 8/16 (50%); all 6 Italian cases concentric (PMID 41202888) | HP:0005157 |
| Asymmetric septal hypertrophy | Imaging | 8/16 (50%) | HP:0001670 |
| Left ventricular hypertrophy | Imaging / ECG | Max wall thickness 19.2 ± 5.6 mm; >25 mm in 15%; ECG LVH 13/16 (81%) | HP:0001712 |
| Extreme hypertrophy | Imaging | Up to 40 mm (PMID 41202888) and 48–50 mm (PMID 35273634) | HP:0001712 |
| Myocardial fibrosis (LGE) | Imaging | 10/12 (83%), transmural and multi-segment; extensive in 5/5 imaged Italian cases | HP:0001685 |
| LV systolic dysfunction (EF <50%) | Sign | 4/20 (20%); LVEF 35–45% in 3/6 Italian cases | HP:0025169, HP:0012664 |
| LV diastolic dysfunction | Sign | Progressive to restrictive filling (PMID 35273634); at least moderate in all Italian cases | HP:0025168 |
| Restrictive cardiomyopathy | Sign | 1/20 (5%) | HP:0001723 |
| Non-sustained ventricular tachycardia | ECG / Holter | 9/18 (50%) | No exact HPO label found; parent HP:0004756 (Ventricular tachycardia) |
| Atrial fibrillation | Arrhythmia | 3/20 (15%) vs 0/40 in heterozygous/wild-type relatives | HP:0005110 |
| Stroke / cerebrovascular event | Complication | 4/20 (20%), none disabling | HP:0001297 |
| Left atrial enlargement | Imaging | LA 43 ± 5 mm vs 32 ± 5 mm in relatives | HP:0031295 |
| Dyspnea | Symptom | Presenting feature in 15% | HP:0002094 |
| Palpitations | Symptom | 15% | HP:0001962 |
| Syncope | Symptom | 10% | HP:0001279 |
| Angina pectoris | Symptom | 10% | HP:0001681 |
| Abnormal ECG / T-wave inversion | ECG | ECG abnormality was the reason for diagnosis in 25% | HP:0003115, HP:0010872 |
| Prolonged QTc | ECG | QTc 480–563 ms in case reports (PMIDs 35273634, 24436435) | HP:0005184 |
| LVOT obstruction | Imaging | 0/20; one Italian case reached 80 mmHg with Valsalva | HP:0032092 |
| Right ventricular hypertrophy | Imaging | Case report (PMID 35273634) | HP:0001667 |
| Apical aneurysm | Imaging | 2/6 Italian cases, one with thrombus | No HPO ID verified |
| Congestive heart failure / end-stage dilation | Sign | 2/6 Italian cases became hypokinetic-dilated | HP:0001635 |
| Elevated creatine kinase | Laboratory | 3 of 11 tested | Nearest term HP:0003236 (label differs; verify) |
| Mild skeletal myopathy | Sign | Single cases (PMIDs 30372688, 25801283) | HP:0003701 |
| Elevated troponin T | Laboratory | 37.1 and 19.2 ng/L in twins (PMID 39365612) | No HPO ID verified |

**Characteristics.**
- **Onset:** Mean age at diagnosis was 35 years (range 15–69) (PMID 32451364). Italian cases were diagnosed at 18, 19, 19, 27, under 40, and 82 years (PMID 41202888). HP:0011462 (Young adult onset) fits most cases.
- **Symptoms at presentation:** 45% were asymptomatic at first evaluation and 95% were NYHA class I–II (PMID 32451364).
- **Progression:** Progressive. The authors of the 2022 report describe "the relatively rapid increase in LV free wall thickness" (PMID 35273634). The Italian series notes "frequent transition to hypokinetic-dilated end-stage cardiomyopathy" (PMID 41202888).
- **Severity:** Variable. An 82-year-old homozygote for a VUS (p.Met176Leu) had a mild course.

**Quality of life.** No EQ-5D, SF-36 or other formal QoL data exist for CMH31.

---

## 4. Genetic / Molecular Information

**Causal gene.** *TRIM63* (HGNC:16007; OMIM 606131; 1p36.11; MANE NM_032588.4) encodes MuRF1, a RING-B-box-coiled-coil E3 ubiquitin ligase found at the sarcomeric M-band and Z-disc.

**Reported variants** (ClinVar via E-utilities; gnomAD frequencies via the Ensembl REST API):

| Variant | Type | ClinVar | gnomAD exome allele frequency | Notes |
|---|---|---|---|---|
| c.739C>T p.Gln247Ter (rs148395034) | Nonsense | VCV000222849, conflicting | 5.0×10⁻⁴ overall; 7.3×10⁻³ Ashkenazi Jewish; 3.9×10⁻⁴ non-Finnish European | Most frequent allele; transcript likely undergoes nonsense-mediated decay |
| c.224G>A p.Cys75Tyr (rs200811483) | Missense | VCV000222847, conflicting | 8.4×10⁻⁵ overall; 1.4×10⁻³ Middle Eastern | Leading allele in Egypt; North African cases |
| c.68G>A p.Cys23Tyr | Missense (RING) | VCV003363120, conflicting | Not retrieved | Second most frequent in the Spanish/UK cohort |
| c.481_482del p.Ser161fs (rs540072010) | Frameshift | VCV000985254, pathogenic/likely pathogenic for CMH31 | 1.5×10⁻⁴ | PMID 35273634 |
| c.277C>T p.Gln93Ter | Nonsense | VCV003062228, pathogenic | Not retrieved | Reported Libyan-Jewish founder allele (press release) |
| p.Leu37Val | Missense | VCV004057308, pathogenic (no assertion criteria), CMH31 | Absent | PMID 32451364 |
| c.956T>C p.Leu319Pro | Missense | VCV004057303, pathogenic (no assertion criteria), CMH31 | Not retrieved | |
| p.Lys146Thrfs*24 | Frameshift | c.437_442delinsCC (p.Lys146fs) listed as VUS | Absent | PMID 32451364 |
| c.107T>C p.Ile36Thr | Missense | Not retrieved | Not retrieved | Homozygous twins (PMID 39365612) |
| c.115T>G p.Cys39Gly | Missense | Novel | Not retrieved | Compound heterozygous (PMID 35273634) |
| c.270C>A p.Tyr90Ter; c.645_677delins21; c.526A>T p.Met176Leu (VUS) | Nonsense; in-frame delins; missense | Not in ClinVar at publication | Absent, absent, 2×10⁻⁵ | PMID 41202888 |
| c.159+1G>A; c.855-1G>A; c.713del p.Lys238fs | Splice; frameshift | Likely pathogenic | Not retrieved | ClinVar only |
| p.Ala48Val; p.Ile130Met | Missense | Conflicting | Not retrieved | Original heterozygous report (PMID 22821932) |

- ClinVar holds 182 TRIM63 records in total.
- No homozygotes for rare TRIM63 variants were present in gnomAD per the 2020 paper.
- In that paper, 3 of 5 missense variants lay in the RING domain and three substituted Cys with Tyr, consistent with disruption of zinc coordination.

**Origin.** All variants are germline. No somatic role is known.

**Functional consequence.** Loss of function.
- "TRIM63 mutations, identified in patients with HCM, impart loss-of-function effects on E3 ligase activity" (PMID 22821932; in vitro and mouse).
- "all 25 variants compromised the ability of MuRF1 to monoubiquitylate a titin fragment" and "17 variants significantly impaired or completely abolished auto-monoubiquitylation" (PMID 40332812; in vitro).
- "10 MuRF1 variants disrupted zinc binding or key stabilising interactions" (PMID 40332812; computational).

**Modifier genes.** TRIM54 (MuRF3) acts digenically (PMID 25801283). TRIM55 (MuRF2) variants modify HCM (PMID 24865491). One homozygous TRIM63 truncation carrier also carried a truncating MYBPC3 variant (PMID 32451364).

**Epigenetics and chromosomal abnormalities.** No disease-specific data exist. Large 1p36 copy-number variants in ClinVar are not TRIM63-specific.

---

## 5. Environmental Information

- No toxins, infectious agents or lifestyle factors are known to cause CMH31.
- Sustained athletic training and hypertension are potential aggravators, based on case-level evidence only (PMID 35273634).
- Mouse pharmacology suggests MuRF1-deficient hearts are abnormally sensitive to some stimuli. Fenofibrate induced cardiac hypertrophy in MuRF1-null mice (PMID 26764147; abstract not fully verified). The human relevance is unknown.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain**

1. Biallelic *TRIM63* variants (nonsense or frameshift with presumed nonsense-mediated decay, or RING-domain missense disrupting zinc binding) **lead to** absent or catalytically impaired MuRF1. *Demonstrated in vitro* (PMIDs 22821932, 40332812); NMD of p.Gln247Ter was suggested by RT-PCR (PMID 32451364).
2. Loss of MuRF1 ligase activity **results in** impaired auto-ubiquitination, impaired substrate ubiquitination and mislocalisation: "mislocalization of TRIM63 to sarcomere Z disks" and "impaired auto-ubiquitination, reduced ubiquitination and UPS-mediated degradation of myosin heavy chain 6" (PMID 22821932). *Demonstrated in adult cardiomyocytes.*
3. Reduced ubiquitin-proteasome turnover **leads to** accumulation of sarcomeric proteins (MYH6, cardiac MyBP-C) and of pro-hypertrophic signalling proteins (calcineurin PPP3CB, phospho-mTOR). *Demonstrated in vitro.* Consistent mouse data: "Protein levels of cMyBP-C were 29% higher in MuRF1 knockout" (PMID 19850579).
4. This **branches into** two disinhibited growth pathways:
   - **4a. Calcineurin–NFAT:** "MuRF1 directly ubiquitinated CnA in vitro" and "Polyubiquitination of CnA was attenuated in Murf1(-/-) mouse hearts" (PMID 24526353).
   - **4b. mTOR–S6K:** "activation of the MTOR-S6K and calcineurin pathways" on mutant expression in mouse heart (PMID 22821932). In MuRF1/MuRF2 double-knockout mice, hypertrophy was linked to chronically activated muscle protein synthesis (PMID 18157088).
   - Additional braking functions lost (cell models): MuRF1 "blocks PKCepsilon translocation to focal adhesions" (PMID 15596539) and restrains TRα signalling (PMID 26862156).
5. Unrestrained protein synthesis with reduced degradation **results in** cardiomyocyte hypertrophy, seen clinically as concentric or septal LV hypertrophy. *Demonstrated in mice; inferred in humans.*
6. Hypertrophy with cardiomyocyte stress **leads to** extensive replacement fibrosis. *Fibrosis and apoptosis were increased in knockout mice after pressure overload* (PMID 24526353). *The human link is inferred* from the high LGE burden.
7. Fibrosis and myocyte loss **result in** two clinical branches:
   - **7a.** Diastolic dysfunction, restrictive physiology, atrial enlargement, atrial fibrillation and stroke.
   - **7b.** Arrhythmic substrate (NSVT) and progressive systolic dysfunction, hypokinetic-dilated end-stage disease and apical aneurysm.
   - *Clinical observation; mechanism inferred* (PMIDs 32451364, 41202888).
8. **Skeletal muscle branch (uncommon):** MuRF1 loss, particularly with a TRIM54 variant, **leads to** protein-aggregate myopathy with mild weakness or raised CK (PMIDs 25801283, 30372688).

**Upstream vs downstream.** MuRF1 loss and proteostasis failure are upstream. Calcineurin, mTOR and PKCε activation are intermediate. Hypertrophy, fibrosis, arrhythmia and heart failure are downstream.

**Pathways and processes with ontology suggestions.**
- GO biological process: protein ubiquitination (GO:0016567); protein monoubiquitination (GO:0006513); proteasome-mediated ubiquitin-dependent protein catabolic process (GO:0043161); negative regulation of cardiac muscle hypertrophy (GO:0010614); cardiac muscle hypertrophy (GO:0003300); TOR signaling (GO:0031929); calcineurin-NFAT signaling cascade (GO:0033173); sarcomere organization (GO:0045214).
- GO molecular function: ubiquitin-protein transferase activity (GO:0004842); titin binding (GO:0031432).
- Cell types: cardiac muscle cell (CL:0000746); ventricular cardiac muscle cell (CL:2000046); fibroblast of cardiac tissue (CL:0002548, inferred from fibrosis); skeletal muscle fiber (CL:0008002).

**Metabolic involvement.** MuRF1 regulates cardiac energy metabolism in mice. Overexpression inhibited creatine kinase activity: "total CK activity was significantly inhibited" (PMID 19498199). Metabolic consequences of human MuRF1 loss have not been studied.

**Immune involvement.** None documented.

**Omics, single-cell, spatial and functional-genomic data.** No disease-specific datasets were identified for CMH31.

---

## 7. Anatomical Structures Affected

- **Primary organ:** Heart (UBERON:0000948), specifically:
  - left ventricle (UBERON:0002084)
  - interventricular septum (UBERON:0002094)
  - ventricular myocardium (UBERON:0001083; UBERON:0002349)
  - apex (aneurysm and LGE; no UBERON ID verified)
- **Secondary involvement:**
  - left atrium (UBERON:0002079): enlargement and atrial fibrillation
  - right ventricle: hypertrophy or biventricular end-stage disease
  - brain: cardioembolic stroke
  - skeletal muscle (UBERON:0001134): rare
- **Body systems:** Cardiovascular; musculoskeletal (minor).
- **Subcellular:** Sarcomere (GO:0030017), M band (GO:0031430), Z disc (GO:0030018). A nuclear role via GMEB-1 has been suggested (PMID 11927605; summary not verified verbatim).
- **Lateralisation:** Not applicable. Hypertrophy is typically concentric or symmetric: "symmetric hypertrophy" with septal and apical fibrosis and free-wall sparing in twins (PMID 39365612).

---

## 8. Temporal Development

- **Onset:** Mostly adolescence to mid-adulthood (15–69 years; mean 35). No congenital or infantile cases were retrieved. Onset is insidious and is often detected by ECG screening or family screening.
- **Stages:**
  1. ECG abnormalities without hypertrophy. Two homozygotes had grossly abnormal ECGs without meeting wall-thickness criteria (PMID 32451364).
  2. Concentric or septal hypertrophy with preserved ejection fraction.
  3. Extensive fibrosis and diastolic dysfunction.
  4. Hypokinetic-dilated end-stage disease, with or without apical aneurysm.
- **Rate and course:** Chronic, lifelong and progressive, sometimes rapidly. In one patient, septal thickness rose from 16 mm at age 15 to 27 mm at age 22 (PMID 35273634).
- **Remission:** None reported. One patient showed wall thinning from 33 mm to 17 mm, consistent with burn-out (PMID 32451364).
- **Critical window:** Early adulthood, before fibrosis is established, is the logical window for surveillance and ICD decisions. This is expert opinion (PMID 41202888).

---

## 9. Inheritance and Population

**Inheritance.** Autosomal recessive (HP:0000007).

**Penetrance.**
- Biallelic penetrance is high. A value of 0.95 was assumed in linkage analysis, giving a combined LOD score of 4.25 (PMID 32451364). PanelApp lists penetrance as "Complete".
- Penetrance is age-dependent, with onset ranging from 15 to 82 years.
- Heterozygotes are generally unaffected.

**Expressivity.** Variable, from ECG-only changes to 50 mm hypertrophy or transplantation.

**Anticipation and germline mosaicism.** Not reported.

**Prevalence among HCM patients** (population prevalence is unknown):

| Cohort | Biallelic TRIM63 | Source |
|---|---|---|
| Spain/UK-dominant referral cohort (n=4867) | About 0.4% | PMID 32451364 |
| Italy (n=517) | 6 (0.9%) | PMID 41202888 |
| Egypt | 8/374 (2.14%) vs 0.16% in a UK cohort | PMID 37431535 |
| France, HYPERGEN (n=200) | 3 homozygotes (1.5%) | PMID 39554508 |
| Israel (n=107) | 4.7% (press release only) | PMID 39866098; [EurekAlert](https://www.eurekalert.org/news-releases/1081451) |

**Consanguinity.** "Biallelic variants in the recessive HCM gene TRIM63 were detected in 2.1% of patients" in Egypt, "five-fold greater than European patients" (PMID 37431535). In that cohort, 28.4% reported first-cousin parents. Consanguinity was confirmed or suspected in 2 of 6 Italian families.

**Founder and population-specific alleles.**
- p.Gln247Ter is enriched in Ashkenazi Jewish gnomAD samples (allele frequency about 0.7%).
- p.Cys75Tyr is enriched in North African and Middle Eastern populations (1.34% of Egyptian HCM patients were homozygous; 0.5% of Egyptian controls were heterozygous).
- c.277C>T (p.Gln93Ter) is reported as common in Libyan Jews, with an estimated disease frequency of "1 in 14,400" (press release).

**Carrier frequency (my calculation from the allele frequencies above; not a published figure).** Under Hardy–Weinberg assumptions, p.Gln247Ter carriers are roughly 1 in 1,000 overall and roughly 1 in 70 among Ashkenazi Jews.

**Sex ratio.** Not formally reported. Published individual cases are predominantly male (5 of 6 non-elderly Italian and Russian cases; male twins), which may reflect ascertainment.

---

## 10. Diagnostics

**Clinical tests.**
- **ECG and Holter:** LVH voltage (81%), repolarisation abnormalities, QTc prolongation and NSVT (50%). ECG changes may precede hypertrophy.
- **Echocardiography:** Concentric or septal and apical hypertrophy, usually non-obstructive, with diastolic dysfunction and left atrial enlargement.
- **Cardiac MRI:** Extensive, often transmural LGE of the septum and apex. Quantified in twins as LGE 20.3% and 19.4%, native T1 1362 and 1346 ms, and extracellular volume 36.4% and 31.7% (PMID 39365612).
- **Laboratory:** CK is mildly raised in a minority. Troponin T was elevated in the twins. No specific biomarker exists.
- **Biopsy:** Not required. A skeletal muscle biopsy was normal in one patient (PMID 32451364). Protein aggregates were seen in the digenic case (PMID 25801283).

**Genetic testing.**
- Use a multigene HCM panel or exome/genome sequencing that includes *TRIM63* and is analysed under a recessive model.
- TRIM63 was absent from older panels. Reanalysis of exomes identified it in a French cohort: "Three genes-not included in the initial analysis-were identified: SVIL, FHOD3, and TRIM63" (PMID 39554508).
- Phase should be confirmed by parental testing.
- Variants are single-nucleotide changes and small indels. Microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not applicable.
- Classification is difficult. p.Gln247Ter and p.Cys75Tyr are "conflicting" in ClinVar because heterozygous findings are not diagnostic.
- TRIM63 is not on the ACMG secondary findings list v3.2 (ClinGen).

**Differential diagnosis.**
- Sarcomeric HCM, which more often shows asymmetric hypertrophy with obstruction.
- Infiltrative and storage disease. Amyloidosis, Fabry or Danon disease was suspected in 15% of TRIM63 cases and excluded (PMID 32451364).
- Other recessive HCM genes such as ALPK3.
- Hypertensive heart disease and athlete's heart.
- Restrictive cardiomyopathy.

**Screening.** Cascade testing of siblings carries a 25% risk. Clinical screening of biallelic relatives uses ECG, echocardiography and MRI.

---

## 11. Outcome / Prognosis

- **Mortality:** In the 2020 series there were no cardiovascular deaths, sudden deaths, or heart-failure deaths or transplants among 20 biallelic individuals, but follow-up was short (PMID 32451364).
- **Transplantation:** Later series include end-stage disease: "One patient underwent heart transplantation" (PMID 41202888).
- **Morbidity:**
  - LV systolic dysfunction in 20%
  - stroke in 20%
  - atrial fibrillation in 15%
  - NSVT in 50%
  - ICD implantation in 35% (PMID 32451364), and in 3 of 6 Italian cases
- **Survival statistics:** No 5- or 10-year survival, life-expectancy or QoL data exist.
- **Complications:** Heart failure, hypokinetic-dilated transformation, apical aneurysm with thrombus, thromboembolism and ventricular arrhythmia.
- **Prognostic factors (provisional):** LGE extent (all patients with LV dysfunction had LGE), truncating genotype, younger onset and extreme wall thickness. No validated prognostic biomarkers exist.
- **Recovery:** Not expected.

---

## 12. Treatment

No TRIM63-specific therapy or trial exists. A ClinicalTrials.gov search for TRIM63 returned only muscle-physiology studies using TRIM63 expression as an endpoint (the result set was only partly read).

Management follows general HCM guidelines: the 2024 AHA/ACC guideline (PMID 38718139) and the 2023 ESC cardiomyopathy guideline (PMID 37622657). Their specific recommendations were not retrieved in this session, so the items below reflect what was reported in TRIM63 patients.

| Intervention | Evidence in CMH31 | Ontology |
|---|---|---|
| Beta-blockers (e.g. metoprolol) | Used in 60% (PMID 32451364); both athletes (PMID 35273634) | NCIT:C29576; NCIT:C61845; CHEBI:6904 |
| Oral anticoagulation for AF or thrombus | Used in 25% | NCIT:C263 |
| ICD, primary or secondary prevention | 35%; "timely ICD implantation for arrhythmia risk" advised (PMID 41202888) | NCIT:C93238 (label hyphenated; verify) |
| Heart-failure therapy; heart transplantation | One transplanted or listed case (PMID 41202888) | NCIT:C15246 |
| Septal reduction, myosin inhibitors (mavacamten), disopyramide | Rarely relevant because obstruction is uncommon; no TRIM63 data | NCIT:C174901; CHEBI:756998; NCIT:C61730 |
| Genetic counselling | Recommended | NCIT:C15240 |

- **Gene, cell, RNA and immune therapies:** None exist. Gene replacement is conceptually plausible for a loss-of-function recessive disorder, but no preclinical programme was identified.
- **Pharmacogenomics:** No data.
- **Caution on MuRF1 inhibitors:** Small-molecule MuRF1 inhibitors are being explored for muscle wasting. One review notes "MuRF1 is also cardioprotective, revealing a yin and yang role of MuRF1" (PMID 32933049). Whether such inhibitors carry cardiac risk in humans is unknown.
- **Sport:** Restriction was advised in reported athletes. One continued competitive sport against advice and remained asymptomatic (PMID 35273634).

---

## 13. Prevention

- **Primary:** Carrier testing of partners (especially in consanguineous or founder populations), prenatal diagnosis or preimplantation testing. The Italian authors recommend "reproductive counselling for families."
- **Secondary:**
  - genotype siblings of affected individuals
  - serial ECG, echocardiography and MRI for biallelic individuals, including those with ECG-only changes
  - heterozygous relatives appear not to need intensive surveillance on current evidence, though the Israeli data leave this open
- **Tertiary:** Sudden-death risk stratification with ICD, AF detection with anticoagulation, heart-failure surveillance, and blood-pressure control.
- **Immunisation and public-health measures:** Not applicable.
- **Population or newborn screening:** None.

---

## 14. Other Species / Natural Disease

- No naturally occurring TRIM63-associated cardiomyopathy in companion or farm animals was retrieved. OMIA was not searched successfully.
- Orthologues: mouse *Trim63* (MGI:2447992) and rat *Trim63* (RGD:619964), per HGNC. NCBI Gene IDs for orthologues were not retrieved.
- The MuRF–titin axis is conserved in fish. In medaka and in human patients, titin mutations increased MURF1 binding and "enhanced titin degradation by ubiquitination" (PMID 31628103).
- Zoonotic transmission is not applicable.

---

## 15. Model Organisms

| Model | Design | Phenotype | Recapitulation | PMID |
|---|---|---|---|---|
| *Trim63*⁻/⁻ mouse | Constitutive knockout | Normal at baseline: "Single MuRF1 and MuRF2 KO mice are healthy and have normal muscles" | Poor at baseline, unlike humans | 18157088 |
| *Trim63*⁻/⁻ mouse with aortic constriction | Pressure overload | "Murf1(-/-) mice exhibited enhanced cardiac hypertrophy and left ventricular (LV) dysfunction," with more fibrosis and calcineurin activation | Good for hypertrophy, fibrosis and dysfunction, but needs a stressor | 24526353; 17272810 |
| MuRF1/MuRF2 double knockout | All four alleles inactivated | "developed extreme cardiac and milder skeletal muscle hypertrophy" | Shows redundancy; resembles extreme human cases | 18157088 |
| Mutant-TRIM63 transgenic mouse | Switchable cardiac expression | "Induced expression of the mutant TRIM63 in the mouse heart was associated with cardiac hypertrophy," reversed on switching off | Supports pathogenicity, but is an overexpression model rather than a recessive one | 22821932 |
| MuRF1 cardiac overexpression mouse | Transgenic | "nonprogressive thinning of the left ventricular wall"; rapid failure after aortic constriction | Opposite direction; shows dose sensitivity | 19498199 |
| MuRF1 knockout atrophy models | Constriction release, dexamethasone, doxorubicin | "MuRF1 is essential for cardiac atrophy in vivo" | Mechanistic | 19168726; 30871347 |
| Neonatal rat ventricular myocytes | Overexpression | MuRF1 inhibits phenylephrine-induced hypertrophy | In vitro | 15596539 |
| Recombinant protein assays | 25 patient variants | Loss of titin and auto-ubiquitylation | In vitro | 40332812 |

**Limitations.**
- Single-knockout mice need an added stress (or MuRF2 loss) to develop disease, whereas human biallelic loss appears sufficient.
- No knock-in mouse of a human allele was identified.
- Promoter and inducible-system details for the 2012 transgenic model were not retrieved.
- Searches for iPSC-cardiomyocyte or zebrafish TRIM63 models failed (Europe PMC returned errors), so their absence is not established.

**Resources.** MGI (MGI:2447992), RGD (RGD:619964).

---

## Key Evidence Gaps

- The full text of the Israeli study (PMID 39866098) was not accessible. This matters most for the unresolved question of whether heterozygotes are at increased risk.
- OMIM's clinical synopsis and GeneReviews were not read directly.
- There are no natural-history, survival, QoL or treatment-response data specific to CMH31.
- Several HPO and NCIT terms lacked exact label matches and are flagged in the tables.

## Principal References

- Salazar-Mendiguchía J, et al. Heart 2020;106:1342–1348. PMID 32451364. [PMC7476281](https://pmc.ncbi.nlm.nih.gov/articles/PMC7476281)
- Chen SN, et al. Circ Res 2012;111:907–919. PMID 22821932. [PMC3482312](https://pmc.ncbi.nlm.nih.gov/articles/PMC3482312)
- Ploski R, et al. Circ Res 2014;114:e2–5. PMID 24436435
- Olivé M, et al. Hum Mol Genet 2015;24:3638–3650. PMID 25801283
- Jokela M, et al. J Neuromuscul Dis 2019;6:143–146. PMID 30372688
- Andreeva S, et al. Front Genet 2022;13:743472. PMID 35273634. [PMC8901572](https://pmc.ncbi.nlm.nih.gov/articles/PMC8901572)
- Allouba M, et al. Eur Heart J 2023;44:5146–5158. PMID 37431535. [PMC10733735](https://pmc.ncbi.nlm.nih.gov/articles/PMC10733735)
- Pu L, et al. Eur Heart J 2024;45:4546–4547. PMID 39365612. [Article](https://academic.oup.com/eurheartj/article/45/42/4546/7811181)
- Jaouadi H, et al. Front Med 2024;11:1480947. PMID 39554508
- Ruhrman Shahar N, et al. Circ Genom Precis Med 2025;18:e004864. PMID 39866098. [Press release](https://www.eurekalert.org/news-releases/1081451)
- Hespe S, et al. J Am Coll Cardiol 2025;85:727–740. PMID 39971408
- Chunthorng-Orn J, et al. Int J Mol Sci 2025;26:3921. PMID 40332812
- Bonanni F, et al. Int J Cardiol 2026;444:134010. PMID 41202888. [Open-access PDF](https://flore.unifi.it/retrieve/b434e4d0-4ff1-48e2-9048-5d800667b205/1-s2.0-S0167527325010538-main.pdf)
- Su M, et al. Int J Mol Sci 2014;15:9302–9313. PMID 24865491
- Higashikuse Y, et al. Dis Model Mech 2019;12:dmm041103. PMID 31628103
- Mouse and cell models: Willis MS 2007 (PMID 17272810); Witt CC 2008 (PMID 18157088); Willis MS 2009 (PMIDs 19168726, 19498199); Mearini G 2010 (PMID 19850579); Maejima Y 2014 (PMID 24526353); Arya R 2004 (PMID 15596539); Wadosky KM 2016 (PMID 26862156); Willis MS 2019 (PMID 30871347)
- Reviews and guidelines: Peris-Moreno D 2020 (PMID 32933049); Walsh R 2022 (PMID 34526680); Ommen SR 2024 (PMID 38718139); Arbelo E 2023 (PMID 37622657); Cirino AL, GeneReviews (PMID 20301725)
- Databases: [PanelApp](https://panelapp.genomicsengland.co.uk/panels/49/gene/TRIM63/); [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:16007); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/?term=621270); [HGNC](https://rest.genenames.org/fetch/symbol/TRIM63); [Ensembl variation rs148395034](https://rest.ensembl.org/variation/human/rs148395034?content-type=application/json;pops=1); ClinVar E-utilities

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 21 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 36 |
| On topic | 19 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32451364`: "autosomal recessive condition characterized by moderate to severe hypertrophy, high incidence of ventricular arrhythmias, extensive fibrosis, and frequent left ventricular dysfunction"
  - closest text in source: "Moreover, the clinical profile of these patients (moderate to severe hypertrophy, high incidence of ventricular arrhythmias, extensive fibrosis and frequent LV systolic dysfunction) suggests that individuals homozygous and compound heterozygous for variants in TRIM63 are at high risk of adverse events"
- `PMID:41202888` *(abstract only)*: "frequent transition to hypokinetic-dilated end-stage cardiomyopathy"
  - closest text in source: "BACKGROUND: Hypertrophic cardiomyopathy (HCM) is typically linked to dominant variants in sarcomeric genes, but rare minor genes, including TRIM63 coding for an E3 ubiquitin-protein ligase, have recently emerged as potential causes of recessive HCM"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11927605` (1 mention) - Muscle-specific RING finger-1 interacts with titin to regulate sarcomeric M-line and thick filament structure and may have nuclear functions via its interaction with glucocorticoid modulatory element binding protein-1.
  - shared terms: cardiac

Weighed against this report's own most characteristic terms: `trim63`, `variant`, `hcm`, `hypertrophy`, `cardiomyopathy`, `disease`, `heart`, `biallelic`, `patient`, `hypertrophic`, `heterozygous`, `recessive`, `cohort`, `fibrosis`, `murf1`, `dysfunction`, `read`, `cmh31`, `lge`, `cardiac`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Terms whose name was checked | 28 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 17 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001712` (2 mentions) - the report calls it "Max wall thickness 19.2 ± 5.6 mm; >25 mm in 15%; ECG LVH 13/16 (81%)", "Up to 40 mm (PMID 41202888) and 48–50 mm (PMID 35273634)"; HP calls it **Left ventricular hypertrophy**
- `HP:0001685` (1 mention) - the report calls it "10/12 (83%), transmural and multi-segment; extensive in 5/5 imaged Italian cases"; HP calls it **Myocardial fibrosis**
- `HP:0025168` (1 mention) - the report calls it "Progressive to restrictive filling (PMID 35273634); at least moderate in all Italian cases"; HP calls it **Left ventricular diastolic dysfunction**
- `HP:0005110` (1 mention) - the report calls it "3/20 (15%) vs 0/40 in heterozygous/wild-type relatives"; HP calls it **Atrial fibrillation**
- `HP:0001297` (1 mention) - the report calls it "4/20 (20%), none disabling"; HP calls it **Stroke**
- `HP:0031295` (1 mention) - the report calls it "LA 43 ± 5 mm vs 32 ± 5 mm in relatives"; HP calls it **Left atrial enlargement**
- `HP:0002094` (1 mention) - the report calls it "Presenting feature in 15%"; HP calls it **Dyspnea**
- `HP:0005184` (1 mention) - the report calls it "QTc 480–563 ms in case reports (PMIDs 35273634, 24436435)"; HP calls it **Prolonged QTc interval**
- `HP:0032092` (1 mention) - the report calls it "0/20; one Italian case reached 80 mmHg with Valsalva"; HP calls it **Left ventricular outflow tract obstruction**
- `HP:0001667` (1 mention) - the report calls it "Case report (PMID 35273634)"; HP calls it **Right ventricular hypertrophy**
- `HP:0001635` (1 mention) - the report calls it "2/6 Italian cases became hypokinetic-dilated"; HP calls it **Congestive heart failure**
- `HP:0003236` (1 mention) - the report calls it "label differs; verify"; HP calls it **Elevated circulating creatine kinase activity**
- `HP:0003701` (1 mention) - the report calls it "Single cases (PMIDs 30372688, 25801283)"; HP calls it **Proximal muscle weakness**
- `NCIT:C263` (1 mention) - the report calls it "Used in 25%"; NCIT calls it **Anticoagulant Agent**
- `NCIT:C93238` (1 mention) - the report calls it "label hyphenated; verify"; NCIT calls it **Implantable Cardioverter-Defibrillator**
- `NCIT:C15246` (1 mention) - the report calls it "One transplanted or listed case (PMID 41202888)"; NCIT calls it **Heart Transplantation**
- `NCIT:C15240` (1 mention) - the report calls it "Recommended"; NCIT calls it **Genetic Counseling**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0016567` (1 mention) - the report calls it "GO biological process: protein ubiquitination"; GO calls it **protein ubiquitination**
- `GO:0004842` (1 mention) - the report calls it "GO molecular function: ubiquitin-protein transferase activity"; GO calls it **ubiquitin-protein transferase activity**
- `CL:0000746` (1 mention) - the report calls it "Cell types: cardiac muscle cell"; CL calls it **cardiac muscle cell**
- `UBERON:0000948` (1 mention) - the report calls it "Primary organ:** Heart"; UBERON calls it **heart**, and lists "branchial heart" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `GO:0030017` (1 mention) - the report calls it "Subcellular:** Sarcomere"; GO calls it **sarcomere**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001712` - called "Max wall thickness 19.2 ± 5.6 mm; >25 mm in 15%; ECG LVH 13/16 (81%)", "Up to 40 mm (PMID 41202888) and 48–50 mm (PMID 35273634)"
- `MGI:2447992` - called "Trim63", "Orthologues: mouse *Trim63"

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0979573` (4 mentions)
- `MONDO:0024573` (1 mention)
- `HP:0005157` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `MGI`, `RGD`.