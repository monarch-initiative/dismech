---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T18:48:29.584609'
end_time: '2026-12-10T18:55:08.954837'
duration_seconds: 399.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Adolescent Idiopathic Scoliosis
  mondo_id: MONDO:0005488
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: AIS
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
  web_search_requests: 16
  num_turns: 1
  total_cost_usd: 1.6229649550000003
  session_id: e0db22dd-2730-4870-994c-26de4acab79c
  stop_reason: end_turn
  tool_calls: 199
  retrieval_calls: 197
  assistant_text_blocks: 20
citation_count: 23
reference_validation:
  total_references: 46
  verified: 40
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 13
  quotes_not_checkable: 1
  relevance_assessed: 40
  on_topic: 25
  validator_version: 0.8.0
term_validation:
  total_terms: 105
  verified: 89
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 81
  labels_matching: 76
  labels_variant: 5
  not_configured: 1
  not_configured_terms:
  - ORPHA:3153
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Adolescent Idiopathic Scoliosis
- **MONDO ID:** MONDO:0005488 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** AIS
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Adolescent Idiopathic Scoliosis** covering all of the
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

Quick update: the shell route to PubMed is blocked, so I'm using web search to gather sources instead.

I'll run the 25 PubMed searches first, then fetch abstracts for the PMIDs they return.

I've started two background lookups, one for more PubMed abstracts and one for ontology term IDs. While they run, I'm checking disease identifiers.

I'll run the OLS4 searches in parallel, starting with MONDO and HP.

The searches returned PMIDs for most queries. Searches 1, 4 and 17 returned zero hits, so I'll run their listed alternatives.

Searches are done. Next I'll fetch abstracts for the 34 unique PMIDs in batches.

The first HP batch is back. Hypokyphosis, Adolescent onset, Shoulder asymmetry and Low self esteem returned nothing with exact=true, so I'm running those without it, along with the listed alternates. Next I'm running the GO terms.

Two lookups are still running in the background. I'll write the report when they return.

GO is complete. Next are CL and UBERON.

Still waiting on the two background lookups (extra abstracts and ontology IDs) before I write the report.

I'll draft the report once the two background lookups finish.

CL and UBERON are done. Several items need fallbacks: CSF-contacting neuron, nucleus pulposus cell, paraspinal muscle and erector spinae muscle. I'm running those without exact=true, along with the NCIT batch.

NCIT is done. Anterior vertebral body tethering needs a fallback. Next are the CHEBI and NCBITaxon lookups.

CHEBI and NCBITaxon are done, and anterior vertebral body tethering returned nothing even without exact=true. Last is HGNC, which I'm querying through OLS with ontology=hgnc, using SSPO for SCO-spondin.

The HGNC batch is back. One result needs checking: the SSPO query returned SSPOP (a pseudogene) with SSPO as a synonym, so I'm checking the HGNC REST endpoint you suggested to confirm which record is the gene.

## Summary

Of the 25 searches, 10 returned no hits, and most of the hits that did come back are off-topic or not first-author papers. Searches 1, 4 and 17 also returned nothing for the primary term, so I ran their listed alternatives. No polygenic risk score paper or AIS GWAS (search 21 or 25) came up in the top results.

Quotes are short fragments from the fetched records. Text outside quotation marks is paraphrase.

## Results by search

**1. Baschal (0 hits).** Alternative "Buchan FBN1 scoliosis exome" gave 24833718 (below).

**2. Haller (1 hit, 24833718).** Haller GE is third author, not first. The record is the Buchan paper below.

**3. Wise, PAX1 (2 hits).** Wise CA is not first author on either record.
- **38461417**: Ushiki A, 2024, *Cell Rep* (43(3):113907). "Deletion of Pax1 scoliosis-associated regulatory elements leads to a female-biased tail abnormality."
  - "lead to a kinky tail phenotype only in the Xe1 and combined (Xe1+PEC7) knockouts"
  - "with only the latter showing a female sex dimorphic phenotype"
  - No numbers in the abstract.
- **37090618**: Ushiki A, 2023, bioRxiv preprint (2023.04.12.536497), same title. This is the preprint version of the paper above.
  - "A GWAS identified a female-specific AIS susceptibility locus near the PAX1 gene."
  - No numbers.

**4. Rebello (0 hits). Troutwine alternative (2 hits).**
- **32386529**: Troutwine BR, 2020, *Curr Biol* (30(12):2353-2362.e3). "The Reissner Fiber Is Highly Dynamic In Vivo and Controls Morphogenesis of the Spine."
  - "disassembly of the Reissner fiber is also associated with the progression of axial curvatures"
  - "hypomorphic missense mutations of scospondin, which allow Reissner fiber assembly"
  - No numbers.
- **34915022**: Wang Y is first author (not Troutwine), 2022, *Dev Biol* (482:82-90). "The axonemal dynein heavy chain 10 gene is essential for monocilia motility and spine alignment in zebrafish."
  - "disruption of the dynein axonemal heavy chain 10 (dnah10) gene results in recessive adult-viable scoliosis in zebrafish"
  - No numbers.

**5. Cantaut-Belarif (2 hits).**
- **39388365**: Djebar M, 2024, *eLife* (RP96831). "Astrogliosis and neuroinflammation underlie scoliosis upon cilia dysfunction."
  - "rpgrip1l mutant fish developed scoliosis with near-total penetrance but asynchronous onset in juveniles"
  - "Anti-inflammatory drug treatment reduced scoliosis penetrance and severity"
  - No numbers.
- **37016154**: Marie-Hardy L, 2023, *Sci Rep* (13(1):5529). "Loss of CSF-contacting neuron sensory function is associated with a hyper-kyphosis of the spine reminiscent of Scheuermann's disease." Cantaut-Belarif is senior author.
  - "pkd2l1 knock-outs develop a phenotype reminiscent of Scheuermann's disease"
  - This is a Scheuermann kyphosis paper, not AIS.

**6. Urotensin II-related peptide (1 hit).**
- **36453722**: Bearce EA, 2022, *eLife* (11:e83883). "Urotensin II-related peptides, Urp1 and Urp2, control zebrafish spine morphology."
  - "adolescent-onset planar curves manifested in the caudal region of the spine"
  - "Highly similar curves were caused by mutation of Uts2r3, an URP receptor."
  - No numbers.

**7. Hresko (1 hit).**
- **23445094**: Hresko MT, 2013, *N Engl J Med* (368(9):834-41). "Clinical practice. Idiopathic scoliosis in adolescents." The fetched record has no abstract, so I cannot report key results.

**8. Konieczny (2 hits).**
- **24432052**: Konieczny MR, 2013, *J Child Orthop* (7(1):3-9). "Epidemiology of adolescent idiopathic scoliosis."
  - "overall prevalence of 0.47-5.2 %"
  - "The female to male ratio rises from 1.4:1 in curves from 10° to 20° up to 7.2:1 in curves >40°."
- **28821442**: Konieczny MR, 2017 (not 2013), *Spine J* (17(11):1658-1664). "Time in brace: where are the limits and how can we improve compliance and reduce negative psychosocial impact in patients with scoliosis? A retrospective analysis."
  - "Seventy-two patients met our inclusion criteria"
  - "did not lead to a higher progression rate of AIS compared with more than 16 hours"

**9. Fong (0 hits).**

**10. Moreau (1 hit).**
- **15303021**: Moreau A, 2004, *Spine* (29(16):1772-81). "Melatonin signaling dysfunction in adolescent idiopathic scoliosis."
  - "bone-forming cells isolated from 41 patients with adolescent idiopathic scoliosis"
  - "Melatonin signaling is clearly impaired in osteoblasts of all patients with adolescent idiopathic scoliosis tested"

**11. Cheng JC (2 hits; 21 total).**
- **11224874**: Cheng JC, 2001, *Spine* (26(3):E19-23). "Osteopenia in adolescent idiopathic scoliosis: a histomorphometric study."
  - "Bone histology showed significant less osteocyte count in the trabecular bone"
  - "Histomorphometry confirmed the lower static parameters."
  - No numbers.
- **10382248**: Cheng JC, 1999, *Spine* (24(12):1218-22). "Persistent osteopenia in adolescent idiopathic scoliosis. A longitudinal follow up study."
  - "14 patients with adolescent idiopathic scoliosis with significant osteopenia"
  - "showed persistent and significantly lower bone mineral density"

