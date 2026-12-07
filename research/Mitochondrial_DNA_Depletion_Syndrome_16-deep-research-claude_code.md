---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:05:14.174290'
end_time: '2026-12-04T01:07:30.369803'
duration_seconds: 136.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 16
  mondo_id: MONDO:0032799
  category: Mendelian
  causal_genes: POLG2
  omim_id: OMIM:618528
  synonyms: MTDPS16; MTDPS16B; mitochondrial DNA depletion syndrome 16B (neuroophthalmic
    type); biallelic POLG2-related mitochondrial DNA depletion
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
  web_search_requests: 14
  num_turns: 18
  total_cost_usd: 0.7951108000000001
  session_id: 32044d71-ed01-4596-8b67-5cfbeafa5a3d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 17
  retrieval_calls: 15
  assistant_text_blocks: 2
citation_count: 23
reference_validation:
  total_references: 12
  verified: 9
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:30157269
  quotes_not_checkable: 1
  relevance_assessed: 9
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 38
  not_found: 0
  obsolete: 1
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 6
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0003690
    reported_labels:
    - term not verified
    ontology_label: Limb muscle weakness
  - term_id: UBERON:0002107
    reported_labels:
    - 'Hepatic type: liver'
    ontology_label: liver
  - term_id: UBERON:0000955
    reported_labels:
    - 'Infantile hepatocerebral cases: brain'
    ontology_label: brain
  labels_variant: 5
  obsolete_terms:
  - term_id: GO:0000002
    ontology_label: obsolete mitochondrial genome maintenance
  unresolvable_prefixes:
  - OMIM
  - MGI
  service_unreachable: 1
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 16
- **MONDO ID:** MONDO:0032799 (if available)
- **Causal gene(s):** POLG2
- **OMIM:** OMIM:618528
- **Synonyms:** MTDPS16; MTDPS16B; mitochondrial DNA depletion syndrome 16B (neuroophthalmic type); biallelic POLG2-related mitochondrial DNA depletion
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 16** covering all of the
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

Still gathering sources: I have the three main case reports and am now looking up the PubMed IDs, the functional study, and animal models.

**Scope and identifiers.** This report covers **mitochondrial DNA depletion syndrome 16 (MTDPS16; OMIM:618528; MONDO:0032799 as given in the template)**. Its causal gene is **POLG2** (chromosome 17q23.3). POLG2 encodes p55, the helper ("accessory") subunit of mitochondrial DNA polymerase gamma. OMIM 618528 describes the **hepatic type**. A related biallelic POLG2 condition, **MTDPS16B (neuroophthalmic type, OMIM:619425)**, is listed among the synonyms, so this report covers it too and keeps the two apart. It does not cover the dominant POLG2 disease, progressive external ophthalmoplegia (PEO) type 4 (OMIM 610131), except for contrast.

**Method and limits.** Evidence came from web search only. The PubMed/E-utilities command-line route was blocked, so I could not open full texts or read the original abstracts directly. Quotes below are short abstract phrases as they appeared in search results. Where I could not confirm a PMID, the report says so. The whole evidence base is fewer than 5 reported patients, so most sections are "not available."

---

## 1. Disease Information

