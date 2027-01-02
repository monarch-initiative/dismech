---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:01:21.482386'
end_time: '2026-12-24T13:07:20.206681'
duration_seconds: 358.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Yuksel-Vogel-Bauer Syndrome
  mondo_id: MONDO:0958205
  category: Mendelian
  causal_genes: DLG5
  omim_id: OMIM:620703
  synonyms: YUVOB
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
  web_search_requests: 6
  num_turns: 13
  total_cost_usd: 1.126811045
  session_id: 32ca948a-d141-4a4e-8665-6653ed52fe43
  stop_reason: end_turn
  tool_calls: 20
  retrieval_calls: 20
  assistant_text_blocks: 6
citation_count: 13
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 7
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 1
  not_configured_terms:
  - NC_000010.11:77
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Yuksel-Vogel-Bauer Syndrome
- **MONDO ID:** MONDO:0958205 (if available)
- **Causal gene(s):** DLG5
- **OMIM:** OMIM:620703
- **Synonyms:** YUVOB
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Yuksel-Vogel-Bauer Syndrome** covering all of the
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

I'll research this disease. Let me start by retrieving sources on Yuksel-Vogel-Bauer Syndrome and the DLG5 gene.

Let me retrieve the primary literature. I'll fetch the key papers in parallel.

The PMC page is CAPTCHA-blocked. Let me try Europe PMC and get the Marquez paper PMID.

I have full citations. Let me get the Marquez full text via the EBI REST API (not blocked) and OMIM/KEGG details.

I have rich data from the key paper. Let me verify a few identifiers (HGNC, mouse model, population frequency) before writing.

I now have strong primary-source coverage. I'll write the report from what I retrieved, flagging gaps honestly. This is an ultra-rare, recently-described disorder, so several template sections have little or no published data.

---

# Research Report: Yuksel-Vogel-Bauer Syndrome (YUVOB)

**Interpretation note:** This report covers the Mendelian disorder indexed as `MONDO:0958205`, OMIM 620703, caused by variants in **DLG5** (discs large MAGUK scaffold protein 5; `HGNC:2904`). I confirmed via NCBI MedGen (C5882751) that OMIM 620703 / MONDO:0958205 is the DLG5-associated "Yuksel-Vogel-Bauer syndrome" and not a similarly named entry for another gene. Because this is an ultra-rare condition described in only a handful of families since 2019, the literature is thin: the two defining clinical papers are Yuksel et al. (Clin Genet 2019, PMID 30791088) and Marquez et al. (J Med Genet 2021, PMID 32631816; PMC7785698), supported mechanistically by the mouse-knockout study of Nechiporuk et al. (Dev Cell 2007, PMC2023971). Many template sections (treatment, prognosis quantitation, epidemiology, prevention, veterinary disease) have **no published disease-specific data**, and I say so in those sections rather than inventing content.

A caution on sourcing: NCBI PubMed Central's web interface was CAPTCHA-blocked and KEGG/GeneCards were refused by the proxy during this session. The Marquez full text was retrieved instead via the Europe PMC REST full-text XML service (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7785698/fullTextXML`), and verbatim quotation from it was limited to short fragments by the retrieving agent. Where I give a near-quote I mark it; otherwise content is paraphrased from that retrieval.

---

## 1. Disease Information

**Overview.** Yuksel-Vogel-Bauer syndrome is a rare multisystem congenital disorder caused by variants in **DLG5**. Per the OMIM-derived MedGen description, it is "a multisystemic disorder characterized by variable congenital defects" involving the brain, kidney, heart, and/or skeletal system (NCBI MedGen C5882751, citing OMIM 620703; Yuksel et al. 2019, PMID 30791088; Marquez et al. 2021, PMID 32631816). Reported features include hydrocephalus (communicating or obstructive), global developmental delay, cleft lip/palate, cystic renal dysplasia or renal tubular salt wasting, cardiac septal defects, and broad hands/feet. The phenotype is notable for being **tissue-specific and highly variable between individuals** — different patients present with largely non-overlapping organ involvement (Marquez et al. 2021, PMID 32631816).