**12. Monticone (2 hits).**
- **24682356**: Monticone M, 2014, *Eur Spine J* (23(6):1204-14). "Active self-correction and task-oriented exercises reduce spinal deformity and improve quality of life in subjects with mild adolescent idiopathic scoliosis."
  - "110 patients were randomly assigned"
  - "training in the experimental group led to a significant improvement (decrease in Cobb angle of >5°)"
- **25052210**: Monticone M, 2014, *Eur Spine J* (23(10):2221-2). This is a reply to a letter about the trial above. The record has no abstract.

**13. Schreiber (2 hits; 8 total).**
- **38687741**: Mohamed N, 2024, *PLoS One* (19(4):e0302577). Schreiber S is third author. "Effect of adding Schroth physiotherapeutic scoliosis specific exercises to standard care..."
  - "the Schroth group (n = 63) had significantly larger decreased RMS (-1.2 mm, 95%CI [-1.5,-0.9]mm, p = 0.012)"
  - "124 participants with AIS (age: 10-18, Cobb: 10°-45°, Risser: ≤3)"
- **37371186**: Schreiber S, 2023, *Children (Basel)* (10(6):954). "Schroth Physiotherapeutic Scoliosis-Specific Exercise (PSSE) Trials-Systematic Review of Methods and Recommendations for Future Research."
  - "Eligible studies (n = 7) were conducted in six countries"
  - "Overall, methodological rigor was suboptimal, potentially invalidating evidence synthesis."
  - This is a systematic review, not a trial.

**14. Newton (2 hits; 10 total). Newton PO is last author on the first record.**
- **38251438**: Cahill PJ, 2024, *J Pediatr Orthop* (44(4):e323-e328). "Incidence of Tether Breakage in Anterior Vertebral Body Tethering."
  - "Radiographically identified tether breakage occurred in 75 patients (36%)."
  - "estimated the cumulative rate of expected tether breakage to be 19% at 24 months"
  - The record also gives 50% at 36 months.
- **38517667**: Meyers J, 2024, *Spine Deform* (12(4):1033-1042). "Anterior vertebral body tethering shows clinically comparable shoulder balance outcomes to posterior spinal fusion."
  - "PSF maintained a larger |RSH| imbalance compared to VBT (0.91 cm vs 0.63 cm, p = 0.021)"
  - "the actual numbers (2-3 mm) are unlikely to be clinically meaningful"

**15. Sanders (2 hits; 8 total).**
- **18310704**: Sanders JO, 2008, *JBJS Am* (90(3):540-53). "Predicting scoliosis progression from skeletal maturity: a simplified classification during adolescence."
  - "The correlation of the staging system with the curve acceleration phase was 0.91."
  - "average intraobserver unweighted kappa value was 0.88"
- **26356067**: Sitoula P, 2015, *Spine* (40(13):1006-13). "Prediction of Curve Progression in Idiopathic Scoliosis: Validation of the Sanders Skeletal Maturity Staging System." Sanders is a co-author, not first.
  - "We retrospectively reviewed 1100 consecutive patients with idiopathic scoliosis between 2005 and 2011."
  - "This larger cohort shows a strong predictive correlation between SS and initial Cobb angle"

**16. Asher (2 hits; 3 total).**
- **20796298**: Asher MA, 2010, *Scoliosis* (5:18). "Transverse plane pelvic rotation increase (TPPRI) following rotationally corrective instrumentation of adolescent idiopathic scoliosis double curves."
  - "Seventeen of 21 (81%) consecutive patients with double curves"
  - "Postoperative TPPRI resolved in 5 of the 7 by intermediate follow-up at 12 months."
- **21540773**: Asher MA, 2012, *Spine* (37(1):E51-9). This paper is about neuropathic spine deformity, not AIS.
  - "Survival from subsequent spine surgery was 91% at 5 years, 90% at 10 and 15 years, and 72% at 20 years."

**17. Ogilvie (0 hits). Wynne-Davies alternative (3 total, top 2 reported).**
- **5641594**: Wynne-Davies R, 1968, *JBJS Br* (50(1):24-30). "Familial (idiopathic) scoliosis. A family survey." No abstract in the record.
- **1141279**: Wynne-Davies R, 1975, *JBJS Br* (57(2):138-41). This paper is about infantile idiopathic scoliosis, not AIS.
  - "Approximately 3 per cent of parents and 3 per cent of sibs had the same deformity"

**18. Gorman / PTK7 (0 hits).**

**19. Wang Y single-cell (0 hits).**

**20. PITX1 methylation (1 hit).**
- **29743058**: Shi B, 2018, *BMC Musculoskelet Disord* (19(1):138). "Abnormal PITX1 gene methylation in adolescent idiopathic scoliosis: a pilot study."
  - "The mean methylation level was (3.52 ± 0.96)% in AIS and (1.40 ± 0.81)% in healthy controls (P < 0.0001)."
  - "The PITX1 gene expression was 0.15 ± 0.08 in AIS and 0.80 ± 0.55 in healthy controls"
  - 50 AIS patients and 50 controls.

**21. Polygenic risk score (1 hit, off-topic).**
- **42242778**: Liu D, 2026, *Orthop Surg* (18(7):1414-1425). "Generalized Joint Hypermobility in Adolescent Idiopathic Scoliosis: Greater Curve Flexibility, Larger Thoracic Kyphosis, but Higher Complication Risk." This paper is about joint hypermobility, not polygenic risk.
  - "(17.2% [5/29] vs. 4.7% [5/107], p = 0.036)"

**22. Ouellet / Sanders surgery complications (3 hits; top 2 reported, both off-topic).** The Ouellet author match pulled in unrelated papers, and no AIS surgical complications or morbidity/mortality paper came up.
- **35149686**: Tansley S, 2022, *Nat Commun* (13:843). This is a microglia and pain paper.
- **37872184**: Wallace J, 2023, *Sci Rep*. This is a screen time and ADHD paper.

**23. Dolan / Weinstein (0 hits).**

**24. Chiari / syringomyelia (3 hits; top 2 reported).**
- **31342150**: Noureldine MHA, 2019, *Childs Nerv Syst* (35(10):1853-1862). "Scoliosis in patients with Chiari malformation type I."
  - "scoliosis presents with atypical features such as early onset, left apical or kyphotic curvature"
  - "a magnetic resonance imaging (MRI) is also recommended in IS patients with atypical presentations"
  - No numbers.
- **26162920**: Zhu Z, 2016, *Eur Spine J* (25(2):517-25). "Comparison of the scoliosis curve patterns and MRI syrinx cord characteristics of idiopathic syringomyelia versus Chiari I malformation."
  - "Among the 47 individuals with a single thoracic curve"
  - "curve convexity and the dominant side of deviated syrinx (83.3 % concordance rate, P = .021)"
  - 61 patients with syringomyelia-associated scoliosis.

**25. Kou GWAS (2 hits, both off-topic).**
- **40860544**: Sun J, 2025, *Front Public Health*. This is a nurse-led diabetes education meta-analysis.
- **40883608**: Liu K, 2025, *Cell Res*. This is a stem cell embryo model paper.

## URLs read

- esearch: the 25 `…/esearch.fcgi?db=pubmed&retmode=json&sort=relevance&retmax=3&term=…` URLs as listed, plus alternatives for searches 1, 4 and 17 (Buchan, Troutwine, Wynne-Davies).
- efetch (`db=pubmed&rettype=abstract&retmode=text&id=…`), six batches covering all 34 PMIDs above (including 1141279 and 5641594 from the Wynne-Davies alternative).

The abstract lookup is back. I'm still waiting on the ontology ID lookup before writing.

The ontology ID lookup is still running. I'll write the report when it returns.

All 107 queries returned a result or a definite no-match, except the SSPO check, which the proxy blocked. Every row below is the label exactly as OLS4 returned it. Where a match came through a synonym rather than the label, the table says so. Labels that differ from the query are marked in the notes.

**Not found** (no hit even without exact=true): Hypokyphosis (HP), Shoulder asymmetry (HP), Asymmetry of the shoulders (HP), Paraspinal muscle (UBERON), Anterior vertebral body tethering (NCIT). Also not found exactly, with fallback shown below: Adolescent onset, Low self esteem, CSF-contacting neuron, Nucleus pulposus cell, Intervertebral disc cell, Erector spinae muscle.

