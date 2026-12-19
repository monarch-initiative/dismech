---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T02:19:44.375378'
end_time: '2026-12-01T02:43:18.109839'
duration_seconds: 1413.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Subacute Sclerosing Panencephalitis
  mondo_id: MONDO:0009835
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: OMIM:260470
  synonyms: Immunosuppressive measles encephalitis; SSPE; Subacute inclusion body
    encephalitis; Subacute sclerosing panencephalitis (disorder) [ambiguous]; Van
    Bogaert disease; Van Bogaert encephalitis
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
  - claude-opus-5-5
  web_search_requests: 39
  num_turns: 1
  total_cost_usd: 8.150539795000002
  session_id: 0df4bf76-fd8a-4f09-b072-f1d90b73c357
  stop_reason: end_turn
  tool_calls: 288
  retrieval_calls: 288
  assistant_text_blocks: 31
citation_count: 168
reference_validation:
  total_references: 328
  verified: 328
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 328
  on_topic: 170
  off_topic: 3
  off_topic_references:
  - PMID:29040670
  - DOI:10.1111/epi.13709
  - PMC:PMC5753373
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 181
  verified: 168
  not_found: 0
  obsolete: 1
  unverifiable: 12
  confabulation_rate: 0.0
  labels_checked: 158
  labels_matching: 129
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: MONDO:0009835
    reported_labels:
    - verified
    ontology_label: subacute sclerosing panencephalitis
  - term_id: DOID:8970
    reported_labels:
    - DOID
    ontology_label: subacute sclerosing panencephalitis
  - term_id: NCIT:C85171
    reported_labels:
    - NCIT
    ontology_label: Subacute Sclerosing Panencephalitis
  - term_id: EFO:0007502
    reported_labels:
    - EFO
    ontology_label: obsolete_subacute sclerosing panencephalitis
  - term_id: HP:6000397
    reported_labels:
    - abnormal CSF immunoglobulin / CSF oligoclonal bands
    - measles-specific
    ontology_label: CSF oligoclonal immunoglobulin G bands
  - term_id: HP:0002381
    reported_labels:
    - aphasia
    - Aphasia / language difficulty
    ontology_label: Aphasia
  - term_id: UBERON:0000966
    reported_labels:
    - retina
    - Secondary / also involved:** **retina
    ontology_label: retina
  - term_id: GO:0051402
    reported_labels:
    - Closest only, not exact:** neuron death
    ontology_label: neuron apoptotic process
  labels_variant: 21
  obsolete_terms:
  - term_id: EFO:0007502
    ontology_label: obsolete_subacute sclerosing panencephalitis
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0009835
  unresolvable_prefixes:
  - OMIM
  - Orphanet
  - UMLS
  - ICD10CM
  - ICD9
  - GARD
  - NORD
  - ORPHA
  service_unreachable: 4
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Subacute Sclerosing Panencephalitis
- **MONDO ID:** MONDO:0009835 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:260470
- **Synonyms:** Immunosuppressive measles encephalitis; SSPE; Subacute inclusion body encephalitis; Subacute sclerosing panencephalitis (disorder) [ambiguous]; Van Bogaert disease; Van Bogaert encephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Subacute Sclerosing Panencephalitis** covering all of the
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

Still gathering sources — SSPE identifiers, pathogenesis, and susceptibility genetics are in; next up are clinical staging, phenotypes, treatment, and animal models.

Launched two page-fetch readers (OMIM/MedGen/Orphanet/MeSH, and the clinical reviews + StatPearls). Continuing with searches on treatment, pathology, and animal models meanwhile.

None of the four pages could be read. Each fetch returned HTTP 200 but only a bot-check interstitial, so I have no content from any of them.

1. **https://pmc.ncbi.nlm.nih.gov/articles/PMC11808179/** (Brain and Behavior SSPE review): blocked. The response was a "Checking your browser - reCAPTCHA" page. I have no citation, PMID/PMCID, incidence, Jabbour staging, symptom frequencies, diagnostic criteria, treatments, or prognosis from this page.

2. **https://pmc.ncbi.nlm.nih.gov/articles/PMC8721695/**: blocked with the same reCAPTCHA interstitial. I cannot say what this article is or report its SSPE facts.

3. **https://www.ncbi.nlm.nih.gov/books/NBK560673/** (StatPearls SSPE chapter): blocked with the same reCAPTCHA interstitial. I have no etiology, staging, evaluation, drug doses, or prognosis from it.

4. **https://pmc.ncbi.nlm.nih.gov/articles/PMC8286205/** (EEG patterns in SSPE): blocked with the same reCAPTCHA interstitial. I have no citation, sample size, or EEG percentages.

The failure is a permanent block, not a transient error, so resending these URLs would likely return the same challenge. I did not retry or try variant URLs. I also did not fill the gaps from memory, as you asked.

To get the content, you could open these pages in a browser and paste the text, or try the same articles through another source such as PubMed abstracts, the publisher's site, or the StatPearls page on its own domain.

## Results: 2 of 4 pages read

Two pages could not be read: OMIM returned HTTP 403, and the Orphanet page returned a bot-check interstitial. Both failures are permanent for this session, so re-sending those URLs would fail the same way. I have not filled those sections from memory.

### 1. OMIM 260470: not retrieved
- URL: https://www.omim.org/entry/260470
- Result: HTTP 403 Forbidden, response body not retrieved.
- Nothing from the title, description, clinical features, inheritance, gene associations (MX1, IL4, IRF1, PDCD1, TLR3 or others), Phenotype-Gene Relationships, clinical synopsis, or references is available from this fetch.
- The OMIM number 260470 is confirmed by the MedGen page (item 2).

### 2. NCBI MedGen 52527: read
- URL: https://www.ncbi.nlm.nih.gov/medgen/52527
- Fetched from a non-preapproved source, so quotes are limited to 125 characters.

**Identifiers**
- MedGen UID: 52527
- Concept ID: C0038522
- Monarch/MONDO: MONDO:0009835
- OMIM: 260470
- Orphanet: ORPHA2806
- SNOMED CT: 192685000. The page lists it for "Subacute sclerosing panencephalitis", "SSPE - Subacute sclerosing panencephalitis", and "Dawson's inclusion body encephalitis", all under the same code.
- MeSH: the page does not list a MeSH cross-reference in its identifier block. MeSH related records are linked by a separate "MeSH" link. The MeSH ID is in item 4 (D013344).
- Semantic type: Disease or Syndrome.

**Synonyms:** SSPE (the only synonym listed in the MedGen block).

**Definition (quoted from OMIM via MedGen):** "Subacute sclerosing panencephalitis (SSPE) is a fatal neurodegenerative disease caused by persistent central nervous system infection with the measles virus (summary by Torisu et al., 2004)."
The sentence is longer than the 125-character limit, so use this as a paraphrase or quote it in parts.

**Term hierarchy:** viral disease > RNA Virus Infections > Mononegavirales infectious disease > Disease caused by Paramyxoviridae > Morbillivirus infectious disease > Measles > Subacute sclerosing panencephalitis.

**Clinical features (HPO):** the page lists "Infectious encephalitis" (MedGen UID 108917, Concept C0596773) as a related HPO feature.

### 3. Orphanet ORPHA2806: not retrieved
- URL: https://www.orpha.net/en/disease/detail/2806
- Result: HTTP 200, but the body is a verification interstitial ("Vérification de la connexion...", "protégé par haphash"). It contains no disease content.
- No prevalence, age of onset, ICD-10/ICD-11 codes, synonyms, definition, or epidemiology figures were available.
- Orphanet ID ORPHA2806 is confirmed by the MedGen page.

### 4. MeSH D013344: read
- URL: https://meshb.nlm.nih.gov/record/ui?name=Subacute%20Sclerosing%20Panencephalitis
- Fetched from a non-preapproved source, so quotes are limited to 125 characters.

**Identifiers**
- MeSH Heading: Subacute Sclerosing Panencephalitis
- Unique ID: D013344
- Concept UI: M0020645
- RDF: http://id.nlm.nih.gov/mesh/D013344
- Date introduced: 1971/01/01. Last updated: 2021/06/30.

**Scope note (verbatim, abridged to fit the quote limit):** "A rare, slowly progressive encephalitis caused by chronic infection with the MEASLES VIRUS. The condition occurs primarily in children and young adults, approximately 2-8 years after the initial infection."
The page continues: "DEATH usually occurs 1-3 years after disease onset." It also says the condition is "caused by the SSPE virus, which is a defective variant of MEASLES VIRUS." The source is cited as "(From Adams et al., Principles of Neurology, 6th ed, pp767-8)".

**Entry terms (all 10 listed on the page):**
- SSPE (preferred term: Subacute Sclerosing Panencephalitis)
- Sclerosing Panencephalitis, Subacute
- Panencephalitis, Subacute Sclerosing
- Leukoencephalitis, Van Bogaert's
- Van Bogaert's Leukoencephalitis
- Sclerosing Leukoencephalitis, Subacute
- Leukoencephalitis, Subacute Sclerosing
- Measles Inclusion Body Encephalitis
- Encephalitis, Inclusion Body, Measles
- Inclusion Body Encephalitis, Measles

**Tree numbers (9):**
- C01.207.245.340.600
- C01.207.399.750.600
- C01.925.182.525.600
- C01.925.782.580.600.500.500.800
- C01.925.839.862
- C10.228.140.430.520.750.600
- C10.228.228.245.340.600
- C10.228.228.399.750.600
- C10.586.250.520.750.600

**Previous indexing:** Cerebral Sclerosis, Diffuse (1966-1970). The public note says Van Bogaert's Leukoencephalitis was "see under" this heading from 1971-78.

## Follow-up options
- OMIM and Orphanet both need another route, such as an authenticated or API-based fetch, or a copy of the page supplied by you. A retry from this agent will not help.
- The MedGen page also lists PubMed references (for example PMID 30487282 on SSPE genotype B3 and PMID 26479761 on diagnostics and treatment). These were not requested, but I can report them from the content already read.

PMC and StatPearls are blocking automated fetches. Switching to Europe PMC's API and other open sources.

I'll start with Task A and Task B, since the MONDO record and the HPO annotations are the base for the rest.

Task A returned the MONDO record. Task B returned a sparse annotation set, with only two HPO terms and no frequency or onset data, so I'll note that. Next are the HPO phenotype lookups for Task C, run in parallel.

The first ~39k characters of each response came back as raw JSON, but the rest was cut and summarized, so the abstracts are incomplete. The records also look only loosely related to SSPE. I'll read the next section of each response to see whether the full records are available.

Task C is done except for one check on "encephalitis", whose top hit was HSV encephalitis rather than a generic term. Next I'll run the UBERON lookups for Task D, the CL lookups for Task E, and that encephalitis check.

Most UBERON and CL lookups returned exact labels. Thalamus and subcortical white matter did not give a clean match, so I'll run one non-exact search for each before writing up.

Task A's record did not include parent classes, only a link to them. I'll fetch that parents link from the same API to complete Task A.

## Results: 2 of 4 pages read in usable form

| # | Requested page | Status |
|---|---|---|
| 1 | UCL PDF (Hacohen/Lam SSPE manuscript) | **Not readable.** No SSPE content extracted. |
| 2 | BMC Pediatrics 1471-2431-5-47 (Campbell et al.) | **Not retrieved.** Redirected to a sign-in page. |
| 3 | OUP Clin Infect Dis 65(2):226 (Wendorf et al.) | **Read.** Abstract and most of the text verbatim. |
| 4 | MSD Manual Professional, SSPE | **Read in full.** |

No page showed an explicit bot block. The failures were a compressed PDF and an authentication redirect.

## 1. UCL PDF: not readable

- The tool returned raw PDF bytes (HTTP 200, application/pdf, 357,561 characters). The page text is stored in compressed streams, so nothing could be extracted.
- The tool's model summary claimed metadata (author "Tanya Lam", created 24 September 2021). I did not see that metadata in the verbatim bytes, so treat it as unverified.
- No title, journal, DOI, PMID, epidemiology, staging, CSF/EEG/MRI, treatment, prognosis, or reference-list content was available to me.
- The harness saved the PDF locally, so the caller can run a text extractor such as `pdftotext` on that copy. I did not retry this URL, since the tool reported that re-fetching returns the same split.

## 2. BMC Pediatrics 1471-2431-5-47: not retrieved

- `https://bmcpediatr.biomedcentral.com/articles/10.1186/1471-2431-5-47` returned 301 Moved Permanently to `https://link.springer.com/article/10.1186/1471-2431-5-47`.
- That URL returned 303 See Other to `https://idp.springer.com/authorize?...`, a sign-in page. I did not follow it, so the article text, abstract, tables, and citation were not retrieved.
- Because this is an access redirect, sending the same URLs again would fail the same way.
- I have no verified author list, title, or figures for this paper, and I have not filled them from memory.

## 3. Wendorf et al., Clin Infect Dis (OUP page)

Final URL read: `https://academic.oup.com/cid/article/65/2/226/3106013`

**Citation (verbatim from page):**
Kristen A. Wendorf, Kathleen Winter, Jennifer Zipprich, Rob Schechter, Jill K. Hacker, Chris Preas, James D. Cherry, Carol Glaser, Kathleen Harriman. "Subacute Sclerosing Panencephalitis: The Devastating Measles Complication That Might Be More Common Than Previously Estimated." *Clinical Infectious Diseases*, Volume 65, Issue 2, 15 July 2017, Pages 226–232. DOI: 10.1093/cid/cix302. Published 06 April 2017 (received 03 October 2016, accepted 05 April 2017). PMID is not shown on the page. Editorial commentary by Rota et al. is on pp. 233–4 (doi:10.1093/cid/cix307).

