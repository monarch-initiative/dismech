---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T11:26:09.201633'
end_time: '2026-12-31T11:30:29.039979'
duration_seconds: 259.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 66
  mondo_id: MONDO:0014854
  category: Mendelian
  causal_genes: CD164
  omim_id: OMIM:616969
  synonyms: DFNA66; deafness, autosomal dominant 66; autosomal dominant nonsyndromic
    deafness 66; CD164 autosomal dominant nonsyndromic deafness; autosomal dominant
    nonsyndromic deafness caused by mutation in CD164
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
  web_search_requests: 4
  num_turns: 15
  total_cost_usd: 0.9022198149999998
  session_id: cfc3f243-1188-4c2a-9220-a98193d6d239
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 94
  retrieval_calls: 92
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 6
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 35
  not_configured: 1
  not_configured_terms:
  - MGI:1859568
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 66
- **MONDO ID:** MONDO:0014854 (if available)
- **Causal gene(s):** CD164
- **OMIM:** OMIM:616969
- **Synonyms:** DFNA66; deafness, autosomal dominant 66; autosomal dominant nonsyndromic deafness 66; CD164 autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in CD164
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 66** covering all of the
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

I'm doing a last check for later CD164 case reports and the ClinVar/gnomAD data for the variant, then I'll write the report.

# Autosomal Dominant Nonsyndromic Hearing Loss 66 (DFNA66; CD164): Research Report