**MONDO**

| Query | CURIE | Label as returned |
|---|---|---|
| adolescent idiopathic scoliosis | MONDO:0005488 | adolescent idiopathic scoliosis |
| idiopathic scoliosis | MONDO:0000726 | idiopathic scoliosis |
| scoliosis | MONDO:0005392 | scoliosis |

**HP**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| Scoliosis | HP:0002650 | Scoliosis | |
| Thoracic scoliosis | HP:0002943 | Thoracic scoliosis | |
| Lumbar scoliosis | HP:0004626 | Lumbar scoliosis | |
| Thoracolumbar scoliosis | HP:0002944 | Thoracolumbar scoliosis | |
| Back pain | HP:0003418 | Back pain | |
| Kyphosis | HP:0002808 | Kyphosis | |
| Hypokyphosis | not found | | |
| Abnormality of the rib cage | HP:0001547 | Abnormal rib cage morphology | Matched via exact synonym "Abnormality of the rib cage" |
| Restrictive ventilatory defect | HP:0002091 | Restrictive ventilatory defect | |
| Osteopenia | HP:0000938 | Osteopenia | |
| Reduced bone mineral density | HP:0004349 | Reduced bone mineral density | |
| Multifactorial inheritance | HP:0010982 | Polygenic inheritance | Matched via related synonym "Multifactorial inheritance" |
| Adolescent onset | not found (exact) | Non-exact top hit HP:0003674 "Onset" | Weak match. Other hits were unrelated, so no true HP label for this |
| Juvenile onset | HP:0003621 | Juvenile onset | |
| Progressive | HP:0003676 | Progressive | |
| Lordosis | HP:0003307 | Hyperlordosis | Matched via exact synonym "Lordosis" |
| Shoulder asymmetry | not found | | |
| Asymmetry of the shoulders | not found | | |
| Pectus excavatum | HP:0000767 | Pectus excavatum | |
| Low self esteem | not found (exact) | Non-exact top hit HP:0031469 "Low self-esteem" | Hyphenated label |
| Depression | HP:0000716 | Depression | |
| Decreased body mass index | HP:0045082 | Decreased body mass index | |
| Tall stature | HP:0000098 | Tall stature | |

**GO**

| Query | CURIE | Label as returned |
|---|---|---|
| cilium movement | GO:0003341 | cilium movement |
| cerebrospinal fluid circulation | GO:0090660 | cerebrospinal fluid circulation |
| somitogenesis | GO:0001756 | somitogenesis |
| cartilage development | GO:0051216 | cartilage development |
| endochondral ossification | GO:0001958 | endochondral ossification |
| skeletal system development | GO:0001501 | skeletal system development |
| G protein-coupled receptor signaling pathway | GO:0007186 | G protein-coupled receptor signaling pathway |
| Wnt signaling pathway | GO:0016055 | Wnt signaling pathway |
| extracellular matrix organization | GO:0030198 | extracellular matrix organization |
| motile cilium | GO:0031514 | motile cilium |
| extracellular matrix | GO:0031012 | extracellular matrix |
| nucleus | GO:0005634 | nucleus |
| plasma membrane | GO:0005886 | plasma membrane |
| neuromuscular process controlling posture | GO:0050884 | neuromuscular process controlling posture |
| ossification | GO:0001503 | ossification |
| melatonin receptor activity | GO:0008502 | melatonin receptor activity |

**CL**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| chondrocyte | CL:0000138 | chondrocyte | |
| osteoblast | CL:0000062 | osteoblast | |
| osteoclast | CL:0000092 | osteoclast | |
| skeletal muscle myoblast | CL:0000515 | skeletal muscle myoblast | |
| cerebrospinal fluid-contacting neuron | not found (exact) | Non-exact top hit CL:4042008 "fibrous astrocyte" | Not a match. CL:0005007 "Kolmer-Agduhr neuron" was 3rd of 4 non-exact hits and is a plausible candidate, but it is not what the query returned |
| ependymal cell | CL:0000065 | ependymal cell | |
| mesenchymal stem cell | CL:0000134 | mesenchymal stem cell | |
| fibroblast | CL:0000057 | fibroblast | |
| intervertebral disc cell | not found (exact) | | |
| nucleus pulposus cell | not found (exact) | Non-exact top hit CL:0002564 "nucleus pulposus cell of intervertebral disc" | Use this if a nucleus pulposus cell term is needed |
| interneuron | CL:0000099 | interneuron | |

**UBERON**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| vertebral column | UBERON:0001130 | vertebral column | |
| thoracic vertebral column | UBERON:0006073 | thoracic region of vertebral column | Matched via exact synonym |
| lumbar region of vertebral column | UBERON:0006074 | lumbar region of vertebral column | |
| rib cage | UBERON:0003252 | thoracic rib cage | Matched via exact synonym "rib cage" |
| intervertebral disk | UBERON:0001066 | intervertebral disk | |
| paraspinal muscle | not found | | |
| erector spinae muscle | not found (exact) | Non-exact top hit UBERON:0002462 "erector spinae muscle group" | |
| spinal cord | UBERON:0002240 | spinal cord | |
| lung | UBERON:0002048 | lung | |
| vertebral body | UBERON:0001075 | bony vertebral centrum | Matched via exact synonym "vertebral body" |
| growth plate cartilage | UBERON:0004129 | growth plate cartilage | |
| central canal of spinal cord | UBERON:0002291 | central canal of spinal cord | |
| cerebrospinal fluid | UBERON:0001359 | cerebrospinal fluid | |

**NCIT**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| Brace | NCIT:C86054 | Brace | Synonym "Orthosis" |
| Orthosis | NCIT:C86054 | Brace | Matched via exact synonym |
| Spinal Fusion | NCIT:C157986 | Spinal Fusion | |
| Physical Therapy | NCIT:C15302 | Physical Therapy | |
| Observation (watchful waiting) | NCIT:C15722 | Patient Observation | Best fit. Synonym "Watchful Waiting". Not an exact label. Other exact hits: NCIT:C25598 "Observation Activity" and NCIT:C165873 "Observation Study Epoch" |
| Exercise Therapy | NCIT:C64896 | CAM Exercise Therapy | Matched via exact synonym "Exercise Therapy" |
| Radiography | NCIT:C128940 | Radiographic Examination | Matched via synonym. NCIT:C38101 "X-Ray Imaging" also carries the "Radiography" synonym |
| Magnetic Resonance Imaging | NCIT:C16809 | Magnetic Resonance Imaging | |
| Scoliosis | NCIT:C78603 | Scoliosis | NCIT:C143824 "Scoliosis, CTCAE" also returned |
| Anterior vertebral body tethering | not found | | |
| Tranexamic Acid | NCIT:C47765 | Tranexamic Acid | |

**CHEBI**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| melatonin | CHEBI:16796 | melatonin | |
| calcium | CHEBI:22984 | calcium atom | Matched via exact synonym. CHEBI:29320 "calcium(0)" also returned. Neither is labelled "calcium", so choose deliberately |
| tranexamic acid | CHEBI:48669 | tranexamic acid | |
| vitamin D | CHEBI:27300 | vitamin D | |
| calcidiol | CHEBI:17933 | calcidiol | |
| cholecalciferol | CHEBI:28940 | calciol | Matched via related synonym "cholecalciferol" |

**NCBITaxon**

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | |
| Danio rerio | NCBITaxon:7955 | Danio rerio | |
| Mus musculus | NCBITaxon:10090 | Mus musculus | |
| Gallus gallus | NCBITaxon:9031 | Gallus gallus | |
| Canis lupus familiaris | NCBITaxon:9615 | Canis lupus familiaris | |
| Oryzias latipes | NCBITaxon:8090 | Oryzias latipes | |
| Guppy (Poecilia reticulata) | NCBITaxon:8081 | Poecilia reticulata | Queried by scientific name. "guppy" is an exact synonym |

**HGNC** (OLS4, ontology=hgnc; CURIEs are returned lowercase)

