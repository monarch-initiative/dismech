---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T06:00:29.570160'
end_time: '2026-12-05T06:06:09.182148'
duration_seconds: 339.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 22
  mondo_id: MONDO:0957822
  category: Mendelian
  causal_genes: KASH5
  omim_id: OMIM:620548
  synonyms: POF22; KASH5-related premature ovarian insufficiency; CCDC155-related
    premature ovarian insufficiency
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
  web_search_requests: 6
  num_turns: 14
  total_cost_usd: 0.87435244
  session_id: 9dc156a4-9ad6-4b80-b9d4-b210af39004c
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 38
  retrieval_calls: 37
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 2
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0200067
    reported_labels:
    - Recurrent miscarriage
    ontology_label: Recurrent spontaneous abortion
  labels_variant: 7
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 22
- **MONDO ID:** MONDO:0957822 (if available)
- **Causal gene(s):** KASH5
- **OMIM:** OMIM:620548
- **Synonyms:** POF22; KASH5-related premature ovarian insufficiency; CCDC155-related premature ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 22** covering all of the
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

I'm still gathering sources. So far I have the main human case reports for KASH5. Next I'm pulling their abstracts and the mouse-model papers.

**Premature Ovarian Failure 22 (POF22; OMIM:620548; MONDO:0957822): research report on the disease caused by KASH5 (formerly CCDC155)**

**Scope and limits.** This report covers the KASH5-related disease named above. The OMIM, Orphanet, HGNC, UniProt, ClinVar, gnomAD, PanelApp and Springer pages could not be read directly: the proxy refused them or a bot check blocked them. The OMIM 620548 entry was not read. The autosomal recessive inheritance stated below comes from the homozygous and biallelic families, backed only by one search-result snippet attributed to OMIM. The PubMed abstracts were obtained through the Europe PMC REST API. Full texts of PMID 35708642, 35587281 and 35674372 were not available, so their hormone values are missing. Sections where the literature has no data say so explicitly.

---

## 1. Disease Information

