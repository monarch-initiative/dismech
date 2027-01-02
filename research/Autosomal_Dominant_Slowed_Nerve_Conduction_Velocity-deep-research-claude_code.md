---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T02:37:16.986629'
end_time: '2027-01-01T02:43:38.309841'
duration_seconds: 381.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Slowed Nerve Conduction Velocity
  mondo_id: MONDO:0011998
  category: Mendelian
  causal_genes: ARHGEF10
  omim_id: OMIM:608236
  synonyms: slowed nerve conduction velocity, AD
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
  web_search_requests: 3
  num_turns: 11
  total_cost_usd: 1.1957475600000003
  session_id: b20b6e07-07ff-4ec2-b0b5-46ee4a7eee4a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 65
  retrieval_calls: 63
  assistant_text_blocks: 5
citation_count: 20
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 37
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 13
  labels_mismatched: 11
  mislabelled_terms:
  - term_id: HP:0001265
    reported_labels:
    - exact
    ontology_label: Hyporeflexia
  - term_id: GO:0022011
    reported_labels:
    - exact
    - myelination in peripheral nervous system
    ontology_label: myelination in peripheral nervous system
  - term_id: GO:0035023
    reported_labels:
    - exact
    - regulation of Rho protein signal transduction
    ontology_label: regulation of Rho protein signal transduction
  - term_id: GO:0051298
    reported_labels:
    - exact
    - centrosome duplication
    ontology_label: centrosome duplication
  - term_id: GO:0031032
    reported_labels:
    - exact
    - actomyosin structure organization
    ontology_label: actomyosin structure organization
  - term_id: CL:0000218
    reported_labels:
    - exact
    - myelinating Schwann cell
    ontology_label: myelinating Schwann cell
  - term_id: CL:0002573
    reported_labels:
    - exact
    - Schwann cell
    ontology_label: Schwann cell
  - term_id: UBERON:0001322
    reported_labels:
    - exact
    - sciatic nerve
    ontology_label: sciatic nerve
  - term_id: UBERON:0015488
    reported_labels:
    - exact
    - sural nerve
    ontology_label: sural nerve
  - term_id: UBERON:0000010
    reported_labels:
    - exact
    - peripheral nervous system
    ontology_label: peripheral nervous system
  - term_id: NCBITaxon:9615
    reported_labels:
    - exact synonyms "dog," "dogs
    ontology_label: Canis lupus familiaris
  not_configured: 9
  not_configured_terms:
  - EXT_ID:25275565
  - EXT_ID:26143528
  - HSA:9639
  - KO:K16727
  - EXT_ID:35260397
  - MGI:2444453
  - RGD:1565043
  - EXT_ID:25025039
  - ORPHA:140481
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Slowed Nerve Conduction Velocity
- **MONDO ID:** MONDO:0011998 (if available)
- **Causal gene(s):** ARHGEF10
- **OMIM:** OMIM:608236
- **Synonyms:** slowed nerve conduction velocity, AD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Slowed Nerve Conduction Velocity** covering all of the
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

## Report: Europe PMC and KEGG follow-up

Items 1–4 and 6 are retrieved. For item 2, the verbatim JSON covered only the first 40% of the response, and the rest was a model summary that I could not verify. I also read the last segment, which was also mostly a model summary. Quotes are kept under 125 characters because the sources are non-preapproved.

### 1. Verhoeven et al. 2003, Am J Hum Genet (resolved)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ARHGEF10%20AND%20PUB_YEAR:2003&resultType=core&format=json
- **Title:** "Slowed conduction and thin myelination of peripheral nerves associated with mutant rho Guanine-nucleotide exchange factor 10."
- **Authors:** Verhoeven K, De Jonghe P, Van de Putte T, Nelis E, Zwijsen A, Verpoorten N, De Vriendt E, Jacobs A, Van Gerwen V, Francis A, Ceuterick C, Huylebroeck D, Timmerman V
- **Journal:** Am J Hum Genet 2003 Oct;73(4):926-32
- **PMID:** 14508709 (PMCID PMC1180612). **DOI:** 10.1086/378159
- **Abstract (verbatim sentences from the JSON):**
  - "Slowed nerve-conduction velocities (NCVs) are a biological endophenotype in the majority of the hereditary motor and sensory neuropathies (HMSN)."
  - "we identified a family with autosomal dominant segregation of slowed NCVs without the clinical phenotype of HMSN."
  - "Peripheral-nerve biopsy showed predominantly thinly myelinated axons."
  - "We identified a locus at 8p23 and a Thr109Ile mutation in ARHGEF10, encoding a guanine-nucleotide exchange factor (GEF) for the Rho family of GTPase proteins (RhoGTPases)."
  - "Expression analysis of ARHGEF10, by use of its mouse orthologue Gef10, showed that it is highly expressed in the peripheral nervous system."
  - "Our data support a role for ARHGEF10 in developmental myelination of peripheral nerves."
- **Key data:** Thr109Ile in ARHGEF10. Autosomal dominant. Slowed NCVs, thinly myelinated axons on nerve biopsy. No numeric NCV values in the abstract. Mouse Gef10 is highly expressed in peripheral nerve. Cited 97 times per Europe PMC.
- This corrects my earlier report: the PMID is 14508709, not unknown.

### 2. Lu et al. 2018, Mol Autism, and other Arhgef10 knockout mouse papers
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Arhgef10%20knockout&resultType=core&format=json (hitCount 127; first 25 verbatim, plus summary)

**Lu DH et al. 2018, Mol Autism (the target paper)**
- **Title:** "Impairment of social behaviors in Arhgef10 knockout mice."
- **Authors:** Lu DH, Liao HM, Chen CH, Tu HJ, Liou HC, Gau SS, Fu WM
- **Journal:** Mol Autism 2018;9:11. **PMID:** 29456827 (PMCID PMC5810065). **DOI:** 10.1186/s13229-018-0197-5. Open access (CC BY).
- **Abstract (verbatim):**
  - "We generated Arhgef10 knockout mice as a model of ASD and characterized the social behavior and the biochemical changes in the brains of the knockout mice."
  - "Compared with their wild-type littermates, the Arhgef10-depleted mice showed social interaction impairment, hyperactivity, and decreased depression-like and anxiety-like behavior."
  - "Behavioral measures of learning in the Morris water maze were not affected by Arhgef10 deficiency."
  - "serotonin, norepinephrine, and dopamine were significantly increased in different brain regions of the Arhgef10 knockout mice."
  - "monoamine oxidase A (MAO-A) decreased in several brain regions."
  - Conclusion: "ARHGEF10 is a candidate risk gene for ASD."
- **Peripheral nerve or myelination:** Nothing in the abstract. The study is about brain neurotransmitters and behavior. The full text was not read.

**Lu DH et al. 2017, J Thromb Haemost (a second Arhgef10 knockout mouse paper)**
- **Title:** "ARHGEF10 knockout inhibits platelet aggregation and protects mice from thrombus formation."
- **Authors:** Lu DH, Hsu CC, Huang SW, Tu HJ, Huang TF, Liou HC, Liao HM, Chen CH, Fu WM, Gau SS
- **Journal:** J Thromb Haemost 2017 Oct;15(10):2053-2064. **PMID:** 28799234. **DOI:** 10.1111/jth.13799. Subscription only.
- **Key data (verbatim sentences):** "ARHGEF10<sup>-/-</sup> mice had normal platelet counts, but showed altered aggregation in response to thrombin, collagen, ADP" (paraphrased in part). "ARHGEF10 knockout resulted in prolonged tail bleeding time and inhibited the stable thrombus formation induced by FeCl3 in the carotid artery."
- Phenotype: platelet dysfunction and protection from arterial thrombosis. No nerve data.