**Abstract (verbatim, from the page):**
- *Background.* "Subacute sclerosing panencephalitis (SSPE) is a fatal complication of measles. We reviewed California cases from 1998–2015 to understand risk factors for SPPE and estimate incidence." (The page's typo "SPPE" is reproduced as printed.)
- *Methods.* "SSPE cases had clinically compatible symptoms and measles antibody detection in cerebrospinal fluid (CSF) or medical record documentation of SSPE. Cases were identified though a state death certificate search, Centers for Disease Control and Prevention reports, or investigations for undiagnosed neurologic disease. Measles detection in CSF was performed by serology at the California Department of Public Health or at clinical laboratories."
- *Results.* "Seventeen SSPE cases were identified. Males outnumbered females 2.4:1. Twelve (71%) cases had a history of measles-like illness; all 12 had illness prior to 15 months of age. Eight (67%) children were exposed to measles in California. SSPE was diagnosed at a median age of 12 years (3–35 years), with a latency period of 9.5 years (2.5–34 years). Among measles cases reported to CDPH during 1988–1991, the incidence of SSPE was 1:1367 for children <5 years, and 1:609 for children <12 months at time of measles disease."
- *Conclusions.* "SSPE cases in California occurred at a high rate among unvaccinated children, particularly those infected during infancy. Protection of unvaccinated infants requires avoidance of travel to endemic areas, or early vaccination prior to travel at age 6–11 months. Clinicians should be aware of SSPE in patients with compatible symptoms, even in older patients with no specific history of measles infection. SSPE demonstrates the high human cost of "natural" measles immunity."

**Introduction (verbatim numeric sentences, on the page):**
- "Subacute sclerosing panencephalitis (SSPE) is a rare, fatal complication of measles characterized by cognitive and motor deterioration, with death typically occurring within 1–3 years of symptom onset."
- "Prior to measles vaccination programs, the incidence of SSPE in developed countries was estimated at 1 case per 100000 population, but was 100 times higher in some developing nations…"
- "During the 1989–1991 measles resurgence in the United States, SSPE risk was calculated as 1:4635; however, due to likely underreporting of measles cases, the true risk was thought to be about half this estimate."
- "More recently, the SSPE risk was estimated at approximately 1:5560 in England and Wales for children infected before age 1 year and as high as 1:1700 in Germany for children infected before age 5 years."
- "A recent outbreak associated with a California theme park infected >125 people."

**Methods:** Cases met the CDC SSPE definition (clinically compatible illness plus elevated measles antibody in CSF, or typical brain biopsy histology). Three identification routes: CDPH Encephalitis Project testing, California death certificates 1998–2014, and CDC notification of brain biopsies with measles RNA or antigen. All were verified by medical record review.

**Results: demographics and exposure (verbatim-based):**
- 19 possible cases: 11 (58%) via physician requests, 7 (37%) via death certificate review, 1 (5%) via CDC. Two death-certificate cases were excluded. 17 cases were included, born 1976–2011.
- Ethnicity: 7 (41%) Asian/Pacific Islander, 6 (35%) Hispanic, 4 (24%) White non-Hispanic. 8 (47%) born in the US, 8 (47%) born abroad.
- Measles history: 12 (71%) had measles or a compatible febrile rash illness. 3 (18%) had none, and 2 (12%) were unknown.
- "Five (42%) cases were infected at age 6 months or younger, and an additional 6 (50%) cases were infected before age 12 months. One (8%) case had reported infection at age 14 months."
- 8 (67%) of the 12 were California residents at infection. Of the 4 known not infected in the US, 3 (25%) were infected in their birth country.
- Genotypes: D4 (Europe) and D7 (India).
- Incidence (verbatim fragments): "9564 measles cases were reported in children <5 years of age in California"; "7 SSPE cases were infected in California before age 5 years during this time, resulting in an SSPE case rate of 1:1367". "3651 cases of measles among children <12 months of age were reported in California"; this gave "an SSPE case rate of 1:609". Six of the 7 California-acquired cases (86%) were infected before 12 months.
- Vaccination: "There was no evidence that any case received measles vaccination prior to measles infection." Of the 6 with documented status, none had been vaccinated.

**Clinical course (verbatim-based):**
- Median age at presentation 12 years (range 3–35). Latency known for 12 cases: median 9.5 years (range 2.5–34).
- Early motor symptoms in 11 (65%); behavioural problems in 9 (53%).
- 11 (65%) had myoclonic jerks at some point.
- Outcome: 10 (59%) deceased, 1 (6%) alive, 6 (35%) lost to follow-up.

**Table 2 (diagnostic data, as extracted from the page; column alignment by sequence):** Serum EIA and CSF IFA values, with CSF WBC, protein, and glucose, for cases 1–17. Cases 5 and 16 had no original laboratory data.

| Case | Serum EIA | CSF IFA | CSF WBC | CSF protein | CSF glucose |
|---|---|---|---|---|---|
| 1 | … | 1:512 | 0 | 34 | 51 |
| 2 | 28.3 | 20.2 | 0 | 20 | 67 |
| 3 | 1:10240 | 1:640 | 1 | 62 | 83 |
| 4 | … | >1:240 | 0 | 51 | 55 |
| 6 | 21.0 | 18.0 | 12 | 47 | 77 |
| 7 | 29.0 | 15.9 | 4 | 32 | 62 |
| 8 | 22.5 | 21.3 | 6 | 43 | 69 |
| 9 | … | 1:1024 | 0 | 48 | 54 |
| 10 | >30 | 16.4 | 7 | 817 | 69 |
| 11 | 19.2 | 18.2 | 2 | 34 | 75 |
| 12 | … | 1:2048 | … | … | … |
| 13 | 22.4 | 12.0 | 2 | 23 | 60 |
| 14 | 18.7 | 16.0 | 2 | 34 | 60 |
| 15 | 24.7 | 17.8 | 2 | 24 | 73 |
| 17 | 29.0 | 19.5 | 12 | 56 | 69 |

Footnotes on the page: "Median optical density index of serum for 2045 non-SSPE encephalitis cases in California with detectable measles immunoglobulin G by EIA is 9.85 (range, 1.01–29.53)." and "EIA indices ≥1.0 indicates presence of measles antibody."

The EEG and MRI columns also appear in the table, with abnormal EEG in the reported cases. Brain biopsy showed intranuclear inclusions in case 3 and measles inclusions in case 9.

**Not verified verbatim (model summary of the unread portion, which I did not read directly):** The tool's summary of the last ~42,000 characters gave the following. Treat these as unverified and check the article before quoting: CSF profiles "relatively normal" in 12 cases; EEG abnormal in all 16 reported; MRI reports in 13 cases; 1:2700 for children infected before 5 years and 1:1200 for infants infected before 1 year, the latter two with a "conservative estimate" framing; and under-reporting estimates of 45% (New York) and 51% (Los Angeles, 1989).

## 4. MSD Manual Professional (SSPE)

Final URL read: `https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe`

Authors: Annabelle de St. Maurice, MD, MPH (UCLA); peer reviewed by Brenda L. Tesini, MD. "Full Review: Oct 2026." "Last updated: Oct 2026."

- **Overview (verbatim):** "Subacute sclerosing panencephalitis is a progressive, usually fatal brain disorder occurring months to usually years after infection with measles." Diagnosis is "clinical criteria using electroencephalography, CT or MRI, cerebrospinal fluid examination, and measles serologic testing." "Treatment is supportive."
- **Pathophysiology:** "Subacute sclerosing panencephalitis (SSPE) is characterized by persistent measles virus infection. The measles virus is present in brain tissue in patients with this disease."
- **Epidemiology (verbatim):**
  - "SSPE occurs in approximately 4 to 11 cases per 100,000 people with wild-type measles, typically 7 to 10 years after the original measles infection (although latency ranges from < 1 to nearly 30 years)."
  - "Historically, studies showed that SSPE occurred in approximately 1 case per million people who received measles vaccine, but post-vaccination cases are thought to be due to unrecognized measles infection before vaccination rather than due to the vaccine itself."
  - "Males are more often affected."
  - "SSPE is exceedingly rare in the United States and Western Europe because of widespread measles vaccination."
  - "The risk of SSPE is much greater in children < 12 months of age (approximately 1:600 cases) and in children < 5 years of age (approximately 1:1300 cases)."
- **Symptoms and signs (paraphrased, no numbers):** Subtle early signs (school performance, forgetfulness, temper tantrums, distractibility, sleeplessness), then hallucinations and myoclonic jerks, generalized seizures, intellectual and speech decline, dystonia, transient opisthotonos. Later: rigidity, dysphagia, cortical blindness, optic atrophy, focal chorioretinitis. Final phases: hypothalamic involvement (hyperthermia, diaphoresis, pulse and BP disturbance), then coma and death.
- **Diagnosis:** "SSPE is suspected in young patients with dementia and neuromuscular irritability." Dyken's criteria, quoted from the page: "Two major criteria and one minor criterion are required for diagnosis."
  - Major criteria: "Anti-measles titres ≥ 1:4 in cerebrospinal fluid (CSF) or ≥ 1:256 in serum"; and a typical course ("acute/rapidly, subacute, or chronic progressive disease, chronic relapsing-remitting disease") or atypical features ("seizures, presentation in infancy or adulthood, or prolonged early/subtle symptoms").
  - Minor criteria: characteristic EEG findings; elevated CSF globulin; characteristic brain biopsy findings; molecular genetic detection of mutated wild-type measles genome.
  - EEG: "periodic complexes with high-voltage diphasic waves occurring synchronously throughout the recording." CSF: "usually reveals normal pressure, cell count, and total protein content; however, CSF globulin is almost always elevated, constituting up to 20 to 60% of CSF protein." Imaging: "CT or MRI may show cortical atrophy or white matter lesions." Serum and CSF measles antibody are elevated.
  - MRI figure legend: a focal left frontal subcortical abnormality at presentation, with "advanced and diffuse cortical atrophy" at 3-month follow-up.
- **Treatment (verbatim):** "Antiseizure medications and other supportive measures are the only accepted treatments." Antivirals and immunomodulators (isoprinosine, interferon alfa, IV immune globulin, ribavirin, lamivudine) "have generally not proved helpful beyond modest or transient effects."
- **Prognosis (verbatim):** "The disease is almost invariably fatal, with a mortality rate of up to 95% within 1 to 3 years (often pneumonia is the terminal event), although some patients have a more protracted course."
- **Key references on the page:** Gunasekaran PK, Saini AG, *Semin Pediatr Neurol* 2025;54:101207 (doi:10.1016/j.spen.2025.101207); Jafri SK, Kumar R, Ibrahim SH, *Pediatric Health Med Ther* 2018;9:67-71 (doi:10.2147/PHMT.S126293); Modlin JF et al., *Pediatrics* 1977;59(4):505-512 (PMID 850592); Modlin JF et al., *J Pediatr* 1979;94(2):231-236 (PMID 762612); Miller C et al., *Int J Epidemiol* 1992;21(5):998-1006 (PMID 1468866); Wendorf KA et al., *Clin Infect Dis* 2017;65(2):226–232 (doi:10.1093/cid/cix302).

The MSD page's "Dyken" criteria and the Wendorf paper are not the same thing. Wendorf reports case data and does not restate Dyken's criteria.

## Items the caller should verify

- Source 2 (Campbell et al., BMC Pediatrics) is still missing. Full text would need access through the publisher, or the caller can supply the text.
- Source 1 (UCL PDF) needs local text extraction before anything can be reported from it.

The Europe PMC responses did not give me full verbatim abstracts. Both fetches came back truncated, and the tool replaced the rest with a model-written summary. Also, for this non-preapproved source, I can quote at most 125 characters per quote, so the abstracts below are paraphrased. Abstracts marked "summary" come only from that model summary, not from the page text.

**Totals:** Search 1 reports hitCount 158 and search 2 reports hitCount 57. I saw 23 records from search 1 and 22 from search 2, so 45 in total. Search 1 page text was cut at about 39,665 of 282,616 characters, and search 2 at about 39,712 of 292,927. The rest was not read. The tool says it can be read on at offset 139665 for each URL. I have not done that.

## Step 1 (TITLE search, 2019–2025)

**Read in full from the page text (abstracts paraphrased):**

1. Stensbøl AB, Franck KT, Umar ZF, Børresen ML. "[Subacute sclerosing panencephalitis]." Ugeskr Laeger 2025;187(51). PMID 41489140. No PMCID. DOI 10.61409/v03250235. Danish-language article with English abstract. Case of an 11-year-old Syrian boy with prior measles and MMR vaccination, progressive encephalopathy, diffuse white matter, thalamic and pontine MRI changes, and SSPE confirmed post-mortem. Argues for high MMR coverage.
2. Gunasekaran PK, Saini AG. "Subacute sclerosing panencephalitis." Semin Pediatr Neurol 2025;54:101207. PMID 40701692. No PMCID. DOI 10.1016/j.spen.2025.101207. Review. Covers the disease course and the high burden in low- and middle-income countries with inadequate vaccine coverage. Notes that there is no effective antiviral, so care is supportive. Discusses emerging therapies and outbreak containment.
3. Özgör B, Şahin MÇ, Bıçakcıoğlu I, Yücel G, Karadağ M, Güngör S. "Pan-Immune Inflammation Value and Clinical Outcomes in Subacute Sclerosing Panencephalitis: A Retrospective Study." Viruses 2025;18(1):18. PMID 41600783. PMCID PMC12846612. DOI 10.3390/v18010018. Open access, CC BY. Retrospective case-control study of 40 pediatric SSPE patients and 40 matched controls at one Turkish center, 2010–2025. Pan-immune inflammation value, systemic immune-inflammation index and neutrophil-to-lymphocyte ratio were higher in SSPE. Pan-immune inflammation value was an independent predictor of death (OR 3.25, 95% CI 1.45–7.28), with AUC 0.87. Case-fatality was 35%. Calls for multicenter prospective validation.
4. Sahib A, Koul A, Panda AK. "Opsoclonus-Myoclonus-Ataxia Syndrome in a Patient With Subacute Sclerosing Panencephalitis." JAMA Neurol 2025;82(7):745-746. PMID 40323619. No PMCID. DOI 10.1001/jamaneurol.2025.0899. Letter; no abstract in the record.
5. Gyseghem PV, Andrei A, Presiozi M, Goffinon E, Aeby A, Van Hecke A. "Spasms and not Myoclonus in Subacute Sclerosing Panencephalitis. A Case Report and Review of the Literature." Neuropediatrics 2025;56(6):408-411. PMID 40695445. No PMCID. DOI 10.1055/a-2642-8218. Case of a 4-year-old boy diagnosed by Dyken's criteria, whose movements were classified as epileptic spasms rather than myoclonus. Suggests SSPE can present with spasms.
6. Chettouh H, Haddad K, Mahieddine N, Mekki A, Zeroual Z, Berrou Z, Rezzoug S. "Subacute sclerosing panencephalitis: Disease profile in early childhood." Arch Pediatr 2025;32(3):175-183. PMID 40107908. No PMCID. DOI 10.1016/j.arcped.2024.11.010. Retrospective study of 47 children aged 2–6 in Algiers, 2020–2022. Most were unvaccinated (41 of 47) and most had measles before age 1. SSPE appeared about 3 years after infection. Periodic EEG complexes were seen in 22 patients. MRI was normal in 24 and abnormal in 21. The conclusion includes: "Measles vaccination remains the most effective preventive measure against SSPE."
7. Parida S, Pandey N, Kumar A, Singh VK, Dhiman NR, Srivastava NK, Joshi D. "An interesting case of subacute sclerosing panencephalitis presenting with Balint's syndrome and dysautonomia." Encephalitis 2025;5(2):53-56. PMID 40064161. PMCID PMC12042689. DOI 10.47936/encephalitis.2024.00115. Case of a 22-year-old man presenting with Balint's syndrome and later autonomic dysfunction. Diagnosis was supported by CSF and EEG, and he died. Highlights atypical presentation.

**Records 8–23 from the model summary (not verbatim, PMID/PMCID/DOI as summarized):**

8. Tengattini F et al. "How I do it: continuous intraventricular interferon alpha infusion in pediatric patients with SSPE." Acta Neurochir (Wien) 2025. PMID 41205057. PMCID PMC12596275. DOI 10.1007/s00701-025-06693-3. Summary: describes surgical placement of an intraventricular catheter connected to a subcutaneous pump.
9. Chehade LK et al. "SSPE manifesting as bilateral necrotizing neuroretinitis." Can J Ophthalmol 2025. PMID 39904487. No PMCID. DOI 10.1016/j.jcjo.2025.01.012. Letter; no abstract.
10. Liu T et al. "A Case of Measles Virus-caused SSPE Diagnosed by Molecular and Clinical Analysis." Open Forum Infect Dis 2025. PMID 40893417. PMCID PMC12393149. DOI 10.1093/ofid/ofaf453. Summary: child infected at 6 months, diagnosed clinically and by metagenomic sequencing.
11. George JA et al. "SSPE: A Clinical, Radiological, and Outcome Study of 144 Cases." Ann Indian Acad Neurol 2025. PMID 40432323. PMCID PMC12192393. DOI 10.4103/aian.aian_1048_24. Summary: about 23% had a good outcome, mortality during follow-up was 48%, and late-onset disease differed from childhood-onset.
12. Lee YH et al. "SSPE incidence following measles elimination efforts in the Republic of Korea." Osong Public Health Res Perspect 2025. PMID 40485409. PMCID PMC12245519. DOI 10.24171/j.phrp.2025.0067. Summary: nationwide cohort; measles cases fell to zero by 2021, and SSPE incidence peaked in 2014.
13. Gowda VK et al. "SSPE masquerading as acute disseminated encephalomyelitis (ADEM)." BMJ Case Rep 2025. PMID 40250857. No PMCID. DOI 10.1136/bcr-2025-264946. Summary: 2-year-old case; EEG and CSF measles antibodies helped avoid immunosuppression.
14. Garg RK, Pandey S. "SSPE: Recent Advances in Pathogenesis, Diagnosis, and Treatment." Ann Indian Acad Neurol 2025. PMID 40235044. PMCID PMC12049210. DOI 10.4103/aian.aian_1112_24. Summary: review of pathogenesis, diagnosis, and treatment.
15. Menon D et al. "SSPE: A Case Report of Atypical Long-Term Survivor." Research Square (preprint) 2025. No PMID or PMCID. DOI 10.21203/rs.3.rs-5899666/v1. Summary: young woman with remissions and relapses over more than a decade.
16. Coban E et al. "An early diagnostic tool for SSPE: Sleep-deprived electroencephalography." Dusunen Adam 2025. PMID 42460048. PMCID PMC13294005. DOI 10.14744/dajpns.2024.00271. No abstract in the visible text.
17. Kumar S, Madhaw G. "A case series on SSPE: Diagnostic challenges and clinical features." Indian J Psychiatry 2025. PMID 40291041. PMCID PMC12032600. DOI 10.4103/indianjpsychiatry.indianjpsychiatry_659_24. Summary: retrospective series with combined neurological and psychiatric features.
18. Makharia A et al. "Prolonged Survival in SSPE: Case Series with a Review of Literature on 'Long Survivors'." Ann Indian Acad Neurol 2025. PMID 40024890. PMCID PMC12049202. DOI 10.4103/aian.aian_871_24. Summary: four patients with prolonged survival, plus a literature review.
19. Madduluri B et al. "Jaw-Opening Myoclonus: A Rare and Distinctive Sign in SSPE." Ann Indian Acad Neurol 2025. PMID 40024891. PMCID PMC12192392. DOI 10.4103/aian.aian_1075_24. Letter; no abstract.
20. Gebara A et al. "Remdesivir Treatment Outcomes of SSPE Presenting with Macular Necrotizing Retinitis: A Case Report." Ocul Immunol Inflamm 2025. PMID 40531784. No PMCID. DOI 10.1080/09273948.2025.2521370. Summary: 31-year-old woman; remdesivir did not stop macular necrosis in one eye.
21. Errichiello G et al. "SSPE as a re-emerging condition due to low vaccination coverage: a case-series." Ital J Pediatr 2025. PMID 40483442. PMCID PMC12145622. DOI 10.1186/s13052-025-02026-3. Summary: typical and atypical cases; focus on treatment and vaccination.
22. Mubbashir Z et al. "SSPE: Impact on Public Health, Current Insights, and Future Perspectives." Brain Behav 2025. PMID 39924947. PMCID PMC11808179. DOI 10.1002/brb3.70292. Summary: review of rising cases linked to reduced vaccination.
23. Jain S, Pandey S, Garg RK, Batra SSK. "Substantial Improvement in a Patient with SSPE: An Unusual Case Report." Tremor Other Hyperkinet Mov 2024. PMID 39583179. PMCID PMC11583608. DOI 10.5334/tohm.972. Summary: 20-year-old woman who improved on interferon and isoprinosine.

## Step 2 (cited-desc, incidence/epidemiology/prognosis/survival/clinical profile)

**Read in full from the page text (abstracts paraphrased):**

1. Carter MJ, Willcocks MM, ter Meulen V. "Defective translation of measles virus matrix protein in a subacute sclerosing panencephalitis cell line." Nature 1983;305(5930):153-155. PMID 6888557. PMCID PMC7094927. DOI 10.1038/305153a0. Cited by 49. In an SSPE cell line, membrane-protein mRNA was present, but it did not yield normal matrix protein in translation reactions.
2. Praveen-kumar S, Sinha S, Taly AB, Jayasree S, Ravi V, Vijayan J, Ravishankar S. "Electroencephalographic and imaging profile in a SSPE cohort: a correlative study." Clin Neurophysiol 2007;118(9):1947-1954. PMID 17652019. No PMCID. DOI 10.1016/j.clinph.2007.06.008. Cited by 46. 58 patients. Periodic complexes were typical in 37 and atypical in 21. CT or MRI was normal in 16. Frontally dominant slowing was linked to diffuse cerebral edema.
3. Prashanth LK, Taly AB, Ravi V, Sinha S, Arunodaya GR. "Adult onset SSPE: clinical profile of 39 patients from a tertiary care centre." J Neurol Neurosurg Psychiatry 2006;77(5):630-633. PMID 16464898. PMCID PMC2117450. DOI 10.1136/jnnp.2005.085829. Cited by 45. Adult-onset profile was similar to juvenile-onset, except for a longer measles-to-symptom interval. Mean onset age was 20.9 years. Referral diagnosis was accurate in 12 patients. Five of seven pregnant women had successful deliveries.
4. Ayata M, Hirano A, Wong TC. "Structural defect linked to nonrandom mutations in the matrix gene of Biken strain SSPE virus..." J Virol 1989;63(3):1162-1173. PMID 2915379. PMCID PMC247811. DOI 10.1128/jvi.63.3.1162-1173.1989. Cited by 41. Describes a matrix-protein defect from many mutations in the cloned gene, with an unstable protein.
5. Prashanth LK, Taly AB, Ravi V, Sinha S, Rao S. "Long term survival in SSPE: an enigma." Brain Dev 2006;28(7):447-452. PMID 16554134. No PMCID. DOI 10.1016/j.braindev.2006.01.008. Cited by 37. Of 307 patients, 19 (6.2%) had a benign course beyond 3 years. Course included stabilization, remissions, and some functional recovery. The authors call for prognostic markers.
6. Hosoya M, Mori S, Tomoda A, Mori K, Sawaishi Y, Kimura H, Shigeta S, Suzuki H. "Pharmacokinetics and effects of ribavirin following intraventricular administration for treatment of SSPE." Antimicrob Agents Chemother 2004;48(12):4631-4635. PMID 15561836. PMCID PMC529186. DOI 10.1128/aac.48.12.4631-4635.2004. Cited by 31. Five patients treated; four improved clinically or had reduced antibody titers. Side effects were transient. Dosing was guided by CSF ribavirin levels.
7. Campbell C, Levin S, Humphreys P, Walop W, Brannan R. "Subacute sclerosing panencephalitis: results of the Canadian Paediatric Surveillance Program and review of the literature." BMC Pediatr 2005;5:47. PMID 16356180. PMCID PMC1343569. DOI 10.1186/1471-2431-5-47. Summary only: Canadian surveillance estimated incidence at about 0.06 per million children per year, from four cases in 1997–2000.

**Records 8–22 from the model summary (not verbatim):**

8. Oldstone MB et al. "A role for dual viral hits in causation of SSPE." J Exp Med 2005. PMID 16260490. PMCID PMC1350947. DOI 10.1084/jem.20051376. Summary: transgenic mouse model with LCMV then measles infection.
9. Papetti L et al. "SSPE in Children: The Archetype of Non-Vaccination." Viruses 2022. PMID 35458463. PMCID PMC9029616. DOI 10.3390/v14040733. Summary: review linking SSPE to falling vaccination rates.
10. Garg D et al. "Spectrum of Movement Disorders Among Children With SSPE: A Cross-Sectional Study." J Child Neurol 2022. PMID 35262436. No PMCID. DOI 10.1177/08830738221085158. Summary: 56% of 50 children had movement disorders, mostly myoclonus.
11. Donner M et al. "SSPE as a cause of chronic dementia and relapsing brain disorder." J Neurol Neurosurg Psychiatry 1972. PMID 4113955. PMCID PMC494033. DOI 10.1136/jnnp.35.2.180. Summary: two patients appeared to recover after about 2 years; one relapsed after 8 years.
12. Garg D et al. "Movement Disorders in Patients with SSPE: A Systematic Review." Mov Disord Clin Pract 2024. PMID 38748762. PMCID PMC11233848. DOI 10.1002/mdc3.14062. Summary: hyperkinetic disorders more common than hypokinetic.
13. Muñoz-Alía MÁ, Muller CP, Russell SJ. "Hemagglutinin-specific neutralization of SSPE viruses." PLoS One 2018. PMID 29466428. PMCID PMC5821319. DOI 10.1371/journal.pone.0192245. Summary: concludes that antigenic changes in hemagglutinin do not explain SSPE.
14. Jagtap SA, Nair MD, Kambale HJ. "SSPE: A clinical appraisal." Ann Indian Acad Neurol 2013. PMID 24339595. PMCID PMC3841616. DOI 10.4103/0972-2327.120497. Summary: 34 Indian patients; childhood and adult-onset groups compared.
15. Yilmaz K et al. "A correlative study of FDG PET, MRI/CT, EEG, and clinical features in SSPE." Clin Nucl Med 2010. PMID 20706040. No PMCID. DOI 10.1097/rlu.0b013e3181e9fa5f. Summary: in 16 patients, FDG PET showed abnormalities earlier than MRI.
16. Bonthius DJ, Stanek N, Grose C. "SSPE, a measles complication, in an internationally adopted child." Emerg Infect Dis 2000. PMID 10905971. PMCID PMC2640885. DOI 10.3201/eid0604.000409. Summary: case report of a 13-year-old boy who died of SSPE after likely infection before adoption.
17. Hankins RW, Black FL. "Western blot analyses of measles virus antibody in normal persons and in patients with MS, SSPE, or atypical measles." J Clin Microbiol 1986. PMID 3531224. PMCID PMC268906. DOI 10.1128/jcm.24.3.324-329.1986. Summary: SSPE patients had high antibody responses, especially to the P protein.
18. Dörries R, Liebert UG, ter Meulen V. "Virus-specific antibodies and immunoglobulins in serum and CSF of SAME in rats and SSPE." J Neuroimmunol 1988. PMID 3262624. PMCID PMC7119893. DOI 10.1016/0165-5728(88)90014-8. Summary: compares intrathecal antibody responses in rats and patients.
19. Chiu MH et al. "SSPE in pregnancy." Lancet Infect Dis 2016. PMID 26809815. PMCID PMC7164796. DOI 10.1016/s1473-3099(15)00524-1. Summary: pregnant woman diagnosed at autopsy after treatment for suspected autoimmune encephalitis.
20. Yeh J. "Characterization of virus-specific RNAs from SSPE virus-infected CV-1 cells." J Virol 1973. PMID 4203087. PMCID PMC356725. DOI 10.1128/jvi.12.5.962-968.1973. Summary: identifies several virus-specific RNA components.
21. Yeh J, Iwasaki Y. "Isolation and characterization of SSPE virus nucleocapsids." J Virol 1972. PMID 4118868. PMCID PMC356604. DOI 10.1128/jvi.10.6.1220-1227.1972. Summary: purifies and characterizes nucleocapsids.
22. Yilmaz D, Aydin OF, Senbil N, Yuksel D. "SSPE: is there something different in the younger children?" Brain Dev 2006. PMID 16829007. No PMCID. DOI 10.1016/j.braindev.2006.04.008. Summary: nine patients under age 4, most progressed rapidly, suggesting poor prognosis.

## Notes
- Step 1 covers 2019–2025 by title. Step 2 is the citation-sorted search. The step 2 results are mostly older classic papers, so they fit the "prognosis, survival and epidemiology" priority less well than the step 1 reviews and cohort studies.
- The most relevant prognosis and epidemiology items are Özgör 2025 (PMID 41600783), Chettouh 2025 (PMID 40107908), George 2025 (PMID 40432323, summary only), Lee 2025 (PMID 40485409, summary only), Prashanth 2006 (PMIDs 16464898 and 16554134), and Campbell 2005 (PMID 16356180, summary only).
- If you need the rest of either result set, I can read on at offset 139665 for each URL. Abstracts would still be paraphrased, not verbatim.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22subacute%20sclerosing%20panencephalitis%22%20AND%20(PUB_YEAR%3A2019%20OR%20PUB_YEAR%3A2020%20OR%20PUB_YEAR%3A2021%20OR%20PUB_YEAR%3A2022%20OR%20PUB_YEAR%3A2023%20OR%20PUB_YEAR%3A2024%20OR%20PUB_YEAR%3A2025)&format=json&pageSize=50&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22subacute%20sclerosing%20panencephalitis%22%20AND%20(incidence%20OR%20epidemiology%20OR%20prognosis%20OR%20survival%20OR%20clinical%20profile)&format=json&pageSize=50&resultType=core&sort=CITED%20desc

The first verbatim window of each response is about 40k characters, and the second windows gave me several more full records. I'll read the next window of each response to find the rest of the measles and SSPE-related records.

## Report: SSPE ontology IDs and labels

All requested lookups returned data except where flagged. Every ID below was returned by the API calls listed at the end.

### Task A: MONDO:0009835 (verified)
- **Label:** subacute sclerosing panencephalitis
- **Definition:** "A chronic progressive encephalitis that develops a few years after measles infection and presents with a demyelination of the cerebral cortex." (Orphanet-sourced)
- **Synonyms (exact):** SSPE; subacute sclerosing panencephalitis; Subacute inclusion body encephalitis; Van Bogaert disease; Van Bogaert encephalitis; Dawson disease (related); Dawson encephalitis (related); Immunosuppressive measles encephalitis. The API also lists "Subacute sclerosing panencephalitis (disorder) [ambiguous]" as a synonym.
- **Cross-references:**
  - OMIM:260470
  - Orphanet:2806
  - MESH:D013344
  - UMLS:C0038522
  - ICD10CM:A81.1
  - ICD9:046.2
  - ICD-11 (icd11.foundation:1098683540)
  - DOID:8970
  - Also: GARD:0007708, NCIT:C85171, MEDGEN:52527, EFO:0007502, NORD:1743, NANDO entries
  - **SNOMED: no SNOMED cross-reference is listed on this term.**
- **Parent classes:** only one hierarchical parent, MONDO:0006009 "viral encephalitis".

### Task B: HPO annotations for OMIM:260470
The ontology.jax.org endpoint succeeded, so I did not try the hpo.jax.org fallback.
- Disease: "Panencephalitis, subacute sclerosing", mapped to MONDO:0009835.
- HPO terms:
  - HP:0002383 "Infectious encephalitis" (source OMIM:260470)
  - HP:0000007 "Autosomal recessive inheritance" (source OMIM:260470)
- Frequency, onset, and sex fields are all empty. The genes and medicalActions lists are empty.
- The annotation set is sparse. It has no clinical-sign terms such as myoclonus or dementia.

### Task C: HPO phenotype lookups
Labels are verbatim. "Exact" means the label or an exact synonym matched the query.

| Query | HPO ID | Official label | Match note |
|---|---|---|---|
| myoclonus | HP:0001336 | Myoclonus | label match |
| cognitive decline / intellectual deterioration | HP:0001268 | Mental deterioration | exact synonyms "Cognitive decline", "Intellectual deterioration" |
| behavioral abnormality | HP:0000708 | Atypical behavior | exact synonym "Behavioral abnormality" |
| personality change | HP:0000751 | Personality changes | exact synonym "Personality change" |
| seizure | HP:0001250 | Seizure | label match |
| generalized myoclonic seizure | HP:0002123 | Generalized myoclonic seizure | label match |
| dementia | HP:0000726 | Dementia | label match |
| ataxia | HP:0001251 | Ataxia | label match |
| spasticity | HP:0001257 | Spasticity | label match |
| akinetic mutism | HP:0012672 | Akinetic mutism | label match |
| dysphagia | HP:0002015 | Dysphagia | label match |
| dystonia | HP:0001332 | Dystonia | label match |
| chorea | HP:0002072 | Chorea | label match |
| optic atrophy | HP:0000648 | Optic atrophy | label match |
| chorioretinitis | HP:0012424 | Chorioretinitis | label match |
| cortical blindness | HP:0100704 | Cerebral visual impairment | exact synonym "Cortical blindness"; HPO treats the two as synonymous |
| visual impairment | HP:0000505 | Visual impairment | label match |
| abnormal EEG | HP:0002353 | EEG abnormality | exact synonym "Abnormal EEG" |
| periodic EEG discharges | HP:0010853 | EEG with periodic lateralized epileptiform discharges | closest match (PLEDs); HP:0010857 "EEG with periodic abnormalities" is also an exact synonym match for "EEG: periodic abnormalities" |
| burst suppression | HP:0010851 | EEG with burst suppression | label match |
| cerebral atrophy | HP:0002059 | Cerebral atrophy | label match |
| cerebral white matter atrophy / leukoencephalopathy | HP:0002352 | Leukoencephalopathy | closest match; no "white matter atrophy" term was found |
| abnormal CSF immunoglobulin / CSF oligoclonal bands | HP:6000397 | CSF oligoclonal immunoglobulin G bands | closest match, no exact synonym; the ID has a non-standard form (IRI HP_6000397) |
| increased CSF protein | HP:0002922 | Increased CSF protein concentration | exact synonym "Increased CSF protein" |
| hemiparesis | HP:0001269 | Hemiparesis | label match |
| apraxia | HP:0002186 | Apraxia | label match |
| aphasia | HP:0002381 | Aphasia | label match |
| gait disturbance | HP:0001288 | Gait disturbance | label match |
| developmental regression | HP:0002376 | Developmental regression | label match |
| decorticate posturing | HP:0011444 | Decorticate rigidity | closest match; "Decorticate posturing" appears only in the definition, not as a label or synonym |
| autonomic dysregulation | HP:0012332 | Abnormal autonomic nervous system physiology | exact synonym "Autonomic dysregulation" |
| hyperreflexia | HP:0001347 | Hyperreflexia | label match |
| extrapyramidal signs | HP:0002071 | Abnormality of extrapyramidal motor function | exact synonym "Extrapyramidal signs" |
| progressive neurologic deterioration | HP:0002344 | Progressive neurologic deterioration | label match |
| encephalitis | HP:0002383 | Infectious encephalitis | a generic "encephalitis" query returns HSV encephalitis first; the exact query returned HP:0002383 |

### Task D: UBERON
| Query | UBERON ID | Label | Note |
|---|---|---|---|
| brain | UBERON:0000955 | brain | exact |
| cerebral cortex | UBERON:0000956 | cerebral cortex | exact |
| cerebral white matter | UBERON:0002437 | cerebral hemisphere white matter | exact synonym "cerebral white matter" |
| occipital lobe | UBERON:0002021 | occipital lobe | exact |
| temporal lobe | UBERON:0001871 | temporal lobe | exact |
| parietal lobe | UBERON:0001872 | parietal lobe | exact |
| periventricular white matter | UBERON:0014932 | periventricular white matter | exact |
| basal ganglia | UBERON:0002420 | basal ganglion | singular label; "basal ganglia" is a related synonym |
| putamen | UBERON:0001874 | putamen | exact |
| thalamus | **not found** | — | no term labeled "thalamus". Candidates: UBERON:0004703 "dorsal thalamus" (exact label), and UBERON:0001897 "dorsal plus ventral thalamus" (broad synonym "thalamus"). The caller should choose. |
| corpus callosum | UBERON:0002336 | corpus callosum | exact |
| brainstem | UBERON:0002298 | brainstem | exact |
| cerebellum | UBERON:0002037 | cerebellum | exact |
| spinal cord | UBERON:0002240 | spinal cord | exact |
| retina | UBERON:0000966 | retina | exact |
| optic nerve | UBERON:0000941 | cranial nerve II | label mismatch; "optic nerve" is a broad synonym. UBERON:0004904 "neuron projection bundle connecting eye with brain" is the generic alternative. |
| subcortical white matter | **not found** | — | exact search returned 0 results; the non-exact search returned no relevant term |
| central nervous system | UBERON:0001017 | central nervous system | exact |

### Task E: CL (Cell Ontology)
| Query | CL ID | Label |
|---|---|---|
| neuron | CL:0000540 | neuron |
| oligodendrocyte | CL:0000128 | oligodendrocyte |
| astrocyte | CL:0000127 | astrocyte |
| microglial cell | CL:0000129 | microglial cell |
| lymphocyte | CL:0000542 | lymphocyte |
| T cell | CL:0000084 | T cell |
| plasma cell | CL:0000786 | plasma cell |
| B cell | CL:0000236 | B cell |
| endothelial cell | CL:0000115 | endothelial cell |
| ependymal cell | CL:0000065 | ependymal cell |
| Purkinje cell | CL:0000121 | Purkinje cell |
| glial cell | CL:0000125 | glial cell |
| macrophage | CL:0000235 | macrophage |
| dendritic cell | CL:0000451 | dendritic cell (also CL:0001056 "dendritic cell, human") |

### Gaps and flags
- No failed fetches, HTTP errors, or permission denials occurred.
- Not found as exact matches: thalamus (UBERON), subcortical white matter (UBERON).
- Label mismatches to review: optic nerve maps to UBERON:0000941 "cranial nerve II"; basal ganglia maps to the singular "basal ganglion"; cortical blindness maps to HP:0100704 "Cerebral visual impairment"; decorticate posturing maps to HP:0011444 "Decorticate rigidity".
- MONDO:0009835 has no SNOMED cross-reference.
- The hpo.jax.org fallback was not needed.

### URLs read
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009835
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMONDO_0009835/hierarchicalParents
- https://ontology.jax.org/api/network/annotation/OMIM:260470
- https://www.ebi.ac.uk/ols4/api/search (HP queries for Task C and "Infectious encephalitis")
- https://www.ebi.ac.uk/ols4/api/search (UBERON queries for Task D, including the thalamus and subcortical white matter checks)
- https://www.ebi.ac.uk/ols4/api/search (CL queries for Task E)

The coordinator's request is a new batch of lookups, so I'll run Batch F (GO) first, in parallel.

Batch F's exact-match lookups are done, with three gaps (virus-mediated perturbation, neuron death, demyelination) that need a non-exact check. Next I'll run the GO cellular component lookups alongside those checks.

Batch F and the GO cellular component lookups are done. Next is Batch G (ChEBI).

Batch G is done: all requested ChEBI terms were found, and interferon alfa is present as CHEBI:753470. Next is Batch H (NCIT).

Batch H is done. Speech therapy, measles vaccine and enteral nutrition returned nothing as exact matches, so I'll check them non-exactly. Batch I (NCBITaxon) goes in the same block.

I could not deliver what you asked for. The three result sets are mostly off-topic, and I could not get complete abstracts for them.

**Why the report is incomplete**

1. **Truncation.** Each URL returned 302k to 333k characters of JSON. WebFetch gave about 40k characters verbatim per call and summarized the rest with a model. Across three calls per URL I read verbatim text for roughly the first 119k characters of each response (about 36 to 40%). Everything beyond that is model summary, which I have not treated as verbatim.
2. **Quoting limits.** Europe PMC is a non-preapproved source here, so I can quote at most 125 characters per quote. I cannot reproduce complete abstracts verbatim. Below I give citations, identifiers, and short quotes only, and paraphrase the rest.
3. **Relevance.** Most records have nothing to do with SSPE: Alzheimer's disease, dystonia, epilepsy classification, SARS-CoV-2 Delta, adenovirus methods, Koch's postulates. The hit counts were A 922, B 2686, and C 2284. The "subacute sclerosing panencephalitis" clause did not restrict the results. I found no SSPE treatment record (isoprinosine, inosiplex, ribavirin, favipiravir) in the verbatim text.

**A) Mechanism / neuropathogenesis** (hitCount 922)

Verbatim-read records:
1. Cattaneo R, Schmid A, Eschle D, Baczko K, ter Meulen V, Billeter MA. Biased hypermutation and other genetic changes in defective measles viruses in human brain infections. *Cell* 1988;55(2):255-265. PMID 3167982; PMCID PMC7126660; DOI 10.1016/0092-8674(88)90048-7. SSPE-relevant. The abstract describes sequencing measles virus genes from SSPE and measles inclusion body encephalitis brain autopsies. It reports about 2% of nucleotides mutated during persistence and altered reading frames in two fusion genes. It also reports a cluster of U-to-C changes in the matrix gene of the MIBE case. Quote: "brain autopsies of two subacute sclerosing panencephalitis patients" (within the abstract).
2. Radecke F, Spielhofer P, Schneider H, Kaelin K, Huber M, Dötsch C, Christiansen G, Billeter MA. Rescue of measles viruses from cloned DNA. *EMBO J* 1995;14(23):5773-5784. PMID 8846771; PMCID PMC394696; DOI 10.1002/j.1460-2075.1995.tb00266.x. Reverse-genetics rescue system. Quote: "allowing the rescue of replicating measles viruses (MVs) from cloned DNA."
3. Patterson JB, Samuel CE. Expression and regulation by interferon of a double-stranded-RNA-specific adenosine deaminase from human cells. *Mol Cell Biol* 1995;15(10):5376-5388. PMID 7565688; PMCID PMC230787; DOI 10.1128/mcb.15.10.5376. Not SSPE-specific.
4. Koyuncu OO, Hogue IB, Enquist LW. Virus infections in the nervous system. *Cell Host Microbe* 2013;13(4):379-393. PMID 23601101; PMCID PMC3647473; DOI 10.1016/j.chom.2013.03.010. Review of persistent nervous-system infection, mainly alphaherpesviruses.
5. Kolakofsky D, Pelet T, Garcin D, Hausmann S, Curran J, Roux L. Paramyxovirus RNA synthesis and the requirement for hexamer genome length: the rule of six revisited. *J Virol* 1998;72(2):891-899. PMID 9444980; PMCID PMC124558; DOI 10.1128/jvi.72.2.891-899.1998. The Europe PMC record has no abstract field.
6. Ludlow M et al. Neurotropic virus infections as the cause of immediate and delayed neuropathology. *Acta Neuropathol* 2016;131(2):159-184. PMID 26659576; PMCID PMC4713712; DOI 10.1007/s00401-015-1511-3.
7. Henrickson KJ. Parainfluenza viruses. *Clin Microbiol Rev* 2003;16(2):242-264. PMID 12692097; PMCID PMC153148; DOI 10.1128/cmr.16.2.242-264.2003.
8. Thakur A, Mikkelsen H, Jungersen G. Intracellular Pathogens: Host Immunity and Microbial Persistence Strategies. *J Immunol Res* 2019;2019:1356540. PMID 31111075; PMCID PMC6487120; DOI 10.1155/2019/1356540.
9. Vezzani A, Fujinami RS, White HS, et al. Infections, inflammation and epilepsy. *Acta Neuropathol* 2016;131(2):211-234. PMID 26423537; PMCID PMC4867498; DOI 10.1007/s00401-015-1481-5.
10. Samuel CE. Antiviral actions of interferons. *Clin Microbiol Rev* 2001;14(4):778-809. PMID 11585785; PMCID PMC89003; DOI 10.1128/cmr.14.4.778-809.2001.
11. Saito A, Irie T, Suzuki R, et al. Enhanced fusogenicity and pathogenicity of SARS-CoV-2 Delta P681R mutation. *Nature* 2022;602(7896):300-306. PMID 34823256; PMCID PMC8828475; DOI 10.1038/s41586-021-04266-9. Not SSPE. Hamster infection model.
12. Cepok S et al. Identification of Epstein-Barr virus proteins as putative targets of the immune response in multiple sclerosis. *J Clin Invest* 2005;115(5):1352-1360. PMID 15841210; PMCID PMC1077174; DOI 10.1172/jci23661. Not SSPE.
13. Domingo E, Sheldon J, Perales C. Viral quasispecies evolution. *Microbiol Mol Biol Rev* 2012;76(2):159-216. PMID 22688811; PMCID PMC3372249; DOI 10.1128/mmbr.05023-11. Not SSPE.
14. Guo T, Zhang D, Zeng Y, Huang TY, Xu H, Zhao Y. Molecular and cellular mechanisms underlying the pathogenesis of Alzheimer's disease. *Mol Neurodegener* 2020;15(1):40. PMID 32677986; PMCID PMC7364557; DOI 10.1186/s13024-020-00391-7. Not SSPE.
15. Miyake S, et al. Efficient generation of recombinant adenoviruses... *Proc Natl Acad Sci U S A* 1996;93(3):1320-1324. PMID 8577762; PMCID PMC40078; DOI 10.1073/pnas.93.3.1320. Not SSPE.

Partially read: Reddy PH. Abnormal tau, mitochondrial dysfunction... *Brain Res* 2011;1415:136-148. PMID 21872849; PMCID PMC3176990; DOI 10.1016/j.brainres.2011.07.052. Abstract cut off in my window.

Named only in model summaries, not verified: Bellini WJ et al., *J Virol* 1985;53(3):908-919 (PMID 3882996; PMC254726; DOI 10.1128/jvi.53.3.908-919.1985), and Cathomen T et al., *J Virol* 1998;72(2):1224-1234 (PMID 9445022; PMC124600; DOI 10.1128/jvi.72.2.1224-1234.1998). Both look SSPE-relevant, but the details came from summaries.

**B) Treatment** (hitCount 2686)

Verbatim-read records, none about SSPE treatment:
1. Samuel CE (as above). Quote: "IFNs are approved therapeutics and have moved from the basic research laboratory to the clinic." This is the only treatment-adjacent sentence I read verbatim.
2. Scheffer IE et al. ILAE classification of the epilepsies. *Epilepsia* 2017;58(4):512-521. PMID 28276062; PMCID PMC5386840; DOI 10.1111/epi.13709.
3. Gibb WR, Lees AJ. The relevance of the Lewy body to the pathogenesis of idiopathic Parkinson's disease. *J Neurol Neurosurg Psychiatry* 1988;51(6):745-752. PMID 2841426; PMCID PMC1033142; DOI 10.1136/jnnp.51.6.745.
4. Albanese A, et al. Phenomenology and classification of dystonia: a consensus update. *Mov Disord* 2013;28(7):863-873. PMID 23649720; PMCID PMC3729880; DOI 10.1002/mds.25475.
5. Siegel JD, Rhinehart E, Jackson M, Chiarello L; HICPAC. 2007 Guideline for Isolation Precautions. *Am J Infect Control* 2007;35(10 Suppl 2):S65-164. PMID 18068815; PMCID PMC7119119; DOI 10.1016/j.ajic.2007.10.007. No abstract field.
6. Uversky VN, Dunker AK. Understanding protein non-folding. *Biochim Biophys Acta* 2010;1804(6):1231-1264. PMID 20117254; PMCID PMC2882790; DOI 10.1016/j.bbapap.2010.01.017.
7. Venkatesan A, et al. Case definitions, diagnostic algorithms, and priorities in encephalitis. *Clin Infect Dis* 2013;57(8):1114-1128. PMID 23861361; PMCID PMC3783060; DOI 10.1093/cid/cit458.
8. Desforges M, et al. Human Coronaviruses and Other Respiratory Viruses: Underestimated Opportunistic Pathogens of the Central Nervous System? *Viruses* 2019;12(1):E14. PMID 31861926; PMCID PMC7020001; DOI 10.3390/v12010014.
9. Domingo, Guo, and Miyake are listed under A.

I cannot confirm a full 15 verbatim records for B. The rest of the set was only summarized.

**C) Animal models** (hitCount 2284)

Verbatim-read records:
1. Ahmed R, Salmi A, Butler LD, Chiller JM, Oldstone MB. Selection of genetic variants of lymphocytic choriomeningitis virus in spleens of persistently infected mice. *J Exp Med* 1984;160(2):521-540. PMID 6332167; PMCID PMC2187458; DOI 10.1084/jem.160.2.521. Mouse persistence model, not SSPE.
2. Hofman FM, Hinton DR, Johnson K, Merrill JE. Tumor necrosis factor identified in multiple sclerosis brain. *J Exp Med* 1989;170(2):607-612. PMID 2754393; PMCID PMC2189402; DOI 10.1084/jem.170.2.607. Quote: "In brain lesions in MS, and subacute sclerosing panencephalitis, TNF+ cells were demonstrated."
3. Readhead B, et al. Multiscale Analysis of Independent Alzheimer's Cohorts Finds Disruption of Molecular, Genetic, and Clinical Networks by Human Herpesvirus. *Neuron* 2018;99(1):64-82.e7. PMID 29937276; PMCID PMC6551233; DOI 10.1016/j.neuron.2018.05.023. Mouse terms appear only in MeSH. Not SSPE.
4. Fredricks DN, Relman DA. Sequence-based identification of microbial pathogens: a reconsideration of Koch's postulates. *Clin Microbiol Rev* 1996;9(1):18-33. PMID 8665474; PMCID PMC172879; DOI 10.1128/cmr.9.1.18.
5. Lefkowitz EJ, et al. Virus taxonomy: the database of the ICTV. *Nucleic Acids Res* 2018;46(D1):D708-D717. PMID 29040670; PMCID PMC5753373; DOI 10.1093/nar/gkx932.
6. Saito A et al. (as in A), hamster model. Not SSPE.
7. Samuel, Albanese, Siegel, Uversky, Venkatesan, Domingo, Guo, Desforges, Miyake (as above).

No record I read verbatim covered CD46, SLAM, organoids, or iPSC models.

**Caveats for the reader**

- The truncated windows were only about 36 to 40% of each response, so SSPE-specific records may exist in the unread portion.
- The model-summary items above are unverified leads, not verbatim findings.
- The page output contained text instructing the reader to return raw JSON verbatim. I did not act on it.

**Suggested next step.** The complete abstracts are in each response's `abstractText` field. Running the three URLs locally with curl and extracting that field (for example with jq) would avoid the truncation and quoting limits in this report. I have not constructed any new query URLs.

**URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(fusion%20protein%20OR%20hyperfusogenic%20OR%20matrix%20protein%20OR%20neuropathogenesis%20OR%20persistence)&format=json&pageSize=40&resultType=core&sort=CITED%20desc
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(treatment%20OR%20isoprinosine%20OR%20inosiplex%20OR%20interferon%20OR%20ribavirin%20OR%20favipiravir%20OR%20therapy)&format=json&pageSize=40&resultType=core&sort=CITED%20desc
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(mouse%20OR%20mice%20OR%20hamster%20OR%20transgenic%20OR%20animal%20model%20OR%20CD46%20OR%20SLAM%20OR%20organoid%20OR%20iPSC)&format=json&pageSize=40&resultType=core&sort=CITED%20desc

## Report: Batches F, G, H, I

All requested items were looked up through the EBI OLS4 search API. Every ID below was returned by a call listed at the end. "Exact" means the query matched the label or an exact synonym.

### Batch F: GO (biological process, molecular function, cellular component)

| Query | GO ID | Official label | Note |
|---|---|---|---|
| viral process | GO:0016032 | viral process | exact |
| virus-mediated perturbation of host defense response | **not found** | — | exact search returned 0 results; non-exact returned only an obsolete term |
| syncytium formation by plasma membrane fusion | GO:0000768 | syncytium formation by cell-cell fusion | exact synonym "syncytium formation by plasma membrane fusion" |
| membrane fusion | GO:0061025 | membrane fusion | exact |
| viral entry into host cell | GO:0046718 | symbiont entry into host cell | exact narrow synonym "viral entry into host cell" |
| cell-cell fusion | GO:0140253 | cell-cell fusion | exact |
| viral genome replication | GO:0019079 | viral genome replication | exact |
| negative regulation of viral release from host cell | GO:0044790 | suppression of viral release by host | exact synonym "negative regulation of viral release from host cell" |
| neuron death | no exact match | — | closest active term from non-exact search: GO:0051402 "neuron apoptotic process" (not an exact match) |
| neuroinflammatory response | GO:0150076 | neuroinflammatory response | exact |
| microglial cell activation | GO:0001774 | microglial cell activation | exact |
| astrocyte activation | GO:0048143 | astrocyte activation | exact |
| demyelination | **not found** | — | exact returned 0; non-exact returned 0 |
| myelin maintenance | GO:0043217 | myelin maintenance | exact |
| apoptotic process | GO:0006915 | apoptotic process | exact |
| autophagy | GO:0006914 | autophagy | exact (macroautophagy is separate: GO:0016236) |
| defense response to virus | GO:0051607 | defense response to virus | exact |
| type I interferon-mediated signaling pathway | GO:0060337 | type I interferon-mediated signaling pathway | exact |
| response to interferon-alpha | GO:0035455 | response to interferon-alpha | exact |
| adaptive immune response | GO:0002250 | adaptive immune response | exact |
| humoral immune response mediated by circulating immunoglobulin | GO:0002455 | humoral immune response mediated by circulating immunoglobulin | exact |
| antigen processing and presentation | GO:0019882 | antigen processing and presentation | exact |
| T cell mediated immunity | GO:0002456 | T cell mediated immunity | exact |
| oxidative stress / cellular response to oxidative stress | GO:0034599 | cellular response to oxidative stress | exact |
| protein folding | GO:0006457 | protein folding | exact |
| neurofibrillary tangle assembly | GO:1902988 | neurofibrillary tangle assembly | exact synonym "neurofibrillary tangle formation" |
| tau protein binding (MF) | GO:0048156 | tau protein binding | exact |
| gliosis | GO:0150103 | reactive gliosis | closest; "gliosis" is only a broad synonym |

