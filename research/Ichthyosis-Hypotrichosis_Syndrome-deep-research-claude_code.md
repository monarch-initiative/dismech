---
provider: claude_code
cached: false
start_time: '2026-12-04T01:04:27.423843'
end_time: '2026-12-04T01:09:31.389284'
duration_seconds: 303.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ichthyosis-Hypotrichosis Syndrome
  mondo_id: MONDO:0011218
  category: Mendelian
  causal_genes: ST14
  omim_id: OMIM:602400
  synonyms: autosomal recessive congenital ichthyosis type 11; ichthyosis, congenital,
    autosomal recessive type 11; IFAH syndrome; IHS; hypotrichosis-congenital ichthyosis
    syndrome; ichthyosis and follicular atrophoderma with hypotrichosis and hypohidrosis;
    ichthyosis-follicular atrophoderma-hypotrichosis syndrome; ichthyosis-follicular
    atrophoderma-hypotrichosis-hypohidrosis syndrome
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
  web_search_requests: 6
  num_turns: 13
  total_cost_usd: 0.8605599949999998
  session_id: a1986e4f-0ea0-4498-9fbb-b21667380dfe
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 3
citation_count: 12
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 25
  on_topic: 22
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 27
  not_found: 0
  obsolete: 2
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 3
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0011218
    reported_labels:
    - MONDO
    ontology_label: autosomal recessive congenital ichthyosis 11
  - term_id: HP:0012334
    reported_labels:
    - verify ID
    ontology_label: Extrahepatic cholestasis
  - term_id: HP:0002231
    reported_labels:
    - verify
    ontology_label: Sparse body hair
  - term_id: HP:0007561
    reported_labels:
    - verify
    ontology_label: obsolete Telangiectases in sun-exposed and nonexposed skin
  labels_variant: 2
  obsolete_terms:
  - term_id: HP:0001006
    ontology_label: obsolete Hypotrichosis
    replaced_by: HP:0008070
  - term_id: HP:0007561
    ontology_label: obsolete Telangiectases in sun-exposed and nonexposed skin
    replaced_by: HP:0100585
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  service_unreachable: 10
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ichthyosis-Hypotrichosis Syndrome
- **MONDO ID:** MONDO:0011218 (if available)
- **Causal gene(s):** ST14
- **OMIM:** OMIM:602400
- **Synonyms:** autosomal recessive congenital ichthyosis type 11; ichthyosis, congenital, autosomal recessive type 11; IFAH syndrome; IHS; hypotrichosis-congenital ichthyosis syndrome; ichthyosis and follicular atrophoderma with hypotrichosis and hypohidrosis; ichthyosis-follicular atrophoderma-hypotrichosis syndrome; ichthyosis-follicular atrophoderma-hypotrichosis-hypohidrosis syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ichthyosis-Hypotrichosis Syndrome** covering all of the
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

I could not give verbatim abstracts. The source is a non-preapproved source, so quotes are capped at 125 characters. Below, each abstract is summarized in my own words, with short quotes where exact wording matters. Titles of 125 characters or fewer are quoted exactly; longer titles are described and marked. The efetch URLs in the final section return the full text if you need it.

## Part 1: efetch for the 16 PMIDs

**17273967.** Basel-Vanagaite L, Attia R, Ishida-Yamamoto A. Am J Hum Genet, 2007. Title over the quoting limit: an autosomal recessive ichthyosis with hypotrichosis caused by an ST14 mutation. Abstract: homozygosity mapping placed the locus at 11q24.3-q25, and a missense mutation (G827R) was found. Quote: "Mutation analysis revealed a missense mutation, G827R, in the highly conserved peptidase S1-S6 domain."

**17940283.** List K, Currie B, Scharschmidt TC. J Biol Chem, 2007. Title over the quoting limit: low matriptase activity in ARIH, phenocopied in ST14 hypomorphic mice. Abstract: the G827R matriptase has strongly reduced activity, and hypomorphic mice reproduce the human phenotype. Quote: "Biochemical analysis of ST14 hypomorphic epidermis revealed reduced prostasin proteolytic activation".

**18843291.** Alef T, Torres S, Hausser I. J Invest Dermatol, 2009. Title: "Ichthyosis, follicular atrophoderma, and hypotrichosis caused by mutations in ST14 is associated with impaired profilaggrin processing." Abstract: two consanguineous families had ST14 mutations, with loss of matriptase in keratinocytes. Quote: "reduced proteolytic activation of prostasin, and disturbed processing of profilaggrin".

**18445049.** Avrahami L, Maas S, Pasmanik-Chor M. Clin Genet, 2008. Title: "Autosomal recessive ichthyosis with hypotrichosis syndrome: further delineation of the phenotype." Abstract: a second family with a novel homozygous mutation (p.M1I), with a milder phenotype and no tooth abnormalities. Quote: "carries a homozygous novel mutation, p.M1I".