**Non-mouse Arhgef10 knockout paper in these results**
- Gualdino M et al. "Sex-specific control of locomotor behavior by neuronal Arhgef10 in aged Drosophila." Genetics 2026 (vol 234, iss 3, iyag237). PMID 42687754. DOI 10.1093/genetics/iyag237. Not open access. This is a Drosophila darhgef10 knockout, not a mouse. Abstract quote: "Loss of darhgef10 also caused sexually dimorphic neurodevelopmental and post-adult-onset behavioral effects."

**Unverified items from the model summary (not read verbatim):** the summary also mentions a 2024 Gene/CNS paper and a GPM6B knockout mouse paper (osteoarthritis, Arthritis Res Ther 2024, PMID not shown, DOI 10.1186/s13075-024-03430-6). Neither concerns Arhgef10. The final 56,410 characters of the response were not read.

### 3. Ekenstedt et al. 2014, PLoS Genet (full abstract)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25275565%20AND%20SRC:MED&resultType=core&format=json
- **Title:** "An ARHGEF10 deletion is highly associated with a juvenile-onset inherited polyneuropathy in Leonberger and Saint Bernard dogs."
- **Authors:** Ekenstedt KJ, Becker D, Minor KM, Shelton GD, Patterson EE, Bley T, Oevermann A, Bilzer T, Leeb T, Drögemüller C, Mickelson JR
- **Journal:** PLoS Genet 2014 Oct 2;10(10):e1004635. **PMID:** 25275565 (PMCID PMC4183422). **DOI:** 10.1371/journal.pgen.1004635. Open access (CC BY).
- **Abstract (verbatim sentences):**
  - "The Leonberger disorder is a severe, juvenile-onset, chronic, progressive, and mixed PN, characterized by exercise intolerance, gait abnormalities and muscle atrophy of the pelvic limbs."
  - "We mapped a PN locus in Leonbergers to a 250 kb region on canine chromosome 16 (Praw = 1.16×10-10, Pgenome, corrected = 0.006)."
  - "Within this interval is the ARHGEF10 gene ... implicated in human hypomyelination."
  - "ARHGEF10 sequencing identified a 10 bp deletion in affected dogs that removes four nucleotides from the 3'-end of exon 17 and six nucleotides from the 5'-end of intron 17 (c.1955_1958+6delCACGGTGAGC)."
  - "This eliminates the 3'-splice junction of exon 17."
  - "generates a premature stop codon predicted to truncate approximately 50% of the protein."
  - "Homozygosity for the deletion was highly associated with the severe juvenile-onset PN phenotype in both Leonberger and Saint Bernard dogs."
  - "This is the first documented severe polyneuropathy associated with a mutation in ARHGEF10 in any species."
- **Key data:** Clinical signs include inspiratory stridor and dyspnea, which the abstract also lists. The abstract gives no nerve conduction values, biopsy findings, or mouse data. Those are in the full text, which was not read.

### 4. Boora et al. 2015, J Neurol Sci (abstract)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26143528%20AND%20SRC:MED&resultType=core&format=json
- **Title:** "Association of the Charcot-Marie-Tooth disease gene ARHGEF10 with paclitaxel induced peripheral neuropathy in NCCTG N08CA (Alliance)."
- **Authors:** Boora GK, Kulkarni AA, Kanwar R, Beyerlein P, Qin R, Banck MS, Ruddy KJ, Pleticha J, Lynch CA, Behrens RJ, Züchner S, Loprinzi CL, Beutler AS
- **Journal:** J Neurol Sci 2015 Oct 15;357(1-2):35-40. **PMID:** 26143528 (PMCID PMC4575633). **DOI:** 10.1016/j.jns.2015.06.056.
- **Abstract (verbatim sentences):**
  - "In the present report, Alliance N08CA was chosen to attempt to replicate the above finding."
  - "N08CA enrolled patients receiving the neurotoxic chemotherapy agent paclitaxel."
  - Cohort: "n=138 eligible patients" were used for genetic analysis by TaqMan PCR.
  - "A significant association of ARHGEF10 with CIPN was found under the pre-specified primary endpoint, with a significance level of p=0.024."
  - "the strongest association of a single SNV was seen for rs9657362 (odds ratio=3.56, p=0.018)."
  - "a ROC area under the curve of 0.60 for N08CA and 0.66 for N08C1"
  - "validated the association of ARHGEF10 with CIPN."
- **Key data:** Three non-synonymous SNVs were tested (rs9657362, rs2294039, rs17683288). Replication study of a chemotherapy-induced neuropathy association. Not a germline CMT study.

### 5. KEGG DISEASE H02649
- URL read: https://www.kegg.jp/entry/H02649
- **Entry:** H02649 (Disease)
- **Name:** Autosomal dominant slowed nerve conduction velocity
- **Description:** The entry calls it "a rare hereditary neuropathy characterized by thin myelination of peripheral nerves," and says "Mutations in ARHGEF10 have been identified." ARHGEF10 is described as "a Rho GEF that is implicated in neural morphogenesis."
- **Category:** Nervous system disease
- **BRITE (ICD-11):** 08 Diseases of the nervous system > Disorders of nerve root, plexus or peripheral nerves > Hereditary neuropathy > 8C20 Hereditary motor and sensory neuropathy > H02649. ICD-11 code 8C20.Y.
- **Gene:** ARHGEF10 [HSA:9639] [KO:K16727]
- **Other DBs:** MeSH C564269; OMIM 608236
- **References:**
  - PMID 14508709: Verhoeven K et al. Title as above. Am J Hum Genet 73:926-32 (2003). DOI 10.1086/378159.
  - PMID 21719701: Chaya T et al. "Identification of a negative regulatory region for the exchange activity and characterization of T332I mutant of Rho guanine nucleotide exchange factor 10 (ARHGEF10)." J Biol Chem 286:29511-20 (2011). DOI 10.1074/jbc.M111.236810.

### 6. Europe PMC lite search: ARHGEF10 AND (myelin OR nerve conduction OR Charcot)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22ARHGEF10%22%20AND%20(myelin%20OR%20nerve%20conduction%20OR%20Charcot)&resultType=lite&format=json&pageSize=50
- hitCount 255. This response shows the first 50, with a cursor for more. The query is broad (OR terms), and most hits do not mention ARHGEF10 in the visible fields.