**Key identifiers.**
- OMIM: 620703 (disease); 604090 (DLG5 gene)
- MONDO: `MONDO:0958205`
- MedGen: UID 1847314; UMLS CUI C5882751
- Orphanet: not found in retrieved sources (not shown on MedGen)
- ICD-10 / ICD-11 / MeSH: no dedicated code retrieved (none shown on MedGen; this is expected for an ultra-rare 2019-described entity)

**Synonyms / alternative names.** YUVOB (abbreviation); "Yuksel-Vogel-Bauser syndrome" appears as a spelling variant in MedGen. DLG5 gene aliases: PDLG, P-DLG5, LP-DLG, YUVOB (NCBI Gene 9231).

**Source of information.** The knowledge base derives from **individual patient reports aggregated across case reports/series** (five individuals from four families in Marquez et al.; one additional child in Yuksel et al.), plus disease-level ontology/database curation (OMIM, MedGen, MONDO). It is not from EHR-scale or registry data — no registry exists for this condition in the retrieved literature.

Ontology terms: `MONDO:0958205` (Yuksel-Vogel-Bauer syndrome); `HGNC:2904` (DLG5).

---

## 2. Etiology

**Primary cause — genetic.** The disorder is **monogenic**, caused by pathogenic variants in DLG5 (10q22.3). No environmental, infectious, or acquired cause is implicated (Yuksel et al. 2019, PMID 30791088; Marquez et al. 2021, PMID 32631816).

**Genetic risk factors / causal variants.** All reported cases are attributable to DLG5 variants themselves (see §4). Across the Marquez cohort the variants arose with "different alleles and modes of inheritance with de novo, heterozygous, homozygous and compound heterozygous variants" (Marquez et al. 2021, PMID 32631816). No susceptibility loci or modifier genes are established for the Mendelian disease. (Separately and distinctly, common DLG5 haplotypes have historically been studied as susceptibility factors for inflammatory bowel disease — this is a different, non-Mendelian association and is not part of YUVOB.)

**Environmental risk factors / protective factors / gene–environment interactions.** **No data.** No environmental risk factors, protective factors, lifestyle factors, or gene–environment interactions have been reported for this disorder in the retrieved literature. These are not expected to be relevant for a fully penetrant congenital Mendelian condition, but no study has addressed them.

---

## 3. Phenotypes

Phenotypes below are compiled from the four Marquez families (PMID 32631816) and the Yuksel index case (PMID 30791088). **Frequencies are not meaningfully quantifiable** given ≤6 reported individuals; I give observed counts instead. The MedGen/HPO feature list uses MedGen concept IDs, not HP IDs; the HP CURIEs were **not retrieved in this session**, so I give labels only and mark HP IDs as not looked up.

**Renal / genitourinary** (the most consistent domain)
- Multicystic dysplastic kidneys / cystic renal dysplasia — bilateral in Family I fetus; "highly cystic" kidneys in the proband with loss of cilia (Marquez, PMID 32631816); renal dysplasia in Yuksel case (PMID 30791088). Type: physical/structural anomaly + imaging. HP label: *Multicystic kidney dysplasia* (HP ID not retrieved).
- Ureteropelvic junction (UPJ) obstruction, hydronephrosis — Family II father and son (Marquez). HP label: *Hydronephrosis* (ID not retrieved).
- Steroid-resistant nephrotic syndrome (SRNS) — Family III proband: onset age 7, proteinuria 7.5 g/day, serum albumin 20 g/L, progression to stage 3 CKD (Marquez). Type: laboratory abnormality + clinical syndrome. HP label: *Steroid-resistant nephrotic syndrome* (ID not retrieved).
- Renal tubular leak / salt wasting requiring supplementation — Family IV (Marquez); captured in MedGen as *Renal salt wasting*. Type: laboratory abnormality.
- Renal cortical hyperechogenicity (MedGen feature).

