---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-04T20:40:59.807964'
end_time: '2026-12-04T21:03:29.035499'
duration_seconds: 1349.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Plantar Fibromatosis
  mondo_id: MONDO:0004684
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Ledderhose's disease; Lederhose disease; plantar part of pes superficial
    Fibromatosis; superficial fibromatosis of plantar part of pes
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 6
  num_turns: 78
  total_cost_usd: 7.107513000000001
  session_id: 2a7b4873-06c1-4439-9ecf-077e19c3c747
  stop_reason: end_turn
  tool_calls: 77
  retrieval_calls: 77
  assistant_text_blocks: 5
citation_count: 71
reference_validation:
  total_references: 129
  verified: 128
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 44
  quotes_valid: 23
  quotes_unsupported: 21
  unsupported_quote_references:
  - PMID:29534260
  - DOI:10.1055/s-0044-100280
  - PMID:43119989
  - PMC:PMC13823765
  - PMID:21732829
  - PMID:37315093
  - DOI:10.1093/molbev/msad130
  - PMC:PMC10266526
  - DOI:10.1073/pnas.1301100110
  - PMID:41849311
  - DOI:10.1371/journal.pone.0343733
  - PMC:PMC10605618
  - PMID:30463366
  - PMID:11123783
  - DOI:10.1046/j.1525-1470.2000.01825.x
  - PMC:PMC11324007
  - PMID:30774465
  - PMC:PMC6367723
  quotes_not_checkable: 5
  relevance_assessed: 128
  on_topic: 61
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 25
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 3
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0004684
    reported_labels:
    - plantar fibromatosis
    - Taxonomy:** The disease as defined
    ontology_label: plantar fibromatosis
  - term_id: ORDO:199251
    reported_labels:
    - patients are often asymptomatic
    - rarely, toe contractures
    ontology_label: CC BY 4.0
  - term_id: MeSH:C537000
    reported_labels:
    - a supplementary concept record
    ontology_label: bevonium
  - term_id: DOID:8936
    reported_labels:
    - DOID
    ontology_label: plantar fascial fibromatosis
  - term_id: EFO:1000481
    reported_labels:
    - EFO
    ontology_label: obsolete_Plantar Fibromatosis
  labels_variant: 1
  obsolete_terms:
  - term_id: EFO:1000481
    ontology_label: obsolete_Plantar Fibromatosis
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0004684
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Plantar Fibromatosis
- **MONDO ID:** MONDO:0004684 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Ledderhose's disease; Lederhose disease; plantar part of pes superficial Fibromatosis; superficial fibromatosis of plantar part of pes
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Plantar Fibromatosis** covering all of the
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

I'll research plantar fibromatosis (Ledderhose disease) comprehensively. Let me start by loading the web tools.

I'll research this comprehensively, starting with identifiers and core disease information.

PubMed is blocking direct fetches. Let me use the Europe PMC API instead.

Europe PMC works well. Let me query it systematically.

# Plantar Fibromatosis (Ledderhose Disease) — MONDO:0004684

## Comprehensive Disease Characteristics Report