| # | PMID | Year | Journal | Title (abbreviated) |
|---|---|---|---|---|
| 1 | 41595476 | 2026 | Genes (Basel) | Hereditary Polyneuropathies in the Era of Precision Medicine |
| 2 | 42687754 | 2026 | Genetics | Sex-specific control of locomotor behavior by neuronal Arhgef10 in aged Drosophila (ARHGEF10-specific) |
| 3 | (preprint, no PMID) | 2025 | bioRxiv | Same Drosophila Arhgef10 study |
| 4 | 40588830 | 2025 | J Peripher Nerv Syst | Digenesis in CMT: combined MFN2 and GDAP1 mutations |
| 5 | 41282441 | 2025 | Neurol Genet | Search for additional pathogenic variants in PMP22-related neuropathies |
| 6 | 40134308 | 2025 | Ann Indian Acad Neurol | Distal motor neuropathy with C12orf65 mutation |
| 7 | 42185343 | 2026 | NPJ Parkinsons Dis | Multiparametric MRI in experimental Parkinsonism |
| 8 | 40753153 | 2025 | Nat Commun | Scn2a-linked myelination deficits in an ASD mouse model |
| 9 | 39352000 | 2024 | IUBMB Life | Novel HARS variant in CMT2W |
| 10 | 41338459 | 2026 | J Biol Chem | TRPV4 ankyrin repeat domain interactome |
| 11 | 39973457 | 2025 | J Neuromuscul Dis | Genetic landscape of CMT in Vietnam |
| 12 | 40622077 | 2025 | J Vet Intern Med | CNTNAP1 missense variant in Great Dane dogs |
| 13 | 41169655 | 2025 | Mol Syndromol | NGS in CMT patients; novel NDRG1 variant |
| 14 | 40033250 | 2025 | BMC Neurol | Mendelian randomization of plasma proteomics in ALS |
| 15 | 36790232 | 2023 | Rev Assoc Med Bras | Algorithmic molecular approach on hereditary neuropathies |
| 16 | (preprint, no PMID) | 2024 | Preprints.org | A Turing Machine for the Life Sciences (irrelevant) |
| 17 | 41086021 | 2025 | J Clin Invest | Biallelic ARHGAP19 variants cause motor-predominant neuropathy |
| 18 | 36260368 | 2023 | Eur J Neurol | MYO9B mutations in CMT2 and isolated optic atrophy |
| 19 | 40369172 | 2025 | J Cancer Res Clin Oncol | Genomic profiling of malignant peripheral nerve sheath tumors |
| 20 | 41064708 | 2025 | Eur J Case Rep Intern Med | Rare SETX variant in ALS |
| 21 | 34148957 | 2021 | Intern Med | CMT4H FGD4 homozygous siblings |
| 22 | 41180248 | 2025 | Case Rep Neurol Med | RYR1 mutation in motor neuron disease |
| 23 | 41192346 | 2025 | Eur J Neurosci | Amygdala myelination and thyroid gene expression (rodent social status) |
| 24 | 42494534 | 2026 | Front Pharmacol | Pharmacogenomic biomarkers for CIPN |
| 25 | 35260397 | 2022 | BMJ Case Rep | ARHGEF-10 gene mutation presenting as orbital inflammatory syndrome (ARHGEF10-specific) |
| 26 | 34803088 | 2022 | Intern Med | MFN2-related CMT with optic nerve atrophy |
| 27 | 38660521 | 2024 | Exp Ther Med | 5.72 Mb de novo deletion in 8p23.2-p23.3 (case report; ARHGEF10 not shown in fields) |
| 28 | 34121014 | 2021 | Intern Med | MFN2-related CMT with atypical ocular manifestations |
| 29 | 32122354 | 2020 | BMC Med Genet | Rare SEPT9 variant in autosomal dominant CMT |
| 30 | 42315917 | 2026 | Mol Psychiatry | Oligodendrocyte dysfunction in Alzheimer's disease |
| 31 | 36445400 | 2023 | Brain | Early onset hereditary neuronopathies, non-5q motor neuron disease |
| 32 | 39062924 | 2024 | Int J Mol Sci | Epigenome-wide study of depressive symptoms |
| 33 | 35360655 | 2022 | Front Pain Res | Biomarkers of CIPN |
| 34 | 30257968 | 2019 | J Neurol Neurosurg Psychiatry | Genetic profile of 1005 CMT patients in Japan |
| 35 | 42109723 | 2026 | Front Endocrinol | Endocrine-disrupting chemicals and zebrafish neurotoxicity |
| 36 | 33573605 | 2021 | BMC Neurol | SPG9A with ALDH18A1 mutation in CMT1A family |
| 37 | 33653949 | 2021 | PNAS | Myelin synthesis and actomyosin in CMT4B1 |
| 38 | 33261176 | 2020 | Genes (Basel) | CNTNAP1 missense variant in canine laryngeal paralysis |
| 39 | 34244926 | 2021 | Neurotherapeutics | Peripheral nerve development review |
| 40 | 32700628 | 2020 | Pharmacogenomics | CMT gene variation and paclitaxel neuropathy (see item 4) |
| 41 | 31772832 | 2019 | PeerJ | MTMR13 (SBF2) variant in miniature Schnauzers |
| 42 | 40863347 | 2025 | J Cardiovasc Dev Dis | Genetic architecture of ischemic stroke |
| 43 | 43099605 | 2026 | BMC Med Genomics | Long-read sequencing of autism genes |
| 44 | 28841859 | 2017 | BMC Genomics | GJA9 frameshift in Leonberger dogs (not ARHGEF10) |
| 45 | 37916792 | 2024 | J Comp Neurol | Astrocytes and myelin genes in the auditory brainstem |
| 46 | 33925474 | 2021 | Genes (Basel) | 8p23.2-pter microdeletions: seven new cases |
| 47 | 34193129 | 2021 | BMC Med Genomics | Novel homozygous mutations in Pakistani CMT families |
| 48 | 40142286 | 2025 | Medicina (Kaunas) | MicroRNA in overactive bladder (irrelevant) |
| 49 | 34354735 | 2021 | Front Genet | 67 Italian CMT patients |
| 50 | (preprint, no PMID) | 2025 | bioRxiv | Oligodendrocyte dysfunction in Alzheimer's disease (preprint) |

