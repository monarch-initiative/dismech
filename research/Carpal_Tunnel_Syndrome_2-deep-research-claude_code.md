---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-24T04:18:10.468331'
end_time: '2026-12-24T04:24:39.460454'
duration_seconds: 388.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Carpal Tunnel Syndrome 2
  mondo_id: MONDO:0030883
  category: Mendelian
  causal_genes: COMP
  omim_id: OMIM:619161
  synonyms: CTS2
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 13
  num_turns: 20
  total_cost_usd: 3.19141701
  session_id: 7df82482-c001-4bd2-bee8-c22d45412f19
  stop_reason: end_turn
  tool_calls: 72
  retrieval_calls: 72
  assistant_text_blocks: 7
citation_count: 40
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 37
  not_configured: 7
  not_configured_terms:
  - OMIM:619161
  - DOID:0070467
  - ORPHA:50838
  - MGI:88469
  - OMIA:001315
  - MGI:3758741
  - MGI:5550566
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Carpal Tunnel Syndrome 2
- **MONDO ID:** MONDO:0030883 (if available)
- **Causal gene(s):** COMP
- **OMIM:** OMIM:619161
- **Synonyms:** CTS2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Carpal Tunnel Syndrome 2** covering all of the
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

I'll research Carpal Tunnel Syndrome 2 (MONDO:0030883, COMP gene, OMIM:619161). Let me load search tools and gather sources.

The key paper is Li et al. 2020 Nature Communications (PMID 32686688). Let me fetch detailed content from the primary paper and the OMIM entry.

I have the core clinical and molecular data. Now let me gather supporting details: ClinVar variant records, HPO terms, gene identifiers, epidemiology, and animal/model data.

Good progress. Now let me get the HPO annotations for this disease, mouse model data from MGI, the ClinVar record for the V66E variant, and Orphanet status.

Nearly complete. Now I need verified ontology term IDs (GO, CL, UBERON, NCIT, NCBITaxon) and treatment/mechanism context sources.

I have nearly everything. Two final quick lookups: ICD codes and animal/comparative data.

All research is complete. Here is the comprehensive report.

---

# Disease Research Report: Carpal Tunnel Syndrome 2 (CTS2)

**Scope note:** This report covers **Carpal Tunnel Syndrome 2** — MONDO:0030883 (Carpal tunnel syndrome 2), OMIM #619161 — the autosomal dominant Mendelian form of carpal tunnel syndrome caused by heterozygous mutation in the **COMP** gene (HGNC:2227 (COMP), cartilage oligomeric matrix protein) on chromosome 19p13.11. It is distinct from CTS1 (OMIM 115430, caused by TTR) and from common sporadic/multifactorial carpal tunnel syndrome (MONDO:0007275 (carpal tunnel syndrome)); those are discussed only for context. Nearly all primary evidence for CTS2 derives from a single landmark study of two large Chinese families: Li C, et al. "Mutations in COMP cause familial carpal tunnel syndrome." *Nat Commun* 2020;11:3642. **PMID: 32686688**, DOI [10.1038/s41467-020-17378-z](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371736/) (with an author correction, Nat Commun 11:3931, [PMC7398903](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7398903/) — not reviewed here). Where a claim rests on that single study, I note it; items I could not verify verbatim this session are flagged.

---

## 1. Disease Information

