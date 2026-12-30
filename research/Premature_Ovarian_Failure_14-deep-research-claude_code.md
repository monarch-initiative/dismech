---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:52:37.064079'
end_time: '2026-12-05T05:59:51.830287'
duration_seconds: 434.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 14
  mondo_id: MONDO:0044777
  category: Mendelian
  causal_genes: GDF9
  omim_id: OMIM:618014
  synonyms: POF14; GDF9-related primary ovarian insufficiency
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
  web_search_requests: 9
  num_turns: 21
  total_cost_usd: 1.1878841100000002
  session_id: 6ff20aa6-5468-4b39-91e5-4844b6428c3c
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 48
  retrieval_calls: 44
  assistant_text_blocks: 3
citation_count: 3
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 29
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0044777
    reported_labels:
    - cross-referenced in MedGen
    ontology_label: premature ovarian failure 14
  unresolvable_prefixes:
  - GDF9
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 14
- **MONDO ID:** MONDO:0044777 (if available)
- **Causal gene(s):** GDF9
- **OMIM:** OMIM:618014
- **Synonyms:** POF14; GDF9-related primary ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 14** covering all of the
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

I'm partway through the GDF9/POF14 research. Next I'll pull the paper abstracts and PMIDs from Europe PMC.

I have most of the sources. One last fetch for patient-level clinical details, then I'll write the report.

# Premature Ovarian Failure 14 (POF14; OMIM 618014; MONDO:0044777): GDF9-related primary ovarian insufficiency

**How I scoped this:** The report covers the disease defined by OMIM 618014 and MONDO:0044777. It is caused by **biallelic loss-of-function variants in *GDF9*** (growth differentiation factor 9, 5q31.1, NCBI Gene 2661). Heterozygous *GDF9* variants found in POI cohorts are covered separately as "susceptibility or uncertain" evidence. Where nothing was available for this ultra-rare disease, the section says so.

**Retrieval limits:** The OMIM pages (601918, 618014), Orphanet, the PubMed web pages and the full texts of Verma 2021 and Jaillard 2020 could not be retrieved. They returned proxy refusals, 403 errors or bot checks. Abstracts and metadata came from Europe PMC, MedGen, the PMC full text of Duan 2024, and search-engine snippets of OMIM, PanelApp and repository records.

**Ontology IDs:** Apart from the IDs supplied with the request, NCBI Gene 2661 and the MedGen UMLS CUIs, I did not retrieve any ontology accession numbers (HP, GO, CL, UBERON, NCIT). Ontology terms below are given by label only and are marked **[ID to verify]**.

**Quotes:** Abstract quotes are kept short (under 125 characters) because of source access limits.

---

## 1. Disease information