**19389929.** Szabo R, Kosa P, List K. Am J Pathol, 2009. Title: "Loss of matriptase suppression underlies spint1 mutation-associated ichthyosis and postnatal lethality." Abstract: in Spint1-deficient mice, low matriptase levels rescued survival. Quote: "This study identifies matriptase suppression as an essential function of HAI-1 in postnatal tissue homeostasis."

**29208051.** Youssefian L, Touati A, Saeidian AH. Orphanet J Rare Dis, 2017. Title over the quoting limit: a novel ST14 mutation at a functionally significant residue. Abstract: targeted sequencing of 180 ichthyosis patients found a homozygous p.Asp482Asn variant. Quote: "provides clinical evidence of the importance of the Asp482 amino acid".

**30982314.** Taghavi-Basmenj M, Razipour M, Davoudi-Dehaghani E. Dermatol Online J, 2019. Title: "Identification of a novel mutation in the ST14 gene in an Iranian family with ichthyosis and hypotrichosis." Abstract: whole-exome sequencing found a novel nonsense variant, c.1243C>T (p.Gln415Ter), in exon 11 of ST14, which co-segregated with disease.

**29611532.** Ahmad F, Ahmed I, Nasir A. Eur J Dermatol, 2018. Title over the quoting limit: a disease-causing novel missense mutation in ST14 in a consanguineous family. Abstract: a novel homozygous variant, c.1315G>A (p.Gly439Ser), was found by homozygosity mapping and Sanger sequencing. Quote: "a novel homozygous missense variant (c.1315G>A, p.Gly439Ser)".

**26596219.** Neri I, Virdi A, Tortora G. J Dermatol Sci, 2016. Title over the quoting limit: a novel p.Glu519Gln missense mutation in ST14 with literature review. The PubMed record has no abstract.

**28235824.** Bauer A, Hiemesch T, Jagannathan V. G3 (Bethesda), 2017. Title: "A Nonsense Variant in the ST14 Gene in Akhal-Teke Horses with Naked Foal Syndrome." Abstract: naked foal syndrome is an autosomal recessive trait caused by a nonsense variant in ST14. Quote: "The affected horses were homozygous for ST14:c.388G>T, a nonsense variant".

**25308318.** Takeichi T, Nanda A, Aristodemou S. Br J Dermatol, 2015. Title: "Whole-exome sequencing diagnosis of two autosomal recessive disorders in one family." Abstract: a novel ST14 splice-site variant in a Kuwaiti girl, with a POMT1 variant in her siblings. Quote: "a new homozygous splice-site mutation in ST14 (IVS5+1G>A)".

**41798161.** Elhofy N, Almukhaimar SK, Alyaseen SY. JAAD Case Rep, 2026. Title: "ST14 syndromic epidermal differentiation disorder: A case report of a homozygous recessive variant with photosensitivity." The PubMed record has no abstract.

**35964051.** Serra G, Memo L, Cavicchioli P. Ital J Pediatr, 2022. Title: "Novel mutations of the ABCA12, KRT1 and ST14 genes in three unrelated newborns showing congenital ichthyosis." Abstract: three newborns with congenital ichthyoses, each with a novel mutation. Quote: "identified three novel mutations of the ABCA12, KRT1 and ST14 genes".

**31168818.** Simpson JK, Martinez-Queipo M, Onoufriadis A. Br J Dermatol, 2020. Title: "Genotype-phenotype correlation in a large English cohort of patients with autosomal recessive ichthyosis." Abstract: 146 cases, with ST14 among the 13 genes implicated. Quote: "Pathogenic biallelic mutations were found in 83% of cases".

**36262015.** Supsrisunjai C, Bunnag T, Chaowalit P. Pediatr Dermatol, 2023. Title: "Clinical and molecular characteristics of autosomal recessive congenital ichthyosis in Thailand." Abstract: 33 patients, with ST14 pathogenic variants in 1 case (3%). Quote: "ABCA12 42.4% (14/33), NIPAL4 24.2% (8/33)".

**17978729.** Dereure O. Ann Dermatol Venereol, 2007. Title: "[Recessive autosomal ichthyosis with hypotrichosis with mutation in the ST14 gene]." French article. The PubMed record has no abstract.

## Part 2: Searches

**(a) matriptase AND (knockout OR deficient) AND (epidermal barrier OR hair follicle).** Count 8. Top 2 in returned order:
- **33486722.** Lu DD, Gu Y, Li SA. Hum Cell, 2021. Title: "Targeted deletion of HAI-1 increases prostasin proteolysis but decreases matriptase proteolysis in human keratinocytes." Abstract: HAI-1 deficiency raises prostasin proteolysis but suppresses matriptase proteolysis. Quote: "Matriptase proteolysis is, however, unexpectedly suppressed by HAI-1 deficiency".
- **23900022.** Chen YW, Wang JK, Chou FP. J Invest Dermatol, 2014. Title: "Matriptase regulates proliferation and early, but not terminal, differentiation of human keratinocytes." Abstract: matriptase is expressed mainly in basal and spinous cells. Quote: "matriptase deficiency in HaCaT cells modestly reduces cell proliferation".