**Overview.** Carpal tunnel syndrome 2 (CTS2) is a rare autosomal dominant, early-onset, bilateral form of carpal tunnel syndrome. Per [OMIM #619161](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619161): *"A number sign (#) is used with this entry because of evidence that carpal tunnel syndrome-2 (CTS2) is caused by heterozygous mutation in the COMP gene (600310) on chromosome 19p13."* The disease *"is characterized by the relatively early onset of symptoms of median nerve compression in the wrist,"* with pain and numbness in the thumb, index, and middle fingers; thickening of other tendons has also been observed (OMIM, citing Li et al. 2020, PMID 32686688). Unlike common CTS (a compressive mononeuropathy of mostly multifactorial origin), CTS2 is a heritable connective-tissue/tendon disorder in which enlarged transverse carpal ligaments and flexor tendons mechanically compress the median nerve ([Li et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371736/)).

**Identifiers** (all verified this session):
- OMIM: **#619161** (phenotype, "molecular basis known"; phenotypic series PS115430 with CTS1) ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619161))
- Mondo: **MONDO:0030883 (Carpal tunnel syndrome 2)**, child of MONDO:0007275 (carpal tunnel syndrome) ([HPO/Mondo annotation API](https://ontology.jax.org/api/network/annotation/OMIM:619161); [MedGen](https://ncbi.nlm.nih.gov/medgen/C5436916))
- MedGen: **C5436916** ([MedGen](https://ncbi.nlm.nih.gov/medgen/C5436916))
- Disease Ontology: **DOID:0070467** — "A carpal tunnel syndrome that has_material_basis_in heterozygous mutation in the COMP gene on chromosome 19p13.11" ([disease-ontology.org](https://disease-ontology.org/term/DOID:0070467); [MGI disease page](https://www.informatics.jax.org/disease/OMIM:619161))
- KEGG DISEASE: **H00798** (familial carpal tunnel syndrome) ([KEGG](https://www.kegg.jp/entry/H00798))
- ICD-10: no CTS2-specific code; carpal tunnel syndrome codes as **G56.0** (ICD-10-CM G56.00/01/02 by laterality) ([gesund.bund.de ICD search](https://gesund.bund.de/en/icd-code-search/g56-0); [health.mil surveillance definition](https://health.mil/Reference-Center/Publications/2015/07/01/Carpal-Tunnel-Syndrome)). I could not verify an ICD-11 code this session.
- MeSH: no CTS2-specific descriptor; carpal tunnel syndrome is **D002349** ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D002349))
- Orphanet: **no CTS2-specific ORPHA entry found.** General carpal tunnel syndrome is ORPHA:50838 per a MedGen cross-reference ([search results](https://ncbi.nlm.nih.gov/medgen/868610)); a dedicated familial-CTS/CTS2 Orphanet page did not surface in searches.

**Synonyms:** CTS2 (the only alternative name OMIM lists). KEGG groups it under "familial carpal tunnel syndrome," described as *"an extremely rare form with bilateral symptom that is frequently associated with inherited systemic disorders"* ([KEGG H00798](https://www.kegg.jp/entry/H00798)).

**Data provenance:** Information is derived from aggregated disease-level resources (OMIM, Mondo/HPO, MGI, ClinVar, KEGG) and from primary individual-level clinical research on two multiplex families (PMID 32686688), not from EHR data.

---

## 2. Etiology

**Disease causal factors.** CTS2 is monogenic: heterozygous missense mutation in *COMP* (HGNC:2227 (COMP); OMIM *600310; chromosome 19p13.11). Li et al. identified *"two mutations in cartilage oligomeric matrix protein (COMP) that segregate with CTS in two large families"* with or without multiple epiphyseal dysplasia (abstract, PMID 32686688). Family 1 (CTS only) carried **c.197T>A, p.Val66Glu (V66E)** in the N-terminal coiled-coil (pentamerization) domain, found by linkage (LOD >6 at 19p12–p13.11) plus sequencing; Family 2 (CTS plus suspected multiple epiphyseal dysplasia, EDM1) carried **c.2152C>T, p.Arg718Trp (R718W)** in the C-terminal globular domain, a recurrent MED-associated mutation, found by whole-exome sequencing ([Li et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371736/); OMIM allelic variants 600310.0019 and 600310.0017 — variant numbers from the OMIM mirror's extracted summary, not verified verbatim).

**Genetic risk factors.** The pathogenic COMP variants above are the sole established risk factor for CTS2 itself. For context, common CTS has a substantial genetic component: familial occurrence is reported in 17–39% of cases, twin-study heritability in women is ~0.46, and SNP heritability 0.16–0.34 across Icelandic/UK/Danish GWAS cohorts ([GWAS meta-analysis, Nat Commun 2022](https://www.nature.com/articles/s41467-022-29133-7.pdf); familial evidence also in PMID [16433699](https://pubmed.ncbi.nlm.nih.gov/16433699)). A 2024 All of Us analysis found adults with a family history of CTS had roughly 3.7–7.6× the odds of CTS (PMID [39155684](https://pubmed.ncbi.nlm.nih.gov/39155684/)). Other Mendelian contributors to the CTS phenotypic series include *TTR* (CTS1, OMIM 115430) and a reported *FBN2*-opathy (PMID [32900841](https://pubmed.ncbi.nlm.nih.gov/32900841/)).

**Environmental risk factors / modifiers.** Within CTS2 families, symptoms were *"exacerbated at night or by overuse or exercise"* (OMIM clinical synopsis; PMID 32686688), implicating mechanical load as a symptom-modifying factor. No formal gene–environment interaction studies exist for CTS2. **Protective factors:** none identified (no retrieved data); no protective variants or exposures are described for CTS2.

---

## 3. Phenotypes

HPO annotations for OMIM:619161, all sourced to PMID 32686688, with annotated frequencies (from the official HPO annotation API, [ontology.jax.org](https://ontology.jax.org/api/network/annotation/OMIM:619161)):

| Phenotype | HPO term | Frequency | Type |
|---|---|---|---|
| Hand paresthesia | HP:0033660 (Hand paresthesia) | 14/14 | symptom |
| Median neuropathy (nerve compression) | HP:0012185 (Constrictive median neuropathy) | 14/14 | clinical sign |
| Positive Phalen test | HP:0033673 (Positive Phalen test) | 14/14 | clinical sign |
| Positive Tinel sign at wrist | HP:0033672 (Positive carpal Tinel sign) | 13/14 | clinical sign |
| Thenar atrophy | HP:0003393 (Thenar muscle atrophy) | 13/14 | physical manifestation |
| Hand pain | HP:0046505 (Hand pain) | 13/14 | symptom |
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | — | inheritance |

Additional phenotypes from the OMIM clinical synopsis and the primary paper (no HPO annotation attached in the official file): reduced two-point discrimination; increased electrophysiologic latency and reduced nerve conduction velocity (OMIM attaches HP:0000762 (Decreased nerve conduction velocity) here; label verified via the HPO term API); reduced mobility of wrists, ankles, thumbs and fifth digits; soft connective-tissue swelling in the carpal tunnel; *"marked enlargement of transverse carpal ligaments and flexor tendons"*; enlarged flexor pollicis longus and Achilles tendons; and, in some severely affected Family 1 members, **atrophic digital ulcers and digital necrosis** ([OMIM #619161 synopsis](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619161); [Li et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371736/)).

**Characteristics.** Onset: young-adult — *"Initial CTS symptoms in most affected family members occurred at 20–30 years of age"* in Family 1 (verbatim, PMID 32686688), versus 30s–50s in Family 2; both earlier than the typical sporadic-CTS onset of 45–64 years. Severity: variable between families — *"Compared with Family 1, the CTS symptoms of Family 2 are less severe"* (verbatim). Progression: progressive, with symptoms worse at night and after overuse; advanced cases develop thenar atrophy and trophic skin changes. Laterality: bilateral. **Quality of life:** no formal QoL instrument data (EQ-5D/SF-36) exist for CTS2; functional impact is implied by pain, paresthesia, hand weakness/atrophy, reduced wrist/thumb mobility, and need for surgery. In general CTS, symptoms substantially impair sleep, hand function and work capacity (e.g., AAFP/AAOS reviews, below).

---

## 4. Genetic / Molecular Information

**Causal gene:** *COMP* — HGNC:2227 (COMP), NCBI Gene 1311, Ensembl ENSG00000105664, OMIM *600310, UniProt P49747; alias thrombospondin-5/THBS5; encodes a noncollagenous extracellular matrix glycoprotein that assembles into **homopentamers**, each subunit containing EGF-like and calcium-binding thrombospondin-like domains ([NCBI Gene 1311](https://www.ncbi.nlm.nih.gov/gene/1311); [GeneCards](https://www.genecards.org/card/COMP); [MGI marker page](https://www.informatics.jax.org/marker/MGI:88469)). Allelic disorders: pseudoachondroplasia (PSACH, OMIM 177170) and multiple epiphyseal dysplasia 1 (EDM1, OMIM 132400) ([OMIM *600310 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/600310); [MedlinePlus COMP](https://medlineplus.gov/genetics/gene/comp)).

**Pathogenic variants:**
- **NM_000095.3(COMP):c.197T>A (p.Val66Glu)**, rs2055205599 — germline heterozygous missense in exon 3, N-terminal coiled-coil domain; CTS2 without skeletal dysplasia (Family 1). Listed in ClinVar (via [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/7275/submitter/3)); UniProt/Swiss-Prot classifies it LP/P ([VAR_085230](https://web.expasy.org/variant_pages/VAR_085230.html)). Absent from human variation databases at discovery (PMID 32686688). Functional class: **assembly-defective/dominant negative** — fails pentamerization, secretion-defective in tenocytes but *"The V66E secretion was as efficient as the wild-type COMP in RCS [chondrocyte] cells"* (verbatim, PMID 32686688).
- **NM_000095.3(COMP):c.2152C>T (p.Arg718Trp)**, rs28936368 — germline heterozygous missense, C-terminal globular domain; CTS2 **with** MED/EDM1 (Family 2); a recurrent MED mutation. ClinVar Variation ID **9198**: submissions pathogenic (Tübingen, 2020) and likely pathogenic for MED1 (Neuberg Centre); aggregate shown as pathogenic/likely pathogenic ([ClinVar VCV000009198](https://https.ncbi.nlm.nih.gov/clinvar/variation/9198); [ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_000095.3%28COMP%29%3Ac.2152C%3ET%20%28p.Arg718Trp%29); [UniProt VAR_066827](https://web.expasy.org/variant_pages/VAR_066827.html)). Reported **absent from gnomAD** ([genebe rs28936368](https://genebe.net/variant/hg38/rs28936368)).

**Functional consequence:** dominant-negative with cell-type-specific secretion defects. Mutant COMP co-assembles with wild type; the authors note *"only 1 out of 32 possible pentamers will be completely normal"* at 1:1 expression, and mutant COMP impaired secretion of co-expressed wild-type COMP (verbatim, PMID 32686688). **Modifier genes, epigenetic mechanisms, chromosomal abnormalities, somatic variation:** none reported for CTS2.

---

## 5. Environmental Information

CTS2 is genetic; no environmental causes, toxins, or infectious agents are implicated. Mechanical load modifies symptoms (overuse/exercise exacerbation; OMIM synopsis, PMID 32686688). For contrast, common CTS risk involves occupational hand use, sex, obesity and comorbidities, and shows 3.8% population prevalence of clinically certain disease (Atroshi et al., JAMA 1999, PMID [10411196](https://pubmed.ncbi.nlm.nih.gov/10411196/)). No CTD gene–environment records for CTS2 were retrieved. **Infectious agents: not applicable.**

---

## 6. Mechanism / Pathophysiology

**Causal chain** (all steps demonstrated in PMID 32686688 unless noted):

1. Heterozygous *COMP* missense mutation (V66E in the pentamerization domain, or R718W in the C-terminal domain) **leads to** defective COMP pentamer assembly (demonstrated for V66E: native PAGE showed monomers; cross-linking showed wild type forming di- to pentamers while V66E remained monomeric) — GO:0051259 (protein complex oligomerization).
2. Misassembled mutant COMP **results in** failed secretion by tendon/ligament cells — *"Both mutations impair the secretion of COMP by tenocytes"* (V66E p=0.00095; R718W p=0.0161), while only R718W also impairs secretion in chondrocytes (*"the mutation associated with MED also perturbs its secretion in chondrocytes"*) — explaining why V66E causes CTS without skeletal dysplasia (*"the p.V66E mutation does not appear to affect cartilage growth"*). CL:0000388 (tendon cell); CL:0000138 (chondrocyte); GO:0009306 (protein secretion).
3. Mutant COMP co-pentamerizes with wild-type COMP, **leading to** a dominant-negative trap of wild-type protein (impaired wild-type secretion at 1:1 ratio).
4. Retained COMP is **trapped in the endoplasmic reticulum** (*"The mutant COMP fails to oligomerize properly and is trapped in the ER"*; KDEL co-localization in patient transverse-carpal-ligament cells; TEM showed distended, fragmented ER) — GO:0005783 (endoplasmic reticulum).
5. ER retention **results in** ER stress and unfolded protein response, PERK-arm activation (BiP, ATF4, CHOP upregulated) — GO:0034976 (response to endoplasmic reticulum stress); GO:0030968 (endoplasmic reticulum unfolded protein response); GO:0036499 (PERK-mediated unfolded protein response). This parallels the well-studied COMPopathy mechanism in pseudoachondroplasia chondrocytes, where retained mutant COMP drives chronic ER stress, CHOP/GADD34 signaling, oxidative stress, inflammation and premature cell death ([Posey et al. reviews/studies: PMC6168010](https://pmc.ncbi.nlm.nih.gov/articles/PMC6168010), [PMC3349870](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349870), [PMC3349877](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349877), [PMC3320758](https://pmc.ncbi.nlm.nih.gov/articles/PMC3320758)).
6. UPR **leads to** tenocyte death (abstract: *"resulting in ER stress-induced unfolded protein response and cell death"*; reduced tenomodulin-positive cells) — GO:0006915 (apoptotic process); GO:0006986 (response to unfolded protein).
7. Loss of secreted COMP plus cell death **results in** disorganized extracellular matrix: small ectopic fibrils containing COMP with type I and (enriched) type III collagen; V66E COMP barely incorporated into collagen-I deposits — GO:0030199 (collagen fibril organization); GO:0030198 (extracellular matrix organization); GO:0031012 (extracellular matrix).
8. Matrix disruption and cell loss **lead to** chronic inflammation, neovascularization, edema, lipomatosis, myofibroblast (α-SMA+) accumulation and **progressive fibrosis** (type III collagen and FSP1 upregulated) of tendons and ligaments (abstract: *"leading to inflammation, progressive fibrosis and cell composition change in tendons/ligaments"*) — CL:0000186 (myofibroblast cell).
9. Fibrotic thickening of the transverse carpal ligament and flexor tendons **results in** reduced space in the carpal tunnel (UBERON:0035038 (carpal tunnel)), which **leads to** chronic compression of the median nerve (UBERON:0001148 (median nerve)) — demonstrated by MRI (thicker TCLs, p=7.9×10⁻⁵ Family 1; increased flexor-tendon/carpal-tunnel area ratio, p≈10⁻⁵–10⁻⁷) and intraoperative findings of soft-tissue swelling *"more severe than what has been found in other sporadic CTS patients."*
10. Median nerve compression **causes** the clinical syndrome: paresthesia, pain, numbness in digits 1–3, slowed conduction, thenar atrophy, and in severe cases trophic ulcers/digital necrosis (inferred standard consequence of chronic median neuropathy, supported by the family phenotype data).

The authors conclude: *"Our studies uncover a previously unrecognized mechanism in CTS pathogenesis"* — i.e., a primary tendon/ligament ECM disorder upstream of nerve compression. Upstream steps (1–5) are cell-autonomous protein-folding/secretion defects; downstream steps (6–10) are tissue-level inflammation→fibrosis→mechanical compression. Additional details reported in a model-extracted (non-verbatim) portion of the paper — fibromodulin downregulation, altered collagen fibril diameters, TGF-β2 culture experiments — are **unverified** here. No disease-specific transcriptomic, proteomic, metabolomic, single-cell or spatial datasets for CTS2 were retrieved.

---

## 7. Anatomical Structures Affected

- **Primary:** carpal tunnel contents and boundaries — transverse carpal ligament/flexor retinaculum (UBERON:0035038 (carpal tunnel); UBERON:0000211 (ligament)), wrist flexor tendons including flexor pollicis longus (UBERON:0000043 (tendon)), at the wrist (UBERON:0004452 (carpal region)); secondarily the compressed **median nerve** (UBERON:0001148 (median nerve)) — peripheral nervous system involvement is a mechanical consequence.
- **Other sites:** enlarged Achilles tendon (UBERON:0003701 (calcaneal tendon)) and reduced ankle mobility; thenar muscles (atrophy); digital skin (ulcers/necrosis in severe cases); in R718W carriers, cartilage/epiphyses (MED features: joint pain, stiffness) (OMIM synopsis; PMID 32686688).
- **Cell level:** tenocytes/ligament fibroblasts (CL:0000388 (tendon cell); CL:0000057 (fibroblast)), myofibroblasts (CL:0000186 (myofibroblast cell)); chondrocytes (CL:0000138 (chondrocyte)) only for the R718W/MED-overlap form.
- **Subcellular:** endoplasmic reticulum (GO:0005783 (endoplasmic reticulum)) — distended/fragmented, retaining mutant COMP; extracellular matrix (GO:0031012 (extracellular matrix)).
- **Lateralization:** bilateral (PMID 32686688; KEGG notes familial CTS is bilateral).

---

## 8. Temporal Development

- **Onset:** young adult; 20–30 years in Family 1 (V66E), 30s–50s in Family 2 (R718W) — markedly earlier than sporadic CTS (typical 45–64) (verbatim and summary, PMID 32686688; OMIM synopsis: *"Age of onset between 20 and 30 years"*). Onset is insidious/chronic.
- **Progression:** progressive. Fluctuating symptom intensity (worse at night, after overuse/exercise) superimposed on gradual structural worsening; advanced disease shows thenar atrophy, fixed reduced mobility of wrists/ankles/digits, and trophic skin changes (OMIM synopsis; PMID 32686688). In the knock-in mouse, histological changes were age-dependent and slow to develop (unverified summary portion of PMID 32686688).
- **Duration/remission:** chronic and lifelong without intervention; no spontaneous remission reported. **Critical periods:** not established; early adulthood (symptom onset) is the implied window for intervention. No formal staging system exists.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance); OMIM; SNOMED CT 263681008 cross-reference in OMIM).
- **Epidemiology:** extremely rare — reported in two large families worldwide (one with 17 affected members used for linkage and 11 TCL-imaged; one with 11 living patients) (PMID 32686688; [KEGG H00798](https://www.kegg.jp/entry/H00798): *"an extremely rare form"*). No prevalence/incidence figures exist. Both reported families are Chinese (Family 1 phenotyping done in a Chinese clinical setting per the paper); no founder effect, consanguinity role, or carrier-frequency data are reported. For context, common CTS affects ~3.8% of adults clinically (2.7% electrodiagnostically confirmed) (PMID [10411196](https://pubmed.ncbi.nlm.nih.gov/10411196/)).
- **Penetrance/expressivity:** penetrance not formally quantified; segregation was assessed only in members past the at-risk age (>20 Family 1, >30 Family 2), and age of onset varies within families — consistent with **age-dependent penetrance and variable expressivity** (severity differs between families and among members; digital necrosis only "in some patients") (PMID 32686688; OMIM synopsis). No anticipation or germline mosaicism reported.
- **Sex ratio:** not reported in the retrieved text.

---

## 10. Diagnostics

- **Clinical examination:** positive Tinel (HP:0033672 (Positive carpal Tinel sign)) and Phalen (HP:0033673 (Positive Phalen test)) maneuvers; reduced two-point discrimination; thenar atrophy (OMIM synopsis).
- **Electrophysiology:** nerve conduction studies/EMG show increased distal latency and reduced conduction velocity of the median nerve (OMIM synopsis: "increased electrophysiologic latency; reduced nerve conduction velocity"; affected members had positive NCS/EMG, PMID 32686688).
- **Imaging:** wrist MRI/ultrasound demonstrating **thickened transverse carpal ligament** and **swollen flexor tendons** with increased flexor-tendon-to-carpal-tunnel area ratio, plus smaller median nerve caliber; enlarged flexor pollicis longus and Achilles tendons support the diagnosis (quantified MRI data in PMID 32686688). Skeletal survey/joint imaging for MED features is warranted in R718W-type cases.
- **Genetic testing:** single-gene *COMP* sequencing or exome/panel testing confirms the diagnosis; CTS2 is a registered condition in the NIH Genetic Testing Registry ([GTR condition C5436916](https://ncbi.nlm.nih.gov/gtr/conditions/C5436916)). CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant to this point-mutation disorder. No omics-based or biomarker diagnostics exist.
- **Differential diagnosis:** sporadic/idiopathic CTS (later onset, often unilateral, no familial segregation); CTS1/TTR (hereditary transthyretin amyloidosis-related CTS, OMIM 115430 — *"onset in the sixth decade"* per OMIM); other hereditary syndromes with CTS (e.g., reported *FBN2*-related CTS, PMID [32900841](https://pubmed.ncbi.nlm.nih.gov/32900841/)); mucopolysaccharidoses and other storage/skeletal disorders in children (contextual). Distinguishing features of CTS2: early-onset bilateral disease, strikingly enlarged TCL/flexor tendons at imaging/surgery, autosomal dominant family history, ± MED skeletal features.
- **Screening:** no population screening. Cascade testing of at-risk relatives in known families is the logical approach (standard genetics practice; no CTS2-specific guideline retrieved).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** no mortality attributable to CTS2 is reported; it is a non-lethal musculoskeletal/peripheral-nerve disorder (no survival data exist).
- **Morbidity:** progressive median neuropathy causing sensory loss, pain, hand weakness and thenar atrophy; severe untreated cases in Family 1 developed digital trophic ulcers and necrosis — a notably severe endpoint compared with sporadic CTS (PMID 32686688; OMIM synopsis). Reduced wrist/ankle/thumb mobility adds functional limitation.
- **Disease course/complications:** intraoperative pathology was *"more severe than what has been found in other sporadic CTS patients"* (verbatim, PMID 32686688), suggesting a higher-burden surgical substrate; formal recurrence and post-operative outcome data were not reported in the retrieved text.
- **Prognostic factors:** genotype is the clearest one — V66E (Family 1) produced earlier-onset, more severe disease than R718W (Family 2). Severity of axonal loss at diagnosis (thenar atrophy) predicts poorer recovery in CTS generally (clinical inference; not formally studied in CTS2). No prognostic biomarkers exist. No QoL outcome measures (EQ-5D/SF-36) have been published for CTS2.

---

## 12. Treatment

No CTS2-specific therapy exists; management follows standard carpal tunnel syndrome care, with the caveat that the underlying tissue is progressively fibrotic.

- **Surgical:** carpal tunnel release (open/mini-open/endoscopic division of the transverse carpal ligament) is the definitive treatment; the probands in both families underwent carpal tunnel release (PMID 32686688). Per the AAOS 2024 clinical practice guideline, mini-open and endoscopic release give similar long-term outcomes, and release can be done under local anesthetic alone ([AAOS 2024 CPG press release](https://aaos.org/aaos-home/newsroom/press-releases/carpal-tunnel-syndrome-aaos-updates-clinical-practice-guideline); [AAFP summary](https://www.aafp.org/afp/2025/0900/practice-guidelines-carpal-tunnel-syndrome)). Post-operative outcomes specific to CTS2 were not reported.
- **Non-surgical/supportive:** night wrist splinting in neutral position (night-only as effective as continuous; NCIT:C157808 (Casts and Splints)); corticosteroid injection (NCIT:C2322 (Corticosteroid)) gives short-term symptom improvement but *"strong evidence suggests corticosteroid injection does not provide long-term improvement"* (AAOS 2024); AAOS 2024 also found no long-term benefit from hydrodissection or PRP ([sources above](https://www.aafp.org/afp/2024/0700/carpal-tunnel-syndrome.pdf)). NSAIDs for symptomatic pain relief (NCIT:C257 (Nonsteroidal Antiinflammatory Drug)); hand/physical therapy (NCIT:C15302 (Physical Therapy)). Activity modification is rational given overuse-exacerbation.
- **Advanced/experimental:** no gene, cell, RNA or targeted therapies exist for CTS2, and no CTS2 trials were found on clinical-trial searches. A mechanistically relevant lead from the allelic COMPopathy PSACH: in MT-COMP mice, **aspirin and resveratrol** reduced intracellular COMP retention, chondrocyte death and inflammation ([PMC6168010](https://pmc.ncbi.nlm.nih.gov/articles/PMC6168010)); whether proteostasis/anti-inflammatory approaches would help COMP-related tendinopathy is untested (my inference, clearly speculative).
- **Pharmacogenomics:** none applicable.

---

## 13. Prevention

- **Primary prevention:** none possible for mutation carriers beyond reproductive options; genetic counseling for autosomal dominant transmission (50% offspring risk) is appropriate, and preimplantation/prenatal testing is technically feasible for a known familial variant (standard practice; no CTS2-specific guideline retrieved).
- **Secondary prevention:** cascade genetic testing and early clinical/electrodiagnostic surveillance of at-risk relatives from early adulthood (onset can begin in the 20s), aiming to decompress the nerve before axonal loss, thenar atrophy, or trophic skin complications develop (inference from the natural history in PMID 32686688).
- **Tertiary prevention:** timely carpal tunnel release to prevent irreversible median nerve damage and digital ulceration/necrosis; splinting and avoidance of symptom-provoking overuse (OMIM synopsis notes overuse exacerbation).
- **Immunization/public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring CTS2/COMP-related carpal tunnel disease is documented in animals. OMIA's dog pseudoachondroplasia-like entries are **not** COMP-linked: Scottish Deerhound osteochondrodysplasia ([OMIA:001315-9615](https://omia.org/OMIA001315/9615/)) has no known causal variant, and the Miniature Poodle form involves *SLC13A1* (search results above). 
- **Orthologs:** mouse *Comp* — MGI:88469, NCBI Gene 12845, chromosome 8 ([MGI marker page](https://www.informatics.jax.org/marker/MGI:88469)); species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus).
- **Comparative biology:** the ER-stress/UPR mechanism of mutant COMP is conserved between human cells and mouse models of the allelic disorders PSACH/MED ([PMC3349870](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349870), [PMC3349877](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349877)). Zoonotic transmission: not applicable.

---

## 15. Model Organisms

- **Disease-specific mouse model:** Li et al. generated a **Comp V65E knock-in mouse** (equivalent to human V66E) and a **Comp knockout**; V65E protein levels were reduced (attributed to partial ER-associated degradation), and long bones of both mutant and null mice were grossly normal — mirroring the absence of skeletal dysplasia in V66E patients (verbatim portion, PMID 32686688). The model-extracted (unverified) portion of the paper reports that knock-in mice recapitulated ER stress, tenocyte death, altered collagen fibrils and age-dependent fibrosis in carpal tunnel tissues, with limitations including slow development of histologic change and limited cage activity; treat these specifics as unverified. Notably, **MGI currently lists no mouse model for CTS2** (*"No mouse models with similarity to the expected human disease phenotype are reported in MGI"*, [MGI DOID:0070467 model tab](https://www.informatics.jax.org/disease/OMIM:619161)) — the published knock-in has not been curated as a CTS2 model.
- **Related COMP models (allelic disorders):** MGI lists Comp^tm1Mbri (MGI:3758741) and Comp^tm2.1Mbri (MGI:5550566) as models of pseudoachondroplasia, and Comp^tm1Mbri for multiple epiphyseal dysplasia; *"Mice homozygous for a targeted null mutation are indistinguishable from controls,"* while a double-point knock-in shows *"short limb dwarfism, osteoarthritis, abnormal chondrocytes, mild myopathy, and abnormal tendon morphology and stiffness"* ([MGI marker MGI:88469](https://www.informatics.jax.org/marker/MGI:88469)). The MT-COMP (D469del) PSACH mouse established the CHOP-dependent ER-stress/necroptosis cascade and the aspirin/resveratrol rescue ([PMC3349877](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349877), [PMC6168010](https://pmc.ncbi.nlm.nih.gov/articles/PMC6168010)).
- **Cellular models:** primary patient transverse-carpal-ligament cells, primary tendon cells, and rat chondrosarcoma (RCS) cells were used to dissect cell-type-specific secretion defects (PMID 32686688).
- **Limitations:** the null mouse shows no phenotype (loss of function alone is insufficient — supporting the dominant-negative mechanism); knock-in tissue phenotypes develop slowly; small human sample sizes (histology/immuno-TEM from three patients, two controls; verbatim, PMID 32686688).

---

## Key Sources

- Li C, et al. *Mutations in COMP cause familial carpal tunnel syndrome.* Nat Commun 2020;11:3642. PMID 32686688 — [PMC7371736](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371736/); [correction PMC7398903](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7398903/)
- [OMIM #619161 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619161) · [OMIM *600310 COMP (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/600310) · [MedGen C5436916](https://ncbi.nlm.nih.gov/medgen/C5436916) · [GTR condition](https://ncbi.nlm.nih.gov/gtr/conditions/C5436916) · [DOID:0070467](https://disease-ontology.org/term/DOID:0070467) · [KEGG H00798](https://www.kegg.jp/entry/H00798)
- [HPO annotations, ontology.jax.org API](https://ontology.jax.org/api/network/annotation/OMIM:619161) · [MGI disease page](https://www.informatics.jax.org/disease/OMIM:619161) · [MGI Comp marker](https://www.informatics.jax.org/marker/MGI:88469) · [NCBI Gene 1311](https://www.ncbi.nlm.nih.gov/gene/1311) · [GeneCards COMP](https://www.genecards.org/card/COMP) · [MedlinePlus COMP](https://medlineplus.gov/genetics/gene/comp)
- ClinVar/variants: [VCV000009198 (R718W)](https://https.ncbi.nlm.nih.gov/clinvar/variation/9198) · [ClinVar Miner R718W](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_000095.3%28COMP%29%3Ac.2152C%3ET%20%28p.Arg718Trp%29) · [ClinVar Miner CTS variants (V66E)](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/7275/submitter/3) · [UniProt VAR_085230](https://web.expasy.org/variant_pages/VAR_085230.html) · [UniProt VAR_066827](https://web.expasy.org/variant_pages/VAR_066827.html) · [genebe rs28936368](https://genebe.net/variant/hg38/rs28936368)
- Epidemiology/genetics of CTS: [Atroshi 1999, PMID 10411196](https://pubmed.ncbi.nlm.nih.gov/10411196/) · [CTS GWAS meta-analysis, Nat Commun 2022](https://www.nature.com/articles/s41467-022-29133-7.pdf) · [PMID 16433699](https://pubmed.ncbi.nlm.nih.gov/16433699) · [PMID 39155684](https://pubmed.ncbi.nlm.nih.gov/39155684/) · [FBN2, PMID 32900841](https://pubmed.ncbi.nlm.nih.gov/32900841/)
- Treatment: [AAOS 2024 CPG press release](https://aaos.org/aaos-home/newsroom/press-releases/carpal-tunnel-syndrome-aaos-updates-clinical-practice-guideline) · [AAFP guideline summary 2025](https://www.aafp.org/afp/2025/0900/practice-guidelines-carpal-tunnel-syndrome) · [AAFP CTS review 2024](https://www.aafp.org/afp/2024/0700/carpal-tunnel-syndrome.pdf) · [PMID 19474449](https://pubmed.ncbi.nlm.nih.gov/19474449/)
- COMPopathy mechanism: [PMC6168010](https://pmc.ncbi.nlm.nih.gov/articles/PMC6168010) · [PMC3349870](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349870) · [PMC3349877](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349877) · [PMC3320758](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3320758/) · [Posey 2018 review (PDF)](https://med.uth.edu/pediatrics/wp-content/uploads/sites/63/2017/07/Cartilage-oligomeric-matrix-protein-COMPopathies-and-beyond-2018.pdf)
- Codes: [ICD-10 G56.0](https://gesund.bund.de/en/icd-code-search/g56-0) · [MeSH D002349](https://meshb.nlm.nih.gov/record/ui?ui=D002349) · Animal data: [OMIA:001315-9615](https://omia.org/OMIA001315/9615/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 7 |
| Terms whose name was checked | 37 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619161` (10 mentions)
- `DOID:0070467` (6 mentions)
- `ORPHA:50838` (1 mention)
- `MGI:88469` (7 mentions)
- `OMIA:001315` (2 mentions)
- `MGI:3758741` (1 mention)
- `MGI:5550566` (1 mention)

37 of 45 terms resolved to a current term; the rest could not be looked up either way.