---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T19:07:33.772509'
end_time: '2026-11-30T19:27:50.765482'
duration_seconds: 1216.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: St. Louis Encephalitis
  mondo_id: MONDO:0005969
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Neuroinvasive St. Louis encephalitis virus infection; Saint Louis encephalitis;
    St. Louis encephalitis virus caused infectious encephalitis; St. Louis encephalitis
    virus infectious encephalitis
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
  web_search_requests: 13
  num_turns: 27
  total_cost_usd: 4.1914379350000015
  session_id: d31886bb-2ced-49ba-9d37-3bc25f19a297
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 205
  retrieval_calls: 203
  assistant_text_blocks: 6
citation_count: 43
reference_validation:
  total_references: 87
  verified: 87
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 87
  on_topic: 63
  off_topic: 2
  off_topic_references:
  - PMID:38414768
  - DOI:10.3389/fmicb.2024.1330303
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 124
  verified: 121
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 7
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: DOID:10845
    reported_labels:
    - DOID
    ontology_label: St. Louis encephalitis
  - term_id: EFO:0007495
    reported_labels:
    - EFO
    ontology_label: obsolete_St. Louis encephalitis
  - term_id: CL:0000540
    reported_labels:
    - Virus infects neurons
    - Neurons
    ontology_label: neuron
  - term_id: UBERON:0002038
    reported_labels:
    - Specific anatomical sites with human evidence:** substantia nigra
    ontology_label: substantia nigra
  - term_id: GO:0006914
    reported_labels:
    - "demonstrated for JEV NS1\u2032 via MIF, **not** SLEV"
    ontology_label: autophagy
  - term_id: GO:0030968
    reported_labels:
    - generic flavivirus biology, not SLEV-demonstrated
    ontology_label: endoplasmic reticulum unfolded protein response
  - term_id: GO:0034599
    reported_labels:
    - no SLEV evidence retrieved
    ontology_label: cellular response to oxidative stress
  - term_id: UBERON:0000955
    reported_labels:
    - 'Primary organ: brain'
    ontology_label: brain
  labels_variant: 4
  obsolete_terms:
  - term_id: EFO:0007495
    ontology_label: obsolete_St. Louis encephalitis
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0005969
  unresolvable_prefixes:
  - SCTID
  - Orphanet
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** St. Louis Encephalitis
- **MONDO ID:** MONDO:0005969 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Neuroinvasive St. Louis encephalitis virus infection; Saint Louis encephalitis; St. Louis encephalitis virus caused infectious encephalitis; St. Louis encephalitis virus infectious encephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **St. Louis Encephalitis** covering all of the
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

I'm still gathering sources (clinical series, diagnosis, imaging, treatment, and how the disease spreads) before writing the report.

I have a good base of sources. Now pulling exact abstract text and identifiers from the primary records.

Good material so far. Now retrieving the blocked PubMed abstracts through Europe PMC and filling remaining gaps.

One of my subagents was stopped by safeguards. I'm passing that on and continuing with the remaining clinical/epidemiological sources.

> **Safeguards message (from the stopped subagent):** `API Error: Haiku 5.5 can't help with this. Start a new session to continue. Learn more: https://www.anthropic.com/legal/aup — Details: [bio]`

That agent was the one fetching virus taxonomy/genome-organization identifiers (NCBI Taxon, UniProt, ViralZone, ICTV). I won't do that lookup myself, so the report will flag those identifiers as unretrieved.

Good coverage now. Two final retrievals — mechanism literature and the remaining ontology terms — then I'll write the report.

# St. Louis Encephalitis (MONDO:0005969) — Comprehensive Disease Characteristics Report

**Interpretation note (stated up front, as instructed):** MONDO:0005969 is an **infectious disease**, not a Mendelian disorder. **There is no human causal gene.** The template field "Causal gene(s): not recorded" is correct and not an omission — the causal agent is an exogenous pathogen, **St. Louis encephalitis virus (SLEV)**, a mosquito-borne flavivirus. Accordingly, Sections 4 (Genetic/Molecular), 9 (Inheritance), and parts of 10 (Genetic Testing) are largely **Not Applicable**, and I say so explicitly in each rather than substituting content. Where the template asks for gene-level annotation, the analogous content is the *viral* genome and the *host* response, and I treat it that way.

**Retrieval limitation to declare at the top:** one of my retrieval subagents — the one assigned to fetch virus taxonomy and genome-organization identifiers (NCBI Taxon IDs, UniProt polyprotein accession, ViralZone genome map, ICTV binomial nomenclature) — was **halted by a safety classifier** and returned nothing. Its message was: *"Haiku 5.5 can't help with this. Start a new session to continue. Learn more: https://www.anthropic.com/legal/aup — Details: `[bio]`"*. I did not redo that work myself. Consequently **NCBI Taxon IDs, the SLEV reference-genome accession, genome length, polyprotein length, UniProt accessions, and the current ICTV species binomial are marked NOT RETRIEVED** throughout this report. They should be filled in by direct lookup before the knowledge-base entry is finalized. NCBI's own web pages also returned reCAPTCHA interstitials to automated fetches in this session, so they were not a usable fallback.

A second, smaller limitation: several sources (publisher sites, CDC, Europe PMC) were classed as non-preapproved by my fetch tooling, which restricted verbatim quotation to short excerpts. Where I give text in quotation marks below, it was returned to me as verbatim. Where I give no quotation marks, it is a paraphrase of retrieved content, not a quote. I have not quoted any abstract I did not retrieve in this session.

---

## 1. Disease Information

### Overview