**Nervous system**
- Communicating hydrocephalus — Family IV (Marquez). Obstructive hydrocephalus — Yuksel index case (PMID 30791088). Mildly dilated cerebral ventricles — Family III (attributed in part to a hypertensive crisis). Type: structural/imaging. HP labels: *Communicating hydrocephalus*, *Obstructive hydrocephalus* (IDs not retrieved).
- Global developmental delay / failure to reach milestones — Family IV (Marquez).
- Intermittent dystonia — Family IV (Marquez). HP label: *Dystonia* (ID not retrieved).

**Cardiovascular**
- Membranous ventricular septal defect with overriding aorta — Family I fetus (Marquez). Atrial septal defect — Yuksel index case (PMID 30791088). HP labels: *Ventricular septal defect*, *Atrial septal defect* (IDs not retrieved). Note: Family IV echocardiogram was normal, underscoring variability.

**Craniofacial**
- Cleft lip and palate — Family IV (Marquez); Yuksel index case (PMID 30791088). Coarse facial features — Family IV. Narrow high-arched palate, mild dysmorphism — Family II son. HP labels: *Cleft lip*, *Cleft palate*, *Coarse facial features* (IDs not retrieved).

**Limb / skeletal**
- Bilateral ectrodactyly ("cleft hand") and bilateral clubfeet — Family I fetus (Marquez). Broad/spade-like hands and feet, hand contractures, short trunk/chest — Family IV. Widened gap between hallux and second toe — Family II son. HP labels: *Split hand*, *Talipes equinovarus*, *Broad foot*, *Hand joint contracture* (IDs not retrieved).

**Prenatal / other**
- Oligohydramnios (Family I fetus); hydroceles, naevus pigmentosus (Family II).

**Phenotype characteristics.** Onset is **congenital/prenatal** (several diagnosed antenatally or as fetuses); SRNS in Family III was later-onset childhood (age 7). Severity ranges from early fetal demise/termination with severe multi-organ anomalies to milder isolated urological findings (Family II). Progression: structural anomalies are static, but renal disease can be progressive (Family III → stage 3 CKD) (Marquez, PMID 32631816). The hallmark is **variable expressivity with tissue-specific, often non-overlapping involvement**.

**Quality-of-life impact.** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist. Impact is inferable from severity (developmental delay, CKD, structural defects) but has not been measured.

---

## 4. Genetic / Molecular Information

**Causal gene.** DLG5 — discs large MAGUK scaffold protein 5 (`HGNC:2904`; NCBI Gene 9231; Ensembl ENSG00000151208; UniProt Q8TDM6, 1,919 aa canonical; OMIM 604090). Cytogenetic location 10q22.3; GRCh38 NC_000010.11:77,790,791–77,940,736, minus strand (NCBI Gene 9231; Human Protein Atlas ENSG00000151208; UniProt Q8TDM6).

**Pathogenic variants reported** (transcript NM_004747.3 per Marquez; PMID 32631816):

| Family / case | Variant (cDNA) | Protein | Zygosity / inheritance | Type |
|---|---|---|---|---|
| Family I | c.745C>T | p.Arg249Trp | heterozygous, *de novo* (proposed dominant-negative) | missense |
| Family II | c.4526_4527delinsTT | p.Gln1509Leu | heterozygous, paternally inherited (proposed hypomorph) | missense/delins |
| Family III | c.497G>A; c.3214C>T | p.Arg166His; p.Arg1072Cys | compound heterozygous (each from a healthy parent) | missense |
| Family IV | c.2461C>T | p.Arg821Ter | homozygous (asymptomatic carrier parents) | nonsense |
| Yuksel 2019 case | c.3081_3106del (26 bp) | p.Arg1027fs (p.Arg1027Argfs*10) | homozygous (heterozygous carrier parents) | frameshift |

(Marquez et al. 2021, PMID 32631816; Yuksel et al. 2019, PMID 30791088.) The Yuksel frameshift lies in an alternatively spliced exon (title of PMID 30791088).

**Variant classification / allele frequency.** Marquez reported variants as novel and absent (or absent as homozygotes) from gnomAD, with high CADD scores (e.g., p.Arg249Trp CADD 27; p.Arg1072Cys CADD 29.9) (PMID 32631816). Formal ACMG/AMP classifications and ClinVar accessions were **not retrieved** in this session; I did not reach ClinVar/VarSome directly.

