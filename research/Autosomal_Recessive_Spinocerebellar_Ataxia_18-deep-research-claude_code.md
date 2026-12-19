---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:38:09.494453'
end_time: '2026-12-02T22:45:42.855698'
duration_seconds: 453.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Spinocerebellar Ataxia 18
  mondo_id: MONDO:0014530
  category: Mendelian
  causal_genes: GRID2
  omim_id: OMIM:616204
  synonyms: autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus -
    oculomotor apraxia syndrome caused by mutation in GRID2; autosomal recessive spinocerebellar
    ataxia type 18; spinocerebellar ataxia, autosomal recessive type 18; GRID2 autosomal
    recessive cerebellar ataxia - pyramidal signs - nystagmus - oculomotor apraxia
    syndrome; GRID2 autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor
    apraxia syndrome; SCAR18; autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor
    apraxia syndrome caused by mutation in GRID2; autosomal recessive congenital cerebellar
    ataxia due to ionotropic glutamate receptor delta-2 subunit deficiency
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
  web_search_requests: 10
  num_turns: 1
  total_cost_usd: 1.4139618450000002
  session_id: 2df4a466-006b-43ef-ac91-dacc368338c1
  stop_reason: end_turn
  tool_calls: 59
  retrieval_calls: 59
  assistant_text_blocks: 5
citation_count: 20
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 11
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:35769960
  - PMID:25122145
  relevance_assessed: 46
  on_topic: 28
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 60
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 7
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0014530
    reported_labels:
    - MONDO
    ontology_label: autosomal recessive spinocerebellar ataxia 18
  - term_id: CL:0002586
    reported_labels:
    - for the retinal phenotype
    ontology_label: retinal pigment epithelial cell
  labels_variant: 2
  unresolvable_prefixes:
  - MGI
  service_unreachable: 8
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Spinocerebellar Ataxia 18
- **MONDO ID:** MONDO:0014530 (if available)
- **Causal gene(s):** GRID2
- **OMIM:** OMIM:616204
- **Synonyms:** autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus - oculomotor apraxia syndrome caused by mutation in GRID2; autosomal recessive spinocerebellar ataxia type 18; spinocerebellar ataxia, autosomal recessive type 18; GRID2 autosomal recessive cerebellar ataxia - pyramidal signs - nystagmus - oculomotor apraxia syndrome; GRID2 autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor apraxia syndrome; SCAR18; autosomal recessive cerebellar ataxia-pyramidal signs-nystagmus-oculomotor apraxia syndrome caused by mutation in GRID2; autosomal recessive congenital cerebellar ataxia due to ionotropic glutamate receptor delta-2 subunit deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Spinocerebellar Ataxia 18** covering all of the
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

Still researching: I've confirmed the core GRID2/SCAR18 papers and am now checking PMIDs and abstract quotes.

I've started a background lookup of the GRID2 mechanism and mouse-model papers. While it runs, I'm checking Orphanet and the remaining identifiers.

## Named papers (items 1–12)

Citations and PMIDs come from Europe PMC metadata. Quotes are verbatim from the abstracts (each under 125 characters).