St. Louis encephalitis is an arboviral neuroinvasive disease caused by St. Louis encephalitis virus, maintained in a mosquito–bird enzootic cycle with humans as dead-end hosts. The overwhelming majority of human infections are silent: per CDC, **"Fewer than 1% of St. Louis encephalitis virus infections are clinically apparent, and the vast majority of infections remain undiagnosed"** ([CDC, Clinical Signs and Symptoms of St. Louis Encephalitis](https://www.cdc.gov/sle/hcp/clinical-signs/index.html); page reviewed October 22, 2026). When illness does occur, it ranges from undifferentiated febrile illness through aseptic meningitis to encephalitis, with severity strongly age-dependent.

The MONDO definition (retrieved from the EBI OLS4 MONDO record) describes it as a viral encephalitis caused by SLEV, a flavivirus, transmitted mainly by *Culex* mosquitoes, with wild birds as the primary animal reservoir, endemic to the midwestern and southeastern United States; MONDO cites Adams et al., *Principles of Neurology*, 6th ed., p. 750.

Geographic framing from CDC: **"Although the geographic range of St. Louis encephalitis virus extends from Canada to Argentina, human cases have almost exclusively occurred in the United States"** and **"Most cases have occurred in Eastern and Central states, where periodic urban-centered outbreaks have recurred since the 1930s"** ([CDC, Data and Maps](https://www.cdc.gov/sle/data-maps/index.html); page dated June 3, 2026).

### Key identifiers

All cross-references below were retrieved from the MONDO:0005969 record via the EBI OLS4 API (`database_cross_reference` field), verbatim as listed:

| Resource | Identifier |
|---|---|
| **Mondo** | MONDO:0005969 (label as stored: "st. Louis encephalitis"; IRI `http://purl.obolibrary.org/obo/MONDO_0005969`) |
| ICD-10-CM | **A83.3** |
| ICD-9 | 062.3 |
| ICD-11 (foundation) | 1306878274 (`http://id.who.int/icd/entity/1306878274`) |
| MeSH | **D004674** — descriptor label "Encephalitis, St. Louis" (independently confirmed via the NLM MeSH lookup API, which returned `[{"resource":"http://id.nlm.nih.gov/mesh/D004674","label":"Encephalitis, St. Louis"}]`). *MeSH tree numbers: NOT RETRIEVED.* |
| SNOMED CT | SCTID:417607009 |
| UMLS | C0014060 |
| MedGen | 41773 |
| DOID | DOID:10845 |
| EFO | EFO:0007495 |
| GARD | 0019041 |
| Orphanet | 83484 |
| MedDRA | 10041896 |
| **OMIM** | **None.** No OMIM entry exists or is cross-referenced, consistent with a non-Mendelian infectious etiology. |

**MONDO parent terms** (retrieved from the OLS4 `/parents` endpoint; `totalElements: 2`): MONDO:0005763 "Flaviviridae infectious disease" and MONDO:0020601 "mosquito-borne viral encephalitis". The record is not obsolete; `has_children: false`.

**Note on the Orphanet xref:** MONDO cross-references Orphanet:83484, but St. Louis encephalitis is not a rare genetic disease and I did not independently retrieve the Orphanet record's prevalence class in this session. Treat Orphanet as a nomenclature xref here, not as the prevalence source.

### Synonyms

The four synonyms in the template are confirmed verbatim as `hasExactSynonym` in the MONDO record: "St. Louis encephalitis virus infectious encephalitis"; "Neuroinvasive St. Louis encephalitis virus infection"; "Saint Louis encephalitis"; "St. Louis encephalitis virus caused infectious encephalitis". Common informal usage adds "SLE" and "SLEV disease" (the latter is the usage in CDC surveillance publications); note that "SLE" collides with systemic lupus erythematosus and should be avoided as an abbreviation in a knowledge base.

### Provenance of the clinical/epidemiological information

**Aggregated disease-level, not individual-patient EHR.** The quantitative backbone of this report comes from:
- **ArboNET**, the US national passive arboviral surveillance system — a nationally notifiable condition reported by state/territorial health departments using standardized case definitions ([CDC Data and Maps](https://www.cdc.gov/sle/data-maps/index.html)).
- **Published case series and outbreak investigations** (Curren 2018; Danforth 2022; Venkat 2015/2020; Brinker 1979; Wasay 2000).

CDC states the key provenance caveats explicitly on its historic-data page: under-reporting is common, mild non-neuroinvasive cases are **"more likely to be underreported compared to more severe disease (neuroinvasive) cases,"** and data are **"reported by county of residence, not the location (county or state) of exposure"** ([CDC Historic Data 2003–2025](https://www.cdc.gov/sle/data-maps/historic-data.html); updated September 16, 2026). Any prevalence/incidence figure in this report therefore describes *reported, predominantly severe* disease, not infection.

---

## 2. Etiology

### Disease causal factor — infectious

**Sole necessary cause: infection with St. Louis encephalitis virus**, a single-stranded positive-sense RNA virus of the family *Flaviviridae*. *Taxonomy identifiers and genome architecture: NOT RETRIEVED (see top-of-report limitation).*

**Transmission route.** Bite of an infected *Culex* mosquito. Diaz et al. 2018 identify **"The 4 primary vectors of SLEV in the United States"** as *Cx. pipiens pipiens*, *Cx. pipiens quinquefasciatus*, *Cx. tarsalis*, and *Cx. nigripalpus* (Diaz LA, Coffey LL, Burkett-Cadena N, Day JF. *Reemergence of St. Louis Encephalitis Virus in the Americas.* Emerg Infect Dis. 2018 Dec;24(12):2150–2157. **PMID 30457961**; PMCID PMC6256408; DOI 10.3201/eid2412.180372).

Field data confirm the vector split in the modern western US: in California 2015–2020, SLEV-positive mosquito pools were *Cx. quinquefasciatus*/*Cx. pipiens*/hybrids 922 (56%), *Cx. tarsalis* 714 (43%), *Cx. stigmatosoma* 13, *Cx. erythrothorax* 1 (Danforth ME, Snyder RE, Feiszli T, et al. *Epidemiologic and environmental characterization of the Re-emergence of St. Louis Encephalitis Virus in California, 2015–2020.* PLoS Negl Trop Dis. 2022 Aug 8;16(8):e0010664. **PMID 35939506**; PMCID PMC9387929; DOI 10.1371/journal.pntd.0010664). In Arizona 2015, Maricopa County vector control identified **"60 pools of Culex tarsalis or Culex quinquefasciatus mosquitoes that tested positive for SLEV RNA"** (Venkat H, Krow-Lucal E, Hennessey M, et al. MMWR Morb Mortal Wkly Rep. 2015;64(48):1349–50; DOI 10.15585/mmwr.mm6448a5; PMID 26656306).

**Amplifying hosts.** Passerine and columbiform birds. Diaz 2018 names house finch (*Haemorhous mexicanus*), house sparrow (*Passer domesticus*), American crow (*Corvus brachyrhynchos*), western scrub jay (*Aphelocoma californica*), mourning dove (*Zenaida macroura*), eared dove (*Zenaida auriculata*), picui ground-dove (*Columbina picui*), northern cardinal, blue jay, common grackle, song sparrow, and white-crowned sparrow. **Humans are dead-end hosts** — viremia is insufficient to infect mosquitoes.

**Non-vector transmission (rare, one documented instance).** A 2015 Arizona kidney-transplant recipient had confirmed SLEV infection; one of four blood-product donors had recent serologically confirmed infection, the organ donor and three other organ recipients showed no evidence of infection, and mosquito exposure was judged unlikely. The authors describe this as the first reported possible SLEV transmission by blood transfusion (Venkat H, Adams L, Sunenshine R, et al. *St. Louis encephalitis virus possibly transmitted through blood transfusion—Arizona, 2015.* Transfusion. 2017 Dec;57(12):2987–2994. **PMID 28905395**; PMCID PMC5764072; DOI 10.1111/trf.14314). Donors are not screened for SLEV in the United States.

**Viral strain / genotype as an etiologic modifier.** Diaz 2018: **"Phylogenetic analysis based on the full-length E gene sequences grouped SLEV strains into 8 genotypes."** Genotypes I and II are prevalent in the US; V is widely distributed in South America; III is in southern South America; IV is limited to Colombia and Panama; VI in Panama; VII in Argentina; VIII detected only in the Brazilian Amazon. The 2014–2015 California and Arizona isolates **"share >99% nucleotide identity with each other and also with their closest published relative isolated from Cx. pipiens quinquefasciatus mosquitoes collected in the 2005 epidemic in Córdoba City"** (Argentina) — genotype III lineage. Current Texas surveillance shows geographic partitioning: genotype II confined to Gulf Coast counties, genotype III in north and west Texas, from 63 genomes from SLEV-positive mosquito pools and viral isolates, 2009–2024 (Kneubehl AR, Rehm DP, et al. *Geographically Distinct Circulation of Genotype II and III St. Louis Encephalitis Virus, Texas, USA, 2009–2024.* Emerg Infect Dis. 2026;32(4):521–532. **PMID 41986946**; DOI 10.3201/eid3204.250934).

### Risk factors

**Genetic risk factors — no human data found.** I searched Europe PMC specifically for human genetic susceptibility to St. Louis encephalitis, including HLA associations from the 1970s–80s epidemic era (`"St. Louis encephalitis" AND "HLA"`, hitCount 97) and for case-control host risk-factor studies (hitCount 311). **No SLEV-specific human HLA, GWAS, or genetic-susceptibility study was identified.** The adjacent retrieved literature concerns other flaviviruses (e.g., Koblischke M, et al. *CD4 T Cell Determinants in West Nile Virus Disease and Asymptomatic Infection.* Front Immunol. 2020;11:16. **PMID 32038660**; DOI 10.3389/fimmu.2020.00016). One retrieved record raises type I interferon autoantibodies as a cross-arboviral severity determinant (Gervais A, Borghesi A, Casanova JL, Zhang SY. *Auto-Abs against type I IFNs: Strong, common, and global determinants of severe arboviral diseases.* J Hum Immun. 2026;2(1):e20250090. **PMID 41608126**; DOI 10.70962/jhi.20250090), but SLEV was **not** confirmed within the abstract as retrieved, so this should be treated as a hypothesis to check, not as an SLEV finding. **GWAS Catalog, ClinVar, ClinGen, PheGenI: no entries expected or found for this disease.**

**Environmental / host risk factors — well established:**

- **Older age** is the dominant, repeatedly replicated risk factor for severe disease. CDC states plainly: **"Older age is a risk factor for severe disease."** In the national series, 162/193 (84%) of reported cases were aged ≥40, median age 57 (range 2–89), and **"all deaths were among patients aged > 45 years with neuroinvasive disease"**; case fatality was highest at ≥70 years (5/41; 12%) (Curren EJ, Lindsey NP, Fischer M, Hills SL. *St. Louis Encephalitis Virus Disease in the United States, 2003–2017.* Am J Trop Med Hyg. 2018;99(4):1074–1079. **PMID 30182919**; PMCID PMC6159600; DOI 10.4269/ajtmh.18-0420). The California 2016–2020 series had a median age of 65.5 years (mean 64.1, range 31–90) (PMID 35939506). In concurrently occurring WNV and SLEV outbreaks, **"the median age of patients with SLEV (63 years) was higher than WNV (52 years)"** (Venkat H, Krow-Lucal E, Kretschmer M, et al. *Comparison of Characteristics of Patients with West Nile Virus or St. Louis Encephalitis Virus Neuroinvasive Disease During Concurrent Outbreaks, Maricopa County, Arizona, 2015.* Vector Borne Zoonotic Dis. 2020 Aug;20(8):624–629. **PMID 32251616**; PMCID PMC7909845; DOI 10.1089/vbz.2019.2572).
- **Male sex** — modest excess. 107/193 (55%) male nationally (PMID 30182919); 16/24 (67%) male in California (PMID 35939506); 52% male in the Arizona 2015 flavivirus cohort (MMWR 2015;64(48):1349–50).
- **Comorbidity and immunocompromise.** In California 2016–2020, 16/24 (67%) had a comorbidity, and 6 (25% of those with comorbidities) were immunocompromised (PMID 35939506). HIV co-infection was present in 2/11 (18%) of the Dallas 1995 series (Wasay M, Diaz-Arrastia R, Suss RA, et al. *St Louis encephalitis: a review of 11 cases in a 1995 Dallas, Tex, epidemic.* Arch Neurol. 2000 Jan;57(1):114–118. **PMID 10634457**; DOI 10.1001/archneur.57.1.114).
- **Geographic residence/exposure in an endemic or epidemic focus**, with 5 states (AZ, TX, LA, MS, AR) accounting for almost 70% of national cases 2003–2017 (PMID 30182919).
- **Seasonal/outdoor mosquito exposure.** Nationally, **"144 (75%) cases had onset of illness from July through September, with a peak in August"** (PMID 30182919). CDC: **"In temperate areas of the United States, St. Louis encephalitis disease cases occur primarily in the late summer or early fall. In Southern states, where the climate is milder, cases can occur year-round."**
- **Receipt of blood products from a viremic donor** — single documented instance (PMID 28905395).

### Protective factors

- **Prior West Nile virus infection — heterologous flavivirus immunity.** This is the best-supported protective factor, though the direct evidence is from animal models and in vitro work, not human cohorts. In an avian model, prior WNV infection gave **"strong protection against SLEV genotype II and V infection"**; the authors **"established a house sparrow (Passer domesticus) model of infection for SLEV genotype III"** and after WNV immunity plus secondary challenge, **"All birds were completely protected against secondary challenge, with no viremia detected"** — with **"Low levels of cross-neutralizing antibodies against SLEV and USUV ... found in the blood prior to secondary challenge"** (Bosco-Lauth AM, Kooi K, Hawks SA, Duggal NK. *Cross-Protection between West Nile Virus and Emerging Flaviviruses in Wild Birds.* Am J Trop Med Hyg. 2025;112(3):657–662. **PMID 39742522**; DOI 10.4269/ajtmh.24-0363). Importantly, protection is **not** absolute: two naturally WNV-exposed sparrows did develop SLEV genotype III viremia. In mice, **"human and mouse WNV convalescent samples cross-neutralized USUV and SLEV in vitro"** and **"Mouse WNV convalescent serum significantly reduced SLEV titers in the brain and showed a trend towards resulting in less inflammation in the brain"** — but the authors state **"protection was incomplete"** (Hossain MS, Vogt MB, Hawks SA, Coutermarsh-Ott SL, Duggal NK. *Cross-protection against St. Louis encephalitis virus and Usutu virus by West Nile virus convalescent plasma.* Virology. 2025;608:110555. **PMID 40273513**; DOI 10.1016/j.virol.2025.110555). *Evidence type: avian in vivo; murine in vivo with human plasma transfer; in vitro neutralization. No human clinical protection data.*
- **Mosquito-bite avoidance** (repellent use, protective clothing, treated clothing, source reduction, screening) — the only prevention CDC endorses, since **"There are no vaccines or medicines to prevent St. Louis encephalitis"** and **"The best way to prevent infection is to protect yourself from mosquito bites"** ([CDC Prevention](https://www.cdc.gov/sle/prevention/index.html)).
- **Younger age** — protective in the sense that severity rises with age (see above).
- **Genetic protective factors:** **none identified in humans.** No protective variant, modifier allele, or gnomAD-indexed resistance locus has been reported for SLEV in the literature I retrieved.

### Gene–environment interactions

**No human gene–environment interaction data were found for this disease.** CTD/PheGenI-type GxE annotation is not applicable in the absence of any human susceptibility locus.

The closest analogue in the retrieved literature is a **host-genotype × viral-genotype** interaction studied in mice: five contemporary genotype III California strains and one 2003 genotype V strain were compared in Collaborative Cross recombinant intercross mice, with **"murine SLEV RNA levels in blood were comparable across strains"** though genotype III strains peaked later (Flores Rodriguez MA, Liu H, Turner E, et al. *Comparative fitness of reemerging St. Louis encephalitis virus in vertebrate and mosquito cells, Culex tarsalis and Culex quinquefasciatus mosquitoes, and mice.* J Virol. 2026;100(10):e00952-26. **PMID 42782154**; PMCID PMC13712816; DOI 10.1128/jvi.00952-26). Note that a related Collaborative Cross study established that neuroinvasive flavivirus pathogenesis is restricted by host genetic factors **independently of *Oas1b***, though that work used Powassan virus and named WNV and JEV — **not SLEV** (Jasperse BA, Mattocks MD, Noll KE, et al. J Virol. 2023;97(7):e0071523. **PMID 37310228**; DOI 10.1128/jvi.00715-23). I searched explicitly for `"St. Louis encephalitis virus" AND Oas1b` (hitCount 10) and **no paper links SLEV to *Oas1b* or the murine *Flv* locus.**

A genuine **environment × environment** interaction is well documented: the arrival of West Nile virus in 1999 coincided with a sharp decline in SLEV activity. Diaz 2018: **"After the introduction of West Nile virus in 1999, activity of SLEV decreased considerably in the United States."** The proposed mechanism is competitive exclusion at the avian amplifying-host level — **"This suggests that WNV could competitively exclude SLEV from amplification in shared avian hosts like house finches"** — and **"transmission of SLEV in Florida decreased notably following the introduction and establishment of WNV."** The authors present this as a **hypothesis, not established fact**, and I flag it as such.

---

## 3. Phenotypes

Frequencies below are drawn from the two best-characterized modern case series plus CDC's clinical summary. **Series are small (n = 11 to 193) and surveillance-based**, so percentages carry wide uncertainty and are biased toward severe disease.

### Core clinical course

**Incubation:** **"The incubation period for St. Louis encephalitis ranges from 4–14 days"** (CDC; a 2018 review gives 5–15 days — I note the discrepancy without resolving it).

**Proportion symptomatic:** <1% clinically apparent (CDC).

**Syndrome distribution, national surveillance 2003–2017** (n = 193; PMID 30182919). **"One hundred forty-eight (77%) cases were classified as neuroinvasive disease, and 45 (23%) were classified as nonneuroinvasive disease."** Breakdown: **"encephalitis (N = 116, 60%), febrile illness (N = 35, 18%), and meningitis (N = 25, 13%)"**; acute flaccid paralysis 5 (3%); other neuroinvasive presentations 2 (1%). *(Note an internal arithmetic tension in the source: "febrile illness" is given as 35/18% while non-neuroinvasive disease totals 45/23%. Reported as published.)*

**Age-dependence of syndrome.** CDC's current HCP page states only that older age is a risk factor for severe disease and gives no age-stratified figures. An older, widely circulated CDC formulation — that roughly 40% of children and young adults develop only fever/headache or aseptic meningitis while nearly 90% of elderly persons develop encephalitis — surfaced in my search results but **I could not confirm it on a current CDC page**, so I flag it as unverified in this session and recommend it not be entered as a sourced fact without direct confirmation.

### Phenotype table with HPO terms

All HPO IDs below were confirmed against the EBI OLS4 `hp` ontology in this session. Terms I could **not** find as HPO labels are flagged with the nearest available alternative — important for curation.

| Phenotype | Type | HPO term | Frequency (source) | Onset / severity / course |
|---|---|---|---|---|
| Fever | Symptom | **HP:0001945** Fever | 20/24 (83%) CA series (PMID 35939506); initial symptom per CDC | Acute, at presentation; mild→severe |
| Headache | Symptom | **HP:0002315** Headache | 16/24 (67%) CA (PMID 35939506) | Acute; persists into convalescence |
| Myalgia | Symptom | **HP:0003326** Myalgia | 14/24 (58%) CA (PMID 35939506) | Acute, self-limited |
| Vomiting | Symptom | **HP:0002013** Vomiting | 11/24 (46%) CA (PMID 35939506); initial symptom per CDC | Acute |
| Nausea | Symptom | **HP:0002018** Nausea | Listed by CDC among presenting symptoms | Acute |
| Malaise / tiredness | Symptom | **HP:0033834** Malaise | CDC: listed presenting symptom | Acute; may persist |
| Nuchal rigidity (stiff neck) | Clinical sign | **HP:0031179** Nuchal rigidity | 11/24 (46%) CA (PMID 35939506) | Acute; marks meningeal involvement |
| Meningitis | Clinical syndrome | **HP:0001287** Meningitis | 25/193 (13%) national; 9/24 (38%) CA | Acute; generally better prognosis than encephalitis |
| Aseptic meningitis | Clinical syndrome | **No exact HPO label.** Nearest: **HP:0033430** Non-infectious meningitis (has "Aseptic meningitis" as exact synonym — semantically wrong here, since SLE meningitis *is* infectious). **Recommend HP:0001287 + CSF findings instead.** | — | — |
| **Encephalitis** | Clinical syndrome | **NOT FOUND in HPO.** No generic "Encephalitis" term exists (HP:0012302 is *HSV encephalitis*; HP:0033509 is *EBV encephalitis*). **Recommend HP:0001298 Encephalopathy plus the MONDO/Mondo-level disease term; consider submitting a new HPO term request.** | 116/193 (60%) national; 5/24 (21%) CA | Acute; the severity-defining syndrome |
| Meningoencephalitis | Clinical syndrome | **NOT FOUND in HPO** (only encephalocele/meningoencephalocele terms returned). | Named by CDC as a progression endpoint | — |
| Altered mental status | Clinical sign | **NOT FOUND as label.** Use **HP:0004372** Reduced consciousness or **HP:0001298** Encephalopathy | CDC lists among encephalitis features; CSTE case definition lists it | Acute; defines neuroinvasion |
| Confusion | Clinical sign | **HP:0001289** Confusion | CDC-listed | Acute |
| Seizure | Clinical sign | **HP:0001250** Seizure | CDC-listed; in Dallas series 9/9 EEGs abnormal with seizures or other abnormality, incl. 1 nonconvulsive status epilepticus (PMID 10634457) | Acute, episodic |
| Coma | Clinical sign | **HP:0001259** Coma | CDC lists coma in severe illness | Acute; poor prognosis |
| Tremor | Clinical sign | **HP:0001337** Tremor | CDC-listed, acute and as sequela | Acute and persistent |
| Aphasia | Clinical sign | **HP:0002381** Aphasia | CDC lists "speech problems (aphasia, dysarthria)" | Acute, often recovers |
| Dysarthria | Clinical sign | **HP:0001260** Dysarthria | CDC-listed | Acute; may persist |
| Paresis / paralysis | Clinical sign | **HP:0003470** Paralysis | CDC lists "paresis or paralysis"; AFP 5/193 (3%) national | Acute; the IFN trial tracked persistent quadriplegia/quadriparesis (PMID 15319857) |
| Flaccid paralysis | Clinical sign | **No exact label.** Nearest: **HP:0010547** Muscle flaccidity | 5/193 (3%) as AFP | Acute; worst functional prognosis |
| Cranial nerve palsy | Clinical sign | **HP:0006824** Cranial nerve paralysis | CDC-listed | Acute |
| Movement disorder / parkinsonism | Clinical sign | **HP:0001300** Parkinsonism | CDC lists "movement disorders". *Mechanistically plausible given substantia nigra targeting (see §6/§7) but I found no SLEV series quantifying parkinsonism — flag as inferred.* | Acute to subacute |
| Ataxia / unsteadiness | Clinical sign | **HP:0001251** Ataxia | CDC lists unsteadiness/dizziness in severe illness | Acute |
| Dizziness / vertigo | Symptom | **HP:0002321** Vertigo (synonym "Dizziness") | CDC-listed; CSTE lists vertigo | Acute |
| Gait disturbance | Clinical sign | **HP:0001288** Gait disturbance | Among long-term sequelae per CDC | Persistent in a minority |
| Lethargy | Symptom | **HP:0001254** Lethargy | Named by CDC among ongoing symptoms | Convalescent, months–years |
| Irritability | Behavioral | **HP:0000737** Irritability | Named by CDC among ongoing symptoms | Convalescent |
| Memory impairment | Behavioral/cognitive | **HP:0002354** Memory impairment | Named by CDC among ongoing symptoms | Convalescent; months–years |
| Diarrhea | Symptom | (HPO term not queried in this session) | 4/24 (17%) CA (PMID 35939506) | Acute |
| Dysuria / urinary symptoms | Symptom | **HP:0100518** Dysuria | Reported in the older SLE literature in association with CNS involvement; **I did not retrieve a primary quantification in this session** — flag as low-confidence | Acute |
| **Hyponatremia** | **Lab abnormality** | **HP:0002902** Hyponatremia | 6/16 patients (Brinker 1979) | Acute; usually mild |
| **SIADH** | **Lab/endocrine** | **HP:0031218** Inappropriate antidiuretic hormone secretion *(note: the HPO definition covers inappropriately high ADH, not the full syndrome)* | **6 of 16 patients had SIADH** (Brinker KR, Paulson G, Monath TP, Wise G, Fass RJ. *St Louis encephalitis in Ohio, September 1975: clinical and EEG studies in 16 cases.* Arch Intern Med. 1979 May;139(5):561–566. **PMID 443951**; DOI 10.1001/archinte.1979.03630420051017) | Acute; typically mild and fluid-restriction-responsive |
| **CSF pleocytosis** | **Lab abnormality** | **HP:0012229** CSF pleocytosis | CDC: **"In acute St. Louis encephalitis, cerebrospinal fluid (CSF) examination shows a moderate (typically lymphocytic) pleocytosis."** CSTE case definition requires CSF WBC >5/mm³ in the Maricopa analysis | Acute |
| **Elevated CSF protein** | **Lab abnormality** | **HP:0002922** Increased CSF protein concentration | CDC: **"CSF protein is elevated in about a half to two-thirds of cases."** | Acute |
| **EEG abnormality** | **Electrophysiology** | **HP:0002353** EEG abnormality | CDC: **"electroencephalographic (EEG) results often show generalized slowing without focal activity."** Dallas series: all 9 patients who had EEG showed abnormalities (PMID 10634457) | Acute; prognostically useful (PMID 443951) |
| Rhabdomyolysis | Lab/complication | (HPO term not queried) | 2 patients, CA series (reported as "2 (10%)" in the source, though 2/24 = 8%) | Acute |
| Sepsis presentation | Clinical | (HPO term not queried) | 5/24 (21%) CA (PMID 35939506) | Acute |
| Rash | Clinical sign | (HPO term not queried) | **7%** of SLEV neuroinvasive cases vs 33% of WNV, **"not statistically significant (p = 0.11)"** (PMID 32251616) | Acute; *less* common than in WNV |
| Photophobia, nystagmus, hyperreflexia | Clinical signs | **HP:0000613**, **HP:0000639**, **HP:0001347** | Not quantified in retrieved SLEV series — included for completeness of the encephalitis/meningitis phenotype space, **not** as sourced SLEV frequencies | — |

### Phenotype characteristics (cross-cutting)

- **Age of onset:** Not developmental — onset follows exposure at any age. Observed case ages span **2 to 89 years** (PMID 30182919), but the burden is adult/geriatric: 84% aged ≥40; median 57 nationally, 65.5 in the modern California series.
- **Severity:** Highly variable, from asymptomatic (>99% of infections) to fatal. Severity tracks age.
- **Progression:** **Acute and monophasic**, not progressive or relapsing. Most patients improve over days to weeks; a minority retain deficits.
- **Quality of life impact.** **No EQ-5D, SF-36, PROMIS, or any validated QOL instrument has been applied to St. Louis encephalitis in the literature I retrieved.** I searched Europe PMC for SLEV sequelae/long-term outcome studies (hitCount 581 on a deliberately broad query) and **found no study specifically on long-term outcomes after SLEV**; the retrieved hits concerned Powassan, EEE, and JEV. QOL impact must therefore be inferred from CDC's qualitative sequelae statement and from hospital-course proxies: in California, all 21 neuroinvasive patients were hospitalized with a **median length of stay of 8 days (range 4–26)** (PMID 35939506). **This is a genuine evidence gap and should be recorded as such in the knowledge base.**

---

## 4. Genetic / Molecular Information

**Not applicable as framed.** St. Louis encephalitis is an infectious disease with **no causal human gene, no pathogenic human variant, no inheritance pattern, no modifier gene established, no disease-associated epigenetic signature, and no chromosomal abnormality.** Specifically:

- **Causal Genes:** None. No OMIM entry. No ClinVar/HGMD entries for this disease.
- **Pathogenic Variants:** Not applicable. No HGNC gene, no ACMG/AMP classification, no variant type, no allele frequency, no germline/somatic distinction. gnomAD, 1000 Genomes, COSMIC, TCGA, ICGC: not applicable.
- **Modifier Genes:** None established in humans. The only genotype-modifier evidence is in *mice* and is **explicitly independent of *Oas1b*** for a related flavivirus (PMID 37310228); no SLEV–*Oas1b* link exists in the literature (Europe PMC `"St. Louis encephalitis virus" AND Oas1b`, hitCount 10, no linking paper).
- **Epigenetic Information:** **No SLEV-specific methylation, histone-modification, or chromatin study was found.** My targeted search for SLEV transcriptomic/proteomic/gene-expression work (hitCount 257) returned **no SLEV transcriptomic or proteomic study at all** — the hits were WNV-in-*Culex*, La Crosse virus, and arbovirus reviews. ENCODE/Roadmap/DiseaseMeth: not applicable.
- **Chromosomal Abnormalities:** Not applicable. DECIPHER/dbVar/ECARUCA: no entries.

**The molecular content that *is* relevant** is the viral genome and proteome, which belongs in §2 and §6. Note the specific gap created by the halted subagent: **the SLEV reference-genome accession, genome length, polyprotein length and cleavage map (C, prM/M, E, NS1, NS2A, NS2B, NS3, NS4A, NS4B, NS5), and UniProt accessions were NOT RETRIEVED.** Two structural studies were identified by title in this session but **not retrieved in full**, and I therefore make no claim about their contents beyond their titles:
- *Structure of the St. Louis encephalitis virus postfusion envelope trimer* (**PMID 23115296**) — identified only as a PubMed search-result listing; abstract and any PDB accessions **not retrieved**.
- *The structures of mature and immature St. Louis encephalitis virus reveal conserved histidine residues affecting virus fitness* — Coimbra L, Guimaraes S, Leme L, et al., **bioRxiv preprint**, Europe PMC PPR1271768, DOI 10.64898/2026.07.03.736192. Reports non-lethal E-protein mutations H285R and H443R affecting replication in mammalian and mosquito cells and delaying death in mouse infection models. **This is an unreviewed preprint — flag accordingly and do not treat the residue numbering as validated.**

---

## 5. Environmental Information

### Infectious agent

**St. Louis encephalitis virus** (family *Flaviviridae*; genus formerly *Flavivirus*). **NCBI Taxonomy ID, ICTV binomial species name, ViPR/BV-BRC entries: NOT RETRIEVED** (halted subagent). This is the single most important curation gap in this report.

**Vector species** (NCBI Taxon IDs **NOT RETRIEVED**): *Culex pipiens pipiens*, *Culex pipiens quinquefasciatus*, *Culex tarsalis*, *Culex nigripalpus* (primary US vectors, PMID 30457961); additionally *Culex stigmatosoma* and *Culex erythrothorax* in California-positive pools (PMID 35939506).

**Reservoir/amplifying hosts:** wild birds, especially passerines and doves (species list in §2; §14 for cross-species detail).

### Environmental factors

- **Climate and season.** Transmission is temperature- and season-dependent: late summer/early fall in temperate areas, year-round possible in southern states (CDC). 75% of national cases had July–September onset, peaking in August (PMID 30182919). In Arizona 2015, 103/117 (88%) flavivirus cases had July–September onset (MMWR 2015;64(48):1349–50).
- **Land use, irrigation, and drought — a documented driver of decline.** Danforth 2022 offers a land-use explanation for suppressed California transmission: **"driven by persistent drought and limited water allotments, cropping strategies in the Central Valley have changed from flood-irrigated row crops to vineyards and orchards,"** which **"may have decreased vector mosquito habitat."** The authors are explicit that they ran **no formal climate or weather analysis**, and they offer non-climatic alternatives too: increased WNV-era vector-control funding may have suppressed *Culex*, and the 2013 detection of *Aedes aegypti* may have diverted control resources (PMID 35939506).
- **Urban/peri-urban water infrastructure.** SLEV's classic US epidemiology is urban-centered outbreaks (CDC), historically tied to *Cx. pipiens* breeding in organically polluted standing water. **I did not retrieve a primary source quantifying this in this session** — flag as low-confidence background.
- **Agroecosystem structure.** Mosquito-community composition in Argentine agroecosystems has been studied as an ecological driver of SLEV activity (Mansilla AP, Laurito M, Farías AA, Diaz A. Med Vet Entomol. 2026;40(3):595–607. **PMID 41928396**; PMCID PMC13436482; DOI 10.1111/mve.70066). *This record came to me via a model-summarized portion of a truncated API response — verify before citing.*
- **Toxins, radiation, pollution, occupational exposure:** **no evidence of a role.** CTD/TOXNET/EPA: not applicable. The only occupational relevance is outdoor work increasing mosquito exposure, which I did not find quantified for SLEV specifically.

### Lifestyle factors

**No SLEV-specific evidence for smoking, diet, alcohol, or exercise.** My case-control risk-factor search returned no SLEV studies (hitCount 311, no SLEV hits). The only behaviorally modifiable factors with CDC backing are those governing mosquito-bite exposure: time spent outdoors during vector activity (CDC notes **"Mosquitoes bite during the day and night"**), use of repellent, clothing coverage, and residential source reduction. **Do not populate NHANES-style lifestyle fields for this disease.**

---

## 6. Mechanism / Pathophysiology

### Honest statement of evidence quality, before the chain

This is the weakest-evidenced section of the report, and the knowledge base should record that. I ran six targeted Europe PMC searches for SLEV pathogenesis, neuroinvasion/blood–brain barrier, interferon, entry/receptor/tropism, and omics (hitCounts 588, 228, 399, 848, 257). **Across roughly 70 returned records, only about five were SLEV-specific, and none described how the virus moves from a mosquito bite to brain inflammation. No human SLEV mechanistic study was found.** The usable SLEV-specific mechanistic data are: Reyes 1981 human autopsy neuropathology; Monath 1980 murine/primate strain virulence; Diaz 2011 avian amplification; Hossain 2025 murine brain titers; Flores Rodriguez 2026 murine/mosquito fitness.

**Therefore: steps 4–9 of the chain below are extrapolated from the flavivirus genus (JEV, WNV) and are labeled inferred, not demonstrated for SLEV.** I have attributed each extrapolation to the specific non-SLEV source it comes from.

### Ordered causal chain

1. **An infected female *Culex* mosquito takes a blood meal and deposits SLEV into human dermis and subcutaneous tissue** → *leads to* local infection of resident skin cells. **Demonstrated for SLEV at the level of vector competence** — contemporary genotype III strains **"infected and transmitted SLEV RNA more efficiently than the historical strain in both mosquito species"** (*Cx. tarsalis*, *Cx. quinquefasciatus*) (PMID 42782154). **The specific first human target cell for SLEV is inferred, not demonstrated** (for flaviviruses generally, dermal dendritic cells/Langerhans cells and keratinocytes — CL:0000451, CL:0000453, CL:0000312).

2. **Local replication and migration of infected dendritic cells to draining lymph nodes (UBERON:0000029)** → *results in* primary viremia. **Inferred from the genus**, not shown for SLEV in humans.

3. **Primary viremia seeds extraneural tissues; the magnitude and duration of viremia, plus the rate of extraneural replication, determine whether the CNS is reached.** **This step is directly demonstrated for SLEV, in mice:** across 67 strains tested in 21-day-old mice (intracerebral/intraperitoneal LD50 ratio) and in rhesus monkeys, **virulence correlated with viremia, extraneural replication, and earlier neuroinvasion**, and strains partitioned into three virulence groups — eastern epidemic strains (from *Cx. pipiens*, *Cx. nigripalpus*) highly virulent for mice, many western *Cx. tarsalis* endemic strains attenuated, and **"Virus strains isolated from birds (the usual host for SLE virus) were highly virulent,"** while rodent- and carnivore-derived strains were attenuated (Monath TP, Cropp CB, Bowen GS, Kemp GE, Mitchell CJ, Gardner JJ. *Variation in virulence for mice and rhesus monkeys among St. Louis encephalitis virus strains of different origin.* Am J Trop Med Hyg. 1980;29(5):948–962. **PMID 6254384**; DOI 10.4269/ajtmh.1980.29.948). *Evidence: murine + non-human primate in vivo.* **This is the single most important mechanistic finding specific to SLEV: viral strain determines neuroinvasiveness via peripheral replication efficiency, and the strain hierarchy maps onto the natural transmission cycle.*

   **Branch point A — the >99% of infections that never reach step 4.** If innate restriction and early antibody clear viremia before CNS entry, infection is subclinical or a self-limited febrile illness. This branch accounts for the <1% clinical attack rate (CDC) and for the 23% of *reported* cases that are non-neuroinvasive (PMID 30182919). **The determinants of this branch in humans are unknown**; age is the strongest clinical correlate, and heterologous WNV immunity shifts patients into this branch in animal models (PMID 39742522, PMID 40273513).

4. **Virus crosses the blood–brain barrier (UBERON:0000120) and/or the blood–CSF barrier at the choroid plexus (UBERON:0001886)** → *results in* CNS entry. **Inferred, and genuinely unsettled even at genus level.** A current review states that **"no single conserved mechanism applies across flaviviruses"** while describing a **"peripheral-to-CNS sequence"** covering CNS access, barrier dysfunction, brain replication, and neuroinflammation (Ni Z, Zhang Z, et al. Front Vet Sci. 2026;13:1939599. **PMID 42846406**; DOI 10.3389/fvets.2026.1939599). For the choroid plexus route specifically, **"The strongest direct evidence is currently available for Zika virus (ZIKV)"** (Wodzik CM, et al. *The Forgotten Gate: Choroid Plexus and Blood-CSF Barrier in Arboviral Encephalitis.* Life (Basel). 2026. **PMID 42355501**; DOI 10.3390/life16060975 — *from a model-summarized response tail; verify*). A concrete JEV mechanism — NS1′ driving macrophage migration inhibitory factor (MIF), which drives autophagy and tight-junction degradation, with an MIF inhibitor reducing viral loads in infected mice — illustrates one demonstrated flavivirus route (Zhang L, et al. J Virol. 2024. **PMID 38591880**; DOI 10.1128/jvi.00116-24 — *model-summarized; verify*). **None of this has been shown for SLEV.** GO:1905603 regulation of blood-brain barrier permeability.

5. **Virus infects neurons (CL:0000540), with regionally selective tropism** → *results in* neuronal injury and death. **This step is demonstrated in humans for SLEV, by autopsy.** Reyes and colleagues used stereology to grade lesion severity across 17 CNS regions in ten acute SLE cases from the 1975 northern Illinois epidemic; lesion measures correlated significantly, and **immunofluorescence detected SLE viral antigen in neuronal cell bodies** (Reyes MG, Gardner JJ, Poland JD, Monath TP. *St Louis encephalitis. Quantitative histologic and immunofluorescent studies.* Arch Neurol. 1981 Jun;38(6):329–334. **PMID 7016088**; DOI 10.1001/archneur.1981.00510060031002). *Evidence: human autopsy, quantitative histology + IF.* Secondary reports of this study describe the substantia nigra as the most involved region in all cases and note thalamic and spinal gray matter involvement; **a competing secondary account holds that thalamus and substantia nigra are involved to a similar degree.** I could not reconcile these from the primary abstract and flag the regional hierarchy as **contested**.

6. **Dopaminergic neuron injury in the substantia nigra (UBERON:0002038; CL:0000700)** → *leads to* tremor, movement abnormality, and the characteristic imaging signature. **Supported by convergent human neuropathology and imaging.** Cerna et al. reported isolated T2 hyperintensity of the substantia nigra on MRI in two patients during an epidemic and proposed that isolated substantia nigra lesions on T2 imaging should raise the possibility of St. Louis encephalitis (Cerna F, Mehrad B, Luby JP, Burns D, Fleckenstein JL. *St. Louis encephalitis and the substantia nigra: MR imaging evaluation.* AJNR Am J Neuroradiol. 1999 Aug;20(7):1281–1283. **PMID 10472986**; PMCID PMC7055998). Independently, substantia nigra edema appeared on MRI in **2 of 6** patients imaged in the Dallas 1995 series (PMID 10634457). **The causal link from nigral injury to clinically observed parkinsonism in SLE patients is inferred, not quantified** — see §3.

7. **Leukocyte recruitment into brain parenchyma amplifies injury** → *results in* the perivascular inflammation and cellular nodules that define the histopathology, and contributes independently to neuronal death. **Inferred for SLEV from genus-level work.** A current review of leukocyte recruitment in flavivirus-induced encephalitis covers the **"chemoattractants and adhesion molecules"** that move leukocytes into brain parenchyma and states that leukocytes can both **"control viral propagation and contribute to neuropathology"** (Slowikowski E, Willems C, Marques PE. Front Immunol. 2025;16:1650903. **PMID 40918112**; DOI 10.3389/fimmu.2025.1650903). For mosquito-borne flaviviruses generally, **"Neuronal death, either from direct infection or due to the resultant inflammatory response, is a common mechanism"** (Blackhurst BM, Funk KE. Viruses. 2023;15(11):2200. **PMID 38005878**; DOI 10.3390/v15112200 — *model-summarized; verify*). The human correlate in SLEV is the CSF profile: **moderate, typically lymphocytic pleocytosis** with protein elevated in half to two-thirds of cases (CDC). Relevant GO: GO:0150076 neuroinflammatory response; GO:0006954 inflammatory response; GO:0019221 cytokine-mediated signaling pathway. Cell types: CL:0000129 microglial cell, CL:0000127 astrocyte, CL:0000542 lymphocyte, CL:0000625 CD8-positive alpha-beta T cell, CL:0000235 macrophage.

   **Branch point B — hypothalamic/neurohypophyseal involvement.** Diencephalic injury → *results in* inappropriate ADH secretion → *leads to* hyponatremia and fluid overload. **Demonstrated clinically in SLEV: 6 of 16 patients in the Ohio 1975 series had SIADH** (PMID 443951). Usually mild and fluid-restriction-responsive. HP:0031218, HP:0002902.

   **Branch point C — spinal anterior horn involvement** (UBERON:0002257 ventral horn of spinal cord; CL:0000100 motor neuron) → *results in* acute flaccid paralysis, 5/193 (3%) of national cases (PMID 30182919), and the quadriparesis/respiratory insufficiency that was the primary endpoint of the interferon trial (PMID 15319857).

8. **Diffuse cortical and subcortical dysfunction** → *results in* encephalopathy, seizures, and the EEG signature: CDC notes **"generalized slowing without focal activity,"** and all 9 patients with EEG in the Dallas series had abnormalities, including one with nonconvulsive status epilepticus (PMID 10634457). CT is typically normal (CDC), consistent with injury that is cellular rather than structurally destructive at the resolution of CT. HP:0002353, HP:0001250.

9. **Resolution vs. persistent deficit.** In most patients inflammation resolves and function recovers over months to years; in a minority, neuronal loss is permanent. CDC: **"One-third to half of patients with St. Louis encephalitis can experience ongoing symptoms such as lethargy, irritability, tremors, memory loss, or headaches, but most symptoms resolve within months to years,"** while **"5–10% of patients with neuroinvasive disease might have symptoms that persist for longer, including gait and speech disturbances, tremors, or psychological/behavioral problems."** **The cellular basis of this divergence has not been studied in SLEV.**

### Checklist categories, mapped onto the chain

- **Molecular pathways:** **No SLEV-specific pathway study exists in the retrieved literature.** No KEGG/Reactome/WikiPathways SLEV disease pathway was retrieved. Genus-level interferon-effector biology is characterized — PKR and IFIT **"interfere primarily with translation initiation,"** SLFN11 and SAMD9L act on elongation, and ZAP, SHFL and ISG20 exclude viral RNA from ribosomes or promote its degradation (Cannac M, Zoladek J, Nisole S. J Virol. 2026;100(6). **PMID 42240343**; DOI 10.1128/jvi.00303-26) — but **this is a flavivirus minireview, not SLEV data.** My direct search for `"St. Louis encephalitis virus" AND interferon` (hitCount 399) returned **no SLEV-specific interferon study.** Candidate GO terms for annotation (confirmed IDs): GO:0060337 type I interferon-mediated signaling pathway; GO:0032481 positive regulation of type I interferon production; GO:0051607 defense response to virus; GO:0045087 innate immune response.
- **Cellular processes:** apoptosis (GO:0006915), neuron apoptotic process (GO:0051402), autophagy (GO:0006914 — demonstrated for JEV NS1′ via MIF, **not** SLEV), ER unfolded protein response (GO:0030968 — generic flavivirus biology, not SLEV-demonstrated), cellular response to oxidative stress (GO:0034599 — **no SLEV evidence retrieved**), receptor-mediated endocytosis (GO:0006898), clathrin-dependent endocytosis (GO:0072583), fusion of virus membrane with host endosome membrane (GO:0039654), viral genome replication (GO:0019079). Note: **"viral entry into host cell" is NOT FOUND as a current GO label** — the nearest returned term was GO:0039664 (lysis of host organelle involved in viral entry into host cell), which is not an appropriate substitute.
- **Protein dysfunction:** Host protein dysfunction is not the lesion. The relevant protein biology is viral envelope-mediated entry and fusion. **The retrieved structural work is one unreviewed preprint (E-protein H285R, H443R; Europe PMC PPR1271768) and one title-only record (PMID 23115296).** UniProt/PDB/AlphaFold accessions: **NOT RETRIEVED.**
- **Metabolic changes:** **No SLEV metabolomic or metabolic study found.** HMDB/MetaboLights/Metabolomics Workbench: nothing retrieved. The one clinically relevant metabolic derangement is **hyponatremia secondary to SIADH** (PMID 443951). Rhabdomyolysis occurred in 2 California patients (PMID 35939506).
- **Immune system involvement:** Dual-edged — protective and pathogenic (PMID 40918112). Humoral immunity is central to diagnosis (IgM) and to heterologous protection (PMID 39742522, PMID 40273513). **Antibody-dependent enhancement has been raised as a mechanism that may *increase* amplification — in birds:** in an avian model comparing Argentine epidemic and non-epidemic strains, only sparrows infected with the epidemic strain reached viremia sufficient to infect *Culex*, and the authors propose ADE may increase avian amplification (Diaz LA, Nemeth NM, Bowen RA, Almiron WR, Contigiani MS. *Comparison of argentinean Saint Louis encephalitis virus non-epidemic and epidemic strain infections in an avian model.* PLoS Negl Trop Dis. 2011;5(5):e1177. **PMID 21629729**; PMCID PMC3101189; DOI 10.1371/journal.pntd.0001177). **No evidence of autoimmunity or of immunodeficiency as a cause**, though immunocompromise is a severity risk factor (25% of comorbid California patients; PMID 35939506) and CDC recommends molecular rather than serologic testing in this group. Of historical mechanistic interest: in the Ohio 1975 series, virus and viral antigen were not detected, **and interferon was not found** (PMID 443951). GO:0002250 adaptive immune response; GO:0019882 antigen processing and presentation.
- **Tissue damage mechanisms:** Direct viral cytopathology of neurons (human IF evidence, PMID 7016088) plus immune-mediated injury (genus-level inference). **No SLEV-specific evidence for oxidative stress, ischemia, or fibrosis was retrieved.** Necrosis/neuronophagia is the expected histologic correlate but I did not retrieve a primary description.
- **Biochemical abnormalities:** No enzyme deficiency, receptor defect, or channelopathy. The SLEV host receptor is **not identified** in the retrieved literature (my entry/receptor/tropism search returned only transmission-competence and serology papers).
- **Epigenetic changes:** **None reported.**
- **Molecular profiling:** **Transcriptomics, proteomics, metabolomics, lipidomics — all absent for SLEV.** My omics search (hitCount 257) returned **no SLEV transcriptomic or proteomic study**; the nearest relevant work was a review of arbovirus-infected *mosquito* transcriptomes/proteomes describing a **"genome-wide view of arbovirus-induced alterations at different gene expression levels"** (Puig-Torrents M, Díez J. Front Microbiol. 2024;15:1330303. **PMID 38414768**; DOI 10.3389/fmicb.2024.1330303). No GEO/ArrayExpress/PRIDE SLEV dataset was identified.
- **Advanced technologies:** **No single-cell, spatial-transcriptomic, multi-omic, or CRISPR/RNAi functional-genomics screen for SLEV was found.** For comparison, such approaches exist for related flaviviruses — e.g., a tick-borne orthoflavivirus screen in human cell lines and knockout mice that **"identified IFI6 as a central player for IFN type I- and III-driven responses"** (Streicher F, et al. J Virol. 2026. **PMID 41979927**; DOI 10.1128/jvi.00760-25 — *model-summarized; verify; not SLEV*). **Record this as an open research gap.**

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: brain (UBERON:0000955)**, within the **central nervous system (UBERON:0001017)**; **spinal cord (UBERON:0002240)** in the acute-flaccid-paralysis subset.
- **Body system: nervous system**, overwhelmingly. Specifically midbrain/basal ganglia, diencephalon, cortex, and spinal gray matter.
- **Secondary/complication-level involvement:** meninges (meningitis); neurohypophyseal–renal axis via SIADH → **kidney (UBERON:0002113)** handling of water, producing hyponatremia; **skeletal muscle** (rhabdomyolysis, 2 California patients); respiratory system secondarily, via neurogenic respiratory insufficiency requiring ventilation (the IFN trial's endpoint, PMID 15319857) and via aspiration/nosocomial pneumonia during prolonged hospitalization (inferred). **Blood (UBERON:0000178)** carries the viremia that both drives neuroinvasion and creates the transfusion-transmission risk (PMID 28905395).
- **Not primarily affected:** heart, gut, endocrine glands as target organs. No hepatic or hemorrhagic syndrome, in contrast to some other flaviviruses.

### Tissue and cell level

- **Nervous tissue, gray matter (UBERON:0002020)** — the lesion is a polioencephalomyelitis pattern: gray-matter, neuron-centered.
- **Neurons (CL:0000540)** are the demonstrated site of viral antigen in human brain (PMID 7016088).
- **Dopaminergic neurons (CL:0000700)** of the substantia nigra — the signature target (PMID 7016088; PMID 10472986; PMID 10634457).
- **Motor neurons (CL:0000100)** of the ventral/anterior horn — in AFP cases.
- **Microglia (CL:0000129)** and **astrocytes (CL:0000127)** — presumed effectors of neuroinflammation; **inferred from genus, not demonstrated for SLEV.**
- **Lymphocytes (CL:0000542)**, including **CD8+ αβ T cells (CL:0000625)**, **macrophages (CL:0000235)**, **monocytes (CL:0000576)** — the perivascular/CSF infiltrate; the lymphocytic CSF pleocytosis is the human-level evidence (CDC).
- **Vascular endothelium (CL:0002139 endothelial cell of vascular tree)** at the BBB — inferred.
- **Dendritic cells (CL:0000451)**, **Langerhans cells (CL:0000453)**, **keratinocytes (CL:0000312)** at the inoculation site — inferred from genus.

### Subcellular level

**No SLEV-specific subcellular localization study was retrieved.** Annotations below are generic flavivirus cell biology and should be marked as inferred: endoplasmic reticulum–derived replication organelles (GO:0030968 ER unfolded protein response as the associated stress pathway); endosome (GO:0039654 fusion of virus membrane with host endosome membrane); plasma membrane and clathrin-coated pit (GO:0072583). Human-evidence-backed localization is limited to **neuronal cell bodies**, where viral antigen was detected by immunofluorescence (PMID 7016088).

### Localization and lateralization

- **Specific anatomical sites with human evidence:** substantia nigra (UBERON:0002038) — most consistently implicated; thalamus (**NOTE: "thalamus" was NOT FOUND as a UBERON label in my OLS4 query; returned hits were sub-nuclei such as UBERON:0002945 ventral posteromedial nucleus of thalamus and UBERON:0001900 ventral thalamus — a curator will need to resolve the correct parent term**); spinal gray matter; cerebral cortex (UBERON:0000956); brainstem (UBERON:0002298); meninges (**use UBERON:0010743 meningeal cluster or UBERON:0000391 leptomeninx — neither "meninges" nor "leptomeninges" is the official label**); cerebrospinal fluid (UBERON:0001359).
- **Lateralization: bilateral and symmetric.** The MRI signature is *bilateral* substantia nigra T2 hyperintensity, and the EEG shows **generalized** slowing **"without focal activity"** (CDC) — i.e., a diffuse/symmetric rather than focal process. This bilateral-symmetric pattern is diagnostically useful in distinguishing SLE from herpes simplex encephalitis, which is characteristically focal and temporal. *Note: the primary imaging reports describe "isolated hyperintensity of the substantia nigra"; I did not retrieve an explicit laterality statement, so bilaterality is partly inferred from the generalized EEG pattern and the symmetric nature of nigral involvement in the autopsy series.*

---

## 8. Temporal Development

### Onset

- **Age of onset:** any age following exposure; clinically, **adult and geriatric predominant**. Median 57 years nationally (range 2–89) (PMID 30182919); median 65.5 (range 31–90) in California 2016–2020 (PMID 35939506); median 63 for SLEV neuroinvasive cases in Maricopa County 2015 (PMID 32251616). Not congenital; **no vertical-transmission syndrome was identified in the retrieved literature.**
- **Onset pattern: acute.** Incubation 4–14 days (CDC), then abrupt onset of fever, headache, vomiting, and malaise, with progression to neuroinvasive disease over days in the minority who develop it.

### Progression

- **Stages:** (i) *incubation*, 4–14 days, asymptomatic; (ii) *prodrome/febrile phase*, fever, headache, vomiting, malaise, myalgia — the terminal stage for most symptomatic patients; (iii) *neuroinvasive phase*, meningitis, encephalitis, meningoencephalitis, or AFP, with altered mental status, seizures, speech and movement abnormalities, cranial neuropathies, coma; (iv) *convalescence*, weeks to years; (v) *residual deficit* in a minority. **No formal staging system exists** — there is no AJCC/WHO-style classification for this disease, and the clinically operative classification is the binary **neuroinvasive vs. non-neuroinvasive** split used by the CSTE/CDC case definition.
- **Progression rate:** rapid during the acute phase (days). Hospital length of stay in modern neuroinvasive cases: **median 8 days (range 4–26)** (PMID 35939506).
- **Course pattern: monophasic and self-limited, not relapsing or progressive.** Encephalitis is not chronic or recurrent. **No evidence of viral persistence or of a chronic progressive form was retrieved.**
- **Duration:** acute illness days to weeks; convalescent symptoms **months to years**, with CDC stating most resolve in that window and 5–10% of neuroinvasive patients having longer persistence.

### Patterns

- **Remission:** spontaneous, via host immune clearance. **No treatment-induced remission exists**, because no specific antiviral therapy exists (CDC; see §12).
- **Critical periods — two, both narrow:**
  1. **The pre-neuroinvasive window.** The interferon pilot study was built on the premise that timing matters: the authors concluded that **early initiation** of IFN-α2b therapy may reduce the severity and duration of complications and that a randomized controlled trial was warranted (PMID 15319857). Persistent quadriplegia/quadriparesis/respiratory insufficiency was measured at weeks 1 and 2, implying the therapeutic window is the first days of illness. **This remains unproven — the trial was nonrandomized and no RCT has followed.**
  2. **The diagnostic serologic window.** The CSTE case definition notes IgM is generally first detectable **3 to 8 days after onset**, so a serum sample within 8 days may be negative and testing should be repeated on a convalescent sample. A single early negative serology does not exclude disease.
- **Seasonal/epidemic periodicity** functions as a population-level temporal pattern: late-summer peaks, multi-decade interepidemic intervals, and abrupt focal outbreaks (Arizona 2015) separated by years of near-absence.

---

## 9. Inheritance and Population

### Epidemiology

**Incidence (United States, reported disease).** From national surveillance 2003–2017: **"the national average annual incidence of reported neuroinvasive disease cases was 0.03 per million (range 0.003–0.15 cases per million)"** — i.e. **~0.003 per 100,000 per year** (PMID 30182919). Highest state averages: Arkansas 0.35, Arizona 0.32, Mississippi 0.29 per million. California 2016–2020 five-year cumulative incidence: **0.06 per 100,000** (PMID 35939506). The 2024 national figure for the single neuroinvasive case reported from Texas was **"<0.01 per 100,000 population"** (MMWR 2026;75(29):369–376).

**Case counts over time.** 2003–2017: **193 human cases**, 148 neuroinvasive, **median 10 cases per year, no large outbreaks** during the period; activity recorded in 198 counties across 33 states and DC, of which **94 (47%) reported SLEV activity only in nonhuman species** (PMID 30182919). Human cases were reported from 104 counties in 31 states and DC; 141 (73%) confirmed, 52 (27%) probable. For 2014–2016, 32 human cases; for 2004–2013, 92 (PMID 30457961). **2024: 2 cases nationally** — **"St. Louis encephalitis (2; <1%)"** of 1,955 arboviral cases, described as **"the lowest since 2013 and substantially lower than the 10-year median of 16.5 cases (IQI = 10–21)"**; both patients were men aged <60, onsets in August and November, one neuroinvasive (meningitis) case from Texas, one hospitalized, **both survived** (Mace KE, Jacobs D, Gould CV, Staples JE, Lyons SL. *West Nile Virus and Other Nationally Notifiable Arboviral Diseases — United States, 2024.* MMWR Morb Mortal Wkly Rep. 2026;75(29):369–376. **PMID 42531165**; PMCID PMC13422701; DOI 10.15585/mmwr.mm7529a1).

**For scale within 2024 US arboviral disease** (same source): WNV 1,808 (92%) with 173 deaths; Powassan 60 (3%, 9 deaths); La Crosse 37 (2%); Jamestown Canyon 27 (1%); EEE 19 (1%, 5 deaths); SLEV 2 (<1%). **St. Louis encephalitis is now a very rare reported disease in the US.** *(The source contains an internal discrepancy: abstract/results give 1,955 total while Table 1 gives N = 1,953, the table excluding 2 unspecified California serogroup cases.)*

**Prevalence.** **Not a meaningful parameter for this disease** and not reported by any source I retrieved. Acute self-limited infection has no standing prevalence; what exists instead is **seroprevalence**, which I did not retrieve for US populations in this session. **Record prevalence as not applicable rather than as unknown.**

**Historical epidemic burden** (for context — the disease was once far more consequential):
- **1932, Paris, Illinois: 38 human cases and 14 deaths** (PMID 30457961).
- **1933, St. Louis — the index epidemic: "A 1933 SLE epidemic resulted in 1,095 clinical human cases and 201 deaths,"** with the estimated true number of infections **≈328,500** (PMID 30457961). This ~300:1 ratio of infections to clinical cases is the historical basis for the <1% clinical-attack-rate figure.
- Further outbreaks: 1937 St. Louis; 1954 Hidalgo County, TX; 1956 High Plains TX, Louisville, Cameron County; 1964 Houston; south Florida 1959, 1961, 1962, 1977, 1990; **1984 Los Angeles, 26 cases**; **Kern County, California, ~1989, 26 confirmed cases** (PMID 30457961).
- **1975 — the largest US epidemic: approximately 2,000 reported cases** (PMID 30182919).
- **1990 Florida — last major outbreak: >200 cases reported** (PMID 30182919).
- **2015 Maricopa County, Arizona: 23 confirmed cases including 1 death** (PMID 30457961); contemporaneous preliminary MMWR reporting gave 19 SLEV among 117 flavivirus cases statewide, with **45 (60%) of WNV and 18 (95%) of SLEV cases from Maricopa County**, median age 54 (range 21–89), 77 (66%) aged ≥50, 61 (52%) male, SLEV neuroinvasive in 17 (89%), 86 (74%) hospitalized overall, 5 (4%) deaths; baseline for comparison: **"During 2010–2014, 537 WNV disease cases and only one SLEV disease case were reported to the Arizona Department of Health Services"** (MMWR 2015;64(48):1349–50).
- **South America, Córdoba City, Argentina, 2005: "A total of 47 probable and confirmed human cases were reported. Of these, 45 patients were hospitalized; 9 died, 1 25 years of age and 8 >50 years of age"** (PMID 30457961). Later Argentine outbreaks: Paraná 2006, Buenos Aires 2010, San Juan 2011; Brazil, São José do Rio Preto 2006 — case counts not given in the source.

### For genetic etiology

**Entirely Not Applicable.** There is no inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effect, consanguinity role, or carrier frequency, because there is no causal germline variant. OMIM, ClinVar, GTR, ClinGen, gnomAD: no relevant entries. **These fields should be left empty or explicitly marked N/A — not populated with multifactorial placeholders.**

### Population demographics

- **Sex ratio:** male excess of roughly 1.2–2.0:1. 55% male nationally (107/193) (PMID 30182919); 67% male in California (16/24) (PMID 35939506); 52% male in the Arizona 2015 flavivirus cohort; both 2024 cases were men. **Whether this reflects exposure or susceptibility is not established in any source I retrieved.**
- **Age distribution:** strongly skewed older. 84% of national cases aged ≥40; median 57; case fatality rising with age and concentrated above 45.
- **Race/ethnicity (national series, Table 1):** White 126 (65%), Black 22 (11%), unknown 45 (23%); non-Hispanic 110 (57%), Hispanic 18 (9%), unknown 65 (34%) (PMID 30182919). **The source text makes no further statement on race or ethnicity, and the ~23–34% unknown fraction makes these data unsuitable for inferring differential risk.** Do not enter these as risk findings.
- **Geographic distribution — United States:** 5 states accounted for almost 70% of 2003–2017 cases: **Arizona 42 (22%), Texas 38 (20%), Louisiana 19 (10%), Mississippi 17 (9%), Arkansas 15 (8%)**; 11 cases (6%) were acquired out of state (PMID 30182919). California 2016–2020 counties: Fresno 7, Kern 4, Stanislaus 4, Imperial 2, Los Angeles 2, Butte 1, Madera 1, Sacramento 1, San Joaquin 1, Ventura 1 (PMID 35939506).
- **Geographic distribution — hemispheric:** range extends from Canada to Argentina, but human cases have almost exclusively occurred in the United States (CDC), with the notable modern exception of Argentine and Brazilian outbreaks since 2002–2005 (PMID 30457961). Additional South American human detections include a case in Peru (*St. Louis Encephalitis Virus Infection in Woman, Peru*, PMCID PMC3966368 — **title only; abstract not retrieved**) and the first Argentine case in seventeen years (PMCID PMC2901953 — **title only**).
- **Geographic distribution of specific viral genotypes** (the analogue of "variant distribution" for an infectious disease): genotypes I and II prevalent in the US; III in southern South America and, since 2014–2015, the southwestern US; IV Colombia/Panama; V widely distributed in South America; VI Panama; VII Argentina; VIII Brazilian Amazon only (PMID 30457961). Within Texas 2009–2024, **genotype II is confined to Gulf Coast counties and genotype III occurs in north and west Texas** (PMID 41986946).
- **Nonhuman surveillance reveals wider true distribution than human cases:** 47% of SLEV-active counties had nonhuman detections only, with animal/vector data indicating broader activity in California, Nevada, and Florida than human data alone suggested (PMID 30182919). California 2015–2020: **244,919 mosquito pools tested from 40 counties, 1,650 positive pools from 16 counties**, statewide minimum infection rate rising from 0.1 per 1,000 (2015) to 0.4 (2020), with 1,085 (66%) of positive pools from the southern Central Valley and 476 (29%) from Riverside; **58,648 sentinel chickens screened, 26 (<1%) SLEV-positive from 4 counties** (PMID 35939506). *(That paper contains an internal inconsistency: the Discussion says 17 (29%) of California's 58 counties had activity, the Conclusions say 18 — both verbatim.)*

---

## 10. Diagnostics

### Clinical tests

**Laboratory tests — serology is the mainstay.** CDC: **"Serologic testing remains the primary method for diagnosing St. Louis encephalitis."** The recommended first step: **"Patients with suspected St. Louis encephalitis should first be tested for St. Louis encephalitis virus-specific immunoglobulin (Ig) M antibodies in serum and/or cerebrospinal fluid (CSF)."** Initial testing uses **"IgM capture enzyme-linked immunosorbent assay (ELISA) or by indirect immunofluorescence assay (IFA)"** — note CDC's current page does **not** use the term "MAC-ELISA". Confirmation is mandatory: **"Positive IgM results should be confirmed by neutralizing antibody testing at a state public health laboratory or CDC,"** specifically by **"neutralizing antibody testing (plaque-reduction neutralization test) of serum or CSF specimens"** — CDC does not use the acronym "PRNT" on the page ([CDC Clinical Testing and Diagnosis](https://www.cdc.gov/sle/hcp/diagnosis-testing/index.html); published May 15, 2024, updated November 19, 2025, reviewed October 22, 2026).

**The cross-reactivity problem is the central diagnostic challenge.** CDC: **"Because of potential cross-reactivity to other flavivirus infections (e.g., West Nile virus, Powassan virus) or non-specific reactivity, a positive St. Louis encephalitis virus IgM antibody test result should be confirmed by neutralizing antibody testing."** The magnitude is real: **58% of California SLEV cases had cross-reactive flavivirus neutralizing antibodies to WNV** (PMID 35939506). In Arizona 2015, 22 of 82 identified flavivirus cases could not be assigned to a virus at all (PMID 32251616), and the MMWR warned that **"Because of the similarity in clinical presentation... SLEV disease cases could be incorrectly diagnosed as WNV disease cases,"** citing cross-reactivity and the lack of a commercial SLEV test. CDC's diagnosis page cites work on IgM ELISA ratios for discriminating the two during those concurrent outbreaks (Curren EJ et al., Vector Borne Zoonotic Dis 2020).

**Molecular testing — a targeted, not routine, tool.** CDC: **"Molecular testing can be considered in patients with immunocompromising conditions,"** because **"For immunocompromised patients, molecular testing (e.g., reverse transcription-polymerase chain reaction [RT-PCR]) might be more sensitive than serologic testing."** RT-PCR and viral culture **"can be performed on serum, CSF, and tissue specimens that are collected early in the course of illness."** Critically: **"Negative results of viral culture, RT-PCR, and IHC do not rule out St. Louis encephalitis virus infection."** Virus isolation is impractical — SLEV **"is difficult to isolate from clinical samples, and almost all isolates have come from brain tissue or CSF."** Consistent with this, in the Ohio 1975 series virus and viral antigen were not detected in patients (PMID 443951).

**Biomarkers.** There is **no FDA-cleared or disease-specific prognostic biomarker.** The diagnostic "biomarker" is SLEV-specific IgM plus neutralizing antibody. **No FDA Biomarker/BEST-listed marker exists for this disease.** CSF chemistry (LOINC-codable): WBC with differential (lymphocyte-predominant pleocytosis; CSTE threshold >5 cells/mm³), total protein (elevated in half to two-thirds), glucose (expected normal — not retrieved from a primary source, flagged). Serum sodium for SIADH. Creatine kinase where rhabdomyolysis is suspected.

**Imaging.** CDC: **"Computed tomography (CT) brain scans are usually normal."** MRI is the informative modality and can show a near-pathognomonic pattern: **isolated T2 hyperintensity of the substantia nigra** (PMID 10472986), and **substantia nigra edema in 2 of 6 patients imaged** in the Dallas series (PMID 10634457). A curator should note that this finding is based on very small numbers (4 patients total across two reports) and is **suggestive, not diagnostic**. RadLex/Radiopaedia identifiers: not retrieved.

**Electrophysiology.** EEG is useful. CDC: **"electroencephalographic (EEG) results often show generalized slowing without focal activity."** In the Dallas series all 9 patients who had EEG showed abnormalities, including one with nonconvulsive status epilepticus (PMID 10634457). In the Ohio series, **the EEG was useful for both diagnosis and prognosis** (PMID 443951) — this is one of the few prognostic tools with primary support in this disease. EMG/nerve conduction would be indicated in AFP presentations (inferred; no SLEV series retrieved).

**Biopsy and pathology.** Brain biopsy is not part of routine diagnosis. **Immunohistochemistry (IHC) "can detect St. Louis encephalitis antigen in formalin-fixed tissue"** (CDC) — relevant to postmortem diagnosis. The reference neuropathology is the quantitative histologic and immunofluorescent study of ten 1975 Illinois autopsy cases across 17 CNS regions, with viral antigen in neuronal cell bodies (PMID 7016088).

**Functional tests** (pulmonary function, cardiac stress): not diagnostically relevant. Respiratory monitoring matters for *management* of neurogenic respiratory insufficiency, not diagnosis.

### Genetic testing

**Not applicable in its entirety.** There is no role for WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, or repeat-expansion testing in diagnosing St. Louis encephalitis. GTR lists no genetic test for this condition; GeneReviews has no chapter. **The only sequencing with a role is *viral* sequencing**, used for genotyping and outbreak attribution rather than patient diagnosis (e.g., 63 genomes from Texas mosquito pools and isolates, PMID 41986946; the >99% identity linking US and Córdoba strains, PMID 30457961).

### Omics-based diagnostics

**None available or in development, as far as the retrieved literature shows.** No RNA-seq, proteomic, metabolomic, epigenomic, or liquid-biopsy diagnostic exists for SLEV. (My omics search returned no SLEV study at all; see §6.)

### Clinical criteria

**The operative standardized criteria are the CSTE/CDC national surveillance case definition** — *Arboviral Diseases, Neuroinvasive and Non-neuroinvasive, 2015 Case Definition*, CSTE position statement **14-ID-04**, last reviewed April 16, 2021, under which St. Louis encephalitis virus disease is a listed subtype ([CDC NNDSS](https://ndc.services.cdc.gov/case-definitions/arboviral-diseases-neuroinvasive-and-non-neuroinvasive-2015/)). Retrieved content, paraphrased from that page:

**Clinical criteria —**
- *Neuroinvasive disease:* meningitis, encephalitis, acute flaccid paralysis, or other acute signs of central or peripheral neurologic dysfunction, **"as documented by a physician,"** AND absence of a more likely clinical explanation. Typical presentation: acute fever with headache, myalgia, stiff neck, altered mental status, seizures, limb weakness, or CSF pleocytosis.
- *Non-neuroinvasive disease:* fever (chills) reported by patient or provider, AND absence of neuroinvasive disease, AND absence of a more likely clinical explanation.
- Other compatible symptoms for either: headache, myalgia, rash, arthralgia, vertigo, vomiting, paresis, nuchal rigidity.

**Laboratory criteria (any one of) —** isolation of virus, or demonstration of viral antigen or nucleic acid, in tissue, blood, CSF or other body fluid; ≥4-fold change in virus-specific quantitative antibody titers in paired sera; virus-specific IgM in serum **with** confirmatory neutralizing antibodies in the same or a later specimen; virus-specific IgM in CSF or serum.

**Case classification —**
- *Probable neuroinvasive:* clinical neuroinvasive criteria + virus-specific IgM in CSF or serum, with no other testing.
- *Probable non-neuroinvasive:* clinical non-neuroinvasive criteria + virus-specific IgM in serum, with no other testing.
- *Confirmed neuroinvasive:* clinical criteria + any of — isolation/antigen/nucleic acid detection in tissue, blood, CSF or other fluid; ≥4-fold paired-sera titer rise; IgM in serum with confirmatory neutralizing antibodies; **or** virus-specific IgM in CSF, with or without pleocytosis, **and** a negative result for other arboviral CSF IgM for viruses endemic to the exposure region.
- *Confirmed non-neuroinvasive:* clinical criteria + isolation/antigen/nucleic acid detection in tissue, blood or other fluid **excluding CSF**; or ≥4-fold paired-sera titer rise; or IgM in serum with confirmatory neutralizing antibodies.

The page carries no separate "suspect" category and no explicit "not a case" rule. It also notes serologic cross-reactivity among flaviviruses including St. Louis encephalitis may require testing for more than one virus; that IgM is generally first detectable **3 to 8 days after onset**, so a sample within 8 days may be falsely negative and convalescent testing is indicated; and that **IgM can persist for months or longer** — a crucial caveat, since persisting IgM can reflect past rather than current infection.

There is **no DSM/ICD-11-based clinical diagnostic criteria set** beyond the ICD code itself (A83.3), and **no specialty-society guideline specific to SLE** was retrieved.

**Differential diagnosis.** CDC advises considering **herpes simplex viruses, enteroviruses, West Nile virus, eastern equine encephalitis virus, La Crosse virus, and Powassan virus.** Distinguishing features: **HSV encephalitis** is focal and temporal-lobe predominant on MRI/EEG and is treatable with aciclovir — the one differential that must be excluded urgently and empirically; SLE shows generalized EEG slowing without focal activity. **West Nile virus** is the hardest to separate and often cannot be: **"no specific clinical features were identified that could differentiate between WNV and SLEV neuroinvasive cases"** (PMID 32251616). The only hints are that SLEV patients were older (median 63 vs 52) and rash was less common (7% vs 33%, **"not statistically significant (p = 0.11)"**) — neither is decisive. **La Crosse virus** is predominantly pediatric (35 of 37 US 2024 cases were children under 18; MMWR 2026;75(29)) whereas SLE is adult/geriatric. **EEE** carries much higher mortality (5/19 deaths, CFR 26% in 2024) than SLE. **Powassan** is tick-borne with a distinct exposure history. Add to CDC's list: bacterial meningitis (neutrophilic CSF, positive culture), tuberculous and fungal meningitis, autoimmune/paraneoplastic encephalitis, and — given the imaging signature — other causes of bilateral substantia nigra T2 signal change.

### Screening

- **No screening of asymptomatic individuals is recommended or performed.** Newborn screening, carrier screening, and cascade screening are all **not applicable** (no heritable component).
- **Blood-donor screening: not performed.** Donors are not screened for SLEV in the United States (PMID 28905395) — a residual, quantitatively unassessed transfusion risk.
- **Population-level screening is of vectors and sentinel animals, not people:** mosquito-pool RT-PCR and sentinel chicken serology, used to trigger vector-control responses (PMID 35939506; MMWR 2015;64(48):1349–50). This is the operationally important "screening" for this disease.

---

## 11. Outcome / Prognosis

### Survival and mortality

**Case fatality — note the substantial discrepancy between sources, which a knowledge base must represent rather than average.**

- **CDC: "Approximately 5–20% of St. Louis encephalitis cases are fatal,"** with **risk of fatal disease increasing with age.** (An older CDC page gave 5–15%; the 5–20% figure is the current one.)
- **National surveillance 2003–2017: "The case fatality rate was 6% (11/193),"** and **"Overall, 11 (6%) cases died; all deaths were among patients aged > 45 years with neuroinvasive disease."** Age-stratified, CFR was highest at ≥70 years: **5/41 (12%)** (PMID 30182919).
- **California 2016–2020: "There were 24 reported human infections of SLEV in 10 California counties, including two fatalities (case fatality rate: 8%)"** (PMID 35939506).
- **Arizona 2015: 23 confirmed cases including 1 death** (~4%) (PMID 30457961).
- **Córdoba, Argentina 2005: 9 deaths among 47 probable and confirmed cases (~19%)** — at the top of CDC's range — with 8 of the 9 decedents aged >50 (PMID 30457961).
- **US 2024: 2 cases, 0 deaths** — "both survived" (MMWR 2026;75(29)).

**Reconciliation for curation:** CDC's 5–20% is best read as the historical range for *encephalitis* cases, while 6–8% is the modern CFR across *all reported cases* (which include non-neuroinvasive disease and better-ascertained mild cases). The denominator differs. For comparison, in US 2024 overall arboviral surveillance, 189 (10%) of 1,955 cases died, with WNV at 9.6% and EEE at 26%.

- **Life expectancy:** not reduced in survivors as a disease property; this is an acute illness, not a chronic one. **No study of long-term survival after SLE was retrieved.**
- **Disease-specific mortality / national mortality databases:** deaths are captured through ArboNET; CDC WONDER-level analysis was not retrieved. With 0–11 deaths per 15-year period nationally, SLE is a negligible contributor to US mortality statistics.

### Morbidity and function

- **CDC on sequelae: "One-third to half of patients with St. Louis encephalitis can experience ongoing symptoms such as lethargy, irritability, tremors, memory loss, or headaches, but most symptoms resolve within months to years"**; and **"5–10% of patients with neuroinvasive disease might have symptoms that persist for longer, including gait and speech disturbances, tremors, or psychological/behavioral problems."**
- A counterpoint from the primary literature: in the Ohio 1975 series of 16 cases, **severe neurologic sequelae were infrequent** (PMID 443951). The tension between "one-third to half have ongoing symptoms" and "severe sequelae infrequent" is resolved by severity grading — common mild/moderate persistent symptoms, uncommon severe disability.
- **Acute morbidity is substantial where neuroinvasion occurs:** **"One hundred eleven (58%) cases were hospitalized"** nationally, rising to **95/102 (93%) of neuroinvasive** cases versus 16/34 (47%) of non-neuroinvasive (PMID 30182919). In California, all 21 neuroinvasive patients were hospitalized, median stay 8 days (range 4–26) (PMID 35939506).
- **Disability outcomes:** the most severe functional endpoints documented are **quadriplegia, quadriparesis, and respiratory insufficiency**, which were the primary outcomes of the interferon trial — present after week 1 in **11 of 17** untreated and after week 2 in **5 of 17** untreated patients (PMID 15319857). That untreated-arm trajectory is itself the best available natural-history datum on severe acute disability: roughly two-thirds of that severely affected cohort had such deficits at week 1, falling to under a third by week 2, indicating substantial spontaneous recovery.
- **Quality of life measures: none.** No EQ-5D, SF-36, PROMIS, or disease-specific instrument has been applied. **ICF-based disability data: none retrieved.** This should be recorded as an explicit gap.
- **GBD:** St. Louis encephalitis is not separately enumerated in any GBD output I retrieved.

### Disease course and complications

Documented complications: encephalitis with seizures and coma; **SIADH with hyponatremia (6 of 16 patients; PMID 443951)**, usually mild and fluid-restriction-responsive; acute flaccid paralysis (3% of national cases); neurogenic respiratory insufficiency requiring ventilation; **rhabdomyolysis (2 California patients)**; **sepsis-like presentation (5/24, 21%, California)**; nonconvulsive status epilepticus (PMID 10634457); and the complications of prolonged hospitalization and immobility (inferred, not retrieved).

**Recovery potential:** good for non-neuroinvasive and meningitic disease; variable for encephalitis; **recovery is spontaneous, since no treatment alters viral course.** Most persistent symptoms resolve over months to years (CDC).

### Prognostic factors

- **Age — the dominant, best-replicated prognostic factor.** All 11 national deaths were in patients >45 with neuroinvasive disease; CFR 12% at ≥70 (PMID 30182919). CDC: risk of fatal disease increases with age.
- **Neuroinvasive vs non-neuroinvasive classification** — all deaths occurred in the neuroinvasive group (PMID 30182919).
- **Encephalitis vs meningitis phenotype** — encephalitis is the severity-defining syndrome (60% of national cases).
- **Comorbidity and immunocompromise** — 67% comorbidity and 25% immunocompromise among comorbid patients in the modern California cohort (PMID 35939506); 18% HIV co-infection in the Dallas series (PMID 10634457). *Association with outcome was not statistically quantified in these series — treat as a plausible, not demonstrated, prognostic factor.*
- **EEG** — described as useful for **prognosis** as well as diagnosis (PMID 443951). This is the only instrumental prognostic tool with primary support.
- **Viral genotype/strain** — a strong prognostic determinant in animals (three distinct virulence groups across 67 strains; PMID 6254384) but **not shown to predict human outcome.**
- **Prognostic biomarkers: none established.** No molecular marker predicts course.

---

## 12. Treatment

### The central fact

**There is no specific antiviral therapy and no licensed vaccine.** CDC states it in several places: **"No medicines are available to treat St. Louis encephalitis. Antibiotics do not treat viruses"** and **"No vaccines or medicines are available to prevent St. Louis encephalitis"** ([CDC About](https://www.cdc.gov/sle/about/index.html); updated and reviewed June 23, 2026). **All management is supportive.** NCIT:C15747 Supportive Care.

### Pharmacotherapy

**No drug is approved or recommended for SLEV.** Symptomatic agents only, per CDC: rest, fluids, and over-the-counter pain medication for milder illness; **"In severe cases, patients often need to be hospitalized to receive supportive treatment, such as intravenous fluids, pain medication, and nursing care."**

Symptomatic/supportive agents and their ontology terms:
- Antipyretic/analgesic — **NCIT:C2356** Analgesic and Antipyretic; **NCIT:C198** Acetaminophen; **CHEBI:46195** paracetamol (official ChEBI label; "acetaminophen" is an exact synonym).
- Analgesia generally — **NCIT:C15180** Pain Therapy (note: "analgesic therapy" is not an NCIT label).
- Anticonvulsants for seizures — **NCIT:C264** Anticonvulsant Agent. *No SLEV-specific anticonvulsant evidence or agent preference was retrieved.*
- Fluid management — **NCIT:C116537** Fluid Therapy (note: "intravenous fluid therapy" is not an NCIT label). For SIADH, **fluid restriction** is the management described in the SLE literature, and secondary review material indicates most patients respond to fluid restriction alone; **"fluid restriction" has NO usable NCIT intervention term** (the only OLS4 match was a questionnaire item, NCIT:C193355) — a curation gap.
- Osmotherapy for raised intracranial pressure — **NCIT:C625** / **CHEBI:29864** Mannitol (or CHEBI:16899 D-mannitol). **No SLEV-specific evidence; included as standard encephalitis care, inferred.**
- Corticosteroids — **no SLEV evidence retrieved, and no recommendation found.** NCIT has no generic "corticosteroid therapy" term; route-specific terms exist (NCIT:C122080 Systemic Corticosteroid Therapy; NCIT:C121366; NCIT:C122078; NCIT:C121367). **NCIT:C422** / **CHEBI:41879** Dexamethasone. **Do not record steroids as indicated.**
- **Empiric aciclovir** pending exclusion of HSV encephalitis is standard practice in undifferentiated encephalitis; **I did not retrieve an SLE-specific source for this**, so it is flagged as inferred clinical context, not a sourced SLE recommendation.

**Pharmacogenomics: not applicable.** PharmGKB/CPIC/FDA PGx table contain nothing relevant, since there is no disease-specific drug.

### Advanced therapeutics

- **Interferon-α2b — the only candidate specific therapy ever studied in SLE patients, and it remains unproven.** Rahal JJ, Anderson J, Rosenberg C, Reagan T, Thompson LL. *Effect of interferon-alpha2b therapy on St. Louis viral meningoencephalitis: clinical and laboratory results of a pilot study.* J Infect Dis. 2004 Sep;190(6):1084–1087. **PMID 15319857**; DOI 10.1086/423325. Design: **nonrandomized preliminary trial**, 15 patients treated with IFN-α2b versus **17 untreated patients admitted to the same hospital**. Outcome — persistence of quadriplegia, quadriparesis, or respiratory insufficiency: **after week 1, 11 of 17 untreated vs 2 of 15 treated; after week 2, 5 of 17 untreated vs 1 of 15 treated.** Toxicity: **transient neutropenia and/or mild hepatitis in 11 treated patients.** The authors concluded early initiation may reduce severity and duration of complications and that **a randomized controlled trial was warranted.** **No such RCT has been conducted in the 20+ years since, as far as my searches show.** A CDC review of the analogous WNV literature notes that such open-label studies did not control for initial differences between groups. **Curation guidance: record as experimental, not standard of care; the apparent effect size is large but the design cannot exclude selection bias, and 11/15 treated patients had drug toxicity.** NCIT:C1953 Recombinant Interferon Alfa-2b ("interferon alfa-2b" is an exact synonym).
- **Convalescent plasma / passive antibody — preclinical only, and explicitly incomplete.** WNV convalescent plasma cross-protects against SLEV in mice: human and mouse WNV convalescent samples cross-neutralized SLEV in vitro, and **"Mouse WNV convalescent serum significantly reduced SLEV titers in the brain and showed a trend towards resulting in less inflammation in the brain,"** but **"protection was incomplete"** (PMID 40273513). **Not a human therapy; no trial.** NCIT:C121331 Intravenous Immunoglobulin Therapy (nearest term for passive-antibody intervention).
- **Gene therapy, cell therapy, RNA-based therapy, targeted therapy, checkpoint immunotherapy: all Not Applicable.** None exists, none is in development per my searches, and none is mechanistically appropriate for an acute viral encephalitis.
- **Ribavirin** (CHEBI:63580) — **no SLEV evidence retrieved; do not record as a treatment.** Included only because it appears in generic antiviral lists.

### Surgical and interventional

**No surgical treatment.** The only procedures are diagnostic (lumbar puncture) and supportive (intubation/mechanical ventilation — **NCIT:C70909** Mechanical Ventilation; ICU care for raised intracranial pressure, airway protection in coma, and neurogenic respiratory failure). Decompressive procedures are not described for this disease in the retrieved literature.

### Supportive and rehabilitative

- **Supportive care (NCIT:C15747):** intravenous fluids, analgesia, nursing care (CDC); seizure control; management of SIADH by fluid restriction; monitoring for respiratory compromise.
- **Rehabilitation (NCIT:C15315 Rehabilitation; "rehabilitation therapy" is an exact synonym):** given sequelae of gait and speech disturbance, tremor, and quadriparesis, physical therapy (**NCIT:C15302**), occupational therapy (**NCIT:C121351**), and speech-language therapy (**NCIT:C159273** Speech Language Therapy — note "speech therapy" is not the official label) are clinically indicated. **I retrieved no SLE-specific rehabilitation study or guideline** — these are inferred from the documented deficit profile, and should be marked as such.

### Experimental treatments

**No registered interventional clinical trial for St. Louis encephalitis treatment was identified in this session** (I did not query ClinicalTrials.gov directly and so cannot assert a null result with full confidence — **this is a specific, easily closed gap: a ClinicalTrials.gov condition search for "St. Louis encephalitis" should be run before finalizing**). No NCT identifiers are cited here because I retrieved none.

### Treatment outcomes and strategy

- **Treatment response rates:** not applicable for supportive care. The only comparative outcome data are the IFN-α2b pilot figures above.
- **Side effects/adverse events:** **transient neutropenia and/or mild hepatitis in 11 of 15 IFN-α2b-treated patients** (PMID 15319857) — a notable toxicity rate for an unproven therapy. No FAERS signal was retrieved (not applicable absent an approved drug).
- **Treatment algorithm** (synthesized from CDC guidance; no formal published algorithm exists): recognize compatible syndrome in a mosquito-season, endemic-area patient → lumbar puncture, CSF cell count/protein, neuroimaging, EEG → **empiric therapy for treatable mimics (HSV) while testing** → SLEV IgM in serum and/or CSF, with repeat convalescent serology if the first sample is within 8 days → confirm positive IgM by plaque-reduction neutralization at a state lab or CDC → consider RT-PCR if immunocompromised → **supportive care only**, with ICU support for airway/respiratory/seizure management, sodium monitoring and fluid restriction for SIADH → rehabilitation referral for residual deficits → **report to local public health authorities** (CDC: **"All cases should be reported to local public health authorities in a timely manner"**).
- **Combination and personalized/genotype-guided therapy:** **Not applicable.** No genotype-guided treatment exists for patient or virus.

---

## 13. Prevention

### Primary prevention

**Mosquito-bite avoidance is the entire primary-prevention strategy.** CDC: **"There are no vaccines or medicines to prevent St. Louis encephalitis"** and **"The best way to prevent infection is to protect yourself from mosquito bites."** Measures listed: use insect repellent; wear long-sleeved shirts and pants; treat clothing and gear; take steps to control mosquitoes indoors and outdoors. CDC emphasizes that **"Mosquitoes bite during the day and night"** — important because *Culex* activity is often described as crepuscular/nocturnal, and this wording argues against relying on time-of-day avoidance alone.

Repellent and treatment active ingredients with ChEBI terms: **CHEBI:7071** N,N-diethyl-m-toluamide (DEET); **CHEBI:750765** icaridin (official label; "Picaridin" is an exact synonym); **CHEBI:34911** permethrin (for clothing/gear treatment). *CDC's SLE prevention page names the measures generically and refers readers to its general mosquito-prevention page; the specific active ingredients above are standard CDC repellent guidance but I did not retrieve the ingredient list from an SLE-specific page — flag accordingly.*

### Immunization

**No vaccine exists for human use** (CDC, stated on both the About and Prevention pages). **No SLEV vaccine candidate in clinical development was identified in this session.**

A biologically important and potentially actionable observation: **heterologous flavivirus immunity is cross-protective in animal models** — prior WNV infection gave **"strong protection against SLEV genotype II and V infection"** in birds, with complete protection against secondary challenge in WNV-immune sparrows (PMID 39742522), and WNV convalescent plasma reduced SLEV brain titers in mice though protection was incomplete (PMID 40273513). **This is a vaccine-development rationale, not a prevention recommendation.** Do not record cross-protection as a clinical preventive measure.

### Secondary prevention (early detection)

- **No screening program for asymptomatic human infection exists, and none is indicated** given a <1% clinical attack rate and no treatment to offer.
- The functional secondary-prevention activity is **public-health surveillance that triggers vector control**: mosquito-pool RT-PCR and sentinel chicken serology. The scale is substantial — 244,919 mosquito pools and 58,648 sentinel chickens screened in California over 2015–2020 (PMID 35939506). Nonhuman surveillance detects activity that human case data miss entirely: 94 of 198 SLEV-active counties (47%) had **only** nonhuman detections (PMID 30182919). Retrospective testing of archived 2014 Phoenix mosquito pools found an SLEV isolate, showing the virus was present the summer before the 2015 outbreak (PMID 30457961) — a concrete demonstration that earlier vector surveillance could provide lead time.
- **Blood-safety gap:** donors are not screened for SLEV in the US (PMID 28905395). With a single documented probable transfusion transmission, no screening program is in place; **whether one is warranted has not been assessed in anything I retrieved.**

### Genetic screening and counseling

**Not applicable.** No carrier screening, no preimplantation genetic diagnosis, no prenatal testing, no cascade screening, and **no role for genetic counseling** — there is no heritable risk to counsel about. ACMG/ACOG/NSGC resources are not relevant. **These fields should be marked N/A, not left blank.**

### Risk stratification

Risk stratification is **ecological and demographic**, not genetic: identify (a) residents of and travelers to active transmission foci during the July–September window (75% of cases; PMID 30182919), prioritizing the high-incidence states (AZ, TX, LA, MS, AR) and areas with positive mosquito pools or sentinel seroconversions; and (b) **persons aged ≥50–60, and those with comorbidity or immunocompromise**, for intensified personal-protection messaging, since these are the groups in which infection translates into severe disease and death. No validated risk-prediction model or clinical calculator for this disease was retrieved.

### Behavioral interventions

Repellent use, protective clothing, limiting exposure during peak vector activity, and residential source reduction (eliminating standing water, maintaining screens). **No SLEV-specific behavioral-intervention trial was retrieved**; effectiveness is extrapolated from general mosquito-borne disease prevention.

### Public health and environmental interventions

- **Integrated vector management** — larviciding, adulticiding, source reduction — guided by mosquito infection rates. California tracked statewide minimum infection rates rising from 0.1 to 0.4 per 1,000 over 2015–2020 as a surveillance trigger metric (PMID 35939506).
- **Mandatory case reporting:** St. Louis encephalitis is a **nationally notifiable condition** (CDC Data and Maps), reported via ArboNET using the CSTE case definition.
- **Health education** targeting bite avoidance in high-incidence seasons and areas.
- **An important and underappreciated environmental finding:** land-use change may have *passively* suppressed transmission in California, where the shift **"from flood-irrigated row crops to vineyards and orchards"** under persistent drought **"may have decreased vector mosquito habitat"** (PMID 35939506). Conversely, the authors note that resources diverted to *Aedes aegypti* control after its 2013 California detection may have reduced *Culex* suppression — a reminder that vector-control prioritization has opportunity costs across diseases. The authors are explicit these are candidate explanations, not tested ones.
- **A cautionary note for prevention planning:** the apparent post-1999 decline of SLEV attributed to WNV competitive exclusion (PMID 30457961) is a *hypothesis*. If WNV-mediated suppression of SLEV in avian hosts were to weaken, or if genotype III continues to establish in the southwest, SLEV incidence could rise again — as it did in Arizona in 2015 after years of near-absence. Prevention infrastructure built only around WNV may under-detect SLEV, which is exactly what the 2015 MMWR warned about regarding misdiagnosis.

### Prophylaxis

**No pre- or post-exposure prophylaxis exists** — no drug, no immunoglobulin product, no vaccine.

---

## 14. Other Species / Natural Disease

### Taxonomy

**NCBI Taxon identifiers were NOT RETRIEVED** for SLEV or for any host or vector species, because the subagent assigned to that lookup was halted by a safety classifier and NCBI's own pages returned reCAPTCHA interstitials to automated fetching. **This affects: SLEV; *Culex tarsalis*; *Culex quinquefasciatus*; *Culex pipiens*; *Culex nigripalpus*; *Passer domesticus*; *Haemorhous mexicanus*; *Equus caballus*.** These must be filled by direct lookup. I will not guess them.

Species named in the retrieved literature as naturally infected or susceptible:

**Vectors (Diptera: Culicidae):** *Culex pipiens pipiens*, *Cx. pipiens quinquefasciatus*, *Cx. tarsalis*, *Cx. nigripalpus* (PMID 30457961); *Cx. stigmatosoma*, *Cx. erythrothorax* (PMID 35939506).

**Avian amplifying hosts:** house finch (*Haemorhous mexicanus*), house sparrow (*Passer domesticus*), American crow (*Corvus brachyrhynchos*), western scrub jay (*Aphelocoma californica*), mourning dove (*Zenaida macroura*), eared dove (*Zenaida auriculata*), picui ground-dove (*Columbina picui*), northern cardinal, blue jay, common grackle, song sparrow, white-crowned sparrow (PMID 30457961). **Domestic chickens** are used as sentinels and seroconvert (26 of 58,648 screened over 2015–2020 in California; PMID 35939506).

**Mammals:** **horses** — natural neurological disease documented (see below). **Rodents and carnivores** — SLEV strains have been isolated from them, and notably those isolates were **attenuated** in mice relative to bird-derived strains (PMID 6254384), suggesting these are incidental rather than amplifying hosts. Non-human primates (rhesus macaque) are susceptible experimentally (PMID 6254384).

### Breed

**Not applicable.** No breed predisposition is reported for any species. **No VBO identifiers apply.** This is an exposure-driven infectious disease, not a breed-associated genetic condition.

### Gene (orthologous genes)

**Not applicable** — there is no human causal gene for which to find orthologs. **NCBI Gene IDs: none.** (The comparative-genetics question that *would* be meaningful — orthologs of host restriction factors — has not been studied for SLEV; see the *Oas1b* null result in §2.)

### Natural disease in other species

- **Horses — documented natural clinical neurological disease.** *Isolation of Saint Louis Encephalitis Virus from a Horse with Neurological Disease in Brazil* (PMCID **PMC3836713**) — **I retrieved this as a title-level record only; I did not retrieve its abstract, so I make no claim about the case details.** This is nonetheless important: it establishes that SLEV, like WNV, can cause clinical encephalitis in equids, not only subclinical infection.
- **Equids — silent circulation.** *Silent Circulation of the Saint Louis Encephalitis Virus among Humans and Equids, Southeast Brazil* (PMCID **PMC6893452**) — again **title-level retrieval only**; seroprevalence figures not retrieved. The title itself conveys the key concept: substantial unrecognized circulation in both humans and horses.
- **Wildlife, Amazon region:** in a 2023–2024 survey of neurotropic arboviruses in wild and domestic animals, **one SLEV-positive nervous-tissue sample from Amazonas** had too low a viral load for isolation or sequencing; the species was not specified as equine (Hayashi DJ, Nunes BTD, Silva SPD, et al. Mem Inst Oswaldo Cruz. 2026;121:e250013. **PMID 41849539**; PMCID PMC12991413; DOI 10.1590/0074-02760250013).
- **Veterinary relevance.** SLEV is included as a target in diagnostic workups for equine neurological disease: an experimental multiplex PCR/RT-PCR for the main viruses associated with equine neurological disease includes SLEV, although the paper states **SLEV detection is based on primer design and sequence conservation, not experimental testing**, with experimental evaluation performed using Rocio virus (Scherer SO, Silva Júnior JVJ, Pedroso NH, et al. Braz J Microbiol. 2026;57(1):241. **PMID 42611357**; PMCID PMC13486407; DOI 10.1007/s42770-026-02065-w). **This is an important caveat: the assay's SLEV channel is unvalidated.** Overall, SLEV is a **minor veterinary pathogen** relative to WNV and EEE in horses, and its principal veterinary significance is as a differential diagnosis and as a sentinel signal of human risk.
- **OMIA:** not applicable (OMIA catalogs inherited animal disorders).

### Comparative biology

- **Comparative pathology.** The disease is clinically expressed as encephalitis in humans and horses, but as **asymptomatic amplifying viremia in birds** — the reservoir hosts tolerate infection, which is what makes the enzootic cycle sustainable. Rodent/carnivore isolates were attenuated in mice (PMID 6254384). Experimentally, mice and rhesus monkeys both show strain-dependent virulence, and in mice virulence correlated with viremia, extraneural replication and earlier neuroinvasion (PMID 6254384) — the same sequence inferred for human neuroinvasion.
- **A key avian host-pathogen interaction:** comparing Argentine epidemic and non-epidemic strains in house sparrows, **only sparrows infected with the epidemic strain reached viremia sufficient to infect *Culex* mosquitoes**, and the authors propose that antibody-dependent enhancement may increase avian amplification (PMID 21629729). This links viral genotype → avian viremia → vector infection → human epidemic risk, and is among the most mechanistically informative SLEV work in any species.
- **Evolutionary conservation of mechanism.** Conservation is evident at the *viral* level — SLEV shares with WNV, JEV, and USUV the flavivirus genome architecture, envelope-mediated entry, and the capacity for neuroinvasion — and this conservation is what underlies both serologic cross-reactivity (the central diagnostic problem; §10) and cross-protective immunity (§2, §13). Two retrieved records quantify that cross-reactivity directly: 15 JEV antigen-directed rabbit antisera showed that α-C antiserum **"cross-reacted strongly with WNV and MVEV but weakly with SLEV,"** while α-M, α-NS1, α-NS4A and α-NS4B C-terminal antisera did not react with SLEV (Yun SI, Lee YM. Viruses. 2026;18(8):873. **PMID 42655691**; DOI 10.3390/v18080873). HomoloGene/OrthoMCL/Alliance: not applicable.

### Transmission

- **Zoonotic potential: SLEV is a zoonosis in the ecological sense** — an animal-maintained virus that spills over to humans — but it is **not directly zoonotic**: there is no animal-to-human or human-to-human transmission. **Humans and horses are dead-end hosts** and do not transmit onward.
- **Cross-species susceptibility** is broad for infection (birds, horses, rodents, carnivores, primates, humans) but narrow for *competent amplification*, which is essentially restricted to birds. The one non-vector human transmission route documented is iatrogenic: blood transfusion (PMID 28905395).

---

## 15. Model Organisms

### Model types and specific systems

**Mouse (*Mus musculus*)** — the principal mammalian model, with two distinct historical uses:

1. **Strain-virulence phenotyping (classical).** The foundational study tested **67 SLEV strains** from North, Central, and South America in **21-day-old mice**, using the **intracerebral/intraperitoneal LD50 ratio** as the neuroinvasiveness metric, alongside rhesus monkey challenge. Strains fell into **three virulence groups**: eastern epidemic strains (from *Cx. pipiens*, *Cx. nigripalpus*) highly virulent for mice; many western *Cx. tarsalis* endemic strains attenuated; **"Virus strains isolated from birds (the usual host for SLE virus) were highly virulent"**; rodent- and carnivore-derived strains attenuated; human isolates varied. Virulence correlated with viremia, extraneural replication, and earlier neuroinvasion (PMID 6254384). *The IC/IP LD50 ratio remains the cleanest available operational definition of SLEV neuroinvasiveness.*
2. **Modern host-genetic-background models.** **Collaborative Cross (CC) recombinant intercross mice** have been used to compare five contemporary genotype III California strains against a 2003 genotype V strain; **"murine SLEV RNA levels in blood were comparable across strains,"** though genotype III strains peaked later, and **"Sequencing identified no shared amino acid substitutions associated with vector infection phenotypes"** (PMID 42782154). Note that the CC platform's value for flavivirus neuropathogenesis was established with a related virus: host genetic factors restrict neuroinvasive flavivirus pathogenesis **independently of *Oas1b*** (PMID 37310228, using Powassan virus) — **this was not done with SLEV.**
3. **Passive-immunity/therapeutic models.** Mice receiving human or mouse WNV convalescent plasma were used to test cross-protection: SLEV brain titers were significantly reduced with mouse WNV convalescent serum, with a trend toward less brain inflammation, but **"protection was incomplete"** (PMID 40273513). **This is the closest thing to an SLEV neuroinvasion/therapeutic model in the current literature.**
4. **Reverse-genetics/structure-function (preprint only).** E-protein mutations H285R and H443R affected replication in mammalian and mosquito cells and **delayed death in mouse infection models** (bioRxiv, Europe PMC PPR1271768). **Unreviewed preprint — flag.**

**Non-human primate (rhesus macaque)** — used in the classical virulence work alongside mice (PMID 6254384). **No modern SLEV primate study was retrieved.**

**Avian models — arguably the most informative SLEV models, because they model the natural reservoir:**
- **House sparrow (*Passer domesticus*)**: a strain-comparison model in which **only epidemic-strain-infected sparrows achieved viremia sufficient to infect *Culex***, with ADE proposed as an amplification mechanism (PMID 21629729); and a model in which prior WNV immunity conferred **"strong protection against SLEV genotype II and V infection"** with complete protection on secondary challenge, where the authors explicitly **"established a house sparrow (Passer domesticus) model of infection for SLEV genotype III"** (PMID 39742522).

**Mosquito models (*Culex tarsalis*, *Culex quinquefasciatus*)** — colony mosquitoes used for vector-competence and transmission phenotyping; several genotype III strains **"infected and transmitted SLEV RNA more efficiently than the historical strain in both mosquito species"** (PMID 42782154).

**Cell culture / in vitro:** vertebrate (mammalian and duck) and mosquito cell lines, where **"Some genotype III strains produced higher titers than the historical genotype V strain in avian, but not mammalian or mosquito cells"** (PMID 42782154); BHK-21 for antigen preparation (PMID 42655691); Vero and SH-SY5Y neuroblastoma lines appear in related flavivirus work (PMID 41472308, for USUV — not SLEV). An insect-specific virus interference system has also been described (*Viral Interference between the Insect-Specific Virus Brejeira and the Saint Louis Encephalitis Virus In Vitro*, PMCID **PMC10893346** — **title-level retrieval only**).

**Hamster:** **No SLEV hamster model was found.** I searched Europe PMC specifically (`"St. Louis encephalitis virus" AND hamster`, hitCount 270) and **none of the returned records was an SLEV hamster study** — the hits concerned JEV, Negevirus, Entebbe bat virus, Eilat virus, and unrelated topics. This is worth recording, since hamsters are an established WNV neuroinvasion model; **the absence of an SLEV hamster model is a real gap**, not an artifact of my search framing.

**Zebrafish, *Drosophila*, *C. elegans*, yeast, organoids, iPSCs: no SLEV model found in any of these systems.** (Brain organoids appear in JEV work — PMID 43093831 — but not SLEV.)

### Genetic models

**No SLEV-specific knockout, knock-in, transgenic, conditional, or humanized mouse line was identified.** The genetic-model work is **host-background** (Collaborative Cross panels; *Oas1b*-null lines used with Powassan) rather than targeted single-gene manipulation for SLEV. **MGI, IMPC, KOMP, EuMMCR, IMSR: no SLEV-associated allele or line retrieved.** Reverse genetics on the *virus* side exists (the E-protein mutants in the preprint) but is nascent.

### Model characteristics

**Phenotype recapitulation — what the models do capture:**
- **Age-dependent and strain-dependent neuroinvasion** — the mouse IC/IP LD50 system captures the central determinant of human severity (whether virus reaches the CNS) and ranks strains in a way that correlates with their epidemiological origin (epidemic vs endemic), which is a genuine validation (PMID 6254384).
- **Lethal encephalitis and brain viral load** — mice support brain replication measurable as titer, with inflammation assessable histologically (PMID 40273513).
- **Reservoir amplification and transmission** — the sparrow and *Culex* models capture the ecological drivers of human epidemics, including the epidemic-vs-non-epidemic strain distinction (PMID 21629729) and vector competence differences (PMID 42782154).
- **Heterologous flavivirus cross-protection** — reproduced in both birds and mice (PMID 39742522; PMID 40273513).

**Model limitations — substantial, and these should be recorded explicitly:**
- **The signature human neuropathology has not been reproduced.** Selective substantia nigra involvement with dopaminergic neuron targeting — the distinguishing feature of human SLE (PMID 7016088; PMID 10472986) — is **not reported in any animal model I retrieved.** This is the single largest validity gap.
- **No model of the human age effect.** Human severity rises steeply with age (all deaths >45 years; CFR 12% at ≥70), but the classical mouse work used uniformly 21-day-old (juvenile) animals and modern work does not report aged-mouse comparisons. **The dominant human risk factor is unmodeled.**
- **No model of SIADH**, the characteristic endocrine complication (6/16 patients; PMID 443951).
- **No model of sequelae or convalescence** — the months-to-years persistent symptoms affecting a third to half of patients have no animal correlate studied.
- **Intracerebral inoculation bypasses the step of greatest interest** (BBB crossing), so LD50-ratio data measure neuroinvasiveness indirectly rather than illuminating the mechanism.
- **Mice are not natural hosts**; rodent-derived field isolates were attenuated (PMID 6254384), implying rodent infection is ecologically peripheral and raising questions about mouse relevance to the natural cycle.
- **Birds model transmission, not disease** — they are asymptomatic, so they cannot model encephalitis.
- **No human-cell or organoid neural model of SLEV infection was found.**

### Applications

Current models support: (1) viral genotype fitness and virulence comparison across vertebrate and invertebrate systems; (2) vector competence and transmission-risk assessment; (3) reservoir amplification dynamics and the epidemic-strain question; (4) cross-protective immunity and passive-antibody efficacy testing — the most directly translational application, relevant to vaccine rationale; (5) structure-function analysis of the envelope protein (preprint stage). They do **not** currently support: mechanistic study of neuroinvasion, regional CNS tropism, age-dependent susceptibility, sequelae, or therapeutic screening against CNS disease.

### Resources

**MGI, RGD, ZFIN, FlyBase, WormBase, SGD, IMSR, EMMA, MMRRC, ATCC, Cellosaurus, DepMap, GenomeRNAi, BioGRID ORCS: I retrieved no SLEV-specific entries from any of these, and no SLEV functional-genomics screen (CRISPR or RNAi) exists in the literature I searched.** Model resources for this disease are held as laboratory virus-strain collections and standard mouse/sparrow/*Culex* colonies rather than as catalogued, distributable disease models. **The Collaborative Cross resource is the most relevant catalogued platform** (used in PMID 42782154 and PMID 37310228).

---

## Summary of Evidence Gaps (for knowledge-base curation)

Recording these explicitly matters more than filling them with plausible content:

1. **Identifiers not retrieved** (retrieval halted by a safety classifier; NCBI blocked automated access): NCBI Taxon IDs for SLEV and all vector/host species; SLEV reference-genome accession and length; polyprotein length and cleavage map; UniProt accessions; PDB codes; current ICTV genus/species binomial; MeSH tree numbers. **All require direct manual lookup.**
2. **Ontology terms that do not exist and need requests or workarounds:** "Encephalitis" (no generic HPO term); "Meningoencephalitis" (HPO); "Altered mental status" (HPO); "Flaccid paralysis" (HPO); "thalamus" and "skin" (did not resolve to a general UBERON label in my query); "viral entry into host cell" (GO); "fluid restriction" (NCIT); generic "corticosteroid therapy" (NCIT); "interferon" (ChEBI).
3. **No human mechanistic data.** No study describes SLEV's path from bite to brain in humans. Steps 1–2 and 4 and 7 of the causal chain are genus-level extrapolation.
4. **No SLEV omics of any kind** — no transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or multi-omic dataset; no GEO/PRIDE/MetaboLights entry identified.
5. **No SLEV-specific interferon or innate-immunity study**, despite 399 nominal search hits.
6. **No human genetic susceptibility data** — no HLA study, no GWAS, no candidate-gene work.
7. **No validated QOL or disability measurement** — no EQ-5D, SF-36, PROMIS, or ICF data; no dedicated long-term outcome study.
8. **No randomized treatment trial ever conducted.** The 2004 interferon pilot called for one; none followed. **A ClinicalTrials.gov condition search should be run to confirm the null.**
9. **No SLEV host receptor identified.**
10. **The regional CNS lesion hierarchy (substantia nigra vs thalamus) is contested** between secondary accounts of Reyes 1981; the primary paper should be read in full to settle it.
11. **Unresolved source discrepancies to preserve rather than average:** case fatality 5–20% (CDC) vs 6% (national surveillance) vs 8% (California) vs ~19% (Córdoba) — different denominators; incubation 4–14 days (CDC) vs 5–15 days (2018 review); MMWR 2024 total 1,955 (text) vs 1,953 (Table 1); California counties with activity 17/29% (Discussion) vs 18 (Conclusions).
12. **Three records cited by title only** (abstracts not retrieved): PMID 23115296 (envelope trimer structure), PMC3836713 (horse isolation, Brazil), PMC6893452 (equid silent circulation). Do not quote these.
13. **Records flagged `[S]`/model-summarized by my retrieval agents** and needing verification before citation: PMID 42355501, PMID 38591880, PMID 38005878, PMID 41979927, PMID 41928396, PMID 41608126.

---

## Sources

- [CDC — Clinical Signs and Symptoms of St. Louis Encephalitis](https://www.cdc.gov/sle/hcp/clinical-signs/index.html)
- [CDC — About St. Louis Encephalitis](https://www.cdc.gov/sle/about/index.html)
- [CDC — St. Louis Encephalitis Data and Maps](https://www.cdc.gov/sle/data-maps/index.html)
- [CDC — Historic Data (2003–2025)](https://www.cdc.gov/sle/data-maps/historic-data.html)
- [CDC — Clinical Testing and Diagnosis for St. Louis Encephalitis](https://www.cdc.gov/sle/hcp/diagnosis-testing/index.html)
- [CDC — St. Louis Encephalitis Prevention](https://www.cdc.gov/sle/prevention/index.html)
- [CDC NNDSS — Arboviral Diseases, Neuroinvasive and Non-neuroinvasive, 2015 Case Definition (CSTE 14-ID-04)](https://ndc.services.cdc.gov/case-definitions/arboviral-diseases-neuroinvasive-and-non-neuroinvasive-2015/)
- [MMWR — West Nile Virus and Other Nationally Notifiable Arboviral Diseases, United States, 2024 (PMID 42531165)](https://www.cdc.gov/mmwr/volumes/75/wr/mm7529a1.htm)
- [MMWR — Notes from the Field: Concurrent Outbreaks of SLEV and WNV Disease, Arizona, 2015 (PMID 26656306)](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6448a5.htm)
- [Curren et al. 2018, Am J Trop Med Hyg (PMID 30182919)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6159600/)
- [Diaz et al. 2018, Emerg Infect Dis (PMID 30457961)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6256408/)
- [Danforth et al. 2022, PLoS Negl Trop Dis (PMID 35939506)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9387929/)
- [Venkat et al. 2020, Vector Borne Zoonotic Dis (PMID 32251616)](https://doi.org/10.1089/vbz.2019.2572)
- [Venkat et al. 2017, Transfusion (PMID 28905395)](https://pubmed.ncbi.nlm.nih.gov/28905395/)
- [Brinker et al. 1979, Arch Intern Med (PMID 443951)](https://pubmed.ncbi.nlm.nih.gov/443951/)
- [Reyes et al. 1981, Arch Neurol (PMID 7016088)](https://pubmed.ncbi.nlm.nih.gov/7016088/)
- [Wasay et al. 2000, Arch Neurol (PMID 10634457)](https://pubmed.ncbi.nlm.nih.gov/10634457/)
- [Cerna et al. 1999, AJNR (PMID 10472986)](https://www.ajnr.org/content/20/7/1281)
- [Monath & Tsai 1987, Am J Trop Med Hyg (PMID 3318523)](https://pubmed.ncbi.nlm.nih.gov/3318523/)
- [Monath et al. 1980, Am J Trop Med Hyg (PMID 6254384)](https://pubmed.ncbi.nlm.nih.gov/6254384/)
- [Rahal et al. 2004, J Infect Dis (PMID 15319857)](https://doi.org/10.1086/423325)
- [Diaz et al. 2011, PLoS Negl Trop Dis (PMID 21629729)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3101189/)
- [Bosco-Lauth et al. 2025, Am J Trop Med Hyg (PMID 39742522)](https://doi.org/10.4269/ajtmh.24-0363)
- [Hossain et al. 2025, Virology (PMID 40273513)](https://doi.org/10.1016/j.virol.2025.110555)
- [Flores Rodriguez et al. 2026, J Virol (PMID 42782154)](https://pubmed.ncbi.nlm.nih.gov/42782154/)
- [Kneubehl et al. 2026, Emerg Infect Dis (PMID 41986946)](https://doi.org/10.3201/eid3204.250934)
- [Jasperse et al. 2023, J Virol (PMID 37310228)](https://doi.org/10.1128/jvi.00715-23)
- [Slowikowski et al. 2025, Front Immunol (PMID 40918112)](https://doi.org/10.3389/fimmu.2025.1650903)
- [Cannac et al. 2026, J Virol (PMID 42240343)](https://doi.org/10.1128/jvi.00303-26)
- [Ni et al. 2026, Front Vet Sci (PMID 42846406)](https://doi.org/10.3389/fvets.2026.1939599)
- [Yun & Lee 2026, Viruses (PMID 42655691)](https://doi.org/10.3390/v18080873)
- [Scherer et al. 2026, Braz J Microbiol (PMID 42611357)](https://doi.org/10.1007/s42770-026-02065-w)
- [Hayashi et al. 2026, Mem Inst Oswaldo Cruz (PMID 41849539)](https://doi.org/10.1590/0074-02760250013)
- [Puig-Torrents & Díez 2024, Front Microbiol (PMID 38414768)](https://doi.org/10.3389/fmicb.2024.1330303)
- [Koblischke et al. 2020, Front Immunol (PMID 32038660)](https://doi.org/10.3389/fimmu.2020.00016)
- [MONDO:0005969 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0005969)
- [NLM MeSH descriptor lookup — D004674](https://id.nlm.nih.gov/mesh/lookup/descriptor?label=Encephalitis,%20St.%20Louis&match=exact)
- [EBI OLS4 (HPO, UBERON, CL, GO, NCIT, ChEBI term lookups)](https://www.ebi.ac.uk/ols4/)
- [Europe PMC REST API (abstract and bibliographic retrieval)](https://www.ebi.ac.uk/europepmc/webservices/rest/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 87 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 87 |
| On topic | 63 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38414768` (2 mentions) - Controlling arbovirus infection: high-throughput transcriptome and proteome insights.
  - shared terms: infection
- `DOI:10.3389/fmicb.2024.1330303` (3 mentions) - Controlling arbovirus infection: high-throughput transcriptome and proteome insights
  - shared terms: infection

Weighed against this report's own most characteristic terms: `slev`, `disease`, `encephalitis`, `louis`, `virus`, `human`, `infection`, `viral`, `clinical`, `patient`, `california`, `note`, `neuroinvasive`, `state`, `vector`, `flavivirus`, `host`, `wnv`, `mosquito`, `exist`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 124 |
| Resolved | 121 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 19 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:10845` (1 mention) - the report calls it "DOID"; DOID calls it **St. Louis encephalitis**
- `EFO:0007495` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_St. Louis encephalitis**
- `CL:0000540` (2 mentions) - the report calls it "Virus infects neurons", "Neurons"; CL calls it **neuron**
- `UBERON:0002038` (2 mentions) - the report calls it "Specific anatomical sites with human evidence:** substantia nigra"; UBERON calls it **substantia nigra**
- `GO:0006914` (1 mention) - the report calls it "demonstrated for JEV NS1′ via MIF, **not** SLEV"; GO calls it **autophagy**
- `GO:0030968` (2 mentions) - the report calls it "generic flavivirus biology, not SLEV-demonstrated"; GO calls it **endoplasmic reticulum unfolded protein response**
- `GO:0034599` (1 mention) - the report calls it "no SLEV evidence retrieved"; GO calls it **cellular response to oxidative stress**
- `UBERON:0000955` (1 mention) - the report calls it "Primary organ: brain"; UBERON calls it **brain**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:0007495` (obsolete_St. Louis encephalitis) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0005969`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000120` (1 mention) - the report calls it "Virus crosses the blood–brain barrier"; UBERON calls it **blood brain barrier**
- `CL:0000129` (2 mentions) - the report calls it "Microglia"; CL calls it **microglial cell**, and lists "microglia" among its other names
- `GO:0006915` (1 mention) - the report calls it "Cellular processes:** apoptosis"; GO calls it **apoptotic process**, and lists "activation of apoptosis" among its other names
- `UBERON:0002020` (1 mention) - the report calls it "Nervous tissue, gray matter"; UBERON calls it **gray matter**, and lists "neuronal grey matter" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000540` - called "Virus infects neurons", "Neurons"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `SCTID`, `Orphanet`.