**Functional consequences.** Mixed and allele-dependent. Xenopus rescue assays (see §6) indicated: p.Arg821Ter (nonsense) = loss of function; p.Arg249Trp behaved as a **dominant-negative** (it failed to rescue and exacerbated/phenocopied the defect when injected into wildtype embryos); p.Gln1509Leu behaved as a partial **hypomorph** (only variant that partially rescued); p.Arg166His and p.Arg1072Cys failed to rescue (Marquez, PMID 32631816). The authors concluded inheritance "appears to be variably inherited," spanning recessive (Families III, IV; Yuksel case) and dominant (Family I de novo) mechanisms.

**Somatic vs germline.** All reported variants are **germline**. No somatic/cancer association for this disease.

**Modifier genes / epigenetics / chromosomal abnormalities.** **No data.** No modifier genes, methylation/histone findings, or large chromosomal rearrangements are reported for YUVOB. All cases are single-nucleotide/small indel variants, not structural.

Ontology terms: `HGNC:2904` (DLG5).

---

## 5. Environmental Information

**No data / not applicable.** No environmental, occupational, lifestyle, toxic, or infectious contributors are reported or expected for this fully genetic congenital disorder (Yuksel et al. 2019, PMID 30791088; Marquez et al. 2021, PMID 32631816).

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A germline DLG5 variant (null, hypomorphic, or dominant-negative) **reduces or alters DLG5 scaffold function** in epithelial/ciliated cells. *(demonstrated: loss-of-function and dominant-negative effects shown by Xenopus rescue assays; Marquez, PMID 32631816)*
2. This **leads to** failure of DLG5 to maintain cell–cell junctions and apical–basal/planar polarity — DLG5 normally scaffolds β-catenin with the vinexin–vinculin complex at junctions and helps deliver cadherin–catenin adhesion complexes to the membrane. *(demonstrated in mouse: "loss of Dlg5 in vivo leads to disruption of adherens junctions and epithelial cell polarity"; Nechiporuk et al. 2007, PMC2023971)*
3. Loss of polarity **results in** defective ciliogenesis — reduced/lost primary and motile cilia. In Xenopus, knockdown caused loss of cilia in pronephric tubules, epidermal multiciliated cells (clustered below the surface, failing apical migration), and other tissues; the human proband's cystic kidney showed markedly reduced cilia (acetylated-tubulin/ARL13b) while airway cilia appeared intact. *(demonstrated; Marquez, PMID 32631816)*
4. Branch — **ciliary signaling dysfunction:** DLG5 localizes at the base of cilia and modulates Sonic hedgehog (Shh) signaling via Smoothened; loss **results in** altered Shh readouts — reduced *foxf1* (pronephros), reduced *ptch1* (brain), and ectopic/expanded Pax6 in the ventricular floor (Marquez, PMID 32631816). DLG5 also participates in Hippo and TGF-β signaling (Introduction, PMID 32631816).
5. Branch — **tissue-specific epithelial tube maintenance failure:**
   - Kidney: polarity/cilia loss **leads to** failure to maintain collecting-duct/tubular epithelium → cystic dysplasia, and in some genotypes glomerular/podocyte dysfunction → SRNS, or tubular salt wasting. *(mouse mechanism demonstrated by Nechiporuk 2007; human correlation; PMID 32631816)*
   - Brain: polarity loss in neural progenitors / ventricular lining **leads to** failure of aqueductal/midline structure maintenance → hydrocephalus (communicating in Xenopus/Family IV; obstructive in Yuksel case). *(mouse + Xenopus demonstrated; PMID 32631816, PMC2023971)*
   - Heart, limb, craniofacial: DLG5 expression in these tissues (heart, neural tube) and ciliary/Shh roles **are inferred** to underlie septal defects, ectrodactyly/clubfeet, and clefting — no direct mechanistic experiment was performed for these organs. *(inferred; PMID 32631816)*