**(b) matriptase prostasin activation epidermis.** Count 16. Top 2 in returned order:
- **39730982.** Weiting L, Kawaguchi M, Fukushima T. Hum Cell, 2024. Title over the quoting limit: HAI-1 loss upregulates MMP-9 and degrades the epidermal basement membrane. Abstract: HAI-1 loss raises MMP-9 through NF-κB and partly disrupts the basement membrane. Quote: "Spint1-deleted epidermis exhibited partially disrupted epidermal basement-membrane structures".
- **35787912.** Liao AH, Chen YC, Chen CY. J Control Release, 2022. Title: "Mechanisms of ultrasound-microbubble cavitation for inducing the permeability of human skin." Abstract: ultrasound-microbubble treatment increases matriptase activity and disrupts junctions. Quote: "US-MB enhanced TDD via disruption of epidermal cell-cell junctions and increased matriptase activity".

**(c) Scharschmidt matriptase microbiota.** Count 1: PMID 19387477.
- Scharschmidt TC, List K, Grice EA. J Invest Dermatol, 2009. Title: "Matriptase-deficient mice exhibit ichthyotic skin with a selective shift in skin microbiota." Abstract: St14 hypomorphic mice show a shift in skin bacteria, with less Pseudomonas and more Corynebacterium and Streptococcus. Quote: "St14(hypo/-) mice have a selective shift in resident skin microbiota".

**(d) naked foal syndrome.** Count 1: PMID 28235824, already reported above.

## Final URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=17273967,17940283,18843291,18445049
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=19389929,29208051,30982314,29611532
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=26596219,28235824,25308318,41798161
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=35964051,31168818,36262015,17978729
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=33486722,23900022,39730982,35787912,19387477
- Searches: esearch for (a), (b), (c), and (d), with the terms as given in your message (retmax=20)

Gathering ST14 literature; a couple more lookups (Orphanet identifiers, knockout mouse, review), then writing the report.

# Ichthyosis-Hypotrichosis Syndrome (ST14-related ARCI11): Research Report

**Scope.** This report covers MONDO:0011218 / OMIM:602400, the autosomal recessive syndrome caused by biallelic variants in **ST14**. ST14 encodes matriptase, a type II transmembrane serine protease; its gene record is OMIM 606797, as cited in PMID 29611532. The report treats ARIH (autosomal recessive ichthyosis with hypotrichosis) and IFAH (ichthyosis, follicular atrophoderma, hypotrichosis, hypohidrosis) as one condition, because OMIM 602400 covers both (PMID 29611532).

**How the sources were checked.**
- PubMed records were pulled through NCBI E-utilities. Each PMID below was checked against its PubMed esummary or efetch record.
- The abstract retrieval tool capped quotes at about 125 characters, so quotes are short excerpts, not whole abstracts.
- OMIM returned HTTP 403, so I could not read the OMIM clinical synopsis directly.
- I could not query ClinVar, gnomAD, HPO, MGI or GTR directly. Ontology IDs below are my suggestions for curation, not values pulled from those databases. Verify them before loading.

---

## 1. Disease Information

**Overview.** This is a rare autosomal recessive congenital ichthyosis (ARCI) caused by biallelic loss-of-function or hypomorphic **ST14** variants. Its main features are:
- generalized ichthyosis, sometimes seen at birth;
- diffuse, non-scarring hypotrichosis, with sparse, curly or woolly, light-coloured scalp hair and sparse eyebrows and eyelashes;
- variable additional signs: follicular atrophoderma, photophobia or corneal involvement, tooth anomalies, and hypohidrosis.