Notes on item 6:
- ARHGEF10-specific hits in this list: #2 (Drosophila), #25 (orbital inflammatory syndrome case), and the bioRxiv Drosophila preprint.
- Items #27 and #46 are 8p23 deletion case reports. The ARHGEF10 gene lies in this region, but the visible text does not say whether it is included in these deletions.
- The Leonberger GJA9 paper (#44) is not ARHGEF10. The Ekenstedt 2014 paper is not in the first 50 results.
- The remaining 205 hits were not read.

### Fetch issues
- No fetch failures in this batch. All six URLs returned HTTP 200.
- Item 2: the verbatim JSON covered about 40% of the response. The middle part was summarized. The final 56,410 characters were not read. A second read at offset 139875 returned mostly unrelated records and another summary.

Core papers found: Verhoeven 2003 (PMID 14508709), Chaya 2011, Ekenstedt 2014, Boora 2015 and Lu 2017/2018. Next I'm checking the ARHGEF10 cell-biology papers and looking up the ontology IDs.

## Report: Europe PMC searches, OLS4 lookups, MedGen, and HGNC

Everything requested was fetched. Two gaps: the Europe PMC T332I response was partly summarized, and some ontology labels I did not search (listed at the end). Quotes are kept under 125 characters because the sources are non-preapproved.

### A1. Europe PMC: ARHGEF10 AND (T332I OR Thr332Ile OR Thr109Ile)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ARHGEF10%20AND%20(T332I%20OR%20Thr332Ile%20OR%20Thr109Ile)&resultType=core&format=json
- hitCount 6. The verbatim JSON showed 5 records. The sixth came only from the summary (below).

**Record 1: Chaya 2011 (T332I)**
- PMID 21719701, PMCID PMC3190991, DOI 10.1074/jbc.m111.236810
- Title: "Identification of a negative regulatory region for the exchange activity and characterization of T332I mutant of Rho guanine nucleotide exchange factor 10 (ARHGEF10)."
- Authors: Chaya T, Shibata S, Tokuhara Y, Yamaguchi W, Matsumoto H, Kawahara I, Kogo M, Ohoka Y, Inagaki S
- J Biol Chem 2011 Aug (JSON: vol 286, iss 34, pp 29511-29520)
- Key abstract sentences (verbatim): "was previously found in persons with slowed nerve conduction velocities and thin myelination of peripheral nerves." "the T332I mutant is constitutively active." "is due to activated GEF activity of the ARHGEF10 T332I mutant."
- This matches the abstract fetched earlier.

**Record 2: Verhoeven 2003 (Thr109Ile)**
- PMID 14508709, DOI 10.1086/378159
- Title and authors as in the earlier report. Abstract: "We identified a locus at 8p23 and a Thr109Ile mutation in ARHGEF10" and "Our data support a role for ARHGEF10 in developmental myelination of peripheral nerves."

**Record 3: Shibata et al. 2019, Small GTPases (mini-review)**
- Title: "Involvement of ARHGEF10, GEF for RhoA, in Rab6/Rab8-mediating membrane traffic."
- Authors: Shibata S, Teshima Y, Niimi K, Inagaki S
- Small GTPases 2019 May;10(3):169-177. PMID 28448737, PMCID PMC6548296, DOI 10.1080/21541248.2017.1302550
- Key sentences (verbatim): "was indicated to interact with Rab6A and Rab8A"; "colocalized with these Rabs at exocytotic vesicles."

**Record 4: Høyer et al. 2014, Biomed Res Int (CMT NGS panel)**
- Title: "Genetic diagnosis of Charcot-Marie-Tooth disease in a population by next-generation sequencing."
- Authors: Høyer H, Braathen GJ, Busk ØL, Holla ØL, Svendsen M, Hilmarsen HT, Strand L, Skjelbred CF, Russell MB
- Biomed Res Int 2014 (vol 2014, article 210401). PMID 25025039, PMCID PMC4082881, DOI 10.1155/2014/210401
- Key sentence (verbatim): "four families (5%) had point mutations in other neuropathy genes, ARHGEF10, POLG, SETX, and SOD1."

**Record 5: Catusi et al. 2021, Genes (8p23.2-pter microdeletions)**
- Title: "8p23.2-pter Microdeletions: Seven New Cases Narrowing the Candidate Region and Review of the Literature."
- Authors: Catusi I, Garzo M, Capra AP, Briuglia S, Baldo C, Canevini MP, Cantone R, Elia F, Forzano F, Galesi O, Grosso E, Malacarne M, Peron A, Romano C, Saccani M, Larizza L, Recalcati MP
- Genes (Basel) 2021 (vol 12, iss 5, art 652). PMID 33925474, PMCID PMC8146486, DOI 10.3390/genes12050652
- Key sentence (verbatim): "includes only DLGAP2, CLN8 and ARHGEF10 genes."

**Sixth hit (summary only, not verified):** the model summary lists Stankiewicz & Linseman 2014, "Rho family GTPases: key players in neuronal development, neuronal survival, and neurodegeneration," PMID 25339865. The visible excerpts do not mention ARHGEF10. The summary's claim that there are only two records conflicts with the five verbatim records above.

### A2. Europe PMC: (Gef10 OR ARHGEF10) AND (Mohl OR centrosome OR Aoki), lite
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(Gef10%20OR%20ARHGEF10)%20AND%20(Mohl%20OR%20centrosome%20OR%20Aoki)&resultType=lite&format=json&pageSize=25
- hitCount 50. Only the first 25 were listed in the JSON. Most hits are unrelated (cancer, ROCK, and others).

**Mohl et al. 2006 (Gef10 paper)**
- Title: "Gef10--the third member of a Rho-specific guanine nucleotide exchange factor subfamily with unusual protein architecture."
- Authors: Mohl M, Winkler S, Wieland T, Lutz S
- Naunyn Schmiedebergs Arch Pharmacol 2006 Aug;373(5):333-341. PMID 16896804. DOI 10.1007/s00210-006-0083-0. Not open access in Europe PMC.
- Core abstract (EXT_ID 16896804, verbatim sentences): "Gef10 activates RhoA-C, but not Rac1 or Cdc42." "In the reporter gene assay, Gef10 preferentially activated RhoB." "When expressed in NIH3T3 cells, Gef10 induced actin stress fibre, but not lamellipodia or filopodia formation." "We conclude that Gef10 is the third member of a Rho-specific GEF family with unusual protein architecture."
- Key data: Gef10 is transcribed in at least two splice variants. Recombinant Gef10 is cytosolic. No mouse or nerve data.

**Aoki et al. 2009 (centrosome and spindle paper)**
- Title: "Regulation of mitotic spindle formation by the RhoA guanine nucleotide exchange factor ARHGEF10."
- Authors: Aoki T, Ueda S, Kataoka T, Satoh T
- BMC Cell Biol 2009 Jul (vol 10, art 56). PMID 19635168, PMCID PMC2722575, DOI 10.1186/1471-2121-10-56. Open access (CC BY).
- Core abstract (EXT_ID 19635168, verbatim sentences): "The Dbl family guanine nucleotide exchange factor ARHGEF10 was originally identified as the product of the gene associated with slowed nerve-conduction velocities of peripheral nerves." "In both G1/S and M phases, ARHGEF10 was localized in the centrosome in adenocarcinoma HeLa cells." "Here we show that RhoA is a substrate for ARHGEF10." "unregulated centrosome duplication rather than aberration in cytokinesis may be responsible for ARHGEF10 knockdown-dependent multipolar spindle formation."
- Key data: RNAi knockdown of ARHGEF10 gave multipolar spindles in HeLa cells. Knockdown of RhoA gave similar phenotypes. Constitutively active RhoA rescued the phenotype. KIF3B was identified as a binding partner. Supernumerary centrosomes were seen in U2OS cells.

### A3. Europe PMC: EXT_ID 35260397 (ARHGEF-10 orbital inflammatory syndrome)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35260397%20AND%20SRC:MED&resultType=core&format=json
- **Title:** "ARHGEF-10 gene mutation presenting as orbital inflammatory syndrome."
- **Authors:** Tam EK, Laver NV, Thakore-James M, Mooney MA, Daly MK, Lefebvre DR
- **Journal:** BMJ Case Rep 2022 Mar;15(3):e245475. **PMID** 35260397. **PMCID** PMC8905991. **DOI** 10.1136/bcr-2021-245475. Not open access.
- **Abstract (verbatim sentences):**
  - "Rho guanine nucleotide exchange factor 10 (ARHGEF-10) is a RHO GTPase that has a role for neural morphogenesis"
  - "a 44-year-old man who presented with eyelid swelling along with a history of bilateral hand contractures, high-arched feet and muscle wasting"
  - "numerous nerve-based cystic abnormalities in the bilateral orbits and throughout the neuraxis"
  - "an orbital biopsy revealed S-100 and SOX-10 positive lesion consistent with pseudocysts."
- **Key data:** The abstract does not name the variant. Hand contractures, high-arched feet, and muscle wasting suggest a neuropathy phenotype. The nerve-based cystic lesions were imaged in the orbits and throughout the neuraxis. The full text was not read.

### B. OLS4 lookups (exact=true unless noted)

**MONDO**
- MONDO:0011998, label "autosomal dominant slowed nerve conduction velocity" (lowercase). The caller's phrase "slowed nerve conduction velocity, autosomal dominant" is a related synonym, not the label. Exact synonyms include "slowed nerve conduction velocity, AD" and "SNCV". Not obsolete.

**HP** (exact label match unless noted)
- "Decreased motor nerve conduction velocity": HP:0003431
- "Decreased sensory nerve conduction velocity": HP:0003448
- "Peripheral hypomyelination": HP:0007182. Definition: "Reduced amount of myelin in the nervous system resulting from defective myelinogenesis in the peripheral nervous system." The alternative wording "Hypomyelination of peripheral nerves" was not searched.
- "Autosomal dominant inheritance": HP:0000006
- "Decreased nerve conduction velocity": HP:0000762
- "Hyporeflexia": HP:0001265 (exact). "Areflexia" was not searched.
- "Thin myelin sheath" (non-exact): no exact term. Returned HP:0034711 "Peripheral axonal distension" (its description mentions thin myelin sheaths in giant axonal neuropathy) and UBERON:0006134 "nerve fiber".

**GO**
- "Rho guanyl-nucleotide exchange factor activity": no exact label. The closest term is GO:0005085, label "guanyl-nucleotide exchange factor activity." Its narrow synonym list includes "Rho guanyl-nucleotide exchange factor activity."
- "myelination in peripheral nervous system": GO:0022011 (exact)
- "regulation of Rho protein signal transduction": GO:0035023 (exact)
- "centrosome duplication": GO:0051298 (exact)
- "actomyosin structure organization": GO:0031032 (exact)
- The term "centrosome" alone was not searched.

**CL**
- "myelinating Schwann cell": CL:0000218 (exact)
- "Schwann cell": CL:0002573 (exact). The same search also returned immature, non-myelinating, and terminal Schwann cells.

**UBERON** (exact unless noted)
- "peripheral nerve": no exact label. The term UBERON:0001021 has the label "nerve" and the exact synonym "peripheral nerve."
- "sciatic nerve": UBERON:0001322 (exact)
- "sural nerve": UBERON:0015488 (exact)
- "peripheral nervous system": UBERON:0000010 (exact)
- "myelin sheath": returned obo_id GO:0043209 with label "myelin sheath," under the uberon ontology filter. This CURIE has a GO prefix. Its exact synonyms include "Schwann cell myelin sheath." Treat this as a GO term, not a UBERON term.

**NCBITaxon**
- Homo sapiens: NCBITaxon:9606
- Canis lupus familiaris: NCBITaxon:9615 (exact synonyms "dog," "dogs")
- Mus musculus: NCBITaxon:10090
- Drosophila melanogaster: NCBITaxon:7227

### B (HGNC). ARHGEF10
- rest.genenames.org response: HGNC:14103. Symbol ARHGEF10. Status Approved. Name "Rho guanine nucleotide exchange factor 10." Previous name "Rho guanine nucleotide exchange factor (GEF) 10." Aliases KIAA0294 and Gef10.
- Locus 8p23.3. Locus group protein-coding. Gene group "Dbl family Rho GEFs."
- Entrez 9639. Ensembl ENSG00000104728. MGI:2444453. RGD:1565043. UniProt O15013. OMIM 608136. Orphanet 320561 (gene-level).
- MANE Select NM_014629.4. Other RefSeq NM_001308152.
- LSDB: Inherited Peripheral Neuropathies Mutation Database (LRG_234 also listed).

### C. MedGen C1842357
- URL read: https://www.ncbi.nlm.nih.gov/medgen/C1842357
- **Name:** "Autosomal dominant slowed nerve conduction velocity (SNCV)." MedGen UID 330829. Synonym "Slowed Nerve Conduction Velocity, Autosomal Dominant." SNOMED CT 764854006.
- **IDs:** MONDO:0011998. OMIM 608236. **Orphanet ORPHA140481** (disease-level). The gene-level Orphanet ID 320561 is listed in HGNC.
- **Gene:** ARHGEF10 (8p23.3), NCBI Gene ID 9639.
- **Definition (from SNOMED CT, verbatim):** "characterized by slowed nerve conduction velocities, in the absence of clinically apparent neurological deficits." The source text reads "ARGHEF10" (a typo).
- **Clinical features (from HPO):** Peripheral demyelination (C0878575, UID 451074). Onion bulb formation (C1847906, UID 376237): "This finding affects peripheral nerves." Decreased nerve conduction velocity (C1857640, UID 347509).
- **Hierarchy:** Hereditary motor and sensory neuropathy (MedGen 45066) > Autosomal dominant slowed nerve conduction velocity.
- **Clinical tests:** GTR lists 5 deletion/duplication, 8 sequence, and 1 targeted variant tests.
- **Literature:** The only "Etiology/Diagnosis/Prognosis" citation is TTR-FAP (PMID 29568686). It is not ARHGEF10-related and appears to be a generic link.

### Other notes
- The OMIM numbers are 608136 for the gene (HGNC) and 608236 for the disease (MedGen, MONDO, KEGG).
- Item A2 lists the Mohl and Aoki records with their PMIDs. Item A1 lists the Chaya PMID as 21719701.
- Not fetched: the remaining 25 records of the A2 search, the remaining 25 records of item 6 from the previous batch, and any OLS term not listed above.

## Report: OLS4 lookups, Høyer 2014, ClinVar/myvariant, and Europe PMC

One correction to the previous batch: the Høyer 2014 full text does report ARHGEF10 variants (Table 4). My earlier summary of that page said it reported none, which was wrong.

### 1. OLS4 exact lookups

**HP**
- "Peripheral demyelination": **HP:0011096**, exact label match. Definition: "A loss of myelin from the internode regions along myelinated nerve fibers of the peripheral nervous system." Exact synonym: "Demyelination." The definition also says "This feature is generally diagnosed on the basis of a sural nerve biopsy."
- "Onion bulb formation": **HP:0003383**, exact label match. Related synonym: "Onion bulb formations." Definition: "Onion-bulb formation may be observed in electron microscopic examinations of peripheral nerve biopsy material."
- "Areflexia": **HP:0001284**, exact label match. Definition: "Absence of neurologic reflexes such as the knee-jerk reaction." Exact synonyms include "Absent tendon reflexes" and "Loss of deep tendon reflexes."

**GO**
- "centrosome": **GO:0005813**, exact label match. Definition: "A structure comprised of a core structure (in most organisms, a pair of centrioles) and peripheral material..."
- "RhoA protein signal transduction": **no exact match** (0 results). The nearest term from the earlier batch is **GO:0035023**, label "regulation of Rho protein signal transduction."
- "stress fiber assembly": **GO:0043149**, exact label match. Definition: "The aggregation, arrangement and bonding together of a set of components to form a stress fiber." Related synonyms include "stress fibre formation."

### 2. Høyer et al. 2014 (PMID 25025039)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25025039%20AND%20SRC:MED&resultType=core&format=json and https://pmc.ncbi.nlm.nih.gov/articles/PMC4082881
- **Title:** "Genetic diagnosis of Charcot-Marie-Tooth disease in a population by next-generation sequencing."
- **Authors:** Høyer H, Braathen GJ, Busk ØL, Holla ØL, Svendsen M, Hilmarsen HT, Strand L, Skjelbred CF, Russell MB
- **Journal:** Biomed Res Int 2014 (vol 2014, article 210401). **PMID** 25025039, **PMCID** PMC4082881, **DOI** 10.1155/2014/210401. Open access (CC BY). Erratum: Biomed Res Int 2015;2015:314651 (linked from the PMC page).
- **Key abstract sentences (verbatim):**
  - "We included a population based sample of 81 CMT families."
  - "Gene mutations, classified certainly or likely pathogenic, were identified in 37 (46%) of the 81 families."
  - "four families (5%) had point mutations in other neuropathy genes, ARHGEF10, POLG, SETX, and SOD1."

**ARHGEF10 variants reported (from the verbatim Table 4 and the LMNA row, in the first 40,000 characters of the full text):**
1. **Likely pathogenic.** Nucleotide change c.1013G>C; protein change **p.Arg338Thr**; family 257; CMT2.
   - Table text: "Sporadic case with CMT2 and decreased NCV."
   - Table text: "Close proximity to another heterozygous variant (Thr332Ile) associated with decreased NCV and thin myelination"
   - Table text: "Functional studies show that the Thr332Ile mutant stimulates increased actomyosin contraction, regulating cell morphology in Schwann cells."
   - Table text: "Classified likely pathogenic due to similar phenotype, NCV in the same range, and close proximity to the previous reported variant."
   - Table text: "Novel variant, highly conserved, predicted benign but extensive change in amino acid physiochemical properties."
2. **Uncertain pathogenic.** **p.His733Tyr** (nucleotide not given). It occurs in the sporadic CMT2 case that also carried an LMNA variant, in the LMNA row of Table 4. The text reads: "the sporadic CMT2 case carried a heterozygous variant in ARHGEF10, p.His733Tyr, both classified uncertain pathogenic."

The Thr332Ile variant itself is not in this study's own variant list. It is cited as prior work (reference 39 in the table, and Chaya 2011 as reference 40). NCV values and the full carrier list are in Supplementary Table 1, which was not read.

### 3. ClinVar and myvariant.info for T332I

**ClinVar:** blocked. The ClinVar search URL returned HTTP 200 with only a reCAPTCHA interstitial ("Checking your browser - reCAPTCHA"), so no records were read. A re-fetch would probably be blocked again.

**myvariant.info (ARHGEF10 + ref T, alt I, pos 332):** one hit.
- **_id:** chr8:g.1830835C>T (hg19); chr8:g.1882669C>T (hg38)
- **rsID:** **rs28940281**
- **HGVS:** NM_014629.4:c.995C>T, **p.Thr332Ile** (NP_055444.2:p.Thr332Ile); also LRG_234t1:c.995C>T and NM_001308152.2:c.881C>T. NM_001308153.3:c.998C>T is listed as p.Thr333Ile on an alternative transcript.
- **ClinVar:** variant_id 2526, allele_id 17565, **RCV000002634**, type single nucleotide variant, germline.
- **Clinical significance:** "no classifications from unflagged records". Review status is the same. Submitters: 1. Last evaluated: 2024-04-23.
- **Condition:** "Autosomal dominant slowed nerve conduction velocity" (MedGen C1842357, MONDO:0011998, OMIM 608236, Orphanet 140481).
- **gnomAD:** no gnomad_exome.af field in the response, so no allele frequency was obtained for this variant.

The first myvariant query (ARHGEF10 AND dbnsfp.aa.pos:332, without a ref/alt filter) returned 60 hits, but the first 10 were other residues that also map to position 332 in some isoform. None was T332I.

### 4. Europe PMC lite fallback (variant OR polymorphism, neuropathy OR nerve)
- URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22ARHGEF10%22%20AND%20(variant%20OR%20polymorphism)%20AND%20(neuropathy%20OR%20nerve)&resultType=lite&format=json&pageSize=30
- hitCount 143. The first 30 were returned. Most hits are general CMT or neuropathy papers that do not name ARHGEF10 in the title.
- Only two titles in this page name ARHGEF10 or an ARHGEF gene:
  - PMID 35260397: "ARHGEF-10 gene mutation presenting as orbital inflammatory syndrome." (BMJ Case Rep 2022)
  - PMID 33925474: "8p23.2-pter Microdeletions: Seven New Cases..." (Genes 2021). ARHGEF10 appears in its abstract, not its title.
- The other 141 hits were not read.

# Autosomal Dominant Slowed Nerve Conduction Velocity (SNCV; MONDO:0011998; OMIM 608236): research report

**How I read the request:** This report covers MONDO:0011998 (autosomal dominant slowed nerve conduction velocity), the disease at OMIM 608236. Its causal gene is **ARHGEF10** (HGNC:14103; gene OMIM 608136; 8p23.3). ARHGEF10 encodes Rho guanine nucleotide exchange factor 10, which switches on the Rho family of signalling proteins (GTPases). The disease is known from essentially one Belgian family (Verhoeven et al. 2003). So for many template sections there are no data, and I say so rather than fill the gap.

**Evidence limits:**
- OMIM, Orphanet, ClinVar and gnomAD pages could not be opened directly (cookie or reCAPTCHA walls, or JavaScript-only pages).
- Their content was pulled from MedGen, KEGG, HGNC, MyVariant.info and the Europe PMC REST API instead.
- I could read abstracts, but only one full text (PMC3190991), and only in part.

---

## 1. Disease information

**Overview.** The disease is a dominantly inherited trait: nerve signals travel more slowly than normal and peripheral nerves carry thin myelin, but the person has no clinical neuropathy.
- The original report says it directly. *"we identified a family with autosomal dominant segregation of slowed NCVs without the clinical phenotype of HMSN."* *"Peripheral-nerve biopsy showed predominantly thinly myelinated axons."* (Verhoeven et al., Am J Hum Genet 2003;73:926–32, **PMID 14508709**, DOI 10.1086/378159)
- The SNOMED CT definition, as quoted in MedGen, describes it as *"characterized by slowed nerve conduction velocities, in the absence of clinically apparent neurological deficits"* (https://www.ncbi.nlm.nih.gov/medgen/C1842357).
- KEGG calls it *"a rare hereditary neuropathy characterized by thin myelination of peripheral nerves"* (https://www.kegg.jp/entry/H02649).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0011998 (autosomal dominant slowed nerve conduction velocity) |
| OMIM (phenotype) | 608236 |
| OMIM (gene) | 608136 (ARHGEF10) |
| Orphanet | ORPHA:140481 (disease); 320561 (gene-level entry in HGNC) |
| MeSH | C564269 (supplementary concept, via KEGG) |
| ICD-11 | 8C20.Y, under 8C20 Hereditary motor and sensory neuropathy (KEGG BRITE) |
| ICD-10 | None specific found |
| SNOMED CT | 764854006 (MedGen) |
| MedGen | C1842357 (UID 330829) |
| KEGG | H02649 |

**Synonyms:** SNCV; slowed nerve conduction velocity, AD; Slowed Nerve Conduction Velocity, Autosomal Dominant; nerve conduction velocity, slowed, autosomal dominant (OLS MONDO entry; MedGen; LOVD https://databases.lovd.nl/shared/diseases/02747).

**Source type:** Everything comes from one published family pedigree plus aggregated disease-level resources (OMIM, MedGen, KEGG). There are no EHR or registry data.

## 2. Etiology

**Causal factor.** The cause is a heterozygous germline missense variant in ARHGEF10. It was first reported as **Thr109Ile** (PMID 14508709) and is now numbered **p.Thr332Ile**.
- The current nomenclature is NM_014629.4:c.995C>T, rs28940281, hg38 chr8:g.1882669C>T (MyVariant.info; ClinVar RCV000002634, variation ID 2526).
- ClinVar links that record to this disease.
- Chaya et al. 2011 (**PMID 21719701**) say the T332I mutation *"was previously found in persons with slowed nerve conduction velocities and thin myelination of peripheral nerves."*
- Thr109Ile and Thr332Ile appear to be the same variant under two transcript numberings. This is my inference from the matching phenotype and the ClinVar–disease link; it is not stated explicitly in the sources I retrieved.

**Genetic risk factors:**
- No other causal variants for this exact phenotype are confirmed.
- Høyer et al. 2014 (**PMID 25025039**) classified a nearby ARHGEF10 variant, c.1013G>C p.Arg338Thr, as "likely pathogenic" in a sporadic CMT2 case with "decreased NCV". The stated grounds were *"similar phenotype, NCV in the same range, and close proximity to the previous reported variant."* The same study called a second variant, p.His733Tyr, "uncertain".
- Separately, common ARHGEF10 coding variants are associated with **paclitaxel-induced peripheral neuropathy**. This is a related trait, not this disease (see section 12, Pharmacogenomics).

**Environmental risk, protective factors and gene–environment interactions:**
- None reported for this Mendelian trait.
- The only documented gene–environment interaction for ARHGEF10 is the paclitaxel-neuropathy association (Boora et al. 2015, **PMID 26143528**). No protective alleles have been described.

## 3. Phenotypes

All come from the single family (PMID 14508709) and from HPO annotations shown in MedGen.

| Phenotype | HPO | Type | Notes |
|---|---|---|---|
| Slowed nerve conduction | HP:0000762 (Decreased nerve conduction velocity) | Lab/electrophysiology | Defining feature. The HPO annotation in MedGen has no frequency; the original abstract gives no numeric NCVs. |
| Slowed motor conduction | HP:0003431 (Decreased motor nerve conduction velocity) | Electrophysiology | Suggested term. Which nerves were measured was not retrieved. |
| Slowed sensory conduction | HP:0003448 (Decreased sensory nerve conduction velocity) | Electrophysiology | Suggested term. Not confirmed from the abstract. |
| Thin myelin on biopsy | HP:0007182 (Peripheral hypomyelination) | Pathology | "predominantly thinly myelinated axons" (PMID 14508709) |
| Peripheral demyelination | HP:0011096 (Peripheral demyelination) | Pathology | HPO annotation in MedGen |
| Onion bulbs | HP:0003383 (Onion bulb formation) | Pathology | HPO annotation in MedGen. Frequency unknown. |
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | — | — |

- **Absent features:** there are no clinical signs of HMSN. MedGen describes "no clinically apparent deficits, gait abnormalities, or muscle atrophy" (summarised from a search result of MedGen C1842357). Weak reflexes (HP:0001265, Hyporeflexia) or absent reflexes (HP:0001284, Areflexia) are **not** documented and should not be annotated as present.
- **Onset, severity and progression:** not described in the retrieved sources. It is presumably a lifelong subclinical trait, which is my inference.
- **Quality of life:** no data. Because there are no symptoms, the impact is presumably minimal.

## 4. Genetic and molecular information

**Gene:** ARHGEF10, HGNC:14103 (HGNC REST, https://rest.genenames.org/fetch/symbol/ARHGEF10).
- Other identifiers: Entrez 9639; Ensembl ENSG00000104728; UniProt O15013; MANE Select transcript NM_014629.4.
- Aliases: KIAA0294, Gef10. HGNC gene group: "Dbl family Rho GEFs".
- Variant database (LSDB): Inherited Peripheral Neuropathies Mutation Database.

**The variant:** rs28940281, c.995C>T, p.Thr332Ile. It is also written p.Thr109Ile (original numbering) and NM_001308152.2:c.881C>T.

| Property | Finding |
|---|---|
| Type | Missense; germline |
| ClinVar | "no classifications from unflagged records", 1 submitter, last evaluated 2024-04-23 (via MyVariant.info) |
| ACMG classification | None formal |
| Allele frequency | gnomAD frequency not retrieved |
| Functional effect | **Gain of function.** The variant sits in an N-terminal region that normally holds the enzyme in check (negative regulatory region), and the mutant protein is *"constitutively active"* (Chaya 2011, PMID 21719701). |
| Somatic origin | Not applicable |

- **Modifier genes and epigenetics:** none reported.
- **Chromosomal abnormalities:** 8p23.2-pter microdeletions can remove ARHGEF10. One region reviewed *"includes only DLGAP2, CLN8 and ARHGEF10 genes"* (Catusi et al. 2021, **PMID 33925474**). No SNCV phenotype was reported from these deletions in what I retrieved, and deletion carriers are not known to reproduce this trait.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known. The only exposure linked to ARHGEF10 is paclitaxel neurotoxicity (PMID 26143528), which is a pharmacogenomic interaction, not a cause of SNCV.

## 6. Mechanism and pathophysiology

**Causal chain** (the human evidence is one family; the mechanism comes from cell studies):

1. A heterozygous ARHGEF10 p.Thr332Ile (Thr109Ile) missense change in the germline (PMID 14508709) **leads to** disruption of the N-terminal negative regulatory region (residues 212–332), where residue 332 lies (Chaya 2011, PMID 21719701; shown in vitro).
2. Loss of that self-inhibition **results in** an ARHGEF10 that is always switched on, with increased exchange activity toward RhoA. The paper reports that *"the T332I mutant is constitutively active"* and that the truncated form *"had higher GEF activity for RhoA than the wild type"*. This was shown in HEK293T and HeLa cells.
3. More active RhoA **leads to** more activity of its downstream kinase ROCK and therefore more actomyosin contraction. Cell contraction *"was inhibited by a Rho kinase inhibitor Y27632"* (PMID 21719701).
4. In Schwann cells, this excess contraction **results in** shortened cell processes. This comes from the paper's discussion as summarised by the fetch agent and was observed in rat primary Schwann cells; I did not verify it verbatim.
5. Shorter Schwann-cell processes are **inferred to impair** developmental myelination of peripheral nerves, with thin myelin around axons. The original authors concluded: *"Our data support a role for ARHGEF10 in developmental myelination of peripheral nerves"* (PMID 14508709). The link from step 4 to step 5 has not been demonstrated in vivo.
6. Thin myelin **leads to** slowed nerve conduction (in humans: low NCVs and biopsy showing thinly myelinated axons). It stays below the threshold for clinical neuropathy.

**Other pathways and mechanisms** (in vitro; their relevance to nerve is unknown):
- ARHGEF10 localises to the centrosome and regulates centrosome duplication and spindle formation through RhoA. Knockdown causes multipolar spindles, and KIF3B binds ARHGEF10 (Aoki et al. 2009, **PMID 19635168**).
- ARHGEF10 interacts with Rab6A and Rab8A at exocytotic vesicles (Shibata et al. 2019, **PMID 28448737**).
- The mouse protein (Gef10) *"activates RhoA-C, but not Rac1 or Cdc42"* and induces actin stress fibres (Mohl et al. 2006, **PMID 16896804**).

**Immune, metabolic and omics data:** none reported.

**Suggested GO terms:** GO:0005085 (guanyl-nucleotide exchange factor activity); GO:0035023 (regulation of Rho protein signal transduction); GO:0022011 (myelination in peripheral nervous system); GO:0031032 (actomyosin structure organization); GO:0043149 (stress fiber assembly); GO:0051298 (centrosome duplication).

**Suggested cell types:** CL:0000218 (myelinating Schwann cell); CL:0002573 (Schwann cell).

## 7. Anatomical structures affected

- **Organ system:** UBERON:0000010 (peripheral nervous system) and UBERON:0001021 (nerve), whose exact synonym is "peripheral nerve".
- **Sites:** the biopsy site is not stated in the abstract. UBERON:0015488 (sural nerve) is the usual biopsy nerve, so it is a suggestion, not a documented site. The mouse/rat Schwann-cell work used UBERON:0001322 (sciatic nerve).
- **Cells:** myelinating Schwann cells, CL:0000218 (myelinating Schwann cell).
- **Subcellular:** GO:0043209 (myelin sheath); GO:0005813 (centrosome), where ARHGEF10 localises (PMID 19635168).
- **Pattern:** presumably bilateral and generalised. Lateralisation data were not retrieved.

## 8. Temporal development

Age at onset, progression, stages and remission are not reported in the retrieved sources. The proposed developmental-myelination role (PMID 14508709) suggests the defect arises during nerve development and is lifelong; this is inferred.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (PMID 14508709). MedGen states a 50% risk for each child of an affected parent, with both sexes affected.
- **Penetrance, expressivity, anticipation and mosaicism:** not reported.
- **Prevalence:** unknown and extremely rare; one family is documented. A search result (https://iegext02.helmholtz-munich.de/phenodis/disease/show/688) says the family is the one previously described by Nelis et al. 1998, which I did not verify.
- **Carrier frequency, founder effects, demographics:** no data. The gnomAD frequency of rs28940281 was not retrieved.

## 10. Diagnostics

**Electrophysiology:** nerve conduction studies are the defining test, showing slowed NCVs without clinical signs (PMID 14508709). Published cut-off values were not retrieved.

**Biopsy:** nerve biopsy shows thinly myelinated axons. HPO annotations add demyelination and onion bulbs (PMID 14508709; MedGen).

**Genetic testing:**
- GTR lists 8 sequence tests, 5 deletion/duplication tests and 1 targeted-variant test for this condition (MedGen C1842357).
- ARHGEF10 is included in CMT next-generation sequencing panels (Høyer 2014, PMID 25025039).
- Exome or genome sequencing would capture the variant.
- Microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant, apart from detecting 8p23 deletions.

**Differential diagnosis:** the demyelinating and intermediate forms of hereditary motor and sensory neuropathy (HMSN/CMT), which the original paper distinguishes by the absence of the clinical phenotype (PMID 14508709), and acquired demyelinating neuropathies. I retrieved no source-specific differential diagnosis beyond this.

**Screening:** no programmes exist; cascade testing in relatives is possible.

## 11. Outcome and prognosis

- **Survival:** no data. Because the trait is asymptomatic, no effect on survival is expected (inferred).
- **Morbidity and quality of life:** none documented.
- **Complications:** none documented.
- **Prognostic factors:** none known.

## 12. Treatment

- **Standard treatment:** none specific, and none needed for an asymptomatic trait. If symptoms arose, supportive neuropathy care would apply: NCIT terms for physical therapy could be used, but I did not look up those IDs.
- **Pharmacogenomics:** ARHGEF10 variants are linked to paclitaxel neuropathy. In NCCTG N08CA, *"A significant association of ARHGEF10 with CIPN was found … p=0.024"*, and *"the strongest association of a single SNV was seen for rs9657362 (odds ratio=3.56, p=0.018)"* (PMID 26143528; n=138). A related study is Chen et al. 2020, **PMID 32700628**. CIPN (chemotherapy-induced peripheral neuropathy) is not the same condition as SNCV, and whether Thr332Ile carriers face extra risk from neurotoxic drugs is untested.
- **Gene, cell and RNA therapies, and clinical trials:** none.
- **Research-only lead:** the ROCK inhibitor Y-27632 reversed mutant-driven contraction in cells (PMID 21719701). This is an experimental tool only.

## 13. Prevention

- There is no primary prevention or prophylaxis.
- Genetic counselling applies to dominant inheritance with 50% recurrence risk.
- Prenatal or preimplantation testing is technically possible but is unlikely to be indicated for an asymptomatic trait.
- Avoiding or closely monitoring neurotoxic drugs in carriers is a reasonable precaution based on the paclitaxel data, but it is not evidence-based for this disease.

## 14. Other species and natural disease

**Dogs (NCBITaxon:9615, Canis lupus familiaris):**
- A severe, juvenile-onset polyneuropathy in Leonberger and Saint Bernard dogs is caused by a homozygous 10-bp deletion in ARHGEF10, c.1955_1958+6delCACGGTGAGC.
- It *"eliminates the 3'-splice junction of exon 17"* and *"generates a premature stop codon predicted to truncate approximately 50% of the protein"*.
- The disease is *"a severe, juvenile-onset, chronic, progressive, and mixed PN, characterized by exercise intolerance, gait abnormalities and muscle atrophy of the pelvic limbs."*
- The authors call it *"the first documented severe polyneuropathy associated with a mutation in ARHGEF10 in any species"* (Ekenstedt et al. 2014, **PMID 25275565**).
- **Comparison with humans:** the dog disease is loss of function and recessive, whereas the human trait is dominant gain of function and mild. Both involve the peripheral nerve.
- A separate Leonberger polyneuropathy is caused by **GJA9**, not ARHGEF10 (PMID 28841859).
- **Orthologues:** mouse Arhgef10 (MGI:2444453) and rat Arhgef10 (RGD:1565043), both from HGNC. OMIA and VBO IDs were not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

**Mouse (NCBITaxon:10090), Arhgef10 knockout.** No study reported here looked at peripheral nerves in these mice.
- *"showed social interaction impairment, hyperactivity, and decreased depression-like and anxiety-like behavior"*, with raised brain monoamines and lower MAO-A (Lu et al. 2018, Mol Autism, **PMID 29456827**).
- *"prolonged tail bleeding time"* and protection from thrombosis (Lu et al. 2017, **PMID 28799234**).
- NCV or myelin findings were not reported in these abstracts, so it is unknown whether the knockout reproduces the human trait. A knock-in of Thr332Ile, which would model the gain-of-function mechanism, has not been reported.

**Drosophila (NCBITaxon:7227):** losing neuronal darhgef10 causes sex-specific locomotor and neurodevelopmental behaviour changes in aged flies (Gualdino et al., Genetics 2026, **PMID 42687754**).

**Cell models:** HEK293T, HeLa and U2OS cells and rat primary Schwann cells (PMIDs 21719701, 19635168).

**Resources:** MGI (MGI:2444453), RGD (RGD:1565043).

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 14508709 | Verhoeven K et al. Am J Hum Genet 2003;73:926–32 | Human family; mouse expression |
| 21719701 | Chaya T et al. J Biol Chem 2011;286:29511–20 | In vitro |
| 19635168 | Aoki T et al. BMC Cell Biol 2009;10:56 | In vitro |
| 16896804 | Mohl M et al. Naunyn Schmiedebergs Arch Pharmacol 2006;373:333–41 | In vitro |
| 28448737 | Shibata S et al. Small GTPases 2019;10:169–77 | Review, in vitro |
| 25025039 | Høyer H et al. Biomed Res Int 2014:210401 | Human cohort |
| 26143528 | Boora GK et al. J Neurol Sci 2015;357:35–40 | Human pharmacogenetics |
| 32700628 | Chen Y et al. Pharmacogenomics 2020 | Human pharmacogenetics |
| 25275565 | Ekenstedt KJ et al. PLoS Genet 2014;10:e1004635 | Dog |
| 29456827 | Lu DH et al. Mol Autism 2018;9:11 | Mouse |
| 28799234 | Lu DH et al. J Thromb Haemost 2017;15:2053–64 | Mouse |
| 42687754 | Gualdino M et al. Genetics 2026 | Drosophila |
| 33925474 | Catusi I et al. Genes 2021;12:652 | Human cytogenetics |
| 35260397 | Tam EK et al. BMJ Case Rep 2022 | ARHGEF10 case with neuropathy-like features and nerve cysts; variant not stated in the abstract, so it is uncertain whether this is the same disease |

**Databases:** MedGen https://www.ncbi.nlm.nih.gov/medgen/C1842357 · KEGG https://www.kegg.jp/entry/H02649 · GTR https://ncbi.nlm.nih.gov/gtr/conditions/C1842357 · LOVD https://databases.lovd.nl/shared/diseases/02747 · HGNC https://rest.genenames.org/fetch/symbol/ARHGEF10 · Europe PMC REST API https://www.ebi.ac.uk/europepmc/webservices/rest/ · MyVariant.info https://myvariant.info · Ontologies via OLS4 https://www.ebi.ac.uk/ols4

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 37 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 9 |
| Terms whose name was checked | 24 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 11 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001265` (2 mentions) - the report calls it "exact"; HP calls it **Hyporeflexia**
- `GO:0022011` (2 mentions) - the report calls it "exact", "myelination in peripheral nervous system"; GO calls it **myelination in peripheral nervous system**
- `GO:0035023` (3 mentions) - the report calls it "exact", "regulation of Rho protein signal transduction"; GO calls it **regulation of Rho protein signal transduction**
- `GO:0051298` (2 mentions) - the report calls it "exact", "centrosome duplication"; GO calls it **centrosome duplication**
- `GO:0031032` (2 mentions) - the report calls it "exact", "actomyosin structure organization"; GO calls it **actomyosin structure organization**
- `CL:0000218` (3 mentions) - the report calls it "exact", "myelinating Schwann cell"; CL calls it **myelinating Schwann cell**
- `CL:0002573` (2 mentions) - the report calls it "exact", "Schwann cell"; CL calls it **Schwann cell**
- `UBERON:0001322` (2 mentions) - the report calls it "exact", "sciatic nerve"; UBERON calls it **sciatic nerve**
- `UBERON:0015488` (2 mentions) - the report calls it "exact", "sural nerve"; UBERON calls it **sural nerve**
- `UBERON:0000010` (2 mentions) - the report calls it "exact", "peripheral nervous system"; UBERON calls it **peripheral nervous system**
- `NCBITaxon:9615` (2 mentions) - the report calls it "exact synonyms "dog," "dogs"; NCBITaxon calls it **Canis lupus familiaris**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0022011` - called "exact", "myelination in peripheral nervous system"
- `GO:0035023` - called "exact", "regulation of Rho protein signal transduction"
- `GO:0051298` - called "exact", "centrosome duplication"
- `GO:0031032` - called "exact", "actomyosin structure organization"
- `CL:0000218` - called "exact", "myelinating Schwann cell"
- `CL:0002573` - called "exact", "Schwann cell"
- `UBERON:0001322` - called "exact", "sciatic nerve"
- `UBERON:0015488` - called "exact", "sural nerve"
- `UBERON:0000010` - called "exact", "peripheral nervous system"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:25275565` (2 mentions)
- `EXT_ID:26143528` (2 mentions)
- `HSA:9639` (1 mention), reported as "Gene:** ARHGEF10"
- `KO:K16727` (1 mention)
- `EXT_ID:35260397` (2 mentions)
- `MGI:2444453` (3 mentions), reported as "Orthologues:** mouse Arhgef10"
- `RGD:1565043` (3 mentions)
- `EXT_ID:25025039` (2 mentions)
- `ORPHA:140481` (1 mention), reported as "disease"