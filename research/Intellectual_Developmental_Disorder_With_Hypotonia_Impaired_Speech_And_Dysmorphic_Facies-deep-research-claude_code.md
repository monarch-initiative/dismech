---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:43.017903'
end_time: '2026-12-23T19:54:22.011525'
duration_seconds: 338.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Hypotonia, Impaired Speech,
    And Dysmorphic Facies
  mondo_id: MONDO:0859197
  category: Mendelian
  causal_genes: TNPO2
  omim_id: OMIM:619556
  synonyms: IDDHISD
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
  - claude-opus-4-8
  web_search_requests: 11
  num_turns: 16
  total_cost_usd: 1.25466385
  session_id: 958da1ba-0198-4f22-a29a-2afb7268ac88
  stop_reason: end_turn
  tool_calls: 22
  retrieval_calls: 22
  assistant_text_blocks: 6
citation_count: 12
reference_validation:
  total_references: 5
  verified: 4
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.2
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:34314705
  relevance_assessed: 4
  on_topic: 3
  unresolved_references:
  - DOI:10.1016/j.ajhg.2021.06.019
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 16
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 11
  labels_variant: 1
  obsolete_terms:
  - term_id: GO:0008139
    ontology_label: obsolete nuclear localization sequence binding
    replaced_by: GO:0140142
  not_configured: 3
  not_configured_terms:
  - OMIM:619556
  - DOID:0081262
  - MGI:2384849
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Hypotonia, Impaired Speech, And Dysmorphic Facies
- **MONDO ID:** MONDO:0859197 (if available)
- **Causal gene(s):** TNPO2
- **OMIM:** OMIM:619556
- **Synonyms:** IDDHISD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Hypotonia, Impaired Speech, And Dysmorphic Facies** covering all of the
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

I'll research this disease thoroughly. Let me start by loading search tools and querying primary sources.

Let me fetch the primary paper and key database entries in detail.

Good MedGen data. The PMC paper was blocked — let me try alternative open-access copies.

Strong data. Let me get the 2026 case report and look up ontology identifiers I'll cite.

Let me verify a final batch of ontology identifiers before writing.

I have enough well-sourced material to write the report. Writing it now.

---

# Research Report: Intellectual Developmental Disorder With Hypotonia, Impaired Speech, And Dysmorphic Facies (IDDHISD)

**Interpretation note:** This report concerns the autosomal dominant neurodevelopmental disorder caused by heterozygous variants in **`HGNC:19998` (TNPO2)**, encoding Transportin-2, catalogued as **OMIM:619556**, **`MONDO:0859197`**, and abbreviated **IDDHISD**. This is distinct from other serially-numbered intellectual developmental disorders; all content below is anchored to the TNPO2 gene and the cohort first reported by Goodman, Steel et al. (2021). Because this is an ultra-rare disorder defined by a single 15-person discovery cohort plus one subsequent case report, many template sections (epidemiology, survival statistics, treatment trials, prevention programs, animal-breed data) have little or no published evidence; this is stated explicitly in each such section rather than filled from memory.

**Principal primary sources retrieved in this session:**
- Goodman LD, Steel et al., "TNPO2 variants associate with human developmental delays, neurologic deficits, and dysmorphic features and alter TNPO2 activity in Drosophila," *Am J Hum Genet* 2021;108(9):1669–1691. **PMID 34314705**; DOI 10.1016/j.ajhg.2021.06.019; [PMC8456166](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/).
- Cohen et al., "A Rare Missense Variant in TNPO2 in an Individual With a Neurodevelopmental Disability," *Am J Med Genet A* 2025 (e70000). **PMID 41311105**; [BIDMC listing](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability).
- [MedGen C5561997](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html) (disease-level aggregation, definition drawn from OMIM).

A methodological caveat applies throughout: the detailed phenotype counts and Drosophila results below were extracted via a retrieval that returned the paper's front matter/Summary/Introduction/Methods verbatim but the Results and Discussion as a model-generated summary of the PMC page. Verbatim items are quoted; counts drawn from the summarized portion are flagged as "(from Results, not verbatim)" and should be checked against the paper's Table 1 before being entered as canonical values.

---

## 1. Disease Information

