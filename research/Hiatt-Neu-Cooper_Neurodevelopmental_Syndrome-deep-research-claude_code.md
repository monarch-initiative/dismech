---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:45.701483'
end_time: '2026-12-23T22:40:47.095581'
duration_seconds: 721.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hiatt-Neu-Cooper Neurodevelopmental Syndrome
  mondo_id: MONDO:0859142
  category: Mendelian
  causal_genes: RALA
  omim_id: OMIM:619311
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
  web_search_requests: 2
  num_turns: 20
  total_cost_usd: 1.849534105
  session_id: dd3d4826-ceb6-497d-85e6-d3b2c3803eb4
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 72
  retrieval_calls: 69
  assistant_text_blocks: 11
citation_count: 3
reference_validation:
  total_references: 7
  verified: 6
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.143
  quotes_checked: 12
  quotes_valid: 10
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39918382
  - PMID:30500825
  relevance_assessed: 6
  on_topic: 6
  unresolved_references:
  - DOI:10.1371/journal.pgen.1007870
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 28
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - OMIM:619311
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hiatt-Neu-Cooper Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0859142 (if available)
- **Causal gene(s):** RALA
- **OMIM:** OMIM:619311
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hiatt-Neu-Cooper Neurodevelopmental Syndrome** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and running initial queries.

Let me fetch the primary sources in parallel.

PMC is blocking WebFetch. Let me try NCBI E-utilities via the proxy, which is automation-friendly.

Let me run these as single commands.

Now I have the PMIDs. Let me get full text via PLoS (open access) and the PMC BioC API, which avoids the reCAPTCHA.

The BioC API works. Let me fetch the Hiatt 2018 full text the same way, plus RALA gene/protein identifiers.

Gene/protein sources are blocked via HTML. Let me use the UniProt REST API and E-utilities, which are automation-friendly, plus look up the mouse model and the Okamoto patient report.

## RALA cohort (Hiatt et al. 2018, PMC6291162): report from the BioC JSON

**Source:** https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC6291162/unicode (HTTP 200, JSON, CC BY). I read the whole article body verbatim across two calls (the second with offset 39893). The only part I did not read is the reference list, which is the last ~18k characters. The XML fallback was not needed. Supplementary text (S1/S2 Text, S1-S10 Figs) is not in this JSON.

**Correction to the earlier auto-summary:** it contained errors that the verbatim text overrides. Twins are probands 4 and 5, not 1 and 2. ASD is positive in probands 1-3, not absent. The V25L count is 2 (twins), not "≥1". Proband 11 has OFC <3rd percentile, which the summary omitted. The paper's variant is A158del, not "Gly158del".

Quotes below are limited to 125 characters per the source rules. Everything else is paraphrase or table data.

### 1. Variants and cohort

Table 1 (NM_005402.3 / NP_005393.2):

| Proband | Site | cDNA | Protein | CADD v1.3 | Inheritance | Age | Sex |
|---|---|---|---|---|---|---|---|
| 1 | A | c.73G>A | p.(V25M) | 33 | de novo | 11y | F |
| 2 | B | c.73G>A | p.(V25M) | 33 | de novo | 1y 8m | M |
| 3 | C | c.73G>A | p.(V25M) | 33 | de novo | 7y 5m | M |
| 4 | D | c.73G>T | p.(V25L) | 33 | de novo | 15y | M |
| 5 | D | c.73G>T | p.(V25L) | 33 | de novo | 15y | M |
| 6 | E | c.383A>G | p.(K128R) | 26.6 | de novo | 13y | M |
| 7 | F | c.383A>G | p.(K128R) | 26.6 | de novo | 2y 8m | F |
| 8 | F | c.389A>G | p.(D130G) | 29.6 | de novo | 3y 6m | M |
| 9 | F | c.469T>G | p.(S157A) | 31 | de novo | 3y 9m | M |
| 10 | F | c.472_474delGCT | p.(A158del) | 22.1 | de novo | 2y 3m | M |
| 11 | A | c.526C>T | p.(R176X) | 41 | unknown | 16m | M |

- **Totals:** 11 probands, one monozygotic twin pair (4 and 5), 10 unrelated families. Ten are de novo and one (proband 11) is unknown. The text says 11 probands "from ten unrelated families."
- **Recurrence:** Val25 is hit in 5 probands (V25M x3, V25L x2). Lys128 is hit in 2 (K128R x2). Asp130, Ser157, Ala158 and Arg176 are each seen once.
- **Codon counts do not reconcile.** The abstract says "six alleles arose at only two codons, Val25 and Lys128." The Results say "Seven probands (1-7)" carry the recurrent variants. The enrichment section says "six of the nine de novo alleles affect only two codons." The table supports 7 probands at 2 codons.
- **Other de novo count mismatch.** The abstract refers to "ten cases" and the Results to "eleven." The text also says "eight de novo heterozygous missense variants in nine probands," but the table has 5 distinct missense changes across 9 missense probands. I could not reconcile these from the text.
- **Abstract:** "we describe a cohort of ten cases, drawn from six clinical sites and over 16,000 sequenced probands."
- **Abstract:** "all de novo variants described here affect residues within the GTP/GDP-binding region of RALA."
- **Notation:** "Arg176*" is written p.(R176X) in the paper. "Lys128Arg" is K128R, "Asp130Gly" is D130G, "Ser157Ala" is S157A, and "Gly158del" as you wrote it is A158del.
- **Other variants (Results):** Proband 2 has a hemizygous FLNA p.V606L, inherited from an unaffected mother (VUS). Proband 7 has a de novo SHANK2 p.A1101T, present in gnomAD three times. Proband 8 has SCN1A p.R187Q, inherited from an unaffected father. Proband 10 has a paternally inherited 1.349 Mb duplication of 1q21.1-q21.2. These are the five cases with other candidate variants, and they are shown as "Other variants of interest" in Table 1.

### 2. Ascertainment and enrichment

- **Sequencing:** "Exome sequencing (ES) or genome sequencing (GS) was performed at one of six sites, in either a research or clinical setting." The sites are labelled A-F in Table 1.
- **Probands:** The abstract says "over 16,000 sequenced probands." The Methods (Results, per the first summary) give 16,086 across cohorts of at least 400 proband-parent trios. Eight unrelated individuals were used for the test.
- **Test:** Exact binomial test. The background rate is 6.16 x 10^-6 per chromosome, from Samocha et al. The text gives 8 observed de novo variants in 32,172 screened alleles versus 0.198 expected.
- **p-value:** "is significantly higher (p = 4.93 x 10−11) than expected from the estimated random mutation rate." The authors say this is "likely conservative."
- **Count discrepancy:** The enrichment uses 8 de novo variants, while Table 1 lists 10 de novo probands. The text does not explain the difference.
- **Population data:** All variants except R176X are absent from gnomAD and TopMed (BRAVO). CADD ranges from 22.1 to 41. R176X was seen twice in BRAVO.

### 3. Phenotype frequencies

Counts are from Table 1 and the Results.