6. The net result is the variable, tissue-specific multi-organ congenital phenotype of YUVOB.

### Checklist detail
- **Molecular pathways:** Sonic hedgehog (Shh)/Smoothened; Hippo; TGF-β; cadherin/β-catenin junctional signaling (Marquez, PMID 32631816). Wnt/PCP terms were **not** used in the retrieved text; β-catenin appears only as a junctional partner.
- **Cellular processes:** establishment/maintenance of epithelial apical–basal cell polarity; ciliogenesis and apical docking of basal bodies; adherens-junction assembly; epithelial tube maintenance (PMID 32631816; PMC2023971).
- **Protein dysfunction:** DLG5 is a MAGUK-family multidomain scaffold with CARD, DUF, coiled-coil, PDZ, SH3, and GUK domains (Figure 3A, PMID 32631816). Variants cause loss of function, dominant-negative, or hypomorphic effects.
- **Immune / metabolic / oxidative mechanisms:** no disease-specific data (not implicated).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial/CRISPR screens):** no omics datasets for this disease were retrieved. Functional data are limited to in situ expression (WISH) and candidate-gene readouts in Xenopus, plus F0 CRISPR knockdown of *dlg5* (PMID 32631816).

GO-process concepts implicated (labels; GO IDs **not retrieved** this session): establishment of cell polarity, cilium assembly, smoothened signaling pathway, adherens junction organization. Cellular-component concepts: ciliary basal body, cell–cell junction. Cell-type concepts: kidney tubule epithelial cell, multiciliated cell, neural progenitor. (CL/GO/UBERON CURIEs not looked up — labels only.)

---

## 7. Anatomical Structures Affected

- **Primary organs:** kidney (cystic dysplasia, tubules, glomerulus/podocyte in SRNS), brain/ventricular system (cerebral aqueduct, foramen of Monro analog, lateral ventricles → hydrocephalus), heart (septa, outflow tract), and skeletal/limb structures (hands, feet). Craniofacial structures (lip, palate) (Marquez, PMID 32631816; Yuksel, PMID 30791088).
- **Body systems:** genitourinary, central nervous, cardiovascular, musculoskeletal, craniofacial.
- **Tissue / cell level:** polarized **epithelia** — renal tubular/collecting-duct epithelial cells, neural progenitor/ventricular-lining cells, and **ciliated cells** (primary-cilium-bearing tubular cells and motile multiciliated cells). The proband's kidney showed loss of ciliated cells; airway epithelium was spared (PMID 32631816). Mouse data localize the defect to collecting-duct epithelium and neural progenitors (PMC2023971).
- **Subcellular level:** apical membrane / cell–cell junctions (adherens junctions), ciliary basal body and primary/motile cilium. (GO cellular-component CURIEs not retrieved.)
- **Localization / lateralization:** renal involvement is frequently **bilateral** (bilateral multicystic kidneys, bilateral UPJ obstruction, bilateral ectrodactyly/clubfeet in Family I) (PMID 32631816).

UBERON concept labels implicated (IDs **not retrieved**): kidney, renal tubule, cerebral aqueduct, lateral ventricle, cardiac septum, upper/lower limb autopod, secondary palate.

---

## 8. Temporal Development

- **Onset:** congenital / prenatal in most reported cases (fetal diagnosis in Family I; antenatal detection in Family IV), with one childhood-onset renal presentation (SRNS at age 7, Family III) (Marquez, PMID 32631816). Pattern: congenital-structural (static) for anomalies; the renal disease can be insidious/progressive.
- **Progression:** structural anomalies are fixed from birth; renal functional disease may progress (Family III to stage 3 CKD) (PMID 32631816). No formal staging system exists.
- **Disease course:** variable; ranges from lethal fetal presentations to chronic lifelong disability. No remission patterns or defined "critical windows" reported beyond the obvious embryonic developmental window in which the congenital anomalies form.

---

## 9. Inheritance and Population

