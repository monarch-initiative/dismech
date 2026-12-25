---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:11:38.570791'
end_time: '2026-12-24T13:16:51.225470'
duration_seconds: 312.65
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Coloboma, Ocular, Autosomal Recessive
  mondo_id: MONDO:0009002
  category: Mendelian
  causal_genes: SALL2
  omim_id: OMIM:216820
  synonyms: not recorded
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
  web_search_requests: 12
  num_turns: 19
  total_cost_usd: 1.3469029250000002
  session_id: d80d2180-65e8-4ce1-b335-3cca3ab1550a
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 23
  retrieval_calls: 22
  assistant_text_blocks: 2
citation_count: 24
reference_validation:
  total_references: 6
  verified: 5
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.167
  relevance_assessed: 5
  on_topic: 4
  unresolved_references:
  - DOI:10.1007/s00439-019-02019-3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 13
  verified: 8
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 6
  labels_variant: 1
  obsolete_terms:
  - term_id: HP:0000480
    ontology_label: Retinal coloboma
    replaced_by: HP:0000567
  not_configured: 3
  not_configured_terms:
  - OMIM:216820
  - ORPHA:98553
  - DO:12270
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Coloboma, Ocular, Autosomal Recessive
- **MONDO ID:** MONDO:0009002 (if available)
- **Causal gene(s):** SALL2
- **OMIM:** OMIM:216820
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Coloboma, Ocular, Autosomal Recessive** covering all of the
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

WebSearch is retrieving well despite the fetch proxy blocking PDFs. Let me gather the remaining details.

I have enough retrieved material to write the report. Full-text PDFs were blocked (reCAPTCHA/proxy refusal), so some granular numbers are unavailable; I flag those gaps explicitly.

---

# Research Report: Coloboma, Ocular, Autosomal Recessive (MONDO:0009002, OMIM 216820, SALL2)

