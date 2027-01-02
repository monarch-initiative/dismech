---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T06:37:11.867499'
end_time: '2026-12-30T06:44:29.754513'
duration_seconds: 437.89
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Spinocerebellar Ataxia 13
  mondo_id: MONDO:0013905
  category: Mendelian
  causal_genes: GRM1
  omim_id: OMIM:614831
  synonyms: GRM1 autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus
    - oculomotor apraxia syndrome; GRM1 autosomal recessive cerebellar ataxia-pyramidal
    signs-nystagmus-oculomotor apraxia syndrome; SCAR13; autosomal recessive cerebellar
    ataxia - pyramidal signs - nystagmus - oculomotor apraxia syndrome caused by mutation
    in GRM1; autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor
    apraxia syndrome caused by mutation in GRM1; autosomal recessive congenital cerebellar
    ataxia due to metabotropic glutamate receptor 1 deficiency; autosomal recessive
    spinocerebellar ataxia type 13; spinocerebellar ataxia, autosomal recessive type
    13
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
  web_search_requests: 8
  num_turns: 17
  total_cost_usd: 1.232624945
  session_id: 7e2a96f8-767d-42ba-b2cd-bb31ac8b4c70
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 129
  retrieval_calls: 127
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 13
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:22901947
  - PMID:30190524
  relevance_assessed: 22
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 79
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 37
  labels_variant: 3
  not_configured: 5
  not_configured_terms:
  - OMIM:614831
  - ORPHA:324262
  - DOID:0080062
  - MGI:1351338
  - MGI:3664783
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Spinocerebellar Ataxia 13
- **MONDO ID:** MONDO:0013905 (if available)
- **Causal gene(s):** GRM1
- **OMIM:** OMIM:614831
- **Synonyms:** GRM1 autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus - oculomotor apraxia syndrome; GRM1 autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor apraxia syndrome; SCAR13; autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus - oculomotor apraxia syndrome caused by mutation in GRM1; autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor apraxia syndrome caused by mutation in GRM1; autosomal recessive congenital cerebellar ataxia due to metabotropic glutamate receptor 1 deficiency; autosomal recessive spinocerebellar ataxia type 13; spinocerebellar ataxia, autosomal recessive type 13
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Spinocerebellar Ataxia 13** covering all of the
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

I have the core SCAR13 papers. Now I'm getting the remaining case reports, the mouse model data and the ontology IDs.

# Autosomal Recessive Spinocerebellar Ataxia 13 (SCAR13; MONDO:0013905; OMIM:614831): GRM1‑related disease

**How this was researched:** I searched for the disease using the given identifiers: MONDO:0013905, OMIM:614831 and the causal gene **GRM1** (HGNC:4593, glutamate metabotropic receptor 1). GRM1 encodes metabotropic glutamate receptor 1 (mGluR1/mGlu1). Heterozygous GRM1 variants cause a separate dominant disease, SCA44 (OMIM 617691). It appears here only for comparison. Direct PubMed, Orphanet and Springer pages were blocked by cookie walls or bot checks. Data came from PMC full texts, Europe PMC abstracts, MedGen, MGI, OLS4 and HGNC. Some publishers' copyright limits meant most abstract text could be quoted only as short fragments. Sections that could not be supported from retrieved sources say so.

---

## 1. Disease information

**Overview.** SCAR13 is a very rare autosomal recessive neurodevelopmental cerebellar ataxia. It is caused by biallelic loss‑of‑function variants in **GRM1** (6q24.3; NCBI Gene 2911).
- MedGen's OMIM‑derived definition describes SCAR13 as "an autosomal recessive neurologic disorder" ([MedGen 766730](https://www.ncbi.nlm.nih.gov/medgen/766730)). Its features are:
  - delayed psychomotor development beginning in infancy
  - mild to profound intellectual impairment
  - poor or absent speech
  - gait and stance ataxia
  - hyperreflexia
  - eye‑movement abnormalities in most patients
  - cerebellar atrophy and ventriculomegaly on MRI