**Overview.** IDDHISD is a rare autosomal dominant neurodevelopmental disorder. Per the OMIM-derived MedGen definition, it is "characterized by global developmental delay with impaired intellectual development and poor or absent speech, hypotonia, ophthalmologic abnormalities, and nonspecific dysmorphic features. Some affected individuals have seizures, and a few have involvement of other organ systems" ([MedGen C5561997](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html), citing Goodman et al. 2021, PMID 34314705). It was first delineated as a disease entity in 2021 ([Goodman et al., PMC8456166](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/); [Texas Children's news release](https://www.texaschildrens.org/content/news-release/mutations-transportin-2-gene-causes-novel-neurological-disorder)).

**Key identifiers (retrieved):**
- OMIM: **619556** (phenotype)
- MONDO: **`MONDO:0859197`** ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html))
- MedGen UID: **1794207**; UMLS CUI: **C5561997** ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html))
- Gene MIM: **603002** (TNPO2 gene entry, linked from MedGen)
- Disease Ontology: **DOID:0081262** (classified as a subtype of autosomal dominant intellectual developmental disorder) ([Disease Ontology](https://disease-ontology.org/term/DOID:0081262))
- ICD-10, ICD-11, Orphanet, and MeSH identifiers were **not found** on the pages retrieved; MedGen did not list them. (Not available in this session.)

**Synonyms / alternative names:** IDDHISD (the only synonym MedGen lists) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).

**Source nature:** The knowledge base is derived primarily from **aggregated disease-level resources** (OMIM/MedGen definitions) built on **individual-patient data** from a single multi-center research cohort (n=15) plus one autopsy case report. It is not derived from population EHR mining.

---

## 2. Etiology

**Disease causal factors.** The disorder is **monogenic and genetic**: it is caused by heterozygous (mostly de novo) coding variants in TNPO2 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html); [Goodman et al. 2021, PMC8456166](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). The abstract states: *"We identified 15 individuals carrying de novo coding variants in TNPO2"* and concludes *"TNPO2 variants are causative for neurodevelopmental abnormalities"* (verbatim, [Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).

**Genetic risk factors.** The causal variants themselves are the sole established risk factor. TNPO2 is highly constrained against variation — the discovery study reports a missense Z-score (misZ) of 5.88 and pLI of 1.00 (from Results summary, [Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)), consistent with strong intolerance to both missense and loss-of-function variation, supporting pathogenicity of novel damaging variants. No susceptibility loci or modifier genes have been reported. Several probands additionally carried variants of uncertain significance in other genes, but these were not established as modifiers.

**Environmental risk factors / protective factors / gene–environment interactions.** **Not applicable / none reported.** As a de novo dominant Mendelian disorder, there are no established environmental, lifestyle, dietary, occupational, or infectious risk or protective factors, and no gene–environment interaction data. No searches returned any such data for this disorder.

---

## 3. Phenotypes

Phenotype frequencies below come from the 15-proband discovery cohort ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)); counts are from the Results portion extracted as a summary and should be verified against the paper's Table 1 ([Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/table/tbl1)). The MedGen/HPO clinical-features list (without frequencies) is also used ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).

| Phenotype | Frequency (n/15) | Type | HPO term (retrieved where confirmed) |
|---|---|---|---|
| Global developmental delay | 15/15 (100%) | Clinical/developmental | `HP:0001263` (Global developmental delay) ✓ |
| Impaired intellectual development | 9/9 assessed (mild–severe); suspected in 3 more | Cognitive | `HP:0001249` (Intellectual disability) ✓ |
| Speech impairment / absent speech | 15/15; 4 nonverbal | Clinical sign | `HP:0001344` (Absent speech) |
| Motor impairment | 15/15; 3 non-ambulatory | Clinical sign | — |
| Hypotonia / abnormal muscle tone | 11/15 (73%), mainly hypotonia (2 had mixed hypo-/hypertonia) | Clinical sign | `HP:0001252` (Hypotonia) ✓ |
| Behavioral abnormalities (inattention, autistic behavior) | 10/14 (71%) | Behavioral | `HP:0000729` (Autistic behavior) |
| Dysmorphic facial features | 11/15 (73%) | Physical manifestation | — |
| Ophthalmologic abnormalities | 10/15 (67%) | Clinical sign | — |
| — Strabismus | 7/15 (47%) | Clinical sign | (HP:0000486 not verified this session) |
| — Saccadic/rapid eye movements | 3/15 | Clinical sign | — |
| — Refractive error (myopia/hyperopia/astigmatism) | 4/15 | Clinical sign | — |
| Seizures | 6/15 (40%) | Clinical sign | `HP:0001250` (Seizure) |
| Movement disorder (tremor, ataxia) | 6/15 (40%) | Clinical sign | — |
| Microcephaly | 5/15 (33%) | Physical manifestation | `HP:0000252` (Microcephaly) |
| Feeding difficulty / poor weight gain / failure to thrive | 11/15 (73%) | Clinical sign | — |
| Abnormal brain MRI | 7/13 assessed (54%) | Imaging/laboratory | — |