| Query | CURIE | Label as returned | Notes |
|---|---|---|---|
| LBX1 | hgnc:16960 | LBX1 | |
| ADGRG6 | hgnc:13841 | ADGRG6 | |
| PAX1 | hgnc:8615 | PAX1 | |
| BNC2 | hgnc:30988 | BNC2 | |
| CDH13 | hgnc:1753 | CDH13 | |
| SOX6 | hgnc:16421 | SOX6 | |
| SOX9 | hgnc:11204 | SOX9 | |
| FBN1 | hgnc:3603 | FBN1 | |
| FBN2 | hgnc:3604 | FBN2 | |
| PTK7 | hgnc:9618 | PTK7 | |
| MTNR1B | hgnc:7464 | MTNR1B | |
| AJAP1 | hgnc:30801 | AJAP1 | |
| PAX3 | hgnc:8617 | PAX3 | |
| EPHA4 | hgnc:3388 | EPHA4 | |
| SCO-spondin (SSPO) | hgnc:21998 | SSPOP | Pseudogene record ("SCO-spondin, pseudogene"). SSPO is its synonym. The gene record was not confirmed. See below |
| UTS2R | hgnc:4468 | UTS2R | |
| KIF6 | hgnc:21202 | KIF6 | |
| POC5 | hgnc:26658 | POC5 | |
| AKAP2 | hgnc:372 | AKAP2 | |
| TBX6 | hgnc:11605 | TBX6 | |

**Unresolved item:** The SSPO query returned only the pseudogene SSPOP. I tried to confirm against https://rest.genenames.org/fetch/symbol/SSPO, but the proxy refused the connection. That is a permanent refusal, so I did not retry. The SCO-spondin gene ID is therefore unconfirmed. Resolve it in HGNC directly before using hgnc:21998 for it.

**Fetched URLs:** All lookups used https://www.ebi.ac.uk/ols4/api/search with the parameters from your spec (q, ontology, exact=true, rows=3). The fallback queries dropped exact=true. The HGNC lookups used the same endpoint with ontology=hgnc. The one non-OLS request was https://rest.genenames.org/fetch/symbol/SSPO, which failed as described above.

# Adolescent Idiopathic Scoliosis (AIS): Disease Characteristics Report

**Scope and how this report was built.** The target disease is MONDO:0005488 (adolescent idiopathic scoliosis). I confirmed this ID and label in EBI OLS4; the parent terms are MONDO:0000726 (idiopathic scoliosis) and MONDO:0005392 (scoliosis). **AIS has no single causal gene.** It is a complex, polygenic trait. The best-replicated susceptibility genes are **LBX1** (HGNC:16960 (LBX1)), **ADGRG6/GPR126** (HGNC:13841 (ADGRG6)) and a female-specific enhancer locus near **PAX1** (HGNC:8615 (PAX1)). The template's "causal gene: not recorded" is therefore correct.

All PMIDs and quotes come from PubMed records I fetched in this session. Ontology CURIEs come from OLS4 lookups. Where I could not retrieve something, the section says so.

---

## 1. Disease information

