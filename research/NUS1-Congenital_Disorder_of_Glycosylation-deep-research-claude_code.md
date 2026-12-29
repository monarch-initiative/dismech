---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-08T17:49:20.409527'
end_time: '2026-12-08T18:16:58.663770'
duration_seconds: 1658.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NUS1-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0014904
  category: Mendelian
  causal_genes: NUS1
  omim_id: OMIM:617082
  synonyms: CDG1AA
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
  - claude-opus-5
  web_search_requests: 3
  num_turns: 27
  total_cost_usd: 4.475797380000001
  session_id: 5926d142-0c99-4fb7-aa9e-149ef94f2a7f
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 241
  retrieval_calls: 238
  assistant_text_blocks: 8
citation_count: 35
reference_validation:
  total_references: 88
  verified: 85
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.034
  relevance_assessed: 85
  on_topic: 50
  off_topic: 1
  off_topic_references:
  - PMID:42895853
  unresolved_references:
  - PMID:38385661
  - DOI:10.1016/j.seizure.2024.11.012
  - DOI:10.1007/s12035-024-04123-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 191
  verified: 130
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 47
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: HP:0200134
    reported_labels:
    - DEE
    ontology_label: Epileptic encephalopathy
  - term_id: GO:0005764
    reported_labels:
    - lysosome
    - 'lysosome**: the site of the secondary cholesterol/glycosphingolipid storage
      lesion and reduced hydrolase activity'
    ontology_label: lysosome
  - term_id: CL:0000121
    reported_labels:
    - "Purkinje cell \u2014 inferred from cerebellar atrophy and neuronal loss, not\
      \ directly demonstrated"
    ontology_label: Purkinje cell
  - term_id: CL:0011005
    reported_labels:
    - "GABAergic interneuron \u2014 demonstrated for the paralogous Dhdds mouse, PMID\
      \ 42725623"
    ontology_label: GABAergic interneuron
  - term_id: CL:0000057
    reported_labels:
    - "fibroblast \u2014 the principal patient-derived experimental cell type"
    - Fibroblasts
    - Patient primary dermal fibroblasts
    ontology_label: fibroblast
  labels_variant: 8
  not_configured: 58
  not_configured_terms:
  - EXT_ID:40590478
  - EXT_ID:38291835
  - EXT_ID:35949226
  - OMIM:617082
  - OMIM:617831
  - DOID:0080553
  - GARD:0025031
  - DOID:0080227
  - GARD:0016260
  - ORPHA:500484
  - ORPHA:442835
  - Orphanet:137
  - DOID:5212
  - MGC:7199
  - NCBIGene:116150
  - NC_060930.1:118
  - MP:0008943
  - MP:0011140
  - MP:0011141
  - MP:0012201
  - MP:0020321
  - MP:0002628
  - MP:0002118
  - MP:0009355
  - MP:0010359
  - MP:0010026
  - MP:0001552
  - MP:0001554
  - MP:0011131
  - MP:0004003
  - ORPHA:137
  - MGI:1196365
  - RGD:1307879
  - RGD:1317328
  - SGD:S000002352
  - Chr10:52
  - MGI:5620526
  - MGI:5620527
  - MGI:5911854
  - MGI:6361026
  - MP:0011096
  - MP:0000259
  - MP:0011092
  - MP:0005621
  - MP:0003191
  - MP:0004950
  - MP:0003229
  - MP:0001698
  - MP:0011098
  - MP:0001914
  - MP:0013848
  - MP:0020830
  - MP:0003231
  - MP:0011523
  - MP:0011205
  - MP:0000180
  - MGI:1917614
  - RGD:41332271
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NUS1-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0014904 (if available)
- **Causal gene(s):** NUS1
- **OMIM:** OMIM:617082
- **Synonyms:** CDG1AA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NUS1-Congenital Disorder of Glycosylation** covering all of the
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

I'll research this systematically, starting with the core identifiers and gene information.

PMC is bot-gated for the fetch tool. Let me use the NCBI E-utilities API directly.

Good bibliography. Now fetching primary sources via Europe PMC and ontology APIs.

Europe PMC had a transient outage. Retrying those fetches with alternate endpoints.

## Retrieval log

- **Europe PMC:** The first attempt for all three papers timed out after 30 s. I retried once and all three returned HTTP 200 with JSON. The NCBI PubMed fallback was not needed.
- **PMC full text (efetch, db=pmc):** Worked for Paper 1 (PMC12221205) and Paper 3 (PMC9205445). For Paper 2 (PMC10828623) it returned only front matter and abstract, because the publisher does not allow full-text XML.
- **Final URLs read:**
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40590478&resultType=core&format=json
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38291835&resultType=core&format=json
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35949226&resultType=core&format=json
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12221205&retmode=xml (read at offsets 0 and 39904)
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10828623&retmode=xml
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9205445&retmode=xml
- **Source-quality flags:** Paper 1 Results beyond about character 79,800 (and the last 17k characters) came only as a model-extracted summary. Those items are marked "(summary)" below. Quotes from these non-preapproved sources are kept short, and all quotes are under 25 words.

---

## Paper 1: Brooker SM et al., Ann Neurol 2025;98(3):561-572 (PMID 40590478, PMCID PMC12221205, open access, CC BY-NC)

**Cohort and variants**
- 41 subjects, 38 distinct heterozygous variants. The abstract says: "We identified 41 subjects carrying 38 different pathogenic or likely pathogenic heterozygous NUS1 variants."
- Variant types (verbatim): 25 loss-of-function small indels or SNVs (6 stop-gain, 16 frameshift, 2 essential splice, 1 start-codon loss), 7 whole-gene deletions, 1 single-exon frameshift deletion, and 5 missense.
- Inheritance: de novo in 28. For 12, parental testing could not be completed. Case #4 had maternal inheritance (c.26G>A, p.Trp9*) with affected relatives.
- Sex: 26 female, 15 male. Age at most recent assessment: 4 to 64 years.

**Age at onset (verbatim)**
- Seizures: "median age of seizure onset = 2.5 years, range birth to 29 years." 14 cases had onset at 2 years or younger.
- Movement disorders: "median age of onset = 3 years, and range birth to 20 years," with 18 cases at 2 years or younger.

**Feature frequencies (Table 1, verbatim counts, n=41)**

| Feature | n (%) |
|---|---|
| Developmental delay | 34 (82.9%) |
| Intellectual disability | 36 (87.8%) |
| Any movement disorder | 36 (87.8%) |
| Myoclonus | 28 (68.3%) |
| Ataxia | 26 (63.4%) |
| Tremor | 26 (63.4%) |
| Dystonia | 13 (31.7%) |
| Parkinsonism | 6 (14.6%) |
| Paroxysmal movement disorder | 4 (9.8%) |
| Tics | 2 (4.9%) |
| Chorea | 1 (2.4%) |
| Epilepsy | 28 (68.3%) |
| Tonic-clonic seizures | 18 (43.9%) |
| Febrile seizures | 9 (22.0%) |
| Myoclonic seizures | 8 (19.5%) |
| Absence or myoclonic absence | 8 (19.5%) |
| Eyelid myoclonia | 6 (14.6%) |
| Myoclonic astatic | 3 (7.3%) |
| Focal seizures | 4 (9.8%) |
| Non-convulsive status epilepticus | 2 (4.9%) |
| Dysarthria | 13 (31.7%) |
| Anxiety | 12 (29.3%) |
| Pyramidal tract signs | 6 (14.6%) |
| Attention deficits | 4 (9.8%) |
| Sensorineural hearing loss | 3 (7.3%) |
| Slowly progressive course | 20 (48.8%) |
| Static course | 18 (43.9%) |