- The disease was first described in Roma patients from Bulgaria: "Autosomal-recessive congenital cerebellar ataxia was identified in Roma patients" ([Guergueltcheva et al. 2012, PMID 22901947](https://pmc.ncbi.nlm.nih.gov/articles/PMC3511982)).
- A 2025 report says only seven reports of this ultra‑rare ataxia had been published worldwide ([Ahmad et al. 2025, PMID 40858856](https://pmc.ncbi.nlm.nih.gov/articles/PMC12380963/)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0013905 (autosomal recessive spinocerebellar ataxia 13) | OLS4; [MedGen](https://www.ncbi.nlm.nih.gov/medgen/766730) |
| OMIM | 614831 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/766730) |
| Orphanet | ORPHA:324262, "Autosomal recessive congenital cerebellar ataxia due to MGLUR1 deficiency" | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/766730); [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4859) |
| UMLS | C3553816 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/766730) |
| DOID | DOID:0080062 | [MGI](https://www.informatics.jax.org/disease/614831) |
| ICD‑10 | G11.1 (early‑onset cerebellar ataxia); from an Orphanet mirror, not checked against Orphanet itself | [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4859) |
| ICD‑11, MeSH | Not retrieved; no disease‑specific MeSH descriptor found | — |

**Synonyms.** SCAR13; spinocerebellar ataxia, autosomal recessive 13; autosomal recessive congenital cerebellar ataxia due to mGluR1 (MGLUR1) deficiency; GRM1 autosomal recessive cerebellar ataxia–pyramidal signs–nystagmus–oculomotor apraxia syndrome (Orphanet grouping).

The "oculomotor apraxia" in that Orphanet name is not well supported by the primary reports. The original cohort reported nystagmus, hypometric saccades, esotropia and ptosis, but not oculomotor apraxia (PMID 22901947).

**Source of information.** All knowledge comes from aggregated case reports and small family series, about 30 patients in total. There are no EHR or registry data.

---

## 2. Etiology

**Causal factors.**
- The cause is genetic: biallelic, mostly null (truncating or splice) or loss‑of‑function missense GRM1 variants.
- Watson et al. described the recessive alleles as "likely loss-of-function mutations" ([Watson et al. 2017, PMID 28886343](https://pmc.ncbi.nlm.nih.gov/articles/PMC5591020)).

**Genetic risk factors.**
- Parental consanguinity or an endogamous population (see §9) is the main risk factor.
- No susceptibility loci or GWAS signals are known.
- No modifier genes are established in humans. In mice, loss of *Grm5* (HGNC:4597, GRM5) partly rescues the Grm1 ataxia (see §6 and §15). This is a candidate genetic modifier, but it has only been shown in mice (PMID 28982591).

**Environmental risk factors, protective factors and gene–environment interactions.** None have been reported. This is a fully genetic, congenital disorder. No protective variants were found.

---

## 3. Phenotypes

**Onset and course.** Onset is in infancy; Orphanet describes it as neonatal/infancy ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4859)). Severity varies. The course is apparently non‑progressive or slowly progressive (see §8).

**Frequency sources.** Frequencies come from two places:
- **Roma cohort:** n = 10 (PMID 22901947, Table 1).
- **Pooled:** n = 22 earlier patients, as tabulated by Ahmad et al. 2025 (PMID 40858856).

| Phenotype (type) | HPO | Frequency / characteristics | Source |
|---|---|---|---|
| Global developmental delay (sign) | HP:0001263 (Global developmental delay) | 10/10, infantile; "markedly delayed" milestones | 22901947 |
| Intellectual disability (cognitive) | HP:0001249 (Intellectual disability) | 10/10 Roma (mild 3, moderate 3, severe 3, profound 1). Severe ID in 16/22 (73%) pooled. Absent in the p.Thr824Arg patient | 22901947; 40858856; 36675067 |
| Gait/stance ataxia | HP:0002066 (Gait ataxia); HP:0002078 (Truncal ataxia) | All patients; moderate to severe. Mean SARA gait + stance score 11.9/18 | 22901947 |
| Inability to walk (there is no exact HPO match for "Unable to walk") | — | 3/10 Roma never walked; 9/15 (60%) pooled; all 4 Yousaf patients (quadrupedal gait) | 22901947; 40858856; 36140834 |
| Dysarthria / absent speech | HP:0001260 (Dysarthria); HP:0001344 (Absent speech) | 5/10 Roma never talked; dysarthria in all who speak. Speech impairment 14/22 (64%) pooled | 22901947; 40858856 |
| Dysmetria, dysdiadochokinesis, tremor | HP:0001310 (Dysmetria); HP:0002075 (Dysdiadochokinesis); HP:0001337 (Tremor) | Common, mild in the Roma cohort | 22901947 |
| Pyramidal signs: hyperreflexia, Babinski sign, spasticity | HP:0001347 (Hyperreflexia); HP:0003487 (Babinski sign); HP:0001257 (Spasticity) | Hyperreflexia 9/10, mostly in the lower limbs; spasticity 1/10. Pyramidal signs 15/15 (100%) pooled | 22901947; 40858856 |
| Gaze‑evoked horizontal nystagmus | HP:0007979 (Gaze-evoked horizontal nystagmus) | 3/10; 5/15 (33%) pooled | 22901947; 40858856 |
| Strabismus / esotropia | HP:0000486 (Strabismus); HP:0000565 (Esotropia) | Esotropia 4/10; strabismus 13/22 (59%) pooled | 22901947; 40858856 |
| Hypometric saccades | HP:0000571 (Hypometric saccades) | 4/10 | 22901947 |
| Ptosis | HP:0000508 (Ptosis) | 3/10; all 4 Yousaf patients | 22901947; 36140834 |
| Seizures | HP:0001250 (Seizure) | 2/10 Roma; 8/18 (44%) pooled | 22901947; 40858856 |
| Short stature (growth) | HP:0004322 (Short stature) | Normal in children; "markedly low" in adults (138–154 cm) | 22901947 |
| Scoliosis | HP:0002650 (Scoliosis) | 1 Yousaf patient; all 4 in family NP35 | 36140834; 40858856 |
| Polyneuropathy | HP:0001271 (Polyneuropathy) | Mild in 1/10. "Non‑progressive neuropathy" in Pakistani families | 22901947; 36140834; 41649149 |
| Axial hypotonia | HP:0008936 (Axial hypotonia) | Cabet patient; diffuse hypotonia in the Cesaroni patient | 31319223; 37831383 |
| Aggressive behaviour (behavioural) | HP:0000718 (Aggressive behavior) | 4/4 Yousaf patients | 36140834 |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | Both 2025 families; mild dysphagia (Cesaroni) | 40858856; 37831383 |
| Microcephaly / small brain | HP:0000252 (Microcephaly) | Small brain on MRI in 5/7; mild microcephaly in NP35 | 22901947; 40858856 |
| Pes planus | HP:0001763 (Pes planus) | 4/4 Yousaf patients | 36140834 |
| Cerebellar atrophy (imaging) | HP:0001272 (Cerebellar atrophy) | 7/7 imaged Roma patients; slowly progressive in the Cabet patient | 22901947; 31319223 |
| Inferior vermis hypoplasia | HP:0007068 (Inferior cerebellar vermis hypoplasia) | 3/7 | 22901947 |
| Retrocerebellar cyst | HP:0006951 (Retrocerebellar cyst) | 5/7 | 22901947 |
| Dilated fourth ventricle / ventriculomegaly | HP:0002198 (Dilated fourth ventricle); HP:0002119 (Ventriculomegaly) | Several patients | 22901947; 36675067 |

**Other.**
- Mode of inheritance: HP:0000007 (Autosomal recessive inheritance).
- Onset: HP:0003593 (Infantile onset).
- Oculomotor apraxia (HP:0000657, Oculomotor apraxia) is in the Orphanet disease name but was not documented in the primary reports retrieved.

**Quality of life.** No EQ‑5D, SF‑36 or disease‑specific QoL data were found. From the retrieved reports:
- Many patients never walk or talk.
- Adults are dependent on carers.
- Frequent falls are reported (PMID 40858856).

---

## 4. Genetic and molecular information

**Gene.** GRM1, HGNC:4593, 6q24.3, Entrez 2911. It encodes mGluR1, a class C GPCR that is "highly expressed in cerebellar Purkinje cells" (PMID 22901947).

**Reported biallelic variants**

| Variant | Transcript | Type | Zygosity / population | Classification | Reference |
|---|---|---|---|---|---|
| c.2652_2654del, p.Asn885del, in cis with c.2660+2T>G | NM_000838.3 | In‑frame deletion plus canonical donor splice variant | Homozygous; Roma (Bowlmakers), 10 patients in 5 families | Pathogenic by segregation and functional RT‑PCR. ClinVar not checked | 22901947 |
| c.1360C>T (missense; protein change likely p.Leu454Phe, inferred) | not stated | Missense | Homozygous; Azeri family, Iran, 3 patients | Not retrieved | 26308914; table in 40858856 |
| c.889C>T, p.(Arg297*) | — | Nonsense, exon 2 | Homozygous; inbred parents, 6‑year‑old boy | — | 31319223 |
| c.718G>T, p.(Gly240*) | NM_001278064.2 | Nonsense | Homozygous; Pakistani family, 4 men | PVS1, PM2 and PP3 cited; called "pathogenic"; absent from gnomAD | 36140834 |
| p.Thr824Arg (hg19 chr6:g.146720646C>G) | — | Missense in TM7 | Homozygous; Azerbaijani man | Not stated; absent from gnomAD v2/v3; CADD 26.7 | 36675067 |
| Two novel frameshifts, compound heterozygous | — | Frameshift | 8‑year‑old | — | 37831383 |
| c.1715del, p.(Asn572MetfsTer4) | NM_001278064.2 | Frameshift | Homozygous; consanguineous Pakistani family | — | 41649149 |
| c.3525_3529del, p.(Asn1176IlefsTer71) | NM_001278064.2 | Frameshift in the last exon, expected to escape NMD | Homozygous; 2 Pakistani families, 9 patients | VUS per the authors, despite citing PVS1 and PM2 | 40858856 |

Notes on the variant table:
- In the original Roma cohort, both variants were "absent from 8,821 negative controls" (PMID 22901947).
- The Cesaroni 2024 frameshifts are reported as c.1258_1297del and c.2368_2369del in the Ahmad 2025 table (PMID 40858856). The primary paper was not checked.
- The splice variant appears as "c.2666+2T>G" in the Ahmad 2025 table. The primary paper gives c.2660+2T>G.
- The Ahmad 2025 table also has an unexplained "c.718G>A" entry, possibly a transcription error.

**Germline or somatic.** All reported variants are germline.

**Functional consequences.**
- *Roma splice allele.* Exon 8 is skipped and exon 7 joins exon 9 or 10. "In ataxia cells, the expected fragments are replaced by products less than 200 bp in size." Exon 8 skipping removes the 7TM domain; the other aberrant transcripts encode receptors lacking "almost the entire intracellular tail." Expression in lymphoblastoid cells was comparable to controls (PMID 22901947).
- *Missense alleles in HEK293A cells.* "Loss‑of‑function mutations L454F and N885del reduced orthosteric affinity and efficacy, respectively." mGlu1 PAMs "restored glutamate potency in iCa2+ mobilisation for loss‑of‑function mutations" ([Wang et al. 2024, PMID 39030902](https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-39030902)).
- *Overall.* The recessive alleles cause loss of function. The dominant SCA44 alleles are instead gain‑of‑function (p.Tyr262Cys, p.Tyr792Cys) or dominant‑negative truncations (PMID 28886343).

**Not available.** Population allele frequencies beyond "absent from gnomAD", ClinVar/ClinGen classifications, modifier genes, epigenetic data and chromosomal abnormalities. No GRM1 deletions or CNVs causing SCAR13 were found.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors are reported. This section does not apply.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic GRM1 null, splice or LoF‑missense variants **lead to** absent or truncated mGluR1, or a receptor with reduced glutamate affinity or efficacy. This is shown in patient lymphoblastoid cells and HEK293 cells (PMIDs 22901947, 39030902).
2. Loss of mGluR1 in cerebellar Purkinje cells **results in** loss of Gq/PLC‑coupled glutamate signalling at parallel‑fibre–Purkinje synapses. This step is inferred in humans from receptor biology and shown in mice.
   - Relevant GO terms: GO:0007216 (G protein-coupled glutamate receptor signaling pathway); GO:0001639 (PLC activating G protein-coupled glutamate receptor activity); GO:0007200 (phospholipase C-activating G protein-coupled receptor signaling pathway).
   - Downstream messengers: CHEBI:16595 (1D-myo-inositol 1,4,5-trisphosphate) and CHEBI:29108 (calcium(2+)).
   - Ligand: CHEBI:29985 (L-glutamate(1-)).
3. The mechanism then branches:
   - **3a. Developmental branch.** Loss of signalling **leads to** failure of climbing‑fibre synapse elimination, leaving persistent multiple climbing‑fibre innervation of Purkinje cells (GO:0098883, synapse pruning). Purkinje‑cell‑specific mGluR1α rescue in null mice restored this (Ichise et al. 2000, *Science* 288:1832, [DOI 10.1126/science.288.5472.1832](https://research-explorer.ista.ac.at/record/2601); shown in mice).
   - **3b. Plasticity branch.** Loss of signalling **leads to** deficient cerebellar LTD (GO:0060292, long-term synaptic depression; GO:0048167, regulation of synaptic plasticity) and impaired motor learning. mGluR1 mutant mice show "ataxic gait and intention tremor" ([Aiba et al. 1994, *Cell* 79:377](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/41524275)) and "severe motor coordination and spatial learning deficits" ([Conquet et al. 1994, *Nature* 372:237](https://www.nature.com/articles/372237a0)). Shown in mice.
   - **3c. Compensatory branch.** Loss of mGlu1 **leads to** upregulation of mGlu5, which worsens motor dysfunction. "mGlu1 receptors in Purkinje cells suppress mGlu5 expression" (Notartomaso 2018, PMID 30190524). Genetic inactivation of mGlu5 improved rotarod and footprint performance and normalised glutamate release and GluA2/3 levels in *Grm1^crv4* mice (PMID 28982591). Shown in mice. Watson et al. also mention compensatory mGluR5‑mediated excitotoxicity (PMID 28886343).
4. Abnormal cerebellar circuit development and function **results in** congenital cerebellar ataxia, dysarthria, nystagmus and oculomotor dysmetria, with constitutional cerebellar or vermian hypoplasia.
5. Progressive cerebellar volume loss follows. It is seen on serial MRI in humans (PMIDs 22901947, 31319223) but "is not observed in any of the animal models" (PMID 22901947). The mechanism is unknown; the authors proposed "impaired intracellular trafficking" as a hypothesis.
6. Loss of mGluR1 outside the cerebellum is inferred to **cause** intellectual disability, seizures and pyramidal signs (hippocampal and cortical mGluR1; impaired hippocampal LTP in mice, PMID 28886343).
7. Short stature and scoliosis may reflect a skeletal role of mGlu1. *Grm1^crv4* mice have reduced bone length and density and early growth‑plate fusion (Musante 2017, PMID 27989650). The link to humans is inferred.

**Cell types and structures.**
- Cell types: CL:0000121 (Purkinje cell; the main cell affected); CL:0001031 (cerebellar granule cell; presynaptic parallel‑fibre partner); CL:0000540 (neuron).
- Structures: UBERON:0700019 (parallel fiber); UBERON:0002127 (inferior olivary complex; climbing‑fibre source).
- Development: GO:0021680 (cerebellar Purkinje cell layer development).

**Immune and metabolic involvement.** None reported. Blood and metabolic tests are normal (PMID 22901947). Autoimmune anti‑mGluR1 encephalitis is a separate acquired cerebellar ataxia (PMID 22901947, discussion).

**Omics.** No transcriptomic, proteomic, metabolomic, single‑cell or CRISPR data are available for SCAR13. An SCA1 iPSC‑neuron study used mGlu1 modulators but is not SCAR13‑specific (Kerkhof 2026, PMID 41620186).

---

## 7. Anatomical structures affected

**Organ level.**
- Primary: UBERON:0002037 (cerebellum); UBERON:0004720 (cerebellar vermis); UBERON:0002245 (cerebellar hemisphere); UBERON:0000955 (brain); UBERON:0002422 (fourth ventricle).
- Secondary: the corticospinal (pyramidal) system, peripheral nerve (mild neuropathy), the skeleton (stature, scoliosis) and the eyes (strabismus, ptosis).
- System: the nervous system.

**Tissue and cell level.** UBERON:0002979 (Purkinje cell layer of cerebellar cortex); CL:0000121 (Purkinje cell).

**Subcellular level.**
- mGluR1 is a plasma‑membrane GPCR enriched postsynaptically: GO:0005886 (plasma membrane); GO:0043197 (dendritic spine); GO:0014069 (postsynaptic density).
- Possible ER retention of truncated receptors is only a hypothesis: GO:0005789 (endoplasmic reticulum membrane) (PMID 22901947).

**Lateralization.** Involvement is bilateral and symmetric, with generalised cerebellar atrophy.

---

## 8. Temporal development

**Onset.** Congenital or infantile, with an insidious start. Cabet's title describes "juvenile onset", but the abstract describes early onset (PMID 31319223).

**Progression.**
- Long‑term carers perceived the disorder as "nonprogressive".
- Serial MRI shows evolving atrophy. One child had a normal scan at 1 year 8 months and cerebellar volume loss by age 3.
- SARA scores and intellectual deficit tended to rise with age (PMID 22901947).
- MRI at ages 1 and 5 showed "slowly progressive" atrophy (PMID 31319223).
- Some Pakistani families had a "non‑progressive" neuropathic course (PMID 36140834).

**Pattern.** The disease is lifelong and chronic. No remission or formal staging has been described.

**Critical period.** The early postnatal period, when climbing‑fibre synapses are eliminated (mouse data), may be a window for intervention. This is inferred.

---

## 9. Inheritance and population

**Inheritance.** Autosomal recessive, with full penetrance in reported families. Heterozygous parents are clinically healthy (PMIDs 22901947, 36140834, 31319223). Heterozygous GRM1 variants of other types cause SCA44.

**Expressivity.** Expressivity is variable, from no obvious intellectual disability (p.Thr824Arg) to profound intellectual disability with no ambulation or speech. It varies even within the Roma founder cohort. No anticipation or mosaicism has been reported.

**Founder effects.**
- The Roma (Bowlmaker) haplotype carries c.2652_2654del and c.2660+2T>G in cis.
- Carrier rate in Bowlmakers was 2/80 (2.5%; 95% CI 0.3–8.7%). "No heterozygotes were detected among the Lom and Kalderash groups" (PMID 22901947).
- c.3525_3529del was found in two unrelated Pakistani families (PMID 40858856).

**Consanguinity.** Present in almost all families: Roma inbreeding with F = 0.023–0.113, first‑cousin Pakistani unions, and Azeri/Iranian families.

**Populations and geography.** Roma (Bulgaria); Pakistan (4 families); Azeri/Azerbaijani families (Iran and Russia); one inbred family (Cabet, origin not given in the abstract); one compound heterozygote (Cesaroni).

**Sex ratio.** Both sexes are affected: 4 female and 6 male in the Roma cohort; NP35 had 3 male and 1 female.

**Prevalence.** Unknown; Orphanet records "No data available" ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4859)). There are about 30 or more published patients, the 22 tabulated by 2025 plus later families.

---

## 10. Diagnostics

**Laboratory tests.** Routine blood and metabolic tests are normal (PMID 22901947). No biomarker exists.

**Imaging.** MRI (NCIT:C16809, Magnetic Resonance Imaging) findings (PMIDs 22901947, 36675067) include:
- generalised cerebellar atrophy
- inferior vermis hypoplasia
- retrocerebellar cyst
- enlarged fourth ventricle or cisterna magna
- small brain or small posterior fossa
- normal pons and corpus callosum

**Electrophysiology.** Nerve conduction studies and EMG are "mostly normal", with occasional mild polyneuropathy. EEG is abnormal in some patients with seizures (PMID 22901947).

**Genetic testing.**
- Whole exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified every reported case. This was usually combined with homozygosity mapping or linkage (PMIDs 22901947, 36140834, 40858856).
- GRM1 should be included in ataxia and intellectual‑disability gene panels.
- Targeted testing for the Roma founder haplotype is appropriate in Roma patients.
- Splice variants can be confirmed by RNA analysis (RT‑PCR in lymphoblastoid cells; PMID 22901947).
- CMA, karyotype, FISH, mtDNA and repeat‑expansion testing are not diagnostic for SCAR13. They are useful only for excluding other diagnoses.

**Differential diagnosis.** Inferred from the presentation:
- other congenital and early‑onset recessive ataxias and cerebellar hypoplasias
- SCA44, which is dominant and adult‑onset or juvenile with intellectual disability (PMID 28886343)
- anti‑mGluR1 autoimmune cerebellar ataxia, which is acquired

**Standardised criteria.** None exist.

**Screening.** No newborn screening exists. Carrier screening is feasible in the Roma (Bowlmaker) community and in consanguineous families.

---

## 11. Outcome and prognosis

- **Survival.** No survival or mortality data were found. Patients have survived into adulthood: the oldest Roma patient was 57 years old (PMID 22901947).
- **Morbidity.** Disability is severe in most patients: no independent walking (about 60%), absent speech, and severe intellectual disability (73% pooled) (PMID 40858856).
- **Complications.** Falls, seizures, scoliosis, feeding difficulties and aggressive behaviour.
- **Prognostic factors and biomarkers.** None established. MRI severity does not correlate with clinical severity: "we found no clear‑cut correlation between clinical severity and neuroimaging findings" (PMID 22901947).
- **Genotype–phenotype.** A TM7 missense variant was associated with preserved cognition (PMID 36675067). The data are anecdotal.

---

## 12. Treatment

**Approved or disease‑modifying therapy.** None. "To date, there is no cure available for SCAR13" (PMID 36140834).

**Supportive care.** This is inferred practice; no SCAR13‑specific trials exist.
- physical therapy (NCIT:C15302, Physical Therapy)
- occupational therapy (NCIT:C121351, Occupational Therapy)
- speech and language therapy (no exact NCIT term found)
- anticonvulsants for seizures (NCIT:C264, Anticonvulsant Agent)
- orthopaedic management of scoliosis
- nutritional support

**Experimental and preclinical approaches.**
- *mGlu1 positive allosteric modulators.* PAMs restored glutamate potency for the loss‑of‑function mutants L454F and N885del in vitro: "allosteric modulators may present a therapeutic strategy to restore aberrant mGlu1 function in rare SCA subtypes" (PMID 39030902). This is in vitro only and would not help true null alleles.
- *mGlu5 blockade.* Supported by *Grm1^crv4*/*Grm5*‑KO double mutants (PMID 28982591). The authors suggest mGlu5 is a "plausible therapeutic target" (PMID 36140834). Studied in mice only.
- *Nitazoxanide* (CHEBI:94807; NCIT:C47637, Nitazoxanide). It inhibited gain‑of‑function **SCA44** mutants in vitro. It is **not** suitable for SCAR13, which is loss‑of‑function (PMID 28886343).
- *Gene therapy.* Purkinje‑cell‑specific mGluR1α re‑expression rescued LTD, climbing‑fibre elimination and motor coordination in null mice (Ichise 2000). This proves the concept but has not been tested in humans.
- *Clinical trials.* No ClinicalTrials.gov entries were identified, although a dedicated registry search was not possible.

**Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- Primary prevention is not possible except through reproductive options.
- Genetic counselling (NCIT:C15240, Genetic Counseling) should explain the 25% recurrence risk for carrier couples.
- Carrier testing for relatives and cascade testing are appropriate, as is prenatal or preimplantation testing once the familial variants are known.
- Community carrier screening for the Roma founder haplotype is an option (carrier rate 2.5% in Bowlmakers; PMID 22901947).
- Tertiary prevention covers fall prevention, seizure control and scoliosis surveillance.
- Vaccines, behavioural interventions and environmental measures do not apply.

---

## 14. Other species and natural disease

- **Dog** (NCBITaxon:9615, Canis lupus familiaris): Bandera's neonatal ataxia in Coton de Tulear dogs.
  - Cause: "a 5′‑truncated retrotransposon inserted into exon 8" of GRM1.
  - Affected dogs: all 15 affected puppies were homozygous.
  - Carriers: 43 of the remaining Coton de Tulear dogs were heterozygous.
  - Other breeds: none of 87 dogs from 12 other breeds carried the insertion.
  - Source: Zeng et al. 2011, PMID 21281350.
  - Affected dogs show saccadic dysmetria (PMID 22901947, discussion).
  - A DNA test makes carrier screening possible for breeders.
- **Mouse** (NCBITaxon:10090, Mus musculus): spontaneous *Grm1^crv4* mutation (see §15).
- **Orthologues.** Mouse *Grm1* is MGI:1351338. NCBI Gene IDs for the orthologues were not retrieved.
- **Zoonosis and transmission.** Not applicable.

---

## 15. Model organisms

| Model | Type | Key phenotype | Recapitulation and limitations | Reference |
|---|---|---|---|---|
| *Grm1* knockout mice (Aiba 1994; Conquet 1994) | Targeted null | Ataxic gait, intention tremor, deficient LTD, impaired eyeblink conditioning and spatial learning, persistent multiple climbing‑fibre innervation | Reproduces congenital ataxia and plasticity defects. No progressive degeneration and "no gross anatomical" cerebellar abnormalities | Aiba 1994 *Cell* 79:377; Conquet 1994 *Nature* 372:237 |
| L7‑mGluR1α rescue in KO mice | Transgenic rescue | Restores LTD, climbing‑fibre elimination and motor coordination (dose‑dependent) | Shows Purkinje‑cell autonomy; proof of concept for gene therapy | Ichise 2000 *Science* 288:1832 |
| *Grm1^crv4* (MGI:3664783; BALB/cPas) | Spontaneous recessive; 190‑bp LTR in intron 4 disrupts splicing and abolishes the protein | Small size, ataxic gait, intention tremor, kyphoscoliosis, no gross brain anomalies; bone mineralisation defect | Listed by MGI as the SCAR13 model. Reproduces ataxia, skeletal features and short stature, but not cerebellar atrophy | Conti 2006, PMID 16964410; Musante 2017, PMID 27989650; [MGI](https://www.informatics.jax.org/disease/614831) |
| *Grm1^crv4* × *Grm5*‑KO | Double mutant | Improved motor coordination; glutamate release and GluA2/3 normalised | Tests the mGlu5 modifier hypothesis | Bossi 2018, PMID 28982591 |
| HEK293A cells expressing mutants (FlpIn) | In vitro | Reduced affinity or efficacy; rescued by PAMs | Screening of modulators | Wang 2024, PMID 39030902 |
| Patient lymphoblastoid cell lines | Patient cells | Splicing defect | Proxy tissue only | PMID 22901947 |

**Gaps.** There are no knock‑in mice carrying human SCAR13 alleles; the original authors called for "the development of a mouse model of the mutations we describe" (PMID 22901947). No patient iPSC, zebrafish (NCBITaxon:7955, Danio rerio) or *Drosophila* (NCBITaxon:7227, Drosophila melanogaster) SCAR13 models were found.

The main shortcoming of all models is that none show the progressive cerebellar atrophy seen in patients.

---

### Key references
- Guergueltcheva V et al. 2012. *Am J Hum Genet* 91:553–564. PMID 22901947. https://pmc.ncbi.nlm.nih.gov/articles/PMC3511982
- Davarniya B et al. 2015. *PLoS One* 10:e0129631. PMID 26308914.
- Watson LM et al. 2017. *Am J Hum Genet* 101:451–458 (SCA44). PMID 28886343. https://pmc.ncbi.nlm.nih.gov/articles/PMC5591020
- Bossi S et al. 2018. *Neurobiol Dis* 109:44–53. PMID 28982591.
- Cabet S et al. 2019. *Eur J Med Genet* 62:103726. PMID 31319223.
- Yousaf H et al. 2022. *Genes* 13:1667. PMID 36140834. https://pmc.ncbi.nlm.nih.gov/articles/PMC9498400/
- Protasova MS et al. 2023. *Int J Mol Sci* 24:1551. PMID 36675067. https://mdpi.com/1422-0067/24/2/1551
- Cesaroni CA et al. 2024. *Cerebellum* 23:1768–1771. PMID 37831383.
- Wang et al. 2024. *Br J Pharmacol* 181:4514–4530. PMID 39030902.
- Ahmad R et al. 2025. *Cerebellum* 24:145. PMID 40858856. https://pmc.ncbi.nlm.nih.gov/articles/PMC12380963/
- Ahmad S et al. 2026. *Clin Dysmorphol* 35:56–62. PMID 41649149.
- Conti V et al. 2006. *Int J Mol Med* 18:593–600. PMID 16964410.
- Musante I et al. 2017. *Bone* 94:114–123. PMID 27989650.
- Zeng R et al. 2011. *J Vet Intern Med* 25:267–272. PMID 21281350.
- Notartomaso S et al. 2018. *Sci Rep* 8:13361. PMID 30190524.
- Kerkhof et al. 2026. *Neurobiol Dis* 220:107296. PMID 41620186.
- Ichise T et al. 2000. *Science* 288:1832. DOI 10.1126/science.288.5472.1832. PMID not retrieved.
- Aiba A et al. 1994. *Cell* 79:377–388. PMID not retrieved.
- Conquet F et al. 1994. *Nature* 372:237–243. DOI 10.1038/372237a0. PMID not retrieved.
- Resources: [MedGen 766730](https://www.ncbi.nlm.nih.gov/medgen/766730); [MGI disease 614831](https://www.informatics.jax.org/disease/614831); [Phenodis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4859).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 22 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22901947`: "absent from 8,821 negative controls"
  - closest text in source: "Neither was detected in our sequencing analysis of 1,050 schizophrenia cases and controls28 or in a study of 1,300 schizophrenia and bipolar patients and controls.29 Thus, the overall number of control individuals negative for these mutations is 8,821"
- `PMID:30190524` *(abstract only)*: "mGlu1 receptors in Purkinje cells suppress mGlu5 expression"
  - closest text in source: "The suppressing activity of mGlu1 receptors on mGlu5 receptor was maintained in mature PCs, suggesting that expression of mGlu1α and mGlu5 receptors is mutually exclusive in PCs"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 79 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 40 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000121` (2 mentions) - the report calls it "Purkinje cell; the main cell affected", "Purkinje cell"; CL calls it **Purkinje cell**
- `CL:0001031` (1 mention) - the report calls it "cerebellar granule cell; presynaptic parallel‑fibre partner"; CL calls it **cerebellar granule cell**
- `UBERON:0002127` (1 mention) - the report calls it "inferior olivary complex; climbing‑fibre source"; UBERON calls it **inferior olivary complex**, and lists "inferior olivary complex (Vieussens)" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000121` - called "Purkinje cell; the main cell affected", "Purkinje cell"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614831` (2 mentions)
- `ORPHA:324262` (1 mention)
- `DOID:0080062` (1 mention), reported as "DOID"
- `MGI:1351338` (1 mention)
- `MGI:3664783` (1 mention)

72 of 79 terms resolved to a current term; the rest could not be looked up either way.