- **Epidemiology:** **No prevalence or incidence data.** Fewer than ~10 individuals are reported worldwide (4 families in Marquez + 1 Yuksel case). No registry, Orphanet prevalence, or GBD figure was retrieved.
- **Inheritance pattern:** **variable** — autosomal recessive (homozygous Family IV and the Yuksel case, both with asymptomatic/heterozygous carrier parents; compound-heterozygous Family III) and autosomal dominant (de novo heterozygous Family I, dominant-negative) are both described (Marquez, PMID 32631816; Yuksel, PMID 30791088). Note PanelApp Australia lists the gene as biallelic/Green, while Genomics England's renal-ciliopathy panel lists both monoallelic and biallelic — curation sources differ, consistent with the mixed inheritance in the literature.
- **Penetrance / expressivity:** highly **variable expressivity** with tissue-specific, often non-overlapping organ involvement; some heterozygous carriers (e.g., Family II/III parents) were unaffected, implying incomplete penetrance for some alleles. Mouse *Dlg5⁻/⁻* shows "fully penetrant but variably severe" hydrocephalus and renal cysts (PMID 32631816; PMC2023971).
- **Anticipation / mosaicism / founder effects / consanguinity / carrier frequency:** no anticipation (not a repeat disorder). No germline mosaicism, founder effect, or carrier-frequency data retrieved. Homozygosity in recessive cases is consistent with possible consanguinity but was not explicitly quantified in the retrieved text.
- **Demographics (sex, ethnicity, geography):** too few cases to establish sex ratio, ethnic predilection, or geographic distribution. No data.

---

## 10. Diagnostics

- **Genetic testing is the definitive diagnostic modality.** All reported cases were identified by **exome sequencing (WES)** (research or diagnostic), with Sanger confirmation and parental segregation (Yuksel et al. 2019, PMID 30791088 — WES identified homozygous c.3081_3106del; Marquez et al. 2021, PMID 32631816). WGS, targeted single-gene testing, and multigene panels that include DLG5 (e.g., renal ciliopathy / CAKUT panels on Genomics England and PanelApp Australia, where DLG5 is curated) are all plausible routes. Chromosomal microarray, karyotype, FISH, mtDNA, and repeat-expansion testing are **not relevant** (no structural/repeat etiology).
- **Supporting clinical tests:** prenatal/renal ultrasound (cystic kidneys, hydronephrosis, oligohydramnios), echocardiography (septal defects), cranial imaging/CT/MRI or fetal OCT-analog (ventricular dilation/hydrocephalus), and renal function/urinalysis (proteinuria, serum albumin, creatinine, electrolytes for salt wasting) (PMID 32631816). Histology of cystic kidney showed loss of cilia on acetylated-tubulin/ARL13b immunostaining in the proband (PMID 32631816) — a research finding, not a routine diagnostic.
- **Biomarkers:** none specific. No FDA/BEST biomarker.
- **Clinical diagnostic criteria:** none formally established (too new/rare). Diagnosis rests on compatible multisystem congenital phenotype + a biallelic or de novo DLG5 variant.
- **Differential diagnosis:** other ciliopathies and CAKUT/renal-cystic syndromes, isolated congenital hydrocephalus, Meckel/Joubert-spectrum ciliopathies, and syndromic SRNS genes — distinguished by gene identification. (Not detailed in retrieved sources; stated as reasonable clinical context.)
- **Screening:** no newborn/population screening. Cascade carrier testing within affected families is appropriate given recessive cases.

---

## 11. Outcome / Prognosis