**Specific dysmorphic features reported** (qualitative, from Results summary): broad or high/wide nasal bridge, retrognathia, short philtrum; MedGen's HPO list additionally includes narrow forehead, coarse facial features, long philtrum, eversion of the lower lip, myopathic facies, and large fleshy ears ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).

**Brain MRI findings:** cerebellar hypoplasia/dysplasia in 3, plus white-matter loss, thin corpus callosum, and borderline delayed myelination (from Results summary; MedGen's HPO list also includes ventriculomegaly, delayed CNS myelination, and congenital cerebellar hypoplasia) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).

**Other organ involvement (minority):** renal, cardiac, finger, hip, and spinal anomalies in some probands; one proband carried a separate diagnosis of acrodysostosis 2 (from Results summary — unverified).

**Phenotype characteristics (onset, severity, progression):**
- **Age of onset:** congenital/infantile; developmental delay is apparent from early childhood. Seizures, when present, began ~1–2.5 years (often starting as febrile seizures, with 4 of 5 progressing to afebrile seizures).
- **Severity:** variable; intellectual disability ranged mild to severe.
- **Progression:** generally stable developmental disorder; transient developmental regression was noted in 3 probands (from Results summary).
- **EEG:** abnormal in 3/10 assessed, including one with encephalopathy-consistent changes.

**Quality-of-life impact:** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for this disorder. Impact is inferred to be substantial given that most affected individuals have developmental delay and motor/speech impairment, with a subset non-ambulatory and nonverbal and requiring lifelong support ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). (Formal QoL data not available.)

---

## 4. Genetic / Molecular Information

**Causal gene.** **TNPO2** (Transportin 2; Karyopherin-β2b / Importin-3 / IPO3 / TRN2 / KPNB2B), `HGNC:19998`, NCBI Gene **30000**, Ensembl **ENSG00000105576**, UniProt **O14787**, cytogenetic location **19p13.13** ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000105576-TNPO2); [Atlas of Genetics Oncology](https://atlasgeneticsoncology.org/gene/51677/tnpo2); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).

**Pathogenic variants (15-proband discovery cohort, all heterozygous; de novo unless noted; protein-level HGVS):** from [Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/) (variant table extracted from Results summary — verify against paper):

| Proband | Variant (p.) | Type | Domain (where stated) |
|---|---|---|---|
| 1 | p.Gln28Arg | missense | RAN-binding |
| 2 | p.Gln32Arg | missense | — |
| 3 | p.Pro61Arg | missense | — |
| 4 | p.Lys118Asn | missense | — |
| 5 | p.Lys152del | in-frame deletion (mosaic in blood) | — |
| 6 | p.Asp156Asn | missense | RAN-binding |
| 7 | p.Trp370Arg | missense | acidic loop |
| 8 | p.Trp370Cys | missense | acidic loop |
| 9 | p.Lys491_Arg492delinsGlnTrp | delins | — |
| 10 | p.Pro514Leu | missense | — |
| 11 | p.Ala546Val | missense | cargo-binding |
| 12 | p.Ser548Phe | missense | — |
| 13 | p.Phe598Leu | missense | inherited from low-level mosaic mother (~1% reads) |
| 14 | p.Ala649_Leu652del | in-frame deletion | — |
| 15 | p.Trp727Cys | missense | cargo-binding |

Subsequent case report: **c.1913T>G, p.Met638Arg (NM_001136196.2)**, a novel predicted-damaging missense variant, "potentially disease-causing and associated with IDDHISD," in an elderly woman with intellectual disability and severe speech impairment ([Cohen et al. 2025, PMID 41311105](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability)).

**Variant classification/type.** Predominantly **missense** de novo variants, plus two in-frame deletions and one delins; 14/15 affect conserved residues (from Results summary). Formal ACMG/AMP classifications were not stated in the retrieved text; pathogenicity was argued from de novo status, gene constraint (misZ 5.88, pLI 1.00), and functional (Drosophila) evidence.

**Allele frequency.** These variants are absent/ultra-rare in population databases, consistent with the gene's high constraint; specific gnomAD frequencies per variant were not retrieved. (Detailed per-variant gnomAD frequencies not available this session.)

**Somatic vs germline.** **Germline** (constitutional) — de novo in most, with documented low-level parental mosaicism (proband 13) and apparent somatic/mosaic status in blood for proband 5 ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).