**Overview.** MedGen, using OMIM text, defines it this way: *"Premature ovarian failure-14 (POF14) is characterized by amenorrhea, hypoestrogenism, and elevated gonadotropin levels"* (MedGen C4693941, https://www.ncbi.nlm.nih.gov/medgen/C4693941). It is an autosomal recessive form of primary ovarian insufficiency (POI) caused by biallelic *GDF9* variants. It was first described in a 19-year-old Brazilian woman who was homozygous for *GDF9* c.783delC (França et al., *Clin Genet* 2018;93:408–411, **PMID 29044499**, DOI 10.1111/cge.13156).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | 618014 |
| OMIM (gene) | 601918 (GDF9) |
| MONDO | MONDO:0044777 (cross-referenced in MedGen) |
| MedGen / UMLS | UID 1646133; CUI C4693941 |
| NCBI Gene | 2661 (*GDF9*, 5q31.1) |
| Orphanet | No POF14-specific ORPHA code found in what I retrieved. It probably falls under the general POI entry. |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes. The general codes are ICD-10 E28.3 (primary ovarian failure) and MeSH "Primary Ovarian Insufficiency", but I did not retrieve or verify these in this session. |

**Synonyms:** POF14; Premature ovarian failure 14 (MedGen); GDF9-related primary ovarian insufficiency; "GDF9 syndrome" (Jordan et al. 2024, PMID 38942181).

**Source type:** All information is aggregated from individual case reports and small families in the published literature. There are no EHR or registry data.

---

## 2. Etiology

**Causal factor:** Genetic. Biallelic (homozygous or compound heterozygous) truncating or loss-of-function variants in *GDF9* cause the disease.

- **França 2018 (PMID 29044499).** Targeted massively parallel sequencing of a Brazilian idiopathic POI cohort found a homozygous c.783delC frameshift, p.(Ser262HisfsTer2), NM_005260.5. The mother and an unaffected sister were heterozygous. The variant was absent from 400 alleles of fertile Brazilian controls and from public databases. The authors state that *"the TMPS identified the first homozygous 1-bp deletion variant in GDF9"*.
- **Jaillard 2020 (*Maturitas* 141:9–19, PMID 33036707).** Exome sequencing of 10 women with POI. This is described as the *"second report of biallelic GDF9 and FANCM variants"*, and it validates *GDF9* as an autosomal recessive POI gene. The specific variant could not be retrieved.
- **Verma 2021 (*J Assist Reprod Genet* 38:1539–1543, PMID 33797006).** Two siblings with POI, both homozygous for c.604C>T p.(Gln202*). The authors write: *"This report helps establish a clear gene-disease association between GDF9 and POI."*
- **Duan 2024 (*Cell Commun Signal* 22:235, PMID 38643161).** Two unrelated women with subfertility, each compound heterozygous for a truncating allele plus p.Ser428Thr. This is a milder phenotype: defective antral follicle enlargement rather than overt POI.
- **Jordan 2024 (*Gene* 927, PMID 38942181).** In 1,281 patients with POI or diminished ovarian reserve (DOR), 19 *GDF9* variants were found in 36 patients (2.8%). There was one homozygous frameshift carrier, and her heterozygous mother has normal ovarian function. The authors concluded this *"strongly suggests that GDF9 syndrome is an autosomal recessive disorder"*.

**Genetic risk and susceptibility (heterozygous or uncertain)**

- **Heterozygous missense variants.** Laissue 2006 sequenced 203 POF patients and found GDF9 p.Ser186Tyr (heterozygous). The authors concluded the genes *"are not a major cause of ovarian insufficiency, [but] may be involved in POF"* (*Eur J Endocrinol* 154:739, **PMID 16645022**). Other screening studies: Chand 2006 (PMID 17027369), Zhao 2007, 100 Chinese women (PMID 17482612), Wang 2010 (PMID 19438907), Kumar 2017 (PMID 28377898). Jordan 2024 found that common missense variants were **not** over-represented relative to controls and treats most as variants of uncertain significance (VUS).
- **Heterozygous stop-loss.** c.1364A>C p.(*455Serext*8) in a 38-year-old with secondary amenorrhea and a pituitary lesion (Marinakis 2022, *Menopause* 29:491, **PMID 35013061**). The authors propose unstable dimers and say *"rapid proteolytic degradation may take place and inhibit homo/heterodimer formation"*.
- **Promoter duplication.** A 475-bp tandem duplication of the *GDF9* promoter containing three NOBOX-binding elements and an E-box. The authors state: *"This aberration is likely causative of POI"* (Norling 2014, *Hum Reprod* 29:1818, **PMID 24939957**).
- **Common SNPs.** Four *GDF9* SNPs (c.134-694G>A, c.-31-951G>A, c.-152G>C, g.1073C>T) were not associated with POI (Santos 2019, **PMID 31392662**).
- **Possible modifier gene.** *BMP15* is the most plausible modifier, based on mouse dosage interaction: Bmp15⁻/⁻ Gdf9⁺/⁻ females are more severely affected (Yan 2001, **PMID 11376106**). This has not been shown in humans.

**Environmental risk factors, protective factors and gene–environment interactions:** None reported for POF14. No protective variants are known.

---

## 3. Phenotypes

The HPO-derived features below are those listed in MedGen for POF14. Frequencies cannot be calculated from fewer than about 6 biallelic cases.

| Phenotype (HPO label) | Type | Onset | Notes / frequency | Source |
|---|---|---|---|---|
| Primary amenorrhea [ID to verify] (MedGen 115918) | Clinical sign | Adolescence | Listed for the França proband; per-case details for others could not be retrieved | MedGen; PMID 29044499 |
| Secondary amenorrhea [ID to verify] | Clinical sign | Adult | Seen in the heterozygous stop-loss case (uncertain causality) | PMID 35013061 |
| Elevated circulating FSH [ID to verify] (CUI C4021550) | Lab | Adolescence/adult | Defining feature | MedGen |
| Elevated circulating LH [ID to verify] (CUI C4023101) | Lab | — | Defining feature | MedGen |
| Serum estradiol below reference range / hypoestrogenism [ID to verify] (CUI C0241011) | Lab | — | Defining feature | MedGen |
| Primary ovarian insufficiency / female infertility [ID to verify] | Clinical | — | All biallelic POI cases | PMIDs 29044499, 33797006, 33036707 |
| Diminished ovarian reserve, low AMH, low antral follicle count (milder, compound-heterozygous presentation) | Lab / imaging | 30s | P1: AMH 0.78 ng/mL, FSH 16.24, AFC 5; P2: AMH 1.93 ng/mL, FSH 15.58, AFC 9 | PMID 38643161 |
| Premature estradiol rise with small (4–6 mm) follicles and failed follicle enlargement during stimulation | Lab / imaging | Adult | Both Duan probands, with estradiol about 200–400 pg/mL | PMID 38643161 |

**Severity and progression:** Severity varies with genotype. Homozygous truncation gives POI (França, Verma). Truncating plus hypomorphic (S428T) gives subfertility with live births after IVF (Duan 2024). A sister with the same compound genotype as Duan's P2 had regular cycles and conceived naturally, so penetrance and expressivity are incomplete.

**Quality of life:** No disease-specific data. The general consequences of POI are infertility, estrogen-deficiency symptoms and psychological burden, and the ESHRE guideline covers the sequelae (PMID 27008889). No EQ-5D or SF-36 data exist for POF14.

---

## 4. Genetic / molecular information

- **Gene:** *GDF9*, chromosome 5q31.1, NCBI Gene 2661, OMIM 601918. HGNC ID not retrieved. Reference transcript NM_005260.5.
- **Protein:** An oocyte-secreted TGF-β superfamily ligand, made as a pro-protein and processed by furin. It forms GDF9:BMP15 heterodimers ("cumulin"; Akin 2022, PMID 34984599) and signals through SMAD2/3 (Duan 2024).

**Variants reported**

| Variant (NM_005260.5) | Type | Zygosity / case | Classification (author/OMIM) | Population frequency | Function | PMID |
|---|---|---|---|---|---|---|
| c.783delC p.(Ser262HisfsTer2) | Frameshift (exon 3) | Homozygous; Brazilian proband, 19 y | OMIM allelic variant 601918.0001; pathogenic | Absent from databases and from 400 control alleles | Predicted premature termination codon (PTC), LoF | 29044499 |
| c.604C>T p.(Gln202*) | Nonsense | Homozygous; 2 siblings | Pathogenic (authors) | Not retrieved | Predicted LoF | 33797006 |
| c.627_628del p.(His209GlnfsTer6) | Frameshift | Compound heterozygous with S428T | Novel | Absent from gnomAD | No mature GDF9 detected | 38643161 |
| c.961C>T p.(Gln321*) | Nonsense | Compound heterozygous with S428T | Novel | Absent from gnomAD | No mature GDF9 detected; reduced GDF9 in follicular fluid | 38643161 |
| c.1283G>C p.(Ser428Thr) | Missense (hypomorph) | Trans to the truncating alleles; 8/1,039 heterozygotes with normal ovarian response | Hypomorphic | gnomAD AF 0.00359 | More precursor, less mature GDF9; reduced BMP15 binding; reduced SMAD2 phosphorylation | 38643161 |
| Homozygous frameshift (one patient) | Frameshift | Homozygous | Likely pathogenic | — | LoF | 38942181 |
| Biallelic variant(s), not retrieved | — | Biallelic | Pathogenic (authors) | — | Functional support stated | 33036707 |

- **Origin:** All germline. Not applicable to COSMIC.
- **Mechanism:** Loss of function. Recessive inheritance is supported by unaffected heterozygous mothers and sisters (PMIDs 29044499, 38942181).
- **ClinVar / ClinGen:** MedGen links to ClinVar *GDF9* entries, but individual ClinVar classifications and a ClinGen validity curation were not retrieved. PanelApp Australia rates *GDF9* green (high evidence) for POI (https://panelapp-aus.org/panels/3166/gene/GDF9/).
- **Modifier genes:** *BMP15* (mouse evidence only, PMID 11376106).
- **Epigenetics:** No data for humans. In sheep, a 5-methylcytosine site affects tissue-specific *GDF9* expression (Pan 2018, PMID 30405007).
- **Chromosomal abnormalities:** No large structural variants. A small promoter duplication has been reported (PMID 24939957).

---

## 6. Mechanism / pathophysiology

**Causal chain** (based on mouse and in vitro evidence, inferred for humans)

1. **Biallelic *GDF9* truncating variants** lead to absent or reduced secretion of mature GDF9. This is shown in vitro for Q321X and His209fs: no mature GDF9. It is also shown in patient follicular fluid, where GDF9 was reduced (Duan 2024, PMID 38643161). For homozygous c.783delC and c.604C>T, it is inferred from the predicted PTC.
2. **Loss of GDF9** results in loss of the GDF9 homodimer and GDF9:BMP15 heterodimer (cumulin). All of the variants also reduced mature BMP15 secretion, and S428T reduced GDF9–BMP15 binding (PMID 38643161).
3. **Reduced ligand** leads to less ALK5-type receptor/SMAD2/3 signaling in granulosa cells. Reduced SMAD2 phosphorylation was shown in human luteinized granulosa cells (PMID 38643161).
4. **Loss of oocyte-to-granulosa signaling** results in failure of granulosa cell proliferation and arrest of follicles at the primary one-layer stage. This is demonstrated in Gdf9⁻/⁻ mice: *"Follicular development is blocked beyond the primary one-layer follicle stage"* (Dong 1996, **PMID 8849725**). Granulosa cells *"fail to proliferate"* and theca precursors are not recruited (Elvin 1999, **PMID 10379899**).
   - **Branch, hypomorphic (compound heterozygous with S428T):** Follicles progress to the antral stage but enlarge poorly. Ki-67 is reduced, steroidogenesis starts too early (Star expressed early) and estradiol rises prematurely. The result is subfertility rather than POI (Gdf9 Q308X/S415T mice and patients, PMID 38643161).
5. **Follicle arrest** leads to no antral or preovulatory follicles, no ovulation and loss of ovarian estradiol production. With the oocyte gone, cells form steroidogenic clusters (mouse, PMID 10379899).
6. **Hypoestrogenism and low inhibin** lead to loss of negative feedback, so FSH and LH rise (hypergonadotropic hypogonadism).
7. **Clinically**, this produces amenorrhea (primary or secondary), infertility and the consequences of estrogen deficiency.

**Checklist detail**

- **Pathways:** TGF-β/BMP signaling, SMAD2/3 phosphorylation, furin pro-protein processing. Downstream, *P4ha2* was downregulated in mutant mouse granulosa cells, and GDF9 stimulated P4HA2 in human granulosa cells (PMID 38643161).
- **Cellular processes:** granulosa cell proliferation; theca cell recruitment; ovarian follicle development; oocyte–somatic cell communication. Suggested GO labels [IDs to verify]: "ovarian follicle development", "positive regulation of granulosa cell proliferation", "transforming growth factor beta receptor signaling pathway", "SMAD protein signal transduction".
- **Protein dysfunction:** loss of function (truncation, absent mature peptide), reduced heterodimerization (S428T), and unstable extended protein (stop-loss hypothesis, PMID 35013061).
- **Immune, metabolic, epigenetic and omics data:** none reported for POF14. The only omics data are granulosa-cell RNA-seq from the mouse model (PMID 38643161).
- **Cell types (CL labels, IDs to verify):** oocyte (source of GDF9); granulosa cell (target); theca cell (not recruited).

---

## 7. Anatomical structures affected

- **Primary organ:** ovary (UBERON label "ovary"), bilateral.
- **Secondary effects:** the hypothalamic–pituitary axis (raised gonadotropins), and estrogen-dependent tissues such as bone and the cardiovascular system. These are general POI sequelae (PMID 27008889) and have not been documented for POF14. In mice, the compound-heterozygous model showed atypical endometrial hyperplasia at 32–34 weeks (PMID 38643161).
- **Tissue and cells:** ovarian follicle, specifically the primary follicle, granulosa layer and theca. Cells involved are the oocyte, granulosa cells and theca precursors.
- **Subcellular:** GDF9 is a secreted protein, so the relevant compartments are the extracellular space and the Golgi/secretory pathway, where furin processing occurs (GO CC labels "extracellular space", "trans-Golgi network" [IDs to verify]).
- **Laterality:** bilateral.

---

## 8. Temporal development

- **Onset:** Puberty to young adulthood in homozygous truncating cases (the index case was diagnosed at 19). The milder compound-heterozygous presentation came to attention at ages 30–36 through infertility (PMID 38643161). Onset is insidious.
- **Course:** Chronic and lifelong. Mouse data point to a developmental block rather than progressive depletion.
- **Remission:** None reported. Pregnancy was achieved with IVF in hypomorphic cases (PMID 38643161).
- **Critical period:** Before or at puberty, which matters for pubertal induction in primary amenorrhea and for fertility counselling.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (PMIDs 29044499, 38942181, 33036707).
- **Penetrance and expressivity:** Heterozygous carriers are unaffected. A sister with the same compound-heterozygous genotype (truncating + S428T) as Duan's P2 was fertile, so penetrance is incomplete and expressivity varies in hypomorphic genotypes (PMID 38643161).
- **Prevalence:** Unknown. Only about 6 or more biallelic cases are reported in the retrieved literature. In 1,281 POI/DOR patients, only one homozygous LoF case was found, which is under 0.1% of that cohort (PMID 38942181).
- **Consanguinity, founder effects, anticipation and mosaicism:** None documented in what I retrieved.
- **Populations:** Brazilian (França), the Verma 2021 family (ancestry not retrieved), Chinese (Duan 2024), and the French and Australian cohorts (Jordan, Jaillard).
- **Carrier frequency:** Not established. The hypomorphic S428T allele has a gnomAD AF of 0.00359.
- **Sex:** Only females show a phenotype. Gdf9 is dispensable for male fertility in mice (Dong 1996, PMID 8849725).

---

## 10. Diagnostics

- **Laboratory tests:** FSH, which is raised; under ESHRE criteria POI also requires oligo/amenorrhea for at least 4 months (PMID 27008889; I did not retrieve the exact threshold in this session). Also LH, estradiol (low) and AMH (low; PMID 38643161).
- **Imaging:** Pelvic ultrasound for antral follicle count and ovarian size. Follicular monitoring during stimulation can show early estradiol rise with arrested follicle enlargement (PMID 38643161).
- **Exclusion work-up for POI:** Karyotype (46,XX in the Duan probands) and *FMR1* premutation testing, which were normal in the Marinakis case (PMID 35013061). Autoimmune and iatrogenic causes should also be excluded.
- **Genetic testing:** An exome or POI gene panel that includes *GDF9* (PanelApp green). Verma 2021 recommends *"routine evaluation for GDF9 variants"* in POI genomic testing (PMID 33797006). Exome sequencing found the cases in Jaillard 2020 and Duan 2024, and targeted NGS found the França case. Copy-number analysis can detect promoter duplications (PMID 24939957). Sanger segregation is needed to confirm the variants are in trans.
- **Differential diagnosis:** Other monogenic POI types (e.g., *BMP15*, *FIGLA*, *NOBOX*, *STAG3*, *FANCM*, *FSHR*, *NR5A1*, *MCM9*), Turner syndrome, *FMR1* premutation, and autoimmune or iatrogenic POI. Ke 2023 found a genetic contribution in 23.5% of 1,030 POI patients, with *NR5A1* and *MCM9* the most frequent (*Nat Med* 29:483; DOI 10.1038/s41591-022-02194-3; PMID not retrieved).
- **Screening:** No population screening. Cascade testing of female siblings is reasonable, given affected siblings (PMID 33797006).

---

## 11. Outcome / prognosis

- **Mortality and survival:** No disease-specific data. POF14 is not known to be life-limiting.
- **Morbidity:** Infertility and estrogen deficiency. General POI sequelae (bone, cardiovascular, psychological) are covered in the ESHRE guideline (PMID 27008889) but have not been documented for POF14.
- **Prognostic factor:** Genotype. Homozygous truncation leads to POI. Truncating plus hypomorph allowed live births after IVF and frozen embryo transfer in both Duan probands (PMID 38643161).

---

## 12. Treatment

No GDF9-specific therapy exists. Management follows general POI care (ESHRE guideline, PMID 27008889, which has 99 recommendations, including 24 on HRT and 5 on puberty induction; the guideline says *"many of the recommendations are based on expert opinion or indirect evidence."*).

- **Hormone replacement therapy** with estrogen plus progestogen (NCIT label "Hormone Replacement Therapy" [ID to verify]).
- **Puberty induction** for primary amenorrhea.
- **Fertility treatment:** Oocyte donation IVF for complete POI (general POI practice). In the hypomorphic presentation, adjusted controlled ovarian stimulation and IVF/ICSI with frozen embryo transfer led to live births (PMID 38643161).
- **Experimental:** Recombinant cumulin and "super-GDF9" improved blastocyst rates in mouse IVM, from 53.9% to 73.6% and 70.4% (Akin 2022, **PMID 34984599**). This is preclinical and has not been applied to patients.
- **Gene, cell and RNA therapy, and clinical trials:** None found.
- **Pharmacogenomics:** Not applicable.

---

## 13. Prevention

- **Primary prevention:** Not possible apart from reproductive genetic options. Carrier testing of partners and PGT-M are options for known familial variants (general practice, not GDF9-specific).
- **Secondary prevention:** Early genetic diagnosis in sisters of probands, with fertility counselling. Fertility preservation can be considered if follicles remain; this is inferred and has not been documented for POF14.
- **Tertiary prevention:** HRT to protect bone and cardiovascular health (PMID 27008889).
- **Counselling:** Autosomal recessive, so siblings have a 25% recurrence risk. Heterozygous carriers are unaffected (PMIDs 29044499, 38942181).
- **Vaccination and environmental measures:** Not applicable.

---

## 14. Other species / natural disease

- **Sheep (*Ovis aries*):** *GDF9* variants (FecG alleles, e.g., FecG^H and FecG^E/F) are dosage-sensitive fecundity mutations. Heterozygotes have higher ovulation rate and litter size, and some alleles cause infertility when homozygous. The many association studies include Mullen 2013, Belclare/Cambridge sheep (PMID 23301039); Holm 2022, a frameshift deletion in Icelandic Loa sheep (PMID 34967038); CRISPR introduction of FecG^F (Xu 2023, PMID 36525857); and a meta-analysis of the G1/G4 polymorphisms (PMID 38370904). The homozygous-infertility detail for specific FecG alleles comes from background knowledge and was not confirmed in retrieved abstracts. The parallel BMP15 paradigm in Inverdale sheep is well documented: heterozygotes have increased ovulation and homozygotes have *"primary ovarian failure"* (Galloway 2000, **PMID 10888873**).
- **Cattle:** *GDF9/BMP15* variation has been studied in relation to twinning (Zhang 2010, CBA record).
- **Zoonotic potential:** Not applicable. No OMIA ID was retrieved.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | PMID |
|---|---|---|---|
| *Gdf9*⁻/⁻ knockout mouse | Female infertility; follicles arrested at the primary one-layer stage; oocyte growth and zona pellucida normal; males fertile; heterozygotes normal. Abstract: *"GDF-9 is the first oocyte-derived growth factor required for somatic cell function in vivo"* | Strong match for complete POI, including recessive inheritance | 8849725 |
| *Gdf9*⁻/⁻ ovary characterization | No theca markers; granulosa cells of type 3b follicles fail to proliferate; post-oocyte-loss steroidogenic clusters | Explains the mechanism | 10379899 |
| *Bmp15*⁻/⁻ *Gdf9*⁺/⁻ mouse | More severe than Bmp15⁻/⁻; *"dosage of intact Bmp15 and Gdf9 alleles directly influences the destiny of the oocyte"* | Shows digenic and dosage effects | 11376106 |
| *Gdf9* Q308X/Q308X knock-in (CRISPR) | Infertile; only primordial and primary follicles | Models homozygous truncation | 38643161 |
| *Gdf9* Q308X/S415T knock-in (CRISPR, GemPharmatech; Gdf9 NM_008110.2) | Infertile over 3 months; smaller ovaries; poor follicle enlargement; early estradiol rise; atypical endometrial hyperplasia | Recapitulates the patient's hypomorphic phenotype | 38643161 |
| *Gdf9* S415T/S415T mouse | Fertile, smaller litters | Mild hypomorph | 38643161 |
| Sheep FecG (natural and CRISPR) | Altered ovulation rate | Large-animal dosage model | 36525857, 34967038 |

**Limitations:** Mice are polyovulatory, so dosage effects differ from monovulatory humans and sheep. No human iPSC, organoid or in vitro follicle models were found. Repositories include MGI, IMSR and MMRRC, but specific stock IDs were not retrieved.

---

## Key references

- França MM et al. *Clin Genet* 2018;93:408–411. PMID 29044499
- Jaillard S et al. *Maturitas* 2020;141:9–19. PMID 33036707
- Verma KP et al. *J Assist Reprod Genet* 2021;38:1539–1543. PMID 33797006 (PMC8266936)
- Duan H et al. *Cell Commun Signal* 2024;22:235. PMID 38643161 (PMC11031944)
- Jordan P et al. *Gene* 2024;927. PMID 38942181
- Marinakis NM et al. *Menopause* 2022;29:491–495. PMID 35013061
- Norling A et al. *Hum Reprod* 2014;29:1818–1827. PMID 24939957
- Laissue P et al. *Eur J Endocrinol* 2006;154:739–744. PMID 16645022
- Santos M et al. *J Assist Reprod Genet* 2019;36:2163–2169. PMID 31392662
- Liu MN et al. *Hum Fertil* 2021;24:325–332 (review). PMID 31607184
- Dong J et al. *Nature* 1996;383:531–535. PMID 8849725
- Elvin JA et al. *Mol Endocrinol* 1999;13:1018–1034. PMID 10379899
- Yan C et al. *Mol Endocrinol* 2001;15:854–866. PMID 11376106
- Galloway SM et al. *Nat Genet* 2000;25:279–283. PMID 10888873
- ESHRE Guideline Group on POI. *Hum Reprod* 2016;31:926–937. PMID 27008889
- Akin N et al. *J Assist Reprod Genet* 2022;39:127–140. PMID 34984599
- Ke H et al. *Nat Med* 2023;29:483–492. DOI 10.1038/s41591-022-02194-3
- MedGen C4693941: https://www.ncbi.nlm.nih.gov/medgen/C4693941
- PanelApp Australia, GDF9: https://panelapp-aus.org/panels/3166/gene/GDF9/ and https://panelapp-aus.org/panels/4455/gene/GDF9/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 29 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0044777` (3 mentions) - the report calls it "cross-referenced in MedGen"; MONDO calls it **premature ovarian failure 14**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GDF9`.