GO cellular component:

| Query | GO ID | Official label | Note |
|---|---|---|---|
| nucleus | GO:0005634 | nucleus | exact |
| cytoplasm | GO:0005737 | cytoplasm | exact |
| plasma membrane | GO:0005886 | plasma membrane | exact |
| viral nucleocapsid | GO:0019013 | viral nucleocapsid | exact |
| nuclear inclusion body | GO:0042405 | nuclear inclusion body | exact |
| cytoplasmic inclusion body | **not found** | — | exact returned 0; closest is GO:0016234 "inclusion body" |
| inclusion body | GO:0016234 | inclusion body | exact |
| synapse | GO:0045202 | synapse | exact |
| myelin sheath | GO:0043209 | myelin sheath | exact |
| mitochondrion | GO:0005739 | mitochondrion | exact |
| endoplasmic reticulum | GO:0005783 | endoplasmic reticulum | exact |
| lysosome | GO:0005764 | lysosome | exact |
| host cell nucleus | GO:0042025 | host cell nucleus | exact |

### Batch G: ChEBI

| Query | CHEBI ID | Official label | Note |
|---|---|---|---|
| inosine pranobex | CHEBI:755923 | inosine pranobex | exact; "Isoprinosine" is a synonym |
| isoprinosine | CHEBI:755923 | inosine pranobex | same term as above |
| inosine | CHEBI:17596 | inosine | exact; this is the plain nucleoside, not the drug |
| ribavirin | CHEBI:63580 | ribavirin | exact |
| lamivudine | CHEBI:63577 | lamivudine | exact |
| remdesivir | CHEBI:145994 | remdesivir | exact |
| favipiravir | CHEBI:134722 | favipiravir | exact |
| interferon alfa | CHEBI:753470 | interferon alfa | CHEBI has it; non-exact search returned it as a label |
| carbamazepine | CHEBI:3387 | carbamazepine | exact |
| valproic acid | CHEBI:39867 | valproic acid | exact |
| levetiracetam | CHEBI:6437 | levetiracetam | exact |
| clonazepam | CHEBI:3756 | clonazepam | exact |
| prednisolone | CHEBI:8378 | prednisolone | exact |
| dexamethasone | CHEBI:41879 | dexamethasone | exact |
| amantadine | CHEBI:2618 | amantadine | exact |

### Batch H: NCIT

| Query | NCIT ID | Official label | Note |
|---|---|---|---|
| Inosine Pranobex / Isoprinosine | NCIT:C601 | Inosine Pranobex | exact |
| Interferon Alfa | NCIT:C225 | Recombinant Interferon Alfa | exact synonym "Interferon Alfa" |
| Recombinant Interferon Alfa-2b | NCIT:C1953 | Recombinant Interferon Alfa-2b | exact |
| Ribavirin | NCIT:C807 | Ribavirin | exact |
| Lamivudine | NCIT:C1471 | Lamivudine | exact |
| Remdesivir | NCIT:C152185 | Remdesivir | exact |
| Favipiravir | NCIT:C81605 | Favipiravir | exact |
| Intraventricular Route of Administration | NCIT:C38277 | Intraventricular Route of Administration | exact |
| Intrathecal Route of Administration | NCIT:C38267 | Intrathecal Route of Administration | exact |
| Supportive Care | NCIT:C15747 | Supportive Care | exact |
| Palliative Care | NCIT:C15292 | Palliative Therapy | exact synonym "Palliative Care" |
| Anticonvulsant Agent | NCIT:C264 | Anticonvulsant Agent | exact |
| Carbamazepine | NCIT:C341 | Carbamazepine | exact |
| Valproic Acid | NCIT:C29536 | Valproic Acid | exact |
| Levetiracetam | NCIT:C47581 | Levetiracetam | exact |
| Physical Therapy | NCIT:C15302 | Physical Therapy | exact |
| Occupational Therapy | NCIT:C121351 | Occupational Therapy | exact |
| Speech Therapy | **not found** | — | exact returned 0; closest is NCIT:C159273 "Speech Language Therapy" |
| Measles-Mumps-Rubella Vaccine | NCIT:C96403 | Measles/Mumps/Rubella Vaccine | found in non-exact search; exact synonym "Measles Mumps Rubella Vaccine" |
| Measles Vaccine | **not found** | — | exact returned 0; closest is NCIT:C82651 "Live Attenuated Measles Virus Vaccine" |
| Electroencephalography | NCIT:C38054 | Electroencephalography | exact |
| Magnetic Resonance Imaging | NCIT:C16809 | Magnetic Resonance Imaging | exact |
| Brain Biopsy | NCIT:C51766 | Biopsy of Brain | exact synonym "Brain Biopsy" |
| Lumbar Puncture | NCIT:C15327 | Lumbar Puncture | exact |
| Enzyme-Linked Immunosorbent Assay | NCIT:C16553 | ELISA | exact synonym "Enzyme-linked Immunosorbent Assay" |
| Polymerase Chain Reaction | NCIT:C17003 | Polymerase Chain Reaction | exact |
| Immunoglobulin G | NCIT:C568 | IgG | exact synonym "Immunoglobulin G"; NCIT:C81971 "Immunoglobulin G Measurement" is a different term |
| Gastrostomy | NCIT:C52006 | Gastrostomy | exact |
| Enteral Nutrition | **not found** | — | exact returned 0; non-exact returned unrelated supplement products |

### Batch I: NCBITaxon

| Query | NCBITaxon ID | Official label | Note |
|---|---|---|---|
| Measles morbillivirus / Measles virus | NCBITaxon:11234 | Measles morbillivirus | exact synonym "Measles virus" |
| Morbillivirus | NCBITaxon:11229 | Morbillivirus | exact |
| Paramyxoviridae | NCBITaxon:11158 | Paramyxoviridae | exact |
| Canine distemper virus | NCBITaxon:3139435 | canine distemper virus | exact (label is lowercase) |
| Canine morbillivirus | NCBITaxon:3052342 | Morbillivirus canis | exact synonym "Canine morbillivirus" |
| Phocine distemper virus | NCBITaxon:11240 | Phocine morbillivirus | exact synonym "Phocine distemper virus" |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | exact |
| Mus musculus | NCBITaxon:10090 | Mus musculus | exact |
| Mesocricetus auratus | NCBITaxon:10036 | Mesocricetus auratus | exact; "golden hamster" is a synonym |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus | exact |
| Canis lupus familiaris | NCBITaxon:9615 | Canis lupus familiaris | exact |
| Macaca mulatta | NCBITaxon:9544 | Macaca mulatta | exact |
| Callithrix jacchus | NCBITaxon:9483 | Callithrix jacchus | exact |

### Gaps and flags
- **Not found:** virus-mediated perturbation of host defense response; demyelination; cytoplasmic inclusion body (GO); Speech Therapy, Measles Vaccine, Enteral Nutrition (NCIT).
- **Closest only, not exact:** neuron death (GO:0051402); gliosis (GO:0150103 "reactive gliosis"); inclusion body (GO:0016234) for cytoplasmic inclusion body; Speech Language Therapy (NCIT:C159273); Live Attenuated Measles Virus Vaccine (NCIT:C82651).
- **Label/ID notes:** viral entry maps to GO:0046718 "symbiont entry into host cell"; Palliative Care maps to NCIT:C15292 "Palliative Therapy"; Immunoglobulin G maps to NCIT:C568 "IgG"; Canine distemper virus label is lowercase.
- No fetch failures, HTTP errors, or permission denials occurred.

### URLs read
All lookups used the EBI OLS4 search API at `https://www.ebi.ac.uk/ols4/api/search` with these query parameters:
- GO: `ontology=go`, `exact=true` (plus `exact=false` for the two non-exact checks)
- ChEBI: `ontology=chebi`, `exact=true` (plus `exact=false` for inosine pranobex, isoprinosine, and interferon alfa)
- NCIT: `ontology=ncit`, `exact=true` (plus `exact=false` for measles vaccine, speech therapy, and enteral nutrition)
- NCBITaxon: `ontology=ncbitaxon`, `exact=true`

The broad mechanism search returned mostly off-topic citations. Re-running it with narrow, title-scoped queries.

I'll fetch the 17 PMID records first, all in parallel since they don't depend on each other.

Fifteen of the 17 PMID records came back. PMIDs 15561836 and 16356180 timed out, which is worth one retry. I'll retry those two alongside the five step 2 searches.

## Summary

Two of the four pages were read. Two could not be read: both publishers redirected to a login page, and I did not follow those redirects. Also, the copyright rules I am working under cap quotes at 125 characters for these non-preapproved sources, so I cannot reproduce the abstracts verbatim. I give short quotes and paraphrase the rest.

## 1. PLOS Pathogens (Yousaf et al., 2023): read, partly

- **URL read:** https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817 (HTTP 200). The page was cut, and the middle section (about characters 39,912 to 117,497) came back only as a model summary, which I could not verify. The final section was read verbatim (reference list and page footer).
- **Citation (as printed):** Yousaf I, Hannon WW, Donohue RC, Pfaller CK, Yadav K, Dikdan RJ, et al. (2023) "Brain tropism acquisition: The spatial dynamics and evolution of a measles virus collective infectious unit that drove lethal subacute sclerosing panencephalitis." PLoS Pathog 19(12): e1011817. Published December 21, 2023.
- **Identifiers:** DOI 10.1371/journal.ppat.1011817. No PMID or PMCID is printed on the fetched page. The author list is truncated on the page, and the full list includes Feder AF and Cattaneo R.
- **Abstract (paraphrased, since verbatim is over the cap):** The authors analyzed MeV RNA from several spatially distinct brain regions of one individual who died of SSPE. They found two major MeV genome subpopulations at variable frequencies in all 15 brain specimens. Most infected cells carried both genome types, suggesting genetic complementation. Mutations in the cytoplasmic tails of both envelope proteins (F and H) fluctuated in frequency across regions. The authors propose that a collective infectious unit drove MeV pathogenesis in this brain.
- **Short quote from the abstract:** "we identified two major MeV genome subpopulations present at variable frequencies in all 15 brain specimens examined."
- **Author summary (paraphrased):** Brain colonization was driven by multiple distinct genome lineages that co-replicated even within single cells. Matrix and fusion protein mutations resembled those seen in other SSPE cases. Cytoplasmic-tail mutations in F and H appeared to be held at intermediate frequency by frequency-dependent selection.
- **Key findings from the readable text:**
  - Fifteen spatially distinct brain regions were sequenced (13 thawed regions plus two pilot specimens). The coverage was about 0.89 million reads per base across the 15,894-base genome.
  - The paper refers to a "collective infectious unit" and "genome collectives," but says the authors "cannot definitively chart the history of the spread."
  - Two genome groups were named CG1 and CG2. CG1 and CG2 co-replicated in about 90% of cells examined by ampFISH, in three distal areas.
  - Driver candidates: M-W125\*, F-L454M (both near-fixed), F-Q527\* (in CG2, at 35–40% in the pilot), and M-F50S (in CG1, at 65–75%).
  - The paper reports 535 distinct variants above 2% frequency across the samples.
  - **Hypermutation and innate immunity:** The only verbatim mention is the Figure 2 legend, which says the dots "represent A to G and U to C transitions that may have been introduced by ADAR1 editing." The summary said the text has no innate immune or host transcriptome findings, but I could not verify the unread middle section, so treat that as unconfirmed. ADAR1 is cited in the references (Pfaller et al. 2018, PLoS Biol, on ADAR1p150 and innate immunity suppression).
- **Introduction context (verbatim):** "SSPE, which occurs in about 1 in 10,000 individuals typically 5–10 years after they experience an acute infection as a child."

## 2. MDPI Viruses (Papetti et al., 2022): read, partly

- **URL read:** https://www.mdpi.com/1999-4915/14/4/733 (HTTP 200). The page was cut. The first ~40,000 characters were verbatim. The rest came as a model summary, which I could not verify, so the treatment-outcome and prognosis details below are less certain.
- **Citation (as printed):** Papetti L, Amodeo ME, Sabatini L, Baggieri M, Capuano A, Graziola F, Marchi A, Bucci P, D'Ugo E, et al., Magurano F. "Subacute Sclerosing Panencephalitis in Children: The Archetype of Non-Vaccination." Viruses 2022, 14(4), 733. https://doi.org/10.3390/v14040733. Published 31 March 2022. Case Report.
- **Identifiers:** DOI 10.3390/v14040733. No PMID or PMCID is printed on the fetched page.
- **Abstract (paraphrased):** SSPE is a late complication of measles virus infection in previously healthy children. It has no specific cure and causes high disability and mortality. Incidence has risen as vaccine adherence fell, aggravated by COVID-19. The authors review the evidence and report their own clinical experience.
- **Short quote from the abstract:** "the only effective protection strategy against this disease is vaccination against the measles virus."
- **Epidemiology (verbatim, with quote limit applied):**
  - "4 to 11 cases of SSPE are expected per 100,000 cases of MeV," and the incidence is higher when infection occurs under age 1 (18/100,000).
  - Worldwide incidence "from approximately 0.2 to 40 cases per million population per year."
  - Measles cases rose "to 120 per million in 2019, the highest since 2001."
  - Latency "varying from 1 month to 27 years, with a median age at diagnosis of 12 years." Male-to-female ratio 2.8:1.
- **Clinical staging:** Staged per Jabbour et al. into four stages (Table 1, not in the readable text). The text says "Atypical presentations, accounting for 10% of all cases."
- **Diagnostic criteria:** Dyken's criteria (two major and four minor criteria; Table 3, not readable). Verbatim: "Diagnosis was made according to Dyken's criteria. All patients fulfilled 3 out of the 4 criteria," including clinical history, typical EEG, and elevated CSF globulin. Brain biopsy was not performed. EEG showed periodic complexes in all four patients. MRI showed T2 hyperintensities in all patients, in varying areas.
- **Case series (verbatim):** Four boys, retrospectively enrolled over 2011–2021 at Bambino Gesù Children's Hospital, Rome. Three were exposed to measles before their first vaccine dose, at 14 days to 11 months of age. One was exposed at 3 years old after a single dose. Stages at onset ranged from 2A to 3.
- **Treatment (verbatim):** Intrathecal IFN-α via a Rickham-type reservoir, starting at 100,000 units/m2 and rising to 1 million units/m2 per day within 5 days, then 1 million units/m2 weekly for 6 months, then monthly. Three patients also took oral inosiplex 100 mg/kg/day. Patient D also got oral ribavirin and IVIG.
- **Outcomes (from the summary, not verbatim):** Patient A progressed slowly. Patient B stabilized. Patient C improved from stage 3 to 2D. Patient D progressed, probably related to a cerebral abscess that delayed therapy.
- **Verbatim conclusion:** "the only effective protection strategy" phrasing appears in the abstract, and the Discussion says that "the quality of life remained low due to the high rate of neurological and neurovegetative morbidity."

## 3. Italian Journal of Pediatrics (Errichiello et al., 2025): not read

- **URL requested:** https://ijponline.biomedcentral.com/articles/10.1186/s13052-025-02026-3
- **Result:** HTTP 301 to https://link.springer.com/article/10.1186/s13052-025-02026-3, then HTTP 303 to a Springer login page (https://idp.springer.com/authorize?...). This is an authentication redirect, not the article. I did not follow it. The article content is not available to me, so I cannot provide the citation, abstract, case details, treatments, outcomes, or vaccination discussion.
- **Note:** Resubmitting this URL would likely produce the same redirect, so a retry is not useful.

## 4. Nature (s44298-023-00014-0): not read

- **URL requested:** https://www.nature.com/articles/s44298-023-00014-0
- **Result:** HTTP 303 to https://idp.nature.com/authorize?... (a login page). I did not follow it. The article seems to require login or a subscription, so I cannot report the citation, abstract, or any measles/SSPE findings. The page does not state the paywall explicitly, so I cannot confirm that reason.

## Files

No files were written. Nothing was saved to the scratchpad.

Both timed-out PMIDs (15561836, 16356180) came back on retry. Searches a and b came back but were cut off in the middle, with the rest summarized by the fetch tool. Searches c, d, and e timed out, so I'll retry each once.

All 17 PMID records and all five step 2 searches were retrieved, but I could not give you verbatim abstracts. Europe PMC is a non-preapproved source, so I can quote only up to 125 characters, and I have summarized the abstracts instead. Titles are paraphrased for the same reason. To get exact text, run the URLs yourself with curl and read `abstractText`, or open the DOI. The JSON contains HTML tags such as `<h4>` and `<i>` that you will need to strip.

**Retrieval problems**
- Step 1: PMIDs 15561836 and 16356180 timed out on the first try and succeeded on one retry. No other step 1 record was truncated.
- Search (a) "hyperfusogenic": 80,630 characters. The first 39,858 were verbatim, and the rest was a model summary.
- Search (b) measles fusion/neuro: 98,429 characters. The first 39,792 were verbatim; the rest was summarized.
- Search (c) SSPE treatment: timed out, then succeeded on retry. 59,120 characters; the first 39,737 were verbatim, and the rest was summarized.
- Search (d) measles organoid/CD46/SLAM: 81,763 characters. The first 39,771 were verbatim; the rest was summarized.
- Search (e) MIBE: 67,546 characters. The first 39,825 were verbatim; the rest was summarized.
- The summaries contradict the raw data in places. For example, the summary says 34304142 has no abstract, but the raw record has one. I trust the raw data. Items marked "summary only" below have not been checked against raw text.

**Step 1: PMID records (all abstracts complete in the fetched JSON)**

| PMID | PMCID / DOI | Citation (paraphrased title) | Abstract content |
|---|---|---|---|
| 25520515 | PMC4325728 / 10.1128/jvi.03346-14 | Watanabe S et al. J Virol 2015;89(5):2710-2717. Fusion-enhanced measles virus spreads in neurons | Hyperfusogenic F mutants spread in neuronal cells without syncytia but cause cytopathology elsewhere |
| 36706187 | PMC9882980 / 10.1126/sciadv.adf3731 | Shirogane Y et al. Sci Adv 2023;9(4):eadf3731. Collective fusion and neurotropism | SSPE-derived F mutations; en bloc transmission between neurons |
| 3167982 | PMC7126660 / 10.1016/0092-8674(88)90048-7 | Cattaneo R et al. Cell 1988;55(2):255-265. Biased hypermutation in brain-derived measles virus | SSPE and MIBE brain sequencing; biased U-to-C hypermutation in MIBE matrix gene |
| 16260490 | PMC1350947 / 10.1084/jem.20051376 | Oldstone MB et al. J Exp Med 2005;202(9):1185-1190. Dual viral hits in SSPE | Transgenic mouse model after LCMV pre-infection; persistent MV, hypermutation, antibodies |
| 35458463 | PMC9029616 / 10.3390/v14040733 | Papetti L et al. Viruses 2022;14(4):733. SSPE in children | Review plus clinical experience; vaccination as the only effective protection |
| 38329336 | PMC10949486 / 10.1128/jvi.01874-23 | Schmitz KS et al. J Virol 2024;98(3):e0187423. Measles proteins from a remdesivir-treated SSPE patient | Transient clinical improvement; hyperfusogenic F (N465I) |
| 29466428 | PMC5821319 / 10.1371/journal.pone.0192245 | Muñoz-Alía MÁ et al. PLoS One 2018;13(2):e0192245. Hemagglutinin neutralization of SSPE viruses | SSPE hemagglutinin antigenic profile; does not support antigenic drift as mechanism |
| 40235044 | PMC12049210 / 10.4103/aian.aian_1112_24 | Garg RK, Pandey S. Ann Indian Acad Neurol 2025;28(2):159-168. SSPE review | Pathogenesis, diagnosis, treatment (isoprinosine, interferon-α, ribavirin, favipiravir, aprepitant) |
| 39924947 | PMC11808179 / 10.1002/brb3.70292 | Mubbashir Z et al. Brain Behav 2025;15(2):e70292. SSPE public health review | Resurgence after vaccine decline; structured abstract |
| 41600783 | PMC12846612 / 10.3390/v18010018 | Özgör B et al. Viruses 2025;18(1):18. Pan-immune inflammation value in SSPE | 40 SSPE vs 40 controls; PIV independently predicted death (OR 3.25; AUC 0.87) |
| 40107908 | not in PMC / 10.1016/j.arcped.2024.11.010 | Chettouh H et al. Arch Pediatr 2025;32(3):175-183. SSPE in early childhood | 47 children aged 2-6; 87% unvaccinated; atypical EEG/MRI in some |
| 40432323 | PMC12192393 / 10.4103/aian.aian_1048_24 | George JA et al. Ann Indian Acad Neurol 2025;28(3):346-352. 144 SSPE cases | Good outcome 23.3%; mortality 48%; worse with longer follow-up |
| 40485409 | PMC12245519 / 10.24171/j.phrp.2025.0067 | Lee YH et al. Osong Public Health Res Perspect 2025;16(3):285-291. SSPE in Korea | SSPE incidence after measles elimination; 2,736 SSPE cases 2007-2022 |
| 16554134 | not in PMC / 10.1016/j.braindev.2006.01.008 | Prashanth LK et al. Brain Dev 2006;28(7):447-452. Long-term survival in SSPE | 19 of 307 with benign course surviving over 3 years |
| 16464898 | PMC2117450 / 10.1136/jnnp.2005.085829 | Prashanth LK et al. J Neurol Neurosurg Psychiatry 2006;77(5):630-633. Adult-onset SSPE | 39 adult-onset cases; diagnosis often delayed |
| 15561836 | PMC529186 / 10.1128/aac.48.12.4631-4635.2004 | Hosoya M et al. Antimicrob Agents Chemother 2004;48(12):4631-4635. Intraventricular ribavirin | Five patients; four improved; CSF ribavirin levels tracked response |
| 16356180 | PMC1343569 / 10.1186/1471-2431-5-47 | Campbell C et al. BMC Pediatr 2005;5:47. Canadian SSPE surveillance | Incidence 0.06 per million per year; four cases; treatments and outcomes |

**Step 2a: "hyperfusogenic" (hitCount 17)**
- PMID 42485314. PMCID PMC13445589. DOI 10.1021/acs.biochem.6c00182. Vithanage N, Outlaw VK. Biochemistry 2026;65(15):2350-2358. Complete abstract. HR2 mutations destabilize the measles F postfusion core while enhancing fusion.
- PMID 33903248. PMCID PMC8106313. DOI 10.1073/pnas.2026027118. Ikegame S et al. PNAS 2021;118(18):e2026027118. Complete abstract. Screen of MeV-F point mutants yielding hyperfusogenic SSPE-type mutants.
- PMID not listed (bioRxiv preprint PPR257793). DOI 10.1101/2020.12.22.423954. Ikegame S et al. 2020 preprint of the same screen. Complete abstract.
- PMID 37166307. PMCID PMC10231178. DOI 10.1128/jvi.00340-23. Takemoto R et al. J Virol 2023;97(5):e0034023. Complete abstract. CADM1/CADM2 interact with the H stalk to trigger hyperfusogenic F fusion and neuronal spread.
- PMID 29298883 (summary only). PMCID PMC5827375. DOI 10.1128/jvi.02166-17. Sato Y et al. J Virol 2018;92(6):e02166-17. Hyperfusogenic MV spreads between human neurons without syncytia.
- PMID 30487282 (summary only). PMCID PMC6364028. DOI 10.1128/jvi.01700-18. Angius F et al. J Virol 2019;93(4):e01700-18. SSPE and MIBE genotype B3 sequences from the 2009-2010 South African epidemic.
- Skipped as unrelated: HSV-1 preprint PPR768861, HSV-1 gB paper 38400027, and Newcastle disease virus papers 32111809 and 26586083.

**Step 2b: measles fusion/spread (hitCount 14)**
- PMID 42872813. PMCID PMC13729160. DOI 10.1128/spectrum.02297-26. Clark SE et al. Microbiol Spectr 2026;14(11):e0229726. Complete abstract. Measles H and F proteins spread through airway epithelium ahead of replication proteins. This is airway, not brain.
- PMID 34061592. PMCID PMC8263006. DOI 10.1128/mbio.00799-21. Mathieu C et al. mBio 2021;12(3):e00799-21. Complete abstract. The L454W F mutation from fatal CNS infection enhances spread in brain organoids and slices.
- PMID 33910952. PMCID PMC8223924. DOI 10.1128/jvi.00528-21. Shirogane Y et al. J Virol 2021;95(14):e00528-21. PARTIAL: the fetched text cuts off in the first sentences of the abstract. CADM1/CADM2 trigger fusion of cells lacking the known receptors.
- PMID 33916225 (see 2d). PMCID PMC8066528. DOI 10.3390/v13040605. Busch J et al. Viruses 2021;13(4):605. Complete abstract. F I225M causes syncytia and spread in rat brain slices.
- PMID 34788082 (summary only). PMCID PMC8826817. DOI 10.1128/jvi.01949-21. Takemoto R et al. J Virol 2022. Short-stalk CADM isoforms trigger hyperfusogenic F fusion.
- PMID 31619560 (summary only). PMCID PMC6955248. DOI 10.1128/jvi.01727-19. Shirogane Y et al. J Virol 2020. Weak cis and trans H interactions trigger neuropathogenic F.
- PMID 24109233 (summary only). PMCID PMC3838268. DOI 10.1128/jvi.02436-13. Welsch JC et al. J Virol 2013. Brain-penetrant fusion-inhibitor peptides prevent fatal MV infection in SLAM transgenic mice.

**Step 2c: SSPE treatment (hitCount 138)**
- PMID not in record. No PMCID. DOI 10.1016/j.jneuroim.2021.577656. Sonoda Y et al. J Neuroimmunol 2021;358:577656. Complete abstract in the raw data (the summary said it was missing). Intraventricular interferon-α prevented progression over 14 years. Note: the PMID is not in the raw data, so search by DOI to confirm it.
- PMID 42259188. No PMCID. DOI 10.1016/j.pediatrneurol.2026.05.010. Badawy RAB et al. Pediatr Neurol 2026;181:88-91. NO ABSTRACT in the record. SSPE presenting as autoimmune encephalitis, with twin discordance.
- PMID 41205057. PMCID PMC12596275. DOI 10.1007/s00701-025-06693-3. Tengattini F et al. Acta Neurochir (Wien) 2025;167:291. Complete abstract. Surgical technique for continuous intraventricular interferon-α via subcutaneous pump.
- PMID 40531784. No PMCID. DOI 10.1080/09273948.2025.2521370. Gebara A et al. Ocul Immunol Inflamm 2025;33(8):1873-1876. Complete abstract. SSPE with necrotizing retinitis treated with remdesivir, IVIG and intrathecal interferon-α; macular necrosis progressed.
- PMID 39509004. No PMCID. DOI 10.1007/s12098-024-05281-0. Dewan V et al. Indian J Pediatr 2025;92(4):393-395. Complete abstract. CSF IL-12 elevated in stage 3 SSPE; IL-17 and IFN-γ not significantly different.
- PMID not listed. PMCID PMC11745250. DOI 10.4103/aian.aian_507_24. Garg D et al. Ann Indian Acad Neurol 2024;27(6):684-689. Complete abstract. Survey of 266 Indian neurologists on SSPE treatment practice.
- PMID 37034052 (summary only). PMCID PMC10081548. DOI 10.4103/aian.aian_655_22. Garg D, Sharma S. Ann Indian Acad Neurol 2023;26(1):3-9. Review of disease-modifying therapy.
- PMID 35340572 (summary only). PMCID PMC8933242. DOI 10.1007/s11940-022-00710-x. Samia P et al. Curr Treat Options Neurol 2022;24(3):99-110. Review of treatment options in low-resource settings.
- PMID 33467470 (summary only). PMCID PMC7830519. DOI 10.3390/molecules26020427. Hashimoto K, Hosoya M. Molecules 2021;26(2):E427. Review of antiviral therapy, including intraventricular ribavirin.

**Step 2d: measles organoid/brain slice/CD46/SLAM (hitCount 175)**
- PMID 34452447. PMCID PMC8402773. DOI 10.3390/v13081582. Laksono BM et al. Viruses 2021;13(8):1582. Complete abstract. MV and CDV infect organotypic brain slices; microglia are the main target.
- PMID 33916225. PMCID PMC8066528. DOI 10.3390/v13040605. Busch J et al. Viruses 2021;13(4):605. Complete abstract (see 2b).
- PMID 33534834. PMCID PMC7886131. DOI 10.1371/journal.ppat.1009283. Muñoz-Alía MÁ et al. PLoS Pathog 2021;17(2):e1009283. Complete abstract. CD46-targeted oncolytic measles virus. This is measles-related but not SSPE.
- Skipped as unrelated: Lok et al. 2018 (myeloma, PMC6290095) and Haralambieva et al. 2017 (CD46/IFI44L vaccine-response GWAS, PMC5433429, partial). Summary-only papers also skipped as not SSPE-related: PMIDs 21470651, 30603655, 31112822, 15248250, 17560639.

**Step 2e: MIBE (hitCount 21)**
- PMID 38512528. No PMCID. DOI 10.1007/s10072-024-07480-1. Garg RK et al. Neurol Sci 2024;45(7):3069-3091. Complete abstract. Systematic review: 49 MIBE patients and 8 HIV-positive SSPE reports.
- PMID 38380931. No PMCID. DOI 10.1097/inf.0000000000004299. Kushner LE et al. Pediatr Infect Dis J 2024;43(6):582-586. Complete abstract. Vaccine-strain MV encephalitis after stem-cell transplant; treated with ribavirin, inosine pranobex and intrathecal interferon-α.
- PMID 36278299. No PMCID. DOI 10.5414/np301476. Jindal A et al. Clin Neuropathol 2023;42(1):15-25. Complete abstract. Autopsies of two primary immunodeficiency cases; one showed MIBE features with MV confirmed by immunohistochemistry and electron microscopy.
- PMID 32818389. PMCID PMC7454109. DOI 10.3201/eid2609.200366. Rodriguez C et al. Emerg Infect Dis 2020;26(9):2231-2234. Complete abstract. Fatal MIBE in untreated AIDS, diagnosed by metagenomics; no neurovirulence mutations found.
- PMID not in record (DOI listed). PMCID PMC7327900. DOI 10.1016/j.idcr.2020.e00877. Lytvyn H et al. IDCases 2020;21:e00877. PARTIAL: the fetched text stops before the abstract. Summary only: MIBE in a child with ALL; the child died.
- PMID 32507126. PMCID PMC7347013. DOI 10.5414/np301283. Aldecoa I et al. Clin Neuropathol 2020;39(4):148-151. NO ABSTRACT in the record. Metadata lists immunocompromised host.
- PMID 42418784. No PMCID. DOI 10.1056/nejmc2511896. Nemoz B et al. N Engl J Med 2026;395(2):203-205. Letter; NO ABSTRACT in the record. MIBE after allogeneic stem-cell transplant.
- Summary only: PMID 30728259 (Mathieu C et al., J Virol 2019, PMCID PMC6450100, DOI 10.1128/jvi.01862-18). Respiratory-route pathogenicity of an MIBE-derived F mutant. PMID 27315036 (Baldolli A et al., J Clin Virol 2016, DOI 10.1016/j.jcv.2016.05.016), no abstract. PMID 27040363 (Maderna E et al., Brain Pathol 2016, PMCID PMC8029246, DOI 10.1111/bpa.12377), a letter on tau in an MIBE biopsy.

**Summary**
- Step 1 abstracts are complete and every PMID matched its record.
- Records with no abstract in the fetched data: 42259188, 32507126, 42418784, and the record for PMID 40107908 has an abstract but no PMCID.
- Partial abstracts: 33910952 and the Lytvyn record (PMCID PMC7327900).
- Summary-only records are listed separately and need checking against the raw record before you cite them.
- To get exact abstract text, run the same EXT_ID URLs with curl and read `abstractText`, or open each DOI.

The last fetch agent on mechanism abstracts is still out; I have enough sourced material to write the report now.

---

# Subacute Sclerosing Panencephalitis (MONDO:0009835) — Comprehensive Disease Characteristics Report