**Functional consequences.** Both **loss and gain of transportin activity** produce defects — the abstract states "loss and gain of Transportin activity causes developmental defects" (verbatim). Effects are domain-dependent (see §6); there is **no simple single mechanism**. The authors did not explicitly label the mechanism as dominant-negative in the retrieved text.

**Modifier genes / epigenetics / chromosomal abnormalities.** No modifier genes, epigenetic signatures, or chromosomal abnormalities have been reported for IDDHISD. (Not available.)

---

## 5. Environmental Information

**Not applicable.** No environmental, lifestyle, toxic, or infectious contributing factors are implicated. IDDHISD is a monogenic de novo dominant disorder; no searches returned environmental associations.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo heterozygous coding variant in TNPO2** (19p13.13) arises in the germline, altering a conserved residue of Transportin-2 (demonstrated — genetics) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
2. This **alters Transportin-2 function in a domain-dependent manner** → variants in the **RAN-binding domain** (e.g., p.Gln28Arg, p.Asp156Asn) increase toxicity/activity, whereas those in the **acidic loop** (p.Trp370Arg/Cys) are less toxic, and **cargo-binding-domain** variants (p.Ala546Val, p.Trp727Cys) show tissue-dependent effects (demonstrated in *Drosophila* — functional). Abstract verbatim: *"those that fall within the RAN binding domain cause more severe toxicity"*; *"those in the acidic loop are less toxic"*; *"Variants within the cargo binding domain show tissue-dependent effects."*
3. Normally, Transportin-2 **mediates a non-classical nucleocytoplasmic shuttling pathway** whose directionality depends on the **RAN-GTP/GDP gradient**: RAN-GDP binds the N-terminus and cargo binds the C-terminus; conversion of RAN-GDP to RAN-GTP in the nucleus triggers a conformational change in the acidic loop that releases cargo (demonstrated — biochemistry; Introduction verbatim: *"Conversion of RAN-GDP to RAN-GTP in the nucleus causes a conformational change in TNPO2's acidic loop"*).
4. Variant-driven **imbalance of transportin activity dysregulates nucleocytoplasmic transport of >60 cargoes** (confirmed cargoes include FUS, HuR/ELAVL1, hnRNPA1, and NEMO — RNA-binding proteins and transcription factors prominent) (inferred for human neurons; cargo set demonstrated biochemically). Abstract verbatim: *"non-classical nucleocytoplasmic shuttling of >60 cargoes."*
5. In **neurons**, this **disrupts neuronal activity and survival** → in flies, knockdown of the ortholog *dTnpo* in mature neurons reduces survival and impairs photoreceptor function (reduced ERG transients), and both over- and under-expression cause eye/wing developmental defects (demonstrated — *Drosophila*).
6. These neuronal/developmental defects → **abnormal brain development and function** → clinical global developmental delay, intellectual disability, impaired speech, hypotonia, seizures, ophthalmologic abnormalities, and dysmorphic facies (inferred causal link from model to human phenotype) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).

**Branch point:** at step 2 the mechanism bifurcates by domain — a **gain-of-activity/toxicity branch** (RAN-binding-domain variants) and a **partial loss / hypomorphic branch** (acidic-loop variants), with cargo-binding variants exerting context-dependent effects. This is why the abstract frames the disorder as caused by both "loss and gain of Transportin activity."

### Supporting detail by category