- **No systematic survival, mortality, morbidity, or QoL data exist.** Observed outcomes from case reports: a severe multi-organ fetal presentation (Family I, 21-week fetus with lethal-spectrum anomalies); progression to stage 3 CKD in the SRNS case (Family III); and surviving infancy with developmental delay, hydrocephalus, clefting, and salt wasting (Family IV, followed to 7 months) (Marquez, PMID 32631816). The mouse model shows perinatal death in ~50% of knockouts, indicating potential high early mortality in severe genotypes (Nechiporuk et al. 2007, PMC2023971).
- **Prognostic factors:** inferred to depend on allele severity (null/dominant-negative vs hypomorph) and extent/organ of involvement (CNS and renal involvement being most consequential). No validated prognostic model or biomarker.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **symptomatic and organ-directed**, extrapolated from standard care for each manifestation (not from YUVOB-specific trials; no clinical trials retrieved):
- Hydrocephalus → neurosurgical CSF diversion (e.g., shunt) as clinically indicated.
- Cystic/dysplastic kidney disease and CKD → nephrology supportive care, renal replacement/transplant for end-stage disease.
- SRNS → the Family III patient was treated with **cyclosporin A**, with several relapses (Marquez, PMID 32631816).
- Renal salt wasting → electrolyte/mineral supplementation (used in Family IV; PMID 32631816).
- Congenital heart defects, cleft lip/palate, limb anomalies → standard surgical correction.
- Developmental delay → rehabilitative/supportive services.

No pharmacogenomics, gene/cell/RNA therapy, targeted therapy, or immunotherapy applies. (NCIT intervention CURIEs not retrieved this session; relevant intervention concepts include cerebrospinal-fluid shunt, ciclosporin, kidney transplantation.)

---

## 13. Prevention

- **Primary prevention:** not applicable (genetic congenital disorder).
- **Secondary prevention / reproductive options:** **genetic counseling** is central given both recessive and de novo dominant mechanisms. For families with an identified biallelic cause, carrier/cascade testing, prenatal diagnosis, and preimplantation genetic testing are theoretically available (standard practice; not specifically documented for YUVOB in retrieved sources). Prenatal ultrasound can detect anomalies such as cystic kidneys/hydrocephalus (as occurred in Families I and IV; PMID 32631816).
- **Tertiary prevention:** organ-specific surveillance (renal function, CNS imaging) to prevent complications.
- No immunization, behavioral, public-health, or prophylaxis measures apply.

---

## 14. Other Species / Natural Disease

- **Model/affected species in research:** mouse (*Mus musculus*) and Western clawed frog (*Xenopus tropicalis*) (Nechiporuk et al. 2007, PMC2023971; Marquez et al. 2021, PMID 32631816). (NCBITaxon CURIEs not looked up this session.)
- **Orthologous gene:** mouse *Dlg5* is the functional ortholog used to model the disease.
- **Naturally occurring disease in companion animals/wildlife (OMIA):** **no data retrieved** — no naturally occurring DLG5 disorder in other species was found.
- **Comparative pathology / conservation:** DLG5 function in epithelial polarity, adherens junctions, and ciliogenesis is **conserved** from frog to mouse to human; loss causes hydrocephalus and renal cysts across mouse and Xenopus, mirroring human features — "In both mouse and Xenopus, loss of DLG5 leads to hydrocephaly" (paraphrased, Marquez, PMID 32631816).
- **Zoonotic/cross-species transmission:** not applicable (non-infectious).

---

## 15. Model Organisms

**Mouse — *Dlg5⁻/⁻* knockout** (Nechiporuk, Fernandez & Vasioukhin, Dev Cell 2007; PMC2023971; reported as PMID 17765678 in a retrieved database listing — PMID not independently confirmed this session):
- Phenotype: **fully penetrant hydrocephalus and renal cysts**, "variably severe"; ~50% perinatal lethality (PMC2023971; cited in PMID 32631816).
- Mechanism recapitulated: loss of cell polarity in neural progenitors and kidney collecting-duct epithelium; disruption of adherens junctions; failure of epithelial-tube maintenance; loss of cilia in brain and kidney (PMC2023971; PMID 32631816).
- A separate missense allele, *Dlg5^LP*, causes hydrocephalus and reveals neuronal roles (spine formation/synaptogenesis), with attenuated interaction via the GUK domain (follow-up work from the same group, per retrieved summaries).
- Recapitulation: **strong** for the hydrocephalus + renal-cyst + ciliary core; does not capture the full human multi-organ variability (cardiac, limb, craniofacial not emphasized in the mouse).