**Overview.** POF22 is an autosomal recessive form of premature ovarian insufficiency (POI) caused by biallelic loss-of-function variants in **KASH5**. KASH5 is a meiosis-specific outer nuclear membrane protein of the LINC (linker of nucleoskeleton and cytoskeleton) complex. It couples telomeres to cytoplasmic dynein during meiotic prophase I. The same gene causes non-obstructive azoospermia (NOA) in men; NCBI/HPA list a male disease, SPGF88. Several families had both affected sisters (POI or diminished ovarian reserve, DOR) and affected brothers (NOA) ([HPA](https://www.proteinatlas.org/ENSG00000161609-KASH5/summary/gene); [GeneCards](https://www.genecards.org/card/KASH5)).

Key primary-paper quotes:
- PMID 35708642 (Zhang et al., *J Clin Endocrinol Metab* 2022;107:2589–2597, doi:10.1210/clinem/dgac368): *"A homozygous splicing site variant in KASH5 (c.747G > A) was identified."* and *"Our study is the first to report disorganized LINC complex participating in POI pathogenesis."*

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0957822, label "premature ovarian failure 22" | Confirmed via OLS4 |
| OMIM (phenotype) | 620548 | Given in brief; entry not read |
| OMIM (gene) | 618125 KASH5 | Via search snippet citing [PanelApp](https://panelapp-aus.org/panels/3166/gene/KASH5/) |
| NCBI Gene | 147872 | Confirmed via HPA |
| Ensembl | ENSG00000161609 | Confirmed via HPA |
| UniProt | Q8N6L0 (KASH5_HUMAN; 562 aa, about 62.8 kDa) | Confirmed via HPA |
| HGNC | HGNC:26520 per HPA | Not checked against HGNC |
| Location | 19q13.33 | Via search snippet |
| Orphanet / ICD-10 / ICD-11 / MeSH | No gene-specific codes found | Generic POI terms apply: ICD-10 E28.3 (primary ovarian failure), MeSH "Primary Ovarian Insufficiency". Not checked against those registries this session. |

**Synonyms:** POF22; KASH5-related POI; CCDC155-related POI. The gene was previously called CCDC155 (coiled-coil domain containing 155).

**Source type:** aggregated disease-level resources (OMIM, MONDO, PanelApp) built on a few published family case reports. No EHR or registry data exist.

## 2. Etiology

- **Causal factor:** genetic only. Biallelic (homozygous or compound heterozygous) KASH5 variants.
  - Most reported families are consanguineous: PMID 35587281 (first-cousin parents) and PMID 36864840 (first-cousin parents, Pakistan).
- **Genetic risk factors:** see Section 4.
  - KASH5 is also one of 20 new POI-associated genes found by burden analysis in a 1,030-patient POI exome cohort (Ke et al., *Nat Med* 2023;29:483–492, PMID 36732629): *"meiosis (CPEB1, KASH5, MCMDC2, MEIOSIN, NUP43, RFWD3, SHOC1, SLX4 and STRA8)"*.
- **Environmental risk factors:** none reported.
- **Protective factors and gene–environment interactions:** none reported.
- **Consanguinity:** the main population-level risk factor for homozygosity.

## 3. Phenotypes

| Phenotype | HPO (suggested) | Evidence / frequency | Onset / course |
|---|---|---|---|
| Premature ovarian insufficiency | HP:0008209 | 2/2 sisters (PMID 35708642); the female patient in the CCDC155 family (PMID 35587281) | Adult/reproductive age; progressive follicle depletion |
| Diminished ovarian reserve / low AMH | HP:0030341 (decreased circulating AMH) | 4/4 sisters (PMID 36864840). AMH: <0.03 ng/mL (age 44), 0.06 (age 39), 0.03 (age 37) | Progressive |
| Elevated FSH | HP:0008232 | FSH 65.6, 12.7 and 26.3 mIU/mL in 3 sisters (PMID 36864840) | Progressive |
| Elevated LH | HP:0011969 | LH 40.3, 11.0 and 11.9 mIU/mL (PMID 36864840) | — |
| Early menopause / secondary amenorrhea | HP:0008209 / HP:0000869 | Menopause at age 41 in 2 sisters (PMID 36864840) | — |
| Recurrent miscarriage | HP:0200067 | 3/4 sisters, ≥3 third-month losses each (4, 4 and 3 losses) (PMID 36864840) | — |
| Female infertility | HP:0008222 | 1/4 sisters never conceived (PMID 36864840); generally present in POI | — |
| Reduced antral follicle count | HP:0030341-adjacent; no exact term confirmed | 1 left and 2–3 right antral follicles, no dominant follicle (patient IV:6, age 36) | — |
| Recurrent hydatidiform mole / gestational trophoblastic neoplasia (possible association) | HP:0100767-related | One woman homozygous for KASH5 p.(Arg196His) (PMID 42503564, *J Assist Reprod Genet* 2026): *"The patient harboring the KASH5 variant experienced recurrent GTNs"* | Not established as part of POF22 |
| Male relatives: NOA, meiotic arrest | HP:0011961; HP:0000027 | PMIDs 35587281, 36864840, 35674372, 42443317 | Adult |

**Variable expressivity.** Ovarian phenotypes range from frank POI to DOR with years of fertility that end in recurrent miscarriage.

**Quality of life.** No validated QoL data exist for this disease. The general POI burden applies: infertility, pregnancy loss, and estrogen-deficiency symptoms.

## 4. Genetic/Molecular Information

**Gene.** KASH5 (CCDC155), NCBI Gene 147872, UniProt Q8N6L0. Function per UniProt via HPA: *"Required for telomere attachment to nuclear envelope in the prophase of meiosis"*. It also takes part in meiotic resumption and spindle formation in oocytes ([HPA](https://www.proteinatlas.org/Q8N6L0)). Structures of SUN1–KASH5 and SUN2–KASH5 are available (PDB 6R2I, 6WMF).

**Reported variants** (all germline; none have known ACMG/ClinVar classifications because ClinVar could not be reached):

| Variant | Type | Zygosity | Phenotype | Ref |
|---|---|---|---|---|
| c.747G>A (splice site) | Splice | Homozygous | POI in 2 sisters, Chinese (Shandong cohort). Variant disturbed KASH5 nuclear-membrane localization and SUN1 binding in vitro | PMID 35708642 |
| c.590T>C p.(Leu197Pro) | Missense | Homozygous | NOA + POI siblings, first-cousin parents. Mutant blocks nuclear-envelope distribution of CCDC155 and SUN1 enrichment there | PMID 35587281 |
| c.1270_1273del p.(Arg424Thrfs*20), ENST00000447857 (exon 17) | Frameshift | Homozygous | 4 sisters with DOR/recurrent miscarriage, 1 brother with NOA (Pakistani). No KASH5 protein in testis; truncated protein binds SUN1 more weakly | PMID 36864840 |
| NM_144688: c.979_980del p.(R327Sfs*21) plus a 19q13.33 deletion, chr19:g.49894043-49903011del (GRCh37) | Frameshift + CNV | Biallelic per title (abstract says "heterozygous" for each) | NOA proband; infertile sister also a carrier | PMID 35674372 |
| NM_144688.5: c.149-1G>A / c.876+1G>A | Splice (exon skipping shown by minigene) | Compound heterozygous | NOA (male) | PMID 42443317 |
| p.(Arg196His) | Missense | Homozygous | Recurrent GTN | PMID 42503564 |

- **Mechanism:** loss of function in every case.
- **Allele frequency:** gnomAD could not be reached; the papers call the variants rare or novel.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported. The only structural variant is the intragenic 19q13.33 deletion above.

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are known. Not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic KASH5 loss-of-function variants (splice, frameshift or missense) **lead to** absent or truncated KASH5 protein, or protein that is mislocalized and binds SUN1 poorly (PMIDs 35708642, 35587281, 36864840; human, in vitro).
2. Loss of KASH5 at the outer nuclear membrane **results in** failure to form the SUN1/2–KASH5 LINC complex. This uncouples meiotic telomere attachment sites on the nuclear envelope from cytoplasmic dynein–dynactin and microtubules.
   - Morimoto et al., PMID 22826121: *"KASH5 interacted with the microtubule-associated dynein-dynactin complex."*
   - Horn et al., PMID 24062341.
3. Uncoupling **abolishes rapid telomere-led chromosome movements in prophase I**. Telomeres still attach to the nuclear envelope, but this alone is not enough for pairing.
   - Horn et al., PMID 24062341: *"Males display meiotic arrest in which pairing of homologous chromosomes fails."*
4. Failed homolog pairing and synapsis **leads to** unrepaired DNA double-strand breaks and arrest at a zygotene-like stage. Evidence: pan-nuclear γH2AX in patient spermatocytes (PMID 36864840); *"unresolved DNA double-strand break repair"* (PMID 35587281); zygotene-like arrest in the human proband and Kash5 knockout mouse (PMID 35674372).
5. **Branch: female.** Arrested fetal or perinatal oocytes are removed by meiotic checkpoint surveillance. This **results in** a small primordial follicle pool and accelerated depletion. In Kash5 C-terminal-deleted mice: *"defective meiotic homolog pairing"* and accelerated oocyte depletion (PMID 35708642).
   - Step 5a (inferred): residual hypomorphic function allows a reduced pool to form. This would explain DOR followed by early menopause rather than primary amenorrhea.
   - Step 5b (inferred): in oocytes that survive, KASH5 also acts in meiotic resumption and spindle assembly. KASH5 depletion in mouse oocytes caused GV arrest (PMID 26842404: *"Most oocytes were arrested at the germinal vesicle (GV) stage after depletion of either SUN1 or KASH5."*). This may contribute to aneuploidy, recurrent miscarriage and possibly molar pregnancy. The link to miscarriage is unproven.
6. Follicle depletion **leads to** loss of ovarian estradiol, inhibin and AMH. That **results in** raised FSH/LH, early menopause and infertility, which is the clinical POI.
7. **Branch: male.** Spermatocyte arrest **results in** NOA.

**Ontology terms**
- **GO biological process:** homologous chromosome pairing at meiosis (GO:0007129); meiotic telomere clustering (GO:0045141); synapsis; oocyte maturation (GO:0001556); meiotic spindle organization (GO:0000212); ovarian follicle development (GO:0001541).
- **GO cellular component:** LINC complex / nuclear envelope (GO:0034993 / GO:0005635); nuclear outer membrane (GO:0005640).
- **CL:** oocyte (CL:0000023); primary oocyte (CL:0000654); granulosa cell (CL:0000501), secondary; primary spermatocyte (CL:0000656).

**Not reported:** metabolic changes, immune involvement, epigenetics and omics profiling. One exception: scRNA-seq showed similar LINC gene expression in human and mouse testis (PMID 35674372).

## 7. Anatomical Structures Affected

- **Primary organ:** ovary (UBERON:0000992), bilateral. Endocrine and reproductive systems.
- **Secondary effects:** consequences of estrogen deficiency (bone, cardiovascular) are inferred from general POI. Testis (UBERON:0000473) is affected in male relatives.
- **Tissue and cells:** ovarian follicle (UBERON:0001305); oocytes; spermatocytes.
- **Subcellular:** nuclear envelope and outer nuclear membrane at telomere attachment sites.

## 8. Temporal Development

- **Onset:** the germ-cell defect probably begins in fetal life, when oocytes enter prophase I. This is inferred from mouse data showing zygotene arrest and oocyte loss by 3 days postpartum (Kash5 del mice, as summarized in PMID 36864840).
- **Clinical onset:** reproductive adulthood. Seen as infertility, recurrent miscarriage, and menopause around age 41 (PMID 36864840).
- **Course:** insidious, progressive and lifelong. No remission is described.
- **Critical period:** before the follicle pool is exhausted. This is the window for fertility preservation.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (homozygous or compound heterozygous families). Inheritance assumed from these families and a search snippet citing OMIM; the OMIM entry itself was not read.
- **Penetrance:** complete in reported homozygotes, but with variable expressivity (POI versus DOR). No heterozygous phenotype is described.
- **Not reported:** anticipation and mosaicism.
- **Consanguinity:** prominent.
- **Populations:** Chinese and Pakistani families.
- **Prevalence:** unknown; under 10 families published.
- **Sex:** both sexes are affected (female POF22, male SPGF88).
- **Carrier frequency:** not available.

## 10. Diagnostics

- **Hormonal tests:** FSH (LOINC 15067-2) and estradiol show the hypergonadotropic hypogonadism pattern. AMH is low or undetectable. Transvaginal ultrasound shows a reduced antral follicle count.
- **Genetic testing:** exome sequencing was diagnostic in every reported family. Approach:
  - Rule out other causes first with karyotype (Turner syndrome/X abnormalities) and FMR1 premutation testing.
  - Then run an exome or POI gene panel that includes KASH5. KASH5 is green (high evidence) on the PanelApp Australia POI panel ([PanelApp](https://panelapp-aus.org/panels/3166/gene/KASH5/)).
  - Splice variants need RNA or minigene confirmation (PMID 42443317).
  - CNV analysis is needed: an intragenic deletion was found in PMID 35674372.
- **Differential diagnosis:**
  - Other meiotic POI genes: STAG3, SYCE1, MSH4, HFM1, TERB1, and others.
  - Turner syndrome; FMR1 premutation.
  - Autoimmune and iatrogenic POI.
- **Screening:** cascade testing of siblings in consanguineous families. Testing brothers is also relevant because of the NOA risk.

## 11. Outcome/Prognosis

- No data on survival or mortality impact. Life expectancy is presumably normal (inferred).
- **Morbidity:** infertility and recurrent pregnancy loss.
- **Inferred from general POI:** long-term estrogen-deficiency complications (osteoporosis, cardiovascular risk).
- **Possible risk:** gestational trophoblastic neoplasia, from a single report (PMID 42503564).
- **Prognostic factors:** residual AMH and antral follicle count at diagnosis (inferred).

## 12. Treatment

No disease-specific therapy exists, and no clinical trials were identified.

- **Hormone replacement therapy** (estrogen/progestin; NCIT "Hormone Replacement Therapy") until the usual age of menopause.
- **Fertility options:**
  - Oocyte donation IVF (NCIT "In Vitro Fertilization").
  - Possible oocyte or embryo cryopreservation while reserve remains. With DOR the yield may be low. Euploidy of any oocytes obtained is uncertain given the KASH5 spindle role (inferred).
- **For recurrent miscarriage:** consider karyotyping products of conception.
- **No pharmacogenomic issues.** Gene therapy and cell therapy are experimental only; the stem cell POI review is PMID 38397479.

## 13. Prevention

- **Primary prevention:** carrier testing, preimplantation genetic testing and prenatal testing for families with known variants.
- **Counseling:** 25% recurrence risk per pregnancy for carrier couples (autosomal recessive). Consanguinity counseling.
- **Secondary prevention:** early AMH and FSH testing in at-risk sisters, and referral for timely fertility preservation.
- **Tertiary prevention:** HRT, plus bone and cardiovascular monitoring.
- **Not applicable:** vaccines and environmental measures.

## 14. Other Species / Natural Disease

- **OMIA:** no naturally occurring disease found.
- **Orthologs:** mouse Kash5 (Ccdc155); zebrafish futile cycle (*fue*).
  - Horn et al.: *"Mice deficient in this Fue homologue are infertile."* (PMID 24062341).
  - The meiotic telomere–LINC–dynein mechanism is conserved; its yeast and worm counterparts are reviewed in PMID 40261310.
- **Zoonotic potential:** none.

## 15. Model Organisms

| Model | Phenotype | Ref |
|---|---|---|
| Kash5⁻/⁻ mouse | Infertile in both sexes; males arrest in meiosis with failed homolog pairing | PMID 24062341 (Horn 2013); also PMID 22826121 |
| Kash5 C-terminal-deleted mouse | Defective homolog pairing, accelerated oocyte depletion (POI-like) | PMID 35708642 |
| Kash5 del/del mouse (7-bp exon 15 deletion) | Zygotene arrest; oocytes lost by 3 dpp, none by P21. More severe than in patients (as summarized in PMID 36864840) | Zhang et al., cited in PMID 36864840 |
| Kash5 knockout (NOA study) | Zygotene-like arrest matching the human proband | PMID 35674372 |
| KASH5-knockdown mouse oocytes (in vitro) | GV arrest; spindle defects | PMID 26842404 |
| HEK293T transfection | Mutant localization and SUN1 co-IP | PMIDs 35708642, 35587281, 36864840 |

- **Limitation:** mouse null females have no follicles, whereas human patients keep some reserve (DOR/POI). This suggests the human variants are hypomorphic, or that oocyte selection differs between species.
- **Resources:** MGI (Kash5).

---

## Sources

**Primary papers**
- PMID 35708642: Zhang et al., *J Clin Endocrinol Metab* 2022
- PMID 35587281: Wu et al., *Hum Genet* 2022
- PMID 36864840: Hou et al., *Front Endocrinol* 2023 ([PMC9971600](https://pmc.ncbi.nlm.nih.gov/articles/PMC9971600))
- PMID 35674372: Yang et al., *Mol Hum Reprod* 2022
- PMID 42443317: Sun et al., *J Hum Genet* 2026
- PMID 42503564: Saharan et al., *J Assist Reprod Genet* 2026
- PMID 36732629: Ke et al., *Nat Med* 2023
- PMID 22826121: Morimoto et al., *J Cell Biol* 2012 ([PMC3410425](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410425))
- PMID 24062341: Horn et al., *J Cell Biol* 2013 ([JCB](https://rupress.org/jcb/article/202/7/1023/37394/A-mammalian-KASH-domain-protein-coupling-meiotic))
- PMID 26842404: Luo et al., *Sci Rep* 2016

**Databases and other links**
- [PanelApp Australia KASH5](https://panelapp-aus.org/panels/3166/gene/KASH5/)
- [GeneCards KASH5](https://www.genecards.org/card/KASH5)
- [Human Protein Atlas KASH5](https://www.proteinatlas.org/ENSG00000161609-KASH5/summary/gene)
- [HPA Q8N6L0](https://www.proteinatlas.org/Q8N6L0)
- [Springer: Wu et al. 2022](https://link.springer.com/10.1007/s00439-022-02459-4)
- [Nat Med 2023](https://link.springer.com/10.1038/s41591-022-02194-3)
- [KEGG H00627](https://www.kegg.jp/entry/H00627)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 10 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0200067` (1 mention) - the report calls it "Recurrent miscarriage"; HP calls it **Recurrent spontaneous abortion**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0030341` (2 mentions) - the report calls it "decreased circulating AMH"; HP calls it **Decreased circulating follicle stimulating hormone concentration**, and lists "Decreased circulating follicle stimulating hormone level" among its other names
- `HP:0008232` (1 mention) - the report calls it "Elevated FSH"; HP calls it **Elevated circulating follicle stimulating hormone level**, and lists "Elevated FSH level" among its other names
- `HP:0011969` (1 mention) - the report calls it "Elevated LH"; HP calls it **Elevated circulating luteinizing hormone level**, and lists "Elevated LH level" among its other names
- `GO:0007129` (1 mention) - the report calls it "GO biological process:** homologous chromosome pairing at meiosis"; GO calls it **homologous chromosome pairing at meiosis**
- `CL:0000023` (1 mention) - the report calls it "CL:** oocyte"; CL calls it **oocyte**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0001305` (1 mention) - the report calls it "Tissue and cells:** ovarian follicle"; UBERON calls it **ovarian follicle**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0957822` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.