**Overview.** OMIM says MTDPS16 is "caused by homozygous mutation in the POLG2 gene (604983) on chromosome 17q23" and is "characterized by infantile onset of fulminant hepatic liver failure." OMIM noted that only one patient had been reported in that entry ([OMIM 618528 mirror](https://0-www-ncbi-nlm-nih-gov.brum.beds.ac.uk/omim/618528); [MGI disease page](https://www.informatics.jax.org/disease/OMIM:618528); [MedGen 1684495](https://https.ncbi.nlm.nih.gov/medgen/1684495)).

**MTDPS16B (OMIM:619425).** MedGen describes it as "an autosomal recessive childhood-onset and progressive neuroophthalmic mtDNA depletion disorder characterized by optic atrophy, mixed polyneuropathy, spinal and cerebellar ataxia, and generalized chorea" ([MedGen C5543632](https://ncbi.nlm.nih.gov/medgen/C5543632); [DOID:0070447](https://disease-ontology.org/term/DOID:0070447)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM | 618528 (MTDPS16, hepatic type); 619425 (MTDPS16B) |
| MONDO | MONDO:0032799 (template-supplied; not independently checked) |
| Disease Ontology | DOID:0070446 (MTDPS16) ([DO](https://disease-ontology.org/term/DOID:0070446/owl)); DOID:0070447 (MTDPS16B) |
| MedGen | 1684495 (MTDPS16); C5543632 (MTDPS16B) |
| Orphanet, ICD-10/11, MeSH | No disease-specific code found. The generic MTDPS/hepatocerebral codes would apply; none was verified in this session. |

**Synonyms.** MTDPS16; mitochondrial DNA depletion syndrome 16 (hepatic type); MTDPS16B; MTDPS16B (neuroophthalmic type); biallelic POLG2-related mtDNA depletion.

**Data source.** All knowledge comes from individual case reports (patient-level data), which are then summarized in OMIM, MedGen and DO. There are no registry or cohort data.

## 2. Etiology

**Cause.** The disease is genetic: biallelic (homozygous or compound heterozygous) germline POLG2 variants.

**Reported cases**

- **Index case, MTDPS16** (Varma et al., *Eur J Med Genet* 2016;59(10):540–545; PMID 27592148; doi:10.1016/j.ejmg.2016.08.012; [PMC5045816](https://pmc.ncbi.nlm.nih.gov/articles/PMC5045816/?report=classic)).
  - A 3-month-old boy with fulminant hepatic failure carried homozygous **p.Arg182Trp (R182W)**. Both parents were heterozygous carriers.
  - The authors called it the "first report of a patient with a homozygous mutation in POLG2 and with a clinical presentation of severe hepatic failure and mitochondrial depletion."
- **MTDPS16B** (Dosekova et al., *Eur J Med Genet* 2020;63(4):103821; PMID not retrieved; [catalog record](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c356t-b92ac9cfe1b60df8dcb9428fbe28c2b64aa6c1015752c75edc20f05e403f1d923); [OUCI](https://ouci.dntb.gov.ua/works/45mM8d34)).
  - A 39-year-old woman carried homozygous **p.Asp433Tyr**, described as "ultra-rare."
  - Her parents and two sisters were healthy heterozygous carriers.
- **Infantile hepatocerebral case** (*Am J Med Genet A* 2025; PMID 40631390, per the search index; doi:10.1002/ajmg.a.64177; [Baylor record](https://digitalcommons.library.tmc.edu/baylor_docs/5943)).
  - A 5-week-old girl had seizures and acute liver failure.
  - Rapid trio genome sequencing found compound heterozygous POLG2 variants: one likely pathogenic and one VUS.
  - A 2024 AAN abstract of what appears to be a similar or the same infant described a paternal premature stop codon variant (likely pathogenic), a maternal VUS, epilepsia partialis continua, and fulminant liver failure ([AAN 2024 abstract](https://index.mirasmart.com/AAN2024/PDFfiles/AAN2024-007029.html)).

**Risk factors.** The only genetic risk factor is carrying two pathogenic POLG2 alleles. Parental consanguinity raises the chance of homozygosity; the index families were homozygous, but whether the parents were consanguineous was not retrieved. No environmental risk factors, protective factors or gene–environment interactions have been reported.

**Inference from related POLG disease.** Valproate causes liver failure in people with POLG-related disease. No POLG2-specific valproate data were found.

## 3. Phenotypes

| Phenotype | Suggested HPO | Type | Onset | Source / frequency |
|---|---|---|---|---|
| Acute/fulminant liver failure | HP:0006554 Acute hepatic failure | sign | infancy (5 wk–3 mo) | 2 of 2 infantile cases (Varma 2016; AJMG 2025) |
| Hepatomegaly | HP:0002240 | sign | infancy | MedGen clinical features list |
| Cholestasis | HP:0001396 | lab/sign | infancy | MedGen |
| Microvesicular hepatic steatosis | HP:0001414 | pathology | infancy | MedGen |
| mtDNA depletion, liver | HP:0006557 Hepatic mtDNA depletion | lab | infancy | Index case: ~25% of control |
| mtDNA depletion, muscle | HP:0003690 (term not verified) | lab | infancy | Index case: ~20% of control |
| Reduced mtDNA in leukocytes | — | lab | infancy | Index case: ~44% of control |
| Seizures / epilepsia partialis continua | HP:0001250; HP:0012847 | sign | ~5 weeks | 1 infant (AJMG 2025; AAN 2024) |
| Optic atrophy | HP:0000648 | sign | childhood, progressive | MTDPS16B (1 patient) |
| Mixed polyneuropathy | HP:0001271 | sign | childhood, progressive | MTDPS16B |
| Cerebellar and spinal (sensory) ataxia | HP:0001251; HP:0002066 | sign | childhood | MTDPS16B |
| Generalized chorea | HP:0002072 | sign | childhood/adult | MTDPS16B |
| Premature ovarian insufficiency | HP:0008209 | sign | adult | MTDPS16B (paper title) |
| Death in infancy | HP:0001522 | outcome | infancy | Index case died at 9 months |

Sources: [MedGen 1684495](https://https.ncbi.nlm.nih.gov/medgen/1684495); [MedGen C5543632](https://ncbi.nlm.nih.gov/medgen/C5543632); the papers above. With 1–2 patients per form, frequencies cannot be estimated.

**Quality of life.** The infantile form is fatal before quality-of-life assessment is possible. The adult form causes progressive visual loss, ataxia and chorea, which suggests major disability, but no EQ-5D or SF-36 data exist.

## 4. Genetic/Molecular Information

**Gene**
- **POLG2** (HGNC symbol POLG2; NCBI Gene 50776; OMIM *604983), at 17q23.3 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/50776)).
- It encodes p55, which "enhances mtDNA replication by increasing the processivity and DNA-binding affinity of the catalytic subunit POLG."

**Variants (all germline)**

| Variant | Type | Zygosity | Phenotype | Classification / evidence |
|---|---|---|---|---|
| p.Arg182Trp (R182W) | missense | homozygous | MTDPS16 (hepatic) | UniProt VAR_078773 ([Expasy](https://web.expasy.org/variant_pages/VAR_078773.html)); functionally validated (Hoff 2018) |
| p.Asp433Tyr | missense | homozygous | MTDPS16B | "ultra-rare"; segregation in the family only |
| Premature stop codon (exact HGVS not retrieved) + a VUS | nonsense + unknown | compound heterozygous | Infantile hepatocerebral | LP + VUS (AJMG 2025) |

- ClinVar classifications and gnomAD allele frequencies were not retrieved this session.
- Functional consequence: the mechanism appears to be partial **loss of function** (hypomorphic alleles).
  - Heterozygous carriers are healthy. This matches the mouse finding that one copy of Polg2 is enough (see section 15).
  - This contrasts with the **dominant-negative** effect of the dominant PEO allele **G451E**: "Mutant POLG2 disrupts DNA polymerase gamma subunits and causes progressive external ophthalmoplegia" (Longley et al. 2006, PMID 16685652, [PubMed](https://pubmed.ncbi.nlm.nih.gov/16685652/)).

**Allelic spectrum.** A 2023 *Cerebellum* report found "twelve published, likely disease-causing variants in 19 patients only" for POLG2 overall. It noted that "a severe phenotype relates to biallelic pathogenic variants in POLG2, i.e., newborn-onset liver failure" ([doi:10.1007/s12311-023-01557-x](https://link.springer.com/10.1007/s12311-023-01557-x)). Genomics England PanelApp lists POLG2 as both monoallelic and biallelic ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/533/gene/POLG2)).

**Not reported:** modifier genes, epigenetic changes, and chromosomal abnormalities.

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported. As in other mtDNA-maintenance disorders, intercurrent illness could plausibly trigger decompensation, but this is not documented for POLG2.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic hypomorphic POLG2 variants (e.g., R182W) **lead to** less p55 and/or poorer p55 function. Lower POLG and POLG2 transcripts were shown in patient fibroblasts (Hoff 2018).
2. This defective accessory subunit **results in** lower processivity and weaker DNA binding of the polymerase gamma holoenzyme (POLG–p55₂). This step is inferred from p55's known function; for R182W it is supported indirectly by the cell data.
3. Impaired mtDNA replication **leads to** quantitative mtDNA depletion. This is demonstrated: liver ~25%, muscle ~20%, leukocytes ~44% of control (Varma 2016); fibroblasts also showed reduced copy number (Hoff 2018).
4. Depletion **results in** too few mtDNA-encoded respiratory-chain subunits (complexes I, III, IV and V). This causes an oxidative phosphorylation (OXPHOS) defect and reduced ATP. It is demonstrated in HEK293 cells expressing R182W: "defective oxidative phosphorylation, impaired respiratory activity, and decreased ATP production" (Hoff et al., *PLoS One* 2018;13:e0203198; **PMID 30157269**; [PMC6114919](https://pmc.ncbi.nlm.nih.gov/articles/PMC6114919)). Patient fibroblasts showed "a two-fold slower doubling time."
5. The energy failure then branches by tissue:
   - **5a. Hepatocytes** (high mtDNA dependence in infancy) → microvesicular steatosis and cholestasis → fulminant liver failure → death in infancy. The histology is from MedGen; the link to energy failure is inferred.
   - **5b. Neurons** (cortex, in the infant) → seizures or epilepsia partialis continua, a hepatocerebral picture. This is inferred.
   - **5c. Milder alleles** (D433Y) cause slow, partial depletion in **retinal ganglion cells, peripheral nerves, cerebellum and basal ganglia, and ovary** → optic atrophy, neuropathy, ataxia, chorea and premature ovarian failure over decades. This is inferred from a single patient. The exact tissues showing depletion in that patient were not retrieved.

**Where the defect sits.** The upstream lesion is in nuclear-encoded mtDNA replication machinery. Downstream effects are the OXPHOS/ATP deficit and tissue-specific cell dysfunction or death. No immune, epigenetic, transcriptomic, proteomic, single-cell or CRISPR-screen data exist.

**Suggested GO terms**
- GO:0006264 mitochondrial DNA replication
- GO:0000002 mitochondrial genome maintenance
- GO:0006119 oxidative phosphorylation
- GO:0006754 ATP biosynthetic process
- GO:0005760 gamma DNA polymerase complex
- GO:0042645 mitochondrial nucleoid

**Suggested CL terms**
- CL:0000182 hepatocyte
- CL:0000540 neuron
- CL:0000740 retinal ganglion cell
- CL:0000057 fibroblast (model cell)

**Suggested CHEBI terms:** ATP (CHEBI:15422); L-lactate (CHEBI:16651), as a likely biomarker that was not specifically reported.

## 7. Anatomical Structures Affected

- **Primary organs**
  - Hepatic type: liver (UBERON:0002107).
  - Infantile hepatocerebral cases: brain (UBERON:0000955).
  - MTDPS16B: optic nerve (UBERON:0000941), peripheral nerve (UBERON:0001021), cerebellum (UBERON:0002037), spinal cord (UBERON:0002240), basal ganglia (UBERON:0010011), ovary (UBERON:0000992).
- **Secondary:** skeletal muscle (UBERON:0001134) shows biochemical depletion; whether it was clinically involved was not reported.
- **Subcellular:** mitochondrion (GO:0005739) and mitochondrial nucleoid (GO:0042645).
- **Laterality:** optic atrophy and neuropathy are bilateral, presumed from the systemic nature of the disease.

## 8. Temporal Development

- **Hepatic/hepatocerebral form:** onset at 5 weeks to 3 months. The course is acute or subacute and rapidly progressive. The index case died at 9 months. Note that the Dosekova abstract states the index infant died at 3 months; that is the age at presentation, and the Varma paper and OMIM give death at 9 months.
- **MTDPS16B:** onset in childhood with slow progression into adulthood; the patient was alive at 39.
- No remission has been reported.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive. Prevalence is unknown, with fewer than 5 patients published.
- **Penetrance and carriers:** heterozygous parents and siblings were unaffected, which suggests complete recessive penetrance.
- **Expressivity:** highly variable by allele, from fatal in infancy to adult-onset neuro-ophthalmic disease.
- **Sex:** 1 male (hepatic) and 2 females (MTDPS16B; infantile hepatocerebral).
- **Not reported:** anticipation, mosaicism, founder effects. Population and ancestry data were not retrieved.

## 10. Diagnostics

- **Genetic testing**
  - Exome sequencing (Varma 2016, Dosekova 2020) and rapid trio genome sequencing (AJMG 2025) gave the diagnoses.
  - POLG2 is on mitochondrial DNA maintenance panels (PanelApp panels 533 and 539).
- **mtDNA copy-number testing:** quantification by qPCR in liver, muscle and blood. Leukocyte depletion was only partial (~44%), so a tissue biopsy may be needed.
- **Other workup:** liver function tests, coagulation, and lactate. Metabolic testing in the 2025 case "suggested mitochondrial dysfunction." Liver histology may show microvesicular steatosis. Respiratory-chain enzyme assays can be added.
- **MTDPS16B workup:** ophthalmologic exam and OCT, nerve conduction studies, and MRI.
- **Differential diagnosis**
  - POLG (Alpers–Huttenlocher); for POLG, GeneReviews cautions that a normal respiratory chain or no depletion "does not rule out" disease ([GeneReviews POLG](https://www.ncbi.nlm.nih.gov/books/NBK26471/)).
  - DGUOK, MPV17, TWNK, SUCLA2/SUCLG1 and other MTDPS genes ([GeneReviews mtDNA maintenance overview](https://https.ncbi.nlm.nih.gov/books/NBK487393/)).
  - For MTDPS16B: OPA1 and Behr-like syndromes, Friedreich ataxia, Huntington-like chorea.
- **Screening:** no newborn screening exists. Carrier or cascade testing of relatives is possible once the familial variants are known.

## 11. Outcome/Prognosis

- **Infantile hepatic form:** fatal. The index case died at 9 months; the 2025 case had a severe course, with final outcome not retrieved.
- **MTDPS16B:** survival into adulthood with progressive disability.
- No survival statistics or validated prognostic biomarkers exist. The observed pattern is that the severity of mtDNA depletion and early liver involvement go with poor prognosis.

## 12. Treatment

No disease-specific therapy, clinical trials (no NCT IDs found) or pharmacogenomic data exist for POLG2. The care below is supportive, extrapolated from general management of MTDPS and POLG disease, and not POLG2-specific evidence:
- **Hepatic support:** NCIT "Supportive Care." Liver transplantation is controversial in hepatocerebral MTDPS because of neurological progression.
- **Antiseizure medication, avoiding valproate:** NCIT "Anticonvulsant Agent."
- **Mitochondrial supplements** such as coenzyme Q10 (NCIT "Coenzyme Q10"); evidence is weak.
- **Rehabilitation:** physical and occupational therapy and low-vision services for MTDPS16B.
- **Experimental:** deoxynucleoside therapy has been studied for other depletion syndromes, but no POLG2 data were retrieved.

## 13. Prevention

- **Primary prevention:** genetic counseling for 25% recurrence risk; carrier testing; prenatal diagnosis or preimplantation genetic testing (PGT-M) once both familial variants are known.
- **Tertiary prevention:** avoid hepatotoxic and mitochondria-toxic drugs, especially valproate (extrapolated from POLG); monitor liver function and vision.
- Not applicable: vaccines, public-health measures and environmental interventions.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease has been reported; no OMIA entry was found.
- **Orthologues:** mouse *Polg2* (MGI:1354947, [MGI](https://www.informatics.jax.org/marker/MGI:1354947)). It is conserved across metazoans.
- Not zoonotic.

## 15. Model Organisms

- **Polg2 knockout mouse** (Humble et al., *Hum Mol Genet* 2013;22(5):1017–25; **PMID 23197651**; [PMC3561914](https://pmc.ncbi.nlm.nih.gov/articles/PMC3561914)).
  - Homozygous knockouts are "embryonic lethal at day 8.0–8.5 p.c. with concomitant loss of mtDNA and mtDNA gene products."
  - Heterozygotes are "haplosufficient" with normal mitochondrial function through 2 years.
  - The authors concluded "a single copy of Polg2 is sufficient to sustain life."
  - MGI records failure of embryonic turning, absent mt-Co1 activity, and abnormal mitochondria ([MGI phenotypes](https://informatics.jax.org/marker/phenotypes/MGI:1354947)).
  - **Fit to human disease:** it shows that the mechanism is depletion. It **does not** reproduce the hypomorphic postnatal liver or neuro-ophthalmic disease, and no knock-in R182W or D433Y mouse was found.
- **Cellular models**
  - Patient R182W fibroblasts: slower growth, reduced mtDNA copy number, reduced POLG/POLG2 transcripts.
  - HEK293 cells overexpressing R182W: OXPHOS and ATP defects (Hoff 2018, PMID 30157269).
- **Comparison:** the catalytic subunit (Polg) knockout also arrests at E7.5–8.5 with severe depletion (PMID 15888483, [PubMed](https://pubmed.ncbi.nlm.nih.gov/15888483/)).

---

### Key evidence summary

| PMID | Evidence type | Claim |
|---|---|---|
| 27592148 | Human clinical | Homozygous R182W causes infantile liver failure with mtDNA depletion |
| 30157269 | In vitro | R182W reduces mtDNA copy number and impairs OXPHOS and ATP production |
| 23197651 | Mouse | Polg2⁻/⁻ is embryonic lethal with mtDNA loss; heterozygotes are normal |
| 16685652 | Human / in vitro | Dominant G451E (the PEO contrast) acts by disrupting the subunit interaction |
| 40631390 (search-index) | Human clinical | Compound heterozygous POLG2 causes a hepatocerebral syndrome |
| PMID not retrieved (EJMG 2020;63:103821) | Human clinical | Homozygous D433Y causes MTDPS16B in an adult |

**Gaps:**
- The Dosekova 2020 PMID was not retrieved.
- The Orphanet, ICD and MeSH codes were not verified.
- ClinVar and gnomAD data were not retrieved.
- Full HGVS nomenclature for the 2025 case was not retrieved.
- The MONDO ID is template-supplied and not independently verified.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 9 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:30157269`: "defective oxidative phosphorylation, impaired respiratory activity, and decreased ATP production"
  - closest text in source: "Requiring cultured cells to utilize galactose as a sole carbon source obligates the cell to rely on oxidative phosphorylation rather than glycolysis for energy production providing a simple test for severe respiratory chain defects [ 36– 39 ]"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC6114919`: "defective oxidative phosphorylation, impaired respiratory activity, and decreased ATP production"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 4 |
| Terms whose name was checked | 14 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0003690` (1 mention) - the report calls it "term not verified"; HP calls it **Limb muscle weakness**
- `UBERON:0002107` (1 mention) - the report calls it "Hepatic type: liver"; UBERON calls it **liver**
- `UBERON:0000955` (1 mention) - the report calls it "Infantile hepatocerebral cases: brain"; UBERON calls it **brain**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0000002` (obsolete mitochondrial genome maintenance) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001271` (1 mention) - the report calls it "Mixed polyneuropathy"; HP calls it **Polyneuropathy**
- `HP:0002072` (1 mention) - the report calls it "Generalized chorea"; HP calls it **Chorea**
- `UBERON:0000941` (1 mention) - the report calls it "MTDPS16B: optic nerve"; UBERON calls it **cranial nerve II**, and lists "optic nerve" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "Secondary:** skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `GO:0005739` (1 mention) - the report calls it "Subcellular:** mitochondrion"; GO calls it **mitochondrion**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032799` (2 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002066` (1 mention)
- `UBERON:0010011` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.