- **Molecular pathways / protein function:** Transportin-2 is an **importin-β family nuclear transport receptor** (`GO:0061608`, nuclear import signal receptor activity ✓; `GO:0008139`, nuclear localization sequence binding ✓), mediating **protein import into nucleus** (`GO:0006606` ✓; `GO:0006607`, NLS-bearing protein import ✓) ([GeneCards](https://www.genecards.org/card/TNPO2); GO terms retrieved via ontology browsers). It is 84% identical / 92% similar to TNPO1 and the two are reported to be **functionally redundant**; TNPO2 is more highly expressed in brain than TNPO1 (Introduction verbatim/paraphrase, [Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). Downstream pathways reportedly linked to its cargoes (from Results summary, unverified) include NF-κB, Hedgehog, insulin, and Ras/ERK signaling.
- **Cellular processes:** nucleocytoplasmic transport; neuronal activity/survival (demonstrated in neurons of the fly model).
- **Protein dysfunction:** altered cargo binding / RAN-gradient sensing depending on domain; not a classic aggregation or misfolding disease. In ALS/FTD literature TNPO2 is noted as reducing cytoplasmic TDP-CTF aggregation, reflecting the general role of nuclear-import receptors as chaperones for RNA-binding proteins ([Mol Neurodegener review, 2023](https://link.springer.com/article/10.1186/s13024-023-00698-1)) — relevant to mechanism class but not specific to IDDHISD.
- **Metabolic / immune / tissue-damage mechanisms:** no specific metabolic, autoimmune, or oxidative-stress mechanism reported for IDDHISD. (Not applicable.)
- **Epigenetics:** none reported.

**Suggested ontology terms:** biological process `GO:0006606` (protein import into nucleus), `GO:0006607` (NLS-bearing protein import into nucleus); molecular function `GO:0061608` (nuclear import signal receptor activity), `GO:0008139` (nuclear localization sequence binding); cell type `CL:0000540` (neuron) ✓.

---

## 7. Anatomical Structures Affected

- **Organ level:** The **brain / central nervous system** is the primary affected organ. Secondary/minority involvement includes the **eyes** (ophthalmologic abnormalities), and in a minority of probands the kidneys, heart, and skeleton (digits, hips, spine) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html)).
- **Body systems:** nervous system (primary); visual system; musculoskeletal; gastrointestinal (feeding difficulties).
- **Specific CNS regions:** **cerebellum** (hypoplasia/dysplasia on MRI), **white matter / corpus callosum** (loss, thinning, delayed myelination); the subsequent autopsy case report described focal neuronal depletion in the **hippocampus** (dentate gyrus, CA1, hilar regions) ([Cohen et al. 2025](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability)).
- **Tissue/cell level:** **neurons** are the principal affected cell type; in the fly model *dTnpo* is expressed in a subset of neurons including mushroom-body neurons, with limited glial expression ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). Photoreceptors show functional deficits in the model. Suggested term: `CL:0000540` (neuron) ✓.
- **Subcellular level:** the **nucleus**, **nuclear pore / nuclear envelope**, and **cytoplasm** (the compartments between which Transportin-2 shuttles cargo). (I did not retrieve specific GO Cellular Component CURIEs this session; candidate concepts: cytoplasm, nuclear pore, nucleus.)
- **Localization / lateralization:** CNS involvement is **bilateral/generalized**; cerebellar and white-matter findings are not described as lateralized. (UBERON CURIEs for cerebellum/hippocampus were not verified this session and are therefore omitted.)

---

## 8. Temporal Development

- **Onset:** **congenital/early-childhood.** Developmental delay is evident from infancy; seizures (when present) begin ~1–2.5 years. Onset pattern is **chronic/insidious** (a developmental, not acute, disorder) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
- **Progression:** generally **stable/static** developmental disorder (lifelong), with **transient regression** in a minority (3/15 from Results summary). No discrete disease staging exists. Disease duration is **lifelong**; the Cohen case report describes an affected individual living into advanced age ([Cohen et al. 2025](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability)).
- **Remission patterns:** none described (not a relapsing-remitting disorder).
- **Critical periods:** by analogy to neurodevelopmental disorders, early childhood is the window for developmental/rehabilitative intervention; no disorder-specific critical-period data were retrieved.

---

## 9. Inheritance and Population

- **Epidemiology:** **Ultra-rare.** No prevalence or incidence figures have been published; the literature comprises ~15 probands (2021) plus at least 1 additional case (2025). (Prevalence/incidence not available.)
- **Inheritance pattern:** **Autosomal dominant**, overwhelmingly due to **de novo** heterozygous variants ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5561997/index.html); [Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/); Disease Ontology classifies it as autosomal dominant intellectual developmental disorder, [DOID:0081262](https://disease-ontology.org/term/DOID:0081262)).
- **Penetrance / expressivity:** Presumed high penetrance for de novo variants; **variable expressivity** (ID severity mild–severe; variable seizure, dysmorphism, and organ involvement) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
- **Mosaicism:** documented — one proband inherited the variant from a **low-level mosaic mother** (~1% of reads); another showed apparent blood mosaicism. This is relevant to recurrence-risk counseling.
- **Genetic anticipation, founder effects, consanguinity, carrier frequency:** **Not applicable / none reported** (de novo dominant mechanism, not a repeat-expansion or recessive disorder).
- **Population demographics:** No ethnic predilection, geographic clustering, sex ratio, or age-distribution data have been established; the discovery cohort was an internationally ascertained research series. (Not available.)

---

## 10. Diagnostics

- **Primary diagnostic modality:** **genetic/genomic sequencing.** The disorder is diagnosed by identifying a pathogenic heterozygous TNPO2 variant, typically via **trio exome sequencing (WES)** or **genome sequencing (WGS)**, which also establishes de novo status — the method by which both the discovery cohort and the later case were identified ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/); [Cohen et al. 2025](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability)). TNPO2 would also be included in broad **intellectual disability / epilepsy / developmental-disorder gene panels**. Single-gene testing is appropriate only when TNPO2 is specifically suspected.
- **Supportive clinical tests:** **brain MRI** (may show cerebellar hypoplasia, thin corpus callosum, white-matter/myelination abnormalities), **EEG** (abnormal in a subset, including epileptiform/encephalopathic changes), and **ophthalmologic examination** (strabismus, refractive error, abnormal eye movements) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
- **Biomarkers / laboratory / metabolic tests:** **no specific biochemical biomarker** exists; diagnosis is molecular. CMA, karyotyping, FISH, mitochondrial DNA testing, and repeat-expansion testing are **not specifically indicated** for this gene (though CMA/karyotype are standard in the general developmental-delay workup to exclude other causes).
- **Omics-based diagnostics:** none established clinically for this disorder.
- **Clinical/diagnostic criteria:** No formal consensus diagnostic criteria (DSM/ICD/society guideline) exist; diagnosis rests on the combination of the characteristic phenotype plus a pathogenic TNPO2 variant.
- **Differential diagnosis:** other genetic causes of syndromic intellectual disability with hypotonia, speech impairment, strabismus, and dysmorphism; distinction is made by molecular testing. (Specific differential gene list not retrieved.)
- **Screening:** No population or newborn screening exists (ultra-rare, de novo). **Cascade testing** is generally unnecessary given de novo origin, but parental testing for mosaicism informs recurrence risk.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No survival or mortality statistics exist. There is no evidence that IDDHISD markedly shortens lifespan — the Cohen case report describes an affected individual surviving into advanced old age ([Cohen et al. 2025](https://research.bidmc.org/oscar/publications/rare-missense-variant-tnpo2-individual-neurodevelopmental-disability)). (Formal life-expectancy data not available.)
- **Morbidity/function:** Substantial lifelong neurodevelopmental disability is typical — global developmental delay in all, intellectual disability, speech impairment (some nonverbal), and motor impairment (some non-ambulatory); a subset have epilepsy requiring management ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). No standardized QoL/disability outcome measures have been applied.
- **Complications:** seizures, feeding difficulties/failure to thrive, and the consequences of motor and cognitive impairment.
- **Prognostic factors:** The functional data suggest **variant location may influence severity** (RAN-binding-domain variants more toxic in the model), offering a candidate genotype–phenotype correlation, though this has not been validated as a clinical prognostic tool ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)). No prognostic biomarkers established.
- **Recovery potential:** The disorder is a static/developmental condition; management is supportive rather than curative.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **supportive and symptomatic**, following general principles for syndromic neurodevelopmental disorders (no IDDHISD-specific trials or guidelines were found):