| Feature | Result |
|---|---|
| Speech | Absent in 7 (probands 2, 4, 5, 6, 7, 8, 11). Delayed in 4 (1, 3, 9, 10). All 11 affected. |
| Hypotonia | 10/11 (not proband 1) |
| Walking | Unable in 8/11. Able in 1, 3, 9. |
| Intellectual disability | Noted in 8/11. Not ruled out in the other 3 (9, 10, 11 are described as global developmental delay). |
| Developmental delay | "All probands present with developmental delay" (Introduction). No separate count. |
| ID severity | Moderate: 1. Moderate to marked: 8. Severe: 2, and 6 (ID/severe GDD). Profound ID: 4, 5. Profound GDD: 11. |
| Seizures | 6/11 (1, 4, 5, 6, 8, 11). "Seizures were present in most probands (6/11)." |
| Autism spectrum disorder | Positive in 1, 2, 3. Not reported in the other 8. |
| Dysmorphic features | 9/11 (not 3 or 8) |
| Birth length ≤10th percentile | 3/9 with data (4, 5, 11) |
| Birth weight ≤10th percentile | 2/10 with data (4, 11) |
| Height ≤10th percentile at last exam | 6/10 with data (1, 3, 4, 5, 8, 11) |
| Weight ≤10th percentile at last exam | 8/11 (1 through 8) |
| OFC | ≥90th in 3 (2: 90-97; 6: 90; 10: >98). Proband 11 is <3rd, and the text calls it microcephaly. |
| Brain MRI | Abnormal in 9/11. Normal in 1 and 3. Specific findings (corpus callosum, polymicrogyria, myelination) are in S2 Text, which I did not have. |
| Skeletal | 6/11. Clinodactyly in 3 (1, 2, 7). 2/3 toe syndactyly in 2 (2, 7). Long thin fingers with hyperextensible joints in 4 and 5. Mild left clubfoot in 8. |
| Feeding | Not reported |
| Cancer | None reported |

**Facial features** (Results and Figure 1 legend, verbatim): "broad, prominent forehead, horizontal eyebrows, epicanthus, mild ptosis, slightly anteverted nares, wide nasal bridge, short philtrum." The text also lists "thin upper lip vermillion with an exaggerated Cupid's bow, pointed chin, and low-set ears with increased posterior angulation."

**Seizure details (Discussion):** "seizures were observed for five of 10 probands with a de novo missense variant, including only one of three probands with V25M and one of two probands with K128R."

**Proband 11:** The text says "the proband has microcephaly and more profound delays than others in the cohort, and also has large regions of homozygosity consistent with parental consanguinity."

### 4. Functional studies

**Methods:**
- **GTPase:** Recombinant His-tagged RALA, expressed in E. coli (Single Step KRX cells). The vector is written in the paper as "Champio pET302/NT-His." Assay is GTPase-Glo, with 0.95 µg protein.
- **Effector binding:** Cytoskeleton RalA G-LISA Activation Kit (BK129). RALA is loaded with 15 µM GTP for 1.5 h at 25 °C, then 23.75 ng is applied to the "Ral-BP binding plate." The effector is described only as "a proprietary Ral effector protein."
- **Not tested:** K128R and A158del were not tested, because K128R "was not able to be expressed and purified consistently."

**GTPase hydrolysis:** "all mutants tested here exhibited a dramatic reduction in GTPase activity, including... G23D." Per-variant p-values are only in the Figure 3A legend (**, ***, ****). The text does not assign them to variants.

**Effector binding (Results, verbatim values):**
- G23D (non-proband control): "approximately two-fold increased binding (p < 0.0001)"
- V25L, V25M, D130G, R176X: each "a 2-5-fold reduction in effector binding" (each p < 0.0001)
- S157A: "increased binding compared to wild-type... similar to G23D (p < 0.0001)"

**Named effectors:** Only the Ral-BP binding plate is named. RALBP1, SEC5/EXOC2 and EXO84/EXOC8 are not named as tested. The exocyst is not mentioned in the body text.

**Nucleotide binding:** Not directly assayed. Structural predictions only. GDP-release and intrinsic activity are listed in the Discussion as possible mechanisms, not as results.

**Loss of function:** The authors say "no clearly pathogenic loss-of-function (i.e., nonsense, frameshift, splice-site) alleles" were reported. R176X is predicted not to undergo NMD (last exon) and to lack 29 C-terminal residues. It was tested in the effector assay (reduced binding).

**Western normalization:** Normalizing to band intensity "does not qualitatively affect these conclusions."

**Expression systems:** E. coli only. No cell lines and no animal model were used.

### 5. RALA background (Discussion, verbatim-derived)

- RALA and RALB are "among the most closely related to the RAS subfamily (~50% amino acid similarity)."
- They "function as a third arm of the RAS effector pathway in addition to RAF and PI3K activation."
- RALA is broadly expressed. RALB is enriched in endocrine tissues. The two show genetic redundancy.
- Mouse: RALA loss causes a "severe neural tube defect" that is worse with RALB loss. Heterozygous loss "does not obviously affect development or viability."
- Neuronal culture: RALA is implicated in neuron development, plasticity, polarization, migration, branching, spine growth, synaptic vesicle renewal, and trafficking of NMDA, AMPA and dopamine receptors.
- Regulation: Ser194 phosphorylation by AURKA activates RALA and RALBP1. The CAAX motif (CCIL) with Cys203 prenylation is needed for localization and activation.
- Not in the text: RALGDS, RGL, RALGAPA/B, the exocyst (only in references), cytokinesis.

### 6. Structural modeling