**Scope.** This report covers MONDO:0014854 (autosomal dominant nonsyndromic hearing loss 66), OMIM 616969. The causal gene is **CD164**, HGNC:1632, also called endolyn, MUC-24 or MGC-24 (sialomucin core protein 24). OMIM gives the phenotype as "**?**Deafness, autosomal dominant 66". The question mark means OMIM considers the gene–disease link provisional (as shown on the [ClinGen page](https://search.clinicalgenome.org/kb/genes/HGNC:1632)).

**Evidence base.** The evidence is very small:
- One primary discovery paper: Nyegaard et al. 2015, PMID 26197441.
- One confirmatory family report: Oziębło et al. 2022, PMID 35254497.
- One trio-exome case, attributed by database aggregators to Moresco et al. 2023, PMID 36454368.
- Database curation from ClinGen, UniProt, HGNC, IMPC and ClinVar (via GeneBe).

**Gaps.** OMIM (HTTP 403), PubMed (cookie wall), both PanelApp instances and the Springer full text of the 2022 paper could not be read. Where a section has no retrieved evidence, the report says so rather than filling it from memory.

---

## 1. Disease Information

**Overview.** MedGen carries OMIM's definition: *"Autosomal dominant deafness-66 is a form of nonsyndromic sensorineural hearing impairment with widely variable age at onset (Nyegaard et al., 2015)."* ([MedGen C4283893](https://www.ncbi.nlm.nih.gov/medgen/C4283893))

The disease was defined in a large Danish family. Linkage mapped a new locus to 6q15-21, and a heterozygous nonsense variant in CD164 segregated with hearing loss in that family (Nyegaard et al., *PLoS Genet* 2015;11(7):e1005386, PMID 26197441, DOI 10.1371/journal.pgen.1005386, [PMC4510537](https://pmc.ncbi.nlm.nih.gov/articles/PMC4510537/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0014854 (autosomal dominant nonsyndromic hearing loss 66); parent grouping MONDO:0019587 (autosomal dominant nonsyndromic hearing loss) |
| OMIM phenotype | 616969 |
| OMIM gene | 603356 (CD164) |
| MedGen / UMLS | MedGen UID 924418 / C4283893 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4283893)) |
| Orphanet | None shown on MedGen; not verified |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes retrieved. The generic sensorineural hearing loss codes would apply, but they were not looked up in this session. |

**Synonyms.** DFNA66; deafness, autosomal dominant 66; autosomal dominant nonsyndromic deafness 66. HGNC lists "DFNA66" and "deafness, autosomal dominant 66" as aliases of the gene CD164 ([HGNC](https://rest.genenames.org/fetch/symbol/CD164)).

**Source of the data.** All information comes from family-based case reports and curated aggregate resources (OMIM, ClinGen, MedGen). None comes from EHR data.

## 2. Etiology

**Cause.** The disease is monogenic. It is caused by a heterozygous germline truncating variant in *CD164*, NM_006016.4/.6:c.574C>T, p.(Arg192Ter), which removes the last six residues of the cytoplasmic tail. The discovery paper states: *"By locus specific capture and next-generation sequencing, we identified a c.574C>T heterozygous nonsense mutation (p.R192\*) in CD164. The mutation segregated with the phenotype and was absent in 1200 Danish control individuals."* (PMID 26197441)

**Genetic risk factors**
- **Recurrence of one variant.** The same variant was later found in two more unrelated families. Oziębło et al. 2022 write: *"we found two families with the same pathogenic variant in CD164."* They interpret this as a likely mutational hotspot, because the families come from different geographic regions (PMID 35254497; [record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi.dedup.....3e79255621a0db05338a4cf9749224b2)).
- **No other variants reported.** No other disease-causing CD164 variants have been reported. Screening of CD164 in 46 index cases found no likely causal variants. These were Danish, Dutch and Pakistani recessive families (PMID 26197441).
- **No GWAS or modifier data.** No susceptibility loci or modifier genes were found.

**Environmental risk factors, protective factors and gene–environment interactions.** None were found in the literature for this disease. Noise and ototoxic drugs are generic hearing-loss risks, but no study has linked them to DFNA66.

## 3. Phenotypes

All data are human clinical data. Most come from 13 audiograms in the Danish family, which has 17 affected members across five generations (PMID 26197441).

| Phenotype | HPO term | Characteristics | Frequency |
|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Core feature, nonsyndromic | All affected members |
| Both ears affected | HP:0008619 (Bilateral sensorineural hearing impairment) | Implied by the audiograms; the paper does not state laterality explicitly | Not stated |
| Mid-frequency ("cookie-bite"/basin) audiogram | HP:0012781 (Mid-frequency hearing loss) | Basin-shaped, worst at mid frequencies. Example: ~70 dB HL at 1–4 kHz versus 20 dB HL at 8 kHz in IV-5 | Many but not all; others had flat or sloping audiograms |
| Moderate to severe degree | HP:0012713 (Moderate hearing impairment); HP:0012714 (Severe hearing impairment) | The paper says *"The hearing impairment is moderate to severe"* | Not given |
| Onset at birth in some | HP:0008527 (Congenital sensorineural hearing impairment); HP:0003577 (Congenital onset) | One child was detected by newborn hearing screening | At least 1 of 13 |
| Childhood onset | HP:0011463 (Childhood onset) | Onset at ages 3–6, or around age 10 | Several |
| Young adult onset | HP:0011462 (Young adult onset) | Onset in the early twenties | Some |
| Progression in some | HP:0000408 (Progressive sensorineural hearing impairment) | One individual worsened from a basin shape at age 6 to 60 dB HL at 1–8 kHz at age 19. Others did not progress (HP:0003680, Nonprogressive) | Variable |
| Variable expressivity | HP:0003828 (Variable expressivity) | Onset and audiogram shape vary within the family | — |
| Vestibular function | No HPO term assigned | *"Vestibular complaints were not reported subjectively"* (PMID 26197441). MedGen/HPO lists "Abnormal vestibular function", but the primary paper does not support it, so it should be treated with caution | — |

**Quality of life.** No disease-specific quality-of-life data were found. The expected impact is the general impact of moderate to severe prelingual or postlingual hearing loss on communication and education. This is an inference, not a measured outcome.

## 4. Genetic and Molecular Information

**Gene.** CD164 (HGNC:1632), on chromosome 6q21 ([HGNC](https://rest.genenames.org/fetch/symbol/CD164)).
- Database IDs: Ensembl ENSG00000135535; NCBI Gene 8763; MANE Select NM_006016.6 / ENST00000310786.10; UniProt Q04900.

**Protein.** Sialomucin core protein 24, 197 amino acids, a single-pass type I membrane protein ([UniProt Q04900](https://rest.uniprot.org/uniprotkb/Q04900.txt)).
- **Structure:** signal peptide 1–23; extracellular domain 24–162, heavily N- and O-glycosylated; transmembrane helix 163–183; cytoplasmic tail 184–197.
- **Targeting region:** UniProt annotates residues 191–197 as *"Required for endosomal and lysosomal localization."*
- **Location:** lysosome membrane, endosome membrane and cell membrane.
- **Function:** UniProt describes CD164 as a *"Sialomucin that may play a key role in hematopoiesis by facilitating the adhesion of CD34(+) cells to the stroma"*.

**Pathogenic variant**
- **Name:** NM_006016.6:c.574C>T, p.(Arg192Ter), exon 6 of 6. Genomic position chr6:109368871 G>A (hg38), equivalent to chr6:109690074 (hg19).
- **IDs:** rs876661402; ClinVar Variation ID 235130 ([GeneBe](https://genebe.net/variant/hg38/chr6-109368871-G-A)).
- **rsID discrepancy:** The 2015 paper mentions an older dbSNP nonsense record, rs11542733. That record was not confirmed by Sanger sequencing (PMID 26197441).
- **Type:** stop-gained (nonsense) in the last exon. It escapes nonsense-mediated decay (NMD): both alleles were expressed equally in blood cDNA (PMID 26197441).
- **ClinVar:** GeneBe summarizes the record as "Conflicting classifications of pathogenicity", with 3 pathogenic or likely pathogenic submissions and 1 uncertain. It carries a 1-star review status. GeneBe's own ACMG calculation gives Pathogenic, using PVS1 (moderate), PS3, PM2, PP1 and PP5 ([GeneBe](https://genebe.net/variant/hg38/chr6-109368871-G-A)).
- **Population frequency:** gnomAD v4 exomes report allele count 2 out of 1,460,578 alleles (AF ≈ 1.4×10⁻⁶), with no homozygotes. The variant was absent in 1,200 Danish controls.
- **Origin:** germline, heterozygous.
- **Effect on the protein:** The variant does not appear to cause simple haploinsufficiency. The truncated protein is stable and pairs with wild-type CD164, but it stays at the plasma membrane. In co-expression experiments it did not block internalization of wild-type CD164, so a classic dominant-negative effect was not shown. The authors state: *"The molecular mechanism through which truncated CD164 causes hearing loss is currently unknown."* (PMID 26197441). A partial loss of endocytic sorting, or a gain of mislocalized function, remains possible.

**Gene–disease validity**
- ClinGen Hearing Loss GCEP: **Moderate**, autosomal dominant, MONDO:0019587. Approved 25 June 2024 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:1632)).
- GenCC also lists Limited (Labcorp/Invitae) and Supportive (Orphanet) classifications.

**Other variant-level evidence.** GeneBe also cites PMID 28255817 for this variant. That paper was not retrieved and has not been checked.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known for DFNA66. This is not applicable as a cause.

## 6. Mechanism / Pathophysiology

**Causal chain** (from PMID 26197441 unless noted):

1. Heterozygous germline c.574C>T in the last exon of *CD164* produces an mRNA that **escapes NMD**. This was demonstrated in patient blood.
2. Translation therefore **results in** a stable CD164 protein that lacks residues 192–197 of the cytoplasmic tail. This region contains the endosomal/lysosomal sorting signal, annotated by UniProt at residues 191–197. The authors describe it as a conserved YXXΦ-type motif. Demonstrated in vitro (HEK293).
3. Loss of the sorting signal **leads to** failed internalization: mutant CD164 is **retained at the plasma membrane** and is not endocytosed to endo-lysosomal compartments. In surface-labelling assays, *"most of the wild-type CD164 was internalized"* within 10 minutes, while the R192\* form stayed at the surface. Demonstrated in vitro.
4. The mutant protein also forms dimers with wild-type CD164. However, it did **not** stop wild-type CD164 from being internalized. Demonstrated in vitro. The authors propose that the disease effect is not classic dominant-negative interference with trafficking, or not only that.
5. In the cochlea, CD164 is expressed in inner and outer hair cells, cochlear neurons, Kölliker's organ, lateral wall cells and the stria vascularis. This was shown in postnatal day 5 mouse tissue. Mislocalized CD164 is **inferred** to disturb hair-cell function and/or endolymph homeostasis. This is a hypothesis in the paper and has not been demonstrated in vivo.
6. Cochlear dysfunction **results in** bilateral sensorineural hearing loss, often worst at mid frequencies, with variable age of onset. Shown clinically.

There are two possible paths downstream of step 3, and both are untested:
- **Path A:** sensory hair-cell dysfunction.
- **Path B:** abnormal ion or endolymph handling in the stria vascularis or lateral wall.

**Checklist coverage**
- **Pathways and processes:** GO:0006897 (endocytosis); GO:0006898 (receptor-mediated endocytosis); GO:0006622 (protein targeting to lysosome); GO:0007155 (cell adhesion); GO:0007605 (sensory perception of sound).
- **Cell types:** CL:0000589 (cochlear inner hair cell); CL:0000601 (cochlear outer hair cell); CL:0011113 (spiral ganglion neuron).
- **Not studied:** metabolic, immune, epigenetic and omics changes. No single-cell, spatial, proteomic or CRISPR studies of DFNA66 were found.

## 7. Anatomical Structures Affected

- **Organ level:** UBERON:0001690 (ear) → UBERON:0001846 (internal ear) → UBERON:0001844 (cochlea). Only the auditory system is affected; there is no secondary organ involvement. No kidney disease was reported (PMID 26197441).
- **Tissue level, based on mouse expression sites:** UBERON:0002227 (spiral organ of cochlea); UBERON:0002282 (stria vascularis of cochlear duct); UBERON:0028194 (spiral prominence of cochlear duct); UBERON:0000395 (cochlear ganglion); UBERON:0001855 (cochlear duct of membranous labyrinth). No UBERON term was found for Kölliker's organ.
- **Cell level:** CL:0000589 (cochlear inner hair cell); CL:0000601 (cochlear outer hair cell); CL:0011113 (spiral ganglion neuron).
- **Subcellular level:** GO:0005886 (plasma membrane), where the mutant is retained; GO:0005768 (endosome); GO:0005770 (late endosome); GO:0005764 (lysosome); GO:0005765 (lysosomal membrane), where the wild-type protein normally goes ([UniProt](https://rest.uniprot.org/uniprotkb/Q04900.txt)).
- **Laterality:** bilateral is presumed from the audiograms but was not explicitly quantified.

## 8. Temporal Development

- **Onset:** ranges from birth (detected by newborn screening) through ages 3–6 and around 10 to the early twenties (PMID 26197441). The paper describes "high to complete penetrance with variable age of onset". One 10-year-old carrier, first classed as unaffected, later showed a small mid-frequency dip.
- **Course:** chronic and lifelong. Some individuals stay stable, for example V-39 with no change between ages 5 and 6. Others progress, with more frequencies involved over time. No stages, rates or remission are reported.
- **Critical period:** early detection matters for language development in children with congenital or early onset. This is inferred from general hearing-loss practice, not from DFNA66-specific data.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** high to complete, with age-dependent onset (PMID 26197441). Incomplete penetrance is not established.
- **Expressivity:** variable, HP:0003828 (Variable expressivity).
- **Anticipation, mosaicism, role of consanguinity:** none reported.
- **Prevalence:** unknown and ultra-rare. Only a handful of families are known:
  - one Danish family with 17 affected members (PMID 26197441);
  - two families from the 2022 Polish–Korean study (PMID 35254497);
  - one family from a trio-exome study (PMID 36454368, per GeneBe and PanelApp summaries).
- **Origins of the 2022 families:** The search summary of the Australian PanelApp entry gives them as Polish and Korean. That page itself could not be fetched.
- **Founder effect vs hotspot:** The 2022 authors favour a recurrent mutational hotspot over a founder effect, because the families come from different regions.
- **Carrier frequency, sex ratio, demographics:** the gnomAD allele frequency is ~1.4×10⁻⁶. No sex ratio or demographic data exist.

## 10. Diagnostics

- **Audiology:** pure-tone audiometry (NCIT:C38036, Audiometric Test). Look for a bilateral sensorineural loss, typically mid-frequency (cookie-bite) or flat. Newborn hearing screening detected one case.
- **Genetic testing:** multigene hearing-loss panel, exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing).
  - CD164 is on curated hearing-loss gene lists, including Genomics England PanelApp (rated Green, per the search summary) and the ClinGen Moderate curation.
  - In practice, diagnosis means targeted detection of c.574C>T plus segregation testing in the family.
  - Chromosomal microarray, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant.
- **Imaging, biochemical markers, omics-based diagnostics:** none described.
- **Differential diagnosis:** other autosomal dominant nonsyndromic hearing loss with mid-frequency audiograms, especially **TECTA** (DFNA8/12). Another candidate in the linked interval, **EYA4** (DFNA10), was excluded by a crossover in the Danish family (PMID 26197441). Also LMX1A-related autosomal dominant hearing loss, reported alongside CD164 in PMID 35254497. These can only be told apart by genetic testing.
- **Screening:** universal newborn hearing screening, and cascade testing of relatives.

## 11. Outcome / Prognosis

- **Survival:** no effect on survival or life expectancy is expected, since the disease is nonsyndromic. No mortality data exist.
- **Morbidity:** communication disability from moderate to severe hearing loss.
- **Prognostic factors:** none identified. Progression varies even within one family (PMID 26197441).

## 12. Treatment

No disease-specific drug, gene or RNA therapy exists. No clinical trials for DFNA66 or CD164 were found; ClinicalTrials.gov was not queried directly. None of the retrieved sources reported treatment outcomes.

Standard hearing-loss management would apply. These are general options, not DFNA66 evidence:
- hearing aids, NCIT:C183182 (Hearing Aid);
- cochlear implantation for severe loss, NCIT:C157820 (Cochlear Implant);
- speech and language therapy;
- genetic counseling, NCIT:C15240 (Genetic Counseling).

Pharmacogenomics is not applicable.

## 13. Prevention

- **Primary prevention:** none. Families can be offered genetic counseling (NCIT:C15240) about the 50% recurrence risk. Prenatal or preimplantation testing is technically possible for the known variant, but no specific guidance exists.
- **Secondary prevention:** newborn hearing screening and audiological follow-up of at-risk children who carry the variant.
- **Tertiary prevention:** early amplification. Avoiding noise and ototoxic exposure is reasonable general advice but has not been studied in DFNA66.
- **Vaccines:** not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring CD164-related deafness in animals was found. OMIA was not queried.
- Orthologues: mouse *Cd164* (MGI:1859568) in NCBITaxon:10090 (Mus musculus). Zebrafish knockdown work is discussed in PMID 26197441, NCBITaxon:7955 (Danio rerio), but its details were not retrieved.
- Zoonotic transmission: not applicable.

## 15. Model Organisms

- **Mouse:**
  - IMPC lists *Cd164* (MGI:1859568) with **0 significant phenotypes** across 16 of 24 physiological systems tested; there are no genotype–phenotype calls in the IMPC API ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1859568)). Whether the auditory brainstem response was tested could not be confirmed. Even if it was, a null allele would not model the dominant, NMD-escaping truncation.
  - Mouse tissue was used only for expression mapping: immunostaining at postnatal day 5 (PMID 26197441).
- **Cell models:** HEK293 cells expressing wild-type or R192\* CD164, used for localization, internalization and co-immunoprecipitation assays (PMID 26197441).
- **Zebrafish:** knockdown is mentioned in PMID 26197441; details were not retrieved.
- **Gaps:** no knock-in (p.R192\*) mouse, iPSC or organoid model was found. The lack of an in vivo model that reproduces the human variant is the main limitation in this field.

---

### Key references

| Reference | PMID | DOI |
|---|---|---|
| Nyegaard M, Rendtorff ND, … Tranebjærg L, Børglum AD. *PLoS Genet* 2015;11(7):e1005386 | 26197441 | 10.1371/journal.pgen.1005386 |
| Oziębło D, Lee SY, … Choi BY, Ołdak M. "Update on CD164 and LMX1A genes to strengthen their causative role in autosomal dominant hearing loss." *Hum Genet* 2022;141:445–453 | 35254497 | 10.1007/s00439-022-02443-y |
| Moresco G, et al. *Genes Genomics* 2023;45:637–655. The abstract does not mention CD164; the link to the variant comes only from GeneBe and the PanelApp search summary | 36454368 | 10.1007/s13258-022-01341-x |

**Databases consulted**
- ClinGen CD164 curation: https://search.clinicalgenome.org/kb/genes/HGNC:1632
- UniProt Q04900: https://rest.uniprot.org/uniprotkb/Q04900.txt
- HGNC: https://rest.genenames.org/fetch/symbol/CD164
- MedGen C4283893: https://www.ncbi.nlm.nih.gov/medgen/C4283893
- GeneBe variant page: https://genebe.net/variant/hg38/chr6-109368871-G-A
- IMPC: https://www.mousephenotype.org/data/genes/MGI:1859568
- Genomics England PanelApp (search summary only; the page did not load): https://panelapp.genomicsengland.co.uk/panels/126/gene/CD164/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 6 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 35 |
| Terms named correctly | 35 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1859568` - called "Cd164", "Orthologues: mouse *Cd164", "IMPC lists *Cd164"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1859568` (5 mentions), reported as "Cd164", "Orthologues: mouse *Cd164", "IMPC lists *Cd164"

43 of 45 terms resolved to a current term; the rest could not be looked up either way.