- Other abstract figures: epilepsy and movement disorder together in 56.1%, movement disorder alone in 31.7%, epilepsy alone in 12.2% (Figure 1B caption). "for 13 of these cases the movement disorder was not accompanied by epilepsy."
- Intellectual disability severity (verbatim): "Nine cases had a moderate degree of intellectual disability, 4 cases had a severe intellectual disability, and for 3 cases the degree of intellectual disability was not formally characterized." Most were classified as mild, but no mild count is given. FSIQ was available for 7 cases, ranging from 32 to 74.
- Developmental regression in language and motor function occurred in a subset of cases (example cases #1 and #2).
- Movement disorder notes: "27/41" had a complex multi-movement phenotype. Myoclonus was "typically generalized affecting the limbs, face, and trunk," and "In 4 cases, myoclonus was noted to be alcohol responsive." Ataxia was "often mild in severity." Seven cases had only mild gait ataxia and intention tremor.
- Epilepsy: "Tonic–clonic seizures were the most common seizure type." Eyelid myoclonia was an early feature in both index cases.

**Autism, scoliosis, MRI**
- Autism: "Other observed neuropsychiatric features included autism spectrum disorder and attention deficits." No count is given. (summary, confirmed by absence from Table 1)
- Scoliosis: not in Table 1 and not reported as a cohort feature in the text I read. (summary)
- MRI (verbatim): "brain magnetic resonance imaging (MRI) did not consistently demonstrate significant abnormalities." Cerebellar atrophy in cases #1, #16, #35 and #36. (summary)
- DaTscan: performed in 5 cases. (summary)

**Antiseizure medications**
- Myoclonus (verbatim): "medications that were effective in improving myoclonus in at least 1 patient included clonazepam, brivaracetam, levetiracetam, zonisamide, and propranolol."
- Tremor (verbatim): propranolol and clonazepam "both effective at partially alleviating tremor in 2 cases, respectively."
- Parkinsonism (verbatim): carbidopa-levodopa "was effective in 1 of these cases," out of 2 trialed.
- Epilepsy (summary): ASM effectiveness data were available for 24 cases. "just under half (42%) had complete seizure control," and "only 3 cases (12%) had less than 25% improvement." Drugs reported effective: clobazam, clonazepam, ethosuximide, lamotrigine, levetiracetam, sultiame, topiramate, valproate. Carbamazepine and lacosamide helped focal seizures.

**Genotype-phenotype statements**
- Abstract (verbatim): "There was no observed genotype–phenotype correlation, suggesting that other genetic or acquired factors impact the clinical presentation."
- Discussion (summary): "even cases with identical pathogenic variants demonstrated significant variability in phenotype." Missense variants "spanned across the entire gene without clustering in any specific protein domain."
- Identical variants recur in unrelated cases: p.Arg290Cys in cases #36 and #37; the same de novo frameshift duplication in #23 and #33.

---

## Paper 2: Williams LJ et al., Mov Disord Clin Pract 2024;11(1):76-85 (PMID 38291835, PMCID PMC10828623)

**Access:** The PMC XML states that the publisher does not allow full-text XML download. PMC metadata lists open access as "no." Europe PMC lists a free full-text link (https://europepmc.org/articles/PMC10828623). I did not fetch it. Only the abstract is available to me, so the literature-review frequencies could not be retrieved.

**Cohort (verbatim from abstract):** "We describe three patients with heterozygous variants in DHDDS and five with variants affecting NUS1."
- Phenotype (verbatim): "They bear a remarkably similar phenotype of a movement disorder dominated by multifocal myoclonus."
- Diagnostic clues: "myoclonus exacerbated by action and facial involvement," and "slowly progressive or stable, gait ataxia with disproportionately impaired tandem gait." Myoclonus "is confirmed with neurophysiology, including EMG of facial muscles."
- Per-patient features, variants and ages are not in the abstract.

**Literature review (verbatim from abstract):** "Ninety-eight reports of heterozygous variants in DHDDS, NUS1 and chromosome 6q22.1 structural alterations spanning NUS1." The convergent phenotype listed is "hypotonia at birth, developmental delay, multifocal myoclonus, ataxia, dystonia and later parkinsonism with or without generalized epilepsy." Other features: "periodic exacerbations, stereotypies, anxiety, and dysmorphisms." Imaging "is normal or non-specific."
- **Frequencies for myoclonus, ataxia, epilepsy, tremor, intellectual disability and retinitis pigmentosa: not retrieved.** The abstract gives no percentages or counts. Tremor and retinitis pigmentosa are not mentioned in the abstract.

**DHDDS vs NUS1 comparison:** The abstract describes the two genes as sharing a phenotype, "classically with prominent epilepsy," and as "remarkably similar." It gives no per-gene frequency comparison.

**Diagnostic recommendation (verbatim):** "Recognition of their shared phenotype may expedite diagnosis through chromosomal microarray and by including DHDDS/NUS1 in movement disorder gene panels."

---

## Paper 3: Riboldi GM et al., Tremor Other Hyperkinet Mov (N Y) 2022;12:21 (PMID 35949226, PMCID PMC9205445, open access, CC BY)

**Case (full text read verbatim)**
- Patient: "a 28-year-old African-American woman" with myoclonus and epilepsy.
- Variant: a new de novo missense variant, c.868C>T (p.Arg290Cys). Reclassified from VUS to likely pathogenic (ACMG PM1, PM2, PM5, PM6, PP3). Absent from population datasets.
- Onset: "A teacher noticed 'hand tremors' at the age of 4 years." The tremor was later identified as myoclonus. The first generalized myoclonic seizure was at age 13. Focal seizures with secondary generalization followed.
- Development: normal early development. "a mild learning disability" but finished high school and started college. Cognitive profile "was not formally assessed," with a "decline over the years affecting her school career."
- Examination at last evaluation: multifocal myoclonus at rest, mostly face and distal upper limbs. "mild action myoclonus at target" and "no clear stimulus sensitivity." "only very mild cerebellar signs" and "no significant gait impairment."
- EEG: "diffuse excessive fast activity." MRI: "mild cerebellar atrophy" (figure at age 25).
- Treatments and response:
  - Zonisamide, then topiramate: "with good control of the seizures."
  - Clonazepam: "with moderate benefit."
- Prior genetic testing: a 21-gene progressive myoclonic epilepsy panel and DRPLA expansion testing were negative.

**Literature review**
- Body (verbatim): "So far, 22 cases of patients with NUS1 variants with variable clinical presentations have been reported in the literature."
- No per-feature frequencies are given. Qualitative statements (verbatim where quoted):
  - Myoclonus: "frequently presented with cortical myoclonus which was multifocal, mostly appendicular."
  - Epilepsy: "Seizure control may require polypharmacy but there are no reports of treatment-refractory epilepsy."
  - Ataxia: "usually mild and mainly appendicular."
  - Intellectual disability: "usually not incapacitating"; severe ID described in "a few patients."
  - Imaging: "usually normal or showed mild cerebellar atrophy." Corpus callosum thickening in one case.
  - Baclofen: helped myoclonus "in two reports."
- Figure 1 summarizes variants with ataxia, ID, or both, with or without epilepsy.
- The paper names the syndrome MEAID (myoclonus, epilepsy, ataxia, intellectual disability).

**Diagnostic recommendations (verbatim)**
- Conclusion: "we suggest that the NUS1 gene should be included in the genetic screening for myoclonus epilepsy as well as MEAID syndrome."
- Abstract: "NUS1 should be included in the genetic screening of undiagnosed forms of myoclonus, myoclonus-ataxia, and progressive myoclonus epilepsies."
- Clues: multifocal facial "mini-myoclonus" may be "an important clue for suspecting variants of this gene."
- The authors note that GTR lists no US myoclonic epilepsy gene panel that includes NUS1.

**Not retrieved:** Nothing material. The last ~11k characters were reference entries only.

# NUS1 papers: retrieval report

Europe PMC's search endpoint timed out on the first attempt for all four PMIDs. The retry worked for three of them. The fourth (29100083) timed out twice, so I moved to the NCBI fallbacks. Europe PMC's fullTextXML endpoint then timed out once and returned HTTP 500 on the retry, which is permanent, so I stopped there.

**URLs that worked:**
- Europe PMC search (EXT_ID) for 33731878, 32289257, 40902550
- NCBI efetch, PMC, id=8263489 (33731878 full text)
- NCBI efetch, PubMed, id=29100083 (abstract)
- NCBI efetch, PMC, id=5673604 (29100083; front matter and abstract only)

## 1. PMID 33731878: Yu SH et al., Genet Med 2021;23(7):1305-1314 (full text read)

Full text is open access (PMC8263489). Most of the text was verbatim. The Discussion tail was model-summarized, and I did not rely on it except where noted.

- **Patients and variants (all de novo, heterozygous):**
  - P1: c.734G>T (p.Gly245Val). 14-year-old female with borderline ID (full-scale IQ 76), seizures, cerebellar intention tremor, ocular flutter, and mild gait ataxia.
  - P2: c.752T>G (p.Leu251*). 35-year-old female with moderate ID, seizures, tremor, and slight gait ataxia.
  - P3: c.415+1G>A. 5-year-old male with developmental delay, seizures, tremor, dysarthria, and subcortical parietal gliosis on MRI.
  - Functional work used fibroblasts from P1 and P2 only.
- **NgBR:** "a 50% reduction in the steady-state level of NgBR protein in both patient cell lines." qPCR showed a 30% transcript reduction in P1 and none in P2, and the authors suggest nonsense-mediated decay in P2.
- **NPC2:** decreased in both patient lines, "with P2 fibroblasts more strongly impacted." No numbers given.
- **Dolichol:** "total polyprenol and dolichol lipids were diminished" in both lines. No values given.
- **Filipin / lysosomal cholesterol:** increased lysosomal cholesterol. "cholesterol storage was more apparent in these cells compared to P2" (P1 versus P2).
- **Transferrin and glycosylation:** P1 had a "normal serum transferrin test." The authors state that "normal serum transferrin profiles do not support biosynthetic glycosylation defects." LAMP2 showed no significant mobility shift. Acid-beta-glucosidase and beta-hexosaminidase activity was reduced.
- **Zebrafish model:** translation-blocking morpholino against nus1, not CRISPR. "0.5μM consistently reducing steady-state levels ~50%" from 1-6 dpf.
  - Behavior was measured with a Zebrabox at 5-8 dpf. Morphants "spent 40% more time swimming at high velocity," and about 25% "swim in a circle around the periphery of the well."
  - Filipin showed cholesterol accumulation in the hindbrain, spinal cord, and motor neurons.
- **2-hydroxypropyl-beta-cyclodextrin:** 2.5 mM, given at 4 dpf and again at 6 dpf. It reduced filipin storage and Lamp1 accumulation, and it "significantly improved" swim parameters, including distance, speed, and swim events. The text gives no effect sizes.
- **Mechanism:** the authors conclude haploinsufficiency. Their words: "these findings reinforce the idea that cellular phenotypes occur in NUS1 heterozygotes due to haploinsufficiency." Overexpressing WT or p.Gly245Val NgBR in HeLa cells produced no lysosomal cholesterol storage, which they read as evidence against a dominant-negative effect. gnomAD o/e for NUS1 is 0 (CI 0-0.25).

**Caution on the model summary:** it said the excerpt does not use the term "haploinsufficiency" and gave morpholino units as nM. The verbatim text contradicts both, so I used the verbatim text.

## 2. PMID 32289257: Zdrazilova L et al., Clin Chim Acta 2020;507:88-93 (abstract only)

Not open access: Europe PMC lists no PMCID, and full text is subscription-only. I could not read the full text. What the abstract states:

- **Sample types:** urine from 75 controls, 6 CDG patients, and 43 patients with suspected CDG. Tissue (frontal cortex, liver, muscle, heart) from "2 patients with mutation in the NUS1 gene and controls."
- **Isoform measure:** the ratio of dolichol 18 to dolichol 19 (Dol18/Dol19), measured by LC-MS/MS. Plasma is not mentioned.
- **Result:** "The ratio of Dol18/Dol19 was significantly higher in both urine and tissue samples from patients with mutation in NUS1 in comparison to controls."
- **Reference and cutoff:** a reference range was established from control urine, and the ratio correlated with age in controls. The abstract gives no numeric values for patients, controls, or the cutoff.
- **Other CDGs:** the abstract does not report Dol18/Dol19 values for the 6 CDG patients.
- **NUS1 patient count:** 2 patients (tissue samples only).

## 3. PMID 40902550: Pieters E, Jaeken J, Wilson MP, Mol Genet Metab 2025;146(1-2):109226 (abstract only)

Subscription-only, with no PMCID. The abstract (Europe PMC) is a review abstract:

- **NUS1-CDG classification:** the abstract does not name NUS1-CDG. It says that disorders "affecting the synthesis or utilization of dolichol... are therefore classified as Congenital Disorders of Glycosylation (CDG)."
- **Disorders named:** none in the abstract. The Europe PMC keyword list includes Dpagt1, Dpm1, Dhrsx, Srd5a3, Nus1, Dhdds, Alg5, Dpm3, Mpdu1, Dpm2, and Dolk. These are keywords only, not confirmed as the review's full list.
- **Biomarkers:** the abstract says the review "discuss[es] the existing biomarkers for diagnosis," but names none.
- **Therapy:** the abstract mentions "the potential for effective therapies" without specifics.

## 4. PMID 29100083: Hamdan FF et al., Am J Hum Genet 2017;101(5):664-685 (abstract only)

Neither the full text nor the per-patient data was retrievable. The PubMed abstract (NCBI) is the only source. PMC5673604 returned front matter and the abstract only, because the publisher does not allow full-text XML download. Europe PMC fullTextXML returned HTTP 500 after one timeout.

- **Causal-gene sentence (abstract, verbatim):** "we were able to provide a causal link between DEE and the following genes: NTRK2, GABRB2, CLTC, DHDDS, NUS1, RAB11A, GABBR2, and SNAP25."
- **Cohort context:** whole-genome sequencing of 197 individuals with unexplained DEE. A molecular diagnosis was made in 63/197 (32%).
- **Not retrieved:** the number of NUS1 individuals, the variants, the phenotypes, and the NUS1 entry in any table.

Sending the fullTextXML URL again would fail the same way. The PMC5898252 commentary is related but was not fetched.

## NUS1 retrieval report: 18 PMIDs

**Access:** I read PubMed abstracts for all 18 PMIDs. I read PMC full-text XML for the 10 records that list a PMCID. Three PMC XMLs were publisher-restricted and gave abstract only. Several full-text reads were truncated, and I used a model summary for the remainder of those. Where a detail rests on that summary, I say so. I did not run the Europe PMC step: the 10 records with a PMCID were already in PMC, and the 8 without one were not checked for open access, so only their abstracts are available.

Rules applied: quotes are kept under 125 characters, and most findings are paraphrased.

---

## Group 1: NUS1 and Parkinson's disease / tremor

### PMID 30348779
Guo JF, Zhang L, Li K, et al. Coding mutations in NUS1 contribute to Parkinson's disease. Proc Natl Acad Sci U S A. 2018;115(45):11567-11572. doi:10.1073/pnas.1809969115. PMCID PMC6233099.
- Access: abstract only (publisher does not allow XML full text).
- Discovery: exome sequencing of 39 early-onset PD patients, their parents, and 20 unaffected siblings. Twelve genes carried de novo variants, including NUS1.
- Case-control: two cohorts, 1,852 PD / 1,565 controls and 3,237 PD / 2,858 controls. The abstract reports "NUS1 harbors significantly more rare nonsynonymous variants (P = 1.01E-5, odds ratio = 11.3)."
- rsIDs and per-cohort statistics: not in the abstract.
- Drosophila: NUS1 loss reduced climbing, dopamine levels, and dopaminergic neuron number.
- Replication: the independent studies below did not replicate this, except Jiang 2022, which came from the same group.

### PMID 34635350
Jiang L, Mei JP, Zhao YW, et al. Low-frequency and rare coding variants of NUS1 contribute to susceptibility and phenotype of Parkinson's disease. Neurobiol Aging. 2022;110:106-112. doi:10.1016/j.neurobiolaging.2021.09.003.
- Access: abstract only (no PMCID in the record).
- Cohort 1: WES of 1,542 cases and 1,625 controls. Thirteen variants were found (10 rare, 3 low-frequency). Rare-variant burden p = 0.016.
- Meta-analysis with the group's earlier cohort (3,210 cases, 2,807 controls): rs539668656, OR = 2.82, p = 0.016.
- Genotype-phenotype: carriers of rare variants or rs539668656 had earlier onset, depression, emotional impairment, and more severe disease.
- Replication: partial. The group is the same Xiangya group as the Guo 2018 study.

### PMID 33309333
Bustos BI, Bandres-Ciga S, Gibbs JR, et al.; IPDGC. Replication assessment of NUS1 variants in Parkinson's disease. Neurobiol Aging. 2021;101:300.e1-300.e3. doi:10.1016/j.neurobiolaging.2020.11.007. PMCID PMC8958942.
- Access: full text (NIH author manuscript).
- Cohorts: IPDGC-WES, 1,040 cases and 452 controls. AMP-PD WGS, 1,647 cases and 1,050 controls. Plus 15 PD-GWAS cohorts and the Nalls 2019 meta-analysis summary statistics.
- Variants: only two rare damaging variants were found, p.P169R (rs150646335) and p.K214E (rs146171115). None of the 18 originally reported variants was observed.
- P.P169R combined: 6 cases vs 5 controls, p = 0.58. The K214E p-values are blank in Table 1.
- Other: two rare intronic IPDGC-GWAS variants (rs144827068, p = 1.6×10^-3; rs187218668, p = 1.7×10^-3) are described as surviving multiple-testing correction. Common-variant hits in AMP-PD (rs74498762, p = 1.07×10^-3; rs143797072, p = 1.51×10^-3) were not replicated. The authors still conclude there is no association.
- Replication: negative in European-ancestry cohorts. The authors note limited power.

### PMID 33193043
Yuan L, Chen X, Song Z, et al. Extended Study of NUS1 Gene Variants in Parkinson's Disease. Front Neurol. 2020;11:583182. doi:10.3389/fneur.2020.583182. PMCID PMC7653662.
- Access: full text (open access, CC BY).
- Cohort: WES of 308 Han Chinese PD patients (33 early-onset) and 308 matched controls.
- Variant: c.537T>A, p.Asp179Glu, rs28362519. Detected in 5 PD patients and 6 controls. Genotype χ² = 0.093, P = 0.761. Allele χ² = 0.092, P = 0.762.
- Literature review: no pathogenic NUS1 variant in the reviewed PD cases. The abstract says 5,636 PD cases from 60 articles, but the body says 5,142 cases from 59 articles. This is an internal inconsistency.
- Replication: negative.

### PMID 31582230
Chen X, Xiao Y, Zhou M, et al. Genetic analysis of NUS1 in Chinese patients with Parkinson's disease. Neurobiol Aging. 2020;86:202.e5-202.e6. doi:10.1016/j.neurobiolaging.2019.09.002.
- Access: abstract only (no PMCID in the record).
- Cohort: 494 PD patients and 478 controls. Full coding region and exon-intron boundaries sequenced.
- Findings: nine exonic variants (4 synonymous, 5 nonsynonymous). Two novel nonsynonymous variants, c.432T>G and c.86G>C, were predicted deleterious. No variant was significantly associated with sporadic PD.
- rsIDs and p-values: not in the abstract.
- Replication: negative. The pathogenic variant from the Guo study was not found.

### PMID 33184037
Yang HL, Jiang L, Pan HX, et al. Assessment of the association between NUS1 variants and essential tremor. Neurosci Lett. 2021;740:135441. doi:10.1016/j.neulet.2020.135441.
- Access: abstract only (no PMCID in the record).
- Cohort: 395 essential tremor patients and 395 age- and sex-matched controls. Five coding regions and exon-intron boundaries sequenced.
- Findings: six exonic variants (3 synonymous, 3 missense). None was associated with ET (Fisher's exact test; no p-value below 0.05).
- Conclusion: NUS1 variants may not contribute to ET risk. The abstract gives no rsIDs or per-variant statistics.

### PMID 40726114
Li L, Huang J, Xiang Y, et al. The Progression of NUS1-Associated Parkinson's Disease and the Diagnostic Potential of Plasma NgBR. CNS Neurosci Ther. 2025;31(7):e70549. doi:10.1111/cns.70549. PMCID PMC12304428.
- Access: full text, but the part after the first ~40k characters came from a model summary. Treat the figures marked below as less certain.
- Cohort (abstract): 228 PD patients, 38 with NUS1 variants (NUS1-PD) and 190 without (GU-PD). All had at least two follow-up visits.
- Baseline (verbatim table): 112 NUS1-PD vs 768 GU-PD. Age at onset median 48 vs 54, p < 0.001. Off-medication UPDRS III median 26 vs 20, p < 0.001.
- Progression (abstract): "NUS1 variants show no impact on PD progression." Urinary progression was slower in NUS1-PD, p = 0.024.
- Progression (model summary, not verified): UPDRS III 1.54 vs 1.27 points/year, p = 0.461. H&Y p = 0.814.
- Plasma NgBR (abstract): AUCs of 0.6832 (vs HC), 0.6716 (vs MSA), and 0.6628 (vs PSP). NgBR associated with UPDRS III (p = 0.006) and cognitive impairment (p = 0.010).
- Discrepancy: the model summary gives ROC group sizes of 147 HC, 51 GU-PD, 55 NUS1-PD, 43 MSA, and 41 PSP. These do not match the 228/38/190 figures in the abstract. Check against the full text.
- rsIDs: not present. Variants come from the group's three earlier studies.

### PMID 42934350
Liu L, Hong Y, Wang X, et al.; Ren H, Wang G (senior). Microglial NUS1 deficiency drives dopaminergic neurodegeneration through intercellular iron dysregulation in Parkinson's disease models. Nat Neurosci. 2026. Online ahead of print, doi:10.1038/s41593-026-02499-3.
- Access: abstract only (no PMCID in the record).
- Not a human genetic association study. No ORs, cohort sizes, or p-values.
- Findings: NgBR is highly expressed in microglia. Microglial NgBR deficiency drove PD-like motor deficits and dopaminergic neurodegeneration in mice through an LCN2-SLC22A17 iron axis and ferroptosis. Inhibiting that axis or ferroptosis reduced neuron loss and symptoms in vitro and in vivo.

---

## Group 2: Clinical reports and deletion cases

### PMID 31656175
Den K, Kudo Y, Kato M, et al. Recurrent NUS1 canonical splice donor site mutation in two unrelated individuals with epilepsy, myoclonus, ataxia and scoliosis - a case report. BMC Neurol. 2019;19(1):253. doi:10.1186/s12883-019-1489-x. PMCID PMC6815447.
- Full text read.
- Variant: NM_138459.4:c.691+1C>A, recurrent and de novo in both patients. It creates a new splice donor and a 91-bp deletion in exon 3. The mRNA is partly degraded by NMD. The table writes this as c.691+1G>A.
- Patient 1 (female, examined at 17): febrile seizures at 9 months and generalized tonic-clonic seizures without fever at 14 months, when valproate was started. Tremulous myoclonus. Scoliosis corrected surgically at 15. Seizures recurred about yearly until 6 years 5 months. Increasing valproate stopped them. Later EEG showed reduced 3-Hz discharges on valproate plus levetiracetam.
- Patient 2 (male, examined at 59): seizures from about age 8, ataxia, myoclonus from age 40, scoliosis at 42. Clonazepam up to 12 mg/day did not relieve myoclonus. Baclofen 50 mg markedly reduced myoclonus and slightly improved gait. The text also says clonazepam was "remarkably effective" for gait, which conflicts with the later statement.
- Discrepancy: the patient 1 MRI is normal at 6 and 15 years in the text, but the table lists "slight cerebellar atrophy at 14 years."

### PMID 32485575
Araki K, Nakamura R, Ito D, et al. NUS1 mutation in a family with epilepsy, cerebellar ataxia, and tremor. Epilepsy Res. 2020;164:106371. doi:10.1016/j.eplepsyres.2020.106371.
- Access: abstract only (no PMCID in the record).
- Family: a novel heterozygous NUS1 frameshift in an autosomal dominant family. The abstract says "familial 5 epilepsy patients," which is likely a typo for five.
- Phenotype: all had cerebellar ataxia and tremor. Three had childhood absence epilepsy, one had generalized epilepsy, and one had parkinsonism without epilepsy.
- Cell work: the mutation reduced NUS1 protein levels.
- Exact variant, age of onset, and treatment response: not in the abstract.

### PMID 24824130
Szafranski P, Von Allmen GK, Graham BH, et al. 6q22.1 microdeletion and susceptibility to pediatric epilepsy. Eur J Hum Genet. 2015;23(2):173-179. doi:10.1038/ejhg.2014.75. PMCID PMC4297903.
- Access: abstract only (publisher does not allow XML full text).
- Cohort: six unrelated patients with overlapping 6q22.1q22.31 microdeletions. Three had seizures. Deletions were de novo in 5 of 6, including all patients with seizures.
- Critical region: about 250 kb at 6q22.1, containing NUS1, an EST (AI858607), and regulatory sequence of SLC35F1.
- Phenotype: epilepsy and tremor. Ages and treatment response: not retrieved.

### PMID 36990055
Canafoglia L, Zibordi F, Deleo F, et al. Rhythmic cortical myoclonus in patients with 6Q22.1 deletion. Eur J Paediatr Neurol. 2023;44:25-27. doi:10.1016/j.ejpn.2023.03.001.
- Access: abstract only (no PMCID in the record).
- Cohort: three patients with 6q22.1 deletions of variable length. All had developmental delay and rhythmic cortical myoclonus. Two had generalized seizures starting in infancy.
- Neurophysiology: cortico-muscular coherence peaked near 20 Hz, consistent with cortical origin. The authors propose haploinsufficiency. A progressive myoclonic epilepsy phenotype may also occur.
- Ages and treatment response: not in the abstract.

### PMID 39603047
Landais R, Strong J, Thomas RH. Case series; NUS1 deletions cause a progressive myoclonic epilepsy with ataxia. Seizure. 2025;124:1-8. doi:10.1016/j.seizure.2024.11.012.
- Access: abstract only (no PMCID in the record).
- Patient: a 30-year-old man with a heterozygous 5.0 Mb 6q22.1q22.31 deletion including NUS1, diagnosed at age 28. De novo status is unknown: the mother tested negative and the father could not be tested.
- Phenotype: intellectual disability, progressive ataxia with myoclonic tremor, generalized absence and tonic-clonic seizures. Psychosis and spasticity are suggested to be deletion-related.
- Review: 22 published patients plus 21 ClinVar deletions with enough data. The authors say the diagnosis "does not lead to a change in treatment but predicts a progressive clinical trajectory."

### PMID 41716732
Ahmadi S, Fulton N, Morrissey M, et al. Epilepsy Phenotypic Spectrum of NUS1-Related Disorder: A Case Series. Ann Child Neurol Soc. 2026;4(1):95-100. doi:10.1002/cns3.70056. PMCID PMC12914875.
- Access: full text. The patient table is verbatim. The discussion remainder came from a summary.
- Cohort: five patients. Three met ILAE criteria for EMAtS (Doose syndrome). The other two had milder generalized epilepsy.
- Variants (Table 1): #1 c.335C>G p.(Pro112Arg), a VUS, reported in ClinVar as autosomal recessive CDG; #2 c.695C>G p.(S232*); #3 c.792-2A>G splice, the same variant as Shen 2024; #4 c.378del p.(Val127Trfs*22); #5 c.719T>G p.(Leu240*). Four were de novo. Patient 5 may be germline mosaic.
- Onset: 15 months (#1), 7 years (#2), 2.5 years (#3), 14 months (#4), 2.5 years (#5).
- Development: speech delay in most. Patient 3 had moderate intellectual disability (IQ 35). Tremor in three, ataxia in one.
- Treatment: "patients responded to levetiracetam and/or valproic acid." Levetiracetam was effective in four of five. One stopped it because of side effects. Levetiracetam monotherapy controlled seizures in two patients.
- EEG: normal posterior dominant rhythm. Excessive monomorphic theta in four of five. MRI normal in all.

### PMID 41480149
Sau C, López-Rodríguez S, Falip M, et al. Expanding the spectrum of NUS1-related progressive myoclonic epilepsy: a novel variant and exploratory use of metformin. Front Genet. 2025;16:1665623. doi:10.3389/fgene.2025.1665623. PMCID PMC12755855.
- Access: full text. Part of the metformin rationale and outcome details came from a model summary.
- Patient: a 41-year-old woman with a novel heterozygous frameshift, c.248del p.(His83Profs*22), classed as likely pathogenic. Father could not be tested.
- Presentation: tics, myoclonus, language difficulties, then gait instability, tremor, absence seizures, and psychosis.
- Metformin: started after the genetic diagnosis as part of a targeted plan. Dose per Table 1: 850 mg/day at 6 and 12 months. The starting dose and titration are not stated in the text I read.
- Rationale (model summary): the authors cite lysosomal and autophagy effects and call the mechanism speculative.
- Outcome: psychiatric symptoms improved. Hallucinations were present before treatment and absent at 6 and 12 months (Table 1). Neurological signs were stable or slightly worse, and seizure freedom was not achieved (abstract). Per the summary, there were no significant changes in myoclonus or tremor and no adverse events.
- Confounders: metformin started alongside a switch from quetiapine to lurasidone. Valproate rose from 600 to 900 mg/day by 12 months (Table 1). The authors say the metformin effect cannot be determined.
- Review: 16 articles and 49 patients with NUS1 variants and epilepsy (verbatim).

### PMID 38520610
Shen NX, Qu XC, Yu J, et al. NUS1 Variants Cause Lennox-Gastaut Syndrome Related to Unfolded Protein Reaction Activation. Mol Neurobiol. 2024;61(11):8518-8530. doi:10.1007/s12035-024-04123-6.
- Access: abstract only (no PMCID in the record).
- Cohort: trio WES in 165 LGS patients. Two unrelated de novo NUS1 variants: c.868C>T p.R290C (missense) and c.792-2A>G (splice). Both absent from gnomAD.
- Statistics: the abstract gives no p-value. It says the variant count was "significantly higher" than expected.
- Function: NUS1 knockdown activated the unfolded protein response and apoptosis in HEK293T cells. Wild-type NUS1 rescued this, but R290C did not. Drosophila knockdown and knock-in models showed increased seizure-like behaviour.
- Patient ages and treatment response: not in the abstract.

### PMID 33798445
Courage C, Oliver KL, Park EJ, et al. Progressive myoclonus epilepsies - Residual unsolved cases have marked genetic heterogeneity including dolichol-dependent protein glycosylation pathway genes. Am J Hum Genet. 2021;108(4):722-738. doi:10.1016/j.ajhg.2021.03.013. PMCID PMC8059372.
- Access: abstract only (publisher does not allow XML full text).
- Cohort: 84 individuals (78 unrelated) with unsolved PME. Likely causal variants were found in 24 of 78 (31%).
- NUS1 count: not stated. The abstract says "five heterozygous variants in NUS1 and DHDDS and a homozygous variant in ALG10." It does not split the five between NUS1 and DHDDS, so the NUS1-only count cannot be determined from what I retrieved.
- Yield: trios or families 14/28 vs singletons 10/50, OR = 3.9, p = 0.01.
- Phenotypes and ages for the NUS1 cases: not retrieved.

### PMID 38712318
Järvelä I, Paetau R, Rajendran Y, et al. Heterogeneous genetic patterns in bilateral perisylvian polymicrogyria: insights from a Finnish family cohort. Brain Commun. 2024;6(3):fcae142. doi:10.1093/braincomms/fcae142. PMCID PMC11073749.
- Access: full text. The NUS1 family details are verbatim.
- Cohort: 21 Finnish families with bilateral perisylvian polymicrogyria. Pathogenic or likely pathogenic de novo variants in 5 of 21 (24%), in DDX23, NUS1, SCN3A, TUBA1A, and TUBB2B.
- NUS1 family (FINLIS14-3, female, age 14): de novo NM_138459.5:c.616G>T, p.(Asp206Tyr), classed as likely pathogenic (ACMG PS2, PM2). No rsID.
- Phenotype: mild right-hand paresis, severe oral-motor and oral sensory problems, severe congenital sensorineural deafness (diagnosed at 2 years), and mild intellectual disability. No epilepsy or dysmorphism.
- MRI: perisylvian polymicrogyria plus bilateral white-matter changes around the posterior horns of the lateral ventricles.
- The authors call NUS1 a novel BPP gene.

---

## Could not retrieve, or limits

- **Full text unavailable (publisher XML restriction, abstract only):** Guo 2018 (PMC6233099), Szafranski 2015 (PMC4297903), Courage 2021 (PMC8059372).
- **No PMCID in the PubMed record, so no full-text step and no open-access check (abstract only):** Jiang 2022, Chen 2020, Yang 2021, Liu 2026, Araki 2020, Canafoglia 2023, Landais 2025, Shen 2024.
- **Unresolved items:** the NUS1-only case count in Courage 2021, and the ages and treatment response for Szafranski, Canafoglia, Araki, Shen, and Courage NUS1 cases.
- **Source inconsistencies to check against the full texts:** Li 2025 cohort sizes; Yuan 2020 (5,636 vs 5,142 PD cases); Den 2019 patient 1 MRI (text vs table) and clonazepam response.
- **rsIDs found:** rs150646335 (p.P169R), rs146171115 (p.K214E), rs28362519 (p.Asp179Glu). None in the Guo 2018 abstract.

## URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30348779,34635350,33309333,33193043,31582230,33184037,40726114,42934350&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31656175,32485575,24824130,36990055,39603047,41716732,41480149,38520610,33798445,38712318&rettype=abstract&retmode=text
- PMC XML (db=pmc, retmode=xml) for IDs 6233099, 8958942, 7653662, 12304428, 6815447, 12755855, 8059372, 11073749, 4297903, 12914875, under https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi

**Interpretation note:** This report covers the disease identified by **MONDO:0014904 / OMIM:617082 — congenital disorder of glycosylation, type IAA (CDG1AA)**, whose causal gene is **NUS1** (HGNC:21042, "NUS1 dehydrodolichyl diphosphate synthase subunit", encoding the Nogo‑B receptor / NgBR subunit of cis‑prenyltransferase). Because the *same gene* also causes a numerically distinct, far more commonly reported **autosomal dominant** disorder (MONDO:0030921 / OMIM:617831, intellectual developmental disorder, autosomal dominant 55, with seizures; "MRD55"), and because the field and patient-facing resources increasingly use "NUS1‑CDG" as an umbrella for both, I report the biallelic CDG1AA entity as the primary subject and clearly label all dominant-form data as such. Where a statement applies only to one allelic form, I say so.

---

# NUS1‑Congenital Disorder of Glycosylation (CDG1AA) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

CDG1AA is an ultra-rare autosomal recessive congenital disorder of glycosylation caused by biallelic pathogenic variants in **NUS1** (HGNC:21042), which encodes NgBR, the non-catalytic but obligatory subunit of the heteromeric **cis‑prenyltransferase (cis‑PT)** complex (EC 2.5.1.87). cis‑PT, a heterodimer of NgBR (NUS1) and hCIT/DHDDS, elongates farnesyl diphosphate with isopentenyl diphosphate to produce dehydrodolichyl (polyprenyl) diphosphate — the committed first step of **dolichol** synthesis. Dolichyl phosphate is the obligatory lipid carrier for assembly and transfer of the N‑glycan precursor in the ER, so NUS1 loss produces a **type I (assembly) CDG** biochemistry alongside a secondary lysosomal cholesterol-trafficking defect.

The recessive entity was defined in a single family: Park EJ et al., *Cell Metab* 2014;20(3):448–457 (PMID 25066056; PMCID PMC4161961; doi 10.1016/j.cmet.2014.06.016). The authors describe it as "a new congenital disorder of glycosylation" and summarise the phenotype as: *"Patients harboring a R290H mutation of NgBR have congenital scoliosis, profound psychomotor retardation, refractory epilepsy and macular lesions showing retinitis pigmentosa"* (PMID 25066056). The Frontiers in CDG Consortium (FCDGC) states that the recessive form, *"reported in only one family to date, is associated with a severe multisystem phenotype and high early mortality"* ([fcdgc.rarediseasesnetwork.org](https://fcdgc.rarediseasesnetwork.org/diseases-studied/nus1-congenital-disorder-glycosylation-nus1-cdg)).

### Key identifiers (all retrieved this session)

| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0014904** (congenital disorder of glycosylation, type IAA) |
| OMIM (phenotype) | **617082** (CONGENITAL DISORDER OF GLYCOSYLATION, TYPE Iaa) |
| OMIM (gene) | **610463** (NUS1) |
| DOID | DOID:0080553 (congenital disorder of glycosylation Iaa) |
| MedGen | UID 934694; Concept ID **C4310727** |
| UMLS | C4310727 |
| GARD | GARD:0025031 |
| Causal gene | **HGNC:21042** (NUS1); NCBI Gene **116150**; Ensembl **ENSG00000153989**; UniProt **Q96E22** (NGBR_HUMAN) |
| Allied dominant disorder | **MONDO:0030921** / OMIM **617831** (MRD55); DOID:0080227; MedGen 1635938; UMLS C4693371; GARD:0016260 |
| Umbrella MONDO term | **MONDO:1060287** (NUS1-related disorder) |
| Orphanet | **No NUS1-specific clinical entity retrieved.** ORPHA:500484 is a *gene* entry ("NUS1 dehydrodolichyl diphosphate synthase subunit"). ORPHA:442835 "Non-specific early-onset epileptic encephalopathy" (MONDO:0018614; ICD‑10 **G40.4**) lists OMIM:617831 among 60 constituent OMIM entries |
| CDG group terms | **MONDO:0015286** (congenital disorder of glycosylation); Orphanet:137; MeSH **D018981**; NCIT:**C84615**; SNOMED CT 238049009; DOID:5212; ICD‑9 271.8 (listed as "relatedTo") |
| MeSH | Descriptor **Congenital Disorders of Glycosylation**, D018981; tree numbers C16.320.565.202.125 and C18.452.648.202.125; scope note: *"A genetically heterogeneous group of heritable disorders resulting from defects in protein N-glycosylation."* |
| KEGG disease | H00118 (Congenital disorders of glycosylation type I); H00773 (autosomal dominant intellectual developmental disorder) |

**ICD‑10/ICD‑11:** No disease-specific ICD‑10 or ICD‑11 code could be retrieved. MONDO:0015286 carries no ICD‑10 or ICD‑11 xref (only ICD‑9 271.8). The only ICD‑10 code retrieved in the NUS1 orbit is **G40.4** via ORPHA:442835, which applies to the dominant epileptic-encephalopathy presentation, not to CDG1AA. (CDG are conventionally coded under E77.8 in clinical practice, but I could not retrieve that mapping and therefore do not assert it.)

### Synonyms and alternative names

- CDG1AA; CDG‑1aa; **congenital disorder of glycosylation, type 1aa / type Iaa / type IAA** (MONDO, MedGen, DOID exact synonym "congenital disorder of glycosylation 1aa")
- NUS1‑CDG (FCDGC usage; covers both allelic forms)
- NgBR deficiency / Nogo‑B receptor deficiency (literature usage, PMID 25066056)
- Gene-level aliases (NCBI Gene 116150; Alliance): **NgBR, NUS1, C6orf68, TANGO14, MGC:7199, CDG1AA, MRD55**
- For the dominant allelic disorder: MRD55; "NUS1‑related epilepsy‑myoclonus‑ataxia syndrome"; **MEAID** (myoclonus, epilepsy, ataxia, intellectual disability) — the acronym proposed by Riboldi GM et al., *Tremor Other Hyperkinet Mov* 2022;12:21 (PMID 35949226); "dyssynergia cerebellaris myoclonica" revisited (Monfrini E et al., PMID 35472621)

### Data provenance

All disease-level content here derives from **aggregated disease-level resources** (OMIM/MedGen/MONDO/HPO/ClinVar/gnomAD/Reactome/KEGG/UniProt/MGI) and from **published individual-patient case reports and case series**. There is **no EHR-derived or registry-derived cohort data for CDG1AA specifically**. For the dominant form, the largest systematically phenotyped human cohort is a 41-patient multi-centre case series (PMID 40590478). An active natural-history study exists at the CDG-group level: **NCT04199000**, "Clinical and Basic Investigations Into Congenital Disorders of Glycosylation" (Icahn School of Medicine at Mount Sinai; PI Eva Morava‑Kozicz; RECRUITING; observational; estimated enrollment 500; start 2019‑10‑08, est. completion 2030‑07‑31; links to FCDGC, NIH grant U54NS115198‑01).

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: genetic, monogenic, mechanistic (enzyme-complex subunit deficiency).** CDG1AA is caused by biallelic loss-of-function variants in NUS1 that reduce cis‑prenyltransferase activity and hence dolichol availability. There is no infectious, environmental, or acquired etiology.

In the index family, both affected siblings were **homozygous for NM_138459:c.869G>A, p.Arg290His** (PMID 25066056). Functional consequence, per UniProt annotation of natural variant **VAR_071210** (Q96E22, position 290 R→H): *"in CDG1AA; loss of function in protein glycosylation; 5-fold reduction in catalytic activity and reduced affinity for FPP and IPP"* (dbSNP rs886037858). In patient fibroblasts, *"less than 20% of activity was detected in the patient cells"* for cis‑PTase (PMID 25066056).

The residue is mechanistically critical rather than incidental: Arg290 is the arginine of the **C‑terminal RXG motif (residues 290–292, R290‑L291‑G292)**, annotated in UniProt as *"crucial for prenyltransferase activity"*, with isopentenyl-diphosphate binding sites at residues 291 and 292. Grabińska KA et al., *J Biol Chem* 2017;292(42):17351–17361 (PMID 28842490) established that this conserved C‑terminal RXG motif in NgBR is essential for cis‑PT catalysis and substrate binding, and that both subunits contribute to the active site.

**Note on the dominant allelic disorder (different mechanism class):** heterozygous NUS1 loss-of-function (nonsense, frameshift, canonical splice, whole-gene deletion, 6q22.1 microdeletion) causes MRD55/NUS1‑related neurological disorder through **haploinsufficiency** — explicitly concluded by Yu SH et al., *Genet Med* 2021;23(7):1305–1314 (PMID 33731878): *"these findings reinforce the idea that cellular phenotypes occur in NUS1 heterozygotes due to haploinsufficiency."* Overexpression of wild-type or p.Gly245Val NgBR in HeLa cells produced no lysosomal cholesterol storage, arguing against a dominant-negative effect (PMID 33731878).

### 2.2 Risk factors

**Genetic risk factors**

- **Causal variants.** For CDG1AA, biallelic NUS1 variants. ClinVar contains **574 records for NUS1[gene]** (NCBI E-utilities, retrieved 2026‑12‑08). A text-match query returned **48** records matching "likely pathogenic" and **338** matching "uncertain significance" (caveat: NCBI's query translation used `[All Fields]`, so these are text matches, not strict classification counts; the strict pathogenic-only query failed with HTTP 429). Variants explicitly carrying the condition label "Congenital disorder of glycosylation, type Iaa" in ClinVar include: c.692‑2A>G (splice acceptor), c.542‑1G>T (splice acceptor), c.415+1G>A (splice donor, Pathogenic/LP, multiple submitters), c.225del p.Cys/Ser76fs (Pathogenic/LP, multiple submitters), c.‑118_159del p.Met1fs, c.308T>G p.Leu103Arg, c.691+2T>C, c.719T>G p.Leu240Ter, and c.868C>T p.Arg290Cys. **Caution for curation:** ClinVar condition labelling conflates CDG1AA with MRD55 — several of these variants are heterozygous findings in dominant-form patients mis-labelled to the recessive OMIM number. The single ClinVar record for the authentic recessive variant, **VCV000253197 (NM_138459.5:c.869G>A, p.Arg290His)**, currently carries *"Conflicting classifications of pathogenicity"* (review status "criteria provided, conflicting classifications"; last evaluated 2025‑08‑31; 6 SCVs, 4 RCVs; GRCh38 chr6:117707002; rs886037858; ClinGen CA10586234), listed against four condition labels (NUS1-related disorder; MRD55; CDG type Iaa; congenital disorder of glycosylation).
- **Founder effect / population-specific allele.** The index family was **Roma (Romani) from the Czech Republic**. Targeted genotyping of **255 Roma individuals identified 2 additional heterozygous carriers**, leading the authors to state the disorder *"may be relatively frequent among the European Roma population"* (PMID 25066056). This is the single most actionable population risk factor for CDG1AA.
- **Consanguinity / autozygosity.** The parents were described as "unrelated," but exome analysis identified an **autozygous region on chromosome 6** containing the variant, consistent with distant relatedness within an endogamous population. Formal consanguinity was not reported.
- **Carrier status in parents.** Both parents and the two unaffected siblings were heterozygous (Sanger-confirmed); heterozygotes were clinically unaffected in this family for the recessive phenotype.
- **Gene-level constraint (a risk-architecture determinant, not a per-person risk factor).** gnomAD (GRCh37 query, symbol NUS1): **pLI = 0.981**, **o/e LoF = 0**, **LOEUF (o/e LoF upper bound) = 0.247**, **observed LoF = 0**, **expected LoF = 12.12**. Missense: **o/e = 0.763, missense Z = 1.98**. (The GRCh38 query returned null LoF fields.) NUS1 is therefore strongly depleted of loss-of-function variation in the general population — consistent with the dominant disorder being caused by haploinsufficiency and with LoF alleles being essentially absent as common variants. PMID 33731878 independently cites gnomAD o/e for NUS1 as 0 (CI 0–0.25).
- **Susceptibility loci (dominant/complex traits, not CDG1AA).** Rare coding NUS1 variants have been proposed as **Parkinson disease** susceptibility alleles. Guo JF et al., *PNAS* 2018;115(45):11567–11572 (PMID 30348779) reported that *"NUS1 harbors significantly more rare nonsynonymous variants (P = 1.01E‑5, odds ratio = 11.3)"* across cohorts of 1,852 PD/1,565 controls and 3,237 PD/2,858 controls. Jiang L et al., *Neurobiol Aging* 2022;110:106–112 (PMID 34635350) found a rare-variant burden p = 0.016 in 1,542 cases/1,625 controls and, on meta-analysis, **rs539668656 OR = 2.82, p = 0.016**, with carriers showing earlier onset and more severe disease. **However, this association has repeatedly failed replication outside the originating group:** Bustos BI et al. (IPDGC), *Neurobiol Aging* 2021;101:300.e1–e3 (PMID 33309333) found **none of the 18 originally reported variants** in IPDGC‑WES (1,040 cases/452 controls) or AMP‑PD WGS (1,647 cases/1,050 controls); the only two rare damaging variants (p.P169R/rs150646335, p.K214E/rs146171115) were not associated (P169R: 6 cases vs 5 controls, p = 0.58). Negative studies also include Chen X et al. 2020 (494 PD/478 controls, PMID 31582230), Yuan L et al. 2020 (308 PD/308 controls; c.537T>A p.Asp179Glu rs28362519, allele χ² = 0.092, P = 0.762; PMID 33193043), and for **essential tremor** Yang HL et al. 2021 (395 ET/395 controls, no association; PMID 33184037). **Assessment: the NUS1–PD susceptibility claim is not replicated and should be treated as unresolved.**

**Environmental risk factors**

**None identified.** No toxin, lifestyle, occupational, dietary, infectious, or radiation exposure has been reported to cause, trigger, or modify CDG1AA. Parental age, sex, and ethnicity effects for the recessive disease reduce to the founder/endogamy effect described above. For the **dominant** form, *de novo* occurrence is the rule (28/41 confirmed *de novo* in PMID 40590478), which implies the usual weak dependence of *de novo* mutation rate on parental age, but no NUS1-specific parental-age analysis exists.

### 2.3 Protective factors

- **Genetic protective factors:** none identified. No protective allele, modifier allele, or compensatory variant has been reported in NUS1 or its pathway.
- **Environmental protective factors:** none established. No diet, supplement, or exposure has been shown to reduce risk or severity in CDG1AA. The FCDGC states explicitly that experimental approaches such as dietary modification or substrate supplementation targeting the dolichol pathway *"remain theoretical and have not yet been validated in clinical studies."*
- One **symptom-level** (not risk-level) observation of interest: in the dominant form, *"In 4 cases, myoclonus was noted to be alcohol responsive"* (PMID 40590478) — a symptomatic modifier, not a protective factor.

### 2.4 Gene–environment interactions

**No gene–environment interaction has been demonstrated for CDG1AA.** Two laboratory observations are mechanistically adjacent and may be curation-relevant:

- **Statin sensitivity (in vitro, mouse cells).** NgBR-inducible-knockout MEFs showed **lovastatin hypersensitivity** (PMID 25066056) — mevalonate-pathway inhibition compounds the downstream isoprenoid deficit. This predicts (untested in humans) that HMG‑CoA reductase inhibitors could be deleterious in NUS1 deficiency.
- **Gene–gene (epistatic) interaction, demonstrated.** In yeast, combining NgBR‑R290H with the retinitis-pigmentosa‑associated hCIT/DHDDS K42E allele reduced cis‑PT activity further than either alone; the authors term this *"epistasis of the gene products"* (PMID 25066056). This is a true pathway-level interaction between the two cis‑PT subunits.
- A pro-convulsant pharmacologic interaction is demonstrated in the paralogous disorder: in DhddsR37H+/− mice, **acetazolamide reduced seizure susceptibility to pentylenetetrazol** (Da Silva A et al., *Brain* 2026, PMID 42725623) — i.e., drug × genotype interaction on seizure threshold.

---

## 3. Phenotypes

### 3.1 CDG1AA (biallelic) — HPO annotations with frequencies

The complete HPO annotation set for **OMIM:617082** (retrieved from the JAX HPO annotation API; all annotations sourced to PMID:25066056; n = 2 siblings, so frequencies are n/N over the single reported family and should be read as "reported in" rather than true population frequencies):

| HPO term | Label | Type | Frequency (n/N) |
|---|---|---|---|
| **HP:0003577** | Congenital onset | onset modifier | 2/2 |
| **HP:0001263** | Global developmental delay | neurodevelopmental sign | 2/2 |
| **HP:0000252** | Microcephaly | physical manifestation | 2/2 |
| **HP:0001290** | Generalized hypotonia | clinical sign | 2/2 (onset HP:0003577) |
| **HP:0008936** | Axial hypotonia | clinical sign | 2/2 |
| **HP:0034353** | Appendicular spasticity | clinical sign | 2/2 |
| **HP:0002650** | Scoliosis | physical manifestation | 2/2 (onset HP:0003577) |
| **HP:0002069** | Bilateral tonic-clonic seizure | clinical sign | 2/2 |
| **HP:0002133** | Status epilepticus | clinical sign | 2/2 |
| **HP:0001508** | Failure to thrive | growth abnormality | 1/2 |
| **HP:0001511** | Intrauterine growth retardation | growth abnormality | 1/2 |
| **HP:0000998** | Hypertrichosis | physical manifestation | 1/2 |
| **HP:0100704** | Cerebral visual impairment | clinical sign | 1/1 |
| **HP:0000543** | Optic disc pallor | clinical sign | 1/1 |
| **HP:0007843** | Attenuation of retinal blood vessels | clinical sign | 1/1 |
| **HP:0000365** | Hearing impairment | clinical sign | 1/1 |
| **HP:0002120** | Cerebral cortical atrophy | imaging/neuropathology | 1/1 |
| **HP:0007024** | Pseudobulbar paralysis | clinical sign | 1/1 |
| **HP:0000007** | Autosomal recessive inheritance | inheritance | — |

Additional phenotypes in the primary report not captured as HPO annotations for this OMIM entry: **psychomotor regression**, **loss of social interaction**, **absence of spontaneous movements**, **macular lesion** (described as a *"granular yellow-white lesion in the fovea"* with foveal hyperautofluorescence; plus diffuse RPE mottling and a unilateral corneal opacity), and **non-specific neuronal loss in cerebral cortex and cerebellum** at autopsy (PMID 25066056). Relevant additional HP terms for curation: **HP:0000510** (Rod-cone dystrophy; exact synonym "Retinitis pigmentosa") — the paper's introduction states the siblings had *"macular lesions showing retinitis pigmentosa"*, though the Results do not record a formal RP diagnosis or ERG; **HP:0002376** (Developmental regression); **HP:0012345** (Abnormal glycosylation).

**Per-patient clinical detail (PMID 25066056):**

*Proband II.3 (died at 29 months):* born at term with intrauterine growth retardation; hypotonia from birth; congenital scoliosis and developmental delay from early infancy; tonic-clonic seizures with refractory epilepsy and *"recurrent attacks of 'status epilepticus'"* from 11 months; microcephaly (3rd centile); failure to thrive (<3rd centile); psychomotor regression; severe axial hypotonia with acral spasticity. Routine labs unremarkable and *"cholesterol level was within reference range."* Autopsy: *"non-specific neuronal loss in brain cortex and cerebellum."*

*Proband II.4 (alive at 4 years at report):* generalized hypotonia, congenital scoliosis, marked motor delay; refractory epilepsy from 7 months with repeated hospitalisations; loss of social interaction, no spontaneous movements; at 4 years microcephaly (0.6th centile), failure to thrive (<5th centile), marked hypertrichosis; severe axial hypotonia, acral spasticity with preserved deep tendon reflexes, pseudobulbar palsy, central visual and hearing impairment; brain MRI showed *"severe cortical atrophy"*; ophthalmology at 31 months — *"Optic nerves appeared paler and retinal vessels narrower"*, diffuse RPE mottling, no bone-spicule pigmentation; at 4 years bilateral macular lesion with foveal hyperautofluorescence.

**Not reported for CDG1AA:** hepatic involvement, coagulopathy, immunodeficiency, cardiac disease, endocrine abnormality, or protein-losing enteropathy — i.e., several hallmarks of PMM2‑CDG are *absent from the record*, which is notable for differential diagnosis but reflects a sample of two.

### 3.2 NUS1‑related disorder, heterozygous/dominant form — phenotype frequencies

These are the best-powered human phenotype data for any NUS1 disease. Brooker SM et al., *Ann Neurol* 2025;98(3):561–572 (PMID 40590478; PMCID PMC12221205, open access): *"We identified 41 subjects carrying 38 different pathogenic or likely pathogenic heterozygous NUS1 variants."* 26 female, 15 male; age at last assessment 4–64 years.

| Feature | n (%) of 41 | Suggested HPO |
|---|---|---|
| Intellectual disability | 36 (87.8%) | HP:0001249 |
| Any movement disorder | 36 (87.8%) | — |
| Developmental delay | 34 (82.9%) | HP:0001263 |
| Epilepsy | 28 (68.3%) | HP:0001250 |
| Myoclonus | 28 (68.3%) | HP:0001336; cortical: HP:0040148 |
| Ataxia | 26 (63.4%) | HP:0001251 |
| Tremor | 26 (63.4%) | HP:0001337 |
| Tonic-clonic seizures | 18 (43.9%) | HP:0002069 |
| Dystonia | 13 (31.7%) | HP:0001332 |
| Dysarthria | 13 (31.7%) | HP:0001260 |
| Anxiety | 12 (29.3%) | — |
| Febrile seizures | 9 (22.0%) | — |
| Myoclonic seizures | 8 (19.5%) | HP:0032794 / HP:0002123 |
| Absence or myoclonic absence | 8 (19.5%) | HP:0002121 |
| Parkinsonism | 6 (14.6%) | HP:0001300 |
| Eyelid myoclonia | 6 (14.6%) | — |
| Pyramidal tract signs | 6 (14.6%) | — |
| Paroxysmal movement disorder | 4 (9.8%) | — |
| Focal seizures | 4 (9.8%) | HP:0002384 |
| Attention deficits | 4 (9.8%) | HP:0007018 |
| Myoclonic astatic seizures | 3 (7.3%) | — |
| Sensorineural hearing loss | 3 (7.3%) | HP:0000365 |
| Non-convulsive status epilepticus | 2 (4.9%) | HP:0002133 |
| Tics | 2 (4.9%) | — |
| Chorea | 1 (2.4%) | — |

Combination patterns (PMID 40590478): epilepsy **plus** movement disorder in 56.1%; movement disorder alone in 31.7%; epilepsy alone in 12.2%. A complex multi-movement phenotype was present in 27/41. Myoclonus was *"typically generalized affecting the limbs, face, and trunk"*; ataxia was *"often mild in severity."* Brain MRI *"did not consistently demonstrate significant abnormalities"*, with cerebellar atrophy in 4 of 41 cases.

The HPO annotation set for **OMIM:617831** (JAX API; sources PMID:29100083, PMID:33731878) is: HP:0011463 Childhood onset (3/3); HP:0001249 Intellectual disability (5/5); HP:0001337 Tremor (5/6); HP:0000750 Delayed speech and language development (4/6); HP:0001250 Seizure (3/3); HP:0200134 Epileptic encephalopathy (3/3); HP:0002353 EEG abnormality (3/3); HP:0001251 Ataxia (2/2); HP:0002069 Bilateral tonic-clonic seizure (2/3); HP:0002121 Generalized non-motor (absence) seizure (2/3); HP:0001263 Global developmental delay (2/3); HP:0001270 Motor delay (2/6); HP:0032794 Myoclonic seizure (1/3); HP:0002384 Focal impaired awareness seizure (1/3); HP:0000729 Autistic behavior (1/3); HP:0001260 Dysarthria (1/3); HP:0002066 Gait ataxia (1/3); HP:0002123 Generalized myoclonic seizure; HP:0000006 Autosomal dominant inheritance (20/20).

**Gene-level HPO annotation for NCBIGene:116150** comprises 74 terms spanning both allelic disorders, adding: HP:0000717 Autism; HP:0000546 Retinal degeneration; HP:0000648 Optic atrophy; HP:0000639 Nystagmus; HP:0000508 Ptosis; HP:0000494 Downslanted palpebral fissures; HP:0000348 High forehead; HP:0000668 Hypodontia; HP:0001268 Mental deterioration; HP:0002376 Developmental regression; HP:0001273 Abnormal corpus callosum morphology; HP:0002521 Hypsarrhythmia; HP:0010844 EEG with multifocal slow activity; HP:0012447 Abnormal myelination; HP:0002063 Rigidity; HP:0100660 Dyskinesia; HP:0004305 Involuntary movements; HP:0004322 Short stature; HP:0011968 Feeding difficulties; HP:0002020 Gastroesophageal reflux; HP:0001558 Decreased fetal movement; HP:0002421 Poor head control; HP:0002509 Limb hypertonia; HP:0001265 Hyporeflexia; HP:0001315 Diminished deep tendon reflex; HP:0100710 Impulsivity; HP:0012444 Brain atrophy; HP:0012547 Abnormal involuntary eye movements. **Polymicrogyria (HP:0002126)** should be added as an emerging association: Järvelä I et al., *Brain Commun* 2024;6(3):fcae142 (PMID 38712318) reported a *de novo* NM_138459.5:c.616G>T p.(Asp206Tyr) (likely pathogenic; ACMG PS2, PM2) in a 14-year-old female with **bilateral perisylvian polymicrogyria**, severe congenital sensorineural deafness, oral-motor/sensory impairment, mild right-hand paresis, and mild intellectual disability — without epilepsy — naming NUS1 a novel BPP gene.

### 3.3 Phenotype characteristics

**Age of onset.** CDG1AA: **congenital** (HP:0003577, 2/2) — IUGR, congenital scoliosis, and neonatal hypotonia; seizures began at **7 and 11 months**. Dominant form: seizure onset median **2.5 years** (range birth–29 years; 14/41 ≤2 years); movement-disorder onset median **3 years** (range birth–20 years; 18/41 ≤2 years) (PMID 40590478). HPO assigns HP:0011463 (Childhood onset) to OMIM:617831.

**Severity.** CDG1AA is **severe** — profound psychomotor impairment, refractory epilepsy, death at 29 months in one sibling. The dominant form is **variable but generally milder**: most intellectual disability is mild (9 moderate, 4 severe, 3 uncharacterised among those characterised; FSIQ 32–74 in 7 cases with testing), and Riboldi et al. note intellectual disability is *"usually not incapacitating"* with severe ID in only *"a few patients"*, and that *"Seizure control may require polypharmacy but there are no reports of treatment-refractory epilepsy"* (PMID 35949226).

**Progression.** CDG1AA: **progressive with regression** (psychomotor regression in II.3; loss of social interaction in II.4) plus progressive cortical atrophy. Dominant form: *slowly progressive in 20/41 (48.8%)* and *static in 18/41 (43.9%)* (PMID 40590478). Landais R et al., *Seizure* 2025;124:1–8 (PMID 39603047) argue NUS1 deletion *"predicts a progressive clinical trajectory"*, whereas Haginoya K et al. (PMID 33437959) described a 6q22.1 deletion patient whose generalized epilepsy with myoclonic tremor was **non-progressive over 10+ years** — i.e., progression is genuinely variable. Seizures are **episodic**; myoclonus, ataxia, and tremor are **progressive or stable**; cognitive impairment is **static to slowly declining**.

**Quality-of-life impact.** No EQ‑5D, SF‑36, PROMIS, or disease-specific QoL instrument has been applied to NUS1 disease; I retrieved none. Impact must be inferred per phenotype:
- *Refractory epilepsy with status epilepticus (CDG1AA)* — repeated hospitalisations, the dominant driver of morbidity and mortality.
- *Profound developmental delay + axial hypotonia + spasticity + pseudobulbar palsy* — total care dependence, no independent mobility or communication, feeding risk.
- *Congenital scoliosis* — in the dominant form, surgical correction was required at age 15 in one patient (PMID 31656175).
- *Myoclonus (dominant form)* — the principal functional complaint; action- and target-exacerbated, affecting the face and distal upper limbs, impairing fine motor tasks.
- *Ataxia/tremor* — gait instability and falls; Pollini L et al., *Mov Disord* 2024;39(4):674–683 (PMID 38385661) found **negative myoclonus** in 6 of 14 progressive-myoclonus-ataxia patients to be associated with **more falls and higher motor disability**.
- *Cortical visual impairment + sensorineural hearing loss* — compounds communication deficit.
- *Psychiatric burden* — anxiety in 29.3% (PMID 40590478); psychosis reported in two dominant-form patients (PMIDs 39603047, 41480149).

---

## 4. Genetic / Molecular Information

### 4.1 Causal gene

**NUS1** — HGNC:**21042**; approved name *"NUS1 dehydrodolichyl diphosphate synthase subunit"*; OMIM gene **610463**; NCBI Gene **116150**; Ensembl **ENSG00000153989**.

- **Cytogenetic location:** 6q22.1
- **Genomic coordinates:** GRCh38 chr6:**117,675,469–117,710,727**, + strand (NC_000006.12); T2T‑CHM13 NC_060930.1:118,859,706–118,894,962
- **Canonical transcript:** ENST00000368494.4 (NUS1‑201), 4,796 bp, **5 exons**; translation ENSP00000357480, **293 aa**
- **RefSeq:** mRNA **NM_138459.5** (MANE Select), protein **NP_612468.1**, CCDS5118.1, RefSeqGene NG_054913.2; 5 transcripts total in Ensembl, one NMD-biotype
- **Protein:** UniProt **Q96E22** (NGBR_HUMAN), *"Dehydrodolichyl diphosphate synthase complex subunit NUS1"*, also Nogo‑B receptor / cis‑prenyltransferase subunit NgBR; **EC 2.5.1.87**; 293 aa; **multi-pass ER membrane protein** with transmembrane helices at residues **1–23, 35–56, 117–135**; Pfam **PF01255** (Prenyltransf), InterPro **IPR001441** (UPP_synth-like); **RXG motif at 290–292**; IPP binding sites at 291, 292
- **PDB structures:** 6W2L, 6Z1N, 7PAX, 7PAY, 7PB0, 7PB1, 9R08, 9R0E, 9R0K
- **Pseudogenes** on chromosomes 13 and X (NCBI Gene 116150 summary) — relevant to variant-calling artefacts in short-read sequencing
- **Partner gene:** **DHDDS** (HGNC:20603), the catalytic subunit (hCIT/cis‑isoprenyltransferase); **NPC2** (HGNC:14537) is an NgBR-stabilised client protein

### 4.2 Pathogenic variants

**Affected gene:** NUS1 only. No other locus causes CDG1AA.

**Variant classification and spectrum.** ClinVar (574 NUS1 records) contains, among records matching "likely pathogenic," a spectrum dominated by **truncating** alleles. Representative verbatim records (NM_138459.5):

| cDNA | Protein | Type | Consequence | Classification | Condition label |
|---|---|---|---|---|---|
| c.869G>A | p.Arg290His | SNV | missense | Conflicting classifications | CDG Iaa / MRD55 / NUS1-related |
| c.868C>T | p.Arg290Cys | SNV | missense | Pathogenic/LP (multiple submitters) | CDG Iaa; NUS1-related epilepsy-myoclonus-ataxia syndrome |
| c.225del | p.Ser76fs | del | frameshift | Pathogenic/LP (multiple submitters) | CDG Iaa; NUS1-related disorder |
| c.415+1G>A | — | SNV | splice donor | Pathogenic/LP (multiple submitters) | CDG Iaa; hereditary ataxia |
| c.692‑2A>G | — | SNV | splice acceptor | LP (multiple submitters) | CDG Iaa; MRD55 |
| c.542‑1G>C / c.542‑1G>T | — | SNV | splice acceptor | LP | MRD55 / CDG Iaa |
| c.691+2T>C | — | SNV | splice donor | LP | CDG Iaa |
| c.‑118_159del | p.Met1fs | del | frameshift; initiator codon | LP | CDG Iaa |
| c.308T>G | p.Leu103Arg | SNV | missense | LP | CDG Iaa |
| c.719T>G | p.Leu240Ter | SNV | nonsense | Pathogenic/LP | CDG Iaa; MRD55 |
| c.328C>T | p.Gln110Ter | SNV | nonsense | Pathogenic/LP | MRD55 |
| c.405C>G | p.Tyr135Ter | SNV | nonsense | Pathogenic | MRD55 |
| c.220_244del | p.Gly74fs | del | frameshift | LP (multiple submitters) | MRD55 |
| c.671A>G | p.Asp224Gly | SNV | missense | Conflicting | MRD55; CDG Iaa |
| c.616G>T | p.Asp206Tyr | SNV | missense | LP | congenital bilateral perisylvian syndrome |
| c.(415+1_416‑1)_(691+1_692‑1)del | — | multi-exon del | — | LP | MRD55 |
| chr6:112,713,854–124,105,184 (GRCh37) | — | copy-number loss | — | LP | 6q terminal deletion syndrome |

In the Brooker cohort, the 38 distinct heterozygous variants comprised **25 small LoF indels/SNVs (6 stop-gain, 16 frameshift, 2 essential splice, 1 start-codon loss), 7 whole-gene deletions, 1 single-exon frameshift deletion, and 5 missense** (PMID 40590478). Missense variants *"spanned across the entire gene without clustering in any specific protein domain."*

**Mechanistically characterised variants beyond R290H:**
- **c.691+1C>A** (reported as c.691+1G>A in the paper's table): recurrent *de novo* in two unrelated individuals; creates a new splice donor and a **91‑bp deletion in exon 3**, with partial NMD (Den K et al., *BMC Neurol* 2019;19(1):253, PMID 31656175).
- **c.415+1G>A**: *de novo*, 5-year-old male with developmental delay, seizures, tremor, dysarthria, subcortical parietal gliosis (PMID 33731878).
- **c.734G>T p.Gly245Val** and **c.752T>G p.Leu251\***: *de novo*; fibroblasts showed **~50% reduction in steady-state NgBR protein** in both, with transcript reduced 30% in the missense line and unchanged in the nonsense line (interpreted as NMD) (PMID 33731878).
- **p.Arg290Cys (c.868C>T)**: recurrent; *de novo* in a 28-year-old woman with MEAID (PMID 35949226, reclassified VUS→likely pathogenic on ACMG PM1, PM2, PM5, PM6, PP3) and *de novo* in a Lennox‑Gastaut patient where it **failed to rescue** UPR activation that wild-type NUS1 rescued (Shen NX et al., *Mol Neurobiol* 2024;61(11):8518–8530, PMID 38520610). It recurs in cases #36 and #37 of PMID 40590478.
- **A novel splice variant causing exon‑4 skipping and loss of 56 amino acids** in a child with epilepsy (Hu Y et al., *Front Genet* 2023;14:1224949, PMID 37470039).
- **c.248del p.(His83Profs\*22)** — novel LP frameshift in a 41-year-old with progressive myoclonic epilepsy (Sau C et al., *Front Genet* 2025;16:1665623, PMID 41480149).
- UniProt additionally annotates **VAR_083900** (residue 91 → C; *"found in a patient with Parkinson's disease; likely pathogenic"*) and **VAR_085036** (residues 104–293 deleted; progressive myoclonus epilepsy, likely pathogenic).

**Allele frequency.** c.869G>A/p.Arg290His was *"not reported in dbSNP, 1000 Genomes and the Exome variant server"* and absent from an internal database of >250 exomes (PMID 25066056); ClinVar lists gnomAD exomes frequency **0.00000** for rs886037858. Both LGS-associated variants in PMID 38520610 were **absent from gnomAD**. Gene-wide, gnomAD observed **0 LoF alleles against 12.12 expected** (pLI 0.981, LOEUF 0.247) — pathogenic LoF alleles are effectively absent from population reference sets.

**Somatic vs germline.** CDG1AA variants are **germline**. No somatic NUS1 driver role is established; the NCBI Gene summary notes high NUS1 expression in some cancers, but that is expression, not mutation. One possible **germline mosaicism** case is flagged in the dominant form: patient 5 (c.719T>G p.Leu240\*) in Ahmadi S et al., *Ann Child Neurol Soc* 2026;4(1):95–100 (PMID 41716732) *"may be germline mosaic."*

**Functional consequences.** **Loss of function** is the unifying mechanism. For biallelic R290H: partial LoF with residual activity (<20% of control cis‑PTase in fibroblasts; 5-fold reduced catalytic rate and reduced FPP/IPP affinity per UniProt), *without* destabilising the protein — NgBR‑R290H *"did not"* show altered migration or protein levels in patient fibroblasts, and complex formation with hCIT or Nogo‑B was preserved (PMID 25066056). Thus R290H is a **catalytically hypomorphic, assembly-competent** allele — which plausibly explains why it is compatible with postnatal survival whereas complete murine ablation is lethal before E6.5. For heterozygous truncating alleles: **haploinsufficiency**, with ~50% NgBR protein (PMID 33731878).

### 4.3 Modifier genes

No modifier gene is established. Two leads:
- **DHDDS** — demonstrated intragenic-complex epistasis with NUS1 in yeast (PMID 25066056). Co-inherited hypomorphic DHDDS alleles would be the strongest a‑priori modifier candidate.
- **NPC2** — NgBR stabilises NPC2, and NPC2 levels fall in NUS1-deficient cells *"with P2 fibroblasts more strongly impacted"* (PMID 33731878), giving a plausible route by which NPC-pathway genotype could modify the lysosomal-cholesterol arm.
- Brooker et al. explicitly invoke unidentified modifiers: *"There was no observed genotype–phenotype correlation, suggesting that other genetic or acquired factors impact the clinical presentation"* (PMID 40590478), with *"even cases with identical pathogenic variants demonstrated significant variability in phenotype."*

### 4.4 Epigenetic information

**No DNA-methylation, histone-modification, or chromatin data specific to NUS1-CDG were retrieved** — no episignature, no ENCODE/Roadmap/DiseaseMeth finding. One mechanistically epigenetic finding exists **downstream** of NgBR loss: Hu Y et al., *Cell Mol Life Sci* 2025;82(1):140 (PMID 40192836) showed that NgBR deletion suppresses **KAT7** (a histone acetyltransferase), reducing KAT7-mediated **acetylation of the transcriptional repressor RFX1**; stabilised RFX1 suppresses **FGF1** transcription, lowering FGF1 secretion and inactivating PI3K/AKT; exogenous FGF1 rescued AKT signalling and reduced neuronal damage. The authors describe *"NgBR‑KAT7‑RFX1 as a regulatory axis controlling FGF1‑dependent neuroprotection."* This is a protein-acetylation/transcriptional mechanism in PD models, not a methylation biomarker.

### 4.5 Chromosomal abnormalities

Large deletions of 6q22.1 encompassing NUS1 are a well-established cause of the **dominant** NUS1 phenotype (not CDG1AA, which requires biallelic loss):

- Szafranski P et al., *Eur J Hum Genet* 2015;23(2):173–179 (PMID 24824130): six unrelated patients with overlapping **6q22.1q22.31 microdeletions**, three with seizures; deletions *de novo* in 5/6, including all with seizures; critical region narrowed to **~250 kb at 6q22.1** containing NUS1, an EST (AI858607), and SLC35F1 regulatory sequence.
- Canafoglia L et al., *Eur J Paediatr Neurol* 2023;44:25–27 (PMID 36990055): three 6q22.1-deletion patients, all with developmental delay and **rhythmic cortical myoclonus**; cortico-muscular coherence peaked near **20 Hz**, confirming cortical origin; haploinsufficiency proposed.
- Landais R et al., *Seizure* 2025 (PMID 39603047): 30-year-old man with a **5.0 Mb 6q22.1q22.31 deletion**, intellectual disability, progressive ataxia with myoclonic tremor, generalized absence and tonic-clonic seizures, psychosis, spasticity; review of 22 published patients plus 21 ClinVar deletions.
- Hsu JY et al., *Clin Case Rep* 2025;13(1):e70022 (PMID 39780902): *de novo* **2.62 Mb 6q22.1‑q22.31 deletion** with epilepsy, spinal abnormalities, intellectual disability.
- Iwasaki T et al., *Pediatr Int* 2026;68(1):e70623 (PMID 43147015): **familial** heterozygous **2.18 Mb 6q22.1q22.31 deletion** in three affected members with epilepsy, mild intellectual disability, tremor, and scoliosis — and, importantly, **normal glycosylation profiles**.
- Haginoya K et al., *Epilepsy Behav Rep* 2020;15:100405 (PMID 33437959): 6q22.1 deletion with non-progressive early-onset generalized epilepsy with myoclonic tremor.
- Milani D et al., *Congenit Anom* 2016;56(4):187–189 (PMID 27038333): 6q21‑q22 deletion with epilepsy, refining the acro‑cardio‑facial syndrome critical region.
- ClinVar also records copy-number gains at 6q spanning NUS1 classified LP, and a 6q terminal deletion (see table above).

**Curation implication:** chromosomal microarray is diagnostic in a meaningful fraction of dominant NUS1 disease, which Williams et al. make a practice recommendation: *"Recognition of their shared phenotype may expedite diagnosis through chromosomal microarray and by including DHDDS/NUS1 in movement disorder gene panels"* (PMID 38291835).

No aneuploidy, translocation, or inversion mechanism is reported.

---

## 5. Environmental Information

- **Environmental factors:** none. No toxin, radiation, pollutant, or occupational exposure is implicated in causation or modification of CDG1AA. The only exposure with a mechanistic rationale for harm is **statin/HMG‑CoA reductase inhibition**, extrapolated from lovastatin hypersensitivity of NgBR-null MEFs (PMID 25066056) — hypothesis-generating only, never tested clinically.
- **Lifestyle factors:** none established. Alcohol responsiveness of myoclonus in 4/41 dominant-form patients (PMID 40590478) is a symptom modifier, not a risk factor, and is not a management recommendation.
- **Infectious agents:** **not applicable.** No pathogen causes or triggers NUS1-CDG. The only infection-adjacent observation is that febrile seizures occurred in 9/41 (22%) of dominant-form patients and that patient 1 of PMID 31656175 presented with febrile seizures at 9 months — i.e., fever can act as a **seizure trigger** in a genetically susceptible brain, which is nonspecific.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Branch A — the canonical glycosylation arm (biallelic CDG1AA):**

1. Biallelic hypomorphic NUS1 variants (e.g. homozygous c.869G>A, p.Arg290His) **alter the C‑terminal RXG motif (residues 290–292)** of NgBR, the IPP-binding, catalysis-critical element of the cis‑PT active site (UniProt Q96E22; PMID 28842490).
2. This **does not prevent** assembly of the NgBR–DHDDS heterodimer — complex formation with hCIT and Nogo‑B is preserved and protein levels are normal (PMID 25066056) — but **directly impairs catalysis**, causing a 5‑fold drop in catalytic rate and reduced affinity for both substrates FPP and IPP (UniProt VAR_071210).
3. Reduced cis‑PT activity (**<20% of control in patient fibroblasts**, PMID 25066056) **leads to** decreased condensation of E,E‑farnesyl diphosphate with (n)isopentenyl diphosphate (Reactome **R‑HSA‑4419978**, "DHDDS:NUS1 elongates E,E‑FPP with (n)IPPP to form pPPP"), i.e. reduced **polyprenyl/dehydrodolichyl diphosphate** output.
4. Diminished pPPP **results in** reduced flux through the dolichol maturation sequence — dephosphorylation to polyprenol, DHRSX oxidation to polyprenal, SRD5A3 reduction to dolichal, DHRSX reduction to **dolichol**, and DOLK phosphorylation to **dolichyl phosphate** (Reactome **R‑HSA‑446199**, "Synthesis of dolichyl‑phosphate"). Patients show *"altered dolichol profiles"* in serum and urine (PMID 25066056), and a shifted **Dol‑18/Dol‑19 isoform ratio** in urine and tissue (PMID 32289257).
5. Dolichyl-phosphate scarcity **leads to** reduced availability of the lipid anchor on which DPAGT1 and the ALG enzymes build the **lipid-linked oligosaccharide (LLO)** at the ER membrane, hence reduced LLO substrate for the oligosaccharyltransferase (OST) transfer step. *(Inferred for CDG1AA: LLO was not directly measured in PMID 25066056; the upstream and downstream ends were measured.)*
6. Reduced LLO transfer **results in** **hypoglycosylation of N‑glycoproteins** — demonstrated directly: *"Both LAMP‑1 and ICAM‑1 were hypo-glycosylated in the patient fibroblasts"*, with reduced [2‑³H]‑mannose incorporation (PMID 25066056). This is the defining **type I (assembly-defect) CDG** lesion.
7. Protein hypoglycosylation **leads to** misfolding and ER retention of client glycoproteins and **activation of the unfolded protein response** — in NgBR inducible-KO MEFs, *Bip*, *Chop*, and *Chac* were induced (PMID 25066056); NUS1 knockdown in HEK293T activated UPR and apoptosis, rescued by wild-type but **not** by R290C NUS1 (PMID 38520610).
8. Branch 7 **bifurcates**. (a) UPR-driven apoptosis **results in** neuronal loss — autopsy in proband II.3 showed *"non-specific neuronal loss in brain cortex and cerebellum"*, and MRI in II.4 showed *"severe cortical atrophy"* (PMID 25066056). (b) Hypoglycosylation of specific client proteins **results in** organ-selective dysfunction: the C. elegans work shows that loss of the NUS‑1/DHDDS‑1 complex impairs **N‑glycosylation of SCAP**, and *"unglycosylated SCAP [undergoes] massive degradation and absolute physical entrapment within the ER"*, blocking SREBP nuclear translocation and downstream lipid synthesis — producing ER stress, lysosomal collapse, and systemic lipopenia (Gong M et al., *Cell Rep* 2026;45(11):118178, PMID 42895853). NUS‑1 was also shown to **physically associate with the core OST complex**, coordinating N‑glycan transfer.
9. Cortical neuronal dysfunction and loss **lead to** the clinical phenotype: refractory tonic-clonic seizures with status epilepticus, global developmental delay with regression, microcephaly, axial hypotonia with appendicular spasticity, pseudobulbar palsy, cerebral visual impairment, and hearing impairment (PMID 25066056).
10. In parallel, hypoglycosylation and dolichol deficiency in the **retina/RPE** are proposed to **lead to** photoreceptor and RPE pathology — macular lesion, RPE mottling, optic disc pallor, attenuated retinal vessels. *(Mechanism inferred; Rao SR et al., PMID 37440071, review retinal dolichol metabolism across DHDDS/NUS1/SRD5A3/DOLK disorders and explicitly call for animal models to clarify the retinopathy mechanism.)*

**Branch B — the lysosomal cholesterol arm (both allelic forms; dominant in heterozygotes):**

1. Reduced NgBR protein (≈50% in heterozygotes; PMID 33731878) or NgBR dysfunction **leads to** destabilisation of **NPC2**, the lysosomal cholesterol-efflux protein whose stability depends on the NgBR C‑terminus (PMID 25066056; NPC2 decreased in both patient fibroblast lines, PMID 33731878).
2. Reduced NPC2 **results in** impaired egress of unesterified cholesterol from the lysosomal lumen, hence **lysosomal free-cholesterol accumulation** — filipin-positive storage in patient fibroblasts and in NgBR-silenced cells (PMID 25066056), confirmed quantitatively in heterozygote fibroblasts (PMID 33731878) and in *Drosophila tango14* mutants, where Malpighian tubules and brain (especially dopaminergic neurons) accumulated cholesterol with multilamellar bodies on EM (Xue J et al., *FASEB J* 2022;36(7):e22411, PMID 35695805).
3. Lysosomal cholesterol loading **results in** secondary lysosomal dysfunction — reduced acid β‑glucosidase and β‑hexosaminidase activity, Lamp1 accumulation (PMID 33731878); increased lysosomal volume, GM1 ganglioside storage, and altered lysosomal Ca²⁺ handling in the paralogous DHDDS disorder (Best HL et al., *Int J Mol Sci* 2025;26(4):1471, PMID 40003936).
4. Lysosomal dysfunction in neurons **leads to** the movement phenotype. This step is causally supported by rescue: in nus1 morphant zebrafish, **2.5 mM 2‑hydroxypropyl‑β‑cyclodextrin** reduced filipin storage and Lamp1 accumulation and *"significantly improved"* swim distance, speed, and swim events (PMID 33731878) — demonstrating that the behavioural phenotype is downstream of the cholesterol storage and is reversible.
5. In **dopaminergic neurons** specifically, this arm **leads to** neurodegeneration: *tango14* mutants showed reduced lifespan, locomotor defects, fewer dopaminergic neurons, lower dopamine, age-dependent brain vacuolization, and enhanced α‑synuclein neurotoxicity (PMID 35695805); NUS1 knockdown in flies reduced climbing, dopamine, and DA neuron number (PMID 30348779). This underpins the parkinsonism seen in 14.6% of dominant-form patients (PMID 40590478).

**Branch C — non-cell-autonomous (microglial) and trophic-signalling arms (newest evidence, PD models):**

1. NgBR is highly expressed in **microglia**; microglial NgBR deficiency **drives** PD-like motor deficits and dopaminergic neurodegeneration in mice via an **LCN2–SLC22A17 iron axis** culminating in **ferroptosis**; blocking that axis or ferroptosis reduced neuron loss and symptoms (Liu L et al., *Nat Neurosci* 2026, PMID 42934350). This establishes an **intercellular, non-cell-autonomous** route from NUS1 loss to neuronal death.
2. In parallel, NgBR loss **suppresses KAT7 → reduces RFX1 acetylation → stabilises RFX1 → represses FGF1 → inactivates PI3K/AKT**, and exogenous FGF1 rescues neuronal damage (PMID 40192836).

**Branch D — developmental/vascular arm (explains embryonic lethality, not the human recessive phenotype):**
Complete NgBR loss **results in** failure of vascular development and early embryonic death. In mouse, *"no viable homozygous mice"* were obtained and no Δ/Δ embryos were recovered at E6.5 or E7.5, indicating lethality **before E6.5**, with resorption sites in ~25% of decidua at E7.5 (PMID 25066056). Endothelial-restricted deletion produced abnormal brain and vitelline vasculature, decreased embryo size, hemorrhage, subcutaneous edema, and embryonic lethality (MGI phenotype annotations, J:229464, J:230506). UniProt annotates NgBR in **VEGF signaling (GO:0038084)** and positive regulation of angiogenesis (GO:1903589, GO:0090050), evidence code IMP:BHF‑UCL. **Interpretation:** because human R290H is hypomorphic rather than null, patients bypass this lethal threshold — which is why no vascular malformation is described in CDG1AA.

### 6.2 Supporting detail by category

**Molecular pathways.**
- Reactome: **R‑HSA‑446199** "Synthesis of dolichyl-phosphate" (review status 5/5), nested under Metabolism of proteins → Post-translational protein modification → **Asparagine N‑linked glycosylation** → N‑glycan precursor (LLO) biosynthesis → "Synthesis of substrates in N‑glycan biosynthesis" (R‑HSA‑446219). Reaction **R‑HSA‑4419978**; NUS1 protein entity **R‑HSA‑6806946**. Disease pathway **R‑HSA‑4755609** "Defective DHDDS causes RP59" is mapped to Q96E22.
- Reactome step sequence retrieved: MVD → IPPP (R‑HSA‑191414); DHDDS:NUS1 FPP→pPPP (R‑HSA‑4419978); pPPP phosphatase → polyprenol (R‑HSA‑4419986); DHRSX polyprenol→polyprenal (R‑HSA‑9937298); SRD5A3 polyprenal→dolichal (R‑HSA‑9937295); DHRSX dolichal→dolichol (R‑HSA‑9937340); DOLK dolichol→Dol‑P (R‑HSA‑446195); DOLPP1 Dol‑PP→Dol‑P salvage (R‑HSA‑446200). Reactome notes NUS1 *"interacts with DHDDS, enhancing its stability and promoting Dol-P production"*, with product chain length ~19–20 isoprene units in humans.
- KEGG: pathway **hsa00900** "Terpenoid backbone biosynthesis"; network **nt06015** "N‑Glycan biosynthesis", element **N00675** "N‑Glycan precursor biosynthesis, farnesyl‑PP to P‑Dol"; orthology **K19177**, EC **2.5.1.87**; related pathway hsa00510 (N‑Glycan biosynthesis). DHDDS (K11778) shares EC 2.5.1.87; FDPS supplies FPP (EC 2.5.1.1/2.5.1.10).
- Downstream signalling pathways implicated: **SREBP/SCAP** lipogenic signalling (PMID 42895853); **PI3K/AKT** via FGF1 (PMID 40192836); **VEGF** signalling in endothelium (UniProt GO:0038084); **UPR/PERK‑ATF4‑CHOP** (PMIDs 25066056, 38520610).
- GO biological processes: **GO:0006489** (dolichyl diphosphate biosynthetic process, IDA); **GO:0043048** (dolichyl monophosphate biosynthetic process, IMP:MGI); **GO:0006487** (protein N‑linked glycosylation); **GO:0009101** (glycoprotein biosynthetic process, IBA); **GO:0016094** (polyprenol biosynthetic process); **GO:0032383** (regulation of intracellular cholesterol transport, IGI:MGI); **GO:0032367** (intracellular cholesterol transport); **GO:0030301** (cholesterol transport). Molecular function: **GO:0045547** (ditrans,polycis-polyprenyl diphosphate synthase [(2E,6E)-farnesyl diphosphate specific] activity; exact synonym "dehydrodolichyl diphosphate synthase activity", IDA).

**Cellular processes.** Apoptosis (UPR-driven; MP:0008943 increased sensitivity to induced cell death in Nus1 mutant cells); autophagy–lysosome dysfunction; ferroptosis (microglial arm, PMID 42934350); ER stress; endothelial proliferation/apoptosis imbalance (MP:0011140, MP:0011141, MP:0012201, MP:0020321); inflammation via microglial activation.

**Protein dysfunction.** Not misfolding/aggregation of NgBR itself: R290H is expressed at normal level with normal electrophoretic mobility and normal partner binding (PMID 25066056) — it is a **catalytic-site loss-of-function**. The downstream protein lesions are (i) **hypoglycosylation** of client glycoproteins (LAMP‑1, ICAM‑1 demonstrated; synaptic glycoproteins demonstrated in the Dhdds mouse, PMID 42725623); (ii) **destabilisation** of NPC2; (iii) **ER entrapment and degradation** of unglycosylated SCAP (PMID 42895853). For heterozygotes the lesion is simple **dosage reduction** (~50% NgBR).

**Metabolic changes.** Reduced isoprenoid/polyisoprenoid (dolichol) synthesis; shifted dolichol chain-length distribution (Dol‑18/Dol‑19 ratio elevated, PMID 32289257); **free-cholesterol accumulation in lysosomes** with normal plasma cholesterol (II.3's *"cholesterol level was within reference range"*, PMID 25066056) — i.e. a trafficking, not a plasma-lipid, disorder in patients. Mouse liver-specific and tamoxifen-induced Nus1 deletion produced frank lipid disease: hepatic steatosis (MP:0002628), abnormal lipid homeostasis (MP:0002118), increased liver triglyceride (MP:0009355) and free fatty acids (MP:0010359), decreased liver cholesterol (MP:0010026), increased circulating triglycerides (MP:0001552) and free fatty acids (MP:0001554) (MGI, J:243753). In C. elegans, loss causes **systemic lipopenia** via the SCAP/SREBP block (PMID 42895853). Brain **dolichol deficit** with proteome and lipidome changes is demonstrated in the Dhdds R37H mouse (PMID 42725623).

**Immune system involvement.** No autoimmunity or immunodeficiency is reported in CDG1AA (contrast ALG12‑CDG, PMM2‑CDG). The immune contribution that *is* documented is **innate/neuroimmune**: microglial NgBR deficiency drives dopaminergic neurodegeneration through LCN2–SLC22A17 iron dysregulation (PMID 42934350). ICAM‑1, an immune adhesion molecule, is among the demonstrated hypoglycosylated clients (PMID 25066056) — a plausible but untested route to altered leukocyte adhesion.

**Tissue damage mechanisms.** Neuronal apoptosis secondary to ER stress; lysosomal storage-type injury with multilamellar bodies; ferroptotic (iron-dependent oxidative) death in the microglia–dopaminergic-neuron axis; cortical and cerebellar atrophy; in the embryo, hemorrhage and vascular failure. No fibrosis or ischemia mechanism is described in patients.

**Biochemical abnormalities.** Partial **enzyme deficiency** of cis‑prenyltransferase (EC 2.5.1.87): <20% residual activity in patient fibroblasts; ~83% reduction in NgBR inducible-KO MEFs (PMID 25066056). Secondary **lysosomal hydrolase hypoactivity** (acid β‑glucosidase, β‑hexosaminidase; PMID 33731878). No ion-channel or receptor defect.

**Epigenetic changes.** See §4.4 — the KAT7/RFX1 acetylation axis (PMID 40192836) is the only epigenetic-machinery link; no methylation signature exists.

**Molecular profiling.**
- *Transcriptomics:* no NUS1-CDG patient transcriptome dataset retrieved. UPR target induction (*Bip*, *Chop*, *Chac*) measured by qPCR in MEFs (PMID 25066056); FGF1 transcriptional repression (PMID 40192836).
- *Proteomics:* brain **proteome** alterations demonstrated in the DhddsR37H+/− mouse, including aberrant glycosylation of synaptic glycoproteins (PMID 42725623). No human NUS1 proteomic dataset retrieved.
- *Metabolomics:* targeted dolichol metabolomics by LC‑MS/MS (serum, urine, tissue) is the operative modality — PMIDs 25066056 and 32289257. No untargeted metabolomic signature retrieved.
- *Lipidomics:* brain **lipidome** changes in the Dhdds mouse (PMID 42725623); ganglioside GM1 and cholesterol storage in DHDDS patient fibroblasts (PMID 40003936). None published for NUS1 patients.
- *Genomic structural features:* 6q22.1 critical region ~250 kb containing NUS1 (PMID 24824130); NUS1 pseudogenes on chr13 and chrX (NCBI Gene 116150).

**Advanced technologies.** No single-cell, spatial-transcriptomic, multi-omics-integration, or CRISPR/RNAi genome-wide-screen dataset specific to NUS1-CDG was retrieved. The closest is the cell-type-resolved microglial genetics of PMID 42934350 (mouse, conditional deletion, not single-cell atlas), and CRISPR/Cas9 generation of the *tango14* allele (PMID 35695805).

### 6.3 Suggested ontology terms for mechanism

**GO (biological process / molecular function / cellular component):** GO:0006489 (dolichyl diphosphate biosynthetic process); GO:0043048 (dolichyl monophosphate biosynthetic process); GO:0016094 (polyprenol biosynthetic process); GO:0006487 (protein N-linked glycosylation); GO:0009101 (glycoprotein biosynthetic process); GO:0045547 (ditrans,polycis-polyprenyl diphosphate synthase [(2E,6E)-farnesyl diphosphate specific] activity); GO:0032383 (regulation of intracellular cholesterol transport); GO:0032367 (intracellular cholesterol transport); GO:0030301 (cholesterol transport); GO:0038084 (VEGF signaling pathway); GO:1903589 / GO:0090050 (positive regulation of angiogenesis-related processes, per UniProt); GO:1904423 (dehydrodolichyl diphosphate synthase complex); GO:0005789 (endoplasmic reticulum membrane); GO:0005764 (lysosome).

**CL (cell types implicated):** CL:0000540 (neuron); CL:0000700 (dopaminergic neuron); CL:0000121 (Purkinje cell — inferred from cerebellar atrophy and neuronal loss, not directly demonstrated); CL:0011005 (GABAergic interneuron — demonstrated for the paralogous Dhdds mouse, PMID 42725623); CL:0000129 (microglial cell — PMID 42934350); CL:0000210 (photoreceptor cell — inferred from retinal findings); CL:0000057 (fibroblast — the principal patient-derived experimental cell type).

**CHEBI:** CHEBI:16091 (dolichol); CHEBI:16214 (dolichyl phosphate); CHEBI:16113 (cholesterol); CHEBI:749086 (2-hydroxypropyl-beta-cyclodextrin); CHEBI:50381 (miglustat); CHEBI:6801 (metformin).

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary organs (CDG1AA):**
- **Brain** (UBERON:0000955) — the dominant target. Specifically **cerebral cortex** (UBERON:0000956): cerebral cortical atrophy (HP:0002120), neuronal loss, refractory cortically generated seizures, cortical visual impairment; and **cerebellum** (UBERON:0002037): neuronal loss at autopsy, with cerebellar atrophy and ataxia prominent in the dominant form.
- **Retina** (UBERON:0000966) — macular lesion, RPE mottling, attenuated retinal vessels, optic disc pallor.
- **Vertebral column** (UBERON:0001130) — congenital scoliosis (2/2), a near-constant and early feature.

**Secondary organ involvement / complications:** brainstem corticobulbar tracts (pseudobulbar palsy → dysphagia, aspiration risk); auditory system (hearing impairment, sensorineural in the dominant form); growth axis (IUGR, failure to thrive, microcephaly); skin/hair (hypertrichosis). In the **dominant** form: **substantia nigra** (UBERON:0002038) — parkinsonism in 14.6%, DaTscan performed in 5 cases (PMID 40590478), and dopaminergic degeneration demonstrated in fly and mouse models.

**Organs affected in models but not documented in CDG1AA patients:** **liver** (UBERON:0002107) — hepatic steatosis in Nus1 conditional-KO mice (MGI J:243753), not reported in patients; vasculature — endothelial/angiogenic failure in mouse embryos, not reported in patients.

**Body systems involved:** **nervous system** (central: cortical, cerebellar, brainstem, extrapyramidal; peripheral largely spared — deep tendon reflexes preserved); **musculoskeletal/skeletal** (scoliosis, hypotonia, spasticity); **special sensory** (visual, auditory); **integumentary** (hypertrichosis); **growth/metabolic**. Cardiovascular, respiratory, renal, endocrine, hematologic, and gastrointestinal systems are **not reported as primarily affected** in CDG1AA (feeding difficulties and gastroesophageal reflux appear in the gene-level HPO set, HP:0011968, HP:0002020, likely secondary to the neurological phenotype).

### 7.2 Tissue and cell level

- **Nervous tissue** — the principal target: cortical and cerebellar neurons (CL:0000540), with **inhibitory interneuron** vulnerability demonstrated in the paralogous DhddsR37H+/− mouse, which showed *"reduced density and/or maturity of cortical inhibitory interneurons"* (CL:0011005; PMID 42725623) — a strong mechanistic candidate for the epileptic phenotype in NUS1 disease that has not yet been tested in NUS1 models.
- **Dopaminergic neurons** (CL:0000700) — degeneration in *Drosophila tango14* mutants and knockdowns (PMIDs 35695805, 30348779) and in microglial-NgBR-deficient mice (PMID 42934350).
- **Microglia** (CL:0000129) — NgBR is highly expressed here; cell-autonomous microglial loss is sufficient to drive dopaminergic degeneration (PMID 42934350).
- **Photoreceptors / retinal pigment epithelium** (CL:0000210) — inferred from RPE mottling and macular lesion; retinal dolichol metabolism reviewed in PMID 37440071.
- **Endothelial cells** — demonstrated target in mouse (abnormal lung and vascular endothelial cell physiology, MP:0011131, MP:0004003); not a documented patient tissue.
- **Fibroblasts** (CL:0000057) — the workhorse patient-derived cell, showing hypoglycosylation, reduced cis‑PTase, and filipin-positive cholesterol storage.
- **Connective/skeletal tissue** — congenital scoliosis implies vertebral/axial mesenchymal involvement; no histopathology published.
- **Skeletal muscle tissue** (UBERON:0001134) — hypotonia is central (axial), but no myopathic pathology is reported; weakness is attributed to CNS and tone abnormality rather than primary myopathy.

### 7.3 Subcellular level

- **GO:0005789 — endoplasmic reticulum membrane**: the primary site of the lesion. UniProt annotates NgBR as an ER-membrane multi-pass protein (TM helices 1–23, 35–56, 117–135); Reactome and PMID 25066056 place NgBR/hCIT synthesis on the *"cytoplasmic leaflet of the ER membrane."*
- **GO:1904423 — dehydrodolichyl diphosphate synthase complex**: the affected macromolecular assembly (IDA evidence).
- **GO:0005764 — lysosome**: the site of the secondary cholesterol/glycosphingolipid storage lesion and reduced hydrolase activity.
- Mitochondria and nucleus are not primary compartments, though nuclear events occur downstream (blocked SREBP nuclear translocation, PMID 42895853; RFX1-dependent transcriptional repression, PMID 40192836).

### 7.4 Localization and lateralization

- CNS involvement is **bilateral and diffuse/symmetric** — generalized cortical atrophy, generalized tonic-clonic seizures, generalized (not focal) EEG abnormality in most dominant-form cases, bilateral macular involvement at 4 years in proband II.4, and *bilateral* perisylvian polymicrogyria in the PMID 38712318 case.
- Early ocular findings in proband II.4 were **asymmetric** (unilateral right corneal opacity at 31 months) before bilateral macular lesions emerged.
- Myoclonus in the dominant form is **multifocal** and **generalized** — *"typically generalized affecting the limbs, face, and trunk"* (PMID 40590478), with facial "mini-myoclonus" flagged as a diagnostic clue (PMID 35949226).
- Scoliosis is by definition an **asymmetric** axial deformity.

---

## 8. Temporal Development

### 8.1 Onset

- **CDG1AA: congenital** (HP:0003577, annotated 2/2). Prenatal onset is documented — **intrauterine growth retardation** (HP:0001511) in proband II.3; **congenital scoliosis** and hypotonia from birth in both siblings. Epilepsy emerged postnatally at **7 and 11 months**. The gene-level HPO set includes **HP:0001558 (Decreased fetal movement)**, pointing to prenatal neuromuscular compromise in at least some NUS1 cases.
- **Onset pattern:** **chronic with insidious start and subacute neurological decompensation.** Structural features (scoliosis, IUGR, hypotonia) are present from birth; the epileptic phase begins subacutely in late infancy and is followed by regression.
- **Dominant form: childhood onset** (HP:0011463, 3/3 for OMIM:617831). Seizure onset median 2.5 years (birth–29 years); movement-disorder onset median 3 years (birth–20 years) (PMID 40590478). Onset can be as late as adulthood — myoclonus from age 40 in a 59-year-old (PMID 31656175); diagnosis at 28 and 41 years in two reports (PMIDs 39603047, 41480149).

### 8.2 Progression

**Disease stages (CDG1AA; no formal staging system exists — this is a descriptive synthesis of the two reported patients, PMID 25066056):**
1. *Prenatal/neonatal:* IUGR, congenital scoliosis, hypotonia.
2. *Early infantile:* global developmental delay, failure to thrive, microcephaly becoming manifest.
3. *Late infantile (7–11 months):* onset of tonic-clonic seizures, progressing to refractory epilepsy with recurrent status epilepticus.
4. *Toddler:* psychomotor regression, loss of social interaction, loss of spontaneous movement; spasticity superimposed on axial hypotonia; pseudobulbar palsy; cortical visual and hearing impairment; progressive cortical atrophy; emergence of macular lesions.
5. *End-stage:* death in early childhood (29 months in II.3) — or survival in a profoundly impaired, totally care-dependent state (II.4 alive at 4 years).

**Progression rate.** CDG1AA: **rapid** relative to the dominant form — regression within the first two years, one death at 29 months. Dominant form: **slow and variable** — *"slowly progressive"* in 20/41 (48.8%) and *"static"* in 18/41 (43.9%) (PMID 40590478). van der Veen S et al., *Neurobiol Dis* 2024;199:106555 (PMID 38844245) studied the natural history of progressive myoclonus ataxia in 34 Dutch patients (genetic cause in 82%, including NUS1) and found a course ranging from epilepsy-free to progressive myoclonus epilepsy.

**Disease course pattern.** Mixed: **progressive** neurodegeneration/regression on which an **episodic** seizure disorder is superimposed; status epilepticus episodes are the acute decompensations. In some dominant-form patients the course is **stable/static** for a decade or more (PMID 33437959).

**Disease duration.** **Chronic and lifelong.** No self-limited course. No spontaneous remission of the underlying disorder.

### 8.3 Patterns

**Remission.** No spontaneous remission of the disease. **Treatment-induced seizure remission is achievable in the dominant form:** in PMID 40590478, among 24 cases with ASM data, *"just under half (42%) had complete seizure control"* and *"only 3 cases (12%) had less than 25% improvement."* In PMID 31656175, patient 1's seizures recurred roughly annually until 6 years 5 months, at which point increasing valproate stopped them; levetiracetam monotherapy controlled seizures in 2 of 5 patients in PMID 41716732. In **CDG1AA**, by contrast, epilepsy was **refractory** in both siblings.

**Critical periods.** (i) **Pre-implantation/early gastrulation** — complete NgBR loss is lethal before E6.5 in mouse, defining an absolute requirement window and implying that null/null human genotypes may be non-viable; residual activity is therefore the gate to live birth. (ii) **Prenatal–first year** — the window in which IUGR, scoliosis, and microcephaly are established; irreversible by the time of diagnosis. (iii) **Late infancy to early childhood** — the epileptogenesis and regression window; the principal realistic intervention window, since seizure control is the one modifiable determinant of trajectory. (iv) For the dominant form, the interneuron-maturation window suggested by PMID 42725623 (reduced density/maturity of cortical inhibitory interneurons) is a plausible developmental critical period, though demonstrated for Dhdds, not NUS1.

---

## 9. Inheritance and Population

### 9.1 Epidemiology

- **Prevalence:** **not established; no quantitative estimate exists.** No NUS1-specific Orphanet clinical entity (and therefore no Orphanet prevalence class) could be retrieved; the ORDO search returned 70 CDG entities, of which the 20 returned were PMM2, ALG2/3/6/11/12/13, PGM1, TMEM199, SLC39A8, SLC35A2, COG6/7/8, CCDC115, B4GALT1, SRD5A3, DDOST and the group term ORPHA:137 — **none for NUS1**. FCDGC calls NUS1‑CDG *"an ultra-rare inherited genetic condition."* For CDG1AA specifically the denominator is **one family worldwide** (2 affected siblings).
- **Reported case counts (the only epidemiology available):** FCDGC states that *"only one family with pathogenic variants on both copies"* has been reported, and *"around 22 individuals with a pathogenic variant in one copy"* have been described, *"though most lack biochemical evidence of CDG."* Riboldi et al. (2022) wrote *"So far, 22 cases of patients with NUS1 variants with variable clinical presentations have been reported in the literature"* (PMID 35949226). By 2024 Williams et al. reviewed *"Ninety-eight reports of heterozygous variants in DHDDS, NUS1 and chromosome 6q22.1 structural alterations spanning NUS1"* (PMID 38291835); Sau et al. (2025) counted *"16 articles and 49 patients"* with NUS1 variants and epilepsy (PMID 41480149); Landais et al. (2025) reviewed 22 published patients plus 21 ClinVar deletions (PMID 39603047); and Brooker et al. (2025) assembled the largest single series at **41 patients** (PMID 40590478). The cumulative published literature therefore describes on the order of **50–100+ individuals with heterozygous NUS1 disease and 2 with biallelic CDG1AA**.
- **Incidence:** no incidence estimate exists for either form.
- **Diagnostic yield as a proxy for relative burden:** NUS1 is a recurrent cause within specific clinical cohorts — among 197 unexplained developmental and epileptic encephalopathies, whole-genome sequencing established NUS1 as one of eight newly causal genes (PMID 29100083); among 84 unsolved progressive myoclonus epilepsies, 24/78 (31%) were solved, with *"five heterozygous variants in NUS1 and DHDDS"* among them (PMID 33798445, which does not split the five between the two genes); among 165 Lennox‑Gastaut trios, 2 had *de novo* NUS1 variants (PMID 38520610); among 21 Finnish bilateral perisylvian polymicrogyria families, 1 had a *de novo* NUS1 variant (PMID 38712318); and in a 6q22.1 microdeletion series, 3/6 had seizures (PMID 24824130).

### 9.2 Genetic etiology parameters

- **Inheritance pattern (CDG1AA): autosomal recessive** — HP:0000007, annotated to OMIM:617082; DOID:0080553 classifies it *"is_a autosomal recessive disease"*; LOVD lists it as autosomal recessive; UniProt annotates CDG1AA as autosomal recessive. **Important curation caveat:** Genomics England PanelApp's NUS1 record states the gene is *"Provisionally associated with ?Congenital disorder of glycosylation, type 1aa #617082 (AR) in OMIM based on family reported in Park et al 2014"* (retrieved via web search of panelapp.genomicsengland.co.uk; I could not fetch OMIM directly to confirm the "?" provisional prefix on the entry itself). The Australian PanelApp instance places NUS1 on the **Red List** for the CDG panel, citing limited evidence and little replication. **The biallelic CDG1AA association therefore rests on a single family and should be flagged as limited/provisional evidence.** The dominant allelic disorder (OMIM 617831) is, by contrast, robustly established (HP:0000006 Autosomal dominant inheritance, annotated 20/20).
- **Penetrance:** CDG1AA — appears **complete** in the two homozygotes; heterozygous carriers (parents, 2 unaffected siblings, 2 population carriers) were unaffected for the recessive phenotype. However, the discovery that heterozygous NUS1 LoF causes dominant disease raises an unresolved question about the R290H heterozygotes, whose neurological status was not systematically assessed in PMID 25066056. For the dominant form, penetrance appears high but with **marked variable expressivity**; the one clearly familial case (c.26G>A, p.Trp9\*, maternally inherited with affected relatives, case #4 in PMID 40590478) and the five-member family of Araki K et al., *Epilepsy Res* 2020;164:106371 (PMID 32485575) both show transmission with variable features. Age-dependence is evident (parkinsonism and myoclonus emerging in adulthood in some).
- **Expressivity:** **highly variable**, explicitly so: *"even cases with identical pathogenic variants demonstrated significant variability in phenotype"* (PMID 40590478). The recurrent p.Arg290Cys allele produced MEAID in one patient (PMID 35949226) and Lennox‑Gastaut syndrome in another (PMID 38520610). The recurrent c.691+1C>A produced, in two unrelated individuals, a 17-year-old with controlled epilepsy, myoclonus and surgically corrected scoliosis versus a 59-year-old with ataxia, late-onset myoclonus and scoliosis (PMID 31656175).
- **Genetic anticipation:** **not applicable** — NUS1 disease is not a repeat-expansion disorder; no anticipation reported. (DRPLA repeat testing was negative in the PMID 35949226 case, illustrating the clinical overlap that prompts such testing.)
- **Germline mosaicism:** one possible instance — patient 5 in PMID 41716732 (c.719T>G p.Leu240\*) *"may be germline mosaic."* Not confirmed. Relevant to recurrence counselling for apparently *de novo* dominant cases.
- **Founder effects:** the single documented founder-type signal is **p.Arg290His in the European Roma population** — identified on an autozygous chromosome 6 segment, with 2 heterozygous carriers among 255 Roma genotyped, prompting the authors' statement that the disorder *"may be relatively frequent among the European Roma population"* (PMID 25066056). No other population-specific NUS1 allele was retrieved.
- **Consanguinity role:** parents were reported "unrelated," but autozygosity mapping succeeded, implying endogamy-derived identity-by-descent. Consanguinity/endogamy is the expected route to biallelic CDG1AA.
- **Carrier frequency:** **2/255 Roma individuals** genotyped for p.Arg290His (PMID 25066056) — ~0.8% in that sample; no confidence interval given and the sample is small. gnomAD lists the allele at frequency 0.00000 in exomes, i.e. absent from general reference populations. No population carrier screening data exist.

### 9.3 Population demographics

- **Affected populations:** CDG1AA is documented only in a **Roma (Romani) family from the Czech Republic**. The dominant form has been reported across Europe (Czech, Italian, Spanish, Finnish, UK, Dutch), North America (the PMID 40590478 series; a 28-year-old African-American woman in PMID 35949226), Japan (PMIDs 31656175, 32485575, 33437959, 43147015), and China (PMIDs 38655050, 34532305, 37470039, 38520610, 40438786) — i.e. **pan-ethnic**, consistent with a predominantly *de novo* mutational origin.
- **Geographic distribution:** no endemic region; the only regional clustering claim is the Roma founder allele (Central/Eastern Europe).
- **Geographic distribution of specific variants:** p.Arg290His → Czech Roma (PMID 25066056). The recurrent c.691+1C>A was found in two unrelated **Japanese** individuals (PMID 31656175). p.Arg290Cys recurs across unrelated patients in at least three reports (PMIDs 35949226, 38520610, 40590478) and is a mutational hotspot rather than a founder allele. Otherwise variants are private.
- **Sex ratio:** CDG1AA — both reported patients were male siblings (2M:0F), a sample too small to inform a ratio; the disease is autosomal and no sex bias is expected. Dominant form — **26 female : 15 male** (ratio ≈0.58 M:F) in the largest series (PMID 40590478); whether this reflects true excess or ascertainment is not addressed.
- **Age distribution of affected individuals:** CDG1AA — infancy to early childhood (death at 29 months; alive at 4 years). Dominant form — **4 to 64 years** at last assessment (PMID 40590478), with reported index diagnoses from toddlerhood to age 41 and 59.

---

## 10. Diagnostics

### 10.1 Clinical tests

**Laboratory tests**

- **Serum transferrin isoelectric focusing / glycoform analysis — the standard CDG screen.** FCDGC: diagnosis *"usually begins with"* transferrin isoelectric focusing, which can show a *"type 1 CDG pattern."* **Critical caveat:** TIEF *"may be normal or inconclusive"* in autosomal dominant NUS1‑CDG. This is documented: patient P1 in PMID 33731878 had a *"normal serum transferrin test"*, and the authors state that *"normal serum transferrin profiles do not support biosynthetic glycosylation defects"*; the familial 6q22.1-deletion series of PMID 43147015 likewise reported **normal glycosylation profiles**. **A normal transferrin profile does not exclude NUS1 disease.** Note also that TIEF/transferrin glycoform analysis was **not reported** in the original CDG1AA paper (PMID 25066056) — the glycosylation defect there was established by other means (see below).
- **Cellular glycosylation assays (research-grade, on patient fibroblasts):** [2‑³H]‑mannose incorporation (reduced) and western-blot mobility of N‑glycoproteins — *"Both LAMP‑1 and ICAM‑1 were hypo-glycosylated in the patient fibroblasts"* (PMID 25066056). LAMP2 mobility showed **no significant shift** in heterozygote fibroblasts (PMID 33731878), reinforcing that the dominant form is biochemically "CDG-negative" by conventional assays.
- **cis‑prenyltransferase enzyme assay (research-grade):** <20% of control activity in CDG1AA fibroblasts (PMID 25066056) — the most direct functional confirmation available.
- **Lysosomal hydrolase activities:** reduced acid β‑glucosidase and β‑hexosaminidase in heterozygote fibroblasts (PMID 33731878) — a potential, unvalidated secondary marker.
- **Plasma cholesterol is normal** (PMID 25066056) and is *not* a useful test.

**Biomarkers**

- **Urinary and tissue dolichol isoform profile — the most promising disease-specific biomarker.** Zdrazilova L et al., *Clin Chim Acta* 2020;507:88–93 (PMID 32289257) measured the **Dol‑18/Dol‑19 ratio** by LC‑MS/MS in urine (75 controls, 6 CDG patients, 43 with suspected CDG) and in tissue (frontal cortex, liver, muscle, heart) from 2 NUS1-mutant patients: *"The ratio of Dol18/Dol19 was significantly higher in both urine and tissue samples from patients with mutation in the NUS1 gene in comparison to controls."* A control reference range was established, and the ratio correlates with age in controls. **Limitation:** the abstract gives no numeric values or cutoff, the NUS1 group is n = 2 (tissue only), and no comparison values for other CDG types were retrievable; the full text is paywalled. The precursor finding — *"altered dolichol profiles"* in serum and urine of all R290H carriers — is in PMID 25066056.
- **Filipin staining for lysosomal free cholesterol** on cultured fibroblasts: positive in CDG1AA (PMID 25066056) and in heterozygotes (PMID 33731878). This is the test that links NUS1 disease to the **Niemann-Pick C differential** and is a realistic, widely available cell-based assay.
- **Plasma NgBR (soluble protein biomarker) — investigational and weak.** Li L et al., *CNS Neurosci Ther* 2025;31(7):e70549 (PMID 40726114) reported plasma NgBR AUCs of **0.6832** (vs healthy controls), **0.6716** (vs MSA), and **0.6628** (vs PSP) in Parkinson disease, with associations to UPDRS III (p = 0.006) and cognitive impairment (p = 0.010). Separately, Liang H et al., *Front Neurosci* 2022;16:894454 (PMID 35958994) found serum soluble Nogo‑B lower in PD (AUC 0.801; 0.9534 combined with α‑synuclein). **These are PD-biomarker studies, not diagnostic tests for NUS1‑CDG**, and the AUCs for NgBR itself are modest.
- No FDA-qualified biomarker exists for this disease.

**Imaging studies**

- **Brain MRI** is the standard structural study. CDG1AA: *"severe cortical atrophy"* (HP:0002120) in proband II.4. Dominant form: MRI *"did not consistently demonstrate significant abnormalities"*, with cerebellar atrophy in 4/41 (PMID 40590478); *"usually normal or showed mild cerebellar atrophy"*, with corpus callosum thickening in one case (PMID 35949226); normal MRI in all 5 patients of PMID 41716732; subcortical parietal gliosis in one patient (PMID 33731878); bilateral perisylvian polymicrogyria plus periventricular white-matter change in the PMID 38712318 case; white-matter/myelination abnormality appears in the gene-level HPO set (HP:0012447). Williams et al. note imaging *"is normal or non-specific"* (PMID 38291835). **A normal MRI is the rule in the dominant form and must not be used to exclude the diagnosis.**
- **Spine radiography** for scoliosis assessment and surgical planning (scoliosis was surgically corrected at 15 in PMID 31656175).
- **DaTscan (dopamine transporter SPECT)** — performed in 5 cases of the PMID 40590478 series, relevant where parkinsonism is present; results not itemised in retrievable text.
- **Retinal imaging** — fundus examination, fundus autofluorescence (foveal hyperautofluorescence documented), and RPE assessment (PMID 25066056).

**Functional tests**

No pulmonary, cardiac, or exercise testing is indicated by the published phenotype. **Formal neuropsychological testing** is the operative functional assessment (FSIQ 32–74 in 7 tested patients, PMID 40590478; IQ 76 in P1 and IQ 35 in one patient of PMID 41716732). **Audiometry** is indicated given hearing impairment in CDG1AA and sensorineural hearing loss in 7.3% of the dominant cohort — and severe congenital sensorineural deafness in the polymicrogyria case (PMID 38712318). **Ophthalmologic/retinal functional testing (ERG)** is indicated given the retinal phenotype, though no ERG was reported in PMID 25066056.

**Electrophysiology — the highest-yield specialist investigation for the dominant form**

- **EEG:** abnormal in 3/3 of the OMIM:617831 annotation set (HP:0002353). PMID 41716732 found a **normal posterior dominant rhythm with excessive monomorphic theta in 4 of 5 patients** — proposed as a recognisable signature. PMID 35949226 described *"diffuse excessive fast activity."* PMID 31656175 documented 3‑Hz discharges attenuating on valproate plus levetiracetam. Hypsarrhythmia (HP:0002521) and multifocal slow activity (HP:0010844) appear in the gene-level HPO set.
- **EMG and cortico-muscular coherence / jerk-locked back-averaging** — essential to establish the **cortical origin** of myoclonus. Canafoglia et al. found cortico-muscular coherence peaking near **20 Hz** in 6q22.1-deletion patients, consistent with cortical myoclonus (PMID 36990055). Williams et al. state myoclonus *"is confirmed with neurophysiology, including EMG of facial muscles"* (PMID 38291835), and Riboldi et al. flag multifocal facial "mini-myoclonus" as *"an important clue for suspecting variants of this gene"* (PMID 35949226). Pollini et al. characterised **negative myoclonus** neurophysiologically in progressive myoclonus ataxia and tied it to falls and disability (PMID 38385661).

**Biopsy / pathology findings**

No diagnostic biopsy is established. The only human histopathology is **autopsy**: *"non-specific neuronal loss in brain cortex and cerebellum"* in proband II.3 (PMID 25066056). Skin biopsy for **fibroblast culture** is the key tissue procurement step enabling filipin staining, cis‑PTase assay, glycosylation assays, and dolichol measurement.

### 10.2 Genetic testing

**Recommended approach.** FCDGC: *"genetic testing is essential to confirm the diagnosis. This involves sequencing of the NUS1 gene through a blood or saliva test."* Given that (i) conventional CDG biochemistry can be normal, (ii) the phenotype is nonspecific and overlaps common epilepsy and movement-disorder syndromes, and (iii) both SNVs and CNVs cause disease, the evidence supports a **genome-first strategy**:

1. **Whole exome sequencing (WES)** — the discovery modality for CDG1AA itself: exome sequencing of both parents and both probands, filtered against an internal database of >250 exomes, Exome Variant Server and 1000 Genomes, left four candidates, three within the chromosome‑6 autozygous region (PMID 25066056). WES/trio-WES is also how most dominant cases were found (PMIDs 38520610 — 165 LGS trios; 32334381 — 34.4% yield in complex dystonia; 33798445 — 31% yield in unsolved PME).
2. **Whole genome sequencing (WGS)** — established NUS1 as a DEE gene: Hamdan FF et al., *Am J Hum Genet* 2017;101(5):664–685 (PMID 29100083) performed WGS in 197 unexplained DEE cases (molecular diagnosis in 63/197, 32%) and state: *"we were able to provide a causal link between DEE and the following genes: NTRK2, GABRB2, CLTC, DHDDS, NUS1, RAB11A, GABBR2, and SNAP25."* WGS additionally captures the 6q22.1 CNVs and deep intronic/splice alleles. **Reanalysis has incremental yield:** Fellner A et al., *Parkinsonism Relat Disord* 2024;124:107010 (PMID 38772265) raised diagnostic yield in dystonia from 11.7% to 18.9% on genome-sequencing reanalysis, with NUS1 variants among the new diagnoses.
3. **Chromosomal microarray (CMA)** — **mandatory in the diagnostic pathway**, because 7 of 38 variants in the largest series were whole-gene deletions (PMID 40590478) and multiple patients are explained by 6q22.1 microdeletions (PMIDs 24824130, 36990055, 39603047, 39780902, 43147015, 33437959). Williams et al. recommend diagnosis be expedited *"through chromosomal microarray and by including DHDDS/NUS1 in movement disorder gene panels"* (PMID 38291835).
4. **Gene panels** — NUS1 should be on epilepsy/DEE, progressive myoclonus epilepsy, CDG, and **movement disorder** panels. Current panel coverage is a documented gap: Riboldi et al. note that GTR listed **no US myoclonic epilepsy gene panel including NUS1** (PMID 35949226), and a 21-gene PME panel was negative in their patient before exome-based testing found the NUS1 variant. NUS1 is included in Genomics England PanelApp panel 467 and the Australian/VCGS "Congenital Disorders of Glycosylation" panel 68 (where it sits on the Red/low-evidence list for the biallelic CDG association).
5. **Single-gene NUS1 sequencing** — appropriate for targeted confirmation, familial cascade testing, or in a known founder population (Roma p.Arg290His).
6. **RNA/functional follow-up for splice variants** — needed to interpret the many canonical and near-canonical splice alleles. Demonstrated examples: c.691+1C>A creating a new donor with a 91‑bp exon‑3 deletion and partial NMD (PMID 31656175); a novel splice variant causing exon‑4 skipping with loss of 56 residues (PMID 37470039); c.792‑2A>G (PMIDs 38520610, 41716732).
7. **Parental testing** — essential, both for *de novo* confirmation (an ACMG PS2/PM6 criterion applied in PMIDs 35949226, 38712318) and for recurrence counselling. Note that parental testing was incomplete in 12/41 cases in PMID 40590478, and in several reports one parent was untestable (PMIDs 39603047, 41480149).
8. **Karyotyping, FISH, mitochondrial DNA testing, and repeat-expansion testing** are **not indicated** for NUS1 diagnosis. They appear only in differential-diagnostic workups (DRPLA repeat testing was appropriately performed and negative in PMID 35949226).

### 10.3 Omics-based diagnostics

- **RNA sequencing / transcriptomics:** not an established diagnostic for NUS1 disease; useful ad hoc for splice-variant validation (see above). No published RNA-seq diagnostic protocol.
- **Proteomics:** not diagnostic. Plasma NgBR immunoassay is investigational with modest AUC (PMID 40726114).
- **Metabolomics:** **the only omics modality with genuine diagnostic traction** — targeted dolichol-isoform LC‑MS/MS of urine (and tissue), i.e. the Dol‑18/Dol‑19 ratio (PMID 32289257). Pieters E, Jaeken J, Wilson MP, *Mol Genet Metab* 2025;146(1–2):109226 (PMID 40902550) review dolichol-pathway disorders and state the review *"discuss[es] the existing biomarkers for diagnosis"* — the abstract names none, and the full text is paywalled, so I cannot report its specific NUS1-CDG biomarker recommendations.
- **Epigenomics:** no episignature exists; not diagnostic.
- **Liquid biopsy:** not applicable.

### 10.4 Clinical criteria and differential diagnosis

**No standardised, published diagnostic criteria exist for NUS1-CDG.** Diagnosis is molecular. Supportive criteria in practice: (a) compatible phenotype, (b) type I transferrin pattern *where present*, (c) biallelic (CDG1AA) or heterozygous (MRD55) NUS1 variant, (d) optional functional confirmation (dolichol profile, filipin, cis‑PTase).

**Seizure syndromes to classify into (ILAE framework):** three of five patients in PMID 41716732 met ILAE criteria for **EMAtS (epilepsy with myoclonic-atonic seizures / Doose syndrome)**; two independent patients met criteria for **Lennox-Gastaut syndrome** (PMID 38520610); others fit **progressive myoclonus epilepsy**, **childhood absence epilepsy** (3 of 5 in the family of PMID 32485575), or **DEE** (HP:0200134).

**Differential diagnosis with distinguishing features:**

| Condition | Distinguishing features |
|---|---|
| **DHDDS-related disorder** (the partner subunit) | *"a remarkably similar phenotype of a movement disorder dominated by multifocal myoclonus"* — the two are clinically near-indistinguishable (PMID 38291835). Distinguish by genotype only. DHDDS also causes retinitis pigmentosa 59 (RP59) |
| **Niemann-Pick disease type C** | Filipin-positive cholesterol storage is shared; NPC2 is destabilised in NUS1 deficiency (PMIDs 25066056, 33731878). DHDDS patient cells show *"Niemann-Pick C-like Endolysosomal Dysfunction"* (PMID 40003936). Distinguish by NPC1/NPC2 genotype, oxysterol/lysosphingolipid biomarkers, organomegaly and vertical supranuclear gaze palsy |
| **PMM2-CDG and other type I CDGs** | Type I TIEF pattern shared; PMM2-CDG adds cerebellar hypoplasia, coagulopathy, protein-losing enteropathy, inverted nipples/fat pads, hepatopathy — none reported in CDG1AA |
| **Other progressive myoclonus epilepsies** (Unverricht-Lundborg, Lafora, MERRF, neuronal ceroid lipofuscinoses, sialidosis) | Among 84 unsolved PME cases, NUS1/DHDDS/ALG10 accounted for part of the 31% newly solved (PMID 33798445). Distinguish by genotype, skin/muscle biopsy, lactate, mtDNA |
| **DRPLA** | Myoclonus + ataxia + epilepsy + cognitive decline overlap; repeat testing was performed and negative in PMID 35949226 |
| **Dyssynergia cerebellaris myoclonica (Ramsay Hunt)** | Monfrini et al. reframed a NUS1 frameshift case as this entity — NUS1 is now a molecular cause (PMID 35472621) |
| **Essential tremor** | Tremor in 63.4% can mislead; NUS1 variants are **not** associated with ET (PMID 33184037). Distinguish by myoclonus on EMG, ataxia, cognitive involvement |
| **Early-onset / juvenile Parkinson disease** | Parkinsonism in 14.6%; childhood-onset parkinsonism reported (PMID 41684071). Levodopa response variable |
| **Complex dystonia syndromes** | Dystonia in 31.7%; NUS1 among the yield in exome-sequenced complex dystonia (PMID 32334381), and generalized dystonia can be the prominent feature (PMID 32959737) |
| **6q22.1 contiguous-gene deletion / acro-cardio-facial syndrome region** | CMA distinguishes; additional genes (SLC35F1 regulatory region) may contribute (PMIDs 24824130, 27038333) |
| **Bilateral perisylvian polymicrogyria (other causes: DDX23, SCN3A, TUBA1A, TUBB2B)** | PMID 38712318 |
| **Retinitis pigmentosa / inherited retinal disease** | Relevant to the CDG1AA retinal phenotype; DHDDS K42E causes RP59, and dolichol-pathway retinopathy spans DHDDS/NUS1/SRD5A3/DOLK (PMID 37440071) |

### 10.5 Screening

- **Newborn screening: not available and not technically feasible by current methods.** NUS1-CDG is not on any newborn screening panel; there is no mass-spectrometry-amenable primary analyte. Of note, transferrin-based CDG screening would be expected to miss the dominant form entirely.
- **Carrier screening:** no population carrier-screening programme exists. **A targeted argument can be made for p.Arg290His carrier screening in Roma populations** given the founder signal (2/255 carriers; PMID 25066056) — this would be a reasonable, evidence-based proposal but is not currently implemented anywhere I could retrieve.
- **Cascade screening:** indicated in families with a confirmed variant — for CDG1AA to identify carrier sibs/relatives for reproductive counselling; for the dominant form to identify affected relatives, since familial transmission occurs (PMIDs 40590478 case #4, 32485575, 43147015) and mildly affected carriers may be unrecognised.
- **Prenatal/preimplantation testing:** technically straightforward once the familial variant is known (see §13).

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

- **No survival curve, life table, or cohort mortality rate exists for either NUS1 disease.** FCDGC states only that *"The prognosis varies depending on the underlying genetic cause and the severity of clinical presentation."*
- **CDG1AA:** the entire mortality evidence is **1 death of 2 reported patients — proband II.3 died at 29 months**; proband II.4 was alive at 4 years at report (PMID 25066056). FCDGC characterises the recessive form as having *"high early mortality."* **This is a 1/2 case fatality in a sample of two and must not be converted into a percentage survival figure.**
- **Dominant form:** survival into adulthood is the norm — the Brooker series spans **ages 4 to 64 years** at last assessment (PMID 40590478), with individually reported patients at 59 (PMID 31656175), 41 (PMID 41480149), 35 and 28 (PMIDs 33731878, 35949226). **No disease-specific mortality data, and no evidence of substantially shortened lifespan, were retrieved for the dominant form.**
- **5-year/10-year survival rates, overall mortality rate, and disease-specific mortality rate: not available.** No registry, SEER-equivalent, GBD estimate, or national mortality statistic exists for this disease.

### 11.2 Morbidity and function

- **CDG1AA:** morbidity is profound and near-total — global developmental delay with regression, no independent mobility or communication, refractory epilepsy with recurrent status epilepticus, pseudobulbar palsy with dysphagia/aspiration risk, cortical visual impairment, hearing impairment, scoliosis, failure to thrive. Functional status corresponds to complete care dependence.
- **Dominant form:** morbidity is dominated by **myoclonus, ataxia, tremor and intellectual disability**. Function ranges widely: one patient *"finished high school and started college"* despite *"a mild learning disability"* with later *"decline over the years affecting her school career"* (PMID 35949226), while others have moderate–severe intellectual disability (IQ 35 in one case, PMID 41716732). FSIQ was 32–74 in the 7 tested patients of PMID 40590478. Gait: *"only very mild cerebellar signs"* and *"no significant gait impairment"* in one patient (PMID 35949226), versus progressive ataxia with falls in others. Negative myoclonus specifically predicts **more falls and higher motor disability** (PMID 38385661).
- **Quality-of-life measures:** **no EQ-5D, SF-36, PROMIS, or disease-specific QoL instrument has been applied to NUS1 disease.** This is a clear evidence gap. No ICF-coded disability data exist.

### 11.3 Disease course and complications

**Complications documented:**
- Status epilepticus, including non-convulsive status epilepticus (2/41 dominant form) — the principal acute risk
- Aspiration/feeding complications secondary to pseudobulbar palsy and dysphagia (HP:0011968 feeding difficulties, HP:0002020 gastroesophageal reflux)
- Failure to thrive and growth failure (CDG1AA); short stature (HP:0004322) at gene level
- Progressive scoliosis requiring surgical correction (PMID 31656175)
- Falls and injury from myoclonus/ataxia (PMID 38385661)
- Psychiatric complications: anxiety (29.3%), **psychosis** (PMIDs 39603047, 41480149), ADHD/impulsivity (HP:0007018, HP:0100710)
- Progressive visual loss (cortical and retinal) and hearing loss
- Later-emerging parkinsonism (14.6%)

**Recovery potential:** **none for the underlying disorder** — NUS1 deficiency is not reversible with any available treatment, and the structural and developmental damage (microcephaly, cortical atrophy, scoliosis, polymicrogyria) is fixed. Partial, symptom-level recovery *is* achievable: 42% of treated dominant-form patients achieved **complete seizure control** (PMID 40590478), and specific movement symptoms respond to specific drugs (see §12). In models, the lysosomal-cholesterol arm is **pharmacologically reversible** — cyclodextrin improved both storage and swimming behaviour in nus1 morphant zebrafish (PMID 33731878) — which is the single most encouraging result for future disease modification.

### 11.4 Prognostic factors and biomarkers

**Prognostic factors (observational, not validated):**
- **Allelic form / zygosity is the strongest prognostic determinant:** biallelic CDG1AA → severe multisystem disease with high early mortality; heterozygous → survival to adulthood with variable disability (FCDGC; PMIDs 25066056, 40590478).
- **Refractoriness of epilepsy:** refractory in CDG1AA versus *"no reports of treatment-refractory epilepsy"* in the dominant form (PMID 35949226) — seizure controllability tracks closely with outcome.
- **Early onset:** 14/41 with seizure onset ≤2 years and 18/41 with movement-disorder onset ≤2 years (PMID 40590478); earlier onset generally accompanies developmental delay and regression, though the series does not report a formal onset–severity correlation.
- **Course classification at baseline:** slowly progressive (48.8%) versus static (43.9%) (PMID 40590478); Landais et al. argue a NUS1 **deletion** specifically *"predicts a progressive clinical trajectory"* while noting the diagnosis *"does not lead to a change in treatment"* (PMID 39603047) — whereas PMID 33437959 documents a non-progressive deletion phenotype over 10+ years. **Genuine uncertainty here.**
- **Negative myoclonus** → more falls, higher motor disability (PMID 38385661).
- **Developmental regression** in language and motor function identifies a worse-trajectory subset (PMID 40590478).
- **Genotype does NOT predict phenotype:** *"There was no observed genotype–phenotype correlation"* (PMID 40590478), and missense variants show no domain clustering. Variant class therefore has **no established prognostic value** — a negative finding of direct clinical importance.

**Prognostic biomarkers:** **none validated.** Plasma NgBR associated with UPDRS III (p = 0.006) and cognitive impairment (p = 0.010) in NUS1-associated PD (PMID 40726114), but in the same study *"NUS1 variants show no impact on PD progression"* (UPDRS III 1.54 vs 1.27 points/year, p = 0.461 per the paper's progression analysis), and NUS1 carriers had earlier age at onset (median 48 vs 54, p < 0.001) and worse baseline motor scores (off-medication UPDRS III 26 vs 20, p < 0.001) without faster decline. No prognostic biomarker exists for CDG1AA.

---

## 12. Treatment

### 12.1 Overall treatment strategy

**There is no disease-modifying or curative therapy.** FCDGC: *"At present, no disease-specific treatment exists for NUS1-CDG. Management is supportive"* and multidisciplinary, *"focusing on symptom control and functional optimization."* Treatment is therefore organised around four symptom domains — **seizures, myoclonus, tremor/ataxia, parkinsonism** — plus developmental, orthopaedic, and sensory support. Relevant NCIT term: **NCIT:C15747** (Supportive Care).

### 12.2 Pharmacotherapy

**Antiseizure medications (NCIT:C264, Anticonvulsant Agent).** The best evidence is the Brooker series: effectiveness data available for 24 cases, of whom *"just under half (42%) had complete seizure control"* and *"only 3 cases (12%) had less than 25% improvement."* Drugs reported effective: **clobazam, clonazepam, ethosuximide, lamotrigine, levetiracetam, sultiame, topiramate, valproate**; carbamazepine and lacosamide helped focal seizures (PMID 40590478).

| Drug | Evidence in NUS1 disease | Ontology |
|---|---|---|
| **Levetiracetam** | *"patients responded to levetiracetam and/or valproic acid"*; effective in 4 of 5, monotherapy seizure control in 2 (PMID 41716732); also effective for myoclonus in ≥1 patient (PMID 40590478) | NCIT:C47581; CHEBI:6437 |
| **Valproate** | Seizure cessation on dose escalation (PMID 31656175); effective in the PMID 41716732 series; used with levetiracetam | NCIT:C29536; CHEBI:39867 |
| **Clonazepam** | Improved myoclonus in ≥1 patient and partially alleviated tremor in 2 (PMID 40590478); *"moderate benefit"* for myoclonus (PMID 35949226). **But** up to 12 mg/day failed to relieve myoclonus in one patient (PMID 31656175) | CHEBI:3756 |
| **Zonisamide** | Good seizure control with topiramate (PMID 35949226); improved myoclonus in ≥1 patient (PMID 40590478) | — |
| **Topiramate** | *"with good control of the seizures"* (PMID 35949226) | — |
| **Brivaracetam** | Improved myoclonus in ≥1 patient (PMID 40590478) | — |
| **Clobazam, ethosuximide, lamotrigine, sultiame** | Effective for seizures in ≥1 patient each (PMID 40590478) | — |
| **Carbamazepine, lacosamide** | Helped focal seizures (PMID 40590478) | — |
| **Oxcarbazepine** | Effective in a boy with a truncating NUS1 variant (Zhang P et al., *Front Pediatr* 2021;9:725231, PMID 34532305) | — |

**Movement-disorder pharmacotherapy.**
- **Propranolol** — partially alleviated tremor in 2 cases and improved myoclonus in ≥1 (PMID 40590478).
- **Baclofen** — *"Baclofen 50 mg markedly reduced myoclonus and slightly improved gait"* in a 59-year-old whose myoclonus had been refractory to clonazepam 12 mg/day (PMID 31656175); Riboldi et al. note baclofen helped myoclonus *"in two reports"* (PMID 35949226). **Baclofen deserves consideration for clonazepam-refractory NUS1 myoclonus.**
- **Carbidopa-levodopa** — trialled in 2 patients with parkinsonism; *"was effective in 1 of these cases"* (PMID 40590478). Levodopa response is therefore partial and unpredictable.
- **Alcohol** — myoclonus noted as alcohol-responsive in 4 cases (PMID 40590478). An observation, not a recommendation.
- **Antipsychotics** — quetiapine and lurasidone used for psychosis in one patient (PMID 41480149).

**Pharmacogenomics.** No NUS1-specific pharmacogenomic data, no PharmGKB/CPIC guideline, and no FDA PGx biomarker entry were retrieved. Standard ASM pharmacogenomic considerations (e.g. HLA alleles for carbamazepine/lamotrigine hypersensitivity, CYP2C9 for valproate/phenytoin) apply generically but are not NUS1-specific. **Mechanistic caution:** statins are theoretically contraindicated-adjacent, given lovastatin hypersensitivity of NgBR-deficient cells (PMID 25066056) — untested in humans, but worth flagging.

### 12.3 Advanced therapeutics

- **Gene therapy (NCIT:C15238):** none exists; no preclinical NUS1 gene-replacement or gene-editing programme was retrieved. Conceptually attractive for the dominant form (haploinsufficiency → dosage restoration), but constrained by the need for widespread CNS delivery and by the fact that structural brain damage is established prenatally.
- **Cell therapy:** none; no rationale published.
- **RNA-based therapies (ASO, siRNA, mRNA):** none for NUS1. For splice-altering alleles such as c.691+1C>A (which creates a cryptic donor; PMID 31656175) or the exon-4-skipping variant (PMID 37470039), splice-switching ASOs are a theoretically tractable, entirely unexplored avenue.
- **Targeted/substrate-pathway therapies — the most credible near-term class, all preclinical:**
  - **2-hydroxypropyl-β-cyclodextrin (CHEBI:749086)** — the strongest preclinical result: 2.5 mM at 4 and 6 dpf reduced filipin and Lamp1 storage and *"significantly improved"* swim distance, speed and swim events in nus1 morphant zebrafish (PMID 33731878). This repurposes an agent with existing clinical experience in Niemann-Pick C.
  - **Miglustat (CHEBI:50381)** — in **DHDDS** patient fibroblasts (the partner subunit), miglustat *"improves these disease-associated phenotypes"*, namely increased lysosomal volume, cholesterol and GM1 storage, and altered lysosomal Ca²⁺ handling (PMID 40003936). Dose and effect sizes are in the full text, which I could not retrieve. Directly extrapolable to NUS1 given the shared lesion, but untested in NUS1 cells or patients.
  - **FGF1 supplementation** — exogenous FGF1 rescued AKT signalling and reduced neuronal damage in NgBR-deficient PD models (PMID 40192836).
  - **Ferroptosis / LCN2–SLC22A17 inhibition** — inhibiting either reduced dopaminergic neuron loss and symptoms in microglial-NgBR-deficient mice (PMID 42934350).
  - **Acetazolamide (CHEBI:27690)** — reduced pentylenetetrazol seizure susceptibility in DhddsR37H+/− mice; the authors suggest possible value for DHDDS-CDG patients, explicitly untested in patients (PMID 42725623). Note that an acetazolamide trial in a different CDG (NCT04679389, PMM2-CDG ataxia, Mayo Clinic, Phases 2/3, 25 enrolled) was **TERMINATED for lack of funding**.
- **Immunotherapies:** not applicable.

### 12.4 Surgical and interventional

- **Scoliosis correction** — documented: surgical correction at age 15 in one patient (PMID 31656175). Spinal deformity is congenital and near-universal in CDG1AA, making orthopaedic surveillance from infancy essential. (Relevant intervention concept: spinal fusion; I did not retrieve a verified NCIT identifier for it and therefore do not assert one.)
- **Epilepsy surgery / VNS / DBS:** no reports retrieved for NUS1 disease. Given the generalized, cortically generated nature of the epilepsy and myoclonus, resective surgery is unlikely to be appropriate; neuromodulation remains unexplored.
- **Gastrostomy** — not reported, but implied by pseudobulbar palsy with feeding difficulty in CDG1AA.

### 12.5 Supportive and rehabilitative

Multidisciplinary supportive care is the standard of care (FCDGC):
- **Physical therapy (NCIT:C15302)** — for hypotonia, spasticity, ataxia, gait, falls prevention, contracture and scoliosis management
- **Occupational therapy (NCIT:C121351)** — for myoclonus-related fine-motor impairment and activities of daily living
- **Speech and language therapy** — for delayed speech and language development (HP:0000750, 4/6 in OMIM:617831) and dysarthria (31.7%); severe oral-motor/oral-sensory problems in the polymicrogyria case (PMID 38712318). *(No exact NCIT term for "speech therapy" could be retrieved; left unlabelled rather than guessed.)*
- **Nutritional support** — for failure to thrive, dysphagia, reflux
- **Hearing and vision rehabilitation** — amplification/audiologic support; low-vision services
- **Developmental and educational support**; **psychiatric care** for anxiety and psychosis

### 12.6 Experimental treatments and clinical trials

- **ClinicalTrials.gov contains no study indexed under the term "NUS1"** (API query returned zero studies, retrieved 2026‑12‑08). **There is no NUS1-specific interventional or observational trial.**
- **Relevant CDG-level studies retrieved:**
  - **NCT04199000** — "Clinical and Basic Investigations Into Congenital Disorders of Glycosylation", Icahn School of Medicine at Mount Sinai, PI Eva Morava‑Kozicz; RECRUITING; observational case-only natural history; estimated enrollment 500; 2019‑10‑08 to est. 2030‑07‑31; links to **FCDGC**; NIH grant U54NS115198‑01. **The appropriate enrollment pathway for a NUS1-CDG patient today.**
  - **NCT02955264** — "Using D-Galactose as a Food Supplement in Congenital Disorders of Glycosylation", Tulane University; COMPLETED (2014‑07 to 2018‑01); single-group interventional; 8 enrolled.
  - **NCT03560570** — "Study of Hemostasis in Patients With Congenital Disorder of Glycosylation" (CDG-Coag), AP‑HP; COMPLETED; observational; 57 enrolled.
  - **NCT06657859** — GLM101 open-label extension in PMM2-CDG; Glycomine; Phase 2; ENROLLING_BY_INVITATION; est. 90.
  - **NCT04679389** — Acetazolamide for ataxia in PMM2-CDG; Mayo Clinic; Phases 2/3; **TERMINATED** (lack of funding); 25 enrolled.
  - **NCT05754450** — AVTX-803 (L-fucose) extension in leukocyte adhesion deficiency II / SLC35C1-CDG; Phase 3; RECRUITING.
  - I could not verify, in the portion of the API response I read, any **epalrestat** or **N-acetylmannosamine (ManNAc)** CDG trial.
- **The single reported "targeted" therapeutic attempt in a NUS1 patient — metformin (CHEBI:6801)**, Sau C et al., *Front Genet* 2025;16:1665623 (PMID 41480149). A 41-year-old woman with c.248del p.(His83Profs\*22) and progressive myoclonic epilepsy with psychosis received **metformin 850 mg/day** (dose at 6 and 12 months per Table 1), started after genetic diagnosis, on a rationale of lysosomal/autophagy modulation that the authors themselves call speculative. **Outcome: psychiatric symptoms improved (hallucinations present pre-treatment, absent at 6 and 12 months); neurological signs stable or slightly worse; seizure freedom not achieved; no significant change in myoclonus or tremor; no adverse events.** The trial is uninterpretable because metformin was started alongside a switch from quetiapine to lurasidone and valproate was escalated from 600 to 900 mg/day — the authors state the metformin effect **cannot be determined**. The paper's title describes it as *"exploratory use."* **This should be recorded as a single uncontrolled n-of-1 with no attributable effect, not as evidence of efficacy.**

### 12.7 Treatment outcomes and adverse events

- **Response rates:** seizures — 42% complete control, 12% <25% improvement among 24 evaluable dominant-form cases (PMID 40590478); levetiracetam effective in 4/5 with monotherapy control in 2/5 (PMID 41716732); parkinsonism — levodopa effective in 1 of 2 trialled; tremor — propranolol and clonazepam each partially effective in 2 cases each (PMID 40590478). **In CDG1AA itself, epilepsy was refractory in both patients.**
- **Adverse events:** one of five patients **discontinued levetiracetam because of side effects** (PMID 41716732); no adverse events on metformin (PMID 41480149). No FAERS or systematic safety data specific to this population were retrieved; standard ASM toxicity profiles apply.

### 12.8 Personalized medicine

Genotype-guided treatment is **not currently possible**: *"There was no observed genotype–phenotype correlation"* (PMID 40590478), and Landais et al. state that for NUS1 deletion the diagnosis *"does not lead to a change in treatment"* (PMID 39603047). The genuine personalisation available today is **phenotype-guided** — matching drug to symptom domain (e.g. clonazepam/brivaracetam/zonisamide/levetiracetam/propranolol for myoclonus; baclofen for clonazepam-refractory myoclonus; propranolol or clonazepam for tremor; levodopa trial for parkinsonism; ethosuximide/valproate/lamotrigine for generalized seizures) and avoiding sodium-channel blockers where myoclonic/generalized seizures predominate (general epileptology principle; not NUS1-specific in the retrieved literature). **Combination therapy** is the norm: Riboldi et al. note *"Seizure control may require polypharmacy"* (PMID 35949226).

---

## 13. Prevention

### 13.1 Prevention levels

**Primary prevention (preventing disease occurrence).** Because CDG1AA is a germline monogenic disorder with no environmental contribution, primary prevention is **exclusively reproductive and genetic**:
- **Genetic counselling** with accurate recurrence risk: 25% per pregnancy for carrier couples (CDG1AA, autosomal recessive); for the dominant form, essentially *de novo* in most cases (28/41 confirmed *de novo*, PMID 40590478) giving low but non-zero recurrence risk — with the important caveats of possible **germline mosaicism** (PMID 41716732) and genuinely familial transmission (PMIDs 40590478 case #4, 32485575, 43147015), where risk is 50%.
- **Carrier testing** of at-risk relatives and reproductive partners once a familial variant is known.
- **Prenatal diagnosis** (CVS/amniocentesis with targeted variant testing) and **preimplantation genetic testing for monogenic disease (PGT-M)** — both technically straightforward for a known single-nucleotide or indel variant, and for CNVs by targeted array/breakpoint PCR. *(I retrieved no NUS1-specific ACMG/ACOG guidance; these are standard applications of general practice rather than disease-specific recommendations.)*
- **Population-targeted carrier screening** for p.Arg290His in Roma communities would be the one evidence-supported population-level primary prevention proposal (founder allele, 2/255 carriers; PMID 25066056). **No such programme exists.**
- There is **no vaccine, no risk-factor modification, and no behavioural intervention** that prevents this disease.

**Secondary prevention (early detection).** No newborn or population screening exists and none is currently feasible (§10.5). In practice, secondary prevention means **shortening diagnostic delay**, for which the retrieved literature makes concrete, actionable recommendations:
- *"we suggest that the NUS1 gene should be included in the genetic screening for myoclonus epilepsy as well as MEAID syndrome"* and *"NUS1 should be included in the genetic screening of undiagnosed forms of myoclonus, myoclonus-ataxia, and progressive myoclonus epilepsies"* (PMID 35949226) — written against the finding that no US myoclonic epilepsy panel then included NUS1.
- *"Recognition of their shared phenotype may expedite diagnosis through chromosomal microarray and by including DHDDS/NUS1 in movement disorder gene panels"* (PMID 38291835).
- Recognise the clinical signature: multifocal **facial** mini-myoclonus, action-exacerbated myoclonus, mild gait ataxia with disproportionately impaired tandem gait, normal or non-specific MRI, and excessive monomorphic theta on an otherwise normal EEG (PMIDs 35949226, 38291835, 41716732).
- **Cascade testing** within families to identify mildly affected relatives before complications accrue.
- Genome-sequencing **reanalysis** of previously undiagnosed cases, which demonstrably yields new NUS1 diagnoses (PMID 38772265).

**Tertiary prevention (preventing complications in affected individuals).** This is where most of the achievable benefit lies:
- **Aggressive seizure control** to prevent status epilepticus and its sequelae — the single highest-value intervention, with 42% achieving complete control (PMID 40590478)
- **Scoliosis surveillance and timely surgical correction** (PMID 31656175)
- **Swallowing assessment and aspiration prevention** in pseudobulbar palsy; nutritional surveillance for failure to thrive
- **Falls-risk assessment**, particularly where negative myoclonus is present (PMID 38385661)
- **Serial audiology and ophthalmology** (including retinal assessment) for early sensory rehabilitation
- **Psychiatric screening** for anxiety (29.3%) and psychosis
- **Developmental and educational intervention** from diagnosis
- Avoid, on mechanistic grounds, drugs that further suppress the mevalonate–isoprenoid pathway (statins) — inferred from PMID 25066056, not clinically validated

### 13.2 Immunization

**Not applicable** — no infectious etiology and no vaccine-preventable component. Routine childhood immunisation should follow standard schedules; no NUS1-specific contraindication was retrieved. (Fever is a seizure trigger in some patients — febrile seizures in 22% — which argues for standard antipyretic precautions, not for withholding vaccines.)

### 13.3 Risk stratification

Risk stratification operates at the family level: carrier couples (25% recurrence) versus parents of a *de novo* case (low recurrence, raised if germline mosaicism is suspected) versus an affected transmitting parent (50%). At the patient level, stratification for complication surveillance follows the phenotype: presence of scoliosis, pseudobulbar signs, negative myoclonus, or regression each flags a specific surveillance need. **No validated risk-prediction model or clinical calculator exists.**

### 13.4 Public health and environmental interventions

**Not applicable** — no sanitation, vector-control, pollution-reduction, or environmental-exposure intervention is relevant. The applicable public-health measures are **rare-disease infrastructure**: inclusion of NUS1 on diagnostic gene panels, access to CMA and genome sequencing, and enrolment in the CDG natural-history study (NCT04199000) and the FCDGC network.

### 13.5 Prophylaxis

No prophylactic medication or procedure exists. **Antiseizure medication is treatment of established epilepsy, not prophylaxis** — no evidence supports pre-symptomatic ASM in a genotype-positive, seizure-free NUS1 carrier, and no such study exists.

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and orthologous genes

Orthologs retrieved from the Alliance of Genome Resources (`/api/gene/HGNC:21042/orthologs`) — 9 stringent orthologs:

| Species | NCBITaxon | Gene symbol | Database ID |
|---|---|---|---|
| Human | **NCBITaxon:9606** (Homo sapiens) | NUS1 | HGNC:21042; NCBI Gene 116150 |
| Mouse | **NCBITaxon:10090** (Mus musculus) | Nus1 | **MGI:1196365**; NCBI Gene 52014 |
| Rat | — | Nus1 | **RGD:1307879** (note: the Alliance human-gene page cross-references RGD:1317328; this discrepancy was not resolvable) |
| Zebrafish | **NCBITaxon:7955** (Danio rerio) | nus1 | **ZFIN:ZDB-GENE-040718-48** |
| Fruit fly | **NCBITaxon:7227** (Drosophila melanogaster) | **Tango14** | FB:**FBgn0031312** |
| Nematode | **NCBITaxon:6239** (Caenorhabditis elegans) | **F37B12.3** (NUS‑1) | WB:WBGene00009505 |
| Budding yeast | **NCBITaxon:4932** (Saccharomyces cerevisiae) | **NUS1** | SGD:S000002352 |
| African clawed frog | — | nus1.S, nus1.L | Xenbase:XB-GENE-17333855, XB-GENE-6486910 |
| Western clawed frog | — | nus1 | Xenbase:XB-GENE-981164 |

Mouse Nus1 is at **Chr10:52,293,643–52,316,279 (GRCm39, + strand; 26.64 cM)**; synonyms 1600027K07Rik, D10Ertd438e, MGC:7199, NgBR. Zebrafish nus1 is on chromosome 20 (GRCz12tu); the gene was previously named NgBR. Additional cis-PT-complex orthologs characterised in non-model organisms: *Paramecium tetraurelia* **POC1**, NUS1-like, whose loss reduces glycoproteins (Onysk A et al., *FEBS J* 2026;293(6):1681–1707, PMID 40847593); and plant/fungal counterparts (*Cinnamomum kanehirae* NgBR-like proteins, PMID 37916302; *Arabidopsis* AtCPT1, which notably acts as a **homomer without an NgBR/NUS1 partner**, PMID 31370240; yeast Srt1, PMID 28978675).

### 14.2 Breed

**Not applicable.** No VBO-identifiable breed is affected; no naturally occurring NUS1 disease exists in any domestic animal (see below).

### 14.3 Natural disease in other species

**OMIA contains no NUS1-associated phene** — the query `omia.org/results/?search_type=advanced&gene_symbol=NUS1` returned *"No phene records found."* **There is no known naturally occurring NUS1 disease in companion animals, livestock, or wildlife**, and therefore **no veterinary relevance** and no spontaneous animal model. All animal disease models for NUS1 are engineered.

### 14.4 Comparative biology

**Evolutionary conservation of the mechanism is exceptionally strong and was central to proving pathogenicity.** Park et al. demonstrated cross-species functional interchangeability in a *S. cerevisiae* **triple-deletion strain (rer2Δ srt1Δ nus1Δ)** rescued by a *Giardia lamblia* cis-PTase plasmid and then complemented by heterologous subunit pairs: viable combinations included yeast **NUS1 + human hCIT**, NUS1 + *S. pombe* rer2, *S. pombe* nus1 + hCIT, and **human NgBR + hCIT** (PMID 25066056). Product chain length varied by subunit pairing — i.e. the NgBR-type subunit is a conserved determinant of processivity.

Critically, the disease residue is conserved in function if not identity: arginine or asparagine occupies the **fourth position from the C-terminus** across orthologs, and the equivalent substitutions abolished function in both yeasts — **yeast Nus1 N372H** (mimicking R290H) and ***S. pombe* Nus1 R255H** both lost function, whereas N372R altered only chain length, not IPP incorporation rate (PMID 25066056). The RXG motif is described as conserved across phyla (PMID 28842490).

**Comparative pathology — concordances and divergences:**

| Feature | Human | Mouse | Zebrafish | Drosophila | C. elegans | Yeast |
|---|---|---|---|---|---|---|
| Dolichol/glycosylation defect | ✔ | ✔ (MEFs) | — | — | ✔ | ✔ |
| Lysosomal cholesterol accumulation | ✔ | ✔ | ✔ | ✔ | ✔ (lysosomal collapse) | — |
| Dopaminergic neurodegeneration | ✔ (parkinsonism 14.6%) | ✔ (microglial cKO) | — | ✔ | — | — |
| Seizures/epilepsy | ✔ | — (in Nus1; ✔ in Dhdds R37H) | — | ✔ (seizure-like behaviour on knockdown) | — | — |
| Movement/locomotor impairment | ✔ | — | ✔ (hyperkinetic swimming) | ✔ (climbing deficit) | — | — |
| Hepatic steatosis / lipid disease | ✘ (not reported) | ✔ (liver cKO) | — | — | ✔ (systemic lipopenia) | — |
| Vascular/embryonic lethality | ✘ (hypomorphic allele) | ✔ (null, <E6.5) | — | — | — | ✔ (essential) |

The clearest **divergence**: complete murine null is embryonic-lethal before E6.5 with a vascular/angiogenic phenotype that has no human counterpart, because human CDG1AA is caused by a hypomorphic rather than null allele. Conversely, hepatic steatosis is a prominent conditional-mouse phenotype absent from the human record.

### 14.5 Transmission

**No zoonotic potential and no cross-species transmission** — this is a non-communicable germline genetic disorder. Not applicable.

---

## 15. Model Organisms

### 15.1 Model types and specific systems

**Mammalian — mouse (MGI:1196365).** Twenty alleles are catalogued: **7 targeted, 6 gene-trapped, 5 endonuclease-mediated, 1 chemically induced, 1 radiation-induced** (MGI). Named alleles appearing in phenotype annotations: **Nus1^tm1Wcsa** (MGI:5620526), **Nus1^tm1.1Wcsa** (MGI:5620527), **Nus1^tm1.1Qrm** (MGI:5911854), **Nus1^tm1.2Qrm** (MGI:6361026). Cre drivers used in reported genotypes: Tg(Cdh5-cre/ERT2)1Rha, Tg(Tek-cre)1Ywa, Tg(Tek-cre)12Flv, Tg(Alb-cre)21Mgn, Gt(ROSA)26Sor^(cre/ERT2)Tyj — i.e. **endothelial-, hepatocyte-, and tamoxifen-inducible global conditional** models exist. MGI's gene-page summary states: *"Mice homozygous for a knock-out allele die prior to E6.5."*

**Mouse phenotype annotations (MGI; 32 phenotypes across 4 alleles and 9 genetic backgrounds):**
- *Nus1^tm1.2Qrm homozygous (129P2×FVB/N), J:229464:* embryonic lethality between implantation and somite formation, complete penetrance (**MP:0011096**). Heterozygotes: abnormal vascular development (MP:0000259).
- *Nus1^tm1.1Wcsa homozygous (129S4/SvJae), J:215785:* embryonic lethality, complete penetrance (**MP:0011092**).
- *Nus1^tm1Wcsa/Nus1^tm1.1Wcsa cells, J:215785:* abnormal cell physiology (MP:0005621), **abnormal cellular cholesterol metabolism (MP:0003191)**, increased sensitivity to induced cell death (MP:0008943).
- *Endothelial conditional (Nus1^tm1.1Qrm with Tg(Cdh5-cre/ERT2) or Tg(Tek-cre)), J:229464/J:230506:* abnormal brain vasculature morphology (MP:0004950), abnormal vascular development (MP:0000259), abnormal vitelline vasculature (MP:0003229), decreased embryo size (MP:0001698), embryonic lethality during organogenesis (MP:0011098), hemorrhage (MP:0001914), subcutaneous edema (MP:0013848), increased vascular endothelial cell apoptosis (MP:0020321), decreased endothelial cell proliferation (MP:0012201), abnormal jugular lymph sac morphology (MP:0020830), abnormal placenta vasculature (MP:0003231), thin placenta labyrinth (MP:0011523), excessive folding of visceral yolk sac (MP:0011205), abnormal lung endothelial cell physiology (MP:0011131), decreased lung endothelial cell proliferation (MP:0011140), increased lung endothelial cell apoptosis (MP:0011141).
- *Tamoxifen-inducible global (Nus1^tm1.1Qrm; Gt(ROSA)26Sor^cre/ERT2), J:243753:* abnormal lipid homeostasis (MP:0002118), **hepatic steatosis (MP:0002628)**, increased liver triglyceride (MP:0009355) and free fatty acids (MP:0010359).
- *Hepatocyte conditional (Alb-cre), J:243753:* abnormal circulating cholesterol level (MP:0000180), decreased liver cholesterol (MP:0010026), increased circulating triglycerides (MP:0001552) and free fatty acids (MP:0001554), plus the lipid phenotypes above.

**IMPC:** Nus1 has been phenotyped in **0 of 24 physiological systems** with **0 significant phenotype calls**; the IMPC genotype-phenotype Solr query returned numFound 0. **No IMPC viability call is available.** (Note for curation: MGI:1917614 is *Fndc5*, not Nus1 — a readily made error.)

**Mouse models of the human diseases:** MGI's disease pages for **OMIM:617082** (DOID:0080553) and **OMIM:617831** (DOID:0080227) both show **Models (0)**. **There is no mouse model annotated as recapitulating either human NUS1 disease** — a significant gap. The closest existing neurological model is in the **partner gene**: **DhddsR37H+/−** mice, which have seizures, myoclonus, memory deficits, reduced density/maturity of cortical inhibitory interneurons, brain dolichol deficit, aberrant glycosylation of brain glycoproteins including synaptic proteins, and proteome/lipidome changes; acetazolamide *"reduces seizure susceptibility to pentylenetetrazol in DhddsR37H+/− mice"* (Da Silva A et al., *Brain* 2026, PMID 42725623; preprint bioRxiv PMID 40894730).

**Zebrafish (ZFIN:ZDB-GENE-040718-48).** ZFIN lists *"No data available"* for experimental models and records "6 figures from 2 publications" for phenotype; I could not confirm whether stable mutants or morpholinos are catalogued. The functional model in the literature is a **translation-blocking morpholino** (not CRISPR): 0.5 µM, *"consistently reducing steady-state levels ~50%"* from 1–6 dpf — deliberately modelling **haploinsufficiency**. Morphants *"spent 40% more time swimming at high velocity"* with ~25% *"swim[ming] in a circle around the periphery of the well"* on Zebrabox assay at 5–8 dpf, and showed filipin-positive cholesterol accumulation in hindbrain, spinal cord and motor neurons, all improved by 2.5 mM 2‑hydroxypropyl‑β‑cyclodextrin (PMID 33731878).

**Drosophila (Tango14, FBgn0031312).** A **CRISPR/Cas9 mutant** targeting the C-terminal enzyme-activity region shows reduced lifespan, locomotor defects, cholesterol accumulation in Malpighian tubules and brain (especially dopaminergic neurons) with multilamellar bodies on EM; knockdown causes age-dependent brain vacuolization, increased α-synuclein neurotoxicity, lower dopamine and fewer dopaminergic neurons (PMID 35695805). Independent knockdown reduced climbing, dopamine and DA neuron number (PMID 30348779). **Knockdown and knock-in flies show increased seizure-like behaviour** (PMID 38520610) — the only epilepsy-relevant NUS1 animal model.

**C. elegans (F37B12.3 / NUS-1, WBGene00009505).** Loss of the NUS-1/DHDDS-1 complex causes ER stress, lysosomal collapse and systemic lipopenia via impaired SCAP N-glycosylation; NUS-1 physically associates with the core OST complex; pathogenic mutations act through pocket-integrity disruption or catalytic impairment (PMID 42895853). **This is currently the most mechanistically informative whole-organism model of the glycosylation arm.**

**Yeast (*S. cerevisiae* NUS1, SGD:S000002352).** The **rer2Δ srt1Δ nus1Δ triple-deletion complementation system** is the definitive heterologous assay for cis-PT subunit function and for variant-effect testing; it established that NgBR-R290H and its yeast/*S. pombe* equivalents are loss-of-function, and revealed the DHDDS-K42E epistasis (PMID 25066056). *S. pombe* nus1 and rer2 serve as additional swap partners. Yeast Srt1-dependent long-chain polyprenol synthesis is required for spore-wall chitosan layer formation (PMID 28978675).

**Cellular and in vitro systems.**
- **Patient primary dermal fibroblasts** (CL:0000057) — the central human model: used for cis-PTase assay, [2-³H]mannose incorporation, LAMP-1/ICAM-1 glycosylation, filipin cholesterol staining, dolichol LC-MS, NgBR/NPC2 western blotting, and lysosomal hydrolase assays (PMIDs 25066056, 33731878). DHDDS patient fibroblasts extend this to lysosomal volume, GM1, and Ca²⁺ measurements with miglustat treatment (PMID 40003936).
- **NgBR inducible-knockout MEFs** — the key mechanistic mammalian cell model: free-cholesterol accumulation, ~83% reduced cis-PTase activity, reduced mannose incorporation, lovastatin hypersensitivity, UPR gene induction (*Bip*, *Chop*, *Chac*), with rescue by human NgBR lentivirus (PMID 25066056).
- **HEK293T knockdown** — UPR activation and apoptosis, rescued by wild-type but not R290C NUS1 (PMID 38520610).
- **HeLa overexpression** — used to exclude a dominant-negative mechanism (PMID 33731878).
- **Cos7 co-immunoprecipitation** — NgBR–hCIT complex assembly (PMID 25066056).
- **Purified recombinant heteromeric cis-PT** — enzymology of the RXG motif and subunit contributions to catalysis and substrate binding (PMID 28842490).
- **iPSC-derived neurons, organoids, and brain-on-chip models: none retrieved.** A notable gap, given that the human phenotype is overwhelmingly neurological.

**Induced (non-genetic) models.** The pharmacological comparator used alongside NUS1 models is **U18666A**, the NPC1 inhibitor employed as a positive control for filipin cholesterol staining (PMID 25066056). No surgical or environmental induced model exists.

### 15.2 Genetic model types available

Knockout (constitutive null, mouse — embryonic lethal), **conditional/floxed** (mouse, endothelial, hepatocyte, tamoxifen-inducible global), gene-trap (mouse, 6 alleles), **endonuclease-mediated/CRISPR** (mouse, 5 alleles; *Drosophila*), chemically induced and radiation-induced (mouse, 1 each), transgenic Cre drivers, **morpholino knockdown** (zebrafish), **RNAi knockdown** (fly, mammalian cells), **knock-in** (fly, PMID 38520610), and **heterologous complementation / humanised yeast** (the triple-deletion swap system). **Not available: a knock-in mouse carrying a patient NUS1 allele** (e.g. R290H or a truncating allele) — the single most valuable missing reagent.

### 15.3 Phenotype recapitulation

**What the models capture well:**
- The **biochemical core** — reduced cis-PT activity, dolichol deficiency, protein hypoglycosylation, UPR activation: captured in yeast, C. elegans, MEFs, and patient fibroblasts, with cross-species complementation proving the lesion is the enzymology.
- The **lysosomal cholesterol arm** — captured in patient fibroblasts, MEFs, fly, and zebrafish, and shown to be **pharmacologically reversible** (cyclodextrin; PMID 33731878), which is the strongest causal link from molecule to behaviour in the whole literature.
- **Dopaminergic vulnerability** — captured in fly (mutant and knockdown) and in microglial-conditional mouse (PMIDs 35695805, 30348779, 42934350).
- **Movement/locomotor abnormality** — captured in zebrafish (hyperkinetic swimming) and fly (climbing deficit).
- **Essentiality and the vascular/developmental requirement** — captured definitively in mouse.
- **Seizure-like behaviour** — captured only in *Drosophila* knockdown/knock-in (PMID 38520610), and in the paralogous Dhdds mouse.

**Model limitations — what is NOT captured:**
- **No model reproduces the human CDG1AA syndrome.** MGI annotates **zero** mouse models for OMIM:617082 or OMIM:617831.
- **The core human phenotypes are absent from mammalian models:** no mouse with epilepsy, myoclonus, ataxia, tremor, intellectual disability, scoliosis, microcephaly, or retinal degeneration from a Nus1 allele.
- **Allele mismatch.** Mouse nulls die before E6.5, so the mammalian loss-of-function model cannot address postnatal neurological disease; the human disease allele (hypomorphic R290H, or heterozygous LoF) has never been engineered in mouse.
- **Zebrafish data rest on morpholino knockdown**, with its known off-target and specificity caveats, not on a stable mutant.
- **Mouse conditional models interrogate liver and endothelium**, not brain — there is no neuron-, interneuron-, Purkinje-cell- or retina-specific Nus1 conditional in the retrieved annotations (the microglial work of PMID 42934350 is the sole CNS-directed conditional).
- **No model addresses scoliosis, retinal degeneration, or hearing loss.**
- **Invertebrate models cannot model cortical myoclonus, intellectual disability, or human cerebellar circuitry**, and C. elegans/Drosophila lipid and sterol biology differs substantially (flies are sterol auxotrophs).
- **No iPSC-neuron or organoid model** bridges the human genotype to human neuronal phenotype.
- Rao et al. explicitly identify the animal-model gap for the **retinopathy**, calling for models to clarify its mechanism (PMID 37440071).

### 15.4 Research applications

- **Variant interpretation at scale:** the yeast rer2Δ srt1Δ nus1Δ complementation system is a ready-made functional assay for the 338 NUS1 VUS in ClinVar — arguably the highest-value immediate application.
- **Enzymology and structure–function:** purified heteromeric cis-PT plus the nine deposited PDB structures (6W2L, 6Z1N, 7PAX, 7PAY, 7PB0, 7PB1, 9R08, 9R0E, 9R0K) enable RXG-motif and substrate-binding studies (PMID 28842490).
- **Therapeutic screening:** the zebrafish morphant swimming assay is a validated, quantitative, drug-responsive readout (cyclodextrin rescue; PMID 33731878) — a genuine screening platform. DHDDS patient fibroblasts provide a complementary cell-based lysosomal readout with a positive control compound (miglustat; PMID 40003936).
- **Mechanism dissection:** C. elegans for the glycosylation→SCAP/SREBP→lipid/lysosome axis; fly for dopaminergic degeneration and α-synuclein interaction; microglial-conditional mouse for the neuroimmune/ferroptosis arm.
- **Epileptogenesis:** currently best served by the DhddsR37H+/− mouse, with its interneuron deficit and acetazolamide responsiveness (PMID 42725623) — directly motivating an equivalent Nus1 knock-in mouse.
- **Vascular biology/angiogenesis:** the endothelial conditional mice (an application largely orthogonal to the human disease).

### 15.5 Model resources

- **MGI** — mouse gene **MGI:1196365**; allele and phenotype pages at informatics.jax.org (alleles: `/allele/summary?markerId=MGI:1196365`; phenotypes: `/marker/phenotypes/MGI:1196365`)
- **IMPC / mousephenotype.org** — `/data/genes/MGI:1196365` (no significant phenotypes recorded)
- **ZFIN** — zebrafish nus1, **ZDB-GENE-040718-48**
- **FlyBase** — *Tango14*, **FBgn0031312**
- **WormBase** — **WBGene00009505** (F37B12.3)
- **SGD** — **S000002352** (NUS1)
- **RGD** — rat Nus1, **RGD:1307879** (also Nus1-ps1 pseudogene RGD:41332271)
- **Xenbase** — XB-GENE-17333855 / XB-GENE-6486910 (X. laevis), XB-GENE-981164 (X. tropicalis)
- **Alliance of Genome Resources** — HGNC:21042 integrated ortholog/disease/phenotype view
- **OMIA** — searched; **no NUS1 record**
- Repositories (IMSR, EMMA, MMRRC, KOMP, EuMMCR) were not individually queried; the 20 MGI-catalogued alleles imply distributable lines exist, but **I did not verify availability or stock numbers for any specific line.**

---

## Evidence Source Classification and Key Gaps

**Evidence type by section.** Human clinical: §3 (both HPO annotation sets; PMIDs 25066056, 40590478, 41716732, 35949226, 31656175, 32485575, 38712318, and the deletion series), §10–12. Human genetic/population: §4, §9 (ClinVar, gnomAD, PMIDs 30348779, 33309333, 33193043, 31582230, 33184037). In vitro / patient-derived cells: §6 (PMIDs 25066056, 33731878, 38520610, 40003936). Model organism: §6, §14, §15 (PMIDs 25066056, 33731878, 35695805, 42895853, 42934350, 42725623, 40847593). Computational/ontological: all CURIEs, gnomAD constraint, pathway memberships.

**Principal evidence gaps that should be recorded with this entry:**
1. **CDG1AA rests on a single family (n = 2).** Genomics England PanelApp describes the biallelic association as provisional; the Australian PanelApp instance red-lists it. All CDG1AA "frequencies" are n/2.
2. **No prevalence or incidence estimate**, and **no NUS1-specific Orphanet clinical entity**.
3. **No ICD-10 or ICD-11 code** could be retrieved for this disease or for the CDG group.
4. **I could not fetch OMIM directly** (HTTP 403); OMIM clinical-synopsis content is represented here via HPO/MedGen/MONDO mirrors, and I could not verify whether OMIM 617082 carries the provisional "?" prefix.
5. **Williams LJ et al. 2024 (PMID 38291835) literature-review frequencies** across 98 reports could not be retrieved — the publisher blocks full-text XML and only the abstract was accessible, so no percentages from that review are reported here.
6. **The NUS1-only case count in Courage et al. 2021 (PMID 33798445)** cannot be determined: the abstract reports *"five heterozygous variants in NUS1 and DHDDS"* without splitting them.
7. **Zdrazilova et al. 2020 (PMID 32289257)** numeric Dol-18/Dol-19 values and cutoff are paywalled; only the direction of effect is reported here.
8. **Pieters/Jaeken/Wilson 2025 (PMID 40902550)** biomarker and therapy specifics are paywalled.
9. **Strict ClinVar pathogenic-only counts failed (HTTP 429)**; the 48/338 figures are NCBI text matches, not classification-field counts.
10. **gnomAD GRCh38 (v4) LoF constraint fields returned null**; the pLI 0.981 / LOEUF 0.247 values are from the GRCh37 (v2) query.
11. **No QoL instrument, no survival analysis, no mouse model of either human disease, no iPSC/organoid model, and no NUS1-specific clinical trial exist.**

---

## Sources

Primary literature (PubMed/PMC/Europe PMC via NCBI E-utilities and Europe PMC REST):
PMID 25066056 · 29100083 · 30348779 · 24824130 · 31656175 · 31582230 · 32289257 · 32334381 · 32485575 · 32542927 · 33184037 · 33193043 · 33309333 · 33437959 · 33731878 · 33798445 · 34532305 · 34635350 · 35472621 · 35695805 · 35949226 · 35958994 · 36990055 · 37440071 · 37470039 · 37916302 · 38291835 · 38385661 · 38520610 · 38655050 · 38712318 · 38772265 · 38844245 · 39603047 · 39780902 · 40003936 · 40192836 · 40590478 · 40726114 · 40847593 · 40894730 · 40902550 · 41022680 · 41480149 · 41684071 · 41716732 · 42725623 · 42895853 · 42934350 · 43147015 · 27038333 · 27402831 · 28484880 · 28842490 · 28978675 · 31370240 · 36362109 · 37249665 · 37366140 · 39772664 · 39934081 · 40438786

Databases and ontologies queried this session: [NCBI E-utilities (PubMed, PMC, ClinVar, MeSH, Gene)](https://eutils.ncbi.nlm.nih.gov/) · [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [HPO / JAX annotation API](https://ontology.jax.org/api/network/annotation/OMIM:617082) · [EBI OLS4 (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, ORDO)](https://www.ebi.ac.uk/ols4/) · [HGNC REST](https://rest.genenames.org/fetch/symbol/NUS1) · [UniProt Proteins API (Q96E22)](https://www.ebi.ac.uk/proteins/api/proteins/Q96E22) · [Ensembl REST (ENSG00000153989)](https://rest.ensembl.org/lookup/id/ENSG00000153989) · [gnomAD GraphQL API](https://gnomad.broadinstitute.org/api) · [Reactome Content Service](https://reactome.org/ContentService/data/mapping/UniProt/Q96E22/pathways?species=9606) · [KEGG REST (hsa:116150, hsa00900)](https://rest.kegg.jp/get/hsa:116150) · [MGI (MGI:1196365)](https://www.informatics.jax.org/marker/MGI:1196365) · [IMPC](https://www.mousephenotype.org/data/genes/MGI:1196365) · [ZFIN (ZDB-GENE-040718-48)](https://zfin.org/ZDB-GENE-040718-48) · [Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:21042/orthologs) · [RGD](https://rgd.mcw.edu/rgdweb/search/search.html?term=Nus1) · [OMIA](https://www.omia.org/results/?search_type=advanced&gene_symbol=NUS1) · [ClinicalTrials.gov API v2](https://clinicaltrials.gov/api/v2/studies?query.term=NUS1) · [MedGen C4310727](https://www.ncbi.nlm.nih.gov/medgen/C4310727) · [Disease Ontology DOID:0080553](https://disease-ontology.org/term/DOID:0080553) · [FCDGC — NUS1-CDG](https://fcdgc.rarediseasesnetwork.org/diseases-studied/nus1-congenital-disorder-glycosylation-nus1-cdg) · [RDCRN disease page](https://www.rarediseasesnetwork.org/diseases/681/nus1-congenital-disorder-of-glycosylation) · [Genomics England PanelApp NUS1](https://panelapp.genomicsengland.co.uk/panels/467/gene/NUS1) · [Australian PanelApp CDG panel](https://panelapp-aus.org/panels/68/gene/NUS1/) · [GeneCards NUS1](https://genecards.org/card/NUS1) · [LOVD disease 05462](https://databases.lovd.nl/shared/diseases/05462)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 88 |
| Resolved | 85 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 85 |
| On topic | 50 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:38385661` (6 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.seizure.2024.11.012` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s12035-024-04123-6` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42895853` (6 mentions) - The conserved NUS-1/DHDDS-1 complex links N-glycosylation to lipid and lysosomal homeostasis in C. elegans.
  - shared terms: disorder, loss

Weighed against this report's own most characteristic terms: `nus1`, `patient`, `disease`, `variant`, `seizure`, `cdg1aa`, `phenotype`, `myoclonus`, `epilepsy`, `gene`, `dominant`, `disorder`, `form`, `ataxia`, `ngbr`, `loss`, `tremor`, `control`, `abstract`, `dhdd`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 191 |
| Resolved | 130 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 58 |
| Terms whose name was checked | 60 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0200134` (2 mentions) - the report calls it "DEE"; HP calls it **Epileptic encephalopathy**
- `GO:0005764` (2 mentions) - the report calls it "lysosome", "lysosome**: the site of the secondary cholesterol/glycosphingolipid storage lesion and reduced hydrolase activity"; GO calls it **lysosome**
- `CL:0000121` (1 mention) - the report calls it "Purkinje cell — inferred from cerebellar atrophy and neuronal loss, not directly demonstrated"; CL calls it **Purkinje cell**
- `CL:0011005` (2 mentions) - the report calls it "GABAergic interneuron — demonstrated for the paralogous Dhdds mouse, PMID 42725623"; CL calls it **GABAergic interneuron**
- `CL:0000057` (3 mentions) - the report calls it "fibroblast — the principal patient-derived experimental cell type", "Fibroblasts", "Patient primary dermal fibroblasts"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002120` (3 mentions) - the report calls it "Cerebral cortical atrophy", "severe cortical atrophy"; HP calls it **Cerebral cortical atrophy**
- `GO:0038084` (3 mentions) - the report calls it "VEGF signaling pathway"; GO calls it **vascular endothelial growth factor signaling pathway**, and lists "VEGF-activated signaling pathway" among its other names
- `GO:0090050` (2 mentions) - the report calls it "positive regulation of angiogenesis-related processes, per UniProt"; GO calls it **positive regulation of cell migration involved in sprouting angiogenesis**
- `GO:1904423` (2 mentions) - the report calls it "dehydrodolichyl diphosphate synthase complex", "dehydrodolichyl diphosphate synthase complex**: the affected macromolecular assembly"; GO calls it **dehydrodolichyl diphosphate synthase complex**
- `GO:0005789` (2 mentions) - the report calls it "endoplasmic reticulum membrane", "endoplasmic reticulum membrane**: the primary site of the lesion"; GO calls it **endoplasmic reticulum membrane**
- `CL:0000129` (2 mentions) - the report calls it "microglial cell — PMID 42934350", "Microglia"; CL calls it **microglial cell**
- `CL:0000210` (2 mentions) - the report calls it "photoreceptor cell — inferred from retinal findings", "Photoreceptors / retinal pigment epithelium"; CL calls it **photoreceptor cell**
- `CHEBI:749086` (2 mentions) - the report calls it "2-hydroxypropyl-beta-cyclodextrin", "2-hydroxypropyl-β-cyclodextrin"; CHEBI calls it **2-hydroxypropyl-beta-cyclodextrin**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001511` - called "Intrauterine growth retardation", "intrauterine growth retardation"
- `HP:0002120` - called "Cerebral cortical atrophy", "severe cortical atrophy"
- `HGNC:20603` - called "DHDDS", "Partner gene:** **DHDDS"
- `GO:1904423` - called "dehydrodolichyl diphosphate synthase complex", "dehydrodolichyl diphosphate synthase complex**: the affected macromolecular assembly"
- `GO:0005789` - called "endoplasmic reticulum membrane", "endoplasmic reticulum membrane**: the primary site of the lesion"
- `GO:0005764` - called "lysosome", "lysosome**: the site of the secondary cholesterol/glycosphingolipid storage lesion and reduced hydrolase activity"
- `CL:0000700` - called "dopaminergic neuron", "Dopaminergic neurons"
- `CL:0000129` - called "microglial cell — PMID 42934350", "Microglia"
- `CL:0000210` - called "photoreceptor cell — inferred from retinal findings", "Photoreceptors / retinal pigment epithelium"
- `CL:0000057` - called "fibroblast — the principal patient-derived experimental cell type", "Fibroblasts", "Patient primary dermal fibroblasts"
- `CHEBI:749086` - called "2-hydroxypropyl-beta-cyclodextrin", "2-hydroxypropyl-β-cyclodextrin"
- `CHEBI:50381` - called "miglustat", "Miglustat"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:40590478` (2 mentions)
- `EXT_ID:38291835` (2 mentions)
- `EXT_ID:35949226` (2 mentions)
- `OMIM:617082` (7 mentions), reported as "congenital disorder of glycosylation, type IAA"
- `OMIM:617831` (9 mentions)
- `DOID:0080553` (6 mentions), reported as "congenital disorder of glycosylation Iaa"
- `GARD:0025031` (1 mention), reported as "GARD"
- `DOID:0080227` (2 mentions)
- `GARD:0016260` (1 mention)
- `ORPHA:500484` (1 mention)
- `ORPHA:442835` (2 mentions)
- `Orphanet:137` (1 mention)
- `DOID:5212` (1 mention)
- `MGC:7199` (2 mentions)
- `NCBIGene:116150` (1 mention)
- `NC_060930.1:118` (1 mention)
- `MP:0008943` (2 mentions)
- `MP:0011140` (2 mentions)
- `MP:0011141` (2 mentions)
- `MP:0012201` (2 mentions)
- `MP:0020321` (2 mentions)
- `MP:0002628` (2 mentions)
- `MP:0002118` (2 mentions)
- `MP:0009355` (2 mentions)
- `MP:0010359` (2 mentions)
- `MP:0010026` (2 mentions)
- `MP:0001552` (2 mentions)
- `MP:0001554` (2 mentions)
- `MP:0011131` (2 mentions)
- `MP:0004003` (1 mention)
- `ORPHA:137` (1 mention), reported as "none for NUS1"
- `MGI:1196365` (11 mentions)
- `RGD:1307879` (2 mentions)
- `RGD:1317328` (1 mention)
- `SGD:S000002352` (2 mentions), reported as "NUS1"
- `Chr10:52` (1 mention)
- `MGI:5620526` (1 mention), reported as "Nus1^tm1Wcsa"
- `MGI:5620527` (1 mention), reported as "Nus1^tm1.1Wcsa"
- `MGI:5911854` (1 mention), reported as "Nus1^tm1.1Qrm"
- `MGI:6361026` (1 mention), reported as "Nus1^tm1.2Qrm"
- `MP:0011096` (1 mention)
- `MP:0000259` (2 mentions)
- `MP:0011092` (1 mention)
- `MP:0005621` (1 mention)
- `MP:0003191` (1 mention)
- `MP:0004950` (1 mention)
- `MP:0003229` (1 mention)
- `MP:0001698` (1 mention)
- `MP:0011098` (1 mention)
- `MP:0001914` (1 mention)
- `MP:0013848` (1 mention)
- `MP:0020830` (1 mention)
- `MP:0003231` (1 mention)
- `MP:0011523` (1 mention)
- `MP:0011205` (1 mention)
- `MP:0000180` (1 mention)
- `MGI:1917614` (1 mention)
- `RGD:41332271` (1 mention)