- **Structure:** PDB 2BOV (Holbourn et al.), visualized in PyMOL 0.99rc6.
- **Definition:** Binding residues are those with "any atom... within 1.5 angstroms of an atom of the ligand," as written.
- **Count:** 24 of 206 residues (11.7%).
- **Lys128, Asp130, Ser157:** "all form hydrogen bonds with GTP/GDP in the wild type protein."
- **Val25:** Not a direct contact. V25M and V25L are predicted to distort the pocket.
- **K128R:** Steric hindrance from Arg, which "would likely result in disruption of this binding pocket."
- **D130G and S157A:** Predicted loss of hydrogen bonds.
- **A158del:** Shifts Lys159 into the binding region.
- **Conservation:** Conserved across RALA evolution and in HRAS, KRAS, NRAS, RAP1A/B and RHOA.
- **Homologous disease variants:** KRAS Val14 (Noonan, 4 individuals); HRAS Lys117 (Costello, 2 probands); HRAS Ala146 (Costello, at least 3 patients); ARF1 K127E is analogous to RALA K128.
- **Population constraint:** No PASS missense at any of the 24 binding residues in gnomAD or BRAVO, versus missense at 34 of 182 other residues (Fisher's exact p = 0.017). ExAC pLI = 0.95. RVIS rank 50.45%. Observed/expected percentile 0.92%.

### 7. Inheritance and parental testing

- 10 probands are de novo per Table 1 and the author summary ("In nearly all of these cases (10 of 11), the genetic change... was not inherited from either parent").
- Proband 11 (R176X) is unknown. The text says "parental DNA for this proband was not available."
- Parental testing for other RALA variants is not described in the text. Parental testing is described only for the other candidate variants (FLNA from the mother, SCN1A from the father, 1q21 duplication from the father).
- No inherited or mosaic RALA cases are reported. Mosaicism is not discussed.

### 8. Key verbatim quotes (each under 125 characters)

- Abstract: "all but one tested variant significantly reduced both activities compared to wild-type."
- Abstract: "The one exception, S157A, reduced GTP hydrolysis but significantly increased RALA-effector binding."
- Author summary: "Functional experiments also show that the genetic changes found in these individuals alter two key functions of RALA."
- Introduction: "missense variation affecting the GTPase activity and downstream signaling of RALA underlies a new neurodevelopmental RASopathy-like disorder."
- Discussion: "mutations in the GTP/GDP-binding region of RALA cause developmental and speech delay."
- Discussion: "reduced RALA dosage is not per se pathogenic, but instead that disease results from a mechanism that depends specifically on alterations to GTP/GDP binding dynamics."
- Discussion: "our results are consistent with multiple potentially relevant molecular mechanisms."
- Discussion: "Additional functional assessments of RALA variants and larger cohorts of affected individuals are needed."
- Summary: "de novo missense variation disrupting the GTP/GDP-binding functions of RALA lead to developmental delay."

### 9. Gaps in the text

- Per-variant GTPase and effector p-values beyond the Figure 3 legend.
- Specific MRI findings (S2 Text).
- Feeding and developmental-delay counts.
- The cohort-level "ten cases" versus 11 probands and the codon counts (see above).
- Exocyst, RALGDS/RGL, RALGAPA/B and cytokinesis roles.
- Animal model and cell-line work (none performed in this paper).

I have excellent primary-literature data now. Let me gather ontology identifiers (HPO term IDs, HGNC, GO terms, UBERON/CL) via API endpoints, since the template requires looked-up CURIEs.

I have strong coverage. Let me do one focused lookup of the key ontology CURIEs (HP, UBERON, CL, NCIT) via EBI OLS4, which worked for HGNC.

I now have enough primary-literature and ontology data to write the report. Here it is.

---

# Research Report: Hiatt-Neu-Cooper Neurodevelopmental Syndrome (HINCONS)

**Causal gene: `RALA` (HGNC:9839, "RAS like proto-oncogene A") · MONDO:0859142 · OMIM:619311**

*Interpretation note:* This report concerns the ultra-rare autosomal-dominant neurodevelopmental disorder caused by de novo variants in **RALA**, as fixed by the identifiers above. The name honours the authors of the defining 2018 report (Hiatt, Neu, Cooper). RALA (Ras-related protein Ral-A, UniProt P11233, NCBI Gene 5898, Ensembl ENSG00000006451) sits at chromosome **7p14.1** and encodes a small RAS-superfamily GTPase.

**Evidence base and its limits.** The condition has an extremely thin literature. The two retrievable primary sources are: (1) the defining cohort paper — **Hiatt et al., PLoS Genetics 2018;14(11):e1007671, PMID 30500825, PMCID PMC6291162, DOI 10.1371/journal.pgen.1007671** (11 probands); and (2) a 2025 case report — **Dainelli et al., Mol Genet Genomic Med 2025;13(2):e70072, PMID 39918382, PMCID PMC11803908, DOI 10.1002/mgg3.70072** (2 new patients + literature tally). A formal Comment exists (PLoS Genet 2019;15(2):e1007870, DOI 10.1371/journal.pgen.1007870) but its content was not retrieved. Supporting identifiers come from NCBI MedGen (C5543338), UniProt (P11233, EBI Proteins API), and EBI OLS4. **OMIM entries 619311 and 179550 were not accessible (HTTP 403), so clinical-synopsis and allelic-variant details could not be read directly from OMIM.** Several sections below are therefore sparse or "not available," and I flag these explicitly rather than fill them from memory. Essentially all human data derive from fewer than ~15 reported patients; there are no epidemiological, survival, or clinical-trial datasets.

Throughout, variant counts cited as "n/14" are from the Dainelli et al. 2025 literature tally (Table 1; 12 prior patients + 2 new); counts cited as "n/11" are from the Hiatt et al. 2018 cohort directly.

---

## 1. Disease Information

**Overview.** Hiatt-Neu-Cooper neurodevelopmental syndrome (HINCONS) is a Mendelian, autosomal-dominant neurodevelopmental disorder caused by de novo missense (and rare in-frame/truncating) variants in the GTP/GDP-binding region of **RALA**. Per NCBI MedGen (C5543338), summarising OMIM/Hiatt et al. 2018, it is "characterized by global developmental delay with delayed walking or inability to walk," "impaired intellectual development with poor or absent speech," and affected individuals "have axial hypotonia and dysmorphic facies." More variable features "may include seizures, autistic or behavioral abnormalities, and brain abnormalities" such as a dysplastic corpus callosum or polymicrogyria (MedGen C5543338). The disorder is characterised by Hiatt et al. as "a new neurodevelopmental RASopathy-like disorder" (PMID 30500825).

**Key identifiers (retrieved):**
- **OMIM:** 619311 (phenotype); RALA gene entry 179550 (per MedGen/UniProt cross-reference; OMIM pages not directly accessible)
- **MONDO:** MONDO:0859142 (via Monarch, confirmed on MedGen C5543338)
- **UMLS CUI:** C5543338; **MedGen UID:** 1785187
- **MeSH:** no specific descriptor retrieved (term hierarchy on MedGen places it under "Neurodevelopmental disorder," MedGen 453059)
- **Orphanet / ICD-10 / ICD-11:** **not found** on the retrieved resources; MedGen lists no Orphanet or ICD code for this concept.
- **Gene:** RALA — HGNC:9839, NCBI Gene 5898, Ensembl ENSG00000006451, UniProt P11233 (NCBITaxon:9606, *Homo sapiens*)

**Synonyms / alternative names:** "HINCONS" (short form, MedGen); the original descriptive label from Hiatt et al. 2018 was a RALA-related "intellectual disability and developmental delay." The template records "not recorded" for synonyms; MedGen lists only the full name and "HINCONS."

**Source type.** Information is derived almost entirely from **individual-patient case-level reports** (deep-phenotyped research/clinical probands in Hiatt 2018 and Dainelli 2025), aggregated into the disease-level summaries at OMIM and MedGen. There is no EHR-scale or registry data.

MONDO:0859142 (Hiatt-Neu-Cooper neurodevelopmental syndrome).

---

## 2. Etiology

**Primary cause (genetic).** HINCONS is a **monogenic, de novo dominant** disorder. The cause is heterozygous **de novo protein-altering variants clustered in the GTP/GDP-binding region of RALA** (PMID 30500825). Hiatt et al. state that "all de novo variants described here affect residues within the GTP/GDP-binding region of RALA" and that "missense variation affecting the GTPase activity and downstream signaling of RALA underlies a new neurodevelopmental RASopathy-like disorder" (PMID 30500825).

**Genetic risk factors.**
- The sole established cause is a pathogenic RALA variant; no susceptibility loci or modifier genes have been defined (literature too small).
- RALA is **constrained against missense change at its nucleotide-binding residues**: Hiatt et al. report ExAC pLI = 0.95, and that none of the 24 GTP/GDP-binding residues carry a PASS missense variant in gnomAD/BRAVO, versus missense at 34/182 other residues (Fisher's exact p = 0.017) (PMID 30500825). This constraint is why pathogenic variants recur at the same few codons.
- In Hiatt's cohort, several probands carried **additional candidate variants** (e.g., inherited FLNA p.V606L in proband 2; de novo SHANK2 p.A1101T in proband 7; inherited SCN1A p.R187Q in proband 8; paternal 1q21.1-q21.2 duplication in proband 10), which could act as phenotypic modifiers but were not the primary cause (PMID 30500825).

**Environmental / lifestyle / infectious risk factors.** **None identified or applicable.** This is a de novo germline Mendelian disorder; no toxic, occupational, dietary, or infectious contributions are described.

**Protective factors.** **None reported** (no protective alleles, no environmental protective factors described).

**Parental-age / sex effects.** Not analysed in the retrieved literature. De novo missense variants in general correlate with paternal age, but this was not specifically studied for RALA.

**Gene–environment interactions.** **None reported.** Not applicable for a highly penetrant de novo monogenic condition.

---

## 3. Phenotypes

Phenotypes are drawn from Hiatt et al. 2018 (n=11 probands, PMID 30500825) and the combined 14-patient tally in Dainelli et al. 2025 (PMID 39918382). Onset is **congenital/neonatal to early-infantile** for the core neurodevelopmental features; course is **stable/non-progressive** (a static encephalopathy), with epilepsy being episodic. Severity is generally **moderate-to-profound**. MedGen lists all phenotype terms without HP IDs or frequencies; HP CURIEs below were looked up via EBI OLS4.

**Core features (high frequency):**

| Phenotype (type) | Frequency | Onset / severity / course | HPO term |
|---|---|---|---|
| Global developmental delay (clinical sign) | All probands (11/11 Hiatt; 14/14 Dainelli tally) — "Developmental delay and intellectual disability have been consistently observed in all reported RALA patients" (PMID 39918382) | Infancy; moderate–profound; static | HP:0001263 (Global developmental delay) |
| Impaired intellectual development (sign) | 8/11 noted (Hiatt); severity mostly severe, profound in the twins (probands 4,5) and proband 11 (PMID 30500825) | Childhood-evident; moderate→profound | HP:0001249 (Intellectual disability) |
| Absent speech (sign) | 7/11 absent + 4/11 delayed (Hiatt); 10/14 absent (Dainelli); "53% of patients exhibiting absent speech or severe language delays" (PMID 39918382) | Early childhood; severe | HP:0001344 (Absent speech); HP:0000750 (Delayed speech and language development) |
| Axial/generalised hypotonia (sign) | 10/11 (Hiatt); 12/14 (Dainelli); "80% of patients presented with hypotonia at birth or during early development" (PMID 39918382) | Neonatal/infantile | HP:0001252 (Hypotonia) |
| Delayed or absent independent walking (sign) | Unable in 8/11 (Hiatt); "64% never attained this milestone"; five patients walked (unsteadily) between 2–3 y (PMID 39918382) | Infancy; variable | HP:0031936 (Delayed ability to walk) |
| Facial dysmorphism (physical) | 9/11 (Hiatt); 12/14 (Dainelli) | Congenital | HP:0001999 (Abnormal facial shape) |

**Variable features:**

| Phenotype | Frequency | Notes | HPO term |
|---|---|---|---|
| Seizures / epilepsy (sign) | 6/11 (Hiatt); "Epilepsy was reported in 60% of patients"; no correlation with motor development or ASD (PMID 39918382). Types reported include generalised tonic-clonic and focal-onset with secondary bilateral spread (PMID 39918382) | Variable onset (childhood in Dainelli cases: ages 7 and 9 y) | HP:0001250 (Seizure) |
| Autistic behavior (behavioral) | ASD in probands 1–3 (Hiatt); "ASD was diagnosed in one-third of patients" (PMID 39918382) | Childhood | HP:0000729 (Autistic behavior) |
| Brain MRI abnormalities | Abnormal in 9/11 (Hiatt); 11/14 (Dainelli). Reported: corpus callosum hypoplasia/dysplasia, delayed myelination, polymicrogyria (MedGen; PMID 39918382); **megalencephaly and ventricular enlargement** newly reported by Dainelli (PMID 39918382) | — | HP:0002079 (Hypoplasia of the corpus callosum); HP:0002119 (Ventriculomegaly) |
| Macrocephaly / megalencephaly | Macrocephaly in 2/14 (incl. OFC >98th centile proband 10, and Dainelli case 1 at +2.48 SD) (PMID 30500825; PMID 39918382) | — | HP:0000256 (Macrocephaly) |
| Microcephaly | Proband 11 (OFC <3rd centile) and patient 12 (Okamoto) (PMID 30500825; PMID 39918382) | — | HP:0000252 (Microcephaly) |
| Feeding difficulties | "a subset… with some requiring gastrostomy" (PMID 39918382) | Infancy | HP:0011968 (Feeding difficulties) |
| Poor postnatal growth (low weight/short stature) | Weight ≤10th centile in 8/11; height ≤10th centile in 6/10 (Hiatt) (PMID 30500825) | — | — |
| Scoliosis | Dainelli case 2 (PMID 39918382) | — | — |
| Strabismus (alternating exotropia) | Dainelli case 1 (PMID 39918382) | — | — |

**Specific dysmorphic features** (Hiatt et al. Figure 1; MedGen clinical-features list): broad/prominent forehead, horizontal eyebrows, epicanthus, mild ptosis, down-slanting palpebral fissures, anteverted nares, wide nasal bridge, short philtrum, thin upper-lip vermilion with exaggerated Cupid's bow, pointed chin, low-set/posteriorly-rotated ears, mandibular hypoplasia (PMID 30500825; PMID 39918382). MedGen also lists digital/limb features: **congenital clinodactyly** (probands 1,2,7), **2–3 toe syndactyly** (probands 2,7), long thin fingers with joint hyperextensibility (twins 4,5), and mild clubfoot (proband 8) (MedGen C5543338; PMID 30500825).

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36, PROMIS) have been applied to this population. Qualitatively, the combination of profound-to-severe intellectual disability, frequent non-ambulation, absent speech, feeding difficulty (sometimes gastrostomy-dependent), epilepsy, and behavioural/autistic features implies **high dependency and substantial caregiver burden** (inferred from the phenotype descriptions in PMID 30500825 and PMID 39918382). No quantitative data available.

---

## 4. Genetic / Molecular Information

**Causal gene.** `RALA` — HGNC:9839 ("RAS like proto-oncogene A"), NCBI Gene 5898, chromosome 7p14.1, Ensembl ENSG00000006451, UniProt P11233, EC 3.6.5.2. Reference transcript **NM_005402.3/.4** (protein NP_005393.2); MANE-Select ENST00000005257.7. Protein length **206 aa** (mature chain 1–203 after C-terminal processing) (UniProt P11233, EBI Proteins API).

**Pathogenic variants reported** (HGVS on NM_005402; the full set across the 14-patient literature, from PMID 30500825 and PMID 39918382):

| cDNA | Protein | Patients | Type | Notes |
|---|---|---|---|---|
| c.73G>A | p.(Val25Met) | Hiatt probands 1,2,3; Okamoto patient 12 (4 patients) | missense | Recurrent codon 25; CADD 33 |
| c.73G>T | p.(Val25Leu) | Hiatt probands 4,5 (monozygotic twins) | missense | CADD 33 |
| c.73G>C | p.(Val25Leu) | Dainelli case 2 | missense | **Classified pathogenic** (ACMG/AMP); de novo; absent gnomAD v4.1.0 |
| c.217G>A | p.(Glu73Lys) | Dainelli case 1 | missense | **VUS** (ACMG/AMP); de novo; absent gnomAD; near binding residues 70–71 |
| c.383A>G | p.(Lys128Arg) | Hiatt probands 6,7 | missense | Recurrent codon 128; CADD 26.6 |
| c.389A>G | p.(Asp130Gly) | Hiatt proband 8 | missense | CADD 29.6 |
| c.469T>G | p.(Ser157Ala) | Hiatt proband 9 | missense | CADD 31; **functionally distinct** (see §6) |
| c.472_474delGCT | p.(Ala158del) | Hiatt proband 10 | in-frame deletion | CADD 22.1 |
| c.526C>T | p.(Arg176*) | Hiatt proband 11 | nonsense | CADD 41; inheritance unknown; predicted to escape NMD (last exon), losing 29 C-terminal residues |

- **Mutational clustering / recurrence.** Variants concentrate in the GTP/GDP-binding region. **Codon Val25 is the hotspot (5/11 Hiatt probands; 7/14 across the tally), and Lys128 recurs (2 probands).** Hiatt et al.: "six alleles arose at only two codons, Val25 and Lys128" (abstract; the Results text variably says seven probands at two codons — a minor internal counting discrepancy noted in the paper).
- **Variant classification (ACMG/AMP).** Only the Dainelli cases are explicitly classified: p.(Val25Leu) c.73G>C = **pathogenic**; p.(Glu73Lys) = **VUS** with unanimous in-silico deleterious predictions (PMID 39918382). Hiatt variants predate routine ACMG tiering but are supported by de novo occurrence, absence from population databases, high CADD, and functional data.
- **Allele frequency.** All variants except p.(Arg176*) are **absent from gnomAD and TOPMed/BRAVO**; p.(Arg176*) was seen twice in BRAVO (PMID 30500825). Dainelli variants absent from gnomAD v4.1.0 (PMID 39918382).
- **Origin.** **Germline, de novo** in essentially all cases (10/11 confirmed de novo in Hiatt; proband 11 unknown due to unavailable parental DNA). No somatic/mosaic cases reported.
- **Functional consequence.** Predominantly **impaired GTPase function with altered effector engagement** — not a simple loss of function (see §6). Hiatt et al.: "reduced RALA dosage is not per se pathogenic… disease results from a mechanism that depends specifically on alterations to GTP/GDP binding dynamics" (PMID 30500825). The p.(Ser157Ala) allele is a partial gain-of-effector-binding (activating, RAS-oncogene-like) variant.

**Modifier genes.** None established; candidate co-occurring variants noted in §2 are unproven modifiers.

**Epigenetic information.** None specific to HINCONS reported. (Dainelli case 2 had a normal methylation test for uniparental disomy — a diagnostic exclusion, not a disease mechanism.)

**Chromosomal abnormalities.** Not a mechanism of HINCONS. Karyotype/aCGH were normal in the Dainelli cases (incidental benign CNVs only); one Hiatt proband carried an unrelated paternally-inherited 1q21.1-q21.2 duplication (PMID 30500825).

CHEBI:37565 (GTP), CHEBI:58189 (GDP) — the nucleotides whose binding is disrupted.

---

## 5. Environmental Information

**Not applicable.** HINCONS is a de novo germline monogenic disorder. No environmental factors, toxins, radiation, occupational exposures, lifestyle factors, or infectious agents have been implicated in the retrieved literature (PMID 30500825; PMID 39918382).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo heterozygous variant arises in the GTP/GDP-binding region of RALA** (hotspots Val25, Lys128; also Glu73, Asp130, Ser157, Ala158, Arg176) — *demonstrated* (PMID 30500825).
2. This **leads to** altered structure of the nucleotide-binding pocket: Lys128, Asp130 and Ser157 normally hydrogen-bond GTP/GDP; Val25 does not directly contact the nucleotide but its substitution is predicted to distort the pocket; the K128R substitution introduces steric hindrance; A158del shifts Lys159 into the binding region — *demonstrated by structural modelling on PDB 2BOV* (PMID 30500825).
3. This **results in** disrupted GTP/GDP-binding dynamics and **a dramatic reduction in intrinsic GTP hydrolysis (GTPase activity)** for all tested variants (GTPase-Glo assay on recombinant protein) — *demonstrated* (PMID 30500825).
4. This **alters downstream effector engagement**, branching by allele — *demonstrated* (G-LISA Ral-effector binding assay):
   - **Branch A (most variants — V25L, V25M, D130G, R176*):** 2–5-fold **reduced** effector binding (each p < 0.0001) → net hypomorphic/altered signalling.
   - **Branch B (S157A):** reduced hydrolysis but **increased** effector binding, "similar to" the activating non-proband control G23D — i.e., a **RAS-oncogene-like activating behaviour** (PMID 30500825). Hiatt et al.: "The one exception, S157A, reduced GTP hydrolysis but significantly increased RALA-effector binding."
5. Altered RALA signalling **dysregulates RALA-dependent cellular processes** — vesicle trafficking/exocytosis (via the exocyst, EXOC2/Sec5 and EXOC8/Exo84), actin cytoskeleton remodelling, cell polarity/migration, and membrane-raft/growth signalling — *inferred* from RALA's known biology, not directly assayed in patient neurons (UniProt P11233; PMID 39918382).
6. Because RALA is required for normal **neuronal development, polarisation, migration, neurite branching, dendritic-spine growth, synaptic-vesicle recycling, and trafficking of NMDA/AMPA/dopamine receptors**, its dysfunction **leads to** abnormal brain development and impaired neuronal/synaptic function — *inferred from neuronal-culture literature cited by Hiatt* (PMID 30500825).
7. This **results in** the clinical phenotype: global developmental delay, intellectual disability, absent/poor speech, hypotonia, epilepsy, and (variably) brain malformations — *clinical correlation* (PMID 30500825; PMID 39918382).

Hiatt et al. emphasise the mechanism is **not simple haploinsufficiency**: no pathogenic loss-of-function alleles were observed, heterozygous RALA loss in mice is developmentally silent, and variants concentrate specifically at nucleotide-binding residues (PMID 30500825). Both loss- and gain-of-effector-binding alleles cause disease, so the unifying lesion is **perturbed GTP/GDP-binding dynamics / aberrant switch cycling** rather than a single directional change. Upstream = the mutation and nucleotide-pocket distortion; downstream = effector dysregulation and neuronal/synaptic consequences.

### Molecular detail by category

- **Molecular pathways.** RALA is part of the **RAS superfamily / Ral GTPase subfamily**; Ral proteins act as "a third arm of the RAS effector pathway in addition to RAF and PI3K activation" (PMID 30500825). It cycles between inactive GDP-bound and active GTP-bound states, activated by GEFs and inactivated by GAPs (PMID 39918382). GO: Ras protein signal transduction (GO:0007265, UniProt annotation); regulated exocytosis (GO:0045055).
- **Protein dysfunction.** Impaired intrinsic GTPase activity (EC 3.6.5.2), with altered effector affinity; this is a conformational/dynamic defect of the switch apparatus, not aggregation or misfolding per se (PMID 30500825). Molecular function GO:0003924 (GTPase activity), GO:0005525 (GTP binding), GO:0019003 (GDP binding) (UniProt P11233 annotation).
- **Cellular processes.** Exocytosis/vesicle trafficking, actin-cytoskeleton organisation, cell migration, and (in RALA's broader biology) cytokinesis/midbody stabilisation and mitochondrial fission — though the mitotic/fission roles are not shown to drive the neurodevelopmental phenotype (UniProt P11233).
- **Effectors.** Exocyst subunits EXOC2/Sec5 and EXOC8/Exo84 (binding mutually exclusive), RALBP1/RLIP76, phospholipase D1, and STK33 (PMID 39918382; UniProt P11233). Hiatt's assay used a proprietary Ral-BP-based effector plate.
- **Regulatory modifications.** Activity depends on **C-terminal prenylation** — geranylgeranylation of **Cys203** (CAAX/CCIL motif) for membrane localisation — and on **Ser194 phosphorylation by Aurora kinase A (AURKA)**, which activates RALA and promotes RALBP1 recruitment (PMID 30500825; UniProt P11233).
- **Metabolic / immune / infectious / fibrotic mechanisms.** None implicated.
- **Molecular profiling (transcriptomics, proteomics, metabolomics, single-cell, spatial, CRISPR screens).** **No disease-specific omics studies of HINCONS patient material were retrieved.** The only wet-lab work is Hiatt's biochemical assays on recombinant protein (E. coli-expressed; no cell lines or animal models in that study).

**Suggested ontology terms:** GO:0003924 (GTPase activity), GO:0005525 (GTP binding), GO:0019003 (GDP binding), GO:0007265 (Ras protein signal transduction), GO:0045055 (regulated exocytosis) [RALA GO annotations, UniProt P11233]; CL:0000540 (neuron); UBERON:0000955 (brain).

---

## 7. Anatomical Structures Affected

- **Organ / system level.** The **central nervous system (brain)** is the primary affected organ — a neurodevelopmental disorder. Body system: **nervous system** (MedGen hierarchy "Disorder of nervous system," 14336). Secondary/associated: **musculoskeletal** (hypotonia, scoliosis, limb/digital anomalies), **ocular** (strabismus/ptosis), and **craniofacial** skeleton (dysmorphism) (PMID 30500825; PMID 39918382).
- **Specific CNS structures.** Cerebral white matter (delayed myelination, hyperintensities), **corpus callosum** (hypoplasia/dysplasia), cerebral cortex (polymicrogyria), ventricular system (ventriculomegaly/enlargement), and overall brain size (megalencephaly/macrocephaly or, less often, microcephaly) (PMID 30500825; PMID 39918382). UBERON:0000955 (brain), UBERON:0000956 (cerebral cortex), UBERON:0002336 (corpus callosum).
- **Tissue / cell level.** **Nervous tissue — neurons**; RALA functions in neuronal development, migration, polarisation, neurite branching, and synaptic-vesicle recycling (PMID 30500825). CL:0000540 (neuron). No specific neuronal subtype has been pinpointed as uniquely affected in patients.
- **Subcellular level.** RALA localises to the **plasma/cell membrane (lipid-anchored, cytoplasmic face)** and dynamically to cytoplasmic/endocytic vesicle membranes, the cleavage furrow, midbody, and mitochondria during mitosis (UniProt P11233). Disease-relevant compartments are the **cell membrane and vesicular trafficking machinery** (GO cellular components annotated: plasma membrane GO:0005886, cytoplasmic vesicle membrane GO:0030659 — from UniProt annotation, flagged as extracted).
- **Localisation / lateralisation.** Brain involvement is **bilateral** (e.g., bilateral peritrigonal/epileptiform abnormalities; bilateral pericerebral space enlargement), though individual MRI findings can be focal/asymmetric (e.g., a unilateral right cerebellar white-matter hyperintensity in Dainelli case 1) (PMID 39918382).

---

## 8. Temporal Development

- **Onset.** **Congenital/neonatal to early-infantile.** Hypotonia is often present at birth or in early development; developmental delay is recognised in infancy (e.g., at 7 months in Dainelli case 2) (PMID 39918382). Onset pattern is **chronic/insidious** (a static developmental encephalopathy), except seizures, which can appear later in childhood (ages 7 and 9 y in the Dainelli cases) (PMID 39918382).
- **Progression.** The core neurodevelopmental impairment is **stable/non-progressive** (static), with developmental plateauing rather than regression documented; there is no evidence of neurodegeneration in the retrieved reports. Epilepsy follows its own course (episodic seizures, variably controlled). Disease duration is **chronic/lifelong**.
- **Disease stages.** No formal staging exists for this disorder.
- **Remission.** No spontaneous remission of the neurodevelopmental phenotype. **Treatment-induced seizure control** is achievable in some (levetiracetam gave "seizure control" in Dainelli case 2; valproate gave partial control in case 1) (PMID 39918382).
- **Critical periods.** Not formally defined; by analogy to other neurodevelopmental disorders the prenatal/early-postnatal brain-development window is implicated, but no intervention-window data exist.

---

## 9. Inheritance and Population

- **Epidemiology.** **Ultra-rare.** No prevalence or incidence figures exist. Dainelli et al. 2025 state that before their report "only <12 patients have been reported" (abstract, PMID 39918382); the combined literature is roughly **14 patients**. No Orphanet prevalence class was retrieved.
- **Inheritance pattern.** **Autosomal dominant, essentially always de novo** (Drugmap/MedGen; PMID 30500825). Hiatt author summary: "In nearly all of these cases (10 of 11), the genetic change… was not inherited from either parent." No confirmed transmitted cases; one proband's inheritance was unknown.
- **Penetrance / expressivity.** Presumed **complete penetrance** for the de novo pathogenic alleles (all carriers affected), with **highly variable expressivity** — Dainelli et al.: "genotype–phenotype correlations were inconsistent," and "Individuals with identical variants (e.g., p.(Val25Met) or p.(Val25Leu)) displayed differing phenotypes, such as presence or absence of seizures" (PMID 39918382). The monozygotic twins (probands 4,5) were concordant.
- **Genetic anticipation.** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism.** Not reported; theoretically possible for a de novo disorder and relevant to recurrence counselling, but no cases documented.
- **Founder effects / consanguinity / carrier frequency.** No founder effect; de novo origin means **no meaningful carrier frequency** and **consanguinity is not a factor** (one Hiatt proband had consanguinity-related homozygosity, but that was incidental). 
- **Population demographics.** No ethnic or geographic predilection identified (patients reported from multiple international sites: six clinical sites in Hiatt et al. across research/clinical settings; Italian patients in Dainelli et al.). **Sex ratio:** both sexes affected; the small cohorts are male-predominant by chance (Hiatt: ~8 male, 3 female) with no biological sex bias established. **Age distribution:** reported patients span infancy through adolescence; this reflects ascertainment in paediatric genetics rather than a true age distribution.

---

## 10. Diagnostics

- **Primary diagnostic modality: genetic testing.** HINCONS is diagnosed by identifying a **de novo pathogenic RALA variant**, typically via **trio whole-exome sequencing (WES)** or multigene **NGS panels** for neurodevelopmental disorders/epilepsy, with confirmation of de novo status by parental testing (Dainelli case 1 via trio exome; case 2 via a 705-gene panel after a 221-gene panel was negative) (PMID 39918382). The original cohort was ascertained by exome or genome sequencing across six sites (PMID 30500825). MedGen's Genetic Testing Registry lists two assay types for RALA: sequence analysis of the entire coding region, and deletion/duplication analysis (MedGen C5543338).
  - **WGS/WES:** high utility (the discovery method). **Single-gene testing:** appropriate for cascade/confirmation. **Chromosomal microarray/karyotype:** normal in reported patients — useful mainly to exclude CNVs/aneuploidy in the differential, not diagnostic of HINCONS. **Repeat-expansion, mtDNA, FISH testing:** not relevant.
- **Variant interpretation.** ACMG/AMP criteria; supported by de novo occurrence, absence from gnomAD/TOPMed, high CADD (22–41), in-silico deleteriousness, location in the GTP/GDP-binding region, and (where available) functional assays (PMID 30500825; PMID 39918382).
- **Supportive clinical tests.**
  - **Brain MRI** — frequently abnormal (corpus callosum hypoplasia, delayed myelination, polymicrogyria, megalencephaly, ventricular enlargement) and part of the phenotypic work-up (PMID 30500825; PMID 39918382).
  - **EEG** — to characterise epilepsy; reported findings include bilateral parieto-occipital and fronto-centro-temporal epileptiform abnormalities (PMID 39918382).
  - **Ophthalmologic exam** (strabismus), growth/OFC monitoring, developmental/behavioural assessment (ASD).
- **Biomarkers / laboratory / functional (GTPase) assays.** **No clinical biomarker exists.** The GTPase and effector-binding assays used by Hiatt et al. are research tools, not clinical diagnostics.
- **Omics-based diagnostics (RNA-seq, proteomics, metabolomics, episignature).** None established for HINCONS (Dainelli case 2's methylation test was a UPD exclusion, negative) (PMID 39918382).
- **Clinical criteria.** No consensus diagnostic criteria or society guidelines exist; diagnosis is molecular plus compatible phenotype.
- **Differential diagnosis.** Other RASopathies and GTPase-related neurodevelopmental disorders, and the broad category of genetic intellectual disability/epilepsy syndromes; the condition is described as "RASopathy-like" (PMID 30500825). Co-occurring candidate variants in genes such as FLNA, SCN1A, SHANK2 in some probands illustrate the need to adjudicate among multiple findings (PMID 30500825). Megalencephaly/ventriculomegaly may prompt consideration of PI3K-AKT-mTOR megalencephaly syndromes (PMID 39918382).
- **Screening.** No newborn or population screening; **cascade screening is generally unnecessary** given de novo origin. Prenatal/preimplantation testing is theoretically possible for a known familial variant but recurrence risk is low (de novo).

---

## 11. Outcome / Prognosis

- **Survival / mortality.** **No mortality or survival data reported.** No deaths attributable to the syndrome are documented in the small literature; life expectancy is unknown. The static nature of the encephalopathy suggests survival is not intrinsically shortened in most, but this is not established.
- **Morbidity / function.** **High lifelong morbidity**: severe-to-profound intellectual disability in most, frequent non-ambulation (~64% never walk independently), absent speech in roughly half, and dependency for daily activities (PMID 39918382). Epilepsy adds morbidity in ~60%.
- **Disease course.** Static/non-progressive developmental disorder; chronic. Complications include epilepsy, feeding difficulty (sometimes gastrostomy), scoliosis, and behavioural/aggressive episodes (PMID 39918382).
- **Recovery potential.** No recovery of the core deficits; management is supportive. Seizures can be partially-to-fully controlled with antiseizure medication in individual cases (PMID 39918382).
- **Prognostic factors / biomarkers.** None validated. Genotype–phenotype correlation is weak/inconsistent (even identical variants give variable outcomes), so variant identity is a poor prognostic predictor (PMID 39918382). No prognostic molecular biomarkers.
- **Quality-of-life measures.** None formally administered (no EQ-5D/SF-36/PROMIS data).

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy; management is entirely symptomatic and supportive.**

- **Pharmacotherapy — antiseizure medication.** Used for the epilepsy: **valproic acid** (Dainelli case 1: initial good response, partial control after dose increase) and **levetiracetam** (Dainelli case 2: "seizure control") (PMID 39918382). NCIT:C29536 (Valproic Acid); NCIT:C47581 (Levetiracetam). No seizure-medication efficacy data beyond these anecdotes.
- **Behavioural/rehabilitative.** Applied behaviour analysis for ASD/behaviour; developmental, physical, occupational, and speech therapies, and special-education support are implied by the phenotype (Dainelli case 1 received weekly ABA and school support) (PMID 39918382).
- **Supportive care.** Feeding support including **gastrostomy** in some patients; management of scoliosis, strabismus (occlusion therapy in Dainelli case 1), and growth (PMID 39918382).
- **Pharmacogenomics.** None specific reported.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno).** **None exist or are in trials** for HINCONS. No ClinicalTrials.gov entries were identified for this disorder in the retrieved sources.
- **Surgical/interventional.** None disease-specific (gastrostomy and orthopaedic management are symptomatic).
- **Treatment outcomes / adverse events / algorithms / personalized medicine.** No formal response-rate, adverse-event, or treatment-algorithm data exist; care follows general paediatric-neurology/developmental-disability practice.

NCIT suggestions: NCIT:C29536 (Valproic Acid), NCIT:C47581 (Levetiracetam).

---

## 13. Prevention

- **Primary prevention.** None possible — the disorder arises from **sporadic de novo germline mutation**; no modifiable risk factors (PMID 30500825).
- **Secondary prevention / early detection.** No screening programs. Early genetic diagnosis (trio exome/panel) enables earlier supportive intervention (developmental therapies, seizure management) but does not prevent the disorder.
- **Tertiary prevention.** Prevent/limit complications: antiseizure treatment, nutritional support, orthopaedic (scoliosis) and ophthalmologic surveillance, behavioural therapy (PMID 39918382).
- **Genetic counselling.** Appropriate to explain the **de novo, autosomal-dominant** mechanism and the consequently **low recurrence risk** for parents (with a caveat about possible germline mosaicism). Prenatal/preimplantation testing is feasible only when a specific familial variant is known. 
- **Immunisation / public-health / environmental interventions / prophylaxis.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologues.** RALA is evolutionarily conserved; Hiatt et al. note conservation of the affected residues across RALA orthologues and across human paralogues HRAS, KRAS, NRAS, RAP1A/B and RHOA (PMID 30500825). Mouse ortholog: **Rala** (NCBITaxon:10090, *Mus musculus*).
- **Natural disease in other species.** **No naturally occurring RALA disease in companion animals or wildlife was retrieved** (OMIA not accessible in this session). No veterinary disease counterpart is documented.
- **Comparative biology.** The closest human comparators are other RAS-superfamily disorders (RASopathies): Hiatt et al. cite analogous nucleotide-binding-residue variants in **KRAS Val14 (Noonan syndrome), HRAS Lys117 and Ala146 (Costello syndrome), and ARF1 K127E** (analogous to RALA K128), supporting a shared "activated/altered GTPase" disease paradigm (PMID 30500825).
- **Transmission / zoonosis.** Not applicable (genetic, non-infectious).

---

## 15. Model Organisms

**No animal model of HINCONS itself has been published**, and the discovery paper used only recombinant-protein biochemistry (no cell lines or animals) (PMID 30500825). Available model-organism information concerns **RALA/Ral gene function generally**, cited by Hiatt et al.:

- **Mouse (*Mus musculus*, NCBITaxon:10090; gene Rala).** Hiatt et al. summarise that **loss of RALA causes a "severe neural tube defect" in mice, worsened by concomitant RALB loss**, whereas **heterozygous loss "does not obviously affect development or viability"** (PMID 30500825) — a key argument that HINCONS is not caused by simple haploinsufficiency. (I could not independently retrieve MGI/IMPC allele-phenotype records in this session; proxy access to those databases failed.)
- **Cellular / in-vitro systems.** RALA's neuronal roles (development, polarisation, migration, branching, spine growth, synaptic-vesicle recycling, receptor trafficking) derive from neuronal-culture studies cited by Hiatt et al. (PMID 30500825). The functional assays themselves used **recombinant human RALA expressed in *E. coli*** (GTPase-Glo and G-LISA effector-binding assays) (PMID 30500825).
- **Patient-derived models (iPSC/organoids), *Drosophila*, zebrafish, C. elegans.** **None reported** for this disorder.
- **Model characteristics / limitations.** Because no construct recapitulating the human de novo missense alleles has been made in an animal, **phenotype recapitulation is untested**; the constitutive knockout models the loss-of-function extreme (embryonic neural-tube phenotype), which does not mirror the human nucleotide-binding-dynamics mechanism. Hiatt et al. explicitly call for "additional functional assessments of RALA variants and larger cohorts of affected individuals" (PMID 30500825).

NCBITaxon:9606 (*Homo sapiens*), NCBITaxon:10090 (*Mus musculus*).

---

## Consolidated Ontology Term Suggestions (looked up this session)

- **Disease:** MONDO:0859142 (Hiatt-Neu-Cooper neurodevelopmental syndrome); OMIM:619311; UMLS C5543338
- **Gene:** HGNC:9839 (RALA); NCBI Gene 5898; Ensembl ENSG00000006451; UniProt P11233
- **Phenotypes (HPO):** HP:0001263 (Global developmental delay), HP:0001249 (Intellectual disability), HP:0001344 (Absent speech), HP:0000750 (Delayed speech and language development), HP:0001252 (Hypotonia), HP:0031936 (Delayed ability to walk), HP:0001250 (Seizure), HP:0000729 (Autistic behavior), HP:0001999 (Abnormal facial shape), HP:0000256 (Macrocephaly), HP:0000252 (Microcephaly), HP:0002119 (Ventriculomegaly), HP:0002079 (Hypoplasia of the corpus callosum), HP:0011968 (Feeding difficulties)
- **Molecular function / process (GO):** GO:0003924 (GTPase activity), GO:0005525 (GTP binding), GO:0019003 (GDP binding), GO:0007265 (Ras protein signal transduction), GO:0045055 (regulated exocytosis) — RALA annotations from UniProt P11233
- **Cell type (CL):** CL:0000540 (neuron)
- **Anatomy (UBERON):** UBERON:0000955 (brain), UBERON:0000956 (cerebral cortex), UBERON:0002336 (corpus callosum)
- **Chemical entities (CHEBI):** CHEBI:37565 (GTP), CHEBI:58189 (GDP)
- **Treatments (NCIT):** NCIT:C29536 (Valproic Acid), NCIT:C47581 (Levetiracetam)
- **Taxa (NCBITaxon):** NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus)

---

## Key References (retrieved this session)

1. **Hiatt SM, Neu MB, Ramaker RC, …, Sedlacek Z, Cooper GM.** De novo mutations in the GTP/GDP-binding region of RALA, a RAS-like small GTPase, cause intellectual disability and developmental delay. *PLoS Genet.* 2018 Nov 30;14(11):e1007671. **PMID 30500825**; PMCID PMC6291162; DOI 10.1371/journal.pgen.1007671. [Full text read via NCBI BioC API, CC-BY.]
2. **Dainelli A, Shams Nosrati MS, Romano F, Vercellino F, Mancardi MM, Torella A, Nigro V, Capra V, Zara F, Scala M.** Novel De Novo RALA Missense Variants Expand the Genotype Spectrum of Hiatt-Neu-Cooper Neurodevelopmental Syndrome. *Mol Genet Genomic Med.* 2025 Feb;13(2):e70072. **PMID 39918382**; PMCID PMC11803908; DOI 10.1002/mgg3.70072. [Full text read via NCBI BioC API, CC-BY.]
3. Comment on Hiatt et al. (content not retrieved): *PLoS Genet.* 2019 Feb 14;15(2):e1007870; DOI 10.1371/journal.pgen.1007870.
4. **NCBI MedGen** concept C5543338 (Hiatt-Neu-Cooper neurodevelopmental syndrome) — clinical summary, identifiers, phenotype list, Genetic Testing Registry. https://www.ncbi.nlm.nih.gov/medgen/C5543338
5. **UniProt P11233** (RALA_HUMAN) via EBI Proteins API — function, GTP-binding features, prenylation (Cys203), Ser194 phosphorylation, effectors, cross-references, GO terms. https://www.ebi.ac.uk/proteins/api/proteins/P11233
6. Ontology CURIEs resolved via **EBI OLS4** and HGNC via OLS4 (HGNC:9839). PubMed bibliographic metadata via **NCBI E-utilities**.

**Patient 12 ("Okamoto")** is referenced in the Dainelli et al. 2025 literature tally (c.73G>A, p.Val25Met, with microcephaly) but its primary citation could not be independently retrieved and verified in this session; it is reported here only as it appears in PMID 39918382.

**Noted data caveats:** (a) OMIM 619311/179550 were inaccessible (HTTP 403), so the OMIM clinical synopsis and allelic-variant table were not read directly. (b) The two primary papers contain internal counting discrepancies (e.g., "ten cases"/11 probands; "six alleles at two codons"/seven probands; Dainelli's abstract "megalencephaly and ventricular enlargement in both" vs. per-case text) — flagged where relevant. (c) Percentages quoted in Dainelli's Discussion do not always match its Table 1 tallies; both are reported with their sources. (d) Some RALA GO annotations were extracted from a non-verbatim portion of the UniProt API response and should be re-verified before database ingestion. (e) No Orphanet/ICD code, no epidemiological, survival, QoL, omics, or dedicated animal-model data exist for this ultra-rare disorder.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 6 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1371/journal.pgen.1007870` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:39918382`: "a subset… with some requiring gastrostomy"
  - closest text in source: "Feeding difficulties were noted in a subset of patients, with some requiring gastrostomy"
- `PMID:30500825`: "reduced RALA dosage is not per se pathogenic… disease results from a mechanism that depends specifically on alterations to GTP/GDP binding dynamics"
  - closest text in source: "Combined, these observations suggest that reduced RALA dosage is not per se pathogenic, but instead that disease results from a mechanism that depends specifically on alterations to GTP/GDP binding dynamics"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 30 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:37565` (2 mentions) - the report calls it "GTP"; CHEBI calls it **GTP(4-)**, and lists "GTP" among its other names
- `CHEBI:58189` (2 mentions) - the report calls it "GDP"; CHEBI calls it **GDP(3-)**, and lists "GDP" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:9839` - called "RAS like proto-oncogene A", "RALA"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619311` (2 mentions)

32 of 34 terms resolved to a current term; the rest could not be looked up either way.