**Overview.** AIS is a three-dimensional structural deformity of the spine: a side-to-side curve combined with rotation of the vertebrae. It appears around puberty in otherwise healthy children and has no identifiable cause.
- Weinstein et al. 2008 (Lancet seminar): "AIS affects 1-3% of children in the at-risk population of those aged 10-16 years" (PMID 18456103).
- Cheng et al. 2015 (Nature Reviews Disease Primers): "AIS affects between 1% and 4% of adolescents in the early stages of puberty" (PMID 27188385).
- The usual diagnostic threshold is a Cobb angle of at least 10°.

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0005488 (adolescent idiopathic scoliosis) | Confirmed in OLS4 |
| OMIM | 181800, "Scoliosis, isolated, susceptibility to, 1 (IS1)" | A susceptibility phenotype entry, not a gene entry ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/C2700406); [LOVD](https://databases.lovd.nl/shared/diseases/05821)). AIS is described as MIM 181800 accounting for "∼85% of IS cases" ([PMC3172921](https://pmc.ncbi.nlm.nih.gov/articles/PMC3172921)) |
| Orphanet | ORPHA:3153 | Seen only in a secondary database ([OLIDA](https://olida.ibsquare.be/detail/Disease/3153)); not checked on orpha.net |
| ICD-10 (WHO) | M41.1 "Juvenile idiopathic scoliosis" | Regional subcodes M41.10–M41.19 ([gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/m41-1)). The ICD-10-CM adolescent-specific subcodes and the ICD-11 code were **not retrieved**; check them in the WHO and CMS browsers |
| MeSH | D012600 "Scoliosis" | Tree C05.116.900.800.875 ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D012600)) |
| NCIT | NCIT:C78603 (Scoliosis) | |

**Synonyms:** AIS; adolescent idiopathic scoliosis; idiopathic scoliosis, adolescent; IS1; AIS1; adolescent isolated scoliosis ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/C2700406); [GeneCards](https://www.genecards.org/card/IS1)).

**Source of data:** Aggregated disease-level resources (OMIM, MedGen, Orphanet) plus cohort, genome-wide association (GWAS) and trial literature. No individual electronic health record data was used.

---

## 2. Etiology

### Causal factors
AIS is multifactorial. The evidence points to three contributors, all upstream of an asymmetric growth/biomechanical loop (Section 6):
- many common susceptibility variants;
- a burden of rare variants in extracellular-matrix genes;
- developmental and neuro-musculoskeletal factors.

### Heritability
- **Twin study.** Grauers et al. 2012 studied 64,578 Swedish twins. "The prevalence of scoliosis was 4%," and "38% of the variance in the liability to develop scoliosis is due to additive genetic effects" (PMID 22094388). The remaining 62% was attributed to unique environment. Self-reported proband-wise concordance was 0.17 in identical (MZ) twins and 0.08 in same-sex non-identical (DZ) twins ([PMC3366132](https://pmc.ncbi.nlm.nih.gov/articles/PMC3366132)).
- **Family studies.** Wynne-Davies (1968) documented familial idiopathic scoliosis (PMID 5641594).

### Genetic risk factors: common variants (human GWAS)

| Locus / gene | Lead SNP | Effect | Population | PMID |
|---|---|---|---|---|
| 10q24.31 near **LBX1** | rs11190870 | "combined P = 1.24 × 10(-19); odds ratio (OR) = 1.56" | Japanese females (1,376 cases / 11,297 controls) | 22019779 |
| 6q24.1 **ADGRG6 (GPR126)** | rs6570507 | "P = 2.25 × 10(-10); OR = 1.28"; replication "combined P = 1.27 × 10(-14); OR = 1.27" | Japanese, Han Chinese, European | 23666238 |
| ADGRG6, multi-ethnic meta-analysis | rs6570507 | "6,873 cases and 38,916 controls … combined P = 2.95 × 10-20; odds ratio = 1.22" | Multi-ethnic | 30069010 |
| 20p11.22, enhancer near **PAX1** | rs6137473 | "significant associations with 20p11.22 SNPs for females (P=6.89 × 10(-9)) but not males (P=0.71)"; overall OR = 1.30 | US and Japanese females | 25784220 |
| **BNC2** | — | "8,756 cases and 27,822 controls … combined P was 3.28 × 10-18 (odds ratio = 1.19)" | International | 29549362 |
| **CDH13, ABO, SOX6** (novel loci) | — | First genome-wide meta-analysis: "7956 cases and 88 459 controls from 3 ancestral groups" | Multi-ethnic | 30395268 |
| 1p36.32 near **AJAP1**; 2q36.1 between **PAX3/EPHA4**; others | rs241215; rs13398147 | Four-stage GWAS, 4,317 patients and 6,016 controls | Han Chinese girls | 26394188 |
| 20 loci (14 new) | — | "These loci explain 4.6% of the phenotypic variance of AIS" | Japanese | 31417091 |

The 2018 meta-analysis (PMID 30395268) also reported that pathways for cartilage and connective-tissue development were enriched among associated loci.

### Genetic risk factors: rare variants
- **FBN1 and FBN2.** Buchan et al. 2014 (PMID 24833718) found rare variants in these fibrillin genes in 7.6% of severely affected European-ancestry cases, against 2.4% of in-house controls and 2.3% of Exome Sequencing Project controls (OR ≈ 3.5). The finding replicated in a Han Chinese cohort (P = 0.0376) ([PMC4159151](https://pmc.ncbi.nlm.nih.gov/articles/PMC4159151)).
- **Extracellular-matrix genes as a group.** Haller et al. 2016 (Hum Mol Genet 25(1)) reported "a polygenic burden of rare variants across extracellular matrix genes" ([WUSTL profile](https://profiles.wustl.edu/en/publications/a-polygenic-burden-of-rare-variants-across-extracellular-matrix-g/)). I did not retrieve its PMID.
- **PTK7.** A single idiopathic scoliosis patient carried a variant that disrupts PTK7 function (HGNC:9618 (PTK7)) (PMID 25182715).

### Non-genetic risk factors
- **Sex:** female (Section 9). The female excess grows with curve size.
- **Age and maturity:** being skeletally immature at the start of the growth spurt.
- **Family history** (PMID 22094388).
- **Joint hypermobility:** a 2026 cohort linked generalized joint hypermobility in AIS to greater curve flexibility and a higher rate of surgical complications ("17.2% [5/29] vs. 4.7% [5/107], p = 0.036") (PMID 42242778).
- No toxin, occupational or infectious risk factor is established.

### Protective factors
No validated protective genetic variants or environmental protective exposures were found in retrieved sources. Male sex is effectively protective against large curves.

### Gene–environment interaction
- The twin study attributes about 62% of liability to unique environment (PMID 22094388), but no specific gene–environment interaction has been demonstrated in humans.
- Mouse work points to a **gene × sex-hormone interaction** at PAX1. Deleting the Pax1 enhancers produced a female-biased tail phenotype, which the authors linked to estrogen signaling; reversal with tamoxifen is reported in the summary I retrieved (PMID 38461417).

---

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|---|
| Lateral spinal curvature with vertebral rotation, Cobb ≥10° | HP:0002650 (Scoliosis) | Physical sign | Adolescence, 10–16 y (no "adolescent onset" HPO term found; HP:0003621 (Juvenile onset) is the closest) | Variable; can progress during growth (HP:0003676 (Progressive)) | 100% (defining) | PMID 18456103 |
| Thoracic curve (classically right-convex) | HP:0002943 (Thoracic scoliosis) | Sign | Adolescence | Variable | Most common Lenke curve type; frequency not retrieved | PMID 11507125 |
| Thoracolumbar or lumbar curve | HP:0002944 (Thoracolumbar scoliosis); HP:0004626 (Lumbar scoliosis) | Sign | Adolescence | Variable | Lenke types 5–6 | PMID 11507125 |
| Rib hump / trunk asymmetry | HP:0001547 (Abnormal rib cage morphology) | Sign (detected by forward-bend test) | Adolescence | Proportional to rotation | Common; the screening exam is built on it | PMID 29318283 |
| Shoulder imbalance | No HPO term found | Sign | — | Mild (millimetres to centimetres) | Measured after surgery (0.63–0.91 cm) | PMID 38517667 |
| Flattened thoracic kyphosis (sagittal plane) | No "hypokyphosis" HPO term found | Sign | — | — | Part of the 3D deformity; graded by the Lenke sagittal modifier | PMID 11507125 |
| Chronic back pain in adulthood | HP:0003418 (Back pain) | Symptom | Adult | Mild–moderate | 61% of untreated patients at 50 years vs 35% of controls | PMID 12578488 |
| Restrictive lung function in large thoracic curves | HP:0002091 (Restrictive ventilatory defect) | Functional / laboratory | Adult or severe curves | Related to curve size | Untreated 50-year cohort had more shortness of breath (abstract detail not quoted) | PMID 12578488 |
| Low bone mass | HP:0000938 (Osteopenia); HP:0004349 (Reduced bone mineral density) | Laboratory / imaging | Adolescence | Persistent | Subset of patients | PMIDs 10382248, 11224874 |
| Body-image and psychosocial effects | HP:0031469 (Low self-esteem); HP:0000716 (Depression) | Behavioural | Adolescence | Variable | Not quantified in retrieved sources | — |
| Lower body mass index / slender build | HP:0045082 (Decreased body mass index) | Physical | — | — | Reported in the literature; no PMID retrieved | — |

The Weinstein 50-year natural history study measured outcomes such as concern about body image and shortness of breath. I do not quote those figures because they were not in the abstract text I retrieved.

**Quality of life.**
- Untreated adults "are productive and functional at a high level at 50-year follow-up," but chronic back pain was more common: "Sixty-six (61%) of 109 patients reported chronic back pain compared with 22 (35%) of 62 controls (P =.003)" (PMID 12578488).
- Exercise therapy improved quality of life in mild AIS (PMID 24682356).

---

## 4. Genetic / molecular information

- **Causal genes:** none established. OMIM 181800 (IS1) is a susceptibility entry.
- **Susceptibility genes and HGNC IDs:**
  - HGNC:16960 (LBX1)
  - HGNC:13841 (ADGRG6)
  - HGNC:8615 (PAX1)
  - HGNC:30988 (BNC2)
  - HGNC:1753 (CDH13)
  - HGNC:16421 (SOX6)
  - HGNC:30801 (AJAP1)
  - HGNC:8617 (PAX3)
  - HGNC:3388 (EPHA4)
  - HGNC:3603 (FBN1) and HGNC:3604 (FBN2), rare variants
  - HGNC:9618 (PTK7)
  - HGNC:4468 (UTS2R), the human homolog family of the zebrafish Urp receptor Uts2r3
  - HGNC:7464 (MTNR1B), melatonin receptor; candidate only
- **Variant classes:**
  - Common GWAS variants are mostly **non-coding regulatory** SNPs. Examples are rs11190870 near LBX1 and the PAX1 enhancer SNPs (rs6137473; rs169311 in enhancer PEC7). In zebrafish, the PAX1-locus sequence had "enhancer activity in zebrafish somitic muscle and spinal cord, an activity that is abolished by IS-associated SNPs" (PMID 25784220; [PMC4365504](https://pmc.ncbi.nlm.nih.gov/articles/PMC4365504)). rs6570507 is intronic in ADGRG6 (PMID 23666238).
  - Rare variants are mainly missense changes in FBN1/FBN2 (PMID 24833718).
- **ACMG classification:** not applicable to GWAS risk alleles. ClinVar classifications were not retrieved; LOVD lists IS1 variants mostly as "uncertain significance" ([LOVD](https://databases.lovd.nl/shared/diseases/05821)).
- **Allele frequencies:** the risk alleles are common (minor allele frequency typically above 0.1). Exact gnomAD values were not retrieved.
- **Germline vs somatic:** all reported variants are germline.
- **Functional consequences:**
  - The PAX1 enhancer risk alleles reduce enhancer activity, i.e. a regulatory loss of function (PMIDs 25784220, 38461417).
  - ADGRG6 loss in cartilage causes scoliosis in mice (PMID 25954032).
- **Modifier genes and curve progression:** FBN1/FBN2 rare variants were proposed as predictors of progression or severity (PMID 24833718). A Han Chinese study tested rs11190870 for association with progression (PMID 23096252; [PMC3555620](https://pmc.ncbi.nlm.nih.gov/articles/PMC3555620)).
- **Epigenetics:** a 50-versus-50 case–control pilot found PITX1 hypermethylation in AIS: "(3.52 ± 0.96)% in AIS and (1.40 ± 0.81)% in healthy controls (P < 0.0001)," with lower PITX1 expression (0.15 vs 0.80) (PMID 29743058).
- **Chromosomal abnormalities:** none characteristic. Syndromic or chromosomal causes must be excluded for the diagnosis to be "idiopathic."

---

## 5. Environmental information
- **Environmental or toxic factors:** none established; CTD and toxicology sources yielded no supported exposures.
- **Lifestyle:** no established lifestyle cause. Exercise is used as treatment (Section 12), not as prevention.
- **Infectious agents:** not applicable.
- **Inflammation in a model:** in zebrafish with cilia dysfunction, "Anti-inflammatory drug treatment reduced scoliosis penetrance and severity" (PMID 39388365). This is model-organism evidence only.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain
Each step is labelled with how well it is established.

1. **Polygenic germline risk.** Many common regulatory variants (LBX1, ADGRG6, PAX1 enhancer, BNC2, SOX6, and others) plus a rare-variant burden in extracellular-matrix genes (FBN1/FBN2) are present (PMIDs 22019779, 23666238, 25784220, 30395268, 24833718). This **leads to** subtle changes in development and tissue properties along the spine. *Human genetic evidence.*
2. **Three branches** follow from that risk:
   - **2a. Cartilage and connective tissue.** Reduced ADGRG6 signaling in osteochondroprogenitors **results in** abnormal cartilage, intervertebral disc and ligament/tendon biology (PMIDs 25954032, 34318745). *Mouse evidence.*
   - **2b. Sclerotome and paraspinal tissue.** Reduced activity of PAX1 enhancers in sclerotome/intervertebral disc (Xe1, PEC7) **leads to** abnormal axial patterning that is worse in females, possibly through estrogen (PMIDs 25784220, 38461417). *Zebrafish and mouse evidence.*
   - **2c. Spinal cord and CSF.** Defects in motile cilia, cerebrospinal fluid (CSF) flow, the Reissner fiber or Urp1/2 signaling **lead to** loss of an axial straightening signal from the CSF (PMIDs 27284198, 32386529, 36453722, 34915022). In zebrafish, sensing of the Reissner fiber drives secretion of Urp1/2 peptides, which act on the Uts2r3 receptor in dorsal muscle. Whether LBX1 acts through the neuromuscular route (via spinal-cord interneurons) is **inferred** and not shown in retrieved sources. *Mainly zebrafish evidence.*
3. **Additional abnormalities.** Systemic bone changes (osteopenia, lower osteocyte counts) (PMIDs 10382248, 11224874) and reported melatonin-signaling dysfunction in AIS osteoblasts (PMID 15303021) **may contribute** to a less resistant spinal column. *Human tissue, ex vivo; the causal role is unresolved.*
4. **Growth spurt.** During the adolescent growth spurt, small asymmetries **result in** asymmetric loading of the vertebral growth plates. *Inferred, consistent with the strong link between progression and skeletal maturity (PMID 18310704).*
5. **Vicious cycle.** Asymmetric loading drives asymmetric growth (the Hueter–Volkmann principle). This **leads to** wedging and rotation of vertebrae and discs, so the curve **progresses** fastest at peak growth. *Inferred from clinical and biomechanical literature; no PMID retrieved here.*
6. **Clinical deformity.** The 3D deformity **results in** a rib hump, trunk asymmetry and flattened thoracic kyphosis. Large thoracic curves **lead to** restrictive lung function; long-term changes **lead to** back pain in adulthood (PMID 12578488).
7. **Partial reversibility in a model.** In ptk7 zebrafish, "restoration of cilia motility after the onset of scoliosis blocks spinal curve progression" (PMID 27284198). This suggests the CSF signal is needed continuously, at least in fish.

### Mechanism checklist
- **Molecular pathways:**
  - GO:0007186 (G protein-coupled receptor signaling pathway): ADGRG6, Uts2r3
  - GO:0016055 (Wnt signaling pathway): PTK7 (PMID 25182715)
  - GO:0008502 (melatonin receptor activity) (PMID 15303021)
- **Cellular and developmental processes:**
  - GO:0003341 (cilium movement)
  - GO:0090660 (cerebrospinal fluid circulation)
  - GO:0001756 (somitogenesis)
  - GO:0051216 (cartilage development)
  - GO:0001958 (endochondral ossification)
  - GO:0001501 (skeletal system development)
  - GO:0030198 (extracellular matrix organization)
  - GO:0050884 (neuromuscular process controlling posture)
- **Cell types:**
  - CL:0000138 (chondrocyte)
  - CL:0000062 (osteoblast)
  - CL:0000065 (ependymal cell), the multiciliated cells lining the central canal
  - CL:0005007 (Kolmer-Agduhr neuron): a plausible CSF-contacting neuron term. It was only a non-exact OLS hit, so verify before use.
  - CL:0000515 (skeletal muscle myoblast)
  - CL:0002564 (nucleus pulposus cell of intervertebral disc)
  - CL:0000099 (interneuron)
- **Protein dysfunction:** reduced regulatory output (PAX1 enhancers); loss of GPCR function (ADGRG6); possibly weaker microfibrils (FBN1/FBN2).
- **Immune involvement:** astrogliosis and neuroinflammation in the cilia-mutant zebrafish model (PMID 39388365).
- **Epigenetic changes:** PITX1 methylation (PMID 29743058).
- **Omics:** no single-cell, spatial, proteomic or metabolomic AIS datasets were retrieved in this session. Treat this as a gap, not as evidence of absence.

---

## 7. Anatomical structures affected
- **Primary site:**
  - UBERON:0001130 (vertebral column), especially UBERON:0006073 (thoracic region of vertebral column) and UBERON:0006074 (lumbar region of vertebral column)
  - UBERON:0001075 (bony vertebral centrum)
  - UBERON:0001066 (intervertebral disk)
  - UBERON:0004129 (growth plate cartilage)
- **Secondary sites:**
  - UBERON:0003252 (thoracic rib cage)
  - UBERON:0002048 (lung), in severe thoracic curves
  - UBERON:0002462 (erector spinae muscle group): an inferred involvement of paraspinal muscle. No exact "paraspinal muscle" term was found.
- **Spinal cord and CSF (model evidence):**
  - UBERON:0002240 (spinal cord)
  - UBERON:0002291 (central canal of spinal cord)
  - UBERON:0001359 (cerebrospinal fluid)
- **Body systems:** musculoskeletal (primary); respiratory (secondary); nervous (mechanistic, from models).
- **Subcellular components:**
  - GO:0031514 (motile cilium)
  - GO:0031012 (extracellular matrix): fibrillins
  - GO:0005886 (plasma membrane): ADGRG6
  - GO:0005634 (nucleus): transcription factors LBX1, PAX1, SOX6
- **Laterality:** asymmetric. The typical thoracic curve is right-convex. Atypical features ("early onset, left apical or kyphotic curvature") should prompt MRI for Chiari malformation or syringomyelia (PMID 31342150). In syrinx-related scoliosis, curve convexity matched the side the syrinx deviated toward in 83.3% of cases (PMID 26162920).

---

## 8. Temporal development
- **Onset:** around puberty, ages 10–16 (PMID 18456103), with an insidious, painless onset. Other forms are classed by age: infantile (0–3 years) and juvenile (3–10 years).
- **Progression:**
  - The **critical period** is the adolescent growth spurt.
  - The Sanders skeletal-maturity staging system predicts curve acceleration: "The correlation of the staging system with the curve acceleration phase was 0.91" (PMID 18310704). It was validated in 1,100 patients (PMID 26356067).
  - Progression slows sharply at skeletal maturity. Large curves can continue to progress slowly in adulthood. A widely cited threshold is about 50°; this figure was not retrieved here.
- **Stages and severity bands (conventional):**
  - mild, about 10–25° (observation);
  - moderate, about 25–45° (bracing while still growing);
  - severe, above about 45–50° (surgery considered).

  These cutoffs follow SOSORT/SRS practice (PMID 29435499; Hresko NEJM 2013, PMID 23445094). The Hresko record had no abstract, so exact cutoffs were not quoted from it.
- **Remission:** small curves can stabilize, but true spontaneous regression of a structural curve is uncommon; no figure was retrieved. In zebrafish, restoring cilia motility halts progression (PMID 27284198).
- **Duration:** the deformity lasts for life once established.

---

## 9. Inheritance and population
- **Prevalence:**
  - 0.47–5.2% (Konieczny 2013, PMID 24432052)
  - 1–3% of 10–16-year-olds (PMID 18456103)
  - 1–4% (PMID 27188385)
  - 4% self-reported among Swedish twins (PMID 22094388)

  That corresponds to roughly 470–5,200 per 100,000 adolescents. Incidence per year was not retrieved.
- **Inheritance:**
  - Multifactorial / polygenic: HP:0010982 (Polygenic inheritance).
  - OMIM/CISMeF lists "autosomal dominant vs. multifactorial" ([CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_181800)).
  - Heritability is about 38% (PMID 22094388).
  - Penetrance is incomplete and expressivity variable.
  - Anticipation, germline mosaicism, consanguinity effects and carrier frequency are not applicable or not reported.
- **Sex ratio:** "The female to male ratio rises from 1.4:1 in curves from 10° to 20° up to 7.2:1 in curves >40°" (PMID 24432052). The PAX1 locus is associated only in females (PMID 25784220).
- **Populations:**
  - GWAS loci replicate across East Asian and European-ancestry groups (PMIDs 30395268, 30069010).
  - The LBX1 signal is strongest in East Asians (PMID 22019779).
  - The AJAP1 and PAX3/EPHA4 loci were found in Han Chinese (PMID 26394188).
  - No endemic geographic pattern is established.

---

## 10. Diagnostics
- **Clinical screening exam:** the Adams forward-bend test plus a scoliometer measurement of trunk rotation. The USPSTF evidence review found screening accuracy was "highest (93.8% sensitivity; 99.2% specificity)" when combined approaches were used (PMID 29318283).
- **Imaging:**
  - Standing full-spine posteroanterior and lateral X-rays (NCIT:C128940 (Radiographic Examination)) to measure the Cobb angle. The Risser sign or Sanders stage gives skeletal maturity (PMID 18310704).
  - Lenke classification guides surgical planning: interobserver kappa for curve type 0.92, intraobserver 0.83 (PMID 11507125). Multisurgeon agreement on curve type was 84% (PMID 11679820).
  - MRI (NCIT:C16809 (Magnetic Resonance Imaging)) for atypical curves (left thoracic, early onset, pain, neurological signs) to exclude Chiari I or syringomyelia (PMIDs 31342150, 26162920).
- **Laboratory and biomarkers:** no routine diagnostic laboratory test exists. Research biomarkers include:
  - bone mineral density by DXA (PMIDs 10382248, 11224874);
  - melatonin-signaling assays in osteoblasts (PMID 15303021);
  - PITX1 methylation (PMID 29743058).

  None is validated clinically.
- **Genetic testing:**
  - No clinical genetic test is recommended for typical AIS.
  - Exome sequencing or connective-tissue panels (FBN1, etc.) are reserved for suspected syndromic scoliosis, such as Marfan-like features.
  - GWAS loci explain only about 4.6% of variance (PMID 31417091). RIKEN commentary notes that the first loci explained about 1% ([RIKEN](https://www.riken.jp/en/news_pubs/research_news/pr/2013/20130513_1)), so polygenic prediction is not yet clinically useful.
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated unless syndromic features are present.
- **Diagnostic criteria:** Cobb ≥10° with vertebral rotation, no identifiable cause, onset at age 10 or older.
- **Differential diagnosis:**
  - congenital scoliosis (vertebral malformations);
  - neuromuscular scoliosis;
  - syndromic scoliosis (Marfan, Ehlers–Danlos, neurofibromatosis);
  - syringomyelia or Chiari I (PMID 31342150);
  - Scheuermann kyphosis, a separate sagittal-plane deformity (cf. PMID 37016154);
  - postural (non-structural) curvature;
  - tumour- or pain-related curves.
- **Screening policy:** USPSTF 2018: "current evidence is insufficient to assess the balance of benefits and harms of screening" (an I statement), but there is "adequate evidence that treatment with bracing may slow curvature progression" (PMID 29318284).

---

## 11. Outcome and prognosis
- **Mortality:** AIS is not usually life-threatening. In the 50-year untreated cohort, estimated survival was "approximately 0.55 (95% CI, 0.47-0.63)," a figure the study compared with general-population expectations; patients remained "productive and functional at a high level" (PMID 12578488). Disease-specific mortality is mainly from cardiopulmonary compromise in very large thoracic curves. That last point was not quantified in retrieved sources.
- **Morbidity:**
  - chronic back pain (61% vs 35%, PMID 12578488);
  - cosmetic and psychosocial burden;
  - reduced pulmonary function in large thoracic curves.
- **Complications of treatment:**
  - Vertebral body tethering: tether breakage in 36% of patients radiographically, with an estimated cumulative rate of 19% at 24 months and 50% at 36 months (PMID 38251438).
  - Surgical complications are higher with joint hypermobility (PMID 42242778).
- **Prognostic factors:**
  - skeletal immaturity, measured by Sanders stage or Risser grade (PMIDs 18310704, 26356067);
  - curve magnitude at presentation;
  - female sex;
  - possibly FBN1/FBN2 rare variants (PMID 24833718).

  No validated prognostic biomarker exists.

---

## 12. Treatment

| Modality | NCIT term | Evidence |
|---|---|---|
| Observation with serial X-rays (small curves) | NCIT:C15722 (Patient Observation) | SOSORT 2016 guidelines, "68 recommendations" (PMID 29435499) |
| Physiotherapeutic scoliosis-specific exercise (Schroth, SEAS, active self-correction) | NCIT:C15302 (Physical Therapy); NCIT:C64896 (CAM Exercise Therapy) | Randomized trial of 110 patients: improvement with "decrease in Cobb angle of >5°" (PMID 24682356). Schroth randomized trial of 124 patients (PMID 38687741). A systematic review found "methodological rigor was suboptimal" (PMID 37371186) |
| Bracing (thoraco-lumbo-sacral orthosis) | NCIT:C86054 (Brace) | BrAIST: "the rate of treatment success was 72% after bracing, as compared with 48% after observation"; 75% vs 42% in the randomized cohort; more hours of wear gave higher success (PMID 24047455). Wear above about 13 h/day gave 90–93% success ([NIH](https://www.nih.gov/node/14161)) |
| Posterior spinal fusion with instrumentation (typically curves above ~45–50°) | NCIT:C157986 (Spinal Fusion) | Fusion levels and approach chosen by Lenke type (PMIDs 11507125, 11679820) |
| Anterior vertebral body tethering (growth modulation) | No NCIT term found | FDA Humanitarian Device Exemption (HDE) H190005, approved 16 Aug 2019, for skeletally immature patients with Cobb 30–65° in whom bracing failed or was not tolerated; based on 57 patients ([FDA](https://www.fda.gov/news-events/press-announcements/fda-approves-first-its-kind-device-treat-pediatric-patients-progressive-idiopathic-scoliosis); [HDE database](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfhde/hde.cfm?id=H190005)). Breakage rate as in Section 11 (PMID 38251438). Shoulder balance comparable to fusion (PMID 38517667) |
| Perioperative tranexamic acid | NCIT:C47765 (Tranexamic Acid); CHEBI:48669 (tranexamic acid) | Used to reduce surgical blood loss; no AIS-specific PMID retrieved |

- **Drug treatment:** no disease-modifying drug exists. Calcium and vitamin D supplementation (CHEBI:27300 (vitamin D)) and melatonin (CHEBI:16796 (melatonin)) have been explored given the osteopenia and melatonin hypotheses (PMIDs 10382248, 15303021). Efficacy trials were not retrieved.
- **Pharmacogenomics:** none.
- **Gene, cell, RNA, targeted and immune therapies:** none. Anti-inflammatory treatment reduced scoliosis in a zebrafish model (PMID 39388365), which is preclinical only.
- **Treatment algorithm:**
  - Observe curves below about 20–25°.
  - Brace curves of about 20/25–40/45° in growing children.
  - Consider surgery above about 45–50°.
  - Exercise can be added at any stage (PMID 29435499).
- **Personalized medicine:** maturity-based timing (Sanders stage, PMID 18310704). No genotype-guided therapy exists.
- **Clinical trials:** NCT identifiers were not retrieved in this session.

---

## 13. Prevention
- **Primary prevention:** none is known. No vaccine, prophylaxis or behavioural intervention prevents AIS.
- **Secondary prevention:**
  - School screening (forward-bend test and scoliometer) is practised in some countries.
  - USPSTF rates the evidence as insufficient (I statement): "no direct evidence for a benefit of AIS screening in adolescence on adult health outcomes" (PMIDs 29318284, 29638297).
  - The rationale for early detection is that bracing works during the growth window (PMID 24047455).
- **Tertiary prevention:** bracing and exercise to stop progression to surgical range; surgery to prevent cardiopulmonary decline in large curves.
- **Risk stratification:** skeletal maturity plus curve size (PMIDs 18310704, 26356067). Polygenic risk scores are not clinically useful yet (PMID 31417091).
- **Genetic counselling:** risk to relatives is raised but low. Twin concordance was 0.17 in identical twins (PMID 22094388); infantile-type data cite about 3% in first-degree relatives (PMID 1141279). Prenatal or preimplantation testing is not applicable.

---

## 14. Other species and natural disease
- **Species with relevant data:**
  - NCBITaxon:9606 (Homo sapiens)
  - NCBITaxon:7955 (Danio rerio): spontaneous and genetic idiopathic-like scoliosis is well characterized
  - NCBITaxon:10090 (Mus musculus)
  - NCBITaxon:8081 (Poecilia reticulata) and NCBITaxon:8090 (Oryzias latipes): teleost fish with spinal curvature phenotypes; no AIS-specific PMID retrieved
- **Naturally occurring disease:** curvature in teleost fish is well recognized. OMIA entries for idiopathic scoliosis in companion animals were not retrieved. NCBITaxon:9615 (Canis lupus familiaris) has congenital vertebral malformations but no established AIS equivalent in retrieved sources.
- **Orthologs:** zebrafish *ptk7*, *gpr126/adgrg6*, *uts2r3*, *sspo* and *pax1* have defined roles (PMIDs 25182715, 23666238, 36453722, 32386529, 25784220). NCBI Gene IDs for the orthologs were not retrieved.
- **Comparative biology:** the CSF, Reissner fiber and Urp mechanism is conserved across vertebrates, but quadrupeds lack upright axial loading. This is a key difference from humans and is inferred.
- **Zoonotic or transmission potential:** not applicable.

---

## 15. Model organisms

| Model | Type | Phenotype recapitulation | Limitations | PMID |
|---|---|---|---|---|
| Zebrafish *ptk7* zygotic mutant | Genetic loss of function | "First genetically defined developmental model of IS"; late-onset curves without vertebral malformation. Maternal-zygotic mutants instead model congenital scoliosis | Fish biomechanics differ from humans | 25182715 |
| Zebrafish *ptk7* with motile-cilia rescue | Transgenic rescue | Reintroducing Ptk7 in motile ciliated lineages "prevents scoliosis"; restoring motility after onset halts progression | — | 27284198 |
| Zebrafish *sspo* hypomorph (Reissner fiber) | Missense / hypomorph | Fiber disassembly accompanies curve progression | — | 32386529 |
| Zebrafish *urp1/urp2* and *uts2r3* mutants | Knockout | "adolescent-onset planar curves" in the caudal spine | Curves are planar, without the full 3D rotation | 36453722 |
| Zebrafish *dnah10* | Knockout | "recessive adult-viable scoliosis" | — | 34915022 |
| Zebrafish *rpgrip1l* | Knockout | Scoliosis with "near-total penetrance" and juvenile onset; neuroinflammation; anti-inflammatory drugs reduce it | — | 39388365 |
| Zebrafish *gpr126* knockdown | Morpholino | "delayed ossification of the developing spine" | Transient knockdown | 23666238 |
| Mouse *Adgrg6* conditional knockout (Col2a1-Cre, osteochondroprogenitors) | Conditional knockout | "postnatal onset of scoliosis without malformations of vertebral units," plus pectus excavatum (HP:0000767 (Pectus excavatum)) | Quadruped | 25954032 |
| Mouse *Adgrg6* deleted in cartilage and dense connective tissue | Conditional knockout | Required in cartilaginous and dense connective tissues to maintain spine alignment | — | 34318745 |
| Mouse *Pax1* enhancer knockouts (Xe1, PEC7, Xe1+PEC7) | CRISPR enhancer deletions | Kinky tail, female-biased in the combined knockout (about 60% of females vs 42% of males); points to estrogen | Tail phenotype rather than true spinal scoliosis | 38461417 |

**Resources:** ZFIN (e.g. ZDB-PUB-140904-9 for PMID 25182715), MGI/IMSR, and the Jackson Laboratory GXD record for the Pax1 enhancer work. **Main limitation across models:** none fully reproduces the human combination of upright posture, adolescent onset, female predominance and 3D rotational deformity.

---

## Evidence gaps
- I could not confirm the ICD-11 code, ICD-10-CM adolescent subcodes, or the Orphanet entry on orpha.net (ORPHA:3153 comes from a secondary source).
- I did not retrieve NCT trial identifiers, gnomAD allele frequencies, ClinVar records, single-cell or omics AIS datasets, OMIA entries, or ortholog Gene IDs.
- No PMID was retrieved for the Haller et al. 2016 rare-variant burden paper or for tranexamic-acid use in AIS.
- The HGNC ID for SSPO could not be confirmed: OLS returned only the pseudogene SSPOP (HGNC:21998).

**Web sources used:** [MedGen IS1](https://https.ncbi.nlm.nih.gov/medgen/C2700406) · [LOVD](https://databases.lovd.nl/shared/diseases/05821) · [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_181800) · [MeSH D012600](https://meshb.nlm.nih.gov/record/ui?ui=D012600) · [OLIDA Orphanet 3153](https://olida.ibsquare.be/detail/Disease/3153) · [gesund.bund.de ICD M41.1](https://gesund.bund.de/en/icd-code-suche/m41-1) · [PMC4365504](https://pmc.ncbi.nlm.nih.gov/articles/PMC4365504) · [PMC4159151](https://pmc.ncbi.nlm.nih.gov/articles/PMC4159151) · [PMC3366132](https://pmc.ncbi.nlm.nih.gov/articles/PMC3366132) · [PMC3172921](https://pmc.ncbi.nlm.nih.gov/articles/PMC3172921) · [PMC3555620](https://pmc.ncbi.nlm.nih.gov/articles/PMC3555620) · [WUSTL Haller 2016](https://profiles.wustl.edu/en/publications/a-polygenic-burden-of-rare-variants-across-extracellular-matrix-g/) · [RIKEN](https://www.riken.jp/en/news_pubs/research_news/pr/2013/20130513_1) · [NIH BrAIST release](https://www.nih.gov/node/14161) · [FDA Tether press release](https://www.fda.gov/news-events/press-announcements/fda-approves-first-its-kind-device-treat-pediatric-patients-progressive-idiopathic-scoliosis) · [FDA HDE H190005](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfhde/hde.cfm?id=H190005) · [PubMed 24047455](https://pubmed.ncbi.nlm.nih.gov/24047455/) · [PubMed 25954032](https://pubmed.ncbi.nlm.nih.gov/25954032/) · [PubMed 25182715](https://pubmed.ncbi.nlm.nih.gov/25182715/) · [PMC11005513 (Ushiki 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11005513/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 40 |
| On topic | 25 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC4365504`: "enhancer activity in zebrafish somitic muscle and spinal cord, an activity that is abolished by IS-associated SNPs"
  - The PMC ID service was unreachable, so the quote was not checked

40 of 46 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 105 |
| Resolved | 89 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 81 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0010982` (2 mentions) - the report calls it "Multifactorial inheritance", "Polygenic inheritance"; HP calls it **Polygenic inheritance**, and lists "Multifactorial inheritance" among its other names
- `HP:0003307` (1 mention) - the report calls it "Lordosis"; HP calls it **Hyperlordosis**, and lists "Lordosis" among its other names
- `NCIT:C15722` (2 mentions) - the report calls it "Observation (watchful waiting)", "Patient Observation"; NCIT calls it **Patient Observation**, and lists "Watchful Waiting" among its other names
- `CHEBI:28940` (1 mention) - the report calls it "cholecalciferol"; CHEBI calls it **calciol**, and lists "Cholecalciferol" among its other names
- `NCBITaxon:8081` (2 mentions) - the report calls it "Guppy (Poecilia reticulata)", "Poecilia reticulata"; NCBITaxon calls it **Poecilia reticulata**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001547` - called "Abnormality of the rib cage", "Abnormal rib cage morphology"
- `HP:0010982` - called "Multifactorial inheritance", "Polygenic inheritance"
- `UBERON:0006073` - called "thoracic vertebral column", "thoracic region of vertebral column"
- `UBERON:0003252` - called "rib cage", "thoracic rib cage"
- `UBERON:0001075` - called "vertebral body", "bony vertebral centrum"
- `NCIT:C86054` - called "Brace", "Orthosis"
- `NCIT:C15722` - called "Observation (watchful waiting)", "Patient Observation"
- `NCIT:C128940` - called "Radiography", "Radiographic Examination"
- `NCBITaxon:8081` - called "Guppy (Poecilia reticulata)", "Poecilia reticulata"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:3153` (2 mentions), reported as "Orphanet"

89 of 105 terms resolved to a current term; the rest could not be looked up either way.