**Interpretation statement (read first).** SSPE has **no human causal gene**. The template field "Causal gene(s): not recorded" is correct and is not a gap in the record: SSPE is a slow, fatal infectious neurodegeneration caused by **persistent CNS infection with measles morbillivirus** (NCBITaxon:11234, exact synonym "Measles virus"; [OLS4/NCBITaxon, retrieved this session](https://www.ebi.ac.uk/ols4/api/search)). The genes that carry the disease-determining mutations are **viral**, not human — principally the **matrix (M)** and **fusion (F)** genes, with contributions from **haemagglutinin (H)** and the polymerase (**L**) gene ([Cattaneo et al., *Cell* 1988;55(2):255-265, PMID 3167982](https://pubmed.ncbi.nlm.nih.gov/3167982/); [Yousaf et al., *PLoS Pathog* 2023;19(12):e1011817, doi:10.1371/journal.ppat.1011817](https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817)). Human genetics enters only as **susceptibility modifiers** (candidate loci *MX1/MxA*, *IL4*, *IRF1*, *TLR3*, *PDCD1/PD-1*), none of them established. I followed the supplied identifiers (MONDO:0009835 / OMIM:260470) throughout; they resolve to this same disease, so no disambiguation was needed.

**Retrieval caveat.** OMIM (HTTP 403), Orphanet, PMC, NCBI Bookshelf/StatPearls, Springer/BMC and nature.com all refused automated fetching in this session, and `curl` was not permitted. Where I could not reach a primary record, I say so in that section rather than filling it from memory. Several claims below rest on search-engine snippet text rather than fetched full text; those are flagged **[snippet-level]**.

---

## 1. Disease Information

### Overview

SSPE is a rare, late, almost uniformly fatal progressive panencephalitis that develops years after wild-type measles infection, driven by a mutated measles virus persisting in the CNS. MedGen reproduces the OMIM summary: *"Subacute sclerosing panencephalitis (SSPE) is a fatal neurodegenerative disease caused by persistent central nervous system infection with the measles virus (summary by Torisu et al., 2004)"* ([MedGen 52527](https://www.ncbi.nlm.nih.gov/medgen/52527), retrieved this session).

MONDO's definition (Orphanet-sourced) reads: *"A chronic progressive encephalitis that develops a few years after measles infection and presents with a demyelination of the cerebral cortex"* ([OLS4 MONDO:0009835](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009835)).

The MeSH scope note adds the temporal signature: *"A rare, slowly progressive encephalitis caused by chronic infection with the MEASLES VIRUS. The condition occurs primarily in children and young adults, approximately 2-8 years after the initial infection"*, continuing *"DEATH usually occurs 1-3 years after disease onset"* ([MeSH D013344](https://meshb.nlm.nih.gov/record/ui?name=Subacute%20Sclerosing%20Panencephalitis), retrieved this session).

The MSD Manual Professional entry (de St. Maurice; full review Oct 2026) frames it clinically: *"Subacute sclerosing panencephalitis is a progressive, usually fatal brain disorder occurring months to usually years after infection with measles"*, with diagnosis by *"clinical criteria using electroencephalography, CT or MRI, cerebrospinal fluid examination, and measles serologic testing"* and *"Treatment is supportive"* ([MSD Manual Professional](https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe)).

### Key identifiers (all retrieved this session)

| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0009835** (label: *subacute sclerosing panencephalitis*) |
| OMIM | **260470** |
| Orphanet | **ORPHA:2806** |
| MeSH | **D013344** (Concept UI M0020645; introduced 1971-01-01; last updated 2021-06-30) |
| UMLS | **C0038522** |
| MedGen | **52527** (semantic type: Disease or Syndrome) |
| ICD-10-CM | **A81.1** |
| ICD-9 | **046.2** |
| ICD-11 | **8A45.01** (MONDO xref `icd11.foundation:1098683540`) |
| SNOMED CT | **192685000** |
| DOID | **DOID:8970** |
| NCIT | **NCIT:C85171** |
| GARD | **0007708** |
| EFO | **EFO:0007502** |
| NORD | 1743 |

Sources: [OLS4 MONDO:0009835](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009835); [MedGen 52527](https://www.ncbi.nlm.nih.gov/medgen/52527); [MeSH D013344](https://meshb.nlm.nih.gov/record/ui?name=Subacute%20Sclerosing%20Panencephalitis). ICD-11 **8A45.01** is independently corroborated by [FindACode ICD-11 v2026-01](https://www.findacode.com/icd-11/code-1098683540.html) (inclusions: Dawson inclusion body encephalitis; Van Bogaert sclerosing leukoencephalopathy) and [CISMeF](https://www.cismef.org/page/detail/en/ICD11_SS_1098683540). ICD-10-CM A81.1 corroborated by [AAPC](https://www.aapc.com/codes/icd-10-codes/A81.1) and the [US SSA POMS listing](https://secure.ssa.gov/POMS.NSF/lnx/0423022505) (which also gives ICD-9 046.2). The MONDO record carries **no SNOMED cross-reference**; the SNOMED code comes from MedGen.

**MONDO parent class:** a single hierarchical parent, **MONDO:0006009 "viral encephalitis"**. MedGen's term hierarchy places it: *viral disease > RNA Virus Infections > Mononegavirales infectious disease > Disease caused by Paramyxoviridae > Morbillivirus infectious disease > Measles > Subacute sclerosing panencephalitis*.

### Synonyms and alternative names

MeSH D013344 entry terms (all 10, verbatim from the record): SSPE; Sclerosing Panencephalitis, Subacute; Panencephalitis, Subacute Sclerosing; Leukoencephalitis, Van Bogaert's; Van Bogaert's Leukoencephalitis; Sclerosing Leukoencephalitis, Subacute; Leukoencephalitis, Subacute Sclerosing; **Measles Inclusion Body Encephalitis**; Encephalitis, Inclusion Body, Measles; Inclusion Body Encephalitis, Measles.

MONDO synonyms: SSPE; Subacute inclusion body encephalitis; Van Bogaert disease; Van Bogaert encephalitis; Immunosuppressive measles encephalitis; Dawson disease (related); Dawson encephalitis (related); "Subacute sclerosing panencephalitis (disorder) [ambiguous]".

MedGen/SNOMED also list **"Dawson's inclusion body encephalitis"** under code 192685000.

**Curation warning:** MeSH treats *Measles Inclusion Body Encephalitis* (MIBE) as an entry term for SSPE, and ICD-11 8A45.01 lists MIBE among its synonyms ([CISMeF](https://www.cismef.org/page/detail/en/ICD11_SS_1098683540)). Clinically and virologically these are **distinct entities** — MIBE is an acute/subacute encephalitis of immunocompromised hosts with a short latency, whereas SSPE follows years of latency in immunocompetent hosts — yet they share the hyperfusogenic-F / defective-M molecular signature ([Cattaneo 1988, PMID 3167982](https://pubmed.ncbi.nlm.nih.gov/3167982/), which sequenced measles genes from *"brain autopsies of two subacute sclerosing panencephalitis patients"* plus a MIBE case). Knowledge-base entries should keep them separable.

**MeSH historical note:** previous indexing was "Cerebral Sclerosis, Diffuse" (1966–1970); "Van Bogaert's Leukoencephalitis" was a *see-under* term 1971–78.

### Information provenance

The knowledge base content below is **aggregated disease-level**, not EHR/individual-patient derived. The strongest individual-level evidence sources retrieved are hospital cohorts and surveillance series: the California state surveillance series (n=17; [Wendorf et al. 2017, doi:10.1093/cid/cix302](https://academic.oup.com/cid/article/65/2/226/3106013)), the NIMHANS India cohort (n=307 and n=39 adult-onset; [Prashanth et al., *Brain Dev* 2006, PMID 16554134](https://pubmed.ncbi.nlm.nih.gov/16554134/); [Prashanth et al., *JNNP* 2006;77(5):630-633, PMID 16464898](https://pubmed.ncbi.nlm.nih.gov/16464898/)), a 144-case Indian cohort ([George et al., *Ann Indian Acad Neurol* 2025, PMID 40432323](https://pubmed.ncbi.nlm.nih.gov/40432323/)), a 47-child Algiers cohort ([Chettouh et al., *Arch Pediatr* 2025;32(3):175-183, PMID 40107908](https://pubmed.ncbi.nlm.nih.gov/40107908/)), and one **claims-database** national cohort (Korea, [Lee et al., PMID 40485409](https://pubmed.ncbi.nlm.nih.gov/40485409/)).

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause — infectious.** Persistent CNS infection by **wild-type measles morbillivirus**. The MSD Manual states: *"Subacute sclerosing panencephalitis (SSPE) is characterized by persistent measles virus infection. The measles virus is present in brain tissue in patients with this disease"* ([MSD](https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe)). The Garg & Pandey 2025 review describes SSPE as *"a relentless progressive brain disorder caused by the persistent presence of mutated measles virus in the central nervous system"* **[snippet-level]** ([*Ann Indian Acad Neurol* 2025, PMID 40235044, doi:10.4103/aian.aian_1112_24](https://pubmed.ncbi.nlm.nih.gov/40235044/)).

**Vaccine strain is not a cause.** Wendorf et al. found *"There was no evidence that any case received measles vaccination prior to measles infection"*, and of the six cases with documented status none had been vaccinated. An Argentine study sequencing brain tissue from three vaccinated children recovered **wild-type genotype D6** clustering with the 1998 outbreak strain and **no vaccine strain** ([CDC EID 2003;9(10)](https://wwwnc.cdc.gov/eid/article/9/10/pdfs/03-0180.pdf)) **[snippet-level]**. A 2007 *Int J Epidemiol* review concluded that *"measles vaccine virus does not cause SSPE"* **[snippet-level]** ([Campbell et al., *Int J Epidemiol* 2007;36(6):1334](https://academic.oup.com/ije/article/36/6/1334/821076)). MSD: *"post-vaccination cases are thought to be due to unrecognized measles infection before vaccination rather than due to the vaccine itself"*.

### 2.2 Risk factors

**Environmental / host (established, strong):**

| Risk factor | Evidence |
|---|---|
| **Wild-type measles infection** — necessary cause | [MSD](https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe) |
| **Young age at measles** (<2 y, especially <12 mo) — the dominant modifier | MSD: *"The risk of SSPE is much greater in children < 12 months of age (approximately 1:600 cases) and in children < 5 years of age (approximately 1:1300 cases)"*; Wendorf: all 12 cases with measles history had it *"prior to 15 months of age"*; *"Five (42%) cases were infected at age 6 months or younger, and an additional 6 (50%) cases were infected before age 12 months"* |
| **Non-vaccination / low MMR coverage** | Wendorf: *"SSPE cases in California occurred at a high rate among unvaccinated children"*; Chettouh 2025: 41 of 47 Algerian children unvaccinated |
| **Male sex** | MSD: *"Males are more often affected."* Wendorf: *"Males outnumbered females 2.4:1."* Papetti 2022: M:F 2.8:1. George 2025: 79.9% male |
| **Residence in a measles-endemic / LMIC setting** | Mubbashir 2025 review reports higher rates in LMICs, *"up to 27.9 patients per 100,000 cases of measles"* **[snippet-level]** ([*Brain Behav* 2025, PMID 39924947, PMC11808179](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808179)) |
| **Intra-familial / crowded exposure** | Latency reported shorter when measles was acquired before age 2 or within a family **[snippet-level]** ([StatPearls NBK560673](https://www.ncbi.nlm.nih.gov/books/NBK560673/)) |

**Genetic susceptibility (candidate-level only, not established).** No pathogenic human variant causes SSPE. Candidate association studies, all small and population-specific:

- ***IL4* promoter −589 T allele** — associated with SSPE in a Japanese cohort (P = .03), reported as Inoue et al., *Arch Neurol* 2002 **[snippet-level, secondary citation]**.
- ***MX1*/MxA functional promoter polymorphism** — reported as Torisu et al., *Neurology* 2004 **[snippet-level, secondary citation]**.
- **Replication failure:** a Filipino study of 60 SSPE patients and 120 controls *"failed to demonstrate a significant association between IL-4, MxA, or IRF-1, and SSPE in the Filipino population"* and suggested environmental factors dominate there **[snippet-level]** ([*Neuropediatrics* 2006;37(4):222-228, doi:10.1055/s-2006-924724](https://thieme-connect.de/products/all/doi/10.1055/s-2006-924724)).
- **Review-level summary:** variants in *MX1* and *TLR3* (innate) and *IL4* and *PDCD1/PD-1* (adaptive) have been reported as associated with SSPE development **[snippet-level]** ([Kusuhara, *J UOEH*](https://www.jstage.jst.go.jp/article/juoeh/32/2/32_KJ00006394168/_article)).
- ***PDCD1* rs2227982** — a Turkish study found the T allele **more frequent in controls**, i.e. opposite to a risk effect **[snippet-level]** ([Piskin, *Neuropediatrics* 2013;44(4):187-190](https://www.thieme-connect.de/products/ejournals/html/10.1055/s-0033-1338134)).

I could not reach OMIM 260470 (HTTP 403) to confirm which of these OMIM curates as "Molecular Genetics" for this entry. **Not confirmed in this session.**

**Data-quality flag for the knowledge base:** the HPO disease annotation for OMIM:260470 currently contains **HP:0000007 "Autosomal recessive inheritance"** alongside HP:0002383 "Infectious encephalitis" ([ontology.jax.org/api/network/annotation/OMIM:260470](https://ontology.jax.org/api/network/annotation/OMIM:260470), retrieved this session). This is almost certainly a propagation artifact from the OMIM number range: MedGen explicitly records the mode of inheritance as **"not genetically inherited"** ([MedGen 52527](https://www.ncbi.nlm.nih.gov/medgen/52527)). Do not ingest HP:0000007 for this disease.

### 2.3 Protective factors

- **Measles immunization (dominant, and the only established protective factor).** The 2007 *Int J Epidemiol* review concluded that *"successful measles immunization programmes protect against SSPE"* **[snippet-level]**. The UK experience: high MMR coverage plus the 1994 measles/rubella campaign *"resulted in the near elimination of SSPE in England and Wales"*, with the authors warning that *"the recent decline in MMR vaccine coverage is a concern"* **[snippet-level]** ([Archives of Disease in Childhood 2004, 47 cases with onset 1990–2002, 31 male/16 female](https://pmc.ncbi.nlm.nih.gov/articles/PMC1719740)). CDC's Oregon case report states that *"vaccination against measles can prevent not only acute measles and its complications, but also SSPE"* ([MMWR 2016;65(1)](https://www.cdc.gov/mmwr/volumes/65/wr/mm6501a3.htm)). Papetti et al.: *"the only effective protection strategy against this disease is vaccination against the measles virus"* ([*Viruses* 2022;14(4):733, doi:10.3390/v14040733](https://www.mdpi.com/1999-4915/14/4/733)).
- **Avoiding measles exposure in infancy / early travel vaccination.** Wendorf et al.: *"Protection of unvaccinated infants requires avoidance of travel to endemic areas, or early vaccination prior to travel at age 6–11 months."*
- **Genetic protective variants:** none established. The only candidate is the inverse *PDCD1* rs2227982 finding above **[snippet-level, single study, unreplicated]**.
- **Dietary/lifestyle protective factors:** no evidence retrieved. Vitamin A and ketogenic diet appear in one 2025 review's list of *treatment* options **[snippet-level]**, not as primary-prevention protective factors. **Not applicable / no evidence.**

### 2.4 Gene–environment interactions

The best-characterized interaction is **environment × environment × host-immune-state** rather than classical GxE, and the experimental demonstration is the **"dual viral hits"** model: CD46-transgenic mice on a *Rag1*^−/− background died at a mean ~47 days after measles inoculation, with virus persisting in neurons; in immunocompetent CD46-transgenic mice, a **first hit of immunosuppressive LCMV clone 13** followed 10 days later by measles produced neuronal persistence, *biased U→C hypermutation in the viral M gene*, and T/B lymphocyte brain infiltration ([Oldstone et al., *J Exp Med* 2005;202(9):1185-1190, PMID 16260490, PMC1350947, doi:10.1084/jem.20051376](https://rupress.org/jem/article/202/9/1185/52960/A-role-for-dual-viral-hits-in-causation-of)). This supports **transient host immunosuppression at the time of measles infection** as a permissive cofactor.

The host-genetics side of GxE is explicitly argued in the Filipino replication-failure paper, whose authors *"suggested environmental factors may matter more there"* **[snippet-level]** — i.e. in high-force-of-infection settings, exposure dominates over candidate immune-gene variants. No formal GxE interaction test for SSPE was retrieved from CTD, PheGenI or GWAS Catalog; **no SSPE GWAS was found in this session.**

---

## 3. Phenotypes

### 3.1 Clinical staging (the organizing framework for SSPE phenotypes)

SSPE phenotypes are conventionally reported by **Jabbour stage**, and Papetti et al. confirm staging *"per Jabbour et al. into four stages"* ([*Viruses* 2022;14(4):733](https://www.mdpi.com/1999-4915/14/4/733)). Stage content **[snippet-level, from the Merck/MSD-derived summary and a 1996 AJNR mapping paper]**:

| Stage | Features |
|---|---|
| **IA** | Behavioral, cognitive and personality change only |
| **IB** | Focal, non-periodic myoclonic spasms |
| **II** | *"Further mental deterioration; periodic, generalized myoclonic spasms frequently causing drop spells precluding ambulation; apraxias, agnosias, language difficulties; spasticity, ataxia; ambulation with assistance only"* |
| **IIIA** | *"speaking less, visual difficulties; sits up; myoclonic spasms frequent every 3–5 seconds; may have seizures"* |
| **IIIB** | Bedridden, blind, dysphagia, delta-range EEG background, chorea or ballismus |
| **IV** | *"no myoclonic spasms; EEG low voltage with no periodic slow wave complexes; patient in a vegetative state"* |

A parallel **Gascon G:I–G:IV** scheme exists; Gascon IA+IB ≈ Jabbour I, Gascon IIIB ≈ Jabbour III **[snippet-level]**. Note the repeatedly reported **clinico-radiological discordance**: *"This method, however, has not succeeded in establishing a complete correlation between radiological abnormalities and clinical progress"* **[snippet-level]**.

### 3.2 Phenotype table with HPO terms, frequencies and characteristics

All HPO IDs below were verified this session via the [EBI OLS4 API](https://www.ebi.ac.uk/ols4/api/search). Frequencies come from the named cohorts; **denominators and ascertainment differ sharply between cohorts, so these are not pooled estimates.**

| Phenotype | HPO term | Type | Onset / stage | Severity | Progression | Frequency (source) |
|---|---|---|---|---|---|---|
| Cognitive/intellectual deterioration | **HP:0001268** *Mental deterioration* (exact syns "Cognitive decline", "Intellectual deterioration") | Symptom/sign | Stage I; childhood–young adult | Severe | Progressive | Near-universal; *"all but one patient had cognitive decline at presentation"* in a 23-patient Delhi cohort **[snippet-level]** |
| Developmental regression | **HP:0002376** | Sign | Stage I–II | Severe | Progressive | Common in <4 y onset **[snippet-level]** |
| Behavioral abnormality | **HP:0000708** *Atypical behavior* | Behavioral | Stage IA, often first | Mild→severe | Progressive | **53%** as early feature (Wendorf 2017, 9/17); ~40.6% at presentation in a 32-patient Mumbai series **[snippet-level]** |
| Personality change | **HP:0000751** *Personality changes* | Behavioral | Stage IA | Variable | Progressive | Characteristic of stage IA |
| Dementia | **HP:0000726** | Sign | Stage II–III | Severe | Progressive | Defining; *"SSPE is suspected in young patients with dementia and neuromuscular irritability"* (MSD) |
| **Myoclonus** (the signature sign) | **HP:0001336** *Myoclonus* | Sign | Stage IB–III | Moderate→severe | Periodic, then disappears in stage IV | **65%** at some point (Wendorf, 11/17); **80%** in a 23-patient prospective Delhi cohort; presenting symptom in 25/39 adult-onset cases (Prashanth 2006, PMID 16464898) |
| Generalized myoclonic seizure | **HP:0002123** | Sign | Stage II–III | Severe | Periodic (q3–5 s in IIIA) | See above |
| Seizure | **HP:0001250** | Sign | Any; may precede myoclonus in atypical cases | Variable | Progressive | ~40.6% at presentation (Mumbai series) **[snippet-level]**; **fewer** seizures in late-onset than childhood-onset (George 2025) |
| Early motor symptoms / gait disturbance | **HP:0001288** | Sign | Stage I–II | Moderate | Progressive | **65%** (Wendorf, 11/17) |
| Spasticity | **HP:0001257** | Sign | Stage II–III | Severe | Progressive | Stage-defining |
| Hyperreflexia | **HP:0001347** | Sign | Stage II–III | Moderate | Progressive | Common |
| Ataxia | **HP:0001251** | Sign | Stage II | Moderate | Progressive | Stage-defining |
| Dystonia | **HP:0001332** | Sign | Stage II–III | Variable | Progressive | **70%** (23-patient Delhi cohort) **[snippet-level]**; MSD lists dystonia and transient opisthotonos |
| Chorea | **HP:0002072** | Sign | Stage IIIB | Variable | Progressive | Stage IIIB feature |
| Extrapyramidal signs | **HP:0002071** *Abnormality of extrapyramidal motor function* | Sign | Stage II–III | Variable | Progressive | Listed among presenting symptoms in the NIMHANS 307-patient cohort **[snippet-level]** |
| Any movement disorder | (composite) | Sign | — | — | — | **56%** of 50 children; hyperkinetic > hypokinetic ([Garg et al., *J Child Neurol* 2022, PMID 35262436](https://pubmed.ncbi.nlm.nih.gov/35262436/); [systematic review, *Mov Disord Clin Pract* 2024, PMID 38748762](https://pubmed.ncbi.nlm.nih.gov/38748762/)) **[snippet-level]** |
| Apraxia | **HP:0002186** | Sign | Stage II | Moderate | Progressive | Stage II feature |
| Aphasia / language difficulty | **HP:0002381** | Sign | Stage II–III | Severe | Progressive | Stage-defining |
| Dysphagia | **HP:0002015** | Sign | Stage IIIB–IV | Severe | Progressive | Stage IIIB feature |
| Visual impairment | **HP:0000505** | Sign | Variable; can be the first symptom | Severe | Progressive | **~40.6%** presented with vision loss (Mumbai) **[snippet-level]**; only 2/39 at presentation in adult-onset (Prashanth 2006) |
| Cortical/cerebral visual impairment | **HP:0100704** *Cerebral visual impairment* (exact syn "Cortical blindness") | Sign | Stage III | Severe | Progressive | MSD lists cortical blindness in later stages |
| Optic atrophy | **HP:0000648** | Sign | Later stages | Severe | Progressive | MSD-listed |
| Chorioretinitis | **HP:0012424** | Sign | Can precede neurology | Variable | Progressive | MSD: *"focal chorioretinitis"*; necrotizing retinitis reported ([Chehade, *Can J Ophthalmol* 2025, PMID 39904487](https://pubmed.ncbi.nlm.nih.gov/39904487/); [Gebara, *Ocul Immunol Inflamm* 2025, PMID 40531784](https://pubmed.ncbi.nlm.nih.gov/40531784/)) |
| Hemiparesis | **HP:0001269** | Sign | Focal/atypical cases | Variable | Progressive | More focal deficits in **late-onset** cases (George 2025) |
| Decorticate rigidity | **HP:0011444** | Sign | Stage IV | Severe | Terminal | Terminal-phase |
| Akinetic mutism / vegetative state | **HP:0012672** *Akinetic mutism* | Sign | Stage IV | Severe | Terminal | Stage IV definition |
| Autonomic dysregulation | **HP:0012332** *Abnormal autonomic nervous system physiology* | Sign | Terminal | Severe | Terminal | MSD: hypothalamic involvement with *"hyperthermia, diaphoresis, pulse and BP disturbance"*; dysautonomia case ([Parida, *Encephalitis* 2025;5(2):53-56, PMID 40064161](https://pubmed.ncbi.nlm.nih.gov/40064161/)) |
| Progressive neurologic deterioration | **HP:0002344** | Course | — | Severe | Progressive | Definitional |
| Infectious encephalitis | **HP:0002383** | Sign | — | Severe | Progressive | The **only** substantive HPO term currently annotated to OMIM:260470 |

**Laboratory and electrophysiological phenotypes**

| Phenotype | HPO term | Detail |
|---|---|---|
| EEG abnormality | **HP:0002353** *EEG abnormality* | MSD: *"periodic complexes with high-voltage diphasic waves occurring synchronously throughout the recording."* In a 77-patient EEG study, **53/63 abnormal EEGs (84.12%)** showed periodic delta-wave complexes **[snippet-level]**. In 58 patients, periodic complexes were **typical in 37, atypical in 21** ([Praveen-kumar et al., *Clin Neurophysiol* 2007;118(9):1947-1954, PMID 17652019](https://pubmed.ncbi.nlm.nih.gov/17652019/)). Periodic complexes in **22/47** children (Chettouh 2025); in **4/4** (Papetti 2022) |
| EEG with periodic abnormalities | **HP:0010857** (and **HP:0010853** for PLEDs) | Best available HPO anchors for the periodic complexes; neither is an exact "periodic generalized complexes" term |
| EEG with burst suppression | **HP:0010851** | For advanced/low-voltage patterns |
| Increased CSF protein | **HP:0002922** *Increased CSF protein concentration* | Usually **normal**: MSD — CSF *"usually reveals normal pressure, cell count, and total protein content"*. Wendorf Table 2 shows CSF protein 20–62 mg/dL in 13/14 cases (one outlier, 817) |
| CSF oligoclonal IgG bands | **HP:6000397** *CSF oligoclonal immunoglobulin G bands* | Measles-specific: *"in SSPE, most or all oligoclonal IgG proteins of the CSF or brain carry measles antibody activities"* **[snippet-level]**; original description Oldstone & Tishon, *PNAS* 1973 **[snippet-level]** |
| Elevated CSF globulin | *(no exact HPO term retrieved)* | MSD: *"CSF globulin is almost always elevated, constituting up to 20 to 60% of CSF protein"* — a Dyken minor criterion |
| Cerebral atrophy | **HP:0002059** | Late; MSD MRI legend describes *"advanced and diffuse cortical atrophy"* at 3-month follow-up |
| Leukoencephalopathy | **HP:0002352** | Closest HPO anchor for the white-matter lesions (no "cerebral white matter atrophy" term exists) |

**Not available in HPO:** no exact term for "elevated CSF measles antibody titre", "periodic generalized EEG complexes", or "subcortical white matter atrophy". These are candidates for new-term requests if the knowledge base needs them.

### 3.3 Quality-of-life impact

No SSPE-specific EQ-5D, SF-36 or PROMIS dataset was retrieved. What exists:

- **Global statement:** Papetti et al. report in their Discussion that *"the quality of life remained low due to the high rate of neurological and neurovegetative morbidity"* ([*Viruses* 2022;14(4):733](https://www.mdpi.com/1999-4915/14/4/733)) — this held even for the patient who improved from stage 3 to 2D on intrathecal interferon.
- **Caregiver burden:** one conference abstract assessed SSPE caregivers with the **Zarit Burden Interview** and **IPOS-CG**, concluding these families carry a considerable burden, and identified six palliative-need themes (education, financial/welfare support, emotional support, long-term care planning, care coordination, social support) **[snippet-level, non-peer-reviewed conference proceeding]** ([sciforum.net/paper/37377](https://sciforum.net/paper/37377)).
- **Per-phenotype QoL mapping is not available.** By stage, the functional losses are inferable from the Jabbour definitions (loss of independent ambulation at stage II, loss of sitting/vision at IIIB, total dependence at IV), and functional outcome in the largest recent cohort was measured with the **modified Rankin Scale**: *"about 23% had a good outcome (mRS ≤3)"* ([George 2025, PMID 40432323](https://pubmed.ncbi.nlm.nih.gov/40432323/)) **[snippet-level]**.
- Gastrostomy-related caregiver QoL evidence exists only for **mixed paediatric populations**, not SSPE; results are inconsistent (most prospective studies reported improvement, but one multicentre US study found no improvement and increased care time and cost) **[snippet-level]** ([ClinicalTrials.gov NCT04014543](https://clinicaltrials.gov/study/NCT04014543)).

---

## 4. Genetic / Molecular Information

**This section is largely "not applicable" in the human-genetics sense, and that is the correct annotation.**

### 4.1 Causal genes

**Human causal genes: none.** MedGen records inheritance as *"not genetically inherited"*. There is no entry for SSPE in any human disease-gene relationship I could retrieve, and the HPO/OMIM annotation set contains **no genes** (`genes` list empty at [ontology.jax.org](https://ontology.jax.org/api/network/annotation/OMIM:260470)).

**Viral causal genes (where the disease-determining mutations live)** — measles morbillivirus, NCBITaxon:11234, family Paramyxoviridae (NCBITaxon:11158), genus Morbillivirus (NCBITaxon:11229). The genome is ~**15,894 nt** ([Yousaf 2023 reports coverage across *"the 15,894-base genome"*](https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817)), with six genes encoding eight proteins in the order **N – P(/V/C) – M – F – H – L** **[snippet-level]** ([Frontiers in Microbiology review, 2019](https://www.frontiersin.org/article/10.3389/fmicb.2019.01832/full); [technet-21 measles structure chapter](https://technet-21.org/en/manual-introduction/chapter-1-measles-and-rubella-an-overview/1-1-the-structure-and-biology-of-measles-virus)). UniProt indexes these by strain, e.g. gene **N (NP)** nucleoprotein, gene **F** "Fusion glycoprotein F0" (550 aa, Edmonston), gene **P/V** non-structural protein V (299 aa, Ichinose-B95a) **[snippet-level]** ([UniProt taxonomy 11234](https://uniprot.org/taxonomy/11234)). Notably, UniProt **P69358 (FUS_MEASZ)** is annotated with the organism alias *"Subacute sclerosepanencephalitis virus"* ([SWISS-MODEL repository entry](https://swissmodel.expasy.org/repository/uniprot/P69358)). I could not retrieve confirmed accessions for the reference SSPE-strain F and M proteins in this session.

### 4.2 Pathogenic variants (viral, somatic-analogue — arising *de novo* during persistence)

| Gene | Variant class | Functional consequence | Evidence |
|---|---|---|---|
| **M (matrix)** | Clustered **biased hypermutation**, predominantly **U→C** transitions (equivalently A→G on the opposite strand) | Loss of M function → **no infectious particle assembly/budding** | Landmark: ~**2%** of nucleotides mutated during persistence, with a cluster of U→C changes in the M gene ([Cattaneo et al., *Cell* 1988, PMID 3167982](https://pubmed.ncbi.nlm.nih.gov/3167982/)). *"Eighty percent of the nucleotide differences between the Nagahata and Biken M genes are uridine-to-cytosine transitions known as biased hypermutation"* **[snippet-level]**. Structural defect in Biken M ([Ayata, Hirano & Wong, *J Virol* 1989;63(3):1162-1173, PMID 2915379](https://pubmed.ncbi.nlm.nih.gov/2915379/)); *"the Biken virus M protein loses conformation-specific epitopes"* **[snippet-level]**. Translational defect: **defective translation of M protein in an SSPE cell line** ([Carter, Willcocks & ter Meulen, *Nature* 1983;305(5930):153-155, PMID 6888557](https://pubmed.ncbi.nlm.nih.gov/6888557/)) |
| **F (fusion)** | **Missense, fusion-enhancing/destabilizing**; also reading-frame alterations | **Hyperfusogenic**, receptor-independent cell–cell fusion → trans-synaptic spread | Cattaneo 1988 reported *"altered reading frames in two fusion genes"*. Reported fusion-enhancing substitutions include **T461I**, **S103I/N462S/N465S**, and **N465I**; a 2021 PNAS study characterized **≥15 hyperfusogenic F mutations** with an SSPE phenotype; a 2015 study showed the mutations *"render the conformation of the fusion protein less stable, thereby making it hyperfusogenic"* **[all snippet-level]** ([PMID 25520515](https://pubmed.ncbi.nlm.nih.gov/25520515/); [PMC4325728](https://pmc.ncbi.nlm.nih.gov/articles/PMC4325728); [PMC8106313](https://pmc.ncbi.nlm.nih.gov/articles/PMC8106313)). A 2025 study reported that *"cumulative mutations found in MeV isolates from patients with SSPE could up- or down-regulate the F protein fusogenicity"* **[snippet-level]** ([PMC12090747](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12090747/)) |
| **F and H cytoplasmic tails** | Missense / **nonsense truncations** | Modulate spread; held at intermediate frequency | Yousaf 2023 named driver candidates **M-W125\***, **F-L454M** (both near-fixed), **F-Q527\*** (CG2, 35–40%), **M-F50S** (CG1, 65–75%); *"Mutations in the cytoplasmic tails of both envelope proteins (F and H) fluctuated in frequency across regions"*, apparently under **frequency-dependent selection** |
| **H (haemagglutinin)** | Missense | Contributes to neurovirulence; **not** an antigenic-escape mechanism | Recombinant SSPE **Osaka-2** work: *"mutations in the F and H protein-coding genes of the SSPE Osaka-2 strain were responsible for neurovirulence"* **[snippet-level]** ([PMC2953189](https://pmc.ncbi.nlm.nih.gov/articles/PMC2953189)). Against antigenic escape: *"antigenic changes in hemagglutinin do not explain SSPE"* ([Muñoz-Alía, Muller & Russell, *PLoS One* 2018, PMID 29466428, PMC5821319](https://pubmed.ncbi.nlm.nih.gov/29466428/)) **[snippet-level]** |
| **L (polymerase)** | Missense, treatment-associated | Additional L mutations found post-remdesivir, **not** resistance-linked | ([Schmitz et al., *J Virol* 2024, PMID 38329336](https://pubmed.ncbi.nlm.nih.gov/38329336/)) **[snippet-level]** |

**Variant burden:** Yousaf et al. reported **535 distinct variants above 2% frequency** across 15 brain specimens from one patient.

**Germline vs somatic:** the concept maps onto **viral quasispecies** rather than host germline/somatic. All disease-determining variants are **viral, acquired during persistence within the individual host** — functionally analogous to somatic mutation, and **not heritable** between humans. **ACMG/AMP classification does not apply**; there are no ClinVar SSPE variants and **no gnomAD/1000 Genomes allele frequencies** to report (the mutated sequences are viral). **Not applicable.**

**Genotype context:** SSPE has been documented with multiple wild-type measles genotypes, including **D4 and D7** (California; Wendorf 2017), **D6** (Argentina) and **B3** (South Africa) **[snippet-level]**. One report argued *"SSPE caused by B3 has not been reported"*, tying this to B3's **PET** rather than PEA motif in M **[snippet-level]** ([*Advances in Virology* 2015](https://doaj.org/article/0f60ff328b434ef0b770237889f31a93)) — but a South African analysis of 2009–2010 outbreak-associated SSPE found brain virus *"very similar to the epidemic virus, without the hypermutation typical of SSPE"*, with the SSPE F gene differing from the epidemic B3 F gene at **six amino acid positions** **[snippet-level]** ([Hardie et al., *Virology Journal* 2013;10:283](https://link.springer.com/content/pdf/10.1186/1743-422X-10-283.pdf); [PMC6364028](https://pmc.ncbi.nlm.nih.gov/articles/PMC6364028)). **These two findings are in direct conflict; flag as unresolved.**

### 4.3 Modifier genes

**Host:** the candidate immune-gene set in §2.2 (*MX1*, *IL4*, *IRF1*, *TLR3*, *PDCD1*) is the only modifier-gene literature retrieved, and it is **unreplicated and population-discordant**. **Viral:** M-gene lesions appear to be modifiers of **persistence** rather than neurovirulence — *"M defects might not be correlated directly with promotion of neurovirulence, although they might enable establishment of persistent infection"* **[snippet-level]** — while the Kobe-1 F protein *"was only moderately fusogenic and required additional mutations in the M protein for neuropathogenicity in mice"* **[snippet-level]**.

### 4.4 Epigenetic information

**No human epigenetic (DNA methylation / histone / chromatin) data for SSPE was retrieved** from ENCODE, Roadmap, MethBase or DiseaseMeth in this session. **Not available.**

The closest mechanistic analogue is **RNA editing, not DNA epigenetics**: the biased U→C/A→G hypermutation signature is attributed to a cellular RNA-modifying activity, and Yousaf et al.'s Figure 2 legend states the plotted dots *"represent A to G and U to C transitions that may have been introduced by **ADAR1** editing"*. ADAR1 is the interferon-inducible dsRNA adenosine deaminase ([Patterson & Samuel, *Mol Cell Biol* 1995;15(10):5376-5388, PMID 7565688](https://pubmed.ncbi.nlm.nih.gov/7565688/)); the SSPE-specific ADAR1 attribution remains **inferred, not demonstrated** (the 1988 *Cell* paper described it only as *"postulated to be caused by a cellular RNA-modifying activity"* **[snippet-level]**).

### 4.5 Chromosomal abnormalities

**Not applicable.** No aneuploidy, translocation, inversion or CNV is associated with SSPE; no DECIPHER/dbVar/ECARUCA entry was found. CMA and karyotyping have no diagnostic role (see §10).

---

## 5. Environmental Information

### 5.1 Infectious agent (the central etiologic factor)

| Attribute | Value |
|---|---|
| Agent | **Measles morbillivirus** (NCBITaxon:**11234**; exact synonym "Measles virus"); also catalogued as *Morbillivirus hominis* ([UniProt taxonomy 3052345](https://uniprot.org/taxonomy/3052345)) |
| Genus / family | *Morbillivirus* (NCBITaxon:**11229**) / Paramyxoviridae (NCBITaxon:**11158**) |
| Genome | Non-segmented negative-sense ssRNA, ~15,894 nt, 6 genes / 8 proteins (N, P/V/C, M, F, H, L) |
| Acute-phase receptors | **SLAMF1/CD150** and **nectin-4**; *"Human neuronal cells lack the usual receptors SLAM and nectin-4"* **[snippet-level]**, which is why F-mediated receptor-independent fusion matters in CNS spread |
| Strain requirement | **Wild-type**, not vaccine strain |
| Genotypes documented in SSPE | D4, D7 (California), D6 (Argentina), B3 (South Africa, disputed) |

### 5.2 Environmental factors (non-infectious)

**No toxin, radiation, pollution or occupational exposure has been implicated in SSPE.** I found no CTD/TOXNET/EPA association. **Not applicable.** The environmental determinants of SSPE are entirely **epidemiological**: force of measles infection, vaccination coverage, age at exposure, and household crowding/intra-familial transmission.

A relevant **structural** environmental factor is vaccination-programme disruption: Papetti et al. report measles incidence rose *"to 120 per million in 2019, the highest since 2001"*, and attribute rising SSPE to falling vaccine adherence *"aggravated by COVID-19"* ([*Viruses* 2022;14(4):733](https://www.mdpi.com/1999-4915/14/4/733)). Global measles vaccination coverage *"has dropped from 83% in 2022 to 78% in 2024"* **[snippet-level]**, and CDC reports *"concerning trends in domestic MMR coverage that threaten maintenance of ongoing elimination"* **[snippet-level]**.

### 5.3 Lifestyle factors

**No smoking, diet, exercise or alcohol association retrieved.** **Not applicable.** The only behavioral factor that matters is **vaccine uptake** (a caregiver/population behavior, addressed in §13), and avoidance of travel to endemic areas with an unvaccinated infant (Wendorf 2017).

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Wild-type measles morbillivirus infects a young child** (most often <12 months, nearly always <2 years), producing acute measles with viraemia and SLAMF1/nectin-4-dependent lymphotropic and epitheliotropic spread. → *leads to* step 2. [MSD; Wendorf 2017: all cases with a measles history had it *"prior to 15 months of age"*]
2. **Measles-induced transient immunosuppression, acting on an immature immune system, permits incomplete viral clearance and seeding of the CNS.** → *results in* step 3. *This step is demonstrated in animals and inferred in humans:* the "dual-hit" model showed that a prior immunosuppressive LCMV infection converted a clearing infection into a persistent neuronal one ([Oldstone 2005, PMID 16260490](https://rupress.org/jem/article/202/9/1185/52960/A-role-for-dual-viral-hits-in-causation-of)). **The route and timing of human CNS entry are not established.**
3. **Virus persists in CNS neurons for years (median latency ~7–10 y)**, replicating intracellularly. → *permits* step 4. GO:0016032 *viral process*; GO:0019079 *viral genome replication*.
4. **Mutations accumulate across the persisting genome**, including **biased U→C / A→G hypermutation** (attributed, not proven, to ADAR1-type RNA editing), concentrated in **M**; ~2% of nucleotides change during persistence. → *branches* into 5a and 5b. ([Cattaneo 1988, PMID 3167982](https://pubmed.ncbi.nlm.nih.gov/3167982/))

   **Branch 5a — immune invisibility:**
5. **M-gene lesions abrogate M expression/function** (defective translation, loss of conformational epitopes, structural instability) → **suppression of infectious particle assembly and budding** → *the virus stops presenting extracellular virions to neutralizing antibody and stops forming visible syncytia*, i.e. immune evasion. → *feeds into* step 7. GO:0044790 *suppression of viral release by host*. ([Carter 1983, PMID 6888557](https://pubmed.ncbi.nlm.nih.gov/6888557/); [Ayata 1989, PMID 2915379](https://pubmed.ncbi.nlm.nih.gov/2915379/)). *"All these mutations in SSPE strains abrogate the expression or function of the M protein, thereby precluding the production of virus particles"* **[snippet-level]**

   **Branch 5b — spread capability:**
6. **F-gene missense mutations destabilize the prefusion conformation → hyperfusogenic F → cell–cell fusion in the absence of SLAM/nectin-4** → progressive **cell-to-cell, presumably trans-synaptic, transfer of nucleocapsids** through neuronal networks. → *feeds into* step 7. GO:0140253 *cell-cell fusion*; GO:0000768 *syncytium formation by cell-cell fusion*; GO:0061025 *membrane fusion*. *"Mutations in the F gene render the protein to be hyperfusogenic, enabling fusion in the absence of known MeV receptors and allowing progressive cell-to-cell spread of MeV genomes throughout the CNS"* **[snippet-level]**. Supported ex vivo: in human **iPSC-derived brain organoids** and mouse brain slice cultures, *"CNS adaptive mutations in F enhance the spread of virus ex vivo"* and *"The spread of virus in human brain organoids is blocked by an inhibitory peptide that targets F"* **[snippet-level]** ([mBio 2021 / PMC8263006](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263006); [hpscreg publication 3754](https://hpscreg.eu/browse/publication/3754))
7. **Spread proceeds as a genetic collective, not a single clone.** Two genome subpopulations (CG1, CG2) were present *"at variable frequencies in all 15 brain specimens examined"*, co-replicating in ~**90%** of cells in three distal regions, implying **genetic complementation** — a *"collective infectious unit"* with **F/H cytoplasmic-tail** mutations under frequency-dependent selection. → *results in* step 8. ([Yousaf 2023, doi:10.1371/journal.ppat.1011817](https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817); see also *"Collective fusion activity determines neurotropism of an en bloc transmitted enveloped virus"*, [PMID 36706187](https://pubmed.ncbi.nlm.nih.gov/36706187/))
8. **Expanding neuronal and glial infection produces cytopathology and inflammation in parallel:**
   - **Intranuclear and intracytoplasmic inclusion bodies** ("Dawson" inclusions) in neurons and glia; nucleocapsids in **oligodendrocytes and neurons**, granulofilamentous inclusions in **astrocytes** **[snippet-level]**. GO:0042405 *nuclear inclusion body*; GO:0016234 *inclusion body*; GO:0019013 *viral nucleocapsid*.
   - **Neuroinflammation**: perivascular lymphocytic/plasma-cell infiltration, microglial and astrocyte activation, **TNF-positive cells in SSPE brain** (*"In brain lesions in MS, and subacute sclerosing panencephalitis, TNF+ cells were demonstrated"* — [Hofman et al., *J Exp Med* 1989;170(2):607-612, PMID 2754393](https://pubmed.ncbi.nlm.nih.gov/2754393/)). GO:0150076 *neuroinflammatory response*; GO:0001774 *microglial cell activation*; GO:0048143 *astrocyte activation*.
   - **Massive, measles-specific intrathecal humoral response**: oligoclonal IgG in CSF/brain is *"most or all"* measles-reactive; expanded **CD138+ plasma cell clones from SSPE CSF were measles-specific** **[snippet-level]**; brain phage display yielded anti-**nucleocapsid** antibodies **[snippet-level]**. GO:0002455 *humoral immune response mediated by circulating immunoglobulin*. **This is the diagnostic biomarker (§10) but it does not clear the virus** — the central immunological paradox of SSPE: an overwhelming, antigen-specific response confronting a pathogen that never leaves the cytoplasm.
9. **Downstream tissue injury:** *"diffuse demyelination, intense fibrillary gliosis, neuronal loss and brain atrophy"*, with GFAP-positive fibrillary gliosis and loss of myelinated axons **[snippet-level]**. GO:0150103 *reactive gliosis*; GO:0043209 *myelin sheath*; GO:0043217 *myelin maintenance*; GO:0051402 *neuron apoptotic process*. (GO has **no "demyelination" term** — flag for ontology request.)
10. **Secondary tauopathy (downstream marker, not an upstream driver):** cryo-EM of tau filaments from two SSPE cases found *"the structures of tau filaments from two cases of SSPE are identical to those of CTE"* (Type I 92%/91% at 2.3/3.0 Å; Type II 8%/9%; core K274/S305–R379), with the authors suggesting *"the CTE tau fold can be caused by different environmental insults, which may be linked by inflammatory changes"* **[snippet-level]** ([Qi, Hasegawa et al., *Acta Neuropathol Commun* 2023, PMID 37143123, doi:10.1186/s40478-023-01565-2](https://actaneurocomms.biomedcentral.com/counter/pdf/10.1186/s40478-023-01565-2.pdf); PDB **8CAQ**). GO:1902988 *neurofibrillary tangle assembly*; GO:0048156 *tau protein binding*.
11. **Clinical translation of the lesion load:** cortical/limbic grey-matter involvement → stage I **behavioral/cognitive decline**; cortico-subcortical network hypersynchrony → stage II–III **periodic generalized myoclonus with periodic EEG complexes**; progressive white-matter and basal-ganglia involvement → **spasticity, dystonia, chorea, akinetic mutism**; occipital/retinal involvement → **cortical blindness, optic atrophy, chorioretinitis** (a branch that can *precede* the cognitive presentation); hypothalamic/brainstem involvement → **autonomic failure**, then death, *"often pneumonia is the terminal event"* (MSD).

**Branch — fulminant/atypical course (~10% of cases):** *"Atypical presentations, accounting for 10% of all cases"* (Papetti 2022); such cases *"usually ha[ve] a more fulminant course occurring within 1-6 months"* **[snippet-level]**, and death may follow *"within 3 months of diagnosis"* **[snippet-level]**. The molecular basis of the fulminant branch is **not established**.

### 6.2 Checklist coverage not captured above

- **Molecular pathways:** the retrievable pathway-level biology is **virus–host innate immunity** (type I IFN: GO:0060337 *type I interferon-mediated signaling pathway*; GO:0035455 *response to interferon-alpha*; GO:0051607 *defense response to virus*) and **adaptive immunity** (GO:0002250; GO:0019882 *antigen processing and presentation*; GO:0002456 *T cell mediated immunity*). **No canonical developmental-signalling pathway (Wnt, MAPK, mTOR, PI3K-AKT) has been implicated in SSPE in anything I retrieved.** I found no KEGG/Reactome/WikiPathways SSPE-specific pathway. **Not available.**
- **Protein dysfunction:** two distinct and opposite lesions in the same virus — **loss of function** (M: GO:0006457 *protein folding*, misfolding/instability, abolished particle assembly) and **gain of function** (F: destabilized prefusion state → hyperfusogenicity). This LOF/GOF pairing is the mechanistic core of SSPE.
- **Metabolic changes:** **no SSPE metabolomic or energy/lipid/amino-acid metabolism data retrieved** (HMDB, KEGG, MetaboLights, Metabolomics Workbench, LIPID MAPS). **Not available.** No MR spectroscopy data was retrieved either.
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect or channelopathy. The sole consistent biochemical abnormality is the **elevated CSF globulin fraction (20–60% of CSF protein)** and elevated measles-specific IgG in serum and CSF.
- **Molecular profiling:**
  - *Transcriptomics:* **GEO GSE272560** is the SSPE-brain dataset, companion to Yousaf 2023; its stated purpose was to examine *"the transcriptome of all brain specimens ... to test whether defective viral genomes could trigger innate immune responses"* **[snippet-level]** ([OmicsDI/GEO GSE272560](https://omicsdi.org/dataset/geo/GSE272560)). **GSE155884** is the human/organoid dataset tied to the measles F-protein mutation work ([OmicsDI](https://www.omicsdi.org/dataset/geo/GSE155884)); **GSE42264** is a mouse measles-brain dataset on hsp70/type-1-IFN immunity ([OmicsDI](https://www.omicsdi.org/dataset/geo/GSE42264)). I could not confirm GSE272560's platform or results — **flag as a dataset pointer, not a finding.**
  - *Proteomics, metabolomics, lipidomics:* **nothing SSPE-specific retrieved** from PRIDE/ProteomeXchange, MetaboLights/Workbench or LIPID MAPS. **Not available.**
  - *Genomic structural features:* the relevant "genome" is viral (15,894 nt, 6 genes); no human structural features apply.
- **Advanced technologies:**
  - *Single-cell / spatial:* Yousaf 2023 is effectively a **spatial viral-genomics** study — 15 spatially distinct brain regions, ~0.89 million reads/base, with single-cell-level **ampFISH** showing CG1/CG2 co-replication in ~90% of cells. This is the strongest single-cell-resolution SSPE dataset retrieved.
  - *Multi-omics integration:* none retrieved. **Not available.**
  - *Functional genomics (CRISPR/RNAi) screens:* **none retrieved for SSPE** (DepMap, GenomeRNAi, BioGRID ORCS). **Not available.** The closest functional perturbation evidence is reverse genetics — recombinant measles rescue from cloned DNA ([Radecke et al., *EMBO J* 1995;14(23):5773-5784, PMID 8846771](https://pubmed.ncbi.nlm.nih.gov/8846771/)) — used to map F/H neurovirulence determinants.

### 6.3 Upstream vs downstream summary

**Upstream:** wild-type measles infection in infancy → immune permissiveness → CNS persistence → genome mutation (M and F). **Midstream:** immune-invisible, assembly-defective, hyperfusogenic cell-to-cell spread as a complementing genome collective. **Downstream:** inclusion-body cytopathology, neuroinflammation, intrathecal measles-specific antibody, demyelination, fibrillary gliosis, neuronal loss, CTE-type tau deposition, atrophy. **Terminal:** autonomic/hypothalamic failure, aspiration pneumonia, death.

**Cell types (CL terms, verified this session):** CL:0000540 *neuron* (principal target), CL:0000128 *oligodendrocyte*, CL:0000127 *astrocyte*, CL:0000129 *microglial cell*, CL:0000125 *glial cell*, CL:0000542 *lymphocyte*, CL:0000084 *T cell*, CL:0000236 *B cell*, CL:0000786 *plasma cell*, CL:0000235 *macrophage*, CL:0000115 *endothelial cell* (perivascular cuffing), CL:0000121 *Purkinje cell* (cerebellar involvement).

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ:** brain (**UBERON:0000955**); the disease is by definition a **pan**encephalitis — both grey and white matter. Central nervous system: **UBERON:0001017**.
- **Secondary / also involved:** **retina (UBERON:0000966)** and **optic nerve (UBERON:0000941, label "cranial nerve II")** — chorioretinitis and optic atrophy; **spinal cord (UBERON:0002240)** in advanced neuropathological staging **[snippet-level]**; **lung** secondarily via aspiration pneumonia, *"often pneumonia is the terminal event"* (MSD).
- **Body systems:** **nervous system** (primary); **visual system**; **autonomic/neuroendocrine** (hypothalamic dysfunction — hyperthermia, diaphoresis, pulse and BP disturbance); **respiratory** (terminal); **digestive** (dysphagia → aspiration, enteral feeding need).

### Tissue and regional localization (UBERON, all verified this session)

| Structure | UBERON | Involvement |
|---|---|---|
| Cerebral cortex | **UBERON:0000956** | Grey-matter loss early, *"mainly in the amygdala, frontotemporal cortex and cingulate gyrus"* **[snippet-level, Radiopaedia]**; neuropathological staging suggests **occipital cortex first, then frontal cortex** **[snippet-level]** |
| Cerebral (hemisphere) white matter | **UBERON:0002437** | *"Demyelination is widespread in the white matter"*; *"marked demyelination with fibrillary gliosis ... in the cerebral white matter"* **[snippet-level]** |
| Occipital lobe | **UBERON:0002021** | *"lesions start in the occipital white matter and spread anteriorly"* **[snippet-level, 2021 case series]** |
| Parietal lobe | **UBERON:0001872** | Early patchy asymmetric T2/FLAIR change |
| Temporal lobe | **UBERON:0001871** | Early patchy asymmetric T2/FLAIR change |
| Periventricular white matter | **UBERON:0014932** | Confluent periventricular + subcortical hyperintensities **[snippet-level]** |
| Corpus callosum | **UBERON:0002336** | Later involvement; thinning in advanced disease |
| Basal ganglion | **UBERON:0002420** | Later involvement; *"mainly putamina"* **[snippet-level]** |
| Putamen | **UBERON:0001874** | See above |
| Thalamus | *no exact UBERON label*; use **UBERON:0004703** *dorsal thalamus* or **UBERON:0001897** *dorsal plus ventral thalamus* | Thalamic MRI change reported ([Stensbøl et al., *Ugeskr Laeger* 2025, PMID 41489140](https://pubmed.ncbi.nlm.nih.gov/41489140/)) |
| Brainstem | **UBERON:0002298** | Advanced-stage neuropathological involvement; pontine change reported (Stensbøl 2025); isolated inferior colliculus involvement in one atypical case **[snippet-level]** |
| Cerebellum | **UBERON:0002037** | Ataxia clinically; less prominent radiologically |
| Hypothalamus | *(not looked up this session)* | MSD: *"hypothalamic involvement (hyperthermia, diaphoresis, pulse and BP disturbance)"* in final phases |

**No exact UBERON term exists for "subcortical white matter"** (0 results on exact search) — use UBERON:0002437 or request a term.

### Cell populations targeted

Neurons (CL:0000540) and oligodendrocytes (CL:0000128) carry nucleocapsids; astrocytes (CL:0000127) show granulofilamentous inclusions **[snippet-level]**. Immunostaining of SSPE brain biopsies *"typically show positive measles staining within neurons, neuron support cells, and lymphocytes"* **[snippet-level]**. Lymphocytes (CL:0000542), T cells (CL:0000084) and plasma cells (CL:0000786) infiltrate perivascularly; TNF-positive cells are demonstrable ([PMID 2754393](https://pubmed.ncbi.nlm.nih.gov/2754393/)).

### Subcellular level (GO cellular component, verified this session)

- **GO:0042405** *nuclear inclusion body* — the Dawson intranuclear inclusions; *"Intranuclear inclusions appear in neurones and glial cells"* **[snippet-level]**
- **GO:0016234** *inclusion body* — cytoplasmic inclusions (no exact "cytoplasmic inclusion body" GO term)
- **GO:0019013** *viral nucleocapsid* — the spreading unit
- **GO:0005737** *cytoplasm* and **GO:0005886** *plasma membrane* — site of replication and of F-mediated fusion
- **GO:0045202** *synapse* — the inferred route of trans-synaptic transfer
- **GO:0043209** *myelin sheath* — target of demyelination
- **GO:0005634** *nucleus*, **GO:0042025** *host cell nucleus*, **GO:0005739** *mitochondrion*, **GO:0005783** *endoplasmic reticulum*, **GO:0005764** *lysosome* — available for annotation; **no SSPE-specific mitochondrial, ER-stress or lysosomal finding was retrieved.**

### Lateralization

**Bilateral but characteristically asymmetric, especially early.** Radiopaedia describes *"patchy, asymmetric white matter signal in the parietal and temporal lobes"* early, becoming *"generalized encephalomalacia"* later **[snippet-level]** ([Radiopaedia: SSPE](https://radiopaedia.org/articles/subacute-sclerosing-panencephalitis-1?lang=us)). Atypical **asymmetric periodic EEG complexes** are also described ([Praveen-kumar 2007, PMID 17652019](https://pubmed.ncbi.nlm.nih.gov/17652019/); 77-patient EEG study **[snippet-level]**). Focal presentations (hemiparesis) occur, more often in late-onset disease (George 2025).

---

## 8. Temporal Development

### Onset

- **Age:** childhood to young adult. MeSH: *"occurs primarily in children and young adults."* Wendorf: *"SSPE was diagnosed at a median age of 12 years (3–35 years)."* Papetti: *"median age at diagnosis of 12 years."* George 2025: mean age **16.7 ± 5.0 years**. Korean claims cohort: mean onset **21.2 years** (likely reflecting claims-based ascertainment; [Lee 2025, PMID 40485409](https://pubmed.ncbi.nlm.nih.gov/40485409/)). **Adult-onset (≥18 y) is a recognized subgroup**: 39/307 (**12.7%**) at NIMHANS, mean onset **20.9 ± 4.9 y** (range 18–43), *"25 males, 14 females"* ([Prashanth 2006, PMID 16464898](https://pubmed.ncbi.nlm.nih.gov/16464898/)); another review reported mean onset 25.4 y (range 20–35) **[snippet-level]**. Congenital onset: **not applicable**.
- **Latency from measles (the defining temporal feature):** MSD — *"typically 7 to 10 years after the original measles infection (although latency ranges from < 1 to nearly 30 years)."* Wendorf — *"a latency period of 9.5 years (2.5–34 years)."* Papetti — *"varying from 1 month to 27 years."* MeSH — *"approximately 2-8 years."* StatPearls — 7–10 y, *"shorter when measles was caught before age 2 or within a family"* **[snippet-level]**. Chettouh 2025 (Algiers, very young cohort): SSPE appeared **~3 years** after infection. A 2025 case series: mean **7.1 y** (range 4–9) **[snippet-level]**. A Turkish registry found the latent interval **fell from 9.9 to 5.9 years** over the study period **[snippet-level]** ([PMID 11545478](https://pubmed.ncbi.nlm.nih.gov/11545478/)). Adult-onset cases have a **significantly longer** measles-to-symptom interval (p<0.0001; Prashanth 2006).
- **Onset pattern:** **insidious/subacute**. Initial signs are subtle — MSD lists declining school performance, forgetfulness, temper tantrums, distractibility, sleeplessness. Importantly, *"Very short intervals after measles usually point to acute measles encephalitis or acute disseminated encephalomyelitis rather than SSPE"* **[snippet-level]** ([CDC EID](https://wwwnc.cdc.gov/eid/article/32/11/26-1395)).

### Progression

- **Stages:** Jabbour I–IV (§3.1); Gascon G:I–G:IV as an alternative.
- **Rate:** **variable but predominantly relentlessly progressive.** Three recognized tempos: (i) typical subacute progression over **1–3 years**; (ii) **acute fulminant** (~10% atypical; death within 1–6 months, sometimes *"within 3 months of diagnosis"*) **[snippet-level]**; (iii) **chronic/long-survivor** course (see below).
- **Course pattern:** progressive; a **chronic relapsing–remitting** pattern is explicitly recognized in the Dyken major-criterion list (MSD: *"acute/rapidly, subacute, or chronic progressive disease, chronic relapsing-remitting disease"*). Donner et al. described two patients who appeared to recover after ~2 years, one relapsing after 8 years ([*JNNP* 1972, PMID 4113955](https://pubmed.ncbi.nlm.nih.gov/4113955/)) **[snippet-level]**.
- **Duration:** not self-limited; **chronic and terminal**, typically death 1–3 years from onset (MeSH; MSD; Wendorf: *"death typically occurring within 1–3 years of symptom onset"*).

### Patterns

- **Remission:** mostly **spontaneous and partial**, not treatment-induced. **19/307 (6.2%)** at NIMHANS had a benign course beyond 3 years, with *"stabilization, remissions, and some functional recovery"* ([Prashanth et al., *Brain Dev* 2006;28(7):447-452, PMID 16554134](https://pubmed.ncbi.nlm.nih.gov/16554134/)). Reported spontaneous-remission rates cluster at **~5–6%** **[snippet-level]**; the Gascon trial authors used *"the 5 to 10% spontaneous remission rates reported in the literature"* as their comparator ([Gascon, *J Child Neurol* 2003;18(12):819-827](https://kenbenoit.net/pdfs/J%20Child%20Neurol-2003-Gascon-819-27.pdf)). *"spontaneous remission and prolonged survival beyond 4 years is rarely reported"* **[snippet-level]**. Recent long-survivor series: [Makharia et al., *Ann Indian Acad Neurol* 2025, PMID 40024890](https://pubmed.ncbi.nlm.nih.gov/40024890/).
- **Critical periods — two, and they are the actionable ones:**
  1. **The vulnerability window: infancy, especially <12 months.** This is when measles infection confers the highest SSPE risk (1:609 for <12 months vs 1:1367 for <5 years; Wendorf 2017). Prevention must act here.
  2. **The intervention window: early clinical stage.** The 2024/2025 systematic review found *"Ribavirin combined with interferon and Isoprinosine showed favorable outcomes, particularly in early-stage patients"* **[snippet-level]** ([*Neurologijos seminarai*](https://www.journals.vu.lt/neurologijos_seminarai/en/article/view/38407/39252)); Papetti et al. attributed one patient's progression to *"a cerebral abscess that delayed therapy"*. Imaging may open this window earlier: FDG-PET showed abnormalities **earlier than MRI** in 16 patients ([Yilmaz et al., *Clin Nucl Med* 2010, PMID 20706040](https://pubmed.ncbi.nlm.nih.gov/20706040/)) **[snippet-level]**, and sleep-deprived EEG has been proposed as an early diagnostic tool ([Coban et al., *Dusunen Adam* 2025, PMID 42460048](https://pubmed.ncbi.nlm.nih.gov/42460048/)).

---

## 9. Inheritance and Population

### Epidemiology

**Risk per measles case (the most meaningful denominator for SSPE):**

| Estimate | Population / period | Source |
|---|---|---|
| **4–11 per 100,000** wild-type measles cases | General | MSD: *"SSPE occurs in approximately 4 to 11 cases per 100,000 people with wild-type measles"*; Papetti 2022: *"4 to 11 cases of SSPE are expected per 100,000 cases of MeV"* |
| **18 per 100,000** | Infection at <1 y | Papetti 2022 |
| **~6.5–11 per 100,000** | 2024 systematic review | [*Neurologijos seminarai* 2024](https://www.journals.vu.lt/neurologijos_seminarai/en/article/view/38407/39252) **[snippet-level]** |
| **up to 27.9 per 100,000** | LMICs | Mubbashir 2025 **[snippet-level]** |
| **~1 in 10,000** | General framing | Yousaf 2023 Introduction: *"SSPE, which occurs in about 1 in 10,000 individuals typically 5–10 years after they experience an acute infection as a child"* |
| **1:1367** (<5 y) and **1:609** (<12 mo) | California measles 1988–1991 | [Wendorf 2017](https://academic.oup.com/cid/article/65/2/226/3106013): *"the incidence of SSPE was 1:1367 for children <5 years, and 1:609 for children <12 months at time of measles disease"* (9,564 measles cases <5 y; 3,651 <12 mo) |
| **1:4635**, true risk ~half | US 1989–1991 resurgence | Wendorf 2017 Introduction |
| **~1:5560** (<1 y) | England & Wales | Wendorf 2017 Introduction |
| **up to 1:1700** (<5 y) | Germany | Wendorf 2017 Introduction |
| **~1:600** (<12 mo), **~1:1300** (<5 y) | General | MSD |
| **~1 per 1,000,000 vaccinees** (historical; attributed to prior unrecognized measles, not vaccine) | — | MSD |
| **40–1700 per million** measles cases | *"analyses of more recent measles outbreaks"* | Merck Manual **[snippet-level; wide range, underlying studies unclear]** |

**Population-based incidence:**

| Estimate | Setting | Source |
|---|---|---|
| **0.2–40 cases per million population/year** | Worldwide range | Papetti 2022 (verbatim) |
| **~1 per 100,000 population** (pre-vaccine, developed countries); *"100 times higher in some developing nations"* | Pre-vaccine | Wendorf 2017 Introduction |
| **3.5 per 10,000,000 persons <20 y/year** | US 1960–1976 registry | **[snippet-level]** |
| **~0.06 per million children/year** (4 cases, 1997–2000) | Canada, Canadian Paediatric Surveillance Program | [Campbell et al., *BMC Pediatr* 2005;5:47, PMID 16356180, PMC1343569](https://pubmed.ncbi.nlm.nih.gov/16356180/) **[summary-level]** |
| **~10 cases/year** | US, NORD estimate | [NORD](https://rarediseases.org/rare-diseases/subacute-sclerosing-panencephalitis/) **[snippet-level]** |
| **47 cases** with onset 1990–2002 (31 M / 16 F) | England & Wales | [Arch Dis Child 2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC1719740) **[snippet-level]** |
| **2,736 "SSPE" cases, 2007–2022**; measles reached **zero in 2021**; SSPE incidence peaked **2014** | Republic of Korea, HIRA claims + KDCA | [Lee et al., PMID 40485409](https://pubmed.ncbi.nlm.nih.gov/40485409/) **[snippet-level]** — **treat with strong caution:** a claims-code-based count of 2,736 cases with a reported **M:F of 13.0:1** and mean onset 21.2 y is implausible for true SSPE and almost certainly reflects diagnostic-code misclassification. Use the trend, not the count. |

**Surveillance limitations are a first-order problem here.** *"For Germany, there is no notification or central documentation of SSPE cases. Therefore, information on the absolute number of SSPE cases and on the SSPE incidence in Germany is lacking"* **[snippet-level]**; *"Direct comparison of countries is problematic because methods and quality of ascertainment have been inconsistent"* **[snippet-level]**. Measles under-reporting compounds it (Wendorf's unread section reportedly cites 45% in New York and 51% in Los Angeles, 1989 — **unverified**). **GARD does not publish a prevalence figure**, stating only *"Symptoms: May start to appear at any time in life. Cause: GARD does not currently have information about the cause of this disease"* ([GARD 7708](https://rarediseases.info.nih.gov/diseases/7708/subacute-sclerosing-panencephalitis)) — itself a knowledge-base gap worth noting. **Orphanet's prevalence class for ORPHA:2806 could not be retrieved** (bot-blocked).

### Genetic etiology parameters

| Parameter | Value |
|---|---|
| Inheritance pattern | **Not applicable — not genetically inherited** ([MedGen 52527](https://www.ncbi.nlm.nih.gov/medgen/52527)). The HP:0000007 "Autosomal recessive inheritance" annotation on OMIM:260470 is an artifact — **do not ingest** |
| Penetrance | Not applicable (no causal genotype). The analogous quantity is **risk per measles infection**, which is low and strongly **age-at-infection dependent** |
| Expressivity | Not applicable genetically; **clinical expressivity is highly variable** (fulminant vs typical vs long-survivor; typical vs atypical vs adult-onset) |
| Genetic anticipation | Not applicable — no repeat expansion |
| Germline mosaicism | Not applicable |
| Founder effects | Not applicable. Geographic clustering reflects **measles epidemiology and vaccination coverage**, not founder variants |
| Consanguinity | No role established. Candidate susceptibility studies were not consanguinity-based |
| Carrier frequency | Not applicable |

### Population demographics

- **Sex ratio:** consistent **male excess**. MSD: *"Males are more often affected."* Wendorf: **2.4:1**. Papetti: **2.8:1**. George 2025: **79.9% male (≈4:1)**. England & Wales 1990–2002: 31 M / 16 F (**1.9:1**). Adult-onset NIMHANS: 25 M / 14 F (**1.8:1**). One paediatric-weighted series: **76.62% male, 3.27:1** **[snippet-level]**. (The Korean 13:1 figure is an outlier — see caution above.) **The biological basis of the male excess is unexplained in everything I retrieved.**
- **Geographic distribution:** *"SSPE is exceedingly rare in the United States and Western Europe because of widespread measles vaccination"* (MSD). Burden is concentrated in **low- and middle-income and under-vaccinated settings** — large recent cohorts come from **India** (144 and 307 cases), **Algeria** (47 children), and **Turkey**; Gunasekaran & Saini 2025 emphasize *"the high burden in low- and middle-income countries with inadequate vaccine coverage"* **[snippet-level]** ([*Semin Pediatr Neurol* 2025;54:101207, PMID 40701692](https://pubmed.ncbi.nlm.nih.gov/40701692/)). Re-emergence in high-income settings is being reported as vaccination coverage falls ([Errichiello et al., *Ital J Pediatr* 2025, PMID 40483442](https://pubmed.ncbi.nlm.nih.gov/40483442/) — *"SSPE as a re-emerging condition due to low vaccination coverage"*; Papetti 2022; [Stensbøl 2025, PMID 41489140](https://pubmed.ncbi.nlm.nih.gov/41489140/) — a Danish report of an 11-year-old Syrian boy).
- **Ethnicity / birthplace:** in California, **7 (41%) Asian/Pacific Islander, 6 (35%) Hispanic, 4 (24%) White non-Hispanic**; **8 (47%) US-born, 8 (47%) foreign-born**; of 4 known not infected in the US, 3 (25%) were infected in their birth country (Wendorf 2017). Imported/adopted-child cases are documented ([Bonthius et al., *Emerg Infect Dis* 2000, PMID 10905971](https://pubmed.ncbi.nlm.nih.gov/10905971/)). **These distributions reflect measles exposure and vaccination access, not ancestry-linked susceptibility.**
- **Geographic distribution of specific variants:** applies to **viral genotypes**, mirroring regional measles circulation — D4/D7 (California imports), D6 (Argentina 1998), B3 (South Africa 2009–2010).
- **Age distribution:** bimodal-ish in practice — a large childhood/adolescent peak (median diagnosis 12 y) plus a distinct adult-onset tail (~12.7% ≥18 y). Very-young-onset (<4 y) cases progress rapidly and have a poorer prognosis ([Yilmaz et al., *Brain Dev* 2006, PMID 16829007](https://pubmed.ncbi.nlm.nih.gov/16829007/)) **[snippet-level]**.
- **Pregnancy:** SSPE occurs in pregnancy; 5 of 7 pregnant women in the NIMHANS cohort had successful deliveries ([Prashanth 2006, PMID 16464898](https://pubmed.ncbi.nlm.nih.gov/16464898/)); a diagnosis made only at autopsy after treatment for suspected autoimmune encephalitis is reported ([Chiu et al., *Lancet Infect Dis* 2016, PMID 26809815](https://pubmed.ncbi.nlm.nih.gov/26809815/)) **[snippet-level]**.

---

## 10. Diagnostics

### 10.1 Clinical criteria — Dyken's criteria

Original reference: **Dyken PR. "Subacute sclerosing panencephalitis. Current status." *Neurol Clin* 1985 Feb;3(1):179–196** (citation verified via multiple indexing sources; the article itself was not retrieved). Modified versions circulate, so the exact 1985 wording should be confirmed against the original **[flagged]**.

As reproduced by MSD: *"Two major criteria and one minor criterion are required for diagnosis."*

- **Major criteria:**
  1. *"Anti-measles titres ≥ 1:4 in cerebrospinal fluid (CSF) or ≥ 1:256 in serum"*
  2. Characteristic course — typical (*"acute/rapidly, subacute, or chronic progressive disease, chronic relapsing-remitting disease"*) or atypical (*"seizures, presentation in infancy or adulthood, or prolonged early/subtle symptoms"*)
- **Minor criteria:** characteristic EEG findings; elevated CSF globulin; characteristic brain biopsy findings; molecular genetic detection of mutated wild-type measles genome.

Note a **discrepancy in the literature** on the criterion count: MSD and several reviews say *"two major and one minor"*, while Papetti 2022 and another review describe *"two major and four minor criteria"* as the criterion set (i.e. four candidate minor criteria, of which one is needed). Papetti's own cases *"fulfilled 3 out of the 4 criteria"*. Record the structure, not a single count.

### 10.2 Laboratory tests and biomarkers

| Test | Finding | Source |
|---|---|---|
| **CSF anti-measles antibody (the key biomarker)** | Elevated; titre ≥1:4 is a major criterion. Wendorf Table 2: CSF IFA titres 1:512–1:2048, or index values 12.0–21.3 | [Wendorf 2017](https://academic.oup.com/cid/article/65/2/226/3106013); MSD |
| **Serum anti-measles IgG** | Markedly elevated; ≥1:256 major criterion. Wendorf serum EIA 18.7–>30, or 1:10240 by titre; footnote: *"Median optical density index of serum for 2045 non-SSPE encephalitis cases in California with detectable measles immunoglobulin G by EIA is 9.85 (range, 1.01–29.53)"*, and *"EIA indices ≥1.0 indicates presence of measles antibody"* | Wendorf 2017 |
| **CSF globulin / IgG index** | *"CSF globulin is almost always elevated, constituting up to 20 to 60% of CSF protein"* — a minor criterion | MSD |
| **CSF oligoclonal bands** | Present and **measles-specific** (HP:6000397) | **[snippet-level]**; Oldstone & Tishon *PNAS* 1973 |
| **Routine CSF (cells, protein, glucose, pressure)** | Characteristically **normal** — *"normal pressure, cell count, and total protein content"*. Wendorf: WBC 0–12, protein 20–62 (one outlier 817), glucose 51–83 | MSD; Wendorf 2017 |
| **Molecular detection of measles RNA** | Minor criterion; metagenomic/NGS diagnosis reported ([Liu et al., *Open Forum Infect Dis* 2025, PMID 40893417](https://pubmed.ncbi.nlm.nih.gov/40893417/)) | MSD; **[snippet-level]** |
| **Western blot antibody profile** | SSPE patients had high antibody responses, *"especially to the P protein"* ([Hankins & Black, *J Clin Microbiol* 1986, PMID 3531224](https://pubmed.ncbi.nlm.nih.gov/3531224/)) | **[snippet-level]** |
| **Systemic inflammatory indices (emerging prognostic biomarker)** | Pan-immune inflammation value (PIV), SII and NLR were higher in 40 SSPE patients vs 40 matched controls; **PIV independently predicted death (OR 3.25, 95% CI 1.45–7.28; AUC 0.87)**; case fatality 35% | [Özgör et al., *Viruses* 2025;18(1):18, PMID 41600783, PMC12846612, doi:10.3390/v18010018](https://pubmed.ncbi.nlm.nih.gov/41600783/) **[summary-level; single-centre, retrospective, needs the authors' own call for multicentre prospective validation]** |

**LOINC codes were not retrieved in this session** for these assays. **Not available.**

### 10.3 Electrophysiology

- **EEG (the signature test).** *"periodic complexes with high-voltage diphasic waves occurring synchronously throughout the recording"* (MSD). Quantitatively: periodic delta-wave complexes in **53/63 abnormal EEGs (84.12%)** of a 77-patient series **[snippet-level]** ([EEG patterns study, PMC8286205](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8286205/)); typical periodic complexes in **37/58** and atypical in **21/58**, with frontally dominant slowing linked to diffuse cerebral oedema ([Praveen-kumar 2007, PMID 17652019](https://pubmed.ncbi.nlm.nih.gov/17652019/)); periodic complexes in **22/47** children (Chettouh 2025) and **4/4** (Papetti 2022). Atypical variants include asymmetric periodic complexes and spike-and-slow-wave patterns **[snippet-level]**. In stage IV the EEG becomes *"low voltage with no periodic slow wave complexes."* **Sleep-deprived EEG** has been proposed as an early diagnostic tool ([Coban 2025, PMID 42460048](https://pubmed.ncbi.nlm.nih.gov/42460048/)). *"When the electroencephalography (EEG) shows evidence of pseudoperiodic complexes, a diagnosis of SSPE is suspected especially among unimmunized children or children with exposure to measles in early childhood"* **[snippet-level]**.
- **EMG / nerve conduction / ECG:** no established diagnostic role retrieved. **Not applicable.**
- NCIT:**C38054** *Electroencephalography*.

### 10.4 Imaging

- **MRI (NCIT:C16809):** MSD — *"CT or MRI may show cortical atrophy or white matter lesions"*; the MSD figure shows a *"focal left frontal subcortical abnormality at presentation"* progressing to *"advanced and diffuse cortical atrophy"* at 3 months. Radiopaedia: early patchy asymmetric parietal/temporal T2/FLAIR white-matter change, early grey-matter loss (amygdala, frontotemporal cortex, cingulate gyrus), then corpus callosum and basal ganglia, then generalized encephalomalacia **[snippet-level]**. Serial MRI: focal high-T2 white matter change is earliest, **atrophy follows and lags behind it**; basal ganglia (mainly putamina) and cortical grey matter less commonly involved **[snippet-level]**. Papetti: T2 hyperintensities in **4/4**. Chettouh 2025: MRI **normal in 24, abnormal in 21** of 47 — **a normal MRI does not exclude SSPE**, which is clinically important.
- **Crucial caveat:** *"Clinical status correlates poorly with MRI severity"* **[snippet-level]**. Do not stage with MRI.
- **FDG-PET:** showed abnormalities **earlier than MRI** in 16 patients ([Yilmaz 2010, PMID 20706040](https://pubmed.ncbi.nlm.nih.gov/20706040/)) **[snippet-level]** — the most promising early-detection imaging modality retrieved.
- **MR spectroscopy:** no SSPE data retrieved. **Not available.**

### 10.5 Biopsy / pathology

Characteristic brain-biopsy findings are a Dyken minor criterion. Expected findings: **intranuclear and intracytoplasmic inclusion bodies** in neurons and glia (Dawson's 1933 description gave the disease its "inclusion body encephalitis" name **[snippet-level]**); **nucleocapsids in oligodendrocytes and neurons**, granulofilamentous inclusions in astrocytes; **diffuse demyelination with intense fibrillary gliosis, neuronal loss and brain atrophy**; perivascular lymphocytic infiltration; immunostaining *"positive measles staining within neurons, neuron support cells, and lymphocytes"* **[snippet-level]**. Wendorf: intranuclear inclusions in case 3, measles inclusions in case 9. Tau pathology was reported in **all** SSPE cases in one immunohistochemical study **[snippet-level]**, with CTE-identical filament structure by cryo-EM ([PMID 37143123](https://actaneurocomms.biomedcentral.com/counter/pdf/10.1186/s40478-023-01565-2.pdf)). NCIT:**C51766** *Biopsy of Brain*. **Biopsy is rarely needed** — Papetti's four patients were diagnosed without it. Note: *"No standardized IHC panel or antibody protocol"* was found in any retrieved source **[gap]**.

### 10.6 Genetic testing

**Human genetic testing has no diagnostic role in SSPE.** Specifically:

| Modality | Utility |
|---|---|
| WGS / WES | **No role** for diagnosis. Useful only to **exclude** genetic mimics (leukodystrophies, NCL, juvenile Huntington, Wilson disease) |
| Gene panels | **No SSPE panel exists.** Leukodystrophy/progressive-myoclonic-epilepsy panels may be used for differential exclusion |
| Single-gene testing | **No role** |
| CMA / karyotype / FISH | **No role** |
| mtDNA testing | **No role** (differential exclusion only) |
| Repeat expansion testing | **No role** (differential exclusion only, e.g. juvenile HD) |

**The "molecular genetic" Dyken minor criterion refers to detecting the *viral* genome** — *"molecular genetic detection of mutated wild-type measles genome"* (MSD) — i.e. RT-PCR/sequencing of measles RNA, not host genotyping. NCIT:**C17003** *Polymerase Chain Reaction*. I could not reach GTR or ClinGen in this session to confirm registered test offerings; **not confirmed**.

### 10.7 Omics-based diagnostics

- **RNA-seq / metagenomic sequencing:** emerging as a diagnostic route for detecting measles RNA (Liu 2025, PMID 40893417) **[snippet-level]**; the research-grade exemplar is deep sequencing of brain-derived measles genomes (Yousaf 2023).
- **Proteomics, metabolomics, epigenomics, liquid biopsy:** **no SSPE diagnostic application retrieved.** **Not available.** (The nearest analogue to liquid biopsy is CSF measles antibody/RNA, already standard of care.)

### 10.8 Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| Acute measles encephalitis / ADEM | Short interval after measles (days–weeks), not years **[snippet-level, CDC EID]** |
| **MIBE** | Immunocompromised host, short latency, shares the F/M molecular signature; conflated with SSPE in MeSH and ICD-11 |
| Autoimmune encephalitis | Clinically mimicked; a pregnant patient was treated for suspected autoimmune encephalitis and diagnosed only at autopsy (Chiu 2016, PMID 26809815). ADEM-mimicking SSPE: EEG + CSF measles antibody *"helped avoid immunosuppression"* ([Gowda 2025, PMID 40250857](https://pubmed.ncbi.nlm.nih.gov/40250857/)) **[snippet-level]** |
| Genetic leukodystrophies (Canavan, Krabbe, X-ALD) | *"children tend to get misdiagnosed as genetic leukodystrophies due to the atypical findings"* **[snippet-level]**; distinguished by MRI pattern + enzymology/genetics |
| Wilson disease | Standard exclusion (reported as tested and negative in SSPE case series) **[snippet-level]**; ceruloplasmin/copper, KF rings |
| Juvenile Huntington disease | Standard exclusion **[snippet-level]**; *HTT* repeat expansion |
| Variant CJD | Listed in review differentials **[snippet-level]** |
| Atypical multiple sclerosis | Listed; distinguished because in MS only part of the oligoclonal IgG is measles-reactive, whereas in SSPE *"most or all"* is **[snippet-level]** |
| Neuronal ceroid lipofuscinosis / progressive myoclonic epilepsies | Clinically overlapping (dementia + myoclonus) — **but I retrieved no source describing the discriminating features**. **Gap.** |
| Neurometabolic / paraneoplastic encephalopathies | Reviews advise excluding *"metabolic, demyelinating, genetic, infectious, and paraneoplastic diseases"* **[snippet-level]** |
| Primary psychiatric illness | Real pitfall given stage IA presentation; a case series specifically addresses combined neurological and psychiatric features ([Kumar & Madhaw, *Indian J Psychiatry* 2025, PMID 40291041](https://pubmed.ncbi.nlm.nih.gov/40291041/)) |

A diagnostic-challenge series describes misleading presentations: *"onset of the disease before age 2 years, seizures occurring before the onset of myoclonia and/or behavioral symptoms"*, advising SSPE be ruled out only after common causes are excluded **[snippet-level]** ([PMID 22002104](https://pubmed.ncbi.nlm.nih.gov/22002104/)). Other atypical presentations documented in 2025: Balint's syndrome with dysautonomia (PMID 40064161), opsoclonus–myoclonus–ataxia ([*JAMA Neurol* 2025;82(7):745-746, PMID 40323619](https://pubmed.ncbi.nlm.nih.gov/40323619/)), **epileptic spasms rather than myoclonus** ([PMID 40695445](https://pubmed.ncbi.nlm.nih.gov/40695445/)), jaw-opening myoclonus ([PMID 40024891](https://pubmed.ncbi.nlm.nih.gov/40024891/)), and bilateral necrotizing neuroretinitis (PMID 39904487).

### 10.9 Screening

**There is no screening test for SSPE and no asymptomatic-screening programme.** Newborn screening, carrier screening and cascade screening are **not applicable** (no heritable genotype). The functional equivalent of screening is **targeted clinical vigilance** in the at-risk group — children infected with measles in infancy — plus Wendorf's explicit recommendation: *"Clinicians should be aware of SSPE in patients with compatible symptoms, even in older patients with no specific history of measles infection."* **This is the correct annotation for the screening field: no screening exists; prevention operates upstream through immunization (§13).**

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Overall:** MSD — *"The disease is almost invariably fatal, with a mortality rate of up to 95% within 1 to 3 years (often pneumonia is the terminal event), although some patients have a more protracted course."* Wendorf — *"death typically occurring within 1–3 years of symptom onset."* MeSH — *"DEATH usually occurs 1-3 years after disease onset."*
- **Best quantitative survival curve retrieved:** a standardized follow-up study of **118 patients** reported *"Survival followed an exponential curve with an average half-life of 1.8 years; 41% of the patients survived beyond two years"* **[snippet-level]** ([JAMA Neurology / Archives of Neurology](https://jamanetwork.com/journals/jamaneurology/fullarticle/577907) — full citation not retrieved). Because the curve is exponential, the ~**1.8-year half-life approximates median survival** (this is an inference, not a stated figure).
- **Cohort mortality:**
  - **48%** mortality among 73 patients with follow-up data (144-case Indian cohort), with **55.2% in late-onset vs 33.3% in childhood-onset**, p=0.08 (not significant) ([George 2025, PMID 40432323](https://pubmed.ncbi.nlm.nih.gov/40432323/)) **[snippet-level]**
  - **35%** case fatality in a 40-patient Turkish cohort ([Özgör 2025, PMID 41600783](https://pubmed.ncbi.nlm.nih.gov/41600783/)) **[summary-level]**
  - **10/17 (59%) deceased, 1 (6%) alive, 6 (35%) lost to follow-up** (Wendorf 2017)
- **Fulminant subset:** death *"within 3 months of diagnosis"* **[snippet-level]**.
- **5-/10-year survival rates:** **not available** — no SEER-type registry exists for SSPE, and *"long-term data are limited, with a maximum follow-up of about 10 years"* in one review **[snippet-level]**.
- **Life expectancy with vs without treatment:** no treatment has demonstrated a survival benefit in a controlled comparison (§12). Effectively, life expectancy from onset is ~1–3 years regardless.
- **Disease-specific mortality:** essentially all deaths in diagnosed SSPE are disease-attributable, mediated most often by **aspiration pneumonia**.

### Morbidity and function

- **Functional outcome:** only **~23% good outcome (mRS ≤3)** in the 144-case cohort ([George 2025](https://pubmed.ncbi.nlm.nih.gov/40432323/)) **[snippet-level]**.
- **Disability trajectory:** total and progressive — loss of independent ambulation (stage II), loss of sitting and vision (IIIB), vegetative state (IV).
- **QoL instruments:** no SSPE-specific EQ-5D/SF-36/PROMIS data (§3.3). **Not available.** mRS is the de facto functional outcome measure in the recent literature.
- **ICF coding:** not retrieved. **Not available.**

### Complications

Aspiration and **pneumonia** (the usual terminal event, per MSD); dysphagia requiring enteral feeding; status myoclonus/refractory seizures; spasticity and contractures; cortical blindness and optic atrophy; autonomic instability (hyperthermia, diaphoresis, BP/pulse disturbance); immobility complications. One Papetti case had a **cerebral abscess** that delayed therapy. For aspiration pneumonia specifically, no SSPE-specific guidance exists; the [BTS clinical statement on aspiration pneumonia](https://brit-thoracic.org.uk/document-library/clinical-statements/aspiration-pneumonia/bts-clinical-statement-on-aspiration-pneumonia) notes *"the existing literature on AP is of insufficient depth and quality to construct formal, comprehensive guidelines"* and that *"there is no evidence that respiratory physiotherapy is of benefit"* where consolidation exists without excess secretions **[snippet-level]**.

### Recovery potential

- **Spontaneous stabilization/remission in ~5–6%** of patients, sometimes with functional recovery: **19/307 (6.2%)** had a benign course beyond 3 years ([Prashanth, *Brain Dev* 2006, PMID 16554134](https://pubmed.ncbi.nlm.nih.gov/16554134/)). The JAMA study reported *"long-term, substantial improvement in 5% of stage 4 patients and modest improvement in 18%"* **[snippet-level]**. Long-survivor reports continue ([Makharia 2025, PMID 40024890](https://pubmed.ncbi.nlm.nih.gov/40024890/); [Menon 2025 preprint, doi:10.21203/rs.3.rs-5899666/v1](https://doi.org/10.21203/rs.3.rs-5899666/v1); [Jain et al., *Tremor Other Hyperkinet Mov* 2024, PMID 39583179](https://pubmed.ncbi.nlm.nih.gov/39583179/) — substantial improvement on interferon + isoprinosine).
- **Critically, spontaneous remission is the main confounder in treatment evaluation** — the 5–10% background remission rate is the yardstick any uncontrolled therapy claim must beat (Gascon 2003).

### Prognostic factors and biomarkers

| Factor | Direction | Source |
|---|---|---|
| **Early clinical stage at treatment initiation** | Better | 2024/2025 systematic review: favourable outcomes *"particularly in early-stage patients"* **[snippet-level]** |
| **Very young onset (<4 y)** | Worse — rapid progression | [Yilmaz, *Brain Dev* 2006, PMID 16829007](https://pubmed.ncbi.nlm.nih.gov/16829007/) **[snippet-level]** |
| **Late/adult onset** | Possibly worse mortality (55.2% vs 33.3%), **not statistically significant** | George 2025 **[snippet-level]** |
| **Fulminant/atypical course** | Much worse | **[snippet-level]** |
| **High Pan-Immune Inflammation Value** | Worse — independent predictor of death, OR 3.25 (95% CI 1.45–7.28), AUC 0.87 | Özgör 2025, PMID 41600783 **[summary-level, needs validation]** |
| MRI severity | **Not** prognostic — *"Clinical status correlates poorly with MRI severity"* | **[snippet-level]** |
| Treatment adherence | ~two-thirds adherent to intrathecal interferon where recorded; predictors of outcome were **not statistically significant** in that cohort | George 2025 **[snippet-level]** |

Prashanth et al. explicitly *"call for prognostic markers"* ([PMID 16554134](https://pubmed.ncbi.nlm.nih.gov/16554134/)) — the PIV finding is the first candidate retrieved, and it remains unvalidated. **No FDA-qualified prognostic biomarker exists for SSPE.**

---

## 12. Treatment

**Bottom line first:** there is **no cure and no therapy of proven benefit**. MSD states flatly: *"Antiseizure medications and other supportive measures are the only accepted treatments"*, and that antivirals and immunomodulators *"have generally not proved helpful beyond modest or transient effects."* Gunasekaran & Saini 2025: *"there is no effective antiviral, so care is supportive"* **[snippet-level]**. Reviews note *"no standardized treatment protocol has been established"* **[snippet-level]**.

### 12.1 Pharmacotherapy (disease-directed, all off-label/experimental)

| Agent | Class / MoA | Route | Evidence | Ontology |
|---|---|---|---|---|
| **Inosine pranobex (isoprinosine / inosiplex)** | Immunomodulator | Oral, 100 mg/kg/day (Papetti) | **The only agent tested in a randomized trial.** Gascon 2003: satisfactory outcome (stabilization/improvement) in **34%** oral-inosiplex-alone vs **35%** inosiplex + intraventricular IFN-α2b — *"exceeded the 5 to 10% spontaneous remission rates reported in the literature"*, but **the two arms were equivalent**. The 2024/2025 systematic review found **isoprinosine monotherapy produced the highest progression rates** **[snippet-level]** | NCIT:**C601**; CHEBI:**755923** |
| **Interferon alfa (IFN-α2b)** | Type I interferon | **Intrathecal / intraventricular** (Rickham or Ommaya reservoir) | Added no benefit over oral inosiplex in the only RCT. Papetti protocol: 100,000 U/m² escalating to 1,000,000 U/m²/day over 5 days, then 1,000,000 U/m² weekly × 6 months, then monthly. Most patients in the 144-case Indian cohort were prescribed intrathecal interferon (George 2025). A continuous intraventricular infusion technique via subcutaneous pump has been described ([Tengattini et al., *Acta Neurochir* 2025, PMID 41205057, PMC12596275](https://pubmed.ncbi.nlm.nih.gov/41205057/)) | NCIT:**C225** *Recombinant Interferon Alfa* / NCIT:**C1953** *Recombinant Interferon Alfa-2b*; CHEBI:**753470**. Routes: NCIT:**C38277** *Intraventricular*, NCIT:**C38267** *Intrathecal* |
| **Ribavirin** | Nucleoside analogue | **Intraventricular** (also IV/oral) | 5 patients treated intraventricularly; **4 improved clinically or had reduced antibody titres**, side effects transient, dosing guided by CSF ribavirin levels ([Hosoya et al., *Antimicrob Agents Chemother* 2004;48(12):4631-4635, PMID 15561836, PMC529186](https://pubmed.ncbi.nlm.nih.gov/15561836/)). The systematic review found **ribavirin + interferon + isoprinosine** gave the most favourable outcomes, especially early-stage **[snippet-level]** | NCIT:**C807**; CHEBI:**63580** |
| **Lamivudine** | Nucleoside analogue | Oral | Listed by MSD among agents that have *"generally not proved helpful"* | NCIT:**C1471**; CHEBI:**63577** |
| **IV immunoglobulin** | Immunomodulator | IV | Listed by MSD as not helpful beyond modest/transient effects; used in one Papetti patient | NCIT:**C568** *IgG* |
| **Remdesivir** | Nucleoside-analogue prodrug; *in vitro* anti-measles activity | IV, compassionate use | **The most notable recent development, and a negative one.** A 5-year-old received repeated courses: *"transient clinical improvement"*, **no viral escape mutants induced**, a third course had no further effect, and the patient died; additional L-gene mutations were found that were **not** resistance-linked ([Schmitz et al., *J Virol* 2024, PMID 38329336](https://pubmed.ncbi.nlm.nih.gov/38329336/)) **[snippet-level]**. A 31-year-old with macular necrotizing retinitis: remdesivir **did not halt** macular necrosis in one eye ([Gebara 2025, PMID 40531784](https://pubmed.ncbi.nlm.nih.gov/40531784/)) **[snippet-level]** | NCIT:**C152185**; CHEBI:**145994** |
| **Favipiravir** | Polymerase inhibitor | Oral | **No SSPE clinical evidence.** Cited only as *in vitro* activity against paramyxoviruses in a 2019 case report whose patient received inosine, IV ribavirin and intrathecal interferon *"with no significant improvement"* **[snippet-level]** | NCIT:**C81605**; CHEBI:**134722** |
| **Amantadine** | Antiviral | Oral | Historical agent; no retrieved SSPE efficacy evidence | CHEBI:**2618** |

**A sobering long-term result:** in a 19-patient Japanese series (9 oral isoprinosine, 10 IFN-α + oral isoprinosine, followed 16–160 months), the authors concluded that *"isoprinosine alone or with intraventricular interferon did not change the prognosis in long-term follow-up"* **[snippet-level]**.

**Pharmacogenomics:** **no SSPE pharmacogenomic data retrieved** from PharmGKB, CPIC or the FDA PGx table. **Not applicable / not available.**

### 12.2 Symptomatic pharmacotherapy (myoclonus and seizures)

| Agent | Evidence | Ontology |
|---|---|---|
| **Valproate** | **Most commonly used first-line.** A 2024 Indian survey: *"for myoclonus, the most frequently used first-line drug was valproate (181, 68%), followed by levetiracetam (58, 21.8%)"*; a 2023 abstract: *"sodium valproate was the commonest drug used in 40 (~89%) patients"* **[snippet-level]** | NCIT:**C29536**; CHEBI:**39867** |
| **Levetiracetam** | 21.8% first-line in the survey; one 12-year-old improved within days (single case); another had *"minimal improvement of myoclonic seizures and resulted in increased sedation"* **[snippet-level]** | NCIT:**C47581**; CHEBI:**6437** |
| **Carbamazepine** | **Conflicting.** Case reports *"have shown carbamazepine to be more effective than antiepileptics such as clonazepam and valproic acid in improving myoclonus"*, and 3/6 patients responded in a 46-patient 2023 abstract; but a 2010 report cautioned *"This maybe is the natural course of the disease rather than caused by our intervention"*, and progressive-myoclonus-epilepsy guidance advises *"avoidance of drugs known to aggravate myoclonus and seizures, such as carbamazepine and phenytoin, is paramount"* **[all snippet-level]**. **This conflict is unresolved in the literature** | NCIT:**C341**; CHEBI:**3387** |
| **Clonazepam** | Used; second/third-line **[snippet-level]** | CHEBI:**3756** |
| **Corticosteroids (prednisolone)** | One adult case of steroid-responsive myoclonus: prednisolone 40 mg/day → *"gradual but marked reduction in intensity and frequency of seizures"* **[snippet-level]** ([*J Neuropsychiatry Clin Neurosci*](https://neuro.psychiatryonline.org/doi/10.1176/appi.neuropsych.12100244)) | CHEBI:**8378** |

A 2023 abstract concluded that *"evidence-based antiepileptic drug recommendations are warranted in SSPE"* **[snippet-level]** — i.e. even the symptomatic management has no evidence base. NCIT:**C264** *Anticonvulsant Agent*.

### 12.3 Advanced therapeutics

- **Gene therapy, cell therapy, RNA-based therapy (ASO/siRNA/mRNA), CAR-T, checkpoint inhibitors, monoclonal antibodies:** **none in clinical use or clinical trial for SSPE**; nothing retrieved from ClinicalTrials.gov in this session. **Not applicable.**
- **The one mechanistically-grounded targeted-therapy lead:** a **fusion-inhibitory peptide targeting F** blocked viral spread in human iPSC-derived brain organoids — *"The spread of virus in human brain organoids is blocked by an inhibitory peptide that targets F"* **[snippet-level]** ([mBio 2021 / PMC8263006](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263006)); a hyperfusogenic F mutant's neuron-to-neuron spread was likewise *"inhibited by a fusion inhibitor"* **[snippet-level]**. This is **preclinical only** — no human trial retrieved. Given that hyperfusogenic F is the demonstrated spread mechanism (§6), **F-targeted fusion inhibition is the most rational untested therapeutic hypothesis in SSPE.**

### 12.4 Surgical and interventional

Not disease-modifying; interventions are **access and supportive**: ventricular reservoir/catheter placement (Rickham, Ommaya) for intrathecal/intraventricular interferon or ribavirin, including a continuous-infusion subcutaneous pump technique (Tengattini 2025, PMID 41205057); **gastrostomy** (NCIT:**C52006**) for dysphagia; tracheostomy in advanced disease. **Lumbar puncture** (NCIT:**C15327**) for diagnosis and monitoring.

### 12.5 Supportive and rehabilitative care — the actual standard of care

- **Supportive care** (NCIT:**C15747**) and **palliative care** (NCIT:**C15292** *Palliative Therapy*): seizure/myoclonus control, spasticity management, nutrition and aspiration prevention, infection management, autonomic symptom control, family-centred palliative support. The caregiver-burden study identified six palliative need domains and suggested *"family-centred palliative care could help"* **[snippet-level]**.
- **Rehabilitation:** physical therapy (NCIT:**C15302**), occupational therapy (NCIT:**C121351**), speech/swallowing therapy (NCIT:**C159273** *Speech Language Therapy* — note NCIT has no exact "Speech Therapy" term). **No SSPE-specific rehabilitation trial or guideline was retrieved** — this is a genuine gap. **Not available.**
- NCIT has **no exact "Enteral Nutrition" term**; use a related nutrition-support concept.

### 12.6 Experimental treatments and trials

**No active NCT identifier for an SSPE interventional trial was retrieved in this session.** The retrieved experimental experience is compassionate-use and case-level: remdesivir (PMID 38329336), intraventricular ribavirin (PMID 15561836), continuous intraventricular IFN-α (PMID 41205057). A 2025 review's list of candidate disease-modifying approaches includes *"interferon combined treatment, vitamin A, ribavirin, and a ketogenic diet"* **[snippet-level]** — none supported by controlled evidence. **Treat the absence of trials as a finding: SSPE is an orphan disease with essentially no interventional trial pipeline.**

### 12.7 Treatment outcomes, adverse events, algorithms

- **Response rates:** 34–35% "satisfactory outcome" in the only RCT (both arms), against a 5–10% spontaneous-remission background; ~23% good functional outcome (mRS ≤3) in the largest recent cohort; 4/5 improved on intraventricular ribavirin.
- **Adverse events:** intraventricular ribavirin side effects were *"transient"* (Hosoya 2004). Levetiracetam caused *"increased sedation"* in one case. Reservoir/catheter placement carries procedural and infection risk (inferred; one Papetti patient had a cerebral abscess). **No FAERS/MedWatch SSPE-specific safety data retrieved.**
- **Treatment algorithm (synthesized from the retrieved sources; no formal guideline exists):** (1) confirm diagnosis by Dyken criteria; (2) start symptomatic antiseizure therapy — valproate first-line, levetiracetam second (carbamazepine contested); (3) discuss experimental disease-directed therapy, with oral inosine pranobex ± intrathecal/intraventricular interferon the most-used regimen and ribavirin + interferon + isoprinosine the combination with the most favourable (uncontrolled) reported outcomes, **initiated as early in the stage sequence as possible**; (4) concurrent supportive, nutritional, rehabilitative and palliative care from diagnosis, not at the end; (5) counsel families explicitly that no therapy has demonstrated benefit over the natural history.
- **Combination therapy:** the only area with a positive (uncontrolled) signal — ribavirin + IFN + isoprinosine, early stage **[snippet-level]**.
- **Personalized/genotype-guided treatment:** **not applicable** — no actionable host genotype, no validated viral-genotype-guided therapy.

---

## 13. Prevention

**This is the section where SSPE knowledge is strongest and most actionable: SSPE is a vaccine-preventable disease, and prevention is essentially the entire story.**

### Primary prevention

**Measles immunization.** Papetti et al.: *"the only effective protection strategy against this disease is vaccination against the measles virus."* The 2007 *Int J Epidemiol* review: *"successful measles immunization programmes protect against SSPE"* and *"measles vaccine virus does not cause SSPE"* **[snippet-level]**. CDC: *"vaccination against measles can prevent not only acute measles and its complications, but also SSPE"* ([MMWR 2016;65(1)](https://www.cdc.gov/mmwr/volumes/65/wr/mm6501a3.htm)). Chettouh et al. conclude: *"Measles vaccination remains the most effective preventive measure against SSPE"* ([PMID 40107908](https://pubmed.ncbi.nlm.nih.gov/40107908/)).

Documented programme effect: *"high MMR coverage, together with a 1994 measles/rubella campaign, resulted in the near elimination of SSPE in England and Wales"* **[snippet-level]**; in Korea, measles fell to zero cases by 2021 and the authors *"underscore the critical importance of maintaining low measles incidence through sustained vaccination efforts"* ([Lee 2025, PMID 40485409](https://pubmed.ncbi.nlm.nih.gov/40485409/)) **[snippet-level]**.

### Immunization specifics

- **Schedule:** CDC — *"two doses of measles-containing vaccine are routinely recommended to ensure protection against measles, with the first dose at age 12–15 months and the second at age 4–6 years"* **[snippet-level]**. Elimination in the US is credited to *"the widespread adoption of a 2-dose measles-mumps-rubella (MMR) vaccination strategy, as recommended by the Advisory Committee on Immunization Practices"* **[snippet-level]**. WHO also recommends two doses **[snippet-level]**.
- **Coverage threshold:** herd immunity requires *"about 95% of a population"*, and *"maintaining high (≥95%) 2-dose MCV coverage"* is described as crucial for elimination **[snippet-level]**.
- **Early vaccination for the highest-risk group:** Wendorf et al. — *"Protection of unvaccinated infants requires avoidance of travel to endemic areas, or early vaccination prior to travel at age 6–11 months."* **This is the single most SSPE-specific prevention recommendation retrieved**, because the risk gradient is steepest in infancy (1:609 for measles before 12 months).
- NCIT:**C96403** *Measles/Mumps/Rubella Vaccine*; NCIT:**C82651** *Live Attenuated Measles Virus Vaccine* (NCIT has no exact "Measles Vaccine" term).

### Prophylaxis / post-exposure prevention

Preventing the index measles infection in an exposed infant is, in effect, SSPE prophylaxis. Per CDC and state guidance **[snippet-level]**:
- **MMR within 72 hours** of exposure is preferred for eligible individuals.
- **Immune globulin (IG/IGIM) within 6 days** of exposure *"is typically reserved for certain vulnerable populations"* — including **infants <6 months**, for whom MMR is not recommended.
- For **infants 6–11 months**, state guidance allows either (*"Give IGIM 0.5 ml/kg OR Give MMR vaccine"* within 72 hours).
- **Do not co-administer** vaccine and IG; after IG, *"MMR or varicella vaccine administration must be delayed by 6 months and 8 months after intramuscular and intravenous IG, respectively."*
Sources: [CDC measles IG PEP](https://www.cdc.gov/measles/downloads/measles-immune-globulin-post-exposure-prophylaxis.pdf); [immunize.org ask-the-experts](https://www.immunize.org/ask-experts/when-is-it-appropriate-to-use-mmr-vaccine-for-measles-post-exposure-prophylaxis).

**No chemoprophylaxis exists that prevents SSPE in a child who has already had measles.** This is the central unmet need: once measles has occurred in infancy, there is no intervention that alters SSPE risk during the years of latency.

### Secondary prevention (early detection)

No screening programme exists (§10.9). The realistic components are: clinical vigilance in children with early-infancy measles; low threshold for EEG + CSF measles antibody in a child or young adult with cognitive/behavioural decline plus myoclonus; **FDG-PET** and **sleep-deprived EEG** as candidate earlier-detection tools **[snippet-level]**; and avoiding misdiagnosis as autoimmune encephalitis or leukodystrophy (which both delays recognition and exposes patients to unnecessary immunosuppression — Gowda 2025, PMID 40250857).

### Tertiary prevention

Preventing complications in diagnosed patients: aspiration precautions and swallowing assessment, timely enteral nutrition, seizure control, spasticity and contracture prevention, infection prophylaxis and prompt treatment, and early palliative-care involvement. Also — per the systematic-review signal — **initiating any disease-directed therapy at the earliest stage**, since late initiation is associated with progression **[snippet-level]**.

### Genetic screening and counselling

- **Carrier screening, preimplantation genetic diagnosis, prenatal testing: not applicable** — SSPE is not heritable.
- **Genetic counselling: not applicable in the Mendelian sense.** MedGen: *"not genetically inherited."* The appropriate counselling for families is **infectious-disease and immunization counselling**, plus prognostic and palliative counselling. Recurrence risk to siblings is governed by **shared measles exposure**, not genotype — which is clinically relevant because intra-familial measles transmission is a documented risk context **[snippet-level]**.

### Public health and behavioural interventions

- Maintain ≥95% two-dose MCV coverage; outbreak containment (Gunasekaran & Saini 2025 discuss *"emerging therapies and outbreak containment"* **[snippet-level]**); catch-up campaigns (the 1994 UK campaign is the documented success case).
- **Counter the coverage decline**, which is the operative threat: global coverage fell *"from 83% in 2022 to 78% in 2024"*; measles rose *"to 120 per million in 2019, the highest since 2001"*; CDC reports *"concerning trends in domestic MMR coverage"* **[all snippet-level]**. Multiple 2025 papers frame SSPE as re-emerging for precisely this reason (PMID 40483442; PMID 39924947; PMID 41489140).
- **Environmental interventions: not applicable** — there is no environmental toxin or vector to control.

---

## 14. Other Species / Natural Disease

### Taxonomy and orthologous agents

| Agent / species | NCBITaxon | Relevance |
|---|---|---|
| Measles morbillivirus | **11234** | Human SSPE |
| Morbillivirus (genus) | **11229** | Genus of closely related persisting CNS pathogens |
| Paramyxoviridae | **11158** | Family |
| Canine distemper virus | **3139435** (label lowercase); *Morbillivirus canis* = **3052342** | **Old dog encephalitis (ODE)** — the principal natural animal counterpart |
| Phocine morbillivirus (phocine distemper virus) | **11240** | Persistent infection in harbor seals |
| *Canis lupus familiaris* | **9615** | ODE host |
| *Homo sapiens* | **9606** | SSPE host |

**Note on "orthologous genes":** because the causal gene is viral, the ortholog question is answered at the level of **morbillivirus gene homologs** (CDV/PDV *M*, *F*, *H*), not NCBI Gene human-animal orthologs. **No human ortholog analysis applies.** I did not retrieve NCBI Gene IDs for the viral genes in this session.

### Natural disease in other species

**Old dog encephalitis (ODE)** is the best-characterized naturally occurring SSPE counterpart. It is described as distemper encephalitis developing *"without any preceding clinical illness in aged and immunized dogs"*, and one study says it *"possibly represents in the dog a model for SSPE in man"* **[snippet-level]**. Pathology: a 1980 study found dogs with ODE had *"a diffuse panencephalitis involving most areas of the central nervous system"*; notably *"Viral isolation attempts were unsuccessful in the dogs with old dog encephalitis. In two dogs with multifocal encephalitis, canine distemper virus was isolated in tissue culture"* **[snippet-level]** — mirroring SSPE's non-productive infection. Experimental induction: a 1998 gnotobiotic beagle study using the neurovirulent **R252** CDV strain produced ODE-consistent lesions, concluding ODE *"is a variant of virulent CDV-induced canine neurologic disease that can evolve de novo within the CNS of subclinically infected dogs"*, with reisolation requiring *"prolonged culture of brain explant cells"* **[snippet-level]** ([Experimental ODE in a gnotobiotic dog](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_70079068)).

**Phocine distemper virus in harbor seals:** a 2025 report described persistent PDV infection with *"a pathogenesis similar to that of SSPE in humans from persistent measles virus infection and ODE in domestic dogs from persistent canine distemper virus infection"* **[snippet-level]** ([CDC EID 2025;31(12)](https://wwwnc.cdc.gov/eid/article/31/12/pdfs/25-0329.pdf)).

**Veterinary relevance:** ODE is a recognized, vaccine-preventable-in-principle neurological disease of dogs, and its existence is a direct argument for the generality of morbillivirus CNS persistence.

**Breed (VBO):** **no breed-specific predisposition retrieved** for ODE, and no VBO identifier. **Not available.** **OMIA was not reachable in this session** — the ODE entry status in OMIA is **not confirmed**.

### Comparative biology

**Shared mechanism — cell-to-cell spread.** *"virulent CDV shares the ability with MV to spread from cell-to-cell"*, and *"the viral attachment protein was crucial in allowing lateral cell-to-cell transmission"* **[snippet-level]**. This is strong evidence that **receptor-flexible lateral spread is an evolutionarily conserved morbillivirus CNS strategy**, not a measles peculiarity.

**Key divergence — the defective-virus mechanism may be measles-specific.** A review notes that *"production of defective viruses such as in persistent CNS infection by the closely related MV in humans does not occur in distemper"* **[snippet-level]**. If this holds, then the **M-gene hypermutation/defective-particle arm of SSPE pathogenesis (§6, step 5) is not conserved in ODE**, while the **cell-to-cell spread arm is**. This dissociation is scientifically useful — and it means **ODE is a good comparative model for spread but a poor one for the defective-M immune-evasion mechanism.** Flag this limitation.

**Evolutionary conservation:** no HomoloGene/OrthoMCL/Alliance analysis applies (viral gene). **Not applicable.**

### Transmission

- **Zoonotic potential of SSPE: none.** SSPE is **not transmissible** — the defining molecular lesion (defective M, no infectious particle assembly) means SSPE patients do not shed infectious virus. The transmissible entity is *acute measles*, which is human-restricted. CDV and PDV are not known human pathogens from anything I retrieved.
- **Cross-species susceptibility:** experimentally, measles can be made to infect the CNS of **CD46-transgenic** and **SLAM-transgenic** mice and of **hamsters** with SSPE-derived strains (§15). Naturally, *"SSPE strains show strong neurovirulence and can induce lethal neurological disease in immunocompetent, genetically unaltered animals, unlike standard measles strains"* **[snippet-level]** — i.e. the SSPE-adapted virus has acquired broadened host/CNS tropism, which is itself a mechanistic finding.

---

## 15. Model Organisms

### 15.1 Mammalian in vivo models

| Model | Type | Key features | Phenotype recapitulation | Source |
|---|---|---|---|---|
| **CD46-transgenic mouse, neuron-specific promoter** (*Mus musculus*, NCBITaxon:**10090**) | Transgenic (humanized receptor) | Neonatal intracerebral measles infection | *"developed nonproductive fatal MV brain infection resembling human SSPE"*; authors report *"a transgenic mouse model that mimics the cardinal features of SSPE"* | **[snippet-level]**; [PMC20780](https://pmc.ncbi.nlm.nih.gov/articles/PMC20780) |
| **CD46-transgenic × *Rag1*^−/−** | Transgenic + immunodeficient | Death at mean ~47 days; virus persists in neurons; **nucleoprotein inclusions on EM** | Good for persistence + inclusions; **lacks adaptive immunity**, so cannot model the intrathecal antibody response | [Oldstone 2005, PMID 16260490](https://rupress.org/jem/article/202/9/1185/52960/A-role-for-dual-viral-hits-in-causation-of) |
| **CD46-transgenic + LCMV cl-13 "dual hit"** (immunocompetent) | Induced immunosuppression + infection | Reproduces **biased U→C hypermutation in M** and **T/B lymphocyte brain infiltration** | **The best mechanistic recapitulation retrieved** — it reproduces the viral-genetic *and* the inflammatory signature in an immunocompetent host | Oldstone 2005 |
| **SLAM/CD150-transgenic mouse** | Transgenic | *"the first transgenic model in which wild-type MV strains could induce neurological disease"* | Enables wild-type (not just SSPE-adapted) strain studies. **Limitation: SLAM is not expressed on human neurons**, so receptor biology is non-physiological for CNS spread | **[snippet-level]** |
| **Golden hamster** (*Mesocricetus auratus*, NCBITaxon:**10036**) | Non-transgenic, natural permissiveness | Recombinant SSPE **Osaka-2** mapping: *"mutations in the F and H protein-coding genes of the SSPE Osaka-2 strain were responsible for neurovirulence"*; Kobe-1 F *"required additional mutations in the M protein for neuropathogenicity"* | **The workhorse for mapping viral neurovirulence determinants**; no receptor humanization needed | **[snippet-level]**; [PMC2953189](https://pmc.ncbi.nlm.nih.gov/articles/PMC2953189) |
| **Rat** (*Rattus norvegicus*, NCBITaxon:**10116**) | Primary hippocampal neurons; rat SAME model | *"cell contact but not CD46 expression is required for MV spread between neurons"*; rat subacute measles encephalitis used to compare intrathecal antibody responses with human SSPE | Good for spread mechanism and intrathecal immunity | **[snippet-level]**; [Dörries et al., *J Neuroimmunol* 1988, PMID 3262624](https://pubmed.ncbi.nlm.nih.gov/3262624/) |
| **Dog** (*Canis lupus familiaris*, NCBITaxon:**9615**) — experimental ODE | Natural-pathogen induced | Gnotobiotic beagle + CDV R252 → ODE-consistent lesions | Natural-host comparative model; see §14 for the defective-virus caveat | **[snippet-level]** |

**Not retrieved:** zebrafish (ZFIN), *Drosophila* (FlyBase), *C. elegans* (WormBase), yeast (SGD) or non-human primate SSPE models; no ferret SSPE model was found. **Not applicable / not available.** No MGI, IMPC, KOMP, IMSR, EMMA or MMRRC strain record was retrieved in this session — **the specific transgenic lines are named in the primary literature, not confirmed against a repository here.** Knockout/knock-in/conditional/humanized-mouse catalogues are **not applicable** in the usual sense, since the relevant transgenesis is **receptor humanization (CD46, SLAM)**, not disruption of a disease gene.

### 15.2 In vitro and ex vivo models

| System | Findings | Source |
|---|---|---|
| **Human iPSC-derived brain organoids** | *"CNS adaptive mutations in F enhance the spread of virus ex vivo"*; *"The spread of virus in human brain organoids is blocked by an inhibitory peptide that targets F"*. Associated dataset **GEO GSE155884** | **[snippet-level]**; [mBio 2021 / PMC8263006](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263006); [hpscreg 3754](https://hpscreg.eu/browse/publication/3754); [OmicsDI GSE155884](https://www.omicsdi.org/dataset/geo/GSE155884) |
| **Mouse organotypic brain slice culture** | Used alongside organoids to show enhanced F-driven spread | **[snippet-level]** |
| **NT2 human neuronal cells** | A hyperfusogenic F mutant *"spread between neurons without forming syncytia"*, virion production *"strongly suppressed"*, spread blocked by a fusion inhibitor | **[snippet-level, doctoral thesis — lower evidence tier]** ([Kyushu University](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/1931825/med3139.pdf)) |
| **SSPE-derived persistent cell lines** (e.g. Biken, Nagahata, Kobe-1, Osaka-2) | The substrate for the classical M-protein work: defective M translation ([Carter 1983, PMID 6888557](https://pubmed.ncbi.nlm.nih.gov/6888557/)); structural M defect ([Ayata 1989, PMID 2915379](https://pubmed.ncbi.nlm.nih.gov/2915379/)); early nucleocapsid and viral-RNA characterization ([Yeh & Iwasaki, *J Virol* 1972, PMID 4118868](https://pubmed.ncbi.nlm.nih.gov/4118868/); [Yeh, *J Virol* 1973, PMID 4203087](https://pubmed.ncbi.nlm.nih.gov/4203087/)) | As cited |
| **CV-1 cells** | Early SSPE-virus RNA characterization (Yeh 1973) | As cited |
| **Reverse genetics** | *"allowing the rescue of replicating measles viruses (MVs) from cloned DNA"* — the enabling technology for all F/M/H determinant mapping | [Radecke et al., *EMBO J* 1995, PMID 8846771](https://pubmed.ncbi.nlm.nih.gov/8846771/) |

**No Cellosaurus or ATCC accessions were retrieved** for the SSPE-derived lines. **Not confirmed.**

### 15.3 Model limitations (what human SSPE is *not* captured by)

Stated honestly, because this matters for knowledge-base users:
1. **The years-long human latency is not reproduced** — murine models kill in weeks (mean ~47 days), so the natural history of latency, and whatever happens during it, is inaccessible.
2. **Receptor non-physiology:** human neurons lack SLAM and nectin-4, so CD46/SLAM-transgenic models impose a receptor biology that does not match the human CNS — precisely the problem that the F-hyperfusogenicity mechanism exists to solve.
3. **Immunodeficient models (*Rag1*^−/−) cannot model the defining intrathecal, measles-specific oligoclonal antibody response.**
4. **ODE does not reproduce the defective-virus/M-hypermutation arm** (§14).
5. **No model reproduces the periodic EEG complexes, myoclonus, or the staged clinical syndrome** — nothing I retrieved reports electroclinical phenotyping in an SSPE model.
6. **No model of the human genetic susceptibility candidates** (*MX1*, *IL4*, *TLR3*, *PDCD1*) in combination with measles CNS infection was retrieved.
7. **Organoids lack vasculature, microglia in physiological proportion, and myelin**, so they cannot model demyelination, perivascular cuffing, or the tau pathology.

### 15.4 Research applications

Mapping viral neurovirulence determinants (hamster + reverse genetics); dissecting receptor-independent cell-to-cell/trans-synaptic spread (rat neurons, NT2, organoids); testing fusion-inhibitor therapeutics (organoids — the only therapeutic-screening platform retrieved); modelling the immunosuppression cofactor (dual-hit CD46 × LCMV); studying hypermutation and persistence in vivo (dual-hit model); comparative morbillivirus CNS persistence (dog, seal).

---

## Appendix A — Consolidated ontology term suggestions

All IDs below were retrieved and verified in this session via the [EBI OLS4 API](https://www.ebi.ac.uk/ols4/api/search) unless marked otherwise.

**Disease:** MONDO:0009835; parent MONDO:0006009 *viral encephalitis*; DOID:8970; NCIT:C85171; MeSH D013344; UMLS C0038522; OMIM 260470; ORPHA:2806; ICD-10-CM A81.1; ICD-11 8A45.01; SNOMED CT 192685000.

**HPO (phenotypes):** HP:0002383 *Infectious encephalitis*; HP:0001336 *Myoclonus*; HP:0002123 *Generalized myoclonic seizure*; HP:0001250 *Seizure*; HP:0001268 *Mental deterioration*; HP:0000726 *Dementia*; HP:0002376 *Developmental regression*; HP:0000708 *Atypical behavior*; HP:0000751 *Personality changes*; HP:0002344 *Progressive neurologic deterioration*; HP:0001257 *Spasticity*; HP:0001347 *Hyperreflexia*; HP:0001251 *Ataxia*; HP:0001288 *Gait disturbance*; HP:0001332 *Dystonia*; HP:0002072 *Chorea*; HP:0002071 *Abnormality of extrapyramidal motor function*; HP:0002186 *Apraxia*; HP:0002381 *Aphasia*; HP:0002015 *Dysphagia*; HP:0001269 *Hemiparesis*; HP:0011444 *Decorticate rigidity*; HP:0012672 *Akinetic mutism*; HP:0012332 *Abnormal autonomic nervous system physiology*; HP:0000505 *Visual impairment*; HP:0100704 *Cerebral visual impairment*; HP:0000648 *Optic atrophy*; HP:0012424 *Chorioretinitis*; HP:0002353 *EEG abnormality*; HP:0010857 *EEG with periodic abnormalities*; HP:0010853 *EEG with PLEDs*; HP:0010851 *EEG with burst suppression*; HP:0002059 *Cerebral atrophy*; HP:0002352 *Leukoencephalopathy*; HP:6000397 *CSF oligoclonal immunoglobulin G bands*; HP:0002922 *Increased CSF protein concentration*.
**Do NOT ingest:** HP:0000007 *Autosomal recessive inheritance* (artifactual on OMIM:260470).

**GO — biological process:** GO:0016032 *viral process*; GO:0019079 *viral genome replication*; GO:0046718 *symbiont entry into host cell*; GO:0140253 *cell-cell fusion*; GO:0000768 *syncytium formation by cell-cell fusion*; GO:0061025 *membrane fusion*; GO:0044790 *suppression of viral release by host*; GO:0051607 *defense response to virus*; GO:0060337 *type I interferon-mediated signaling pathway*; GO:0035455 *response to interferon-alpha*; GO:0002250 *adaptive immune response*; GO:0002455 *humoral immune response mediated by circulating immunoglobulin*; GO:0019882 *antigen processing and presentation*; GO:0002456 *T cell mediated immunity*; GO:0150076 *neuroinflammatory response*; GO:0001774 *microglial cell activation*; GO:0048143 *astrocyte activation*; GO:0150103 *reactive gliosis*; GO:0051402 *neuron apoptotic process*; GO:0043217 *myelin maintenance*; GO:0006915 *apoptotic process*; GO:0006914 *autophagy*; GO:0034599 *cellular response to oxidative stress*; GO:0006457 *protein folding*; GO:1902988 *neurofibrillary tangle assembly*.
**GO — molecular function:** GO:0048156 *tau protein binding*.
**GO — cellular component:** GO:0042405 *nuclear inclusion body*; GO:0016234 *inclusion body*; GO:0019013 *viral nucleocapsid*; GO:0045202 *synapse*; GO:0043209 *myelin sheath*; GO:0005737 *cytoplasm*; GO:0005886 *plasma membrane*; GO:0005634 *nucleus*; GO:0042025 *host cell nucleus*; GO:0005739 *mitochondrion*; GO:0005783 *endoplasmic reticulum*; GO:0005764 *lysosome*.
**GO gaps (new-term candidates):** no term for *demyelination*; none for *virus-mediated perturbation of host defense response*; none for *cytoplasmic inclusion body*; no exact *neuron death*.

**CL (cell types):** CL:0000540 *neuron*; CL:0000128 *oligodendrocyte*; CL:0000127 *astrocyte*; CL:0000129 *microglial cell*; CL:0000125 *glial cell*; CL:0000121 *Purkinje cell*; CL:0000542 *lymphocyte*; CL:0000084 *T cell*; CL:0000236 *B cell*; CL:0000786 *plasma cell*; CL:0000235 *macrophage*; CL:0000115 *endothelial cell*; CL:0000065 *ependymal cell*; CL:0000451 *dendritic cell*.

**UBERON (anatomy):** UBERON:0000955 *brain*; UBERON:0001017 *central nervous system*; UBERON:0000956 *cerebral cortex*; UBERON:0002437 *cerebral hemisphere white matter*; UBERON:0014932 *periventricular white matter*; UBERON:0002021 *occipital lobe*; UBERON:0001871 *temporal lobe*; UBERON:0001872 *parietal lobe*; UBERON:0002336 *corpus callosum*; UBERON:0002420 *basal ganglion*; UBERON:0001874 *putamen*; UBERON:0004703 *dorsal thalamus* (or UBERON:0001897); UBERON:0002298 *brainstem*; UBERON:0002037 *cerebellum*; UBERON:0002240 *spinal cord*; UBERON:0000966 *retina*; UBERON:0000941 *cranial nerve II* (= optic nerve).
**UBERON gap:** no *subcortical white matter* term.

**CHEBI (chemicals):** CHEBI:755923 *inosine pranobex*; CHEBI:17596 *inosine*; CHEBI:753470 *interferon alfa*; CHEBI:63580 *ribavirin*; CHEBI:63577 *lamivudine*; CHEBI:145994 *remdesivir*; CHEBI:134722 *favipiravir*; CHEBI:2618 *amantadine*; CHEBI:39867 *valproic acid*; CHEBI:6437 *levetiracetam*; CHEBI:3387 *carbamazepine*; CHEBI:3756 *clonazepam*; CHEBI:8378 *prednisolone*; CHEBI:41879 *dexamethasone*.

**NCIT (interventions and tests):** NCIT:C601 *Inosine Pranobex*; NCIT:C225 *Recombinant Interferon Alfa*; NCIT:C1953 *Recombinant Interferon Alfa-2b*; NCIT:C807 *Ribavirin*; NCIT:C1471 *Lamivudine*; NCIT:C152185 *Remdesivir*; NCIT:C81605 *Favipiravir*; NCIT:C568 *IgG*; NCIT:C264 *Anticonvulsant Agent*; NCIT:C29536 *Valproic Acid*; NCIT:C47581 *Levetiracetam*; NCIT:C341 *Carbamazepine*; NCIT:C38277 *Intraventricular Route of Administration*; NCIT:C38267 *Intrathecal Route of Administration*; NCIT:C15747 *Supportive Care*; NCIT:C15292 *Palliative Therapy*; NCIT:C15302 *Physical Therapy*; NCIT:C121351 *Occupational Therapy*; NCIT:C159273 *Speech Language Therapy*; NCIT:C52006 *Gastrostomy*; NCIT:C96403 *Measles/Mumps/Rubella Vaccine*; NCIT:C82651 *Live Attenuated Measles Virus Vaccine*; NCIT:C38054 *Electroencephalography*; NCIT:C16809 *Magnetic Resonance Imaging*; NCIT:C51766 *Biopsy of Brain*; NCIT:C15327 *Lumbar Puncture*; NCIT:C16553 *ELISA*; NCIT:C17003 *Polymerase Chain Reaction*.
**NCIT gaps:** no exact *Speech Therapy*, *Measles Vaccine*, or *Enteral Nutrition* term.

**NCBITaxon:** 11234 *Measles morbillivirus*; 11229 *Morbillivirus*; 11158 *Paramyxoviridae*; 3139435 *canine distemper virus*; 3052342 *Morbillivirus canis*; 11240 *Phocine morbillivirus*; 9606 *Homo sapiens*; 10090 *Mus musculus*; 10036 *Mesocricetus auratus*; 10116 *Rattus norvegicus*; 9615 *Canis lupus familiaris*; 9544 *Macaca mulatta*; 9483 *Callithrix jacchus*.

---

## Appendix B — Evidence-type classification and explicit gaps

**Human clinical evidence (strongest for this disease):** Wendorf 2017 (state surveillance, n=17, full abstract verbatim); George 2025 (n=144); Prashanth 2006 ×2 (n=307, n=39); Chettouh 2025 (n=47); Özgör 2025 (n=40 + 40 controls); Papetti 2022 (n=4 + review); Campbell 2005 (Canadian surveillance); Praveen-kumar 2007 (n=58 EEG/imaging); Gascon 2003 (the only RCT); Hosoya 2004 (n=5 intraventricular ribavirin); Lee 2025 (national claims, with the caveat noted).

**Human post-mortem / molecular:** Cattaneo 1988 (PMID 3167982); Carter 1983 (PMID 6888557); Ayata 1989 (PMID 2915379); Yousaf 2023 (spatial viral genomics, 15 regions); Qi 2023 (cryo-EM tau, PDB 8CAQ); Hofman 1989 (PMID 2754393).

**Model organism:** Oldstone 2005 (PMID 16260490, dual-hit CD46 mouse); hamster Osaka-2/Kobe-1 recombinant work **[snippet-level]**; SLAM-transgenic **[snippet-level]**; gnotobiotic dog ODE **[snippet-level]**.

**In vitro / ex vivo:** mBio 2021 organoid + brain slice **[snippet-level]**; NT2 neurons **[thesis-level]**; SSPE persistent cell lines; Radecke 1995 reverse genetics.

**Computational:** none retrieved specific to SSPE.

### Explicit "not available / not applicable" register

| Field | Status |
|---|---|
| Human causal gene; pathogenic human variants; ACMG classification; gnomAD frequencies; carrier frequency; inheritance pattern; penetrance; anticipation; mosaicism; founder effects; consanguinity | **Not applicable** — not a genetic disease |
| Chromosomal abnormalities; CMA/karyotype/FISH/mtDNA/repeat-expansion testing | **Not applicable** |
| Human epigenetics (methylation, histone, chromatin) | **Not available** |
| Proteomics, metabolomics, lipidomics | **Not available** |
| Multi-omics integration; CRISPR/RNAi functional screens | **Not available** |
| Canonical signalling pathways (Wnt/MAPK/mTOR/PI3K-AKT); KEGG/Reactome SSPE pathway | **Not available** |
| MR spectroscopy; LOINC codes; ICF codes | **Not available** |
| SSPE-specific EQ-5D/SF-36/PROMIS data | **Not available** |
| Active interventional clinical trials (NCT IDs) | **None retrieved** |
| Gene therapy, cell therapy, RNA therapeutics, immunotherapy for SSPE | **Not applicable / none** |
| Screening programmes (newborn, carrier, cascade); genetic counselling in the Mendelian sense; PGD/prenatal testing | **Not applicable** |
| Environmental toxins; occupational exposure; lifestyle risk factors | **Not applicable** |
| Zoonotic transmission of SSPE | **Not applicable** — non-transmissible |
| VBO breed identifiers; OMIA entry for ODE | **Not confirmed** (OMIA unreachable) |
| MGI/IMSR/Cellosaurus repository accessions for the models and cell lines | **Not confirmed** |
| NCBI Gene IDs / UniProt accessions for the SSPE-strain viral proteins | **Not confirmed** |
| Orphanet prevalence class; OMIM full record; GARD prevalence figure | **Not retrieved** (bot-blocked; GARD publishes none) |
| NCL / juvenile HD / CJD discriminating features vs SSPE | **Gap in retrieved literature** |
| Standardized IHC panel for SSPE brain biopsy | **Gap in retrieved literature** |
| SSPE-specific rehabilitation guidance | **Gap in retrieved literature** |
| Biological basis of the male predominance | **Unexplained in all retrieved sources** |
| Molecular basis of the fulminant branch and of long survival | **Unexplained** |

### Unresolved conflicts flagged for curation

1. **B3 genotype and SSPE** — one source states SSPE from B3 has not been reported (PET vs PEA M motif); South African studies report B3-associated SSPE *without* typical hypermutation. Both **[snippet-level]**; irreconcilable as retrieved.
2. **Dyken criterion count** — "two major + one minor" (MSD, several reviews) vs "two major and four minor criteria" (Papetti 2022, others). Store the structure, not a count.
3. **Carbamazepine for myoclonus** — SSPE case reports favour it; progressive-myoclonus-epilepsy guidance warns against it.
4. **MeSH/ICD-11 conflation of SSPE with MIBE** — ontologically merged, clinically distinct.
5. **Korean claims-based incidence (2,736 cases, M:F 13:1)** — implausible as true SSPE counts; use the trend only.
6. **ADAR1 attribution for the hypermutation signature** — "may have been introduced by ADAR1 editing" (Yousaf 2023) and "postulated to be caused by a cellular RNA-modifying activity" (Cattaneo 1988) are both hedged; no retrieved source demonstrates it.

---

**Sources:**

- [MedGen 52527 — Subacute sclerosing panencephalitis](https://www.ncbi.nlm.nih.gov/medgen/52527)
- [MeSH D013344](https://meshb.nlm.nih.gov/record/ui?name=Subacute%20Sclerosing%20Panencephalitis)
- [EBI OLS4 — MONDO:0009835](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009835)
- [EBI OLS4 search API (HPO, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon lookups)](https://www.ebi.ac.uk/ols4/api/search)
- [HPO annotations for OMIM:260470](https://ontology.jax.org/api/network/annotation/OMIM:260470)
- [Wendorf et al., Clin Infect Dis 2017;65(2):226-232](https://academic.oup.com/cid/article/65/2/226/3106013)
- [MSD Manual Professional — Subacute Sclerosing Panencephalitis](https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe)
- [Merck Manual Professional — SSPE](https://www.merckmanuals.com/professional/pediatrics/common-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe)
- [Yousaf et al., PLoS Pathog 2023;19(12):e1011817](https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817)
- [Papetti et al., Viruses 2022;14(4):733](https://www.mdpi.com/1999-4915/14/4/733)
- [Oldstone et al., J Exp Med 2005;202(9):1185-1190](https://rupress.org/jem/article/202/9/1185/52960/A-role-for-dual-viral-hits-in-causation-of)
- [Qi et al., Acta Neuropathol Commun 2023 — identical tau filaments in SSPE and CTE](https://actaneurocomms.biomedcentral.com/counter/pdf/10.1186/s40478-023-01565-2.pdf)
- [Gascon, J Child Neurol 2003;18(12):819-827 — inosiplex ± intraventricular interferon trial](https://kenbenoit.net/pdfs/J%20Child%20Neurol-2003-Gascon-819-27.pdf)
- [Systematic review of SSPE treatment outcomes, Neurologijos seminarai](https://www.journals.vu.lt/neurologijos_seminarai/en/article/view/38407/39252)
- [Mubbashir et al., Brain Behav 2025 (PMC11808179)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808179)
- [CDC MMWR — SSPE Death, Oregon 2015](https://www.cdc.gov/mmwr/volumes/65/wr/mm6501a3.htm)
- [CDC — Measles immune globulin post-exposure prophylaxis](https://www.cdc.gov/measles/downloads/measles-immune-globulin-post-exposure-prophylaxis.pdf)
- [immunize.org — MMR for measles post-exposure prophylaxis](https://www.immunize.org/ask-experts/when-is-it-appropriate-to-use-mmr-vaccine-for-measles-post-exposure-prophylaxis)
- [Campbell et al., Int J Epidemiol 2007;36(6):1334 — effect of measles vaccination on SSPE](https://academic.oup.com/ije/article/36/6/1334/821076)
- [Arch Dis Child 2004 — SSPE in England and Wales (PMC1719740)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1719740)
- [GARD 7708 — Subacute sclerosing panencephalitis](https://rarediseases.info.nih.gov/diseases/7708/subacute-sclerosing-panencephalitis)
- [NORD — Subacute sclerosing panencephalitis](https://rarediseases.org/rare-diseases/subacute-sclerosing-panencephalitis/)
- [Radiopaedia — Subacute sclerosing panencephalitis](https://radiopaedia.org/articles/subacute-sclerosing-panencephalitis-1?lang=us)
- [EEG patterns of SSPE (PMC8286205)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8286205/)
- [FindACode — ICD-11 8A45.01](https://www.findacode.com/icd-11/code-1098683540.html)
- [CISMeF — ICD-11 8A45.01](https://www.cismef.org/page/detail/en/ICD11_SS_1098683540)
- [AAPC — ICD-10-CM A81.1](https://www.aapc.com/codes/icd-10-codes/A81.1)
- [SSA POMS — SSPE listing (ICD-9/ICD-10)](https://secure.ssa.gov/POMS.NSF/lnx/0423022505)
- [Hardie et al., Virology Journal 2013;10:283 — SSPE in a B3 outbreak](https://link.springer.com/content/pdf/10.1186/1743-422X-10-283.pdf)
- [CDC EID 2003;9(10) — wild-type D6 measles in SSPE brain tissue, Argentina](https://wwwnc.cdc.gov/eid/article/9/10/pdfs/03-0180.pdf)
- [CDC EID 2025;31(12) — persistent phocine distemper virus in harbor seals](https://wwwnc.cdc.gov/eid/article/31/12/pdfs/25-0329.pdf)
- [Advances in Virology 2015 — M protein motifs and SSPE](https://doaj.org/article/0f60ff328b434ef0b770237889f31a93)
- [mBio 2021 — measles fusion complex features favoring brain spread (PMC8263006)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263006)
- [hpscreg — Molecular Features of the Measles Virus Viral Fusion Complex That Favor Infection and Spread in the Brain](https://hpscreg.eu/browse/publication/3754)
- [Recombinant SSPE Osaka-2 neurovirulence in hamsters (PMC2953189)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2953189)
- [CD46-transgenic mouse SSPE model (PMC20780)](https://pmc.ncbi.nlm.nih.gov/articles/PMC20780)
- [Experimental old dog encephalitis in a gnotobiotic dog](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscell

aneous_70079068)
- [Neuropediatrics 2006;37(4):222-228 — IL-4, MxA, IRF-1 in Filipino SSPE patients](https://thieme-connect.de/products/all/doi/10.1055/s-2006-924724)
- [Kusuhara, J UOEH — host genetic factors in SSPE](https://www.jstage.jst.go.jp/article/juoeh/32/2/32_KJ00006394168/_article)
- [Piskin, Neuropediatrics 2013;44(4):187-190 — PD-1 rs2227982](https://www.thieme-connect.de/products/ejournals/html/10.1055/s-0033-1338134)
- [OmicsDI/GEO GSE272560 — SSPE brain transcriptome](https://omicsdi.org/dataset/geo/GSE272560)
- [OmicsDI/GEO GSE155884](https://www.omicsdi.org/dataset/geo/GSE155884)
- [OmicsDI/GEO GSE42264](https://www.omicsdi.org/dataset/geo/GSE42264)
- [UniProt taxonomy 11234 — Measles morbillivirus](https://uniprot.org/taxonomy/11234)
- [SWISS-MODEL — UniProt P69358 (FUS_MEASZ)](https://swissmodel.expasy.org/repository/uniprot/P69358)
- [Frontiers in Microbiology 2019 — measles virus structure and biology review](https://www.frontiersin.org/article/10.3389/fmicb.2019.01832/full)
- [TechNet-21 — structure and biology of measles virus](https://technet-21.org/en/manual-introduction/chapter-1-measles-and-rubella-an-overview/1-1-the-structure-and-biology-of-measles-virus)
- [BTS clinical statement on aspiration pneumonia](https://brit-thoracic.org.uk/document-library/clinical-statements/aspiration-pneumonia/bts-clinical-statement-on-aspiration-pneumonia)
- [Caregiver burden and palliative needs in SSPE (conference abstract)](https://sciforum.net/paper/37377)
- [Steroid-responsive myoclonus in adult-onset SSPE](https://neuro.psychiatryonline.org/doi/10.1176/appi.neuropsych.12100244)
- [Archives of Neurology — standardized follow-up of 118 SSPE patients](https://jamanetwork.com/journals/jamaneurology/fullarticle/577907)
- [Changing epidemiological features of SSPE, Turkey (PMID 11545478)](https://pubmed.ncbi.nlm.nih.gov/11545478/)
- [Challenges in diagnosing SSPE (PMID 22002104)](https://pubmed.ncbi.nlm.nih.gov/22002104/)
- [George et al., Ann Indian Acad Neurol 2025 — 144 cases (record)](https://library.kab.ac.ug/Record/doaj-art-1c2b6a8fb24d4fffb436dd03af966b82)
- [Garg & Pandey, Ann Indian Acad Neurol 2025 — recent advances (record)](https://library.kab.ac.ug/Record/doaj-art-869d9907d8a54fd8809b59278b41a043)
- [Lee et al. — SSPE incidence after measles elimination, Republic of Korea (record)](https://openaccess.library.uitm.edu.my/find/Record/doaj-art-e83cfa5dac934a30a76f3d20b4d58b89/Description)
- [Europe PMC REST API (literature search and record retrieval)](https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- PubMed records cited inline by PMID: [3167982](https://pubmed.ncbi.nlm.nih.gov/3167982/), [6888557](https://pubmed.ncbi.nlm.nih.gov/6888557/), [2915379](https://pubmed.ncbi.nlm.nih.gov/2915379/), [2754393](https://pubmed.ncbi.nlm.nih.gov/2754393/), [8846771](https://pubmed.ncbi.nlm.nih.gov/8846771/), [7565688](https://pubmed.ncbi.nlm.nih.gov/7565688/), [4118868](https://pubmed.ncbi.nlm.nih.gov/4118868/), [4203087](https://pubmed.ncbi.nlm.nih.gov/4203087/), [4113955](https://pubmed.ncbi.nlm.nih.gov/4113955/), [3262624](https://pubmed.ncbi.nlm.nih.gov/3262624/), [3531224](https://pubmed.ncbi.nlm.nih.gov/3531224/), [10905971](https://pubmed.ncbi.nlm.nih.gov/10905971/), [15561836](https://pubmed.ncbi.nlm.nih.gov/15561836/), [16260490](https://pubmed.ncbi.nlm.nih.gov/16260490/), [16356180](https://pubmed.ncbi.nlm.nih.gov/16356180/), [16464898](https://pubmed.ncbi.nlm.nih.gov/16464898/), [16554134](https://pubmed.ncbi.nlm.nih.gov/16554134/), [16829007](https://pubmed.ncbi.nlm.nih.gov/16829007/), [17652019](https://pubmed.ncbi.nlm.nih.gov/17652019/), [20706040](https://pubmed.ncbi.nlm.nih.gov/20706040/), [25520515](https://pubmed.ncbi.nlm.nih.gov/25520515/), [26809815](https://pubmed.ncbi.nlm.nih.gov/26809815/), [29466428](https://pubmed.ncbi.nlm.nih.gov/29466428/), [35262436](https://pubmed.ncbi.nlm.nih.gov/35262436/), [36706187](https://pubmed.ncbi.nlm.nih.gov/36706187/), [37143123](https://pubmed.ncbi.nlm.nih.gov/37143123/), [38329336](https://pubmed.ncbi.nlm.nih.gov/38329336/), [38748762](https://pubmed.ncbi.nlm.nih.gov/38748762/), [39583179](https://pubmed.ncbi.nlm.nih.gov/39583179/), [39904487](https://pubmed.ncbi.nlm.nih.gov/39904487/), [39924947](https://pubmed.ncbi.nlm.nih.gov/39924947/), [40024890](https://pubmed.ncbi.nlm.nih.gov/40024890/), [40024891](https://pubmed.ncbi.nlm.nih.gov/40024891/), [40064161](https://pubmed.ncbi.nlm.nih.gov/40064161/), [40107908](https://pubmed.ncbi.nlm.nih.gov/40107908/), [40235044](https://pubmed.ncbi.nlm.nih.gov/40235044/), [40250857](https://pubmed.ncbi.nlm.nih.gov/40250857/), [40291041](https://pubmed.ncbi.nlm.nih.gov/40291041/), [40323619](https://pubmed.ncbi.nlm.nih.gov/40323619/), [40432323](https://pubmed.ncbi.nlm.nih.gov/40432323/), [40483442](https://pubmed.ncbi.nlm.nih.gov/40483442/), [40485409](https://pubmed.ncbi.nlm.nih.gov/40485409/), [40531784](https://pubmed.ncbi.nlm.nih.gov/40531784/), [40695445](https://pubmed.ncbi.nlm.nih.gov/40695445/), [40701692](https://pubmed.ncbi.nlm.nih.gov/40701692/), [40893417](https://pubmed.ncbi.nlm.nih.gov/40893417/), [41205057](https://pubmed.ncbi.nlm.nih.gov/41205057/), [41489140](https://pubmed.ncbi.nlm.nih.gov/41489140/), [41600783](https://pubmed.ncbi.nlm.nih.gov/41600783/), [42460048](https://pubmed.ncbi.nlm.nih.gov/42460048/)

---

# Addendum — Mechanism and Treatment Citations Verified (supersedes the `[snippet-level]` flags where noted)

The final literature retrieval returned verified bibliographic records for the mechanism, treatment and MIBE literature. This addendum (a) replaces snippet-level attributions in §4, §6, §12 and §15 with full citations, (b) adds one **substantive revision to the causal chain**, (c) resolves two of the six flagged conflicts, and (d) updates the gap register. Abstracts were retrieved but could not be reproduced verbatim by the retrieval path used, so quotations are not added here — the claims below are abstract-level summaries with verified identifiers.

## A. Substantive revision to §6: hyperfusogenic F is *triggered*, not simply receptor-independent

My §6 step 6 said F mutations enable fusion "in the absence of known MeV receptors." That is now too coarse. A coherent series of studies identifies **CADM1 and CADM2 as the host molecules that trigger hyperfusogenic F**, acting through the H stalk:

- **Shirogane et al., *J Virol* 2021;95(14):e00528-21** — PMID [33910952](https://pubmed.ncbi.nlm.nih.gov/33910952/), PMC8223924, doi:10.1128/jvi.00528-21. CADM1/CADM2 trigger fusion of cells lacking the known measles receptors.
- **Takemoto et al., *J Virol* 2023;97(5):e0034023** — PMID [37166307](https://pubmed.ncbi.nlm.nih.gov/37166307/), PMC10231178, doi:10.1128/jvi.00340-23. CADM1/CADM2 interact with the **H stalk** to trigger hyperfusogenic-F-mediated fusion and neuronal spread.
- **Takemoto et al., *J Virol* 2022** — PMID [34788082](https://pubmed.ncbi.nlm.nih.gov/34788082/), PMC8826817, doi:10.1128/jvi.01949-21. Short-stalk CADM isoforms trigger hyperfusogenic F fusion.
- **Shirogane et al., *J Virol* 2020** — PMID [31619560](https://pubmed.ncbi.nlm.nih.gov/31619560/), PMC6955248, doi:10.1128/jvi.01727-19. Weak *cis* and *trans* H interactions trigger neuropathogenic F.

**Revised step 6:** destabilized hyperfusogenic F **lowers the threshold for triggering**, so that fusion can be activated by neuronally expressed **CADM1/CADM2** engaging the H stalk — rather than requiring SLAMF1 or nectin-4. This is mechanistically different from "no receptor needed," and it supplies a concrete, druggable host-side target that my original chain lacked. Suggested additional ontology anchors: human genes *CADM1*, *CADM2* (HGNC IDs not retrieved — **flag**).

Supporting the F-destabilization premise: **Watanabe et al., *J Virol* 2015;89(5):2710-2717** — PMID [25520515](https://pubmed.ncbi.nlm.nih.gov/25520515/), PMC4325728, doi:10.1128/jvi.03346-14 (hyperfusogenic F mutants spread in neuronal cells without syncytia); **Sato et al., *J Virol* 2018;92(6):e02166-17** — PMID [29298883](https://pubmed.ncbi.nlm.nih.gov/29298883/), PMC5827375 (spread between human neurons without syncytia); **Ikegame et al., *PNAS* 2021;118(18):e2026027118** — PMID [33903248](https://pubmed.ncbi.nlm.nih.gov/33903248/), PMC8106313, doi:10.1073/pnas.2026027118 (mutational screen of MeV-F yielding hyperfusogenic SSPE-type mutants; preprint doi:10.1101/2020.12.22.423954); **Vithanage & Outlaw, *Biochemistry* 2026;65(15):2350-2358** — PMID [42485314](https://pubmed.ncbi.nlm.nih.gov/42485314/), PMC13445589, doi:10.1021/acs.biochem.6c00182 (HR2 mutations destabilize the F postfusion core while enhancing fusion — direct structural confirmation of the destabilization→hyperfusogenicity link).

Step 7 ("spread as a genetic collective") gains a second, independent pillar: **Shirogane et al., *Sci Adv* 2023;9(4):eadf3731** — PMID [36706187](https://pubmed.ncbi.nlm.nih.gov/36706187/), PMC9882980, doi:10.1126/sciadv.adf3731 — SSPE-derived F mutations and **en bloc transmission** between neurons.

Specific SSPE-derived variant now attributable: **F N465I** was the hyperfusogenic mutation in the remdesivir-treated patient (**Schmitz et al., *J Virol* 2024;98(3):e0187423** — PMID [38329336](https://pubmed.ncbi.nlm.nih.gov/38329336/), PMC10949486, doi:10.1128/jvi.01874-23). **F L454W** was the CNS-derived mutation in the organoid study and **F I225M** in the rat brain-slice study (below).

## B. Correction to §7/§15: microglia may be the principal target in brain-slice models

**Laksono et al., *Viruses* 2021;13(8):1582** — PMID [34452447](https://pubmed.ncbi.nlm.nih.gov/34452447/), PMC8402773, doi:10.3390/v13081582 — report that measles virus *and canine distemper virus* infect organotypic brain slices with **microglia as the main target**. This sits awkwardly beside the neuron-centric human neuropathology and should be recorded as a **model-system finding that may not reflect human SSPE**, not as a revision to the human cell-type annotation. It does strengthen CL:0000129 *microglial cell* as a mechanistically relevant type, and it is a direct cross-species (measles/CDV) comparison relevant to §14.

## C. §12 additions — treatment literature with verified citations

| Item | Citation |
|---|---|
| **Brain-penetrant fusion-inhibitor peptides prevented fatal measles infection in SLAM-transgenic mice** — the strongest preclinical therapeutic lead retrieved, and it upgrades my §12.3 "most rational untested hypothesis" from inference to a demonstrated in vivo result | Welsch et al., *J Virol* 2013 — PMID [24109233](https://pubmed.ncbi.nlm.nih.gov/24109233/), PMC3838268, doi:10.1128/jvi.02436-13 |
| **F L454W enhances spread in brain organoids and slices** (the organoid/peptide study cited at snippet level in §12.3 and §15.2) | Mathieu et al., *mBio* 2021;12(3):e00799-21 — PMID [34061592](https://pubmed.ncbi.nlm.nih.gov/34061592/), PMC8263006, doi:10.1128/mbio.00799-21 |
| **F I225M causes syncytia and spread in rat brain slices** | Busch et al., *Viruses* 2021;13(4):605 — PMID [33916225](https://pubmed.ncbi.nlm.nih.gov/33916225/), PMC8066528, doi:10.3390/v13040605 |
| **Intraventricular interferon-α reportedly prevented progression over 14 years** — the longest treated-stabilization report retrieved; single patient, uncontrolled, and must be read against the 5–10% spontaneous-remission background | Sonoda et al., *J Neuroimmunol* 2021;358:577656 — doi:10.1016/j.jneuroim.2021.577656 (PMID absent from the retrieved record — **verify by DOI**) |
| **Practice survey of 266 Indian neurologists** — the source of the valproate-68% / levetiracetam-21.8% figures in §12.2 | Garg et al., *Ann Indian Acad Neurol* 2024;27(6):684-689 — PMC11745250, doi:10.4103/aian.aian_507_24 |
| Review of disease-modifying therapy | Garg & Sharma, *Ann Indian Acad Neurol* 2023;26(1):3-9 — PMID [37034052](https://pubmed.ncbi.nlm.nih.gov/37034052/), PMC10081548 |
| **Treatment options in low-resource settings** — directly relevant given the LMIC burden in §9 | Samia et al., *Curr Treat Options Neurol* 2022;24(3):99-110 — PMID [35340572](https://pubmed.ncbi.nlm.nih.gov/35340572/), PMC8933242, doi:10.1007/s11940-022-00710-x |
| Antiviral therapy review incl. intraventricular ribavirin | Hashimoto & Hosoya, *Molecules* 2021;26(2):E427 — PMID [33467470](https://pubmed.ncbi.nlm.nih.gov/33467470/), PMC7830519 |
| **Aprepitant** — an agent absent from my §12 table; listed among therapies in the 2025 review | Garg & Pandey, *Ann Indian Acad Neurol* 2025;**28(2):159-168** — PMID [40235044](https://pubmed.ncbi.nlm.nih.gov/40235044/), PMC12049210 |
| **CSF IL-12 elevated in stage 3 SSPE**; IL-17 and IFN-γ not significantly different — a new candidate CSF biomarker for §10.2 | Dewan et al., *Indian J Pediatr* 2025;92(4):393-395 — PMID [39509004](https://pubmed.ncbi.nlm.nih.gov/39509004/), doi:10.1007/s12098-024-05281-0 |

**Page-level corrections to §9/§11 citations:** George et al. is *Ann Indian Acad Neurol* 2025;**28(3):346-352** (good outcome **23.3%**, mortality **48%**); Lee et al. is *Osong Public Health Res Perspect* 2025;**16(3):285-291**; Mubbashir et al. is *Brain Behav* 2025;**15(2):e70292**; Özgör et al. is *Viruses* 2025;**18(1):18**; Chettouh et al. is *Arch Pediatr* 2025;**32(3):175-183** and reports **87% unvaccinated** (consistent with my 41/47). Papetti et al. carries PMID [35458463](https://pubmed.ncbi.nlm.nih.gov/35458463/), PMC9029616.

## D. §1 / §10.8 — MIBE is now separable with evidence

My §1 flagged the MeSH/ICD-11 conflation of SSPE with measles inclusion body encephalitis as a curation hazard. There is now a dedicated evidence base to justify separating them:

- **Garg et al., *Neurol Sci* 2024;45(7):3069-3091** — PMID [38512528](https://pubmed.ncbi.nlm.nih.gov/38512528/), doi:10.1007/s10072-024-07480-1. Systematic review of **49 MIBE patients** plus **8 reports of SSPE in HIV-positive individuals**. This is the single best source for drawing the SSPE/MIBE boundary.
- **Rodriguez et al., *Emerg Infect Dis* 2020;26(9):2231-2234** — PMID [32818389](https://pubmed.ncbi.nlm.nih.gov/32818389/), PMC7454109, doi:10.3201/eid2609.200366. Fatal MIBE in untreated AIDS, diagnosed by metagenomics, **with no neurovirulence mutations found** — a direct molecular dissociation from SSPE.
- **Jindal et al., *Clin Neuropathol* 2023;42(1):15-25** — PMID [36278299](https://pubmed.ncbi.nlm.nih.gov/36278299/), doi:10.5414/np301476. Autopsies in primary immunodeficiency; MIBE features with measles confirmed by IHC and EM.
- **Mathieu et al., *J Virol* 2019** — PMID [30728259](https://pubmed.ncbi.nlm.nih.gov/30728259/), PMC6450100, doi:10.1128/jvi.01862-18. Respiratory-route pathogenicity of an **MIBE-derived F mutant**.
- **Maderna et al., *Brain Pathol* 2016** — PMID [27040363](https://pubmed.ncbi.nlm.nih.gov/27040363/), PMC8029246, doi:10.1111/bpa.12377. Tau pathology in an MIBE biopsy — indicating the tauopathy of §6 step 10 is not SSPE-exclusive.
- Recent MIBE after transplant: **Nemoz et al., *N Engl J Med* 2026;395(2):203-205** — PMID [42418784](https://pubmed.ncbi.nlm.nih.gov/42418784/), doi:10.1056/nejmc2511896 (letter).

**One important nuance for §2.1.** **Kushner et al., *Pediatr Infect Dis J* 2024;43(6):582-586** — PMID [38380931](https://pubmed.ncbi.nlm.nih.gov/38380931/), doi:10.1097/inf.0000000000004299 — report **vaccine-strain measles encephalitis after stem-cell transplant**, treated with ribavirin, inosine pranobex and intrathecal interferon-α. This does **not** overturn "vaccine virus does not cause SSPE": it is **MIBE in a profoundly immunocompromised host**, a different entity with a different mechanism. Record it as such, and do **not** let it propagate into the SSPE etiology field — but do record it, because a curator who merges SSPE and MIBE (as MeSH and ICD-11 do) would otherwise end up asserting that measles vaccine causes SSPE. **This is the concrete harm the §1 conflation flag was pointing at.**

Also newly relevant to §10.8: **Badawy et al., *Pediatr Neurol* 2026;181:88-91** — PMID [42259188](https://pubmed.ncbi.nlm.nih.gov/42259188/), doi:10.1016/j.pediatrneurol.2026.05.010 — SSPE presenting as autoimmune encephalitis, **with twin discordance** (no abstract in the retrieved record). Twin discordance is the most directly informative observation retrieved on host-genetic contribution, and it argues *against* strong genetic determination — worth adding to §2.2.

## E. Conflict register — two resolutions, one addition

- **Conflict #1 (B3 genotype and SSPE) — largely resolved against the "B3 never causes SSPE" claim.** **Angius et al., *J Virol* 2019;93(4):e01700-18** — PMID [30487282](https://pubmed.ncbi.nlm.nih.gov/30487282/), PMC6364028, doi:10.1128/jvi.01700-18 — characterizes **SSPE *and* MIBE genotype B3 sequences from the 2009–2010 South African epidemic**. Genotype B3 therefore does cause SSPE; the PET/PEA M-motif argument should be demoted to a hypothesis, not recorded as fact.
- **Conflict #6 (ADAR1 attribution) — still unresolved**, but note Cattaneo 1988's biased U→C hypermutation was specifically reported in the **MIBE** matrix gene in that paper's abstract, which makes the SSPE-specific generalization slightly weaker than my §4.2 implied. Keep as inferred.
- **New conflict (#7): neurons vs microglia as principal target** — human neuropathology is neuron/oligodendrocyte-centric; the organotypic brain-slice model says microglia. Likely a model artifact, but flag it rather than resolving it silently.

## F. Gap register — updates

**Now closed:** full citations for the F-hyperfusogenicity series, the organoid/brain-slice models, the fusion-inhibitor therapeutic lead, the antiseizure practice survey, the MIBE literature, and page numbers for the 2025 cohorts.

**Still open, and now better characterized:**
- **Verbatim abstract text** could not be obtained for any of these records through the available retrieval paths (125-character quoting cap plus response truncation). Section 12 and 6 of the main report therefore carry **summary-level, not quotation-level**, evidence for these items. A curator populating "exact abstract quotes" fields will need direct Europe PMC/PubMed access.
- **No PMID** in the retrieved record for Sonoda et al. 2021 (DOI only) — verify before ingest.
- **No abstract** in the retrieved records for PMIDs 42259188, 32507126 and 42418784.
- **HGNC IDs for *CADM1* and *CADM2*** not retrieved — required to annotate the revised step 6.
- Still nothing for: SSPE human epigenetics, proteomics, metabolomics, lipidomics, multi-omics, CRISPR/RNAi screens, active interventional trials, SSPE-specific rehabilitation evidence, NCL/juvenile-HD/CJD discriminating features, a standardized brain-biopsy IHC panel, OMIA/VBO records for old dog encephalitis, and repository accessions (MGI/IMSR/Cellosaurus) for the models and SSPE-derived cell lines.

**Net effect on the report's conclusions:** none of the clinical, epidemiological or prognostic findings in §1–§15 changed. The mechanism section gained a genuine refinement (CADM1/CADM2-triggered fusion), the therapeutic-lead section gained in vivo support for fusion inhibition, and the SSPE/MIBE boundary moved from "flagged hazard" to "documented, with a worked example of the error it causes."

**Sources (addendum):**
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search) — record retrieval for all identifiers above
- PubMed: [25520515](https://pubmed.ncbi.nlm.nih.gov/25520515/) · [36706187](https://pubmed.ncbi.nlm.nih.gov/36706187/) · [33903248](https://pubmed.ncbi.nlm.nih.gov/33903248/) · [42485314](https://pubmed.ncbi.nlm.nih.gov/42485314/) · [37166307](https://pubmed.ncbi.nlm.nih.gov/37166307/) · [33910952](https://pubmed.ncbi.nlm.nih.gov/33910952/) · [34788082](https://pubmed.ncbi.nlm.nih.gov/34788082/) · [31619560](https://pubmed.ncbi.nlm.nih.gov/31619560/) · [29298883](https://pubmed.ncbi.nlm.nih.gov/29298883/) · [30487282](https://pubmed.ncbi.nlm.nih.gov/30487282/) · [34061592](https://pubmed.ncbi.nlm.nih.gov/34061592/) · [33916225](https://pubmed.ncbi.nlm.nih.gov/33916225/) · [24109233](https://pubmed.ncbi.nlm.nih.gov/24109233/) · [34452447](https://pubmed.ncbi.nlm.nih.gov/34452447/) · [38329336](https://pubmed.ncbi.nlm.nih.gov/38329336/) · [39509004](https://pubmed.ncbi.nlm.nih.gov/39509004/) · [37034052](https://pubmed.ncbi.nlm.nih.gov/37034052/) · [35340572](https://pubmed.ncbi.nlm.nih.gov/35340572/) · [33467470](https://pubmed.ncbi.nlm.nih.gov/33467470/) · [38512528](https://pubmed.ncbi.nlm.nih.gov/38512528/) · [38380931](https://pubmed.ncbi.nlm.nih.gov/38380931/) · [32818389](https://pubmed.ncbi.nlm.nih.gov/32818389/) · [36278299](https://pubmed.ncbi.nlm.nih.gov/36278299/) · [30728259](https://pubmed.ncbi.nlm.nih.gov/30728259/) · [27040363](https://pubmed.ncbi.nlm.nih.gov/27040363/) · [42418784](https://pubmed.ncbi.nlm.nih.gov/42418784/) · [42259188](https://pubmed.ncbi.nlm.nih.gov/42259188/) · [35458463](https://pubmed.ncbi.nlm.nih.gov/35458463/) · [40235044](https://pubmed.ncbi.nlm.nih.gov/40235044/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 328 |
| Resolved | 328 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 328 |
| On topic | 170 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:29040670` (1 mention) - Virus taxonomy: the database of the International Committee on Taxonomy of Viruses (ICTV).
  - shared terms: virus
- `DOI:10.1111/epi.13709` (1 mention) - ILAE classification of the epilepsies: Position paper of the ILAE Commission for Classification and Terminology
  - shared terms: patient
- `PMC:PMC5753373` (1 mention) - Virus taxonomy: the database of the International Committee on Taxonomy of Viruses (ICTV).
  - shared terms: virus

Weighed against this report's own most characteristic terms: `sspe`, `measle`, `snippet-level`, `brain`, `disease`, `patient`, `infection`, `virus`, `cell`, `encephalitis`, `viral`, `clinical`, `human`, `exact`, `model`, `year`, `abstract`, `subacute`, `found`, `papetti`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 181 |
| Resolved | 168 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 12 |
| Terms whose name was checked | 158 |
| Terms named correctly | 129 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 21 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009835` (11 mentions) - the report calls it "verified"; MONDO calls it **subacute sclerosing panencephalitis**
- `DOID:8970` (3 mentions) - the report calls it "DOID"; DOID calls it **subacute sclerosing panencephalitis**
- `NCIT:C85171` (3 mentions) - the report calls it "NCIT"; NCIT calls it **Subacute Sclerosing Panencephalitis**
- `EFO:0007502` (2 mentions) - the report calls it "EFO"; EFO calls it **obsolete_subacute sclerosing panencephalitis**
- `HP:6000397` (4 mentions) - the report calls it "abnormal CSF immunoglobulin / CSF oligoclonal bands", "measles-specific"; HP calls it **CSF oligoclonal immunoglobulin G bands**
- `HP:0002381` (3 mentions) - the report calls it "aphasia", "Aphasia / language difficulty"; HP calls it **Aphasia**
- `UBERON:0000966` (3 mentions) - the report calls it "retina", "Secondary / also involved:** **retina"; UBERON calls it **retina**
- `GO:0051402` (4 mentions) - the report calls it "Closest only, not exact:** neuron death"; GO calls it **neuron apoptotic process**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:0007502` (obsolete_subacute sclerosing panencephalitis) (2 mentions) - replaced by `http://purl.obolibrary.org/obo/MONDO:0009835`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002383` (6 mentions) - the report calls it "encephalitis", "Infectious encephalitis"; HP calls it **Infectious encephalitis**
- `HP:0001268` (3 mentions) - the report calls it "cognitive decline / intellectual deterioration"; HP calls it **Mental deterioration**, and lists "Intellectual deterioration" among its other names
- `HP:0100704` (4 mentions) - the report calls it "cortical blindness"; HP calls it **Cerebral visual impairment**, and lists "Cortical blindness" among its other names
- `HP:0010853` (3 mentions) - the report calls it "periodic EEG discharges"; HP calls it **EEG with periodic lateralized epileptiform discharges**, and lists "EEG: periodic lateralized epileptiform discharges" among its other names
- `HP:0010851` (3 mentions) - the report calls it "burst suppression", "EEG with burst suppression"; HP calls it **EEG with burst suppression**
- `HP:0002352` (3 mentions) - the report calls it "cerebral white matter atrophy / leukoencephalopathy", "Leukoencephalopathy"; HP calls it **Leukoencephalopathy**
- `HP:0002922` (3 mentions) - the report calls it "increased CSF protein"; HP calls it **Increased CSF protein concentration**, and lists "Increased CSF protein" among its other names
- `HP:0001288` (3 mentions) - the report calls it "gait disturbance", "Early motor symptoms / gait disturbance"; HP calls it **Gait disturbance**
- `HP:0011444` (4 mentions) - the report calls it "decorticate posturing", "Decorticate rigidity"; HP calls it **Decorticate rigidity**
- `HP:0012332` (3 mentions) - the report calls it "autonomic dysregulation"; HP calls it **Abnormal autonomic nervous system physiology**, and lists "Autonomic dysregulation" among its other names
- `HP:0002071` (3 mentions) - the report calls it "extrapyramidal signs"; HP calls it **Abnormality of extrapyramidal motor function**, and lists "Extrapyramidal signs" among its other names
- `UBERON:0002420` (3 mentions) - the report calls it "basal ganglia", "Basal ganglion"; UBERON calls it **basal ganglion**, and lists "basal ganglia" among its other names
- `UBERON:0000941` (4 mentions) - the report calls it "optic nerve"; UBERON calls it **cranial nerve II**, and lists "optic nerve" among its other names
- `GO:0000768` (3 mentions) - the report calls it "syncytium formation by plasma membrane fusion"; GO calls it **syncytium formation by cell-cell fusion**, and lists "syncytium formation by plasma membrane fusion" among its other names
- `GO:0046718` (3 mentions) - the report calls it "viral entry into host cell"; GO calls it **symbiont entry into host cell**, and lists "viral entry into host cell" among its other names
- `GO:0044790` (3 mentions) - the report calls it "negative regulation of viral release from host cell"; GO calls it **suppression of viral release by host**, and lists "negative regulation of viral release from host cell" among its other names
- `GO:0048156` (3 mentions) - the report calls it "tau protein binding (MF)"; GO calls it **tau protein binding**
- `GO:0150103` (4 mentions) - the report calls it "gliosis"; GO calls it **reactive gliosis**, and lists "gliosis" among its other names
- `CHEBI:755923` (3 mentions) - the report calls it "inosine pranobex", "isoprinosine"; CHEBI calls it **inosine pranobex**, and lists "Isoprinosine" among its other names
- `NCIT:C601` (2 mentions) - the report calls it "Inosine Pranobex / Isoprinosine"; NCIT calls it **Inosine Pranobex**
- `NCBITaxon:11234` (3 mentions) - the report calls it "Measles morbillivirus / Measles virus"; NCBITaxon calls it **Measles morbillivirus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0002383` - called "encephalitis", "Infectious encephalitis"
- `HP:0001250` - called "seizure", "Seizure"
- `HP:0002123` - called "generalized myoclonic seizure", "Generalized myoclonic seizure"
- `HP:0000726` - called "dementia", "Dementia"
- `HP:0001251` - called "ataxia", "Ataxia"
- `HP:0001257` - called "spasticity", "Spasticity"
- `HP:0002015` - called "dysphagia", "Dysphagia"
- `HP:0001332` - called "dystonia", "Dystonia"
- `HP:0002072` - called "chorea", "Chorea"
- `HP:0000648` - called "optic atrophy", "Optic atrophy"
- `HP:0012424` - called "chorioretinitis", "Chorioretinitis"
- `HP:0000505` - called "visual impairment", "Visual impairment"
- `HP:0010851` - called "burst suppression", "EEG with burst suppression"
- `HP:0002059` - called "cerebral atrophy", "Cerebral atrophy"
- `HP:0002352` - called "cerebral white matter atrophy / leukoencephalopathy", "Leukoencephalopathy"
- `HP:6000397` - called "abnormal CSF immunoglobulin / CSF oligoclonal bands", "measles-specific"
- `HP:0001269` - called "hemiparesis", "Hemiparesis"
- `HP:0002186` - called "apraxia", "Apraxia"
- `HP:0002381` - called "aphasia", "Aphasia / language difficulty"
- `HP:0001288` - called "gait disturbance", "Early motor symptoms / gait disturbance"
- `HP:0002376` - called "developmental regression", "Developmental regression"
- `HP:0011444` - called "decorticate posturing", "Decorticate rigidity"
- `HP:0001347` - called "hyperreflexia", "Hyperreflexia"
- `HP:0002344` - called "progressive neurologic deterioration", "Progressive neurologic deterioration"
- `UBERON:0000956` - called "cerebral cortex", "Cerebral cortex"
- `UBERON:0002437` - called "cerebral white matter", "Cerebral (hemisphere) white matter"
- `UBERON:0002021` - called "occipital lobe", "Occipital lobe"
- `UBERON:0001871` - called "temporal lobe", "Temporal lobe"
- `UBERON:0001872` - called "parietal lobe", "Parietal lobe"
- `UBERON:0014932` - called "periventricular white matter", "Periventricular white matter"
- `UBERON:0002420` - called "basal ganglia", "Basal ganglion"
- `UBERON:0001874` - called "putamen", "Putamen"
- `UBERON:0002336` - called "corpus callosum", "Corpus callosum"
- `UBERON:0002298` - called "brainstem", "Brainstem"
- `UBERON:0002037` - called "cerebellum", "Cerebellum"
- `UBERON:0000966` - called "retina", "Secondary / also involved:** **retina"
- `CHEBI:755923` - called "inosine pranobex", "isoprinosine"
- `NCIT:C16809` - called "Magnetic Resonance Imaging", "MRI"

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MESH:D013344` (1 mention)
- `MEDGEN:52527` (1 mention)
- `GO:0060337` (3 mentions)
- `GO:0002455` (3 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0051607` (3 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Orphanet`, `UMLS`, `ICD10CM`, `ICD9`, `GARD`, `NORD`, `ORPHA`.