It was first defined in a consanguineous Israeli-Arab family (Basel-Vanagaite et al., *Am J Hum Genet* 2007; **PMID 17273967**). A key abstract finding is that ARIH is caused by "a missense mutation, G827R, in the highly conserved peptidase S1-S6 domain."

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0011218 | as given in the template |
| OMIM (phenotype) | 602400 | ARCI11; covers ARIH and IFAH (PMID 29611532) |
| OMIM (gene) | 606797 (ST14) | PMID 29611532 |
| Orphanet | ORPHA:91132 | from the Phenodis mirror of Orphanet (https://iegext02.helmholtz-munich.de/phenodis/disease/show/7155). The mirror lists OMIM 610765, which appears to be an older or merged OMIM number. Check against orpha.net. |
| KEGG Disease | H00739, "Ichthyosis with hypotrichosis" | https://www.kegg.jp/entry/H00739 |
| ICD-10 | Q80.8 (other congenital ichthyosis) | suggested, not retrieved |
| ICD-11 | EC20.2 family (autosomal recessive congenital ichthyosis) | suggested, not retrieved |
| MeSH | Ichthyosis, Lamellar / Hypotrichosis | approximate terms; no specific MeSH heading retrieved |

**Synonyms.** ARCI11; ARIH; IHS; IFAH; ichthyosis–follicular atrophoderma–hypotrichosis(–hypohidrosis) syndrome. A recent case report also uses the label "ST14 syndromic epidermal differentiation disorder" (Elhofy et al., *JAAD Case Rep* 2026; **PMID 41798161**). That name follows the newer "epidermal differentiation disorder" nomenclature.

**Data source type.** The evidence is aggregated from individual case and family reports (fewer than about 15 families) and from model-organism studies. There are no EHR or registry cohorts.

---

## 2. Etiology

**Causal factors**
- The cause is genetic: homozygous or compound heterozygous **ST14** variants that reduce matriptase proteolytic activity.
- The founding variant p.Gly827Arg has "strongly reduced" activity. ST14 hypomorphic mice reproduce the disease (List et al., *J Biol Chem* 2007; **PMID 17940283**).

**Genetic risk factors**
- Biallelic ST14 variants, with homozygosity enriched by consanguinity. Nearly all reported families are consanguineous:
  - Israeli-Arab (PMID 17273967)
  - Israeli family with p.M1I (PMID 18445049)
  - Kuwaiti or Bedouin (PMID 25308318)
  - Iranian (PMIDs 29208051, 30982314)
  - Pakistani (PMID 29611532)
  - Romanian (PMID 26596219, per PMID 29611532)
- No susceptibility loci, GWAS signals or modifier genes have been reported.

**Environmental risk factors.** None are known. Photosensitivity was described in a 2026 case (PMID 41798161), but that is a phenotype, not a cause.

**Protective factors.** None reported in humans.
- In mice, lowering matriptase protects against *Spint1* (HAI-1) deficiency. This is the reverse condition: matriptase that is not held in check by its inhibitor. Szabo et al. 2009 (**PMID 19389929**) concluded that "matriptase suppression [is] an essential function of HAI-1 in postnatal tissue homeostasis."

**Gene–environment interactions.** None documented. One plausible interaction: matriptase-deficient mouse skin carries a shifted microbiome (PMID 19387477; see Section 6). Whether this matters in human disease has not been tested.

---

## 3. Phenotypes

Frequencies are qualitative because the total cohort is very small (about 10–15 families). The comparative table in Ahmad et al. 2018 (**PMID 29611532**, *Eur J Dermatol*) contrasts the Pakistani family with the families in PMIDs 17273967 and 18445049.

| Phenotype | Suggested HPO | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Generalized ichthyosis / scaling (vernix-like scaling at birth in some) | HP:0008064 Ichthyosis; HP:0040162 Orthokeratotic hyperkeratosis | Congenital / neonatal | ~All | 17273967, 18445049, 29611532 |
| Collodion membrane | HP:0012334 (verify ID) | Birth | Occasional; absent in the Pakistani family | 29611532 |
| Diffuse non-scarring hypotrichosis of scalp | HP:0001006 Hypotrichosis | Congenital / infancy | ~All | 17273967, 29611532 |
| Sparse eyebrows / eyelashes | HP:0045075; HP:0000653 | Infancy | ~All three compared families | 29611532 |
| Sparse body hair | HP:0002231 (verify) | Infancy | All three compared families | 29611532 |
| Light-coloured, curly, coarse or woolly hair | HP:0002224 Woolly hair; HP:0002286 Fair hair | Childhood | Curly or coarse in all three families; woolly hair new in the Pakistani family | 29611532 |
| Follicular atrophoderma | HP:0007561 (verify) | Childhood | IFAH families (PMID 18843291); absent in the Pakistani family | 18843291, 29611532 |
| Hypohidrosis | HP:0000966 | Childhood | IFAH families | 18843291 |
| Photophobia / corneal opacity | HP:0000613; HP:0007957 | Childhood | Original family only | 29611532 table (re: 17273967) |
| Blepharitis | HP:0000498 | Childhood | Avrahami family only | 18445049 |
| Tooth anomalies (notching) | HP:0006482 Abnormality of dental morphology | Childhood | Original family; absent with p.M1I | 18445049, 29611532 |
| Photosensitivity | HP:0000992 | — | Single 2026 case | 41798161 |

**Severity.** Severity varies; milder disease is seen with some alleles:
- p.M1I gave a "milder phenotype" with no tooth abnormalities (PMID 18445049).
- The homozygous nonsense allele p.Gln415Ter gave a mild phenotype (PMID 30982314).

**Progression.** The skin and hair findings are lifelong. The original families reported that hair improved somewhat with age, but I could not retrieve a quote supporting this, so treat it as unverified.

**Quality of life.** No disease-specific quality-of-life studies were found. Expected burdens, by analogy with other ARCI, are cosmetic and psychosocial impact from scaling and alopecia, heat intolerance from hypohidrosis, and photophobia.

---

## 4. Genetic / Molecular Information

**Gene**
- **ST14**, suppression of tumorigenicity 14 (matriptase / MT-SP1); chromosome 11q24.3. The disease locus was mapped to 11q24.3-q25 (PMID 17273967).
- HGNC:11344 (suggested, not verified in this session).
- Protein domains: a signal-anchor transmembrane domain, a SEA domain, two CUB domains, four LDLRA repeats, and a C-terminal trypsin-like serine protease domain.

**Reported pathogenic variants** (all germline and biallelic; no somatic role)

| Variant | Type | Domain / effect | Phenotype | Origin | PMID |
|---|---|---|---|---|---|
| c.2479G>A p.Gly827Arg | Missense | Peptidase S1 domain; strongly reduced activity | ARIH | Israeli-Arab | 17273967, 17940283 |
| p.Met1Ile (p.M1I) | Start-loss | Initiation codon | Milder ARIH, no tooth anomalies | Israeli | 18445049 |
| IVS17+1G>A; p.Leu678Phefs*84 | Splice; frameshift | Loss of function | IFAH | Consanguineous families, as named in PMID 29611532 | 18843291 |
| IVS5+1G>A | Splice-donor | Loss of function | ARIH | Kuwaiti (Bedouin) girl, diagnosed by WES | 25308318 |
| p.Glu519Gln | Missense | — | IFAH | Romanian | 26596219 |
| c.1444G>A p.Asp482Asn | Missense | Ligand-binding / LDLRA region | Ichthyosis-hypotrichosis | Iranian | 29208051 |
| c.1315G>A p.Gly439Ser | Missense | Second CUB domain | ARIH with woolly hair | Pakistani | 29611532 |
| c.1243C>T p.Gln415Ter | Nonsense, exon 11 | Presumed NMD | Mild | Iranian | 30982314 |
| Novel variants in single neonates or cohorts | Various | — | Congenital ichthyosis | Italy; Thailand (1/33 ARCI); England (ARCI cohort) | 35964051, 36262015, 31168818 |

A further homozygous variant was reported with photosensitivity in 2026 (PMID 41798161; no abstract available).

**Supporting quotes**
- PMID 29208051: the case "provides clinical evidence of the importance of the Asp482 amino acid".
- PMID 29611532: "a novel homozygous missense variant (c.1315G>A, p.Gly439Ser)". The variant was absent from ExAC and from 377 Pakistani controls.

**ACMG classification and ClinVar.** Not retrieved. Most of these variants are reported as pathogenic in the literature.

**Allele frequency.** All reported alleles are private or very rare. p.Gly439Ser was absent from ExAC (PMID 29611532). No gnomAD lookup was done.

**Functional consequence.** Loss of function or hypomorphic. The mechanism is not dominant-negative: heterozygous carriers are unaffected.

**Modifiers, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

Not applicable as causes. No toxins, lifestyle factors or infectious agents cause the disease.

One microbial finding is relevant: St14 hypomorphic mice "have a selective shift in resident skin microbiota", with less *Pseudomonas* and more *Corynebacterium* and *Streptococcus* (Scharschmidt et al., *J Invest Dermatol* 2009; **PMID 19387477**). This is a downstream effect, not a cause.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic ST14 variants (missense, start-loss, splice, nonsense or frameshift) **lead to** absent or catalytically weak matriptase in keratinocytes and hair follicles. Demonstrated in patient skin and keratinocytes (PMIDs 17940283, 18843291).
2. Loss of matriptase activity **results in** failure to activate the prostasin zymogen (PRSS8/CAP1).
   - Demonstrated in matriptase-null mice: prostasin "was exclusively found in the zymogen form" (Netzel-Arnett et al., *J Biol Chem* 2006; PMID 16980306).
   - Demonstrated in patient keratinocytes: "reduced proteolytic activation of prostasin" (PMID 18843291).
3. The defective matriptase–prostasin cascade **leads to** abnormal profilaggrin processing into filaggrin monomers. Shown in patients (PMID 18843291) and in hypomorphic mice (PMID 17940283).
   - **Branch A, epidermis:** reduced filaggrin and natural moisturizing factor, together with impaired degradation of corneodesmosomes, **result in** retention hyperkeratosis and defective desquamation. The original paper reported "marked skin hyperkeratosis due to impaired degradation of the stratum corneum corneodesmosomes" (PMID 17273967). That corneodesmosome retention comes specifically from the prostasin and filaggrin steps is inferred.
   - **Branch B, hair follicle:** matriptase deficiency **results in** follicular hypoplasia and abnormal hair shafts, giving hypotrichosis and brittle, sparse hair.
     - Null mice show "generalized follicular hypoplasia, absence of erupted vibrissae" (List et al., *Oncogene* 2002; PMID 12032844).
     - Hypomorphic mice show "brittle, thin, uneven, and sparse hair" (PMID 17940283).
   - **Branch C, other ectodermal structures:** tooth defects in hypomorphic mice (PMID 17940283) and in the original family; follicular atrophoderma; hypohidrosis. The steps in between are not characterised.
4. Barrier impairment **leads to** increased transepidermal water loss and a changed skin microbiome (PMID 19387477). Complete loss of matriptase in mice is lethal within 48 hours of birth from barrier failure (PMID 12032844). Human hypomorphic or null alleles are compatible with life; why is not fully explained, though residual activity is likely for missense alleles.

**Regulation.** HAI-1 (SPINT1) inhibits matriptase. Unchecked matriptase causes the opposite pathology, ichthyosis with lethality, which is rescued by lowering matriptase (PMID 19389929). The epidermal protease cascades are reviewed in Sotiropoulou et al. 2022 (PMID 35218558).

**Suggested ontology terms**
- GO biological processes: GO:0008544 epidermis development; GO:0030216 keratinocyte differentiation; GO:0031069 hair follicle morphogenesis; GO:0016485 protein processing; GO:0061436 establishment of skin barrier; GO:0031424 keratinization.
- GO molecular function: GO:0004252 serine-type endopeptidase activity.
- Cell types: CL:0000312 keratinocyte; CL:0002187 basal cell of epidermis; CL:0002346 hair follicle matrix keratinocyte (verify); CL:0000362 epidermal cell.

**Omics.** No human transcriptomic, proteomic or lipidomic datasets were identified.

---

## 7. Anatomical Structures Affected

- **Primary:** skin (UBERON:0002097); epidermis and stratum corneum (UBERON:0001003, UBERON:0002027); hair follicle (UBERON:0002073); scalp hair, eyebrow and eyelash (UBERON:0001037 and related).
- **Secondary:** eye, including cornea (UBERON:0000964); teeth (UBERON:0001091); sweat glands (UBERON:0001820).
- **Cellular:** matriptase is expressed mainly in basal and spinous keratinocytes (Chen et al., *J Invest Dermatol* 2014; PMID 23900022). Its loss "modestly reduces cell proliferation" in HaCaT cells.
- **Subcellular:** plasma membrane (GO:0005886), cell surface (GO:0009986), extracellular space.
- **Distribution:** bilateral and generalized; scaling may be most marked on the lower back (PMID 29611532).

---

## 8. Temporal Development

- **Onset:** congenital or neonatal.
- **Course:** chronic and lifelong.
- **Stages, remission and critical periods:** no defined stages, no spontaneous remission, and no natural-history studies.
- **Most vulnerable period:** the neonatal period (barrier failure, collodion membrane), by analogy with ARCI.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive. Variants are homozygous in consanguineous families and segregation has been confirmed (PMIDs 17273967, 29611532, 30982314).
- **Penetrance:** appears complete for the core skin and hair features.
- **Expressivity:** variable, ranging from the full IFAH picture to mild ichthyosis with hypotrichosis.
- **Not reported:** anticipation, germline mosaicism.
- **Founder effects:** none established. Each variant is private to one family.
- **Prevalence:** fewer than 1 in 1,000,000.
  - Orphanet (mirror) lists the frequency as case counts only.
  - In cohorts, ST14 explained 1 of 33 Thai ARCI cases (3%; PMID 36262015) and was one of 13 genes in an English cohort of 146 ARCI cases (PMID 31168818).
- **Geography:** Middle East (Israeli-Arab, Bedouin/Kuwaiti, Iranian), South Asia (Pakistan), Europe (Romania, Italy, England, Turkey) and Southeast Asia (Thailand).
- **Sex ratio:** no sex bias is expected; both sexes are affected.
- **Carrier frequency:** unknown.

---

## 10. Diagnostics

- **Clinical diagnosis:** congenital ichthyosis plus hypotrichosis, with or without follicular atrophoderma, photophobia, tooth anomalies or hypohidrosis.
- **Histology and electron microscopy:**
  - Orthokeratotic hyperkeratosis.
  - Retained corneodesmosomes in the stratum corneum (PMID 17273967).
  - Abnormal filaggrin and profilaggrin processing shown on immunoblot or immunostaining (PMID 18843291).
  - Hair microscopy (trichogram) may show abnormal, thin, uneven shafts (mouse data, PMID 17940283).
- **Genetic testing:**
  - ARCI or ichthyosis multigene panels that include ST14, or exome sequencing.
  - WES was diagnostic in PMIDs 25308318 and 30982314.
  - Targeted panel sequencing of 180 ichthyosis patients identified the p.Asp482Asn case (PMID 29208051).
  - Homozygosity mapping is useful in consanguineous families.
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - Other ARCI genes: TGM1, ALOX12B, ALOXE3, NIPAL4, ABCA12, CYP4F22.
  - Ichthyosis with hypotrichosis and sclerosing cholangitis (NISCH; CLDN1).
  - IHSC and trichothiodystrophy (photosensitivity, brittle sulfur-deficient hair).
  - Netherton syndrome (SPINK5; hair-shaft defects).
  - Ichthyosis follicularis–atrichia–photophobia (IFAP; MBTPS2).
  - Ectodermal dysplasias.
  - The review of ichthyoses with prominent hair abnormalities is Rasheed et al. 2017 (PMID 28913623).
- **Screening:** no newborn screening. Cascade carrier testing is possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- No mortality attributable to the disease has been reported in humans, and the lifespan is presumed normal. This contrasts with neonatal death in matriptase-null mice (PMID 12032844).
- Morbidity is cosmetic and psychosocial (alopecia, scaling), plus heat intolerance from hypohidrosis and ocular symptoms from photophobia.
- No quality-of-life instruments, survival data or prognostic biomarkers have been studied. Severity appears to depend on the allele (milder with p.M1I and p.Gln415Ter).

---

## 12. Treatment

There is no disease-specific therapy, no clinical trial (none found on ClinicalTrials.gov) and no gene therapy. Management follows ARCI practice; no ST14-specific efficacy data exist.

| Approach | NCIT suggestion |
|---|---|
| Emollients and keratolytics (urea, lactic acid, salicylic acid; caution in infants) | Topical therapy (C38304 "Topical"; verify) |
| Systemic retinoids (acitretin) for severe scaling (off-label; class-based) | Acitretin (C61622; verify) |
| Neonatal care: humidified incubator, infection and fluid monitoring | Supportive care (C15292; verify) |
| Photoprotection and ophthalmology review for photophobia | — |
| Dental care; heat avoidance for hypohidrosis | — |
| Hair: cosmetic measures, wigs | — |

Pharmacogenomics: not applicable.

Possible future directions, not yet tested: restoring the matriptase–prostasin–filaggrin axis, and topical protein or gene replacement.

---

## 13. Prevention

- **Primary prevention:** genetic counselling for consanguineous families; carrier testing; prenatal diagnosis or preimplantation genetic testing (PGT-M) once the familial variants are known. The recurrence risk is 25% per pregnancy for carrier parents.
- **Tertiary prevention:** barrier care, avoiding overheating, photoprotection and eye care.
- **Not applicable:** vaccines, public-health or environmental measures.

---

## 14. Other Species / Natural Disease

- **Horse** (*Equus caballus*, NCBITaxon:9796): naked foal syndrome in Akhal-Teke horses (VBO term for the breed not retrieved). It is autosomal recessive, and "the affected horses were homozygous for ST14:c.388G>T, a nonsense variant" (Bauer et al., *G3* 2017; **PMID 28235824**).
  - Affected foals are born largely hairless, with ichthyotic or scaly skin, and typically die within the first months.
  - This is a natural large-animal counterpart to human ARCI11 and is listed in OMIA (entry not retrieved).
- **Orthologs:** mouse *St14* and zebrafish *st14a/st14b*. Zebrafish matriptase drives epidermal pre-neoplasia when its inhibitor is deficient (PMID 37566613). The mechanism is conserved across vertebrates.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Phenotype | Recapitulation | PMID |
|---|---|---|---|
| *St14*−/− mouse | Death within 48 h of birth; malformed stratum corneum; loss of inward and outward barrier; follicular hypoplasia; thymocyte apoptosis | Too severe (lethal) | 12032844 |
| *St14* hypomorphic mouse (about 100-fold lower epidermal mRNA), including hypo/− | Viable and fertile; "hyperproliferative and retention ichthyosis", hypotrichosis, tooth defects; reduced prostasin activation and profilaggrin processing; shifted microbiota | Strong phenocopy of ARIH | 17940283, 19387477 |
| *Spint1*−/− on the *St14* hypomorphic background | Rescues HAI-1-deficiency lethality and ichthyosis | Models the inhibitor axis | 19389929 |
| Zymogen-locked matriptase knock-in | Viable, with barrier function | Separates zymogen from active-enzyme functions | (reported in search summaries; PMID not retrieved) |
| *Prss8* (prostasin) models | Distinct developmental roles of zymogen and active prostasin | Downstream effector | 26719335 |
| HaCaT / human keratinocyte knockdown | Reduced proliferation; early differentiation affected | In vitro | 23900022 |
| Patient keratinocytes | Loss of matriptase; impaired prostasin and profilaggrin processing | Human ex vivo | 18843291 |
| Zebrafish *st14a* (with *hai1a* mutants) | Epidermal pathology from matriptase that is not inhibited | Gain-of-activity axis | 37566613 |

**Limitations.** Hypomorphic mice do not fully replicate the human ocular and sweat-gland features, and mouse pelage differs from human scalp hair. Mouse model resources: MGI/IMSR (*St14* alleles; specific accession numbers not retrieved).

---

## Key References (PMIDs checked against PubMed records in this session)

- 17273967 — Basel-Vanagaite L et al., *Am J Hum Genet* 2007 (discovery of the ST14 G827R variant)
- 17940283 — List K et al., *J Biol Chem* 2007 (low activity; hypomorphic mouse phenocopy)
- 18843291 — Alef T et al., *J Invest Dermatol* 2009 (IFAH; profilaggrin processing)
- 18445049 — Avrahami L et al., *Clin Genet* 2008 (p.M1I; milder phenotype)
- 17978729 — Dereure O, *Ann Dermatol Venereol* 2007 (French commentary)
- 25308318 — Takeichi T et al., *Br J Dermatol* 2015 (IVS5+1G>A by WES)
- 26596219 — Neri I et al., *J Dermatol Sci* 2016 (p.Glu519Gln)
- 29208051 — Youssefian L et al., *Orphanet J Rare Dis* 2017 (p.Asp482Asn)
- 29611532 — Ahmad F et al., *Eur J Dermatol* 2018 (p.Gly439Ser; woolly hair)
- 30982314 — Taghavi-Basmenj M et al., *Dermatol Online J* 2019 (p.Gln415Ter)
- 31168818 — Simpson JK et al., *Br J Dermatol* 2020 (English ARCI cohort)
- 35964051 — Serra G et al., *Ital J Pediatr* 2022 (neonatal ST14 case)
- 36262015 — Supsrisunjai C et al., *Pediatr Dermatol* 2023 (Thai ARCI cohort)
- 41798161 — Elhofy N et al., *JAAD Case Rep* 2026 (ST14 with photosensitivity)
- 28913623 — Rasheed M et al., *Arch Dermatol Res* 2017 (review of ichthyoses with hair abnormalities)
- 12032844 — List K et al., *Oncogene* 2002 (matriptase-null mouse; PMID from the PubMed URL in search results)
- 16980306 — Netzel-Arnett S et al., *J Biol Chem* 2006 (matriptase–prostasin cascade; PMID from search results)
- 19389929 — Szabo R et al., *Am J Pathol* 2009 (HAI-1 / matriptase)
- 19387477 — Scharschmidt TC et al., *J Invest Dermatol* 2009 (skin microbiota)
- 23900022 — Chen YW et al., *J Invest Dermatol* 2014 (keratinocyte expression)
- 26719335 — Friis S et al., *J Biol Chem* 2016 (prostasin zymogen vs. active)
- 35218558 — Sotiropoulou G et al., *J Pathol* 2022 (epidermal proteolytic cascades review)
- 37566613 — Hatzold J et al., *PLoS Genet* 2023 (zebrafish matriptase)
- 28235824 — Bauer A et al., *G3* 2017 (Akhal-Teke naked foal syndrome)

**Web sources:**
- PMC1821100: https://pmc.ncbi.nlm.nih.gov/articles/PMC1821100
- PMC8240033: https://pmc.ncbi.nlm.nih.gov/articles/PMC8240033
- PMC5717823: https://pmc.ncbi.nlm.nih.gov/articles/PMC5717823
- KEGG H00739: https://www.kegg.jp/entry/H00739
- Phenodis/Orphanet mirror: https://iegext02.helmholtz-munich.de/phenodis/disease/show/7155
- Matriptase-null paper: https://pubmed.ncbi.nlm.nih.gov/12032844/
- Hypomorphic mouse paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC2684167

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 22 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 13 |
| Terms whose name was checked | 9 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011218` (2 mentions) - the report calls it "MONDO"; MONDO calls it **autosomal recessive congenital ichthyosis 11**
- `HP:0012334` (1 mention) - the report calls it "verify ID"; HP calls it **Extrahepatic cholestasis**
- `HP:0002231` (1 mention) - the report calls it "verify"; HP calls it **Sparse body hair**
- `HP:0007561` (1 mention) - the report calls it "verify"; HP calls it **obsolete Telangiectases in sun-exposed and nonexposed skin**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0001006` (obsolete Hypotrichosis) (1 mention) - replaced by `HP:0008070`
- `HP:0007561` (obsolete Telangiectases in sun-exposed and nonexposed skin) (1 mention) - replaced by `HP:0100585`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002097` (1 mention) - the report calls it "Primary:** skin"; UBERON calls it **skin of body**, and lists "entire skin" among its other names
- `GO:0005886` (1 mention) - the report calls it "Subcellular:** plasma membrane"; GO calls it **plasma membrane**, and lists "cellular membrane" among its other names

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000613` (1 mention)
- `GO:0031069` (1 mention)
- `GO:0016485` (1 mention)
- `GO:0061436` (1 mention)
- `CL:0002187` (1 mention)
- `CL:0000362` (1 mention)
- `UBERON:0001003` (1 mention)
- `UBERON:0002027` (1 mention)
- `UBERON:0001037` (1 mention)
- `UBERON:0001091` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0031424` (1 mention)
- `CL:0002346` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0000964` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.