**Xenopus tropicalis — F0 morpholino and CRISPR knockdown of *dlg5*** (Marquez et al. 2021, PMID 32631816):
- Recapitulated anasarca/edema, dilated ciliated pronephric (kidney) tubules with reduced cilia, and loss of midline ventricular structures (cerebral-aqueduct/foramen-of-Monro analog) consistent with communicating hydrocephalus; epidermal multiciliated cells failed apical migration with surface cilia loss.
- **Rescue/complementation assay** (a key functional tool): wildtype human DLG5 mRNA rescued cilia number and tubule/ventricle morphology; patient variants mostly failed to rescue (establishing pathogenicity and allele mechanism — dominant-negative for p.Arg249Trp, hypomorph for p.Gln1509Leu).
- Used to dissect Shh-pathway readouts (*foxf1*, *ptch1*, Pax6).
- Limitation: F0 mosaic knockdown; organ-specific human features (heart/limb/craniofacial) not directly modeled.

No zebrafish, Drosophila, C. elegans, yeast, organoid, or iPSC model for this disease was retrieved. Model databases to consult (not directly queried this session): MGI/IMPC for *Dlg5*, Xenbase for *dlg5*.

---

## Evidence summary & key citations

- **Marquez J, Mann N, Arana K, Deniz E, Ji W, Konstantino M, Mis EK, Deshpande C, Jeffries L, McGlynn J, Hugo H, Widmeier E, Konrad M, Tasic V, Morotti R, Baptista J, Ellard S, Lakhani SA, Hildebrandt F, Khokha MK.** "DLG5 variants are associated with multiple congenital anomalies including ciliopathy phenotypes." *J Med Genet*. 2021;58(7):453–464. **PMID 32631816**; PMCID PMC7785698; DOI 10.1136/jmedgenet-2019-106805. *(Human clinical + Xenopus functional — primary source.)*
- **Yuksel Z, et al.** "A homozygous frameshift variant in an alternatively spliced exon of DLG5 causes hydrocephalus and renal dysplasia." *Clin Genet*. 2019. **PMID 30791088**; DOI 10.1111/cge.13513. *(Human clinical case report; note: listed by PubMed as "No abstract available.")*
- **Nechiporuk T, Fernandez TE, Vasioukhin V.** "Failure of epithelial tube maintenance causes hydrocephalus and renal cysts in Dlg5⁻/⁻ mice." *Dev Cell*. 2007. PMCID PMC2023971 (reported PMID 17765678, unverified this session). *(Mouse model — mechanism.)*
- Database records: NCBI MedGen C5882751 (MedGen UID 1847314); OMIM 620703 (disease), 604090 (gene); `MONDO:0958205`; NCBI Gene 9231; `HGNC:2904`; Ensembl ENSG00000151208; UniProt Q8TDM6; Human Protein Atlas ENSG00000151208.

**Explicit gaps (no reliable data retrieved):** quantitative epidemiology; Orphanet/ICD/MeSH codes; ClinVar accessions and ACMG classifications; environmental/lifestyle factors; omics profiling; formal QoL/survival statistics; disease-specific treatments or trials; naturally occurring disease in other species; HP/GO/CL/UBERON/NCIT/NCBITaxon numeric CURIEs (labels given, IDs not looked up in this session, so not asserted).

**Sources (URLs):**
- https://www.ncbi.nlm.nih.gov/medgen/C5882751
- https://pubmed.ncbi.nlm.nih.gov/30791088/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7785698 (via https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7785698/fullTextXML)
- https://jmg.bmj.com/content/early/2020/07/05/jmedgenet-2019-106805.info
- https://pmc.ncbi.nlm.nih.gov/articles/PMC2023971
- https://www.ncbi.nlm.nih.gov/gene/9231
- https://www.proteinatlas.org/ENSG00000151208-DLG5/summary/gene
- https://alliancegenome.org/gene/HGNC:2904
- https://www.kegg.jp/entry/H02710
- https://panelapp-aus.org/panels/84/gene/DLG5/
- https://panelapp.genomicsengland.co.uk/panels/725/gene/DLG5

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 7 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NC_000010.11:77` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.