**Scope note / interpretation.** The template records this disease as **Category: Complex** with **no causal gene and no OMIM entry**, and my retrieval confirms that framing: **plantar fibromatosis has no Mendelian causal gene.** It is a multifactorial, polygenic fibroproliferative disorder of the plantar aponeurosis. The closest thing to "causal genes" in the retrieved literature are (a) **WNT7B**, the candidate gene at the only locus shown to colocalize between plantar fibromatosis and other fibroses in a genome-wide meta-analysis ([Bundgaard et al., *Nat Commun* 2026, PMID 43119989](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/)), and (b) **TNFAIP8** and **WWP2**, the two loci reaching genome-wide significance in the only dedicated GWAS of plantar fascial disorders ([Kim et al., *Int J Sports Med* 2018, PMID 29534260](https://doi.org/10.1055/s-0044-100280)). Much of the molecular literature comes from the sibling disease **Dupuytren contracture (palmar fibromatosis)**; wherever I rely on that, I say so explicitly, because the two diseases are *not* molecularly identical (notably in β-catenin immunoreactivity — see §4). Sections where retrieval returned little or nothing (epigenetics, metabolomics, animal models, prevention) are marked as such rather than filled from memory.

---

## 1. Disease Information

### Overview

Plantar fibromatosis is a rare, benign, locally infiltrative fibroproliferative disorder in which **myofibroblast-rich nodules develop within the plantar aponeurosis**, most often in its medial/central band. MONDO defines it as "*a superficial fibromatosis arising from soft tissue of the plantar regions. It is characterized by the presence of spindle-shaped fibroblasts, hypercellularity, and an infiltrative growth pattern*" ([OLS4 / MONDO:0004684](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0004684)).

Orphanet's definition adds clinical and histological detail: "*A rare, benign, superficial fibromatosis disease characterized by single or multiple, uni- or bilateral, slow-growing, round, firm nodules typically located on the medial portion of the plantar aponeurosis, with no calcification. Patients are often asymptomatic or may present with foot pain, difficulty to walk or stand and, rarely, toe contractures. Histopathology reveals dense fibrocellular tissue with parallel and nodular arrays of fibrocytes and fibrillar collagen with a distinctive cork-screw morphology and no atypia*" ([ORDO:199251 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http%3A%2F%2Fwww.orpha.net%2FORDO%2FOrphanet_199251)).

It belongs to the **superficial (fascial) fibromatoses**, alongside Dupuytren disease (palmar), Peyronie disease (penile), and knuckle pads — collectively often called the "superficial fibrosing disorders" or Dupuytren diathesis ([Stewart & Nascimento, *J Pathol Transl Med* 2021, PMID 34225446](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). Unlike deep (desmoid-type) fibromatosis, it does **not** metastasise and is not considered to carry malignant potential ([Tomac et al., *Clin Pract* 2023, PMID 37887082, PMC10605618](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). The eponym derives from Georg Ledderhose's 1894 description of a "Dupuytren-like disease of the foot."

### Key identifiers (all retrieved this session)

| Resource | Identifier | Source |
|---|---|---|
| **MONDO** | MONDO:0004684 — "plantar fibromatosis" | OLS4 |
| **Orphanet** | ORPHA:199251 — "Ledderhose disease" | ORDO via OLS4 |
| **OMIM** | **None** (no Mendelian entry; consistent with "not recorded") | — |
| **ICD-10** | **M72.2** (Plantar fascial fibromatosis) | ORDO xref |
| **ICD-11** | **FB51.Y**; ICD-11 Foundation ID 409482033 | ORDO xref; MONDO xref |
| **ICD-9** | 728.71 | MONDO xref |
| **MeSH** | **D000071380** "Fibromatosis, Plantar" (confirmed via NLM MeSH API); MONDO additionally xrefs supplementary concept MeSH:C537000 | [NLM MeSH lookup](https://id.nlm.nih.gov/mesh/lookup/descriptor?label=fibromatosis%20plantar&match=contains) |
| **SNOMED CT** | 13370002 | MONDO xref |
| **UMLS** | C0158360 | MONDO / ORDO xrefs |
| **NCIT** | **C4680** "Plantar Fibromatosis" (synonyms: Ledderhose Disease, Ledderhose's Disease) | OLS4 NCIT |
| **DOID** | DOID:8936 | MONDO xref |
| **EFO** | EFO:1000481 | MONDO xref |
| **MedGen** | 56385 | MONDO xref |
| **MedDRA** | 10035154 | MONDO / ORDO xrefs |
| **GARD** | 0006873 | MONDO xref |

> ⚠️ **Curation note:** MONDO xrefs MeSH:C537000 (a supplementary concept record) while Orphanet xrefs the MeSH *descriptor* D000071380. The NLM MeSH API confirms **D000071380 "Fibromatosis, Plantar"** is the live descriptor; the knowledge-base entry should carry D000071380 as primary.

### Synonyms and alternative names

Retrieved from MONDO and NCIT: *Ledderhose's disease*, *Lederhose disease* (common misspelling, retained as a MONDO synonym), *plantar part of pes superficial fibromatosis*, *superficial fibromatosis of plantar part of pes*, *plantar fascial fibromatosis* (ICD-10 wording), *Morbus Ledderhose* (German literature; e.g. [Veith et al., *Foot Ankle Int* 2013, PMID 24043350](https://doi.org/10.1177/1071100713505535)), *plantar fibroma*, *Dupuytren-like contracture of the foot*.

### Nature of the information source

**Mixed, and predominantly aggregated/case-series.** The evidence base comprises: (i) small surgical case series (typically 10–40 patients) for recurrence and staging; (ii) **one randomised controlled trial** (LedRad, n = 84, [PMID 37211283](https://doi.org/10.1016/j.radonc.2023.109718)); (iii) **two biobank/EHR-scale genetic datasets** ([Kim 2018](https://doi.org/10.1055/s-0044-100280); [Bundgaard 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/)); and (iv) **one large US administrative-claims/EHR study** providing the only modern population-level prevalence and treatment-pattern data ([Davis et al., *J Foot Ankle Surg* 2026, PMID 41519372](https://doi.org/10.1053/j.jfas.2026.01.004)). So individual-patient EHR-derived evidence exists but is recent and limited to the US.

---

## 2. Etiology

### Disease causal factors

**No single cause is established.** The 2023 up-to-date review states the etiology is "still not fully understood" ([Tomac 2023, PMID 37887082](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)); Veith et al. state flatly that "its origin is unknown" ([PMID 24043350](https://doi.org/10.1177/1071100713505535)); Stewart & Nascimento concur that the "etiology of both lesions is still uncertain" ([PMID 34225446](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). The working model is **a genetically predisposed fibroblast population responding abnormally to local mechanical/inflammatory stimuli, differentiating into persistent myofibroblasts that deposit excess type III collagen.**

### Genetic risk factors

**Common-variant susceptibility loci — plantar fibromatosis specific:**

- **TNFAIP8** (chr5) and **WWP2** (chr16). The only dedicated GWAS of plantar fascial disorders screened **21,624 cases and 80,879 controls** from the Research Program in Genes, Environment and Health: "*One indel (chr5:118704153:D) and one SNP (rs62051384) showed an association with plantar fascial disorders at genome-wide significance (p<5×10⁻⁸) with small effects (odds ratios = 0.93 and 1.07 per allele, respectively). The indel chr5:118704153:D is located within TNFAIP8 (encodes a protein induced by TNF alpha) and rs62051384 is located within WWP2 (which is involved in proteasomal degradation)*" ([Kim SK, Ioannidis JPA, Ahmed MA, Avins AL, Kleimeyer JP, Fredericson M, Dragoo JL, *Int J Sports Med* 2018, PMID 29534260](https://doi.org/10.1055/s-0044-100280)). **Caveat:** the phenotype pooled plantar fibromatosis with the far commoner plantar fasciitis, so attribution to fibromatosis specifically is uncertain.
- **WNT7B** (chr22). The 2026 cross-fibrosis meta-analysis (Copenhagen Hospital Biobank, Danish Blood Donor Study, UK Biobank, FinnGen, Million Veteran Program) analysed 18 fibrosis traits including plantar fibromatosis — noting it "*represents a trait for which no prior GWAS has been published*" — and reported: "*At the WNT7B locus, we found evidence for colocalization between Peyronie's disease, Dupuytren's contracture, plantar fibromatosis, and frozen shoulder*" ([Bundgaard JS et al., *Nat Commun* 2026;17(1), PMID 43119989, PMC13823765](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/)). The same study found a **genetic correlation r_g = 0.43 between plantar fibromatosis and frozen shoulder** — the second-strongest pairwise correlation among the 18 traits.

**Loci established in the sibling disease Dupuytren contracture** (plausible but not formally demonstrated for plantar disease, except WNT7B above):

- **Nine loci, six containing Wnt-pathway genes.** "*Six of these loci contain genes known to be involved in the Wnt-signaling pathway: WNT4, SFRP4, WNT2, RSPO2, SULF1, and WNT7B… aberrations in this pathway are key to the process of fibromatosis*" ([Dolmans GH et al., *N Engl J Med* 2011;365:307–317, PMID 21732829](https://doi.org/10.1056/NEJMoa1101029)).
- **EPDR1 / SFRP4 and Neandertal introgression.** "*We meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease. We show that 3 of the 61 loci harbor alleles of Neandertal origin, including the second and third most strongly associated ones (P = 6.4 × 10⁻¹³² and P = 9.2 × 10⁻⁶⁹, respectively). For the most strongly associated Neandertal variant, we identify EPDR1 as the causal gene*" ([Ågren R, Patil S, Zhou X, FinnGen, Sahlholm K, Pääbo S, Zeberg H, *Mol Biol Evol* 2023;40(6):msad130, PMID 37315093, PMC10266526](https://doi.org/10.1093/molbev/msad130)). Functional work links the EPDR1 intronic lead SNP to reduced secretion/extracellular accumulation of **SFRP4** in Dupuytren myofibroblasts.
- A 2024 systematic review of Dupuytren molecular genetics found "*nine variants across six genes from three distinct pathways*," mostly missense and mostly Wnt-related, and noted that "*all variants identified are in European/Caucasian subjects*" ([Aissvarya S, Ling KH, Arumugam M, Thilakavathy K, *EFORT Open Rev* 2024;9(8), PMID 39087497](https://doi.org/10.1530/EOR-23-0056)).

**Family history** is a recognised clinical risk/prognostic factor: in the Icelandic case-control study, plantar involvement in Dupuytren patients was associated with a family history of Dupuytren disease (**OR 3.1, 95% CI 1.1–8.5, P = 0.02**) ([Gudmundsson KG, Jónsson T, Arngrímsson R, *Foot Ankle Int* 2013, PMID 23386754](https://doi.org/10.1177/1071100713475352)). In the largest paediatric series, family history was positive in **44%** of evaluable cases ([Fetsch JF, Laskin WB, Miettinen M, *Am J Surg Pathol* 2005, PMID 16006806](https://doi.org/10.1097/01.pas.0000162761.57326.5c)).

### Environmental, lifestyle and iatrogenic risk factors

Compiled from the two most detailed reviews ([Tomac 2023, PMID 37887082](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young JR et al., *Orthop Res Rev* 2019, PMID 30774465, PMC6367723](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)) plus [Stewart & Nascimento 2021 (PMID 34225446)](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14):

| Factor | Direction | Evidence quality |
|---|---|---|
| **Age** (middle-aged/elderly; Caucasians especially >60 y) | ↑ | Consistent across reviews |
| **Repeated trauma / microtrauma to the sole** | ↑ | Association only |
| **Diabetes mellitus** | ↑ | Association only; no OR retrieved for plantar disease specifically |
| **Chronic alcohol use / liver disease** | ↑ | Association only |
| **Epilepsy and long-term anticonvulsants — especially phenobarbital** | ↑ (also ↑ post-op recurrence) | Association; cited as a recurrence risk factor |
| **Smoking** | ↑ | Association only |
| **Adhesive capsulitis (frozen shoulder)** | ↑ (co-occurrence) | Also genetically correlated, r_g = 0.43 ([Bundgaard 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/)) |
| **Dupuytren disease** | ↑ (strongest single clinical association — see §9) | OR 4.35 ([Gudmundsson 2013](https://doi.org/10.1177/1071100713475352)) |
| **Anti-TNFα therapy** | ↑ (reported to trigger accelerated nodule growth) | Case-level |
| **BRAF inhibitors (vemurafenib, in melanoma)** | ↑ | Case-level |
| **Female hormone therapy / oestrogen** | ↑ (reported to accelerate growth) | Case-level; mechanistically consistent with tamoxifen's proposed benefit |
| **Northern-European ancestry** | ↑ | By analogy to Dupuytren, where "people of African ancestry are rarely afflicted… up to ~30% of men over 60 years suffer from this condition in northern Europe" ([Ågren 2023](https://doi.org/10.1093/molbev/msad130)) |

**Preliminary/unvalidated signal:** a 2026 medRxiv preprint (Xu Z et al., DOI 10.64898/2026.10.27.26366575) reported that incretin receptor agonists increased serious fibro-capsular events including frozen shoulder (4.16) and Dupuytren's disease (3.58). **This is a non-peer-reviewed preprint and did not report plantar fibromatosis** — flagged only to signal an emerging question, not as established.

### Protective factors

**No genetic or environmental protective factor has been established for plantar fibromatosis.** The only directly relevant retrieved datum is that the **TNFAIP8 indel chr5:118704153:D carries OR 0.93 per allele**, i.e. the indel allele is nominally *protective* for plantar fascial disorders ([Kim 2018, PMID 29534260](https://doi.org/10.1055/s-0044-100280)). No gnomAD frequency, dietary, or lifestyle protective factor was retrievable. **This section is genuinely empty in the literature, not merely unsearched.**

### Gene–environment interactions

**No formal GxE study of plantar fibromatosis was retrievable.** The mechanistically motivated (but untested) hypothesis in the reviews is that Wnt-pathway risk genotypes lower the threshold at which **local mechanical loading of the plantar aponeurosis** and **TNF-driven inflammation** convert resident fibroblasts to persistent myofibroblasts — which would make the TNF-axis loci (**TNFAIP8**, and TNF itself in Dupuytren, [Verjee 2013, PMID 23431165](https://doi.org/10.1073/pnas.1301100110)) the natural candidates for interaction with inflammatory exposures. The reported association with **anti-TNFα therapy accelerating nodule growth** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)) is a pharmacological counterpart to this axis, and is paradoxical relative to the Dupuytren TNF model — an unresolved tension worth recording.

---

## 3. Phenotypes

### Core phenotype table

| Phenotype | Type | Onset | Severity | Progression | Frequency | Suggested HPO |
|---|---|---|---|---|---|---|
| **Plantar nodule(s)** in medial/central aponeurosis, 0.5–3.0 cm | Physical manifestation / sign | Adult (typically 30–60 y); paediatric form 2–12 y | Variable | Slowly progressive; may enlarge or plateau | **Defining — ~100%** | No dedicated HPO term exists; nearest retrieved: **HP:6001449** *Increased plantar fascia thickness* |
| **Foot/plantar pain** on weight-bearing | Symptom | Follows nodule by months–years | Mild → severe | Progressive; often the presenting complaint | Common but **not universal**; "patients are often asymptomatic" (ORDO:199251) | **HP:6001399** *Plantar pain* |
| **Difficulty walking / standing** | Functional sign | Adult | Moderate | Progressive | Common in symptomatic disease | — |
| **Toe (digital) flexion contracture** | Clinical sign | Late | Severe when present | Progressive | **Rare** — "rarely, toe contractures" (ORDO:199251); "usually not associated with contractures," the key distinction from palmar disease ([Stewart & Nascimento](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)) | **HP:0008112** *Plantar flexion contracture* |
| **Bilateral involvement** | Distribution | — | — | — | **~25%** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)); **36%** in a sonographic series ([Griffith 2002, PMID 12388493](https://doi.org/10.2214/ajr.179.5.1791167)) | — |
| **Multiple nodules (same foot)** | Distribution | — | — | — | **26%** ([Griffith 2002](https://doi.org/10.2214/ajr.179.5.1791167)) | — |
| **Concurrent Dupuytren contracture** | Associated manifestation | Adult | — | — | See §9 | **HP:0005679** *Dupuytren contracture* |
| **Knuckle pads** | Associated manifestation | Adult | Mild | Stable | Part of Dupuytren diathesis | **HP:0032541** *Knuckle pad* |
| **Skin / muscle adherence or invasion** | Sign (staging) | Late | Severe | Progressive | Defines Sammarco grade 3–4 | — |
| **Altered plantar pressure distribution** | Laboratory/biomechanical abnormality | With symptomatic disease | — | — | Demonstrated in 41 patients vs 41 controls | — |

> **Ontology gap to record:** HPO contains **no term for plantar fibromatosis or plantar fibroma**. Searches of the JAX HPO API for "fibromatosis" returned only HP:0000169 (gingival fibromatosis), HP:0025197 (inclusion body fibromatosis) and HP:6001034 (desmoid tumor); searches for "plantar" returned 23 terms, none denoting a plantar fibroma. **A new HPO term is warranted.**

### Phenotype characteristics in detail

**Age of onset.** Predominantly adult — middle-aged and elderly, with Caucasians most affected after age 60 ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). A Cureus review places the peak at **30–50 years** ([PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)). A distinct **paediatric/preadolescent form** exists: the largest series comprised **56 children aged 2–12 years (37 female, 19 male)** with lesions 0.5–2.5 cm in the plantar arch ([Fetsch 2005, PMID 16006806](https://doi.org/10.1097/01.pas.0000162761.57326.5c)); a case as young as **nine months** has been reported ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).

**Size.** Usually <3 cm long × 2 cm wide; **maximum reported 10.5 cm** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). MRI series mean lesion size **2.2 × 1.0 cm** ([Morrison 1994, PMID 7972835](https://doi.org/10.1148/radiology.193.3.7972835)).

**Severity and natural history.** Early stage produces local distension and regional pressure; late stage produces nodules and (rarely) contractures. Nodules become painful when they invade or compress nerves, muscles and tendons ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). Symptom duration can be very long — a 2026 case report documents a **15-year symptom history** before presentation ([Sevinç H et al., *Int J Rheum Dis* 2026, PMC13569952](https://pmc.ncbi.nlm.nih.gov/articles/PMC13569952/)).

**Behavioural / laboratory phenotypes.** **None.** There are no behavioural manifestations and no disease-specific laboratory abnormality — no blood, urine, enzyme or LOINC-codeable test is diagnostic (see §10).

### Quality-of-life impact

- **Objective gait abnormality.** A case-control pedobarography study of **41 patients with painful Ledderhose disease vs 41 controls** found "*a shift of pressure was found towards the proximal and distal foot regions, while offloading the midfoot regions*" during walking ([de Haan A et al., *Foot (Edinb)* 2023, PMID 36905795](https://doi.org/10.1016/j.foot.2023.101990)). Tomac et al. likewise describe decreased mean and maximum pressure at nodule sites, producing abnormal loading, injuries and imbalance.
- **Walking performance is treatment-responsive.** In the LedRad RCT, irradiated patients had "*a higher mean walking speed and step rate with barefoot speed walking (p = 0.02)*" ([PMID 37211283](https://doi.org/10.1016/j.radonc.2023.109718)).
- **Global QoL.** LedRad showed "*higher QoL scores in the radiotherapy group compared to the sham-radiotherapy group (p < 0.001)*". In the long-term cohort of 67 patients, QoL scores after radiotherapy were **comparable to Dutch general-population reference values** ([de Haan 2022, PMID 35101465](https://doi.org/10.1016/j.radonc.2022.01.031)).
- **Instruments used in this disease:** Numeric Rating Scale (NRS) for pain (LedRad primary endpoint); **Foot Function Index (FFI)** Pain subscale (primary endpoint of the Phase 2 and Phase 3 collagenase trials); SF-36, AOFAS-AH and FAAM in surgical comparisons; EQ-5D-derived QALYs in the economic evaluation ([de Haan 2023, PMID 37659664](https://doi.org/10.1016/j.radonc.2023.109890)).

---

## 4. Genetic / Molecular Information

### Causal genes

**None.** There is no Mendelian causal gene, no OMIM phenotype entry, and no gene–disease validity assertion retrievable for plantar fibromatosis. The disease is **polygenic/multifactorial**.

### Susceptibility variants

| Gene | HGNC symbol | Variant | Type | Effect | Source |
|---|---|---|---|---|---|
| **TNFAIP8** | TNFAIP8 | chr5:118704153:D | Indel | **OR 0.93/allele**, p<5×10⁻⁸ | [Kim 2018, PMID 29534260](https://doi.org/10.1055/s-0044-100280) |
| **WWP2** | WWP2 | rs62051384 | SNP (intragenic) | **OR 1.07/allele**, p<5×10⁻⁸ | [Kim 2018](https://doi.org/10.1055/s-0044-100280) |
| **WNT7B** | WNT7B | locus-level (lead variant not specified in retrieved text) | Common regulatory | Colocalizes across plantar fibromatosis, Dupuytren, Peyronie, frozen shoulder | [Bundgaard 2026, PMID 43119989](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/) |

**Variant classification:** These are **common risk alleles of small effect**, not ACMG/AMP-classifiable pathogenic variants. No plantar-fibromatosis variants were retrievable in ClinVar or ClinGen; the ACMG/AMP framework does not apply to this phenotype. **Allele frequencies in gnomAD were not retrieved in this session** and should be looked up at curation time for rs62051384 and the chr5 indel.

**Somatic vs germline.** The susceptibility variants are **germline**. Separately, the lesion itself carries **acquired somatic cytogenetic changes** (below). Notably, the disease has **no recurrent driver mutation** of the kind found in desmoid tumours.

**Functional consequences.** TNFAIP8 encodes a TNFα-induced anti-apoptotic protein; WWP2 is an E3 ubiquitin ligase involved in proteasomal degradation ([Kim 2018](https://doi.org/10.1055/s-0044-100280)). Both are plausibly gain-of-signal / altered-turnover rather than loss-of-function, but **no functional assay has been published for either variant in plantar tissue** — this is inference, not demonstration.

### Dupuytren-derived genetic architecture (adjacent evidence)

- **WNT4, SFRP4, WNT2, RSPO2, SULF1, WNT7B** across nine loci ([Dolmans 2011, PMID 21732829](https://doi.org/10.1056/NEJMoa1101029)).
- **61 genome-wide significant variants; EPDR1** identified as causal gene for the top Neandertal-introgressed locus, acting via reduced extracellular **SFRP4** accumulation in Dupuytren myofibroblasts ([Ågren 2023, PMID 37315093](https://doi.org/10.1093/molbev/msad130)).
- Functional support that Wnt loss-of-tone is upstream: **siRNA knockdown of WNT4 in normal skin fibroblasts produced a "Dupuytren-like" transcriptome** — "*downregulation of WNT4 in normal skin fibroblasts using siRNA led to 'DD-like' changes in the transcriptome*" ([O'Brien A et al., *Heliyon* 2024, PMID 39381224](https://doi.org/10.1016/j.heliyon.2024.e38016); data GEO **GSE269317**).

### Chromosomal abnormalities (somatic, in lesional tissue)

Superficial fibromatoses show a **near-diploid karyotype with recurrent low-level aneuploidy**. For plantar fibromatosis specifically ([Stewart & Nascimento 2021, PMID 34225446](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)):

- **Trisomy 7 or trisomy 8** — most common
- **Trisomy 14** — reported in some cases
- **t(2;7)(p13;p13)** — a single reported clonal balanced reciprocal translocation, as the sole abnormality ([Sawyer JR, Sammartino G, Gokden N, Nicholas RW, *Cancer Genet Cytogenet* 2005, PMID 15771907](https://doi.org/10.1016/j.cancergencyto.2004.07.002))
- Loss of Y chromosome may occur (described for palmar disease)

### Critically: the β-catenin distinction

Plantar fibromatosis "*does not contain somatic mutations of beta-catenin genes*", and "**mutations in APC and CTNNB1 are not detected in superficial fibromatoses**" — unlike desmoid-type (deep) fibromatosis, where CTNNB1 mutation and nuclear β-catenin staining occur in >80% of cases. Moreover, **by immunohistochemistry, aberrant nuclear β-catenin staining is common in *palmar* fibromatosis but is negative in *plantar* fibromatosis** ([Stewart & Nascimento 2021, PMID 34225446](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14); concordant with [DermNet NZ palmar/plantar fibromatosis pathology](https://dermnetnz.org/topics/palmar-fibromatosis-and-plantar-fibromatosis-pathology)). **This is the single most important molecular caveat for this entry**: Wnt-pathway *genetic* susceptibility is well supported, but Wnt/β-catenin *protein-level* activation is NOT demonstrated in plantar lesions the way it is in palmar lesions. Do not annotate nuclear β-catenin accumulation as a plantar disease feature.

### Modifier genes

**None identified.** No modifier-gene study of plantar fibromatosis was retrievable.

### Epigenetic information

**No plantar-fibromatosis-specific epigenetic data were retrievable.** A Europe PMC search combining "Dupuytren" with DNA methylation / microRNA / histone terms returned **239 hits but no indexed abstract with specific epigenetic data on Dupuytren disease itself**. The only relevant statement is a narrative review's assertion that "*epigenetic dysregulation*" acts to lock fibroblasts into a persistent myofibroblast phenotype ([Pirri C, *Int J Mol Sci* 2025, PMID 41516259](https://doi.org/10.3390/ijms27010382)) — a review claim, not primary data. **Flag this section as an evidence gap.**

---

## 5. Environmental Information

- **Environmental / occupational exposures:** Repeated mechanical trauma and microtrauma to the sole are the recurring candidate exposures ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)). In the sibling disease, occupational manual labour was an independent risk factor for new-onset Dupuytren (**OR 2.45**) ([Maroto-Rodríguez R et al., *Hand (NY)* 2026, PMID 40353515](https://doi.org/10.1177/15589447251339503)). **No toxin, radiation or pollutant has been implicated.** No CTD/TOXNET entry was retrieved.
- **Lifestyle factors:** alcohol use, smoking, and diabetes mellitus are consistently listed associations across reviews ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14); [Lyrtzis C et al., *Cureus* 2025, PMID 41409373](https://doi.org/10.7759/cureus.99349) — "*trauma, diabetes mellitus, liver disease, epilepsy, and chronic alcohol use*"). **No quantitative risk estimate (OR/RR) for any of these in plantar fibromatosis was retrievable** — explicitly confirmed by a dedicated search that returned no case-control study quantifying diabetes, alcohol, smoking or epilepsy prevalence in plantar fibromatosis populations.
- **Pharmacological exposures:** phenobarbital (also linked to higher post-operative recurrence), anti-TNFα agents, BRAF inhibitors (vemurafenib), and oestrogen-containing hormone therapy ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). CHEBI candidates: phenobarbital, vemurafenib, estradiol.
- **Infectious agents: Not applicable.** No bacterial, viral, fungal or parasitic agent has been implicated in plantar fibromatosis in any retrieved source.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

> **Step 1 — Genetic predisposition.** Inheritance of common risk alleles at Wnt-pathway and TNF/ubiquitin-axis loci (**WNT7B** colocalized across superficial fibromatoses [[Bundgaard 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/)]; **TNFAIP8**, **WWP2** [[Kim 2018](https://doi.org/10.1055/s-0044-100280)]; by analogy **WNT4/SFRP4/WNT2/RSPO2/SULF1** and **EPDR1→SFRP4** in Dupuytren [[Dolmans 2011](https://doi.org/10.1056/NEJMoa1101029); [Ågren 2023](https://doi.org/10.1093/molbev/msad130)]) **leads to** a resident plantar-aponeurosis fibroblast population with an altered Wnt set-point. *Demonstrated genetically; the plantar-tissue functional consequence is inferred.*
>
> **Step 2 — Local trigger.** Repetitive mechanical loading/microtrauma of the plantar aponeurosis — and in some patients a drug or metabolic exposure (phenobarbital, anti-TNFα, BRAF inhibitors, diabetes, alcohol) — **results in** local tissue injury and an inflammatory infiltrate. *Association-level in plantar disease; the inflammatory infiltrate itself is demonstrated in Dupuytren tissue, which contains "significant numbers of immune cells, including classically activated macrophages" and "high levels of proinflammatory cytokines" ([Verjee 2013, PMID 23431165](https://doi.org/10.1073/pnas.1301100110)).*
>
> **Step 3 — Cytokine-driven fibroblast activation.** Locally released **TNF**, **TGF-β1** and **bFGF** act on the predisposed fibroblasts. In Dupuytren, "*TNF, but not other cytokines, including IL-6 and IL-1β, promoted differentiation…into myofibroblasts*," and it does so "*via Wnt signaling*" ([Verjee 2013](https://doi.org/10.1073/pnas.1301100110)). **This causes** —
>
> **Step 4 — Fibroblast→myofibroblast transdifferentiation.** Fibroblasts acquire α-smooth-muscle-actin stress fibres and a contractile apparatus. This is **directly demonstrated in plantar tissue**: ultrastructural study of six total-fasciectomy specimens showed "*features suggestive of their fibroblastic origin*" and "*cytoskeleton and extracellular filamentous system*" allowing myofibroblasts "*to generate intracellular forces contributing to aponeurosis contraction*," concluding that "*these aspects are similar to those observed in Dupuytren's disease and seem to lend support to the theory that the two diseases are expressions of the same disorder*" ([de Palma L et al., *Foot Ankle Int* 1999, PMID 10229282](https://doi.org/10.1177/107110079902000408)). GO:0036446 *myofibroblast differentiation*; GO:1904762 *positive regulation of myofibroblast differentiation*.
>
> **Step 5 — Excess, abnormally turned-over extracellular matrix.** Myofibroblasts deposit **type III collagen** in excess, with neovascularization ([PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/); Dupuytren is "*associated with abnormal build-up of type III collagen*" [[Aissvarya 2024, PMID 39087497](https://doi.org/10.1530/EOR-23-0056)]). Two 2026 studies refine the mechanism in Dupuytren: tissue "*actively synthesized type I collagen, fibronectin, MMP2, MMP3, and TIMP2*" with TGF-β pathway implicated ([Cooper G et al., *J Pathol* 2026, PMID 41588641](https://doi.org/10.1002/path.70020)), including abnormal **type I collagen homotrimer** ([Williamson K et al., *JCI Insight* 2025, PMID 40337865](https://doi.org/10.1172/jci.insight.175188)); and plasma proteomics provided "*first evidence demonstrating Collagen I accumulation results from impaired degradation rather than increased synthesis*" ([Hummer B et al., *PLoS One* 2026, PMID 41849311](https://doi.org/10.1371/journal.pone.0343733)). **Note the branch:** synthesis-driven vs degradation-driven accumulation are actively contested. GO:0030198 *extracellular matrix organization*.
>
> **Step 6 — Nodule formation through three histological phases.** (a) **Proliferative** — minimal collagen, abundant fibroblasts, hypercellular; (b) **Active** — increased collagen, mature fibroblasts, nodule consolidation; (c) **Maturation/residual** — large collagen fibre bundles, hypocellular, variable chronic inflammation and haemosiderin. **All three phases can coexist simultaneously in one lesion**, and "*plantar lesions are hypercellular compared to palmar nodules*" ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). *Demonstrated.*
>
> **Step 7a (branch — mechanical) — Clinical manifestation via mass effect.** The nodule enlarges within the aponeurosis, **leading to** direct pressure on skin, adjacent muscle, tendon and the medial/lateral plantar nerves, which **results in** pain on weight-bearing and altered plantar pressure distribution ([de Haan 2023, PMID 36905795](https://doi.org/10.1016/j.foot.2023.101990)).
>
> **Step 7b (branch — contractile) — Clinical manifestation via contraction.** Myofibroblast-generated force on the aponeurosis **leads to** sclerosis and shrinkage of the fascia and, **rarely**, toe flexion contracture (ORDO:199251; [Classen & Hurst, *Ann Plast Surg* 1992, PMID 1622023](https://doi.org/10.1097/00000637-199205000-00013)). This branch is far less penetrant in the foot than in the hand — the key clinical divergence from Dupuytren.
>
> **Step 7c (branch — neural) — Pacinian corpuscle pathology.** In the involved sole, immunohistochemical study demonstrated "*a clear increase in the number (hyperplasia) of Pacinian corpuscles*," with "*significant decrease in corpuscular lamellae… increased interlamellar spaces*," abnormal structure "*generally without identifiable axons, and absence of inner core or intermediate layer*," plus vascular proliferation; the authors conclude "*the observed Pacinian corpuscles hyperplasia could be considered a diagnostic clue of plantar fibromatosis*" ([Feito J et al., *Diagnostics* 2022;12(7):1705, PMID 35885610, PMC9320595](https://doi.org/10.3390/diagnostics12071705)). *Single-case demonstration — plausible contributor to the pain phenotype, mechanistically unproven.*

### Checklist coverage within the above steps

- **Molecular pathways:** Wnt (canonical **GO:0060070** and non-canonical **GO:0035567**), **TGF-β/SMAD**, **TNF–NF-κB**, **PDGFRβ** (demonstrated positive by IHC in Dupuytren/Ledderhose lesions treated with sorafenib — [Schoenfeld JD et al., *Oncologist* 2022, PMID 35274715](https://doi.org/10.1093/oncolo/oyab050)), and **YAP/TAZ mechanotransduction** as a general fibrosis mechanism ("*ECM stiffness mechanoactivates YAP/TAZ, which promote profibrotic mediators*", [Noguchi S et al., *Int J Mol Sci* 2018, PMID 30463366](https://doi.org/10.3390/ijms19113674)).
- **Cellular processes:** myofibroblast differentiation and persistence (resistance to apoptosis — the rationale for steroid efficacy, which "*lowers fibroblast proliferation, intensifies apoptosis*" [[Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)]); chronic low-grade inflammation; neovascularization.
- **Protein dysfunction:** no misfolding/aggregation mechanism. The relevant lesions are **altered secretion** (SFRP4 in Dupuytren, [Ågren 2023](https://doi.org/10.1093/molbev/msad130)) and **abnormal collagen assembly** (type I homotrimer, [Williamson 2025](https://doi.org/10.1172/jci.insight.175188)).
- **Metabolic changes:** **none described.** No metabolomic or lipidomic study of plantar fibromatosis was retrievable (MetaboLights/HMDB not searched productively — this is a genuine gap).
- **Immune involvement:** innate/inflammatory, **not autoimmune and not immunodeficiency**. Classically activated macrophages and proinflammatory cytokines are documented in Dupuytren tissue ([Verjee 2013](https://doi.org/10.1073/pnas.1301100110)). A 2026 biomarker study found lower AT2R autoantibody levels in women with Dupuytren (7.61 ± 3.0 vs 13.5 ± 3.1 U/mL) with no male difference ([Osborne ND et al., *Plast Surg* 2026, PMID 40486928](https://doi.org/10.1177/22925503251344305)) — hypothesis-generating only.
- **Tissue damage:** **fibrosis** is the damage mechanism. No ischaemia, necrosis or oxidative-stress mechanism is established.
- **Biochemical abnormalities:** **none.** No enzyme deficiency, receptor defect or channelopathy.
- **Molecular profiling.** *Transcriptomics:* no plantar-fibromatosis dataset exists in GEO. Dupuytren datasets retrieved: **GSE269317** (WNT4 knockdown, RNA-seq, GPL24676), **GSE75152** (genome-wide expression, GPL6884), **GSE31356** (microarray, GPL96). *Proteomics:* **68 differentially abundant plasma proteins** from 6,995 aptamers in Dupuytren, yielding Diagnostic Proteomic Risk Scores with **76.5% and 70.6%** accuracy ([Hummer 2026, PMID 41849311](https://doi.org/10.1371/journal.pone.0343733)); tissue proteomics found 12 shared upregulated proteins between Dupuytren and relapsed clubfoot, with IHC confirming increased **α-SMA, TGF-β1, TGFBI, COL III, COL VI, COL XII** ([Novotny T et al., *Cells* 2026, PMID 42274571](https://doi.org/10.3390/cells15110977)). *Metabolomics, lipidomics, single-cell, spatial transcriptomics, CRISPR/RNAi screens:* **nothing retrievable for this disease.**

### Suggested ontology terms

| Type | Term | Rationale |
|---|---|---|
| GO:BP | **GO:0036446** myofibroblast differentiation | Core cellular event (de Palma 1999) |
| GO:BP | **GO:1904762** positive regulation of myofibroblast differentiation | TNF/TGF-β drive |
| GO:BP | **GO:0030198** extracellular matrix organization | Collagen deposition/remodelling |
| GO:BP | **GO:0060070** canonical Wnt signaling pathway | GWAS-implicated (use with the β-catenin caveat in §4) |
| GO:BP | **GO:0035567** non-canonical Wnt signaling pathway | WNT4/WNT7B candidates |
| CL | **CL:0000186** myofibroblast cell ("alpha-SMA-positive, CD34-negative, CD45-negative") | The effector cell |

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ/structure:** the **plantar aponeurosis (plantar fascia)** of the foot, specifically its **medial and central bands** ([Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). Lesions sit superficial-to-deep within the aponeurosis and typically "*blend with the adjacent plantar musculature*" ([Walker EA et al., *Sarcoma* 2012, PMID 22966216](https://doi.org/10.1155/2012/215810)).
- **Secondary involvement:** overlying **skin** (adherence in Sammarco grade 3–4), **intrinsic plantar musculature** (notably flexor digitorum brevis, which "*lies in the middle of the sole of the foot, immediately above the central part of the plantar aponeurosis*"), **flexor tendons**, and **medial and lateral plantar nerves** (branches of the tibial nerve) — nerve proximity is why surgical paraesthesia is a recognised complication and why Baxter's nerve (first branch of the lateral plantar nerve) is at risk during total fasciectomy ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). **Pacinian corpuscles** of the sole are hyperplastic and structurally abnormal ([Feito 2022, PMID 35885610](https://doi.org/10.3390/diagnostics12071705)).
- **Body systems:** **musculoskeletal / integumentary (fascial connective tissue)**. There is **no** cardiovascular, neurological (central), digestive, respiratory or endocrine organ involvement. The one documented distant-system consequence is **surgical**: patients with Ledderhose disease undergoing total knee arthroplasty have higher odds of arthrofibrosis (n = 50,716; 30-day OR 1.23, 90-day OR 1.24, 6-month OR 1.23, 1-year OR 1.23) ([Wang CX et al., *Knee* 2021, PMID 33640618](https://doi.org/10.1016/j.knee.2021.02.009)).

### Tissue and cell level

- **Tissue type:** dense regular **connective tissue** (aponeurosis/fascia); subcutaneous fat at the margins.
- **Cell populations:** **myofibroblasts (CL:0000186)** and fibroblasts — "*the proliferating cells are myofibroblasts rather than fibroblasts and thus will stain with smooth muscle markers*" ([DermNet NZ](https://dermnetnz.org/topics/palmar-fibromatosis-and-plantar-fibromatosis-pathology)). Plantar lesions additionally show a "*variable number of multinucleated giant cells found during the proliferative phase*" — a plantar-specific feature ([Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). Macrophages and other immune cells are present (demonstrated in Dupuytren).

### Subcellular level

Myofibroblast **cytoskeleton** (α-SMA stress fibres) and the **extracellular filamentous/fibronexus system** linking intracellular actin to the ECM — directly demonstrated by electron microscopy in plantar lesions ([de Palma 1999, PMID 10229282](https://doi.org/10.1177/107110079902000408)). The functional compartment is therefore the **actin cytoskeleton** and the **extracellular matrix**; no mitochondrial, lysosomal, ER or nuclear compartment defect is described. **I did not retrieve specific GO Cellular Component IDs in this session** — curators should add GO:CC terms for actin cytoskeleton and extracellular matrix directly from GO.

### Localization and lateralization

- **UBERON:** The most specific retrievable term is **UBERON:0006614 *aponeurosis*** ("a sheet of extracellular matrix"). **Important ontology gap: repeated OLS4 searches ("plantar aponeurosis", "plantar fascia", "deep fascia of foot") returned no dedicated UBERON term for the plantar aponeurosis.** By contrast, the palmar counterpart exists: **UBERON:4200041 *aponeurosis palmaris***. **A plantar aponeurosis UBERON term should be requested.** Adjacent retrievable terms for anchoring: **UBERON:0014380** flexor digitorum brevis muscle; **UBERON:1200141** medial process of tuberosity of calcaneus (principal origin of the plantar aponeurosis); **UBERON:1200123** lateral process of tuberosity of calcaneus; **UBERON:0008464** abductor hallucis muscle.
- **Lateralization:** **unilateral in ~75%, bilateral in ~25%** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)); sonographic series reported 36% bilateral ([Griffith 2002, PMID 12388493](https://doi.org/10.2214/ajr.179.5.1791167)). When bilateral, involvement is frequently **asymmetric**. Nodules are characteristically **medial**, distinguishing them from plantar fasciitis, which centres on the calcaneal attachment rather than the midfoot ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).

---

## 8. Temporal Development

### Onset

- **Typical age:** adult — middle-aged to elderly; one review gives a 30–50 year peak ([PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)), another emphasises Caucasians affected after 60 ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).
- **Paediatric form:** a distinct entity, ages 2–12 ([Fetsch 2005, PMID 16006806](https://doi.org/10.1097/01.pas.0000162761.57326.5c)); youngest reported 9 months. A specific subtype — "benign anteromedial plantar nodules of childhood" — presents as asymptomatic bilateral anteromedial heel nodules of cosmetic concern, and its recognition is advocated specifically "*to prevent unnecessary surgical intervention*" ([Jacob CI, Kumm RC, *Pediatr Dermatol* 2000, PMID 11123783](https://doi.org/10.1046/j.1525-1470.2000.01825.x)).
- **Onset pattern:** **insidious and chronic.** A painless slow-growing lump that only later becomes painful ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)). Not acute, not episodic.

### Staging — Sammarco & Mangone operative classification

The standard staging system, derived from 18 patients / 23 feet and shown to correlate with wound-healing complications and recurrence ([Sammarco GJ, Mangone PG, *Foot Ankle Int* 2000, PMID 10919621](https://doi.org/10.1177/107110070002100706); grades as summarised in [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)):

| Grade | Definition |
|---|---|
| **1** | Focal lesion, minimal area, no skin or muscle involvement |
| **2** | Multiple areas extending distally/proximally, no skin or muscle involvement |
| **3** | Multiple areas with skin **and/or** muscle involvement |
| **4** | Multiple areas with skin **and** muscle involvement |

In that series, **11 of 21 feet (52%) had delayed wound healing**, predominantly stage III–IV tumours, and post-operative radiographs showed decreased medial longitudinal arch height.

### Progression

- **Rate:** slow and variable. Nodules "gradual-growing" (ORDO/Tomac). Case reports document six-month ([Lyrtzis 2025, PMID 41409373](https://doi.org/10.7759/cureus.99349)) to **fifteen-year** ([PMC13569952](https://pmc.ncbi.nlm.nih.gov/articles/PMC13569952/)) histories before presentation.
- **Course pattern:** **chronic progressive**, not relapsing-remitting. Progression is to larger/more numerous nodules, skin and muscle adherence, and in a minority to toe contracture.
- **Duration:** **lifelong**. Even after treatment, "*recurrence is expected*" and "*nodules may grow or relapse regardless of treatment approach*" ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)).

### Remission patterns

- **Spontaneous remission: not documented.** I found no report of spontaneous regression in plantar fibromatosis. (The paediatric anteromedial nodule variant is managed expectantly, but the cited rationale is avoiding surgical harm rather than documented regression.)
- **Treatment-induced remission:** achievable and measurable. Radiotherapy gives **complete pain response in 41%** and partial in 37% at median 49 months ([de Haan 2022, PMID 35101465](https://doi.org/10.1016/j.radonc.2022.01.031)); corticosteroid injection and ESWT give durable symptomatic remission in series (§12). Note the distinction: **pain remission is far more attainable than nodule disappearance** — ESWT in particular "*does not change physical nodule size*" while relieving pain ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).
- **Critical window:** radiotherapy is described as "*most effective in early disease stages*" because it acts by reducing fibroblast proliferative activity via TGF-β disruption ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)) — implying a proliferative-phase therapeutic window. *This is a mechanistic inference from review literature, not a prospectively tested stratification.*

---

## 9. Inheritance and Population

### Epidemiology

| Metric | Value | Source |
|---|---|---|
| **Prevalence (US, 2021, age- and sex-adjusted)** | **57.03 per 100,000** | [Davis J et al., *J Foot Ankle Surg* 2026, PMID 41519372](https://doi.org/10.1053/j.jfas.2026.01.004) |
| **Prevalence (historical)** | **1.75 per 100,000** (Pickren); **1 per 100,000** (de Bree) | as reported in [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/) |
| **Surgical incidence (Netherlands)** | **1.2 operations per 100,000 citizens per year** | [de Bree E et al., *Am J Surg* 2004, PMID 14706583](https://doi.org/10.1016/j.amjsurg.2002.11.002) |
| **Rare-disease status** | Classified rare by NIH; <200,000 affected in the US | [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/) |

> ⚠️ **Major discrepancy to record.** The 2021 US claims-based prevalence (**57/100,000**) is **~30–57× the historical figures (1–1.75/100,000)**. These are not reconcilable as the same quantity: the older numbers derive from surgical/pathology series (effectively *treated* or *operated* prevalence), the new one from diagnosis codes in linked claims and medical records (*diagnosed* prevalence, including conservatively managed and incidentally found cases). **The knowledge base should carry 57.03/100,000 as the best modern diagnosed-prevalence estimate with this caveat attached, and not present 1/100,000 as current.**

### Inheritance pattern

- **Multifactorial / polygenic.** No Mendelian inheritance pattern, no OMIM entry. Orphanet does not assign a Mendelian inheritance mode.
- **Penetrance, expressivity, anticipation, germline mosaicism, consanguinity, carrier frequency: not applicable / not established.** These concepts do not apply to a common-variant polygenic trait and **no data of any of these kinds was retrievable** for plantar fibromatosis. Do not populate these fields.
- **Familial clustering is real but non-Mendelian:** positive family history in **44%** of evaluable paediatric cases ([Fetsch 2005](https://doi.org/10.1097/01.pas.0000162761.57326.5c)); family history of Dupuytren associated with plantar involvement at **OR 3.1 (95% CI 1.1–8.5, P = 0.02)** ([Gudmundsson 2013](https://doi.org/10.1177/1071100713475352)); family history is a recognised recurrence risk factor after surgery ([Aluisio FV, Mair SD, Hall RL, *Foot Ankle Int* 1996, PMID 8946181](https://doi.org/10.1177/107110079601701105)).
- **Founder effects:** none specific to plantar fibromatosis. The relevant population-genetic phenomenon in the disease family is **Neandertal introgression** driving regional differences in Dupuytren prevalence: "*Dupuytren's disease is an example of how admixture with Neandertals has shaped regional differences in disease prevalence*" ([Ågren 2023, PMID 37315093](https://doi.org/10.1093/molbev/msad130)).

### Association with other fibromatoses

| Association | Figure | Source |
|---|---|---|
| **Ledderhose in men with Dupuytren vs matched controls** | **15.2% (14/92) vs 3.9% (4/101); OR 4.35 (95% CI 1.3–16.7), P<0.01** | [Gudmundsson 2013, PMID 23386754](https://doi.org/10.1177/1071100713475352) |
| Dupuytren patients with finger contractures/needing surgery vs nodules only | **OR 6.1 (95% CI 1.8–27.1), P<0.001** for plantar nodules | [Gudmundsson 2013](https://doi.org/10.1177/1071100713475352) |
| Plantar fibromatosis appearing in Dupuytren patients | ~15% | [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/) |
| Concurrent plantar disease in palmar fibromatosis patients | ~10% | [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14) |
| Coexistence with Peyronie disease | **4%** | [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/) |
| Penile fibromatosis in palmar fibromatosis patients | 1–4% | [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14) |
| Genetic correlation with frozen shoulder | **r_g = 0.43** | [Bundgaard 2026, PMID 43119989](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/) |

### Demographics

- **Ancestry:** Caucasian/Northern European predominance; rare in people of African ancestry (established for Dupuytren, [Ågren 2023](https://doi.org/10.1093/molbev/msad130); asserted for plantar disease in [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).
- **Sex ratio — conflicting:**
  - Classical/review literature: **male predominance, men affected ~2× as often as women** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)); "males being more affected than females" ([Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)).
  - Modern US diagnosed cohort: of **620 incident cases, 392 (63.23%) were female** ([Davis 2026, PMID 41519372](https://doi.org/10.1053/j.jfas.2026.01.004)).
  - Paediatric series: **37 female / 19 male** (female-predominant) ([Fetsch 2005](https://doi.org/10.1097/01.pas.0000162761.57326.5c)).
  - **Interpretation for curation:** record the discrepancy rather than a single ratio. Surgical/pathology-ascertained series (historically male-skewed, possibly via referral for severe/operated disease) diverge from diagnosis-code-ascertained and paediatric series (female-skewed). Note also that **female sex with larger tumours is listed among recurrence risk factors** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).
- **Geographic distribution:** no endemic distribution. Higher burden tracks Northern European ancestry. No variant-specific geographic data for plantar fibromatosis was retrievable.

---

## 10. Diagnostics

### Diagnostic approach in brief

Diagnosis is **clinical, confirmed by imaging**; biopsy is reserved for atypical cases. "*Diagnosis relies primarily on clinical assessment with MRI and ultrasound confirmation*" ([Young 2019, PMID 30774465](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).

### Laboratory tests and biomarkers

**None.** There is **no blood, urine, enzyme or circulating biomarker test** for plantar fibromatosis in any retrieved source. The nearest development is in Dupuytren, where plasma proteomic risk scores built from 6,995 aptamers distinguished cases from controls with **76.5% and 70.6% accuracy** ([Hummer 2026, PMID 41849311](https://doi.org/10.1371/journal.pone.0343733)) — **not validated for, or tested in, plantar disease.** No LOINC code or FDA-qualified biomarker applies.

### Imaging

**Ultrasound — first-line** ("most cost-effective"; also permits simultaneous bilateral examination):

- Discrete **fusiform nodular thickening of the plantar fascia**; in 25 nodules across 19 feet in 14 patients: **76% hypoechoic, 64% well-defined, 80% lacked acoustic enhancement, 92% showed no intrinsic vascularity**; bilateral 36%, multiple 26%; no correlation between echogenicity/size/symptom duration and outcome ([Griffith JF et al., *AJR* 2002;179:1167–1172, PMID 12388493](https://doi.org/10.2214/ajr.179.5.1791167)).
- Tomac et al. add: nodules typically ~1 cm maximum, isoechoic with heterogeneous internal structure and thin hyperechoic septa; **no calcifications or fluid collections**; posterior acoustic enhancement in 20–65%; intrinsic vascularization in only 8%; **colour Doppler consistently negative** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).
- **"Comb sign"** — alternating linear bands of hypo- and isoechogenicity relative to the plantar fascia — reported in **51%** of cases (Cohen et al. 2018, *J Ultrasound Med*, as cited in [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)). *Note: a dedicated Europe PMC search did not surface the primary "comb sign" paper directly; cite via the review until the primary source is verified.*
- Normal plantar aponeurosis for comparison: uniform echogenic fibres on a hypoechoic-to-anechoic background.

**MRI — second-line, for deep extension and aggressive/advanced disease:**

- In 16 patients (19 feet) with 27 lesions, **mean 2.2 × 1.0 cm**, with **infiltrative upper margins**, **15% extending deep to the aponeurosis**, **92% signal heterogeneity**; predominantly **isointense to minimally hyperintense on T1**; **variable contrast enhancement in 60%**; authors concluded plantar fibromatosis has a "*characteristic location and appearance on MR images*" ([Morrison WB, Schweitzer ME, Wapner KL, Lackman RD, *Radiology* 1994;193:841–845, PMID 7972835](https://doi.org/10.1148/radiology.193.3.7972835)).
- Signal convention: **low on T1, low-to-intermediate on T2**; aggressive/cellular nodules may be **hyperintense on T2** (high cellular matrix); gadolinium aids detection of small nodules ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Draghi F et al., *Insights Imaging* 2017, PMID 27957702](https://doi.org/10.1007/s13244-016-0533-2) — "*Plantar fibromatosis appears as well-demarcated, nodular thickenings that are iso-hypoechoic on ultrasound and show low-signal intensity on MRI*").
- **"Fascial tail sign"** — linear tails of extension along the aponeurosis — is frequent and characteristic ([Walker EA et al., *Sarcoma* 2012, PMID 22966216](https://doi.org/10.1155/2012/215810)).

**Plain radiography:** used only to exclude bone pathology; not diagnostic ([PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)).

**Functional / electrophysiological testing:** **not applicable.** No EMG, nerve conduction, EEG or ECG role. The one quantitative functional test with published disease data is **pedobarography**, used as a research outcome rather than a diagnostic ([de Haan 2023, PMID 36905795](https://doi.org/10.1016/j.foot.2023.101990)).

### Biopsy / histopathology

Gross: small nodules or nodular masses associated with the aponeurosis and subcutaneous fat, **grey to yellow to white** depending on collagen content.

Microscopy: uniform, plump **spindle cells (myofibroblasts and fibroblasts) with bland nuclei and indistinct nucleoli**, "*usually with a 'bluer' appearance than the surrounding aponeurotic tissue*"; variable collagen by lesion age; **proliferative phase** hypercellular with moderate collagen and elongated vessels; **residual phase** dense collagen, hypocellular, with chronic inflammation and haemosiderin; **nuclear atypia and mitotic activity absent**; no infiltration beyond the subcutis ([Stewart & Nascimento 2021, PMID 34225446](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)). Plantar-specific: **multinucleated giant cells** in the proliferative phase. Orphanet adds the "*distinctive cork-screw morphology*" of fibrillar collagen. In children, mitoses averaged **3.4 per 25 HPF** — notable because mitotic activity in a paediatric lesion should not prompt a malignant diagnosis ([Fetsch 2005](https://doi.org/10.1097/01.pas.0000162761.57326.5c)).

**Immunohistochemistry:**

| Marker | Plantar fibromatosis |
|---|---|
| Vimentin | **Positive (uniform)** |
| Muscle-specific actin / SMA | **Variable positive** (myofibroblastic) |
| Desmin | Infrequently positive |
| **β-catenin (nuclear)** | **Negative** — in contrast to palmar fibromatosis, where aberrant nuclear staining is common, and desmoid fibromatosis, where it is positive in >80% |
| Keratins, CD34, EMA, S-100 | **Negative** |

(all from [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14))

**PDGFRβ** positivity has been demonstrated by IHC in Dupuytren/Ledderhose lesions, providing the rationale for sorafenib ([Schoenfeld 2022, PMID 35274715](https://doi.org/10.1093/oncolo/oyab050)).

### Genetic testing

**Not indicated and not available for clinical use.** There is no Mendelian gene, no gene panel, no GTR-listed test, and no role for WGS, WES, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing or repeat-expansion testing in the clinical diagnosis of plantar fibromatosis. The cytogenetic findings (trisomy 7/8/14; t(2;7)) are **research-level observations on lesional tissue**, not diagnostic criteria. The ancillary molecular tests that do have a role are **exclusionary**: FISH for **SS18** rearrangement to exclude synovial sarcoma; **S-100/SOX-10/H3K27me3** to exclude MPNST; **SMARCB1** loss to exclude epithelioid sarcoma ([Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)).

### Omics-based diagnostics

**None in clinical use.** No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for this disease.

### Clinical criteria and differential diagnosis

There is **no formal society diagnostic criterion set** (no DSM/ICD operational criteria beyond the ICD code itself). Diagnosis rests on the triad of medial/central plantar nodule + characteristic ultrasound + exclusion of mimics.

| Differential | Distinguishing features |
|---|---|
| **Plantar fasciitis** | Thickening at the **calcaneal attachment**, not midfoot; Doppler hyperaemia; perifascial collections ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Draghi 2017](https://doi.org/10.1007/s13244-016-0533-2)) |
| **Nodular fasciitis** | Young adults; benign reactive proliferation; rapid growth |
| **Desmoid-type (deep) fibromatosis** | Infiltrates skeletal muscle, >3 cm, **nuclear β-catenin positive in >80%**, CTNNB1/APC mutations |
| **Calcifying aponeurotic fibroma** | Palisading epithelioid fibroblasts around cartilage with spotty calcification |
| **Low-grade fibromyxoid sarcoma** | Young/middle-aged; aggressive behaviour |
| **Synovial sarcoma / MPNST / epithelioid sarcoma** | Cytologic atypia; SS18 FISH, S-100/SOX-10/H3K27me3, cytokeratin/CD34 + SMARCB1 loss respectively |
| **Neurofibroma** | Spindle cells with wavy/sinusoidal nuclei; S-100 positive |
| **Rhabdomyosarcoma** | Aggressive presentation, paediatric |
| **Chronic aponeurotic rupture** | Trauma history; fibre discontinuity on US/MRI |
| **Foreign body reaction** | Hyperechoic on US; hypointense T1 / hyperintense T2 |
| **Calcaneal stress fracture** | Positive squeeze test |
| **Tarsal tunnel syndrome** | Pain/numbness on tibial nerve percussion |
| **Plantar xanthoma, melanoma, Kaposi sarcoma** | Listed as clinical mimics |

(compiled from [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/), [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14), [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/), [Draghi 2017](https://doi.org/10.1007/s13244-016-0533-2))

### Screening

**No screening programme exists and none is recommended.** There is no newborn screening, no carrier screening (no Mendelian gene to screen), and no cascade testing. The only clinically sensible, evidence-supported practice is **targeted examination of the feet in patients with Dupuytren disease** — justified by the 15.2% vs 3.9% prevalence differential and OR 4.35 ([Gudmundsson 2013, PMID 23386754](https://doi.org/10.1177/1071100713475352)), and particularly in those with finger contractures or prior Dupuytren surgery (OR 6.1). *This is my clinical inference from the data, not a published guideline recommendation.*

---

## 11. Outcome / Prognosis

### Survival and mortality

**Plantar fibromatosis is not fatal.** There is **no disease-specific mortality, no reduction in life expectancy, and no survival statistic** — the disease is benign and non-metastasising, and "*there is no evidence that links plantar fibromatosis to a possible malignant transformation*" ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). A single case of squamous cell carcinoma (Motolese et al.) is reported in the review as an isolated, unexplained event. SEER/GBD/CDC mortality fields should be left **not applicable**.

### Morbidity and function

Morbidity is **pain- and mobility-driven**: pain interferes with running, standing and walking; abnormal plantar pressure distribution causes secondary injuries and imbalance ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [de Haan 2023, PMID 36905795](https://doi.org/10.1016/j.foot.2023.101990)). Reviews describe "functional disability and decreased quality of life" as the central burden ([Tersago J, Constantin A, *Foot Ankle Surg* 2025, PMID 39068139](https://doi.org/10.1016/j.fas.2024.07.008)). Encouragingly, after radiotherapy, QoL scores returned to general-population reference levels ([de Haan 2022, PMID 35101465](https://doi.org/10.1016/j.radonc.2022.01.031)). **No GBD disability weight or ICF coding specific to this disease was retrievable.**

### Complications

- **Disease-related:** progressive pain, gait disturbance, rarely toe flexion contracture.
- **Treatment-related (surgical):** impaired wound healing (**52% delayed healing** in stage III–IV, [Sammarco 2000](https://doi.org/10.1177/107110070002100706)), skin necrosis/ischaemia (particularly with zigzag medial incisions), hypertrophic or painful scarring, dehiscence, nerve entrapment/neuroma, **Baxter's nerve injury**, hammertoe from loss of digital stabilisation, and **loss of medial longitudinal arch height** after subtotal fasciectomy ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).
- **Treatment-related (radiotherapy):** skin dryness (15%), erythema (3%), burning sensations; **95% of LedRad side effects were grade mild and 87% had resolved by 18 months** ([de Haan 2023, PMID 37211283](https://doi.org/10.1016/j.radonc.2023.109718)). Radiation-induced malignancy risk is quoted as **~0.02%** by Tomac et al. but as **~0.5–1.0% for soft-tissue sarcoma or skin cancer at 8–30 year latency** by Young et al. — **a 25–50-fold discrepancy between reviews that should be recorded as such and not averaged.**
- **Extra-pedal:** increased arthrofibrosis after total knee arthroplasty (OR ~1.23 at all timepoints, n = 50,716) ([Wang 2021, PMID 33640618](https://doi.org/10.1016/j.knee.2021.02.009)).

### Recurrence — the dominant prognostic fact

**Overall recurrence after excision is approximately 60%** ([van der Veer WM, Hamburg SM, de Gast A, Niessen FB, *Plast Reconstr Surg* 2008, PMID 18626366](https://doi.org/10.1097/PRS.0b013e31817d61ab) — "*the overall recurrence rate was 60 percent*", from 40 operations on 33 feet in 27 patients).

| Procedure | Recurrence | Source |
|---|---|---|
| Marginal / local excision | **100%** (van der Veer); 55% (Dürr); 57–100% (range) | [van der Veer 2008](https://doi.org/10.1097/PRS.0b013e31817d61ab); as tabulated in [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/) |
| Wide excision (2–3 cm margin) | 15% (Lu); 25% (van der Veer); 78% (Dürr); 8–80% (range) | ibid. |
| Total / complete fasciectomy | **25%** (van der Veer, primary lesions); 50% (Dürr); 0–50% (range) | ibid. |
| Subtotal fasciectomy | 23.5% (Aluisio) vs 75% for marginal/wide | [Aluisio 1996, PMID 8946181](https://doi.org/10.1177/107110079601701105) |
| Partial fasciectomy (one series, 18 patients) | **6%** | as cited in [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/) |
| Wide excision + split-thickness graft | 20% primary; 28.6% revision | [Wapner KL et al., *Foot Ankle Int* 1995, PMID 8563922](https://doi.org/10.1177/107110079501600906) |
| **Paediatric local excision** | **84.2%** of 38 children with extended follow-up (4 months–33 years) had one or more local recurrences | [Fetsch 2005, PMID 16006806](https://doi.org/10.1097/01.pas.0000162761.57326.5c) |

**Consensus:** the more complete the fasciectomy, the lower the recurrence — "*complete fasciectomy has fewer recurrences than local and wide excisions*" ([Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)) — at the cost of higher morbidity. Note that the Dürr series inverts the expected ordering (wide 78% > marginal 55%), so the dose-response is not uniform across series.

### Prognostic factors for recurrence

Multiple/bilateral nodules; **positive family history**; female sex with larger tumours; post-operative neuroma development; phenobarbital use in epilepsy patients ([Aluisio 1996](https://doi.org/10.1177/107110079601701105); [van der Veer 2008](https://doi.org/10.1097/PRS.0b013e31817d61ab); [Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)). Stewart & Nascimento summarise: "*those with bilateral involvement, multiple nodules, and a positive family history have a worse prognosis*." Higher Sammarco stage predicts wound-healing complications and recurrence ([Sammarco 2000](https://doi.org/10.1177/107110070002100706)).

**Prognostic biomarkers: none exist.**

### Patient-reported outcome

Despite high recurrence, satisfaction can be high: **86% of feet in the Sammarco series — "the patient reported he/she would have surgery done again"** (average follow-up 36 months); **78% satisfaction after radiotherapy**, with 57% finding the treatment not burdensome ([de Haan 2022](https://doi.org/10.1016/j.radonc.2022.01.031)).

---

## 12. Treatment

**Overall strategy.** Stepwise and symptom-driven: conservative/non-operative first, escalating to radiotherapy or injectables for refractory pain, with surgery reserved for failure of conservative management, locally aggressive lesions, or flexion deformity. Real-world practice matches this: in 620 incident US cases, **91.13% received conservative treatment and only 6.77% had surgery** over 24 months ([Davis 2026, PMID 41519372](https://doi.org/10.1053/j.jfas.2026.01.004)). Most-used conservative modalities were **injectable corticosteroids (59.19%)**, **oral corticosteroids (44.68%)** and **physical/occupational therapy (40.81%)**.

### Pharmacotherapy — intralesional and topical

| Agent | NCIT-type intervention | Regimen / evidence | Outcome |
|---|---|---|---|
| **Triamcinolone acetonide** (± mepivacaine/lidocaine) | Intralesional corticosteroid injection | 20 mg TAC + 1 mL mepivacaine intralesionally; or 3–5 injections 4–6 weeks apart, 15–30 mg per nodule | Significant reduction in nodule size and rigidity; mechanism "*lowers fibroblast proliferation, intensifies apoptosis*"; **minimal to no effect on recurrence** — nodules return to original size within ~3 years. Risk: fascial/tendon rupture with repeated injection. ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/); historical: [Pentland & Anderson, *J Am Acad Dermatol* 1985, PMID 3973122](https://doi.org/10.1016/S0190-9622(85)80020-7)) |
| **Hyaluronidase + triamcinolone + lidocaine** | Combination enzymatic injection | Three-patient case series | "*All three patients… experienced either significant reduction in or elimination of nodules*" within 6 weeks, sustained at 2-year follow-up ([Carroll P et al., *Clin Pract* 2026, PMID 41744518](https://doi.org/10.3390/clinpract16020035)) |
| **Intralesional fenestration + corticosteroid** | Procedure + drug | Two case reports | "*Significant reduction in pain and lesion volume*" at 12 months ([Flanagan G, Burt N, Reilly IN, *SAGE Open Med Case Rep* 2021, PMID 33996088](https://doi.org/10.1177/2050313X211011813)) |
| **Verapamil** (L-type calcium channel blocker) | Topical/intralesional | 15% transdermal cream BD, or intralesional every other week | **55–85% size reduction** (figures derive from Peyronie's disease studies); boosts collagenase activity, suppresses collagen production, modulates IL-6/IL-8; only adverse effect contact dermatitis; **no PF-specific efficacy data and no recurrence data** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)) |
| **Mitomycin C** | Topical antineoplastic adjuvant | 6 cc at 0.4 mg/mL for 5 minutes applied after surgical excision | **Zero recurrence** when combined with surgery vs surgery alone (Amer et al.); safe, no delayed wound healing ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)) |
| **NSAIDs (e.g. ibuprofen 400 mg BD)** | Analgesic | Symptomatic | Symptom control only ([PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)) |

### Pharmacotherapy — systemic / targeted

| Agent | Target | Evidence | Outcome |
|---|---|---|---|
| **Sorafenib** (multi-kinase inhibitor, PDGFRβ among targets) | PDGFRβ, VEGFR, RAF | 5 patients (4 plantar, 2 bilateral) | "*All 5 patients demonstrated objective responses as evaluated by decrease in tumor size and/or tumor cellularity from baseline*"; all reported "*subjective pain relief and/or functional improvement*"; **26–64% tumour size decrease, 0–62% cellularity reduction**; IHC confirmed PDGFRβ positivity; lower doses effective; **disease progresses on interruption** ([Schoenfeld JD, Agaram NP, Lefkowitz RA, Kelly CM, Healey JH, Gounder MM, *Oncologist* 2022, PMID 35274715, PMC8914480](https://doi.org/10.1093/oncolo/oyab050)) |
| **Imatinib** | PDGFR/ABL/KIT | 400 mg orally over two years, 40 patients, no surgery | **45% recurrence** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)) |
| **Tamoxifen** (SERM) | Oestrogen receptor; reduces TGF-β release | **No published study in Ledderhose disease.** Dupuytren data: 15–20% nodule size regression, 25–30% no further growth | Mechanistically supported (anti-oestrogens diminish fibroblast maturation and myofibroblast differentiation); **efficacy in PF unproven** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)) |
| **Anti-TNFα** | TNF | Dupuytren tissue work | **Negative result worth recording**: "*Anti-TNF did not reduce type I collagen synthesis in 3D tendon-like constructs*", suggesting TNF-α modulation is "*unlikely*" to prevent pathological collagen accumulation ([Williamson 2025, PMID 40337865](https://doi.org/10.1172/jci.insight.175188)). Note this contradicts the earlier TNF-as-target proposal of [Verjee 2013](https://doi.org/10.1073/pnas.1301100110), and anti-TNFα has separately been reported to *trigger* nodule growth. |

**Pharmacogenomics: none.** No PharmGKB/CPIC guideline or FDA PGx biomarker applies to any plantar fibromatosis therapy.

### Collagenase *Clostridium histolyticum* (CCH / EN3835) — the key current question

The published record is genuinely **mixed**, and this should be reflected in the knowledge base rather than resolved prematurely:

- **Positive case-level reports:** intranodular injection producing "*complete resolution within 6 days; no recurrence after >1 year*" in bilateral disease ([De Vitis R et al., *Plast Reconstr Surg Glob Open* 2020, PMID 32440422, PMC7209861](https://doi.org/10.1097/GOX.0000000000002754)); successful paediatric use with sustained remission at one year ([Mahmoud A, Kozhikunnath A, Buddhdev P, *J Surg Case Rep* 2021, PMID 33708375](https://doi.org/10.1093/jscr/rjaa501)); ultrasound-guided injection for recurrent disease ([Greenfield AL, Baez AB, Humbyrd CJ, *Foot Ankle Orthop* 2023, PMID 37869482](https://doi.org/10.1177/24730114231201161)); first case report [Hammoudeh ZS, *Plast Reconstr Surg* 2014, PMID 25158740](https://doi.org/10.1097/PRS.0000000000000433).
- **Negative narrative report:** monthly injection for 3 months "*failed improvement in nodule size, softening, or pain with ambulation*", hypothesised to reflect anatomical differences between PF nodules and Peyronie plaques/Dupuytren cords ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).
- **Phase 2b RCT (NCT05152173), n = 166 (83 per arm):** **primary endpoint missed** — mean change in FFI-Pain subscale to Day 57, least-squares mean difference **−1.427, P = 0.274**. Secondary endpoints favoured CCH: Clinical Global Impression of Change **+14.8% responders**; nodule hardness **P = 0.020**; nodule consistency **+22.4% responders, P = 0.002**. Common AEs: injection-site pain, bruising, swelling; **no deaths, serious AEs or withdrawals in the CCH arm** ([*Foot Ankle Orthop* 2024, PMC11660347](https://pmc.ncbi.nlm.nih.gov/articles/PMC11660347/); post hoc analysis [*Foot Ankle Orthop* 2025;10(4), PMC12743938](https://pmc.ncbi.nlm.nih.gov/articles/PMC12743938/)).
- **Phase 3 pivotal trial (STRIDE, NCT06151197):** "A Phase 3, Double-blind, Randomized, Placebo-controlled Study to Assess the Efficacy, Safety, and Tolerability of EN3835 vs Placebo in the Treatment of Plantar Fibromatosis", **n = 436**, sponsor Endo USA Inc. Primary endpoint: change from baseline to Week 12 in weekly mean Average Daily Pain (NRS). Started 28 Nov 2023, **completed 9 June 2026 — results not yet posted** ([ClinicalTrials.gov NCT06151197](https://clinicaltrials.gov/study/NCT06151197)). A long-term safety/retreatment Phase 3 (NCT05254457, n = 145) completed March 2024.
- **Curation implication:** **do not annotate CCH as an effective treatment for plantar fibromatosis.** As of this report's date, the only adequately powered placebo-controlled pain endpoint (Phase 2) was negative, and the Phase 3 readout is pending.

### Radiotherapy — the best-evidenced modality

**This is the only intervention supported by a randomised, double-blind, sham-controlled phase 3 trial.**

**LedRad trial** ([de Haan A, van Nes JGH, Kolff MW, van der Toorn PP, Westenberg AH, van der Vegt AE, Groen H, Overbosch J, van der Laan HP, Werker PMN, Langendijk JA, Steenbakkers RJHM, *Radiother Oncol* 2023, PMID 37211283](https://doi.org/10.1016/j.radonc.2023.109718); registered NCT03507010):

> "*A total of 84 patients were enrolled. At 12 and 18 months, patients in the radiotherapy group had a lower mean pain score compared to patients in the sham-radiotherapy group (2.5 versus 3.6 (p = 0.03) and 2.1 versus 3.4 (p = 0.008), respectively). Pain relief at 12 months was 74% in the radiotherapy group and 56% in the sham-radiotherapy group (p = 0.002). Multilevel testing for QoL scores showed higher QoL scores in the radiotherapy group compared to the sham-radiotherapy group (p < 0.001). Moreover, patients in the radiotherapy group had a higher mean walking speed and step rate with barefoot speed walking (p = 0.02). Erythema, skin dryness, burning sensations and increased pain were the most frequently reported side effects. These side effects were generally graded as mild (95%) and the majority (87%) were resolved at 18 months follow-up. Conclusion: Radiotherapy for symptomatic Ledderhose disease is an effective treatment resulting in a significant pain reduction, improvement of QoL scores and bare feet walking abilities, in comparison to sham-radiotherapy.*"

**Supporting cohort and historical data:**

| Study | n | Regimen | Outcome |
|---|---|---|---|
| de Haan 2022 ([PMID 35101465](https://doi.org/10.1016/j.radonc.2022.01.031)) | 102 feet / 67 patients, median 49 mo FU | **Two courses of 5 × 3 Gy** | Mean pain **5.7 → 1.7**; **complete response 41%, partial 37%, no change 22%, progressive pain 0%**; 78% satisfied; skin dryness 15%, erythema 3%; QoL = Dutch population reference |
| Seegenschmiedt 2003 | 36 feet / 24 patients | — | 44% decrease in nodule size/number; 60% pain reduction; 11% skin dryness |
| Schuster 2015 | 45 hands / 15 feet, 33 patients | Electron RT | 81% improved pain with strain; 70% pain reduction at rest; 94% satisfaction; 25% late dryness |
| Young 2019 summary | — | Weekly 3.0 Gy × 5 weeks + one session at week 6 (total 30 Gy) | ~⅓ complete nodule remission; >50% partial remission; ~⅔ pain remission and gait improvement |

**Cost-effectiveness:** incremental cost-effectiveness ratio **€4,987 per unit pain reduction**; cost-utility **€14,249 per QALY gained**; probability of cost-utility rising to **~85%** at higher willingness-to-pay thresholds; cumulative costs excluding treatment were considerably lower in the radiotherapy arm ([de Haan A, Groen H et al., *Radiother Oncol* 2023, PMID 37659664](https://doi.org/10.1016/j.radonc.2023.109890)).

**Adjuvant post-operative radiotherapy** reduces recurrence after excision but caused "*significantly impaired functional outcome in 3 cases*" in the Dutch series ([de Bree 2004, PMID 14706583](https://doi.org/10.1016/j.amjsurg.2002.11.002)); the trade-off against impaired wound healing, lymphoedema, marked fibrosis, irradiated-bone fracture and radiation-induced malignancy must be weighed ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).

### Extracorporeal shock wave therapy (ESWT)

Mechanism: nociceptor hyperstimulation and neurotransmitter suppression; mimics mechanical loading, stimulates ECM biosynthesis, overexpresses TGF-β and IGF-1, counteracts myofibroblast maturation ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).

| Study | n / protocol | Outcome |
|---|---|---|
| [Knobloch K, Vogt PM, *BMC Res Notes* 2012, PMID 23031080, PMC3637402](https://doi.org/10.1186/1756-0500-5-542) | 6 patients, high-energy focused ESWT | Pain **6±2 → 2±1 at 14 days → 1±1 at 3 months**; nodule softening; no adverse effects. (Tomac et al. cite a separate Knobloch figure of mean VAS 5.6 → 0.6 at six months after four sessions.) |
| Frizziero et al. 2017 | Two high-energy sessions | VAS **6 → 2** at one week, **→1** at three months |
| Hwang et al. | 10 cases, 34-month follow-up | **80% treatment success**; softening in all 10; only localised soreness resolving in 2 days |
| [Fulceri F et al., *Life (Basel)* 2024, PMID 38398678, PMC10889909](https://doi.org/10.3390/life14020169) | Bilateral case, novel 3-session protocol | "*Complete pain relief, restoring full functional activity*" |

**Important nuance:** ESWT "*does not change physical nodule size*" — it is a **pain/function intervention, not a disease-modifying one** ([Young 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/)).

### Surgical and interventional

**Indications:** functional disability, pain refractory to conservative treatment, locally aggressive lesions, or **flexion deformity >30°** ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/); [Stewart & Nascimento 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14)).

**Options** (recurrence rates in §11): local/marginal excision; wide excision with 2–3 cm margins; subtotal/partial fasciectomy; **total (complete) plantar fasciectomy** — favoured for primary lesions on recurrence grounds; wide excision with **split-thickness skin graft**, including staged revision with delayed graft closure ([Wapner 1995, PMID 8563922](https://doi.org/10.1177/107110079501600906)); **endoscopic subtotal fasciectomy** (Lui et al. 2016) — smaller incisions, reduced hypertrophic scar and ischaemia/necrosis risk, **contraindicated with neurovascular involvement or skin/muscle invasion**; soft-tissue reconstruction with biologic graft after excision ([Duplechain AB et al., *Eplasty* 2023, PMID 37187868](https://pubmed.ncbi.nlm.nih.gov/37187868/)).

**Technical cautions:** avoid zigzag medial incisions (ischaemia/necrosis risk); incisions along tension lines risk hypertrophic scars; protect medial and lateral plantar nerve branches ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)).

**Endoscopic vs open (preliminary):** a 2026 preprint comparing endoscopic with open partial plantar fasciectomy reported SF-36 at 12 months of **81.7 ± 3.8 vs 76.9 ± 4.2 (p = 0.008)** with "earlier functional recovery" in the endoscopic group (Kong W et al., Research Square PPR1300865, DOI 10.21203/rs.3.rs-10670397/v1). **Preprint — not peer-reviewed; flag accordingly.**

### Supportive and rehabilitative

Custom **orthotic insoles** to offload the nodule, **footwear modification**, manual therapy, physical therapy (reported as 20 sessions of 30–60 minutes, 2–3 times weekly), and **TENS** ([Tedeschi R, *Clin Med Insights Arthritis Musculoskelet Disord* 2026, PMID 42238076](https://doi.org/10.1177/11795441251392297); [PMC11324007](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/)). A 2026 case achieved "*complete pain relief and a reduction in nodule size*" with ultrasound-guided injection plus custom insoles plus targeted rehabilitation ([Skalli S et al., *Radiol Case Rep* 2026, PMID 41732541](https://doi.org/10.1016/j.radcr.2026.01.038)).

### Treatment algorithm (synthesised)

1. **Asymptomatic nodule** → observation, footwear advice, pressure-offloading orthotic.
2. **Symptomatic, early/Sammarco 1–2** → orthotics + physical therapy; intralesional corticosteroid (± fenestration, ± hyaluronidase); consider ESWT for pain; topical verapamil (low evidence).
3. **Refractory pain** → **radiotherapy** (strongest evidence; 2 × 5 × 3 Gy; cost-effective).
4. **Refractory / locally aggressive / deformity >30°** → **total or subtotal plantar fasciectomy**, with graft if needed; consider **adjuvant mitomycin C** or **adjuvant radiotherapy** to reduce recurrence.
5. **Recurrent disease** → subtotal fasciectomy (Aluisio); staged revision with delayed split-thickness graft (Wapner); consider systemic targeted therapy (sorafenib) in advanced refractory cases.

**Personalised/genotype-guided medicine: none available.** No OncoKB/CIViC/My Cancer Genome actionability applies.

### Suggested NCIT clinical-intervention terms

The retrieved NCIT record confirms **NCIT:C4680 = Plantar Fibromatosis** (the disease). I did **not** retrieve individual NCIT intervention codes in this session; curators should map the following concept list against NCIT at ingest: *intralesional corticosteroid injection*; *triamcinolone acetonide*; *hyaluronidase*; *collagenase clostridium histolyticum*; *verapamil*; *mitomycin C*; *sorafenib*; *imatinib mesylate*; *tamoxifen*; *radiation therapy / external beam electron radiation therapy*; *extracorporeal shock wave therapy*; *fasciectomy*; *orthotic device*; *physical therapy*; *transcutaneous electrical nerve stimulation*.

---

## 13. Prevention

**This section is largely empty in the evidence base, and that is a finding, not an omission.** No retrieved source — including the CDC, WHO, USPSTF or any clinical society — provides a prevention recommendation for plantar fibromatosis.

- **Primary prevention:** **none established.** The modifiable associations (smoking, alcohol, diabetes control, repetitive foot trauma) are plausible targets, but **no study has tested whether modifying any of them prevents plantar fibromatosis.** Avoiding known iatrogenic triggers (phenobarbital where alternatives exist; awareness of anti-TNFα and BRAF-inhibitor associations) is a reasonable clinical inference, not a guideline.
- **Secondary prevention / early detection:** no screening programme. The one evidence-supported targeted practice is foot examination in Dupuytren patients, especially those with finger contractures or prior Dupuytren surgery (§10).
- **Tertiary prevention (preventing complications/recurrence):** this is where the real evidence sits. **Choice of a more complete fasciectomy** lowers recurrence ([van der Veer 2008](https://doi.org/10.1097/PRS.0b013e31817d61ab)); **adjuvant mitomycin C** gave zero recurrence in one series ([Tomac 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/)); **adjuvant radiotherapy** reduces recurrence at a functional cost ([de Bree 2004](https://doi.org/10.1016/j.amjsurg.2002.11.002)); **offloading orthoses** prevent secondary pressure injury from altered gait ([de Haan 2023](https://doi.org/10.1016/j.foot.2023.101990); [Tedeschi 2026](https://doi.org/10.1177/11795441251392297)).
- **Immunization: not applicable** (no infectious aetiology).
- **Genetic screening, PGD, prenatal testing, risk stratification models: not applicable and not available.** No Mendelian gene; no published polygenic risk score for this disease.
- **Genetic counselling:** limited to reassurance that inheritance is multifactorial with no testable gene, that familial clustering exists (44% family history in paediatric cases; OR 3.1 for family history of Dupuytren), and that there is no prenatal or carrier test. **No NSGC or ACMG guidance specific to plantar fibromatosis was retrievable.**
- **Public health / environmental interventions: not applicable.**

---

## 14. Other Species / Natural Disease

**This section is empty, and the negative result is documented.**

- **Taxonomy:** The disease as defined (MONDO:0004684) is described **only in *Homo sapiens* (NCBI:txid9606)**.
- **OMIA:** A direct search of the Online Mendelian Inheritance in Animals advanced phene search for "fibromatosis" returned **"No phene records found"** ([omia.org](https://www.omia.org/results/?search_type=advanced&phene_name=fibromatosis)). **There is no OMIA entry for fibromatosis in any species.**
- **Breed (VBO):** not applicable — no affected breeds identified.
- **Orthologous genes:** since there is no causal gene, there is no disease-gene ortholog to record. The susceptibility genes (*WNT7B*, *TNFAIP8*, *WWP2*, *EPDR1*, *SFRP4*) have mammalian orthologs, but **I did not retrieve NCBI Gene IDs for these orthologs in this session** and will not state them.
- **Natural disease in companion animals or wildlife:** **no naturally occurring analogue was retrievable.** A targeted web search for Dupuytren-like plantar fibromatosis in dogs or horses returned only human literature.
- **Comparative pathology / evolutionary conservation:** the relevant comparative insight is not cross-species but **cross-hominin**: Neandertal-introgressed alleles are major risk factors for the sibling disease Dupuytren, including the top EPDR1 locus ([Ågren 2023, PMID 37315093](https://doi.org/10.1093/molbev/msad130)). Whether this extends to plantar fibromatosis has not been tested.
- **Zoonotic potential / cross-species susceptibility: not applicable** (non-infectious).

---

## 15. Model Organisms

**There is no animal model of plantar fibromatosis.** Two independent Europe PMC searches combining plantar fibromatosis/Dupuytren with mouse/rat/murine/xenograft/organoid terms returned **no study modelling plantar fibromatosis in any organism**, and essentially no Dupuytren animal-model literature either.

### What does exist (all Dupuytren-derived; relevance to plantar disease is by extrapolation)

| Model | Type | Description | Source |
|---|---|---|---|
| **Human Dupuytren myofibroblast (DMF) xenograft in Rowett Nude rat (*Rattus norvegicus*, rnu/rnu)** | Mammalian xenograft, *in vivo* | Human DMFs and adipose-derived stem cells transplanted into rat forepaws, with *in vitro* coculture. "*Adipose-derived stem cells + PRP reduce fibrosis markers and induce adipocyte renewal in vivo*"; IGF-I identified as the active PRP component driving myofibroblast→adipocyte-like transformation | [Ziegler ME et al., *J Hand Surg Am* 2026;51(1):93-102.e1, PMID 40232216](https://doi.org/10.1016/j.jhsa.2025.03.005) |
| **Primary human Dupuytren fibroblasts/myofibroblasts in 2D and 3D culture** | *In vitro*, human primary cells | Used to demonstrate TNF-driven myofibroblast differentiation via Wnt, and that neutralizing anti-TNF antibodies "*inhibited the contractile activity of myofibroblasts*" and "*mediated disassembly of the contractile apparatus*" | [Verjee LS et al., *PNAS* 2013;110:E928–E937, PMID 23431165, PMC3593900](https://doi.org/10.1073/pnas.1301100110) |
| **3D tendon-like constructs from human cells** | *In vitro*, engineered tissue | Metabolic labelling + proteomics; showed active type I collagen (incl. homotrimer) synthesis, and that "*anti-TNF did not reduce type I collagen synthesis in 3D tendon-like constructs*" | [Williamson K et al., *JCI Insight* 2025, PMID 40337865](https://doi.org/10.1172/jci.insight.175188) |
| **siRNA knockdown in normal human skin fibroblasts** | *In vitro*, induced model | WNT4 knockdown "*led to 'DD-like' changes in the transcriptome*", supporting WNT4 downregulation as a driver | [O'Brien A et al., *Heliyon* 2024, PMID 39381224](https://doi.org/10.1016/j.heliyon.2024.e38016); data in GEO **GSE269317** |
| **Human Dupuytren tissue explants / palmar fascia** | *Ex vivo* human tissue | Matrisomal protein synthesis profiling (type I collagen, fibronectin, MMP2, MMP3, TIMP2; TGF-β pathway) | [Cooper G et al., *J Pathol* 2026, PMID 41588641](https://doi.org/10.1002/path.70020) |
| **Human plantar fibromatosis fasciectomy specimens** | *Ex vivo* human tissue (the closest thing to a plantar "model") | Histochemical, immunohistochemical and ultrastructural study of 6 patients' nodules, establishing myofibroblast origin and contractile apparatus | [de Palma L et al., *Foot Ankle Int* 1999, PMID 10229282](https://doi.org/10.1177/107110079902000408) |

### Model types NOT available

**No knockout, knock-in, transgenic, conditional or humanized mouse model; no rat genetic model; no zebrafish, *Drosophila*, *C. elegans* or yeast model; no iPSC or organoid model; no induced (drug/surgical/environmental) model of plantar fibromatosis.** Searches of MGI/IMPC/KOMP were not productive because there is no causal gene to target. Model-organism database records (MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, MMRRC) have no plantar fibromatosis disease annotation to retrieve.

### Phenotype recapitulation and limitations

The rat xenograft recapitulates **myofibroblast persistence and the fibrotic matrix phenotype** and allows testing of anti-fibrotic interventions, but it uses **palmar-derived human cells in a forepaw**, so it models neither the plantar anatomical site, nor the weight-bearing mechanical environment that is central to the plantar disease's clinical expression, nor the plantar-specific features (β-catenin-negative IHC, multinucleated giant cells in the proliferative phase, Pacinian corpuscle hyperplasia, hypercellularity relative to palmar nodules). **The most consequential research gap identified in this report is the complete absence of a plantar-specific disease model.**

### Research applications currently supported

Myofibroblast differentiation and reversal (e.g. ASC + PRP/IGF-I-driven adipocytic transformation); TNF/Wnt/TGF-β pathway interrogation; collagen synthesis vs degradation kinetics; anti-fibrotic drug screening. **Not supported:** anything requiring intact plantar aponeurosis biomechanics, nodule initiation *in situ*, or natural-history/recurrence modelling.

---

## Summary of Evidence Gaps for Curation

| Field | Status |
|---|---|
| Causal gene / OMIM | **None exists** — correctly recorded as "not recorded"; disease is polygenic |
| HPO term for the disease | **Missing from HPO** — new term warranted |
| UBERON term for plantar aponeurosis | **Missing from UBERON** (palmar counterpart UBERON:4200041 exists) — new term warranted |
| Epigenetics | No primary data for plantar or palmar disease |
| Metabolomics / lipidomics | No data |
| Single-cell / spatial transcriptomics / functional genomics screens | No data |
| Animal models | **None for plantar fibromatosis**; one Dupuytren rat xenograft |
| OMIA / veterinary | **Confirmed absent** ("No phene records found") |
| Protective factors | None established |
| Gene–environment interaction studies | None |
| Quantitative ORs for diabetes/alcohol/smoking in PF | **Confirmed absent** by targeted search |
| Prevention guidance | None from any guideline body |
| Prevalence | **Record both** 57.03/100,000 (2021 US diagnosed) and the 1–1.75/100,000 historical surgical figures, with the ascertainment caveat |
| Sex ratio | **Conflicting** (2:1 male in reviews vs 63% female in 2026 US incident cohort) — record both |
| Radiation-induced malignancy risk | **Conflicting** (0.02% vs 0.5–1.0% between reviews) — record both |
| CCH / EN3835 efficacy | **Unresolved**: Phase 2 primary endpoint negative; Phase 3 (NCT06151197, n=436) completed 9 Jun 2026, **results not posted** — re-check for the readout |

---

### Sources

[Tomac et al., *Clinics and Practice* 2023 (PMC10605618)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10605618/) · [Stewart & Nascimento, *J Pathol Transl Med* 2021](https://www.jpatholtm.org/journal/view.php?doi=10.4132/jptm.2021.06.14) · [Young et al., *Orthop Res Rev* 2019 (PMC6367723)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6367723/) · [Ledderhose's Disease, *Cureus* 2024 (PMC11324007)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11324007/) · [Bundgaard et al., *Nat Commun* 2026 (PMC13823765)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13823765/) · [Kim et al., *Int J Sports Med* 2018](https://doi.org/10.1055/s-0044-100280) · [Ågren et al., *Mol Biol Evol* 2023](https://academic.oup.com/mbe/article/40/6/msad130/7197475) · [Dolmans et al., *NEJM* 2011](https://doi.org/10.1056/NEJMoa1101029) · [Verjee et al., *PNAS* 2013](https://doi.org/10.1073/pnas.1301100110) · [de Haan et al., LedRad, *Radiother Oncol* 2023](https://doi.org/10.1016/j.radonc.2023.109718) · [de Haan et al., *Radiother Oncol* 2022](https://doi.org/10.1016/j.radonc.2022.01.031) · [Davis et al., *J Foot Ankle Surg* 2026](https://doi.org/10.1053/j.jfas.2026.01.004) · [Gudmundsson et al., *Foot Ankle Int* 2013](https://doi.org/10.1177/1071100713475352) · [Fetsch et al., *Am J Surg Pathol* 2005](https://doi.org/10.1097/01.pas.0000162761.57326.5c) · [van der Veer et al., *Plast Reconstr Surg* 2008](https://doi.org/10.1097/PRS.0b013e31817d61ab) · [Morrison et al., *Radiology* 1994](https://doi.org/10.1148/radiology.193.3.7972835) · [Griffith et al., *AJR* 2002](https://doi.org/10.2214/ajr.179.5.1791167) · [Feito et al., *Diagnostics* 2022](https://doi.org/10.3390/diagnostics12071705) · [Phase 2 CCH trial abstract (PMC11660347)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11660347/) · [ClinicalTrials.gov NCT06151197](https://clinicaltrials.gov/study/NCT06151197) · [MONDO:0004684 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0004684) · [ORDO:199251 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http%3A%2F%2Fwww.orpha.net%2FORDO%2FOrphanet_199251) · [OMIA fibromatosis search (no records)](https://www.omia.org/results/?search_type=advanced&phene_name=fibromatosis) · [DermNet NZ palmar/plantar fibromatosis pathology](https://dermnetnz.org/topics/palmar-fibromatosis-and-plantar-fibromatosis-pathology) · [Cleveland Clinic: Plantar Fibromatosis](https://my.clevelandclinic.org/health/diseases/plantar-fibromatosis-ledderhose-disease) · [StatPearls: Plantar Fibromatosis (NBK557674)](https://www.ncbi.nlm.nih.gov/books/NBK557674/) · [GARD: Plantar fibromatosis](https://rarediseases.info.nih.gov/diseases/6873/plantar-fibromatosis)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 129 |
| Resolved | 128 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 44 |
| Quoted claims found in source | 23 |
| Quoted claims **not** found in source | 21 |
| Quoted claims with nothing to check against | 5 |
| References weighed for topical relevance | 128 |
| On topic | 61 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

16 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29534260` *(abstract only)*: "*One indel (chr5:118704153:D) and one SNP (rs62051384) showed an association with plantar fascial disorders at genome-wide significance (p<5×10⁻⁸) with small effects (odds ratios = 0.93 and 1.07 per allele, respectively). The indel chr5:118704153:D is located within TNFAIP8 (encodes a protein induced by TNF alpha) and rs62051384 is located within WWP2 (which is involved in proteasomal degradation)*"
  - closest text in source: "One indel (chr5:118704153:D) and one SNP (rs62051384) showed an association with plantar fascial disorders at genome-wide significance (p<5×10-8) with small effects (odds ratios=0.93 and 1.07 per allele, respectively)"
- `DOI:10.1055/s-0044-100280` *(abstract only)*: "*One indel (chr5:118704153:D) and one SNP (rs62051384) showed an association with plantar fascial disorders at genome-wide significance (p<5×10⁻⁸) with small effects (odds ratios = 0.93 and 1.07 per allele, respectively). The indel chr5:118704153:D is located within TNFAIP8 (encodes a protein induced by TNF alpha) and rs62051384 is located within WWP2 (which is involved in proteasomal degradation)*"
  - closest text in source: "One indel (chr5:118704153:D) and one SNP (rs62051384) showed an association with plantar fascial disorders at genome-wide significance (p<5×10−8) with small effects (odds ratios=0.93 and 1.07 per allele, respectively)"
- `PMID:43119989` *(abstract only)*: "*At the WNT7B locus, we found evidence for colocalization between Peyronie's disease, Dupuytren's contracture, plantar fibromatosis, and frozen shoulder*"
  - closest text in source: "We assess genetic overlaps using genetic correlations, while locus-wide overlaps are investigated using colocalization and clustering"
- `PMC:PMC13823765` *(abstract only)*: "*At the WNT7B locus, we found evidence for colocalization between Peyronie's disease, Dupuytren's contracture, plantar fibromatosis, and frozen shoulder*"
  - closest text in source: "We assess genetic overlaps using genetic correlations, while locus-wide overlaps are investigated using colocalization and clustering"
- `PMID:21732829` *(abstract only)*: "*Six of these loci contain genes known to be involved in the Wnt-signaling pathway: WNT4, SFRP4, WNT2, RSPO2, SULF1, and WNT7B… aberrations in this pathway are key to the process of fibromatosis*"
  - closest text in source: "The fact that six of these nine loci harbor genes encoding proteins in the Wnt-signaling pathway suggests that aberrations in this pathway are key to the process of fibromatosis in Dupuytren's disease"
- `PMID:37315093` *(abstract only)*: "*We meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease. We show that 3 of the 61 loci harbor alleles of Neandertal origin, including the second and third most strongly associated ones (P = 6.4 × 10⁻¹³² and P = 9.2 × 10⁻⁶⁹, respectively). For the most strongly associated Neandertal variant, we identify EPDR1 as the causal gene*"
  - closest text in source: "Here, we meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease"
- `DOI:10.1093/molbev/msad130` *(abstract only)*: "*We meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease. We show that 3 of the 61 loci harbor alleles of Neandertal origin, including the second and third most strongly associated ones (P = 6.4 × 10⁻¹³² and P = 9.2 × 10⁻⁶⁹, respectively). For the most strongly associated Neandertal variant, we identify EPDR1 as the causal gene*"
  - closest text in source: "Here, we meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease"
- `PMC:PMC10266526` *(abstract only)*: "*We meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease. We show that 3 of the 61 loci harbor alleles of Neandertal origin, including the second and third most strongly associated ones (P = 6.4 × 10⁻¹³² and P = 9.2 × 10⁻⁶⁹, respectively). For the most strongly associated Neandertal variant, we identify EPDR1 as the causal gene*"
  - closest text in source: "Here, we meta-analyze 3 biobanks comprising 7,871 cases and 645,880 controls and find 61 genome-wide significant variants associated with Dupuytren's disease"
- `DOI:10.1093/molbev/msad130` *(abstract only)*: "people of African ancestry are rarely afflicted… up to ~30% of men over 60 years suffer from this condition in northern Europe"
  - closest text in source: "Whereas people of African ancestry are rarely afflicted by Dupuytren's disease, up to ∼30% of men over 60 years suffer from this condition in northern Europe"
- `DOI:10.1073/pnas.1301100110` *(abstract only)*: "high levels of proinflammatory cytokines"
  - closest text in source: "We found that freshly isolated tissue from Dupuytren's patients contained macrophages and released proinflammatory protein mediators (cytokines)"
- `PMID:41849311` *(abstract only)*: "*first evidence demonstrating Collagen I accumulation results from impaired degradation rather than increased synthesis*"
  - closest text in source: "This pilot study is the first to provide evidence to suggest that Collagen I accumulation in DD results from impaired degradation rather than increased collagen synthesis"
- `DOI:10.1371/journal.pone.0343733` *(abstract only)*: "*first evidence demonstrating Collagen I accumulation results from impaired degradation rather than increased synthesis*"
  - closest text in source: "This pilot study is the first to provide evidence to suggest that Collagen I accumulation in DD results from impaired degradation rather than increased collagen synthesis"
- `PMC:PMC10605618`: "*plantar lesions are hypercellular compared to palmar nodules*"
  - closest text in source: "Dissimilarly to the palmar nodules, the plantar lesions come out as hypercellular [ 13 ]"
- `PMID:30463366` *(abstract only)*: "*ECM stiffness mechanoactivates YAP/TAZ, which promote profibrotic mediators*"
  - closest text in source: "In fibroblasts, ECM stiffness mechanoactivates YAP/TAZ, which promote the production of profibrotic mediators and ECM proteins"
- `PMC:PMC10605618`: "*lowers fibroblast proliferation, intensifies apoptosis*"
  - closest text in source: "It appears that local steroid injections lower the rate of fibroblast proliferation, intensifying the rate of apoptosis [ 41 ], with Ketchum et al"
- `PMID:11123783` *(abstract only)*: "*to prevent unnecessary surgical intervention*"
  - closest text in source: "Awareness and clinical diagnosis of benign anteromedial plantar nodules of childhood will prevent unnecessary and possibly unsuccessful surgery"
- `DOI:10.1046/j.1525-1470.2000.01825.x` *(abstract only)*: "*to prevent unnecessary surgical intervention*"
  - closest text in source: "Awareness and clinical diagnosis of benign anteromedial plantar nodules of childhood will prevent unnecessary and possibly unsuccessful surgery"
- `PMC:PMC10605618`: "*nodules may grow or relapse regardless of treatment approach*"
  - closest text in source: "[ 28 ] detailed the accelerated increase in plantar nodules in two young patients who were under treatment for spondylarthrosis with anti-tumor necrosis factor-alfa, suggesting that it could play a key role in the transformation of fibroblasts in myofibroblasts"
- `PMC:PMC11324007` *(abstract only)*: "*nodules may grow or relapse regardless of treatment approach*"
  - closest text in source: "This case underscores the effectiveness of non-surgical interventions in managing Ledderhose disease, highlighting the importance of personalized treatment plans tailored to patient preferences."
- `PMID:30774465`: "*Diagnosis relies primarily on clinical assessment with MRI and ultrasound confirmation*"
  - closest text in source: "Diagnosis is primarily clinical, but MRI and ultrasound are useful confirmatory adjuncts"
- `PMC:PMC6367723`: "*Diagnosis relies primarily on clinical assessment with MRI and ultrasound confirmation*"
  - closest text in source: "Diagnosis is primarily clinical, but MRI and ultrasound are useful confirmatory adjuncts"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1177/1071100713505535`: "its origin is unknown"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1056/NEJMoa1101029`: "*Six of these loci contain genes known to be involved in the Wnt-signaling pathway: WNT4, SFRP4, WNT2, RSPO2, SULF1, and WNT7B… aberrations in this pathway are key to the process of fibromatosis*"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.radonc.2023.109718`: "*a higher mean walking speed and step rate with barefoot speed walking (p = 0.02)*"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.heliyon.2024.e38016`: "*downregulation of WNT4 in normal skin fibroblasts using siRNA led to 'DD-like' changes in the transcriptome*"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1148/radiology.193.3.7972835`: "*characteristic location and appearance on MR images*"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0004684` (5 mentions) - the report calls it "plantar fibromatosis", "Taxonomy:** The disease as defined"; MONDO calls it **plantar fibromatosis**
- `ORDO:199251` (5 mentions) - the report calls it "patients are often asymptomatic", "rarely, toe contractures"; ORDO calls it **CC BY 4.0**
- `MeSH:C537000` (2 mentions) - the report calls it "a supplementary concept record"; MeSH calls it **bevonium**
- `DOID:8936` (1 mention) - the report calls it "DOID"; DOID calls it **plantar fascial fibromatosis**
- `EFO:1000481` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_Plantar Fibromatosis**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:1000481` (obsolete_Plantar Fibromatosis) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0004684`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000186` (2 mentions) - the report calls it "Cell populations:** **myofibroblasts"; CL calls it **myofibroblast cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0004684` - called "plantar fibromatosis", "Taxonomy:** The disease as defined"
- `ORDO:199251` - called "patients are often asymptomatic", "rarely, toe contractures"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.