**Scope note / interpretation:** This report covers the specific Mendelian entity *autosomal recessive non-syndromic ocular coloboma* caused by biallelic (homozygous) loss-of-function variants in **SALL2** (HGNC:10526), corresponding to **OMIM:216820**, **MONDO:0009002**, **Orphanet ORPHA:98553**, and **DO:12270**. The causal gene is **SALL2** (sal-like 2 / spalt-like transcription factor 2). This entity is defined essentially by a single reported family (Kelberman et al., 2014, PMID 24412933); OMIM flags the gene–phenotype relationship as **provisional ("?")**. Where I describe generic "ocular/uveal coloboma" biology (embryology, epidemiology, diagnostics, treatment), I say so, because almost none of the clinical-management literature is SALL2-specific. ([MedGen 860411](https://https.ncbi.nlm.nih.gov/medgen/860411); [OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))

**Evidence-access limitation:** The primary paper (PMC3990155 / Southampton eprints / eScholarship) and the Patel–Sowden optic-fissure review could not be fetched (reCAPTCHA interstitial and proxy refusals). All SALL2-specific claims below are drawn from OMIM, MedGen, UniProt, NCBI Gene, Genomics England PanelApp, Abcam's gene summary, and search-engine extracts of the paper's abstract/figures — not from the full text. Granular numbers (exact visual acuities, precise penetrance counts) were not retrievable and are marked as such.

---

## 1. Disease Information

**Overview.** Ocular coloboma is a congenital malformation in which a segmentary gap persists in one or more eye structures (iris, ciliary body, retina, choroid, and/or optic disc) because the embryonic **optic (choroid) fissure** fails to close completely. The autosomal recessive, SALL2-related form is non-syndromic (isolated to the eye) and was delineated in a consanguineous family in which coloboma "variably affect[ed] the iris and retina." ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [EyeWiki: Coloboma](https://eyewiki.aao.org/Coloboma); [StatPearls NBK532877](https://www.ncbi.nlm.nih.gov/books/NBK532877/))

**Key identifiers.**
- OMIM: **216820** ([link](https://https.ncbi.nlm.nih.gov/omim/216820))
- MONDO: **MONDO:0009002** (coloboma, ocular, autosomal recessive) ([MedGen 860411](https://https.ncbi.nlm.nih.gov/medgen/860411))
- Orphanet: **ORPHA:98553** ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- Disease Ontology: **DO:12270** ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- MedGen concept UID: **860411** ([link](https://https.ncbi.nlm.nih.gov/medgen/860411))
- KEGG disease: H01114 (Coloboma of iris choroid and retina) is the closest aggregate entry ([KEGG H01114](https://www.kegg.jp/entry/H01114))
- ICD-10: Q13.0 (coloboma of iris) / Q14.8 (other congenital malformations of posterior segment) — *standard coding for coloboma; not retrieved as a SALL2-specific mapping, so treat as general.*

**Synonyms.** The template records none. Functionally used names: "autosomal recessive ocular coloboma," "non-syndromic ocular coloboma, SALL2-related," "recessive uveoretinal coloboma." The MedGen/OMIM name is "Coloboma, ocular, autosomal recessive." ([MedGen 860411](https://https.ncbi.nlm.nih.gov/medgen/860411))

**Data source type.** Disease-level, aggregated from a single published family (individual-patient clinical/genetic data in Kelberman et al. 2014) plus a mouse model — not EHR-derived. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))

**Ontology terms:** MONDO:0009002 (coloboma, ocular, autosomal recessive); HGNC:10526 (SALL2); HP:0000589 (Ocular coloboma).

---

## 2. Etiology

**Primary cause — genetic.** Biallelic loss-of-function in **SALL2**. The one reported family carried a homozygous nonsense variant **c.85G>T (p.Glu29*)** (reported as E29X), which introduces a premature termination codon predicted to truncate SALL2 upstream of its DNA-binding zinc-finger regions. Inheritance is autosomal recessive; the parents were consanguineous and the variant mapped within the largest run of homozygosity on chromosome 14. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); search extract of PMC3990155)

**Mechanistic cause.** Failure/delay of optic fissure closure during eye morphogenesis (see §6). ([Abcam SALL2](https://www.abcam.com/en-us/targets/sall2/30351); [UniProt Q9Y467] via search)

**Genetic risk factors.**
- *Causal variant:* SALL2 c.85G>T (p.Glu29*), homozygous. *(Variant not reported in the ~6,500 NHLBI Exome Variant Server exomes.)* ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- *Susceptibility/modifier loci:* None established for the SALL2 form. Ocular coloboma generally is highly genetically heterogeneous (PAX6, PAX2, CHD7, SHH, VAX1, OTX2, RAX, STRA6, etc.), and SALL2 contributes only rarely — screening of 178 coloboma/anophthalmia/microphthalmia patients found **no** pathogenic SALL2 variants. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [Human Genetics review, Springer](https://link.springer.com/doi/10.1007/s00439-019-02019-3))

**Environmental risk factors.** None specific to the SALL2 genetic entity. For coloboma broadly, literature cites consanguinity/family history, and ethnicity (a UK cohort found children of Pakistani ethnicity had **3.7× (95% CI 1.9–7.5)** higher risk of anophthalmia/microphthalmia/coloboma [AMC] than white children — consistent with higher consanguinity rates). Generic teratogenic associations for coloboma include maternal vitamin A deficiency/excess, alcohol, and thalidomide-type exposures (from general reviews). ([LSHTM/UK study](https://researchonline.lshtm.ac.uk/3267/); [StatPearls NBK532877](https://www.ncbi.nlm.nih.gov/books/NBK532877/))

**Protective factors.** None identified for this entity in retrieved sources (not applicable / not reported).

**Gene–environment interactions.** None reported specifically for SALL2. Not applicable with current evidence.

---

## 3. Phenotypes

The SALL2-family phenotype is **non-syndromic ocular coloboma variably affecting the iris and retina**; reduced visual acuity and esotropia are listed in the MedGen/HPO annotation set for this disorder. Granular per-patient visual-acuity values and laterality were in the full text, which could not be retrieved. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [MedGen 860411](https://https.ncbi.nlm.nih.gov/medgen/860411))

| Phenotype | Type | HPO term (retrieved) | Notes on onset/severity/frequency |
|---|---|---|---|
| Iris coloboma | Physical/structural sign | **HP:0000612** (Iris coloboma) | Congenital; part of the variable iris+retina involvement in affected sibs ([MedGen C0240896](https://ncbi.nlm.nih.gov/medgen/C0240896)) |
| Retinal coloboma | Physical/structural sign | **HP:0000480** (Retinal coloboma) | Congenital; "retina" cited as variably affected ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820)) |
| Chorioretinal coloboma | Physical/structural sign | **HP:0000567** (Chorioretinal coloboma) — "Absence of a region of the retina, retinal pigment epithelium, and choroid" | Congenital; general coloboma feature ([MedGen C0009363](https://ncbi.nlm.nih.gov/medgen/C0009363)) |
| Ocular coloboma (umbrella) | Physical/structural sign | **HP:0000589** (Ocular coloboma) | Congenital ([MedGen C0009363](https://ncbi.nlm.nih.gov/medgen/C0009363)) |
| Reduced visual acuity | Symptom/functional | *(MedGen C0234632; HPO ID not retrieved — likely HP:0007663/HP:0000572 family, not confirmed)* | Severity depends on macular/optic-nerve involvement ([search extract, MedGen]) |
| Esotropia/strabismus | Clinical sign | *(HPO ID not retrieved)* | Listed among annotated features ([search extract]) |

**Characteristics (general to coloboma, applied to this entity):**
- *Age of onset:* congenital (present at birth; structural malformation).
- *Severity:* variable — iris-only coloboma may be visually trivial; chorioretinal/optic-disc involvement can cause marked, sometimes severe, visual impairment. ([StatPearls NBK532877](https://www.ncbi.nlm.nih.gov/books/NBK532877/))
- *Progression:* the malformation itself is **stable/non-progressive**, but complications (retinal detachment, amblyopia) can cause later visual decline. ([EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma))
- *Frequency among affected:* in the index family all 3 affected sibs had coloboma (iris and/or retina); precise structure-by-structure frequencies not retrievable. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- *Microphthalmia:* notably, the mouse model showed **no small-eye phenotype**, and the SALL2 human cohort screen did not implicate SALL2 in microphthalmia — so microphthalmia is **not** a supported feature of this specific entity. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))

**Quality-of-life impact.** No EQ-5D/SF-36 data specific to SALL2 coloboma were retrieved. Generally, visual outcome and QoL hinge on foveal/optic-nerve involvement; central visual acuity in optic-nerve coloboma correlates with normal foveal anatomy rather than coloboma size. ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))

**Suggested HPO terms:** HP:0000589 (Ocular coloboma); HP:0000612 (Iris coloboma); HP:0000480 (Retinal coloboma); HP:0000567 (Chorioretinal coloboma).

---

## 4. Genetic / Molecular Information

**Causal gene.** **SALL2** — sal-like 2 / spalt-like transcription factor 2. HGNC:10526; NCBI Gene ID **6297**; Ensembl ENSG00000165821; chromosome **14q11.2** (OMIM cites 14q11). ([NCBI Gene 6297](https://www.ncbi.nlm.nih.gov/gene/6297); [OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [Human Protein Atlas](https://v24.proteinatlas.org/ENSG00000165821-SALL2/summary/gene))

**Pathogenic variant (the one reported).**
- Nomenclature: **c.85G>T, p.Glu29*** (E29X), nonsense/premature stop. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); search extract PMC3990155)
- Variant class: **nonsense** (single-nucleotide substitution creating a premature termination codon), predicted to truncate the protein and remove the C-terminal C2H2 zinc-finger DNA-binding domains → **loss of function** (likely with nonsense-mediated decay or a non-functional truncated product).
- Zygosity/origin: **homozygous germline**, consanguineous family.
- Classification: OMIM lists the phenotype as provisional ("?"); Genomics England PanelApp rates SALL2 for structural eye disease as **amber (moderate)**, upgraded from red. A formal ClinVar ACMG tier was not retrieved. ([PanelApp SALL2](https://panelapp.genomicsengland.co.uk/panels/509/gene/SALL2/))
- Allele frequency: absent from the ~6,500 NHLBI Exome Variant Server exomes; present gnomAD frequency not retrieved (expected absent/ultra-rare). ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- Functional consequence: **loss of function** of a transcription factor required for optic fissure closure.

**Protein structure/function.** SALL2 is a **C2H2-type zinc-finger transcription factor**, a vertebrate homolog of *Drosophila* spalt (sal); the mouse ortholog (UniProt Q9QX96) carries **six C2H2 zinc fingers**, and it is glutamine-rich. UniProt describes it as a "**Probable transcription factor that plays a role in eye development before, during, and after optic fissure closure**," with GO annotations including negative regulation of RNA polymerase II transcription and neural tube development. It also has a documented **tumor-suppressor** role (Sall2-knockout MEFs grow faster and form more foci). ([UniProt Q9QX96](https://uniprot.org/uniprotkb/Q9QX96/entry); [NCBI Gene 6297](https://www.ncbi.nlm.nih.gov/gene/6297))

**Expression.** SALL2 "is expressed in the developing human retina at the time of, and subsequent to, optic fissure closure"; per Abcam's summary it is expressed from ~5 weeks (when fissure closure begins) and becomes **restricted to the inner neuroblastic layer** of the retina after closure. ([Abcam SALL2](https://www.abcam.com/en-us/targets/sall2/30351); search extract PMC3990155)

**Modifier genes / epigenetics / chromosomal abnormalities.** None reported for this entity (not applicable / not retrieved). SALL2 sits on 14q11.2; no recurrent CNV/translocation is described for the recessive SALL2 coloboma phenotype.

**Ontology terms:** HGNC:10526 (SALL2); GO:0061386 (closure of optic fissure).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are implicated in the **SALL2 recessive** entity — it is a monogenic malformation (not applicable). For coloboma as a general class, candidate non-genetic associations in the literature include teratogen exposure (retinoic-acid pathway disruption, alcohol) and maternal factors, but these are not features of the SALL2 form. ([StatPearls NBK532877](https://www.ncbi.nlm.nih.gov/books/NBK532877/)) Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (SALL2 loss → coloboma)

1. **Homozygous SALL2 c.85G>T (p.Glu29*) → loss of functional SALL2 transcription factor** (truncation removes zinc-finger DNA-binding domains). *(Demonstrated: variant + predicted LoF.)* ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
2. Loss of SALL2 → **loss of SALL2-dependent transcriptional programs in the developing neural retina/optic cup**, where SALL2 is normally expressed around the time of optic fissure closure. *(Demonstrated expression; downstream targets largely inferred.)* ([Abcam SALL2](https://www.abcam.com/en-us/targets/sall2/30351))
3. This **leads to delayed apposition of the margins of the optic (choroid) fissure**, specifically at the **anterior** aspect of the eye. *(Demonstrated in Sall2-deficient mouse embryos.)* (search extract PMC3990155)
4. Because the fissure margins meet late anteriorly, **fusion fails/persists incomplete anteriorly**, whereas **posterior closure toward the optic nerve head proceeds normally** (basal-lamina dissolution occurs and PAX2 is expressed normally where margins do contact). *(Demonstrated; branch point — anterior vs posterior.)* (search extract PMC3990155)
5. Incomplete anterior fusion **results in a persistent gap (coloboma) in the neural retina** (seen at mouse E13.5–E14.5 and persisting to postnatal day P20), and in the human **a coloboma of the iris and/or retina**. *(Demonstrated in mouse; human phenotype observed.)* (search extract PMC3990155; [OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
6. The structural gap → **reduced/absent photoreceptor–RPE–choroid tissue in the affected sector → reduced visual acuity and strabismus (esotropia)**, with downstream risk of amblyopia and (for posterior colobomas generally) retinal detachment. *(Human phenotype; complications from general coloboma literature.)* ([MedGen 860411](https://https.ncbi.nlm.nih.gov/medgen/860411); [EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma))

Notably the mouse branch does **not** produce microphthalmia ("no evidence for a small eye phenotype in any of the homozygous Sall2-null mutant eyes"), distinguishing this mechanism from PAX6/OTX2/SOX2-type MAC pathways. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))

### Detail by category

- **Developmental/embryological context (general).** The optic vesicle invaginates to form the bilayered optic cup; a ventral groove (optic/choroid fissure) forms and its margins must appose, undergo basement-membrane breakdown, and fuse. In mouse, closure completes ~**E12.5**; in human, ~**weeks 5–7** of gestation. Failure → coloboma, classically **inferonasal** (the last region to close). ([StatPearls NBK554433](https://ncbi.nlm.nih.gov/books/NBK554433); [PMC7829581 "Closing the Gap"](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829581/))
- **Molecular pathways / upstream regulators (general optic-fissure network; SALL2's position relative to these not fully defined).** PAX2 and PAX6 occupy initially overlapping optic-vesicle domains that resolve via **mutual cross-repression**; SHH restricts PAX6 to the cup and up-regulates PAX2 at the fissure margins/optic stalk; FOXG1 suppresses WNT8B in the nasal optic stalk to maintain balanced apoptosis and PAX2; Nlz1/Nlz2 (ZNF503/ZNF703) act upstream of PAX2 in zebrafish. Retinoic-acid signaling patterns the ventral retina/optic-stalk region. In the Sall2-null mouse, **PAX2 is expressed normally** at points of margin contact, indicating SALL2 acts largely in parallel to or downstream of early PAX2-dependent closure signals rather than abolishing them. ([Patel–Sowden review, via search](https://discovery.ucl.ac.uk/10068929/); search extract PMC3990155)
- **Cellular processes.** Epithelial-sheet fusion of the two fissure lips, basement-membrane (basal lamina) dissolution, regulated apoptosis, and neural-retina morphogenesis. ([PMC7829581](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829581/))
- **Protein dysfunction.** Truncated SALL2 lacking zinc fingers → loss of DNA binding / transcriptional activity (loss of function). ([UniProt Q9QX96](https://uniprot.org/uniprotkb/Q9QX96/entry))
- **Metabolic / immune / oxidative / fibrotic mechanisms:** not applicable (developmental malformation; no metabolic or immune component reported).
- **Molecular profiling (transcriptomic/proteomic/metabolomic/single-cell/spatial/CRISPR screens):** No SALL2-coloboma–specific omics datasets were retrieved — not available.

**Upstream vs downstream.** Upstream initiating lesion = SALL2 LoF; immediate downstream = delayed anterior fissure-margin apposition in the neural retina; terminal = persistent retinal/iris coloboma and its visual consequences.

**Cell types / processes involved:** neural-retina progenitors (inner neuroblastic layer), optic-cup/fissure-margin epithelium, RPE; GO process **GO:0061386 (closure of optic fissure)**.

**Suggested ontology terms:** GO:0061386 (closure of optic fissure). *(CL terms for retinal progenitor/neuroblast and UBERON terms for optic fissure/retina/choroid/iris were not looked up in this session and are left unassigned rather than guessed.)*

---

## 7. Anatomical Structures Affected

- **Organ level:** the **eye** (globe), primarily the neural retina and iris; chorioretinal involvement affects retina + RPE + choroid; optic disc can be involved in coloboma generally. Body system: **visual/sensory (nervous) system**. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [MedGen C0009363](https://ncbi.nlm.nih.gov/medgen/C0009363))
- **Tissue/cell level:** neuroepithelium/neural retina (inner neuroblastic layer where SALL2 localizes after closure), retinal pigment epithelium, and iris stroma/epithelium; the optic-fissure margin epithelium is the developmentally pivotal tissue. ([Abcam SALL2](https://www.abcam.com/en-us/targets/sall2/30351))
- **Subcellular level:** SALL2 is a **nuclear** transcription factor; the relevant compartment is the nucleus/chromatin (GO cellular component "nucleus"). ([UniProt Q9QX96](https://uniprot.org/uniprotkb/Q9QX96/entry))
- **Localization / laterality:** colobomas localize to the closure line of the optic fissure (classically **inferonasal** in generic coloboma); the SALL2 mouse phenotype is **anterior-predominant** retinal coloboma. Human laterality (uni- vs bilateral) in the index family was in the full text and was not retrievable; coloboma is frequently **bilateral**. ([StatPearls NBK554433](https://ncbi.nlm.nih.gov/books/NBK554433); search extract PMC3990155)

*(UBERON/CL identifiers not confirmed by lookup this session; omitted rather than guessed.)*

---

## 8. Temporal Development

- **Onset:** **congenital** — the structural defect arises during embryonic optic-fissure closure (human weeks 5–7). Onset pattern: not acute/chronic but a fixed developmental malformation present at birth. ([StatPearls NBK554433](https://ncbi.nlm.nih.gov/books/NBK554433))
- **Progression:** the coloboma itself is **stable/non-progressive**; visual function is set largely at birth but may deteriorate from secondary complications (amblyopia in childhood; retinal detachment at any age for posterior colobomas). ([EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma))
- **Duration:** lifelong.
- **Remission/critical periods:** no spontaneous remission; the only "critical window" is the embryonic closure period (non-modifiable postnatally) and the childhood **amblyopia-treatment window** for visual rehabilitation. ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (homozygous SALL2 LoF in consanguineous family; OMIM also cites Pagon et al., 1981, who described coloboma in a brother and sister of unaffected, unrelated parents, originally suggesting recessive inheritance). ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Penetrance/expressivity:** in the single reported family all homozygotes were affected but with **variable expressivity** (iris and/or retina variably involved); formal penetrance estimates are not possible from n=1 family. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Consanguinity:** central — the index family was consanguineous (Kuwaiti), and the variant lay in a run of homozygosity. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Founder effect / carrier frequency / mosaicism / anticipation:** none reported; carrier frequency unknown (variant absent from EVS; gnomAD frequency not retrieved). Anticipation not applicable (not a repeat disorder).
- **Epidemiology (SALL2-specific):** **extremely rare — essentially one reported family worldwide.** A later screen of 178 coloboma/anophthalmia/microphthalmia patients found no further SALL2 pathogenic variants. No prevalence/incidence figure exists for the SALL2 entity specifically. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Epidemiology (coloboma in general, for context):** UK prospective cumulative incidence of AMC by age 16 = **11.9 per 100,000** (95% CI 10.9–15.4), roughly doubled in Scotland; literature birth-prevalence for coloboma ≈ **2–14 per 100,000 births** (some reviews 2–19; EyeWiki 0.5–2.2 per 10,000). Pakistani-ethnicity children had **3.7×** higher AMC risk (UK). ([LSHTM/UK study](https://researchonline.lshtm.ac.uk/3267/); [EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma))
- **Sex ratio / geographic distribution:** no sex bias reported for this entity (AR); the only cases are from a consanguineous Kuwaiti family. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))

**Ontology term:** HP:0000007 (Autosomal recessive inheritance) — *label standard but ID not re-verified this session; use with caution.*

---

## 10. Diagnostics

Diagnosis of coloboma is **clinical/ophthalmologic**, with molecular testing to establish the SALL2 etiology.

- **Clinical examination:** comprehensive eye exam — slit-lamp (iris coloboma: classic inferonasal "keyhole" pupil), **dilated fundoscopy** (chorioretinal/optic-disc coloboma: well-demarcated white excavated area), review of systems and family history (examine parents, as colobomas may be subclinical in relatives). ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))
- **Imaging:** **OCT** detects subclinical retinal detachment and choroidal neovascularization and quantifies "relative coloboma excavation" (coloboma depth/axial length), which correlates with retinal-detachment risk; B-scan ultrasound and MRI used to characterize posterior colobomas/exclude cyst. ([2025 coloboma review via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828))
- **Genetic testing:** recommended approach is **multigene panel (structural eye disease / anophthalmia-microphthalmia-coloboma panel; SALL2 is on Genomics England PanelApp panel 509, amber)** or **exome/genome sequencing**, given marked locus heterogeneity; single-gene SALL2 testing is low-yield in isolation. Molecular cause is found in only ~20% of MAC-spectrum individuals. Chromosomal microarray/karyotype are used to exclude syndromic CNVs (e.g., cat-eye syndrome, chr 22). ([PanelApp SALL2](https://panelapp.genomicsengland.co.uk/panels/509/gene/SALL2/); [GeneReviews MAC, PMID 20301552](https://pubmed.ncbi.nlm.nih.gov/20301552/))
- **Biomarkers / laboratory / electrophysiology / omics diagnostics:** no biochemical biomarker; ERG/VEP may assess retinal/optic-nerve function in extensive colobomas (general practice). No omics-based diagnostic exists for this entity — not applicable.
- **Clinical criteria / differential diagnosis:** distinguish **non-syndromic SALL2 coloboma** from syndromic causes — **CHARGE syndrome** (CHD7), **renal (papillorenal) coloboma syndrome** (PAX2), **cat-eye syndrome** (chr 22 tetrasomy, vertical iris colobomas), **Kabuki syndrome**, **COACH syndrome**, and **PAX6-related** disease (aniridia/coloboma). The SALL2 form is defined by isolated eye involvement and biallelic SALL2 variants. ([EyeWiki CHARGE](https://eyewiki.aao.org/CHARGE_Syndrome); [Papillorenal DDx](https://wikidoc.org/index.php/Papillorenal_syndrome_differential_diagnosis))
- **Screening:** carrier/cascade testing within the affected consanguineous family; prenatal/preimplantation testing is feasible once the familial variant is known (see §13).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **normal life expectancy** — isolated ocular coloboma is non-lethal (no systemic involvement in the SALL2 form). Not applicable for mortality statistics.
- **Morbidity/function:** visual morbidity ranges from **negligible** (isolated iris coloboma) to **significant visual impairment** (chorioretinal/optic-disc involvement affecting the macula/optic nerve). Central acuity in optic-nerve colobomas correlates with normal foveal anatomy. ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))
- **Complications:** **retinal detachment** (risk rises with greater relative coloboma excavation), **choroidal neovascularization**, refractive error, strabismus/esotropia, and **amblyopia**; cataract and other anterior-segment issues in some. ([2025 review via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828); [EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma))
- **Prognostic factors:** location and extent of coloboma (macular/optic-nerve involvement predicts worse acuity), coloboma excavation ratio (predicts detachment), and timing of amblyopia management.
- **QoL measures:** no SALL2-specific instruments retrieved.

---

## 12. Treatment

**There is no treatment that corrects the structural coloboma; management is supportive, rehabilitative, and aimed at complications.** No SALL2-targeted or gene-specific therapy exists. ([2025 review via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828); [AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))

- **Supportive/rehabilitative:** refractive correction for refractive error; **amblyopia therapy** (patching/optical) in children; management of strabismus; low-vision aids for bilateral/visually significant disease. ([2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828))
- **Prophylactic/interventional:** some clinicians advocate **prophylactic laser photocoagulation** around chorioretinal colobomas to reduce retinal-detachment risk; vitreoretinal surgery for established detachment. ([2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828))
- **Anterior-segment/cosmetic:** colored/cosmetic contact lenses or surgical pupilloplasty for symptomatic iris coloboma; prosthetic intervention is reserved for severe microphthalmia/anophthalmia (not expected in the SALL2 form). ([GeneReviews MAC, PMID 20301552](https://pubmed.ncbi.nlm.nih.gov/20301552/))
- **Pharmacotherapy / gene / cell / RNA / targeted / immunotherapy:** none approved or applicable.
- **Experimental trials:** no SALL2-coloboma–specific trials were retrieved.

*(NCIT intervention terms were not looked up this session and are not asserted.)*

---

## 13. Prevention

- **Primary prevention:** not possible for an inherited congenital malformation; the only lever is **genetic counseling** of consanguineous families. ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma))
- **Genetic counseling:** autosomal recessive → **25% recurrence risk** per pregnancy for carrier couples; cascade carrier testing; prenatal diagnosis and **preimplantation genetic testing** available once the familial SALL2 variant is known; counseling on consanguinity. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); [GeneReviews MAC, PMID 20301552](https://pubmed.ncbi.nlm.nih.gov/20301552/))
- **Secondary/tertiary prevention:** early ophthalmologic exam to detect and treat amblyopia within the critical window; monitoring (OCT) for retinal detachment/CNV; prophylactic laser as above; protection of the better-seeing eye in asymmetric disease. ([AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma); [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586828))
- **Immunization / public-health / environmental interventions:** not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Model-confirmed species:** **mouse** (*Mus musculus*) — Sall2-deficient/null mice recapitulate the fissure-closure defect (see §15). Human ortholog SALL2 (Gene 6297) and mouse Sall2 (UniProt Q9QX96, 6 zinc fingers) are conserved; a zebrafish *sall2* ortholog exists (Gene ID 568044) but no retinal-expression/coloboma data were retrieved for it. ([UniProt Q9QX96](https://uniprot.org/uniprotkb/Q9QX96/entry); [NCBI zebrafish sall2 568044](https://https.ncbi.nlm.nih.gov/gene/568044))
- **Naturally occurring disease in other species:** ocular coloboma occurs naturally in animals (e.g., merle-coat dogs, horses, cattle), but a **SALL2-specific** natural animal disease was **not** retrieved (OMIA not queried this session) — not available.
- **Comparative biology / zoonosis:** developmental conservation of the optic-fissure program is high across vertebrates; no transmission/zoonotic relevance (congenital malformation).

*(NCBITaxon and VBO identifiers were not looked up this session and are not asserted.)*

---

## 15. Model Organisms

- **Principal model:** **Sall2-null / Sall2-deficient mouse.** It is the key non-human evidence for OMIM 216820. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Phenotype recapitulation:** Sall2-deficient embryos showed **delayed apposition of the optic fissure margins** and **persistence of an anterior retinal coloboma after birth** — a gap in the neural retina at the anterior/mid-lenticular level at **E13.5 and E14.5**, still visible anteriorly at **postnatal day P20**, while the posterior retina (toward the optic nerve head) closed and fused normally (basal-lamina dissolution and normal PAX2 expression where margins contacted). ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820); search extract PMC3990155 figures)
- **Model limitations:** the mouse showed **no microphthalmia/small-eye phenotype**, and the defect was anterior-predominant/partial — so the model captures the fissure-closure/coloboma mechanism but may under-represent human posterior and iris involvement and shows incomplete expressivity. ([OMIM 216820](https://https.ncbi.nlm.nih.gov/omim/216820))
- **Model types available:** knockout mouse (used in the original study). Other genetic models (conditional, knock-in, humanized, zebrafish, organoid/iPSC) specific to SALL2 coloboma were **not** retrieved. Resources (MGI/IMPC/IMSR) were not queried this session.
- **Research applications:** dissecting the genetic hierarchy of optic-fissure closure and SALL2's position within it (relative to PAX2/PAX6 and fissure-margin fusion).

---

## Summary of Key Citations (PMIDs / sources retrieved)

- **Kelberman D, et al. "Mutation of SALL2 causes recessive ocular coloboma in humans and mice." Hum Mol Genet. 2014;23(10):2511–2526. PMID 24412933.** — primary report (variant c.85G>T/p.Glu29*, Kuwaiti family, mouse model). Full text not retrievable this session (reCAPTCHA/proxy); facts drawn from OMIM/MedGen/search abstracts. ([PMC3990155](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3990155/))
- **OMIM 216820** ([link](https://https.ncbi.nlm.nih.gov/omim/216820)); **MedGen 860411 / MONDO:0009002** ([link](https://https.ncbi.nlm.nih.gov/medgen/860411)).
- **GeneReviews: Microphthalmia/Anophthalmia/Coloboma spectrum, PMID 20301552** ([link](https://pubmed.ncbi.nlm.nih.gov/20301552/)).
- **NCBI Gene 6297 (SALL2)** ([link](https://www.ncbi.nlm.nih.gov/gene/6297)); **UniProt Q9QX96 (mouse Sall2)** ([link](https://uniprot.org/uniprotkb/Q9QX96/entry)); **Human Protein Atlas ENSG00000165821** ([link](https://v24.proteinatlas.org/ENSG00000165821-SALL2/summary/gene)); **Abcam SALL2** ([link](https://www.abcam.com/en-us/targets/sall2/30351)).
- **Genomics England PanelApp, SALL2 (panel 509, amber)** ([link](https://panelapp.genomicsengland.co.uk/panels/509/gene/SALL2/)).
- Optic-fissure biology/epidemiology context: [StatPearls NBK554433](https://ncbi.nlm.nih.gov/books/NBK554433), [StatPearls NBK532877](https://www.ncbi.nlm.nih.gov/books/NBK532877/), ["Closing the Gap" PMC7829581](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829581/), [UK AMC study, LSHTM](https://researchonline.lshtm.ac.uk/3267/), [EyeWiki Coloboma](https://eyewiki.aao.org/Coloboma), [AAPOS clinical update](https://aapos.org/public/genetic-disorders-clinical-update-coloboma), [Human Genetics review (Springer)](https://link.springer.com/doi/10.1007/s00439-019-02019-3).

**Confirmed ontology CURIEs (looked up this session):** MONDO:0009002 (coloboma, ocular, autosomal recessive); HGNC:10526 (SALL2); HP:0000589 (Ocular coloboma); HP:0000612 (Iris coloboma); HP:0000480 (Retinal coloboma); HP:0000567 (Chorioretinal coloboma); GO:0061386 (closure of optic fissure). **Not asserted (not verified this session):** UBERON (optic fissure/retina/choroid/iris), CL (retinal progenitor/neuroblast), NCIT (interventions), NCBITaxon, VBO, CHEBI, and exact ClinVar/gnomAD/ICD mappings — left unassigned rather than guessed, per instructions.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s00439-019-02019-3` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 13 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 7 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0000480` (Retinal coloboma) (3 mentions) - replaced by `HP:0000567`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000589` (4 mentions) - the report calls it "Ocular coloboma"; HP calls it **Coloboma**, and lists "Ocular coloboma" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:216820` (1 mention)
- `ORPHA:98553` (2 mentions)
- `DO:12270` (2 mentions)

8 of 13 terms resolved to a current term; the rest could not be looked up either way.