1. **Kashiwabuchi N et al., Cell 1995;81(2):245-252. PMID 7736576.** Quotes: "the delta 2 subunit plays important roles in motor coordination"; "long-term depression of parallel fiber-Purkinje cell synaptic transmission".
2. **Matsuda K et al., Science 2010;328(5976):363-368. PMID 20395510.** Quotes: "Cbln1 binds directly to the N-terminal domain of GluD2"; "a unique synapse organizer that acts bidirectionally on both pre- and postsynaptic components".
3. **Uemura T et al., Cell 2010;141(6):1068-1079. PMID 20537373.** Quotes: "GluRdelta2 mediates cerebellar synapse formation by interacting with presynaptic NRXNs through Cbln1"; "The synaptogenic activity of GluRdelta2 is abolished in cerebellar primary cultures from Cbln1 knockout mice".
4. **Zuo J et al., Nature 1997;388(6644):769-773. PMID 9285588.** Quotes: "change a highly conserved alanine to a threonine residue in transmembrane domain III"; "Lc is inherited as a neurodegenerative disorder resulting from a gain-of-function mutation".
5. **Kakegawa W et al., Nat Neurosci 2011;14(5):603-611. PMID 21460832.** Title matches the request exactly. Quotes: "D-Ser serves as an endogenous ligand for GluD2 to regulate long-term depression (LTD)"; "showed impaired LTD and motor dyscoordination during development".
6. **Kohda K et al., PNAS 2013;110(10):E948-57. PMID 23431139.** Actual title: "The δ2 glutamate receptor gates long-term depression by coordinating interactions between two AMPA receptor phosphorylation sites." (The request's "phosphatases" wording is not the title.) Quote: "GluD2 gates LTD by coordinating interactions between the two phosphorylation sites of the GluA2".
7. **Ichikawa R et al., J Neurosci 2002;22(19):8487-8503. PMID 12351723.** Correction: the first author is Ichikawa R; Takeuchi T is not an author. Quote: "CFs aberrantly jumped to form ectopic synapses on adjacent spiny branchlets".
8. **Hashimoto K et al., J Neurosci 2001;21(24):9701-9712. PMID 11739579.** Title as in the request, with "during postnatal cerebellar development" added. Quote: "GluRdelta2 is required for consolidating PF synapses and restricting CF synapses to the proximal dendrites".
9. **Yuzaki M, Cell Mol Life Sci 2008;65(11):1698-1705. PMID 18278437** (review, "Cbln and C1q family proteins: new transneuronal cytokines"). Quote: "two unique roles at excitatory synapses formed between cerebellar granule cells and Purkinje cells". A Kakegawa 2008 Neuron paper and a Yuzaki 2013 Cerebellum GluD2 review were not found in the searches I ran.
10. **Elegheert J et al., Science 2016;353(6296):295-299. PMID 27418511.** Quote: "the prototypical molecular bridge linking postsynaptic iGluR δ2 (GluD2) and presynaptic β-neurexin 1".
11. **Grid2/GluD2 AAV rescue: not found.** The search returned 48 hits, and none of the visible records is a GluD2/Grid2 AAV rescue paper. Closest match: Yamasaki T et al., Mol Ther 2026, PMID 42687380, "AAV-mediated CBLN1 replacement rescues hereditary ataxia caused by bi-allelic CBLN1 variants." Quote: "astrocyte-targeted adeno-associated virus expressing wild-type CBLN1 in adult mutant mice". This is a CBLN1 paper, not a GluD2 one.
12. **Wang Y 1997 lurcher paper: not found.** Selimi-related Lurcher apoptosis papers that did appear:
    - PMID 12628171 (Selimi F et al., Neuron 2003). Quote: "The Lurcher mutation transforms the GRID2 receptor into a constitutively opened channel."
    - PMID 12372286 (Yue Z et al., Neuron 2002). Quote: "dying lurcher Purkinje cells contain morphological hallmarks of autophagic death in vivo".
    - PMID 16739195 (Zanjani SH et al., J Comp Neurol 2006; Selimi is a coauthor). Quote: "The Lurcher mutation in the Grid2 gene causes the cell autonomous death of virtually all cerebellar Purkinje cells".

## Human GRID2 PMIDs (17 requested)

All 17 were returned by one Europe PMC query (hitCount 17). Items marked [summary] come from the model-extracted summary of the truncated response, not verbatim page text. For those I give title, year and phenotype only, with no quote, because the summary's quotes could not be verified.

| PMID | Title | Year | First author | Variant / phenotype |
|---|---|---|---|---|
| 24078737 | Deletions in GRID2 lead to a recessive syndrome of cerebellar ataxia and tonic upgaze in humans. | 2013 | Hills LB | Quote: "Biallelic deletions of GRID2 lead to a syndrome of cerebellar ataxia and tonic upgaze in humans." Homozygous exon 4 deletion in one family; compound heterozygous exon 2 deletions in another. |
| 23611888 | A homozygous deletion in GRID2 causes a human phenotype with cerebellar ataxia and atrophy. | 2013 | Utine GE | Quote: "Homozygous deletion of exons 3 and 4 of GRID2". Nystagmus, hypotonia, developmental delay, ataxia, oculomotor apraxia. |
| 25122145 | Early-onset autosomal recessive cerebellar ataxia associated with retinal dystrophy: new human hotfoot phenotype caused by homozygous GRID2 deletion. | 2015 [summary] | Van Schil K | Homozygous exon 2 deletion; early-onset ataxia with retinal dystrophy. |
| 25841024 | GRID2 mutations span from congenital to mild adult-onset cerebellar ataxia. | 2015 [summary] | Coutelier M | Missense variant in an Algerian family; congenital to mild adult-onset ataxia. |
| 35769960 | GRID2 Mutation-Related Spinocerebellar Ataxia Type 18: A New Report and Literature Review. | 2022 [summary] | Panda PK | First Indian SCA18 case with compound heterozygous variants; literature review. |
| 32170608 | Autosomal recessive spinocerebellar ataxia 18 caused by homozygous exon 14 duplication in GRID2 and review of the literature. | 2021 per summary; PMID range suggests 2020 (verify) | Ceylan AC | Homozygous exon 14 duplication in two siblings; childhood-onset ataxia. |
| 32622959 | A case of severe autosomal recessive spinocerebellar ataxia type 18 with a novel nonsense variant in GRID2. | 2020 [summary] | Hetzelt KLML | Homozygous nonsense variant; severe phenotype with developmental delay and cerebellar hypoplasia. |
| 32387255 | Long-term follow-up in infantile-onset SCAR18: A case report. | 2020 [summary] | Iodice A | Compound heterozygous nonsense variant and de novo microdeletion; 1–31 year follow-up. |
| 31183084 | Further delineation of the phenotype caused by a novel large homozygous deletion of GRID2 gene in an adult patient. | 2019 [summary] | Taghdiri M | Large homozygous deletion; adult early-onset ataxia, cerebellar atrophy, nystagmus. |
| 28856174 | A Rare Syndrome of GRID2 Deletion in 2 Siblings. | 2017 [summary] | Veerapandiyan A | Homozygous intragenic deletion in two brothers; developmental delay, nystagmus, oculomotor apraxia, ataxia. |
| 29207948 | Homozygous GRID2 missense mutation predicts a shift in the D-serine binding domain of GluD2 in a case with generalized brain atrophy and unusual clinical features. | 2017 [summary] | Ali Z | Novel homozygous missense variant; childhood-onset ataxia; widespread brain atrophy. |
| 37944084 | Clinical features, functional consequences, and rescue pharmacology of missense GRID1 and GRID2 human variants. | 2024 | Allen JP | Functional study of GRID1/GRID2 missense variants, not a single case report. Quote: "many of these variants reside in intolerant domains, including the amino terminal domain". |
| 35159210 | Neurodevelopmental Syndrome with Intellectual Disability, Speech Impairment, and Quadrupedia Is Associated with Glutamate Receptor Delta 2 Gene Defect. | 2022 (Cells vol. 11) | Grigorenko AP | Per summary: homozygous 36.2 kb deletion (exons 5–7) in a Brazilian family; no verbatim abstract retrieved. |
| 24122788 | De novo partial deletion in GRID2 presenting with complicated spastic paraplegia. | 2013 (epub 2013-12-16) | Maier A | Quote: "identified a novel 276 kb deletion spanning the first exon of the GRID2 gene". De novo deletion; spastic paraplegia, ataxia, frontotemporal dementia. Title is from the summary; the quote is verbatim. |
| 39312122 | De Novo GRID2 Variant as a Cause of Ataxia with Oculomotor Apraxia and Alpha-Fetoprotein Elevation. | 2024 | Sartorelli J | Quote: "novel de novo heterozygous GRID2 (c.1954C>A; p.Leu652Ile) missense variant". Progressive ataxia, cerebellar atrophy, AFP elevation. |
| 41151789 | Chorea in a Patient With GRID2-Related Disorder: Expanding the Phenotypic Spectrum Beyond Cerebellar Ataxia and Tonic Upgaze. | 2026 (epub 2025-10-28) | Bharanidharan G | Letter with no abstract. Phenotype (chorea) is from the title only. |
| 35882834 | A heterozygous GRID2 mutation in autosomal dominant cerebellar ataxia. | 2022 | Koh K | Quote: "the Japanese family presented here showed pure cerebellar ataxia". Heterozygous mutation in an ADCA family. |

## Other human GRID2 findings

- **42774553** (Khalilian S et al., Mol Genet Metab Rep 2026): Iranian Bardet-Biedl syndrome cohort. Quote: "single cases involving BBIP1, BBS7, TTC8, MKS1, IFT172, TRIM32, and GRID2". This is not an ataxia case.
- **Founder variants:** the "GRID2 AND founder" search (83 hits) found no human GRID2 founder-variant study. Most hits were unrelated, and the rest of the response was summarized rather than read.
- **GRID2 2023–2025 (title search, 5 hits):** human cases were 39312122 (2024) and 41151789 (epub 2025). The other hits were a migraine mouse study (41327020), a GRID2 SNP preprint (PPR900301) and a colorectal cancer paper (37964339).

## Notes

- Several first queries returned zero hits because of Greek letters or wording (items 5, 6 and 8). Author-plus-keyword queries found all three.
- Pages read (all Europe PMC REST search, format=json):
  - Title or citation queries for items 1–10, plus the Hashimoto, Kohda and Kakegawa retries.
  - The GRID2 generic query (`GRID2 AND (ataxia OR recessive)`), partly read.
  - The 17-PMID `EXT_ID:… OR …` query, read in two parts (offset 0 and 139499).
  - The `(GluD2 OR Grid2) AND (AAV OR "gene therapy") AND ataxia` query, partly read.
  - The `AUTH:"Selimi F" AND lurcher` query, partly read.
  - The `GRID2 AND founder` query, partly read.
  - The `TITLE:GRID2 AND (PUB_YEAR:2023 OR 2024 OR 2025)` query.
- The unread parts of the partly read responses (generic GRID2, AAV, Selimi, founder) were not checked in full. Their content comes from the model summary, not verbatim text.

# SCAR18: GRID2-related autosomal recessive spinocerebellar ataxia 18 — research report

**How to read this report:** I was able to retrieve primary abstracts through Europe PMC and PubMed search listings. OMIM (HTTP 403), Orphanet (a bot-check page) and individual PubMed article pages (a bot-check page) could not be opened directly. Identifiers from those sources come from secondary listings (NCBI MedGen and NORD), as noted where they are used. Short verbatim abstract quotes are marked with quotation marks. Points without a retrieved source are marked as inference or as gaps. PMIDs are given only for papers whose records I retrieved. Mouse mechanism papers whose PMIDs I did not retrieve (Kashiwabuchi 1995, Matsuda 2010, Uemura 2010) are cited by author, journal and year only.

---

## 1. Disease information

**Overview.** Autosomal recessive spinocerebellar ataxia 18 (SCAR18) is a rare, early-onset cerebellar ataxia syndrome. It is caused by **biallelic loss-of-function variants in *GRID2***. *GRID2* encodes the glutamate receptor ionotropic delta-2 subunit (GluD2, also called GluRδ2), which is selectively expressed in cerebellar Purkinje cells.

- **Core features:**
  - early motor, speech and cognitive delay
  - hypotonia
  - truncal and limb ataxia
  - eye-movement abnormalities: tonic upgaze, nystagmus and oculomotor apraxia
  - pyramidal signs
  - progressive cerebellar atrophy on MRI
- **Key papers:**
  - The founding report is Hills et al. 2013: "Biallelic deletions of GRID2 lead to a syndrome of cerebellar ataxia and tonic upgaze in humans" (PMID 24078737, *Neurology* 2013;81:1378–86; PMC3806907).
  - Utine et al. 2013 described the human phenotype of homozygous exon 3–4 deletion in a Turkish family (PMID 23611888). Its abstract notes that "The phenotype associated with loss of GRID2 function was described only in mice until now."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 616204 | given in the template; cited as "MIM 616204" in PMID 32170608 |
| MONDO | MONDO:0014530 | [NCBI MedGen 863942](https://ncbi.nlm.nih.gov/medgen/863942) |
| Orphanet | ORPHA:363432 (per MedGen cross-reference) | MedGen; not confirmed on orpha.net |
| MedGen | C4015505 / 863942 | MedGen |
| Related GARD/MONDO grouping concept (pyramidal-signs name) | MONDO:0018189; MedGen 1644588 | [GARD](https://rarediseases.info.nih.gov/assets/singles/21525.json) |
| ICD-10 / ICD-11 / MeSH | Not retrieved. Probably G11.1 (early-onset cerebellar ataxia) and the ICD-11 8A03 hereditary ataxia group, but this is unverified. | — |

**Synonyms:** SCAR18; spinocerebellar ataxia, autosomal recessive 18; GRID2-related autosomal recessive cerebellar ataxia–pyramidal signs–nystagmus–oculomotor apraxia syndrome; autosomal recessive congenital cerebellar ataxia due to GRID2 (GluD2) deficiency ([NORD](https://rarediseases.org/mondo-disease/autosomal-recessive-spinocerebellar-ataxia-18/), [Global Genes](https://globalgenes.org/?p=613077)). The literature sometimes calls it "SCA18" (for example PMID 35769960). It should not be confused with the dominant SCA18 linked to IFRD1 / sensorimotor neuropathy.

**Source of data:** Everything here is aggregated case-level literature, about 30–35 reported patients (PMID 35769960). There are no electronic health record cohorts or registries.

---

## 2. Etiology

**Causal factors.** The disease is purely genetic. It is caused by biallelic germline loss-of-function variants in *GRID2* on chromosome 4q22. Most are intragenic deletions; duplications, nonsense variants and rare missense variants also occur.

- Hills 2013: "a homozygous deletion of GRID2 exon 4 in the index family and compound heterozygous deletions involving GRID2 exon 2 in the second family" (PMID 24078737).
- Hetzelt 2020: SCAR18 "is caused by bi-allelic aberrations in the GRID2 gene, encoding an ionotropic glutamate receptor" (PMID 32622959).

**Genetic risk factors**
- **Consanguinity.** Most reported families are consanguineous: Turkish, Arab/Jordanian, Pakistani, Iranian, Belgian/Moroccan and Brazilian kindreds (PMIDs 23611888, 24078737, 29207948, 31183084, 25122145, 35159210). In the Panda review of 32 cases, most were "male, from consanguineous kindreds, autosomal recessive" (paraphrase of PMID 35769960).
- **Unstable locus.** *Grid2* has high mutability: it sits in a large fragile region (about 1.5 Mb; [GeneBe](https://genebe.net/gene/hg38/GRID2), chr4:92.30–93.81 Mb, hg38). In mice, "Two reciprocal translocations provide new clues to the high mutability of the Grid2 locus" (PMID 15674731), and "A hot spot for hotfoot mutations" exists in the gene (PMID 12752376). This plausibly explains why copy-number variants dominate.

**Allelic, non-SCAR18 forms (important for the knowledge base).** Heterozygous missense variants near the M3–S2 linker (the "lurcher" region, p.Ala654Thr/Asp and p.Leu656Val) cause dominant or semidominant ataxia through a probable gain-of-function mechanism (PMID 25841024; PMID 35882834, 2022 Japanese family). Coutelier 2015: "We report the first point mutations in this gene, with putative gain-of-function mechanisms." A de novo p.Leu652Ile variant caused ataxia with oculomotor apraxia and raised alpha-fetoprotein (AFP) (PMID 39312122). A de novo exon-1 deletion caused complicated spastic paraplegia (PMID 24122788).

**Environmental risk factors, protective factors and gene–environment interactions:** none identified in the literature. No modifier genes have been reported. Mouse work shows that genetic background modifies Grid2-mutant phenotypes:
- "Neurobiological effects of a null mutation depend on genetic context: comparison between two hotfoot alleles" (PMID 11672610)
- "The effect of genetic background on behavioral manifestation of Grid2(Lc) mutation" (PMID 24937052)

This suggests modifier loci exist, but this is model-organism evidence only.

---

## 3. Phenotypes

Onset is congenital or infantile in nearly all biallelic cases. The course is static to slowly progressive. Frequencies are drawn qualitatively from the reviews (PMID 35769960, about 32 cases) and the individual reports. No formal frequency tables were retrievable.

| Phenotype | Suggested HPO | Onset / severity / course | Frequency (qualitative) | Key evidence |
|---|---|---|---|---|
| Cerebellar ataxia (truncal and appendicular) | HP:0001251 Ataxia; HP:0002078 Truncal ataxia; HP:0002070 Limb ataxia | infancy; moderate–severe; slowly progressive or static | ~all | 24078737; 23611888; 35769960 |
| Global developmental delay / motor delay | HP:0001263; HP:0002194 Delayed gross motor development | infancy; variable to profound | very frequent | "All affected individuals had ataxia, eye movement abnormalities, most notably tonic upgaze, and delayed speech and cognitive development" (24078737) |
| Hypotonia | HP:0001252 | infancy | frequent | 23611888; 32622959 ("severe hypotonia"); 28856174 |
| Tonic upgaze (episodic or tonic) | HP:0025401 Paroxysmal tonic upgaze (verify ID); HP:0000641 Dysmetric saccades | infancy | frequent (hallmark), but absent in some (29207948) | 24078737; 28856174 |
| Nystagmus (including vertical) | HP:0000639; HP:0010544 Vertical nystagmus | infancy | very frequent | 23611888; 32622959 ("binocular vertical nystagmus"); 31183084 |
| Oculomotor apraxia | HP:0000657 | childhood | frequent | 23611888; 28856174 |
| Pyramidal signs / hyperreflexia / spasticity | HP:0007256 Abnormal pyramidal sign; HP:0001347 Hyperreflexia | childhood | occasional–frequent | 23611888 ("pyramidal tract involvement"); 28856174; 29207948 ("increased peripheral muscle tone") |
| Dysarthria / speech delay | HP:0001260; HP:0000750 | childhood | frequent | 24078737; 35769960 |
| Intellectual disability / cognitive delay | HP:0001249 | childhood; mild to severe | frequent; least severe in 31183084 | 24078737; 31183084; 35159210 |
| Cerebellar atrophy (progressive) / vermis hypoplasia | HP:0001272; HP:0001321 Cerebellar hypoplasia | infancy onward | most common imaging sign | "MRI in 2 affected children showed progressive cerebellar atrophy" (24078737); 35769960 |
| Generalized / cerebral atrophy | HP:0002059 | adulthood | rare | 29207948 |
| Retinal dystrophy / reduced vision; optic atrophy | HP:0000556; HP:0000648 | infancy | rare | 25122145; 32622959 ("incomplete vision loss") |
| Sensorineural / central hearing loss | HP:0000407 | childhood | rare | 32622959; 35769960 |
| Behavioral abnormality | HP:0000708 | childhood | rare | 32622959 |
| Quadrupedal gait, absent speech, short stature, hirsutism | HP:0001344 Absent speech; HP:0004322 Short stature; HP:0001007 Hirsutism | childhood | single family | 35159210 |
| Chorea | HP:0002072 | — | single report | 41151789 (letter, 2025/26) |
| Lower motor neuron signs, early dementia, spastic paraplegia | HP:0002366; HP:0000726; HP:0001258 | adolescence/adulthood | rare; mostly non-recessive alleles | 24122788; 35769960 |

**Severity spectrum.** Homozygous nonsense variants may sit at the severe end. Hetzelt 2020 (p.Gln190*) described a girl with no milestones at 4 years (PMID 32622959). The adult with the largest homozygous deletion had the least intellectual disability (PMID 31183084). Genotype–phenotype correlation is therefore unclear.

**Quality-of-life impact.** No studies using EQ-5D, SF-36 or disease-specific QoL instruments were found. The literature implies lifelong motor disability (impaired walking and coordination), communication impairment from dysarthria and speech delay, visual limitation, and learning disability.

---

## 4. Genetic and molecular information

- **Gene:** *GRID2*, glutamate ionotropic receptor delta type subunit 2. Locus 4q22.1–q22.2 (MedGen). HGNC:4576 is commonly cited but I did not verify it. OMIM gene entry 602368 (not verified). Protein GluD2 (UniProt O43424, not verified).
- **gnomAD constraint:** LoF observed/expected = 0.07 ([GeneBe](https://genebe.net/gene/hg38/GRID2)), meaning the gene is strongly LoF-intolerant. Even so, heterozygous deletion carriers (the parents) are unaffected in SCAR18 families (PMID 23611888).
- **ClinVar:** about 10 pathogenic/likely pathogenic, about 187 VUS and about 78 benign entries, per [GeneBe](https://genebe.net/gene/hg38/GRID2) and the [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/14530) MONDO:0014530 page.

**Reported biallelic (SCAR18) variants (all germline)**

| Variant | Zygosity | Type | Population | PMID |
|---|---|---|---|---|
| Deletion of exons 3–4 | homozygous | intragenic deletion (CNV) | Turkish | 23611888 |
| Deletion of exon 4 | homozygous | deletion | Arab family (index) | 24078737 |
| Two deletions involving exon 2 | compound heterozygous | deletion | second family | 24078737 |
| Exon 2 deletion, p.Gly30_Glu81del | homozygous | in-frame deletion | consanguineous family | 25122145 |
| Exon 2 intragenic deletion | homozygous | deletion | two US siblings | 28856174 |
| c.2128C>T p.Arg710Trp | homozygous | missense in the D-serine-binding (S2) domain | Pakistani | 29207948 |
| Large deletion ("largest… to date") | homozygous | deletion | Iranian adult | 31183084 |
| c.568C>T p.Gln190* | homozygous | nonsense | consanguineous | 32622959 |
| Nonsense (maternal) plus de novo microdeletion | compound heterozygous | nonsense plus CNV | Italian | 32387255 |
| About 121 kb duplication including exon 14 | homozygous | duplication causing loss of function | Turkish | 32170608 |
| Coding plus non-coding variants | compound heterozygous | mixed | Indian | 35769960 |
| 36.2 kb deletion of exons 5–7 | homozygous | deletion | Brazilian | 35159210 |
| c.1966C>G p.Leu656Val | homozygous (congenital child) vs heterozygous (mild adult-onset) | missense, semidominant | Algerian | 25841024 |

- **Classification:** most CNVs were reported before formal ACMG/AMP scoring. ClinVar lists a minority as pathogenic or likely pathogenic.
- **Population frequency:** not retrieved per variant. The reported variants are private, family-specific CNVs with no recurrent founder allele.
- **Functional consequence:**
  - Recessive alleles cause **loss of function**. Deletions remove the amino-terminal domain or the ligand-binding domain (exon 2 or exons 5–7), as in PMIDs 25122145 and 35159210.
  - M3-region missense variants cause **gain of function**, producing constitutively open channels. Allen 2024: rare GRID2 M3 variants "produce constitutively active receptors" like lurcher GluD2-A654T (PMID 37944084).
- **Modifier genes, epigenetics and chromosomal abnormalities:** none reported. Two mouse reciprocal translocations disrupting Grid2 exist (PMID 15674731). No human aneuploidy or translocation has been linked to the disease.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors are known; the disease is not applicable to these categories. A single mouse study on *Mycoplasma* DnaK raising copy-number variants appeared in the search results (PMID 37459550). It has no established relevance to human SCAR18.

---

## 6. Mechanism and pathophysiology

**Causal chain.** Steps marked [inferred] are extrapolated from mouse data.

1. Biallelic *GRID2* deletion, nonsense or duplication variants **result in** absent or truncated GluD2 protein in cerebellar Purkinje cells (human genetics: 24078737, 25122145, 32622959; GluD2 localized to Purkinje dendritic spines in Hills 2013).
2. Loss of GluD2 at parallel fibre–Purkinje cell (PF–PC) postsynaptic spines **leads to** loss of the trans-synaptic organizer complex neurexin (presynaptic) – Cbln1 (secreted by granule cells) – GluD2 (postsynaptic). Sources: Matsuda 2010 *Science*; Uemura 2010 *Cell*; Elegheert 2016 *Science*; review [PMC3505014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3505014). This step is shown in mice and in vitro.
3. **Branch A (synapse number).** Loss of the organizer complex **results in** about 50% fewer PF–PC synapses and free (unopposed) spines. Cbln1-null and GluD2-null mice show this deficit (mouse evidence; Kashiwabuchi 1995 *Cell*, cited by title).
4. **Branch B (plasticity).** Loss of GluD2 C-terminal signalling and D-serine–GluD2 signalling **leads to** abolished PF–PC long-term depression (LTD). LTD and motor learning "absolutely require signaling via the CTD of GluD2", whereas morphological integrity of the synapse does not ([PMC5956990](https://pmc.ncbi.nlm.nih.gov/articles/PMC5956990)). This is mouse evidence. Human p.Arg710Trp alters the D-serine-binding domain (PMID 29207948), so this branch may be specifically affected in humans [inferred].
5. **Branch C (wiring).** Reduced PF territory **results in** climbing fibres invading distal dendrites and persistent multiple climbing-fibre innervation of Purkinje cells (mouse; [MGI Grid2 alleles](https://informatics.jax.org/allele/allgenoviews/MGI:2178052); Frontiers 2013 [fncir.2013.00130](https://www.frontiersin.org/articles/10.3389/fncir.2013.00130/full)).
6. Steps 3–5 **lead to** abnormal Purkinje cell output. In particular, flocculus Purkinje cells fire clustered complex spikes at about 10 Hz, which **results in** spontaneous oscillatory eye movements. These eye movements disappear after flocculus ablation (mouse; [PMC6729495](https://pmc.ncbi.nlm.nih.gov/articles/PMC6729495)). Hills 2013 showed "larger spontaneous and random eye movements" in Grid2-deficient mice. This step **leads to** tonic upgaze and nystagmus in patients [inferred link].
7. Defective cerebellar circuit output and absent motor learning **result in** ataxia, hypotonia, dysarthria and motor delay.
8. Progressive Purkinje cell and cerebellar volume loss **results in** progressive cerebellar atrophy on MRI. This is more marked in humans than in knockout mice (Hills 2013), so the mechanism of degeneration in loss-of-function disease is not established.
9. **Extra-cerebellar branch.** GRID2 is expressed in human retina and retinal pigment epithelium (PMID 25122145), which **leads to** retinal dystrophy in some patients. The mechanisms behind cognitive and hearing involvement are unknown.

**Contrasting gain-of-function mechanism (not SCAR18).** In the lurcher-type allele (Ala654Thr), a constitutively open channel causes cation leak, which leads to excitotoxic Purkinje cell death (PMIDs 25841024, 37944084; [Kyoto review](https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/196746/1/s12311-013-0474-y.pdf)).

**Checklist categories:**
- **Pathways:** glutamatergic synapse; synapse organization via neurexin–Cbln1–GluD2; LTD pathway (AMPA receptor endocytosis).
- **Metabolic, immune, oxidative and epigenetic changes:** none described.
- **Omics:** no human transcriptomic, proteomic or single-cell datasets specific to SCAR18 were found.

**Suggested GO terms (biological process and cellular component):**
- GO:0051965 positive regulation of synapse assembly
- GO:0060134 prepulse inhibition (do not use)
- GO:0060079 excitatory postsynaptic potential
- GO:0060292 long-term synaptic depression
- GO:0021707 cerebellar granule cell differentiation (indirect)
- GO:0021702 cerebellar Purkinje cell differentiation
- GO:0050808 synapse organization
- GO:0007268 chemical synaptic transmission
- GO:0035249 synaptic transmission, glutamatergic
- GO:0043197 dendritic spine (CC)
- GO:0045211 postsynaptic membrane (CC)
- GO:0098839 postsynaptic density membrane (CC)

**Suggested CL terms:**
- CL:0000121 Purkinje cell
- CL:0001031 cerebellar granule cell (parallel fibre source)
- inferior olive neuron (climbing fibre source; CL term to be looked up)
- CL:0000604 retinal rod cell / retinal pigment epithelial cell CL:0002586 (for the retinal phenotype)

---

## 7. Anatomical structures affected

- **Primary organ:** cerebellum (UBERON:0002037), especially the cerebellar cortex Purkinje cell layer (UBERON:0002979), the vermis (UBERON:0004720) and the flocculus (UBERON:0001063). The flocculus is singled out as especially affected in the descriptions summarized by NORD.
- **Secondary:**
  - pons (UBERON:0000988), occasionally (PMID 35769960)
  - cerebral cortex / cerebrum, with generalized atrophy (PMID 29207948)
  - retina (UBERON:0000966) and retinal pigment epithelium (UBERON:0001782) (PMID 25122145)
  - auditory pathway (central hearing loss; PMID 32622959)
  - corticospinal tract (UBERON:0002707), for pyramidal signs
- **Body systems:** nervous system and eye.
- **Subcellular:** postsynaptic density and spine membrane of PF–PC synapses (GO:0043197, GO:0045211); endoplasmic reticulum for trafficking-defective missense variants [inferred].
- **Lateralization:** bilateral and symmetric.

---

## 8. Temporal development

- **Onset:** congenital or early infancy, with hypotonia, nystagmus and motor delay in the first months. The Van Schil patient was 6 months old (PMID 25122145). Utine 2013 described "marked gross motor delay in early infancy." Later onset is seen mainly with heterozygous gain-of-function alleles: mild adult-onset ataxia (PMID 25841024) and adolescent-onset ataxia (PMID 39312122).
- **Course:** Utine described "a static encephalopathy course" after infancy (PMID 23611888). Other reports describe slowly progressive ataxia with progressive cerebellar atrophy on MRI (PMIDs 24078737, 29207948).
- **Duration:** lifelong. Survival into adulthood is documented: 31 years of follow-up in PMID 32387255, and adults in PMIDs 31183084 and 29207948.
- **Stages and remission:** no formal staging and no remission. Developmental gains continue in some patients.
- **Critical periods:** postnatal cerebellar synaptogenesis, when climbing-fibre pruning and PF synapse formation take place (mouse). Any synapse-organizer therapy would theoretically act best early [inferred].

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive for SCAR18. *GRID2* overall shows allelic AR, semidominant and AD (gain-of-function) inheritance. Panda 2022: about 39% of reported cases were AD or semidominant, carrying heterozygous variants (PMID 35769960).
- **Penetrance:** apparently complete for biallelic loss-of-function. Heterozygous deletion carriers are asymptomatic (PMIDs 23611888, 24078737).
- **Expressivity:** variable. Examples: retinal dystrophy only in some patients; absent upgaze in the p.Arg710Trp family (PMID 29207948); quadrupedia in the Brazilian family (PMID 35159210).
- **Anticipation:** none; this is not a repeat disorder.
- **Mosaicism:** not reported. Note a de novo microdeletion in trans in PMID 32387255.
- **Founder effects:** none established. Variants are family-private.
- **Consanguinity:** major role.
- **Prevalence:** unknown. Fewer than about 40 cases have been published worldwide (PMID 35769960). Orphanet prevalence class was not retrieved (expected <1/1,000,000).
- **Carrier frequency:** not available, because CNVs are poorly captured in gnomAD.
- **Sex ratio:** male predominance in the reported cases (PMID 35769960), probably a reporting artifact.
- **Geography:** Turkey, Middle East, Pakistan, Iran, India, Europe, the USA and Brazil.

---

## 10. Diagnostics

- **Imaging:** brain MRI showing cerebellar (vermis-predominant) atrophy or hypoplasia, sometimes progressive and sometimes with pontine involvement. This is the most common investigative finding (PMID 35769960).
- **Laboratory tests:** no specific biomarker. Elevated AFP was reported in one de novo heterozygous (non-SCAR18) case and needs confirmation (PMID 39312122). AFP is otherwise used to exclude ataxia–telangiectasia and AOA2.
- **Ophthalmology:** fundoscopy and electroretinography for retinal dystrophy (PMID 25122145). Eye-movement recording for tonic upgaze.
- **Electrophysiology:** EMG and nerve conduction if lower motor neuron signs are present (PMID 24122788). Hearing evaluation.
- **Genetic testing:**
  - **Chromosomal microarray or exome/genome sequencing with CNV calling is essential**, because most alleles are intragenic deletions or duplications. Ceylan 2021 found the variant by microarray after a negative clinical exome and concluded that copy-number analysis belongs in the recessive ataxia workup (PMID 32170608).
  - Panda 2022 recommends sequencing non-coding regions and microarray when exome sequencing is negative (PMID 35769960).
  - Genome sequencing is optimal for breakpoints and non-coding variants. Homozygosity mapping is useful in consanguineous families (PMIDs 24078737, 35159210).
  - Multi-gene ataxia panels include *GRID2*, but they need exon-level CNV detection.
  - Karyotype, FISH, mitochondrial DNA testing and repeat expansion testing are not diagnostic for SCAR18, although repeat expansion testing helps exclude other ataxias.
- **Diagnostic criteria:** no formal criteria exist. Diagnosis is clinical plus molecular.
- **Differential diagnosis:**
  - CACNA1A-related ataxia or paroxysmal tonic upgaze
  - SEPSECS-related disease (PCH2D); CACNA1A, GRID2 and SEPSECS are the three genes linked to paroxysmal tonic upgaze according to [Quade et al. 2020](https://edoc.mdc-berlin.de/id/eprint/18563/), PMID 31810576
  - ataxia–telangiectasia and AOA1/AOA2 (oculomotor apraxia with raised AFP)
  - Joubert syndrome (oculomotor apraxia, but with molar tooth sign)
  - pontocerebellar hypoplasias
  - Cayman ataxia / ATCAY
  - congenital disorders of glycosylation (PMM2-CDG), which cause cerebellar atrophy
  - benign paroxysmal tonic upgaze of childhood
- **Screening:** no newborn screening. Cascade carrier testing and prenatal or preimplantation genetic testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no mortality data. Survival into the fourth decade is documented (PMID 32387255, 31-year follow-up). Life expectancy appears near normal, but the evidence is limited.
- **Morbidity:** lifelong ataxia, intellectual disability of variable degree, speech impairment, and visual and hearing impairment in subsets. Severe cases achieve no milestones (PMID 32622959). Some adults have only mild intellectual disability (PMID 31183084).
- **Prognostic factors:** possibly variant type, with nonsense variants more severe (PMID 32622959; hypothesis). No biomarkers.
- **Complications:** falls and scoliosis are not documented specifically. Behavioral problems occur (PMID 32622959).
- **QoL instruments:** none applied.

---

## 12. Treatment

- **No disease-modifying therapy exists.** Care is supportive:
  - physiotherapy, occupational therapy and speech therapy (NCIT: Physical Therapy C16986, Occupational Therapy C17138, Speech Therapy C15426 — IDs to verify)
  - vision and hearing aids
  - special education
  - management of spasticity
- **Symptomatic options:**
  - Carbonic anhydrase inhibitors (acetazolamide, sultiame) improved paroxysmal tonic upgaze in a mixed pediatric cohort. "Therapeutic carbonic anhydrase inhibition was effective in all five children" ([Quade 2020](https://edoc.mdc-berlin.de/id/eprint/18563/), PMID 31810576). That cohort had no *GRID2* variants, so applying this to SCAR18 is speculative.
  - Riluzole and other ataxia drugs are untested in SCAR18.
- **Experimental and pharmacological rescue:** pentamidine potently inhibited constitutively active GluD2 channels (IC50 about 50 nM) in vitro (PMID 37944084). This is relevant only to gain-of-function alleles, not to biallelic loss-of-function SCAR18.
- **Gene, RNA and cell therapy:** none in humans. No ClinicalTrials.gov entries were identified. In mice, engineered synthetic synapse organizers (for example CPTX) restored PF–PC synapses in GluD2/Cbln1-deficient mice (Suzuki et al. 2020 *Science*). I did not retrieve that paper here, so it is a lead to verify.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous families. Carrier testing of relatives once the familial CNV or variant is known. Prenatal diagnosis or preimplantation genetic testing; the recurrence risk is 25% per pregnancy for carrier couples.
- **Secondary prevention:** early genomic diagnosis of infants with hypotonia, nystagmus and tonic upgaze, using a method that detects CNVs (PMIDs 32170608, 35769960).
- **Tertiary prevention:** rehabilitation, plus vision and hearing surveillance.
- **Not applicable:** vaccines, behavioral and public-health measures.
- **Counseling caveat:** some heterozygous *GRID2* missense variants are pathogenic on their own (PMIDs 25841024, 35882834). Carriers of a missense variant, unlike carriers of a null allele, may need neurological counseling.

---

## 14. Other species and natural disease

- **Orthologs:** mouse *Grid2* (chr 6; MGI Grid2), rat *Grid2*, zebrafish *grid2*. NCBI Gene IDs were not retrieved.
- **Natural disease:** spontaneous mouse mutants:
  - ***hotfoot*** (ho): recessive loss of function, at least 8 alleles. "Hotfoot mouse mutations affect the delta 2 glutamate receptor gene and are allelic to lurcher" (PMID 9628817). The ho4J allele is a 510-bp deletion removing 170 extracellular amino acids. Ho15J is another allele (PMID 16647695). Van Schil 2015 called the human disease a "new human hotfoot phenotype" (PMID 25122145).
  - ***lurcher*** (Lc): semidominant gain of function (Ala654Thr), causing Purkinje cell degeneration.
  - A new allele with cerebellar atrophy and progressive ataxia (PMID 25250835).
  - A 2026 report of a mouse Grid2 exon 3–4 tandem duplication causing progressive ataxia (PMID 42477371).
- **Domestic animals:** OMIA not searched; no veterinary cases were retrieved.
- **Zoonosis:** not applicable.

---

## 15. Model organisms

| Model | Type | Recapitulation | Reference |
|---|---|---|---|
| Grid2 knockout (Kashiwabuchi 1995) | targeted null | ataxia, impaired motor coordination, reduced PF–PC synapses, LTD loss, multiple climbing-fibre innervation | Kashiwabuchi 1995 *Cell* (title retrieved); [MGI](https://informatics.jax.org/allele/allgenoviews/MGI:2178052) |
| *hotfoot* alleles | spontaneous null / deletion | recessive ataxia, mild cerebellar abnormalities; background-dependent | 9628817; 11672610; 16647695 |
| Grid2-deficient mice, eye movements | null | larger spontaneous and random eye movements; flocculus-dependent 10 Hz oscillation, modeling nystagmus and upgaze | 24078737; [PMC6729495](https://pmc.ncbi.nlm.nih.gov/articles/PMC6729495) |
| *Lurcher* (Grid2^Lc) | gain of function | Purkinje cell degeneration; models dominant GRID2 ataxia, not SCAR18 | 24937052; 25841024 |
| Cbln1 knockout | pathway model | phenocopies GluD2-null (about 50% synapse loss, LTD loss) | [PMC3505014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3505014) |
| GluD2 ΔCTD and D-serine-binding mutants | knock-in or rescue | separate synapse formation from LTD | [PMC5956990](https://pmc.ncbi.nlm.nih.gov/articles/PMC5956990) |
| Heterologous expression (HEK cells / oocytes) | in vitro | variant functional testing (constitutive currents) | 37944084 |

**Limitations:**
- Cerebellar atrophy is milder in mice than in humans (Hills 2013).
- Mice show no cognitive, retinal or hearing phenotypes comparable to those in humans.
- No zebrafish, Drosophila or iPSC models specific to SCAR18 were found.

**Resources:** MGI, IMSR/JAX (hotfoot strains), MMRRC.

---

### Gaps
- OMIM clinical synopsis, Orphanet prevalence and ICD codes could not be retrieved.
- Quantitative phenotype frequencies are not available beyond the narrative reviews (PMIDs 35769960, 32170608).
- No natural history, QoL or trial data exist.

---

**Sources:**
- Europe PMC records for PMIDs 24078737, 23611888, 25122145, 25841024, 35769960, 32170608, 32622959, 32387255, 31183084, 28856174, 29207948, 37944084, 35159210, 24122788, 9628817, 41151789 and 39312122
- [PubMed search: GRID2 ataxia](https://pubmed.ncbi.nlm.nih.gov/?term=GRID2+ataxia)
- [PMC3806907](https://pmc.ncbi.nlm.nih.gov/articles/PMC3806907)
- [PMC5718074](https://pmc.ncbi.nlm.nih.gov/articles/PMC5718074)
- [PMC10840383](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840383)
- [NCBI MedGen 863942](https://ncbi.nlm.nih.gov/medgen/863942)
- [NORD](https://rarediseases.org/mondo-disease/autosomal-recessive-spinocerebellar-ataxia-18/)
- [GARD](https://rarediseases.info.nih.gov/assets/singles/21525.json)
- [Global Genes](https://globalgenes.org/?p=613077)
- [GeneBe GRID2](https://genebe.net/gene/hg38/GRID2)
- [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/14530)
- [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/spinocerebellar-ataxia-18)
- [PMC3505014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3505014)
- [PMC5956990](https://pmc.ncbi.nlm.nih.gov/articles/PMC5956990)
- [PMC6729495](https://pmc.ncbi.nlm.nih.gov/articles/PMC6729495)
- [Kyoto review](https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/196746/1/s12311-013-0474-y.pdf)
- [MGI](https://informatics.jax.org/allele/allgenoviews/MGI:2178052)
- [Frontiers 2013](https://www.frontiersin.org/articles/10.3389/fncir.2013.00130/full)
- [Quade 2020](https://edoc.mdc-berlin.de/id/eprint/18563/)
- [Nature Neuroscience nn1576](https://www.nature.com/articles/nn1576)

# SCAR18 / GRID2 report: addendum with mouse-mechanism PMIDs

The background lookup has finished. I pulled the abstracts for the mouse-mechanism papers through Europe PMC and got citations and PMIDs for most of them. The table below adds these to sections 6, 14 and 15 of the report. All quotes are taken word for word from the abstracts.

### Mechanism and model-organism papers

| Topic | Citation | PMID | Quote from abstract |
|---|---|---|---|
| Grid2 knockout mouse (section 15) | Kashiwabuchi N et al., *Cell* 1995;81:245–252 | **7736576** | "the delta 2 subunit plays important roles in motor coordination"; loss of "long-term depression of parallel fiber-Purkinje cell synaptic transmission" |
| Cbln1 binds GluD2 (step 2) | Matsuda K et al., *Science* 2010;328:363–368 | **20395510** | "Cbln1 binds directly to the N-terminal domain of GluD2"; "a unique synapse organizer that acts bidirectionally on both pre- and postsynaptic components" |
| Neurexin–Cbln1–GluD2 bridge (step 2) | Uemura T et al., *Cell* 2010;141:1068–1079 | **20537373** | "GluRdelta2 mediates cerebellar synapse formation by interacting with presynaptic NRXNs through Cbln1" |
| Structure of the bridge (step 2) | Elegheert J et al., *Science* 2016;353:295–299 | **27418511** | "the prototypical molecular bridge linking postsynaptic iGluR δ2 (GluD2) and presynaptic β-neurexin 1" |
| D-serine ligand and LTD (step 4) | Kakegawa W et al., *Nat Neurosci* 2011;14:603–611 | **21460832** | "D-Ser serves as an endogenous ligand for GluD2 to regulate long-term depression (LTD)" |
| How GluD2 gates LTD (step 4) | Kohda K et al., *PNAS* 2013;110:E948–57 | **23431139** | "GluD2 gates LTD by coordinating interactions between the two phosphorylation sites of the GluA2" |
| Climbing-fibre miswiring (step 5) | Hashimoto K et al., *J Neurosci* 2001;21:9701–9712 | **11739579** | "GluRdelta2 is required for consolidating PF synapses and restricting CF synapses to the proximal dendrites" |
| Climbing-fibre miswiring (step 5) | Ichikawa R et al., *J Neurosci* 2002;22:8487–8503 | **12351723** | "CFs aberrantly jumped to form ectopic synapses on adjacent spiny branchlets" |
| Lurcher gain of function (sections 2 and 14) | Zuo J et al., *Nature* 1997;388:769–773 | **9285588** | "Lc is inherited as a neurodegenerative disorder resulting from a gain-of-function mutation" |
| Lurcher channel and Purkinje cell death | Selimi F et al., *Neuron* 2003 | **12628171** | "The Lurcher mutation transforms the GRID2 receptor into a constitutively opened channel." |
| Lurcher channel and Purkinje cell death | Yue Z et al., *Neuron* 2002 | **12372286** | "dying lurcher Purkinje cells contain morphological hallmarks of autophagic death in vivo" |
| Lurcher channel and Purkinje cell death | Zanjani SH et al., *J Comp Neurol* 2006 | **16739195** | Not quoted |
| Cbln family review | Yuzaki M, *Cell Mol Life Sci* 2008 | **18278437** | Not quoted |
| Dominant GRID2 ataxia (section 2) | Koh K et al., 2022, Japanese family | **35882834** | "the Japanese family presented here showed pure cerebellar ataxia" |

### Corrections and verification notes

- **Maier 2014, de novo exon-1 deletion:** I could not confirm the paper's title. The abstract wording that was retrieved is "a novel 276 kb deletion spanning the first exon of the GRID2 gene" (PMID 24122788).
- **Ceylan, homozygous exon 14 duplication (PMID 32170608):** the publication year is 2020 or 2021 and could not be confirmed.
- **Section 12, gene therapy:**
  - I could not find any AAV gene-replacement study for GRID2 (GluD2).
  - The closest related work is AAV-mediated replacement of CBLN1 in a different ataxia caused by biallelic *CBLN1* variants. It used "astrocyte-targeted adeno-associated virus expressing wild-type CBLN1 in adult mutant mice" (Yamasaki T et al., *Mol Ther* 2026, PMID 42687380).
  - The Suzuki 2020 synthetic synapse-organizer (CPTX) study is still unverified.
- **Founder variants:** a search of the literature for GRID2 founder variants found none. The section 9 statement that the variants are private to individual families stands.
- **Section 6, step 6:** the mouse eye-movement data come from [PMC6729495](https://pmc.ncbi.nlm.nih.gov/articles/PMC6729495). Its authors and PMID were not identified.

**Source:** Europe PMC REST API records for the PMIDs listed above (https://www.ebi.ac.uk/europepmc/webservices/rest/search).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 46 |
| On topic | 28 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35769960` *(abstract only)*: "male, from consanguineous kindreds, autosomal recessive"
  - closest text in source: "The majority of reported cases were males, of consanguineous kindreds, with autosomal recessive inheritance"
- `PMID:25122145` *(abstract only)*: "new human hotfoot phenotype"
  - Text part not found as substring: 'new human hotfoot phenotype' (note: only abstract available for PMID:25122145, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 60 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 11 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014530` (2 mentions) - the report calls it "MONDO"; MONDO calls it **autosomal recessive spinocerebellar ataxia 18**
- `CL:0002586` (1 mention) - the report calls it "for the retinal phenotype"; CL calls it **retinal pigment epithelial cell**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002059` (1 mention) - the report calls it "Generalized / cerebral atrophy"; HP calls it **Cerebral atrophy**
- `UBERON:0002037` (1 mention) - the report calls it "Primary organ:** cerebellum"; UBERON calls it **cerebellum**

### Terms the ontology service could not be reached for

8 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `PUB_YEAR:2023` (1 mention)
- `ORPHA:363432` (1 mention)
- `HP:0000641` (1 mention)
- `HP:0000639` (1 mention)
- `HP:0010544` (1 mention)
- `HP:0007256` (1 mention)
- `HP:0001249` (1 mention)
- `HP:0000407` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002194` (1 mention)
- `HP:0025401` (1 mention)
- `HP:0001260` (1 mention)
- `HP:0000750` (1 mention)
- `HP:0001272` (1 mention)
- `HP:0001321` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.