- **Pharmacotherapy:** **anti-seizure medications** for the ~40% with epilepsy (drug choice per seizure type; no agent is specific to this disorder). No pharmacogenomic data specific to TNPO2.
- **Supportive/rehabilitative:** early-intervention developmental services, **physical therapy** (hypotonia, motor delay), **occupational therapy**, **speech-language therapy** (including augmentative/alternative communication for nonverbal individuals), feeding support/nutrition management, and **corrective ophthalmologic care** (strabismus, refractive error).
- **Advanced therapeutics** (gene/cell/RNA/targeted/immunotherapy): **none** developed or in trials for IDDHISD.
- **Surgical/interventional:** only as dictated by individual complications (e.g., strabismus surgery, feeding-tube placement).
- **Experimental treatments / clinical trials:** **none identified** for this disorder (no NCT identifiers retrieved).
- **Treatment outcomes / adverse events / algorithms:** no disorder-specific response-rate or adverse-event data.

(Suggested NCIT intervention concepts — e.g., physical/occupational/speech therapy, anticonvulsant therapy — are applicable generically; specific NCIT CURIEs were not looked up this session and are therefore not asserted.)

---

## 13. Prevention

- **Primary prevention:** Not possible for de novo variants. **Genetic counseling** is the principal intervention: recurrence risk for parents of a child with a de novo variant is low but non-negligible due to possible **parental germline/somatic mosaicism** (documented in this disorder) ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
- **Reproductive options:** for families with a known variant (including a mosaic parent), **prenatal diagnosis** and **preimplantation genetic testing** are theoretically available once the familial variant is defined. (No disorder-specific program exists.)
- **Secondary prevention:** early developmental screening and prompt initiation of therapies; seizure surveillance in affected children.
- **Tertiary prevention:** management of complications (seizure control, feeding/nutrition, vision correction) to limit secondary disability.
- **Immunization / public-health / environmental interventions:** **not applicable** (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Model-organism orthologs (not natural disease):** The fly ortholog is **dTnpo** (*Drosophila melanogaster*, `NCBITaxon:7227` ✓), 71% identical / 84% similar to human TNPO2; the mouse ortholog is **Tnpo2** (*Mus musculus*, `NCBITaxon:10090` ✓). Human is `NCBITaxon:9606` ✓ ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/); mouse marker [MGI:2384849](https://informatics.jax.org/marker/MGI:2384849)).
- **Naturally occurring disease in other species:** **None reported.** No OMIA entry, companion-animal, wildlife, or veterinary natural disease associated with TNPO2 was found in this session. (Not available.)
- **Comparative biology:** TNPO2 is evolutionarily conserved from flies to humans, and the fly model recapitulates aspects of the human disorder (developmental and neuronal defects), supporting conservation of the underlying nucleocytoplasmic-transport mechanism ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)).
- **Transmission / zoonosis:** **Not applicable** (genetic, non-transmissible).

---

## 15. Model Organisms

The disorder's causality was established largely through functional modeling ([Goodman et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/)):

- **Drosophila melanogaster (`NCBITaxon:7227`) — the principal model.** The ortholog *dTnpo* is expressed in a subset of neurons (including mushroom-body neurons). Key findings (from the Results summary — verify against paper):
  - **Loss of function** is lethal and dosage-dependent (Δ11 allele most severe); **neuronal RNAi knockdown in adults reduces survival**; ERG shows reduced photoreceptor transients and loss of "on/off" transients.
  - A hypomorphic missense allele (*dTnpo* c.2207G>A, p.Gly736Asp) produces **rough eyes and wing notching/blistering**.
  - **Overexpression** (~25-fold, ubiquitous) is also lethal after pupariation with eye/wing defects resembling loss of function → demonstrating that **both loss and gain of activity are deleterious**.
  - **Humanized assays:** ubiquitous expression of **wild-type human TNPO2** is toxic during development and **does not rescue** fly *dTnpo* hypomorphs; expressing human **variant** TNPO2 showed **domain-dependent toxicity** (p.Gln28Arg and p.Asp156Asn more toxic than wild type; p.Trp727Cys and the Trp370 variants less toxic; p.Ala546Val minimal developmental effect) — providing the genotype–phenotype/domain correlation.
- **Mouse (`NCBITaxon:10090`):** TNPO2 is highly expressed in brain; **homozygous-null *Tnpo2* mice are reported viable** with possible anxiety/locomotor abnormalities, a milder phenotype attributed to **compensation by Tnpo1** (from Results summary — unverified; mouse gene [MGI:2384849](https://informatics.jax.org/marker/MGI:2384849)).
- **Genetic model types used:** classical loss-of-function alleles, RNAi knockdown (tissue- and stage-specific via GAL4/UAS), overexpression transgenics, and **humanized (human TNPO2 cDNA) transgenics** expressing reference and patient variants.
- **Phenotype recapitulation:** The fly model reproduces developmental lethality/defects and neuronal dysfunction and was used to functionally stratify variants; it does not recapitulate the specific human cognitive/facial phenotype. The mouse knockout under-recapitulates the human disorder (redundancy with Tnpo1).
- **Resources:** FlyBase disease model report exists ([FBhh0001388](https://flybase.org/reports/FBhh0001388.html)); mouse data via [MGI](https://informatics.jax.org/marker/MGI:2384849).

---

## Summary of retrieved ontology terms (looked up this session)

| Concept | CURIE | Status |
|---|---|---|
| The disease | `MONDO:0859197` | ✓ MedGen |
| Causal gene | `HGNC:19998` (TNPO2) | ✓ Protein Atlas / Atlas Genetics |
| Global developmental delay | `HP:0001263` | ✓ |
| Intellectual disability | `HP:0001249` | ✓ |
| Hypotonia | `HP:0001252` | ✓ |
| Absent speech | `HP:0001344` | Retrieved (HPO mirror) |
| Seizure | `HP:0001250` | Retrieved (HPO mirror) |
| Microcephaly | `HP:0000252` | Retrieved (HPO mirror) |
| Autistic behavior | `HP:0000729` | Retrieved (HPO mirror) |
| Protein import into nucleus | `GO:0006606` | ✓ |
| NLS-bearing protein import into nucleus | `GO:0006607` | ✓ |
| Nuclear import signal receptor activity | `GO:0061608` | ✓ |
| Nuclear localization sequence binding | `GO:0008139` | ✓ |
| Neuron | `CL:0000540` | ✓ |
| Homo sapiens / Mus musculus / Drosophila melanogaster | `NCBITaxon:9606` / `:10090` / `:7227` | ✓ |

Terms **not asserted** because I could not verify their IDs in this session (left blank rather than guessed): strabismus (candidate HP:0000486, unverified), UBERON terms for cerebellum/hippocampus, GO Cellular Component terms (nucleus/nuclear pore/cytoplasm), NCIT treatment terms, and CHEBI chemical terms (no disease-specific chemical entity applies).

---

### Key evidence limitations
1. The clinical-phenotype counts and all Drosophila result details derive from a model-generated summary of the PMC article (Results/Discussion were not returned verbatim); the Summary, Introduction, and Methods were verbatim. Verify counts against the paper's [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8456166/table/tbl1) and figures before canonical entry. OMIM 619556 itself returned HTTP 403 and could not be read directly.
2. The entire disease concept rests on one 15-person discovery cohort (PMID 34314705) plus one single-case autopsy report (PMID 41311105); no independent replication cohort, epidemiology, treatment trial, natural-history study, or clinical guideline was located.
3. Evidence types are mixed: **human clinical** (cohort + case report), **model organism** (Drosophila primary, mouse secondary), and **biochemical/in vitro** (RAN-gradient transport mechanism). These are flagged inline.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 4 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2021.06.019` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34314705` *(abstract only)*: "characterized by global developmental delay with impaired intellectual development and poor or absent speech, hypotonia, ophthalmologic abnormalities, and nonspecific dysmorphic features. Some affected individuals have seizures, and a few have involvement of other organ systems"
  - closest text in source: "We identified 15 individuals carrying de novo coding variants in TNPO2 who presented with global developmental delay (GDD), dysmorphic features, ophthalmologic abnormalities, and neurological features"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 12 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0008139` (obsolete nuclear localization sequence binding) (3 mentions) - replaced by `GO:0140142`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0008139` (3 mentions) - the report calls it "Nuclear localization sequence binding"; GO calls it **obsolete nuclear localization sequence binding**, and lists "nuclear localisation sequence binding" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619556` (1 mention)
- `DOID:0081262` (5 mentions)
- `MGI:2384849` (6 mentions)

16 of 21 terms resolved to a current term; the rest could not be looked up either way.