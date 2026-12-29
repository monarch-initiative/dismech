---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T20:19:25.799193'
end_time: '2026-12-14T20:23:59.824559'
duration_seconds: 274.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GIST-Plus Syndrome
  mondo_id: MONDO:0008285
  category: Genetic
  causal_genes: PDGFRA
  omim_id: OMIM:175510
  synonyms: gastrointestinal stromal tumor/GIST-plus syndrome, somatic or familial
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
  num_turns: 16
  total_cost_usd: 0.9872219100000001
  session_id: 78d1df2f-1125-46a6-8a3c-bd322d426434
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 93
  retrieval_calls: 87
  assistant_text_blocks: 4
citation_count: 16
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 37
  on_topic: 19
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 1
  not_configured_terms:
  - OMIM:175510
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GIST-Plus Syndrome
- **MONDO ID:** MONDO:0008285 (if available)
- **Causal gene(s):** PDGFRA
- **OMIM:** OMIM:175510
- **Synonyms:** gastrointestinal stromal tumor/GIST-plus syndrome, somatic or familial
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GIST-Plus Syndrome** covering all of the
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

Bash, curl and file writes were all blocked here, so I'm doing the GIST-plus/PDGFRA literature search through web search instead. I'm running the main searches in parallel now.

The E-utilities calls worked. I read the four requested records and ran all seven searches. The Pasini search returned HTTP 429 with Retry-After: 2, so I retried it once and it succeeded. Quotes are verbatim from the abstracts (line breaks removed). Because the source is not a preapproved domain, each quote is kept under 125 characters.

**Requested records**

1. **PMID 25975287.** Ricci R; 2015; Mod Pathol; "PDGFRA-mutant syndrome."
   - "Germline PDGFRA mutations cause multiple heterogeneous gastrointestinal mesenchymal tumors."
   - "We identified a novel inherited PDGFRA mutation (P653L)"
   - "In this condition, unlike KIT-dependent familial GIST syndromes, if present, GISTs are stomach-restricted"
   - Summary: a kindred with germline P653L; the abstract argues that the syndrome is better called PDGFRA-mutant syndrome, with mostly inflammatory fibroid polyps and gastric-restricted GISTs.

2. **PMID 36802986.** Wang C; 2023; Int J Surg Pathol; "A Rare PDGFRA Exon 15 Germline Mutation Identified in a Patient With Phenotypic Manifestations Concerning for GIST-Plus Syndrome: A Case Report and Review of Literature."
   - "forming the basis of an autosomal dominant inherited disorder with incomplete penetrance and variable expressivity"
   - "found to harbor a previously undescribed germline PDGFRA exon 15 p.G680R mutation"
   - Summary: a single 58-year-old patient with a novel exon 15 p.G680R germline variant, a gastric GIST and small-intestinal IFPs. Somatic exon 12 mutations were found in each tumor.

3. **PMID 29486293.** Manley PN; 2018; Hum Pathol; "Familial PDGFRA-mutation syndrome: somatic and gastrointestinal phenotype."
   - "We identified a fifth family with four first-degree relatives that harbor a PDGFRA exon 18 (D846V) germline mutation."
   - "The affected kindred have a unique phenotype including coarse facies and skin, broad hands and feet"
   - "the incomplete penetrance and variable expressivity of the familial PDGFRA-mutation syndrome"
   - Summary: a fifth family with a germline exon 18 D846V variant, with a distinctive phenotype and incomplete penetrance. The abstract also cites the mouse Pdgfra knock-in model.

4. **PMID 23036227.** Postow MA; 2012; Clin Sarcoma Res; "Inherited gastrointestinal stromal tumor syndromes: mutations, clinical features, and therapeutic implications."
   - "a number of families with high frequencies of GISTs have been reported and germline mutations have been identified"
   - "This review will highlight the various inherited mutations associated with familial GIST syndromes"
   - Summary: a review of inherited GIST syndromes, including the implications for imatinib and sunitinib treatment. No new patient data.

**Search hits (top relevant)**

- **Manley[au] AND PDGFRA AND germline:** 1 hit, PMID 29486293, as above.

- **Chompret[au] AND PDGFRA:** 2 hits. Relevant: **PMID 14699510.** Chompret A; 2004; Gastroenterology; "PDGFRA germline mutation in a family with multiple cases of gastrointestinal stromal tumor."
  - "We detected a germline PDGFRA missense mutation, 2675G > T"
  - "This mutation showed perfect cosegregation with the GIST phenotype among the 7 family members tested."
  - "The present study shows that PDGFRA is a second familial GIST predisposing gene."
  - Summary: a family with a germline codon 846 (D846) missense change, with GIST segregating in 7 tested members. The other hit, PMID 17667967, is a Pasini 2008 paper on SDH mutations and was not relevant.

- **de Raedt[au] AND PDGFRA:** 2 hits. Relevant: **PMID 17087943.** de Raedt T; 2006; Gastroenterology; "Intestinal neurofibromatosis is a subtype of familial GIST and results from a dominant activating mutation in PDGFRA."
  - "We found an inherited mutation (Y555C) in the juxtamembrane domain of PDGFRA in the affected individuals."
  - "The Y555C mutation leads to autophosphorylation and thus activation of PDGFRalpha."
  - "intestinal neurofibromatosis is allelic to familial GIST caused by PDGRA mutations" (the source spells it "PDGRA")
  - Summary: an inherited juxtamembrane Y555C variant, shown to cause ligand-independent kinase activation. The other hit, PMID 16461335, is a Maertens 2006 NF1 study that found no KIT or PDGFRA mutations.

- **Pasini[au] AND PDGFRA AND germline:** 3 hits. Relevant: **PMID 17566086.** Pasini B; 2007; J Clin Endocrinol Metab; "Multiple gastrointestinal stromal and other tumors caused by platelet-derived growth factor receptor alpha gene mutations: a case associated with a germline V561D defect."
  - "The patient was found to carry a germline PDGFRA mutation (V561D) in the heterozygote state"
  - "the V561D mutation can occur in the germline state and lead to a syndrome"
  - "a unique combination of multiple fibrous polyps and lipomas of the small intestine and several gastric GISTs"
  - Summary: a single patient with a heterozygous germline V561D variant, with multiple fibrous polyps, lipomas and gastric GISTs. The other two hits, PMID 17667967 (SDH paper) and PMID 17535989 (Carney triad; "CT is not due to SDH-inactivating or KIT- and PDGFRA-activating mutations"), are not about germline PDGFRA.

- **Heinrich[au] AND avapritinib AND D842V:** 11 hits total, but only the top 5 PMIDs were retrieved, because retmax=5. The NAVIGATOR paper (Heinrich, Lancet Oncol) was not among them, so I did not retrieve it. Relevant records from the 5:
  - **PMID 42528110.** Ranjbarian T; 2026; Cancer Med; "Preoperative Avapritinib for Localized PDGFRA-Mutant GIST: Marked Pathologic Response, but Limited Feasibility at Standard Dosing." "all achieving complete (0% viable tumor) or near-complete (≤ 5% viable tumor) pathologic response." Also "Treatment-related grade ≥ 3 AEs occurred in 50% of patients, including one fatal intracranial hemorrhage." This is a case series of 8 patients, and the abstract argues against routine preoperative use.
  - **PMID 42275235.** Khosroyani HM; 2026; Cancer Res Commun; "Predicting Clinical Sensitivities of PDGFRA Exon 18 Mutations to Imatinib and Avapritinib to Optimize Gastrointestinal Stromal Tumor Treatment." "In contrast, all 842-position mutations were avapritinib-sensitive." Also "imatinib sensitivity was dependent on the amino acid class of the 842-position residue".
  - **PMID 40368739.** Cicala CM; 2025; Hematol Oncol Clin North Am; "Gastrointestinal Stromal Tumor: Current Approaches and Future Directions in the Treatment of Advanced Disease." A review that covers "avapritinib for platelet-derived growth factor receptor alpha D842V mutations."
  - **PMID 34343033.** Kang YK; 2021; J Clin Oncol; "Avapritinib Versus Regorafenib in Locally Advanced Unresectable or Metastatic GI Stromal Tumor: A Randomized, Open-Label Phase III Study." Not D842V-specific. "Primary end point was not met." (VOYAGER)
  - Excluded: PMID 38756640 (dabrafenib for BRAF V600E GIST, not PDGFRA).

- **Pdgfra AND (V561D OR D842V) AND mice AND knock-in:** 1 hit, PMID 17616925. Looman C; 2007; Int J Dev Biol; "An activating mutation in the PDGF receptor-beta causes abnormal morphology in the mouse placenta." This is a Pdgfrb D849V knock-in, not a Pdgfra V561D model. No Pdgfra V561D knock-in paper was found. The Manley 2018 abstract mentions the mouse Pdgfra knock-in model.

- **PDGFRA AND germline AND (lipoma OR "large hands"):** 3 hits.
  - **PMID 18670346.** Carney JA; 2008; Am J Surg Pathol; "Stromal, fibrous, and fatty gastrointestinal tumors in a patient with a PDGFRA gene mutation." "a germline defect of the platelet-derived growth factor receptor alpha (PDGFRA) gene (V561D)" and "presented in 1977 at age 22 years with a gastric tumor and a duodenal lipoma." Single patient, and "None of the patient's primary relatives have had similar tumors."
  - **PMID 37311038.** Yan M; 2023; Oncologist; "Diagnosis, Treatment, and Prognosis of Patients with Primary Familial Gastrointestinal Stromal Tumor: A Case Report and Literature Review." "To date, only 49 kindreds with germline KIT mutations and 6 kindreds with germline PDGFRA mutations have been reported." The index case is a KIT W557R variant, and the review lists "large hands" among the familial features.
  - PMID 17566086 (above).

**Coverage**

Every requested PMID returned an abstract. The searches were capped at 5 PMIDs each (Heinrich had 11 hits), so coverage is partial for that query. Further hits can be retrieved by raising retmax.

Final URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=25975287,36802986,29486293,23036227
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=17667967,14699510,17087943,16461335,17566086,17535989,42528110,42275235,40368739,38756640,34343033,17616925,37311038,18670346
- esearch: Manley[au] AND PDGFRA AND germline; Chompret[au] AND PDGFRA; de Raedt[au] AND PDGFRA; Pasini[au] AND PDGFRA AND germline (retried once after a 429); Heinrich[au] AND avapritinib AND D842V; Pdgfra AND (V561D OR D842V) AND mice AND knock-in; PDGFRA AND germline AND (lipoma OR "large hands")

The OMIM page is blocked: https://www.omim.org/entry/175510 returned HTTP 403 Forbidden. A 403 is permanent, so I did not retry, and sending the URL again would fail the same way. I have no OMIM title or text to report.

The Hirota 2003 Gastroenterology paper was not found (details under item 6). All other searches and efetch calls succeeded. Quotes are verbatim and kept under 125 characters, because the source is not a preapproved domain.

**1) NAVIGATOR (Heinrich[au] AND avapritinib AND NAVIGATOR, 6 hits)**

- **PMID 32615108.** Heinrich MC; 2020; Lancet Oncol; "Avapritinib in advanced PDGFRA D842V-mutant gastrointestinal stromal tumour (NAVIGATOR): a multicentre, open-label, phase 1 trial."
  - Response rate: "In the PDGFRA D842V-mutant population, 49 (88%; 95% CI 76-95) of 56 patients had an overall response,"
  - "with five (9%) complete responses and 44 (79%) partial responses."
  - "has preliminary antitumour activity in patients with advanced PDGFRA D842V-mutant gastrointestinal stromal tumours"
- Related NAVIGATOR records:
  - PMID 33465704, Jones RL, 2021, Eur J Cancer, "Avapritinib in unresectable or metastatic PDGFRA D842V-mutant gastrointestinal stromal tumours: Long-term efficacy and safety data from the NAVIGATOR phase I trial." Long-term follow-up: "The ORR was 91% (51/56 patients)." Median PFS: "median PFS was 34.0 months".
  - PMID 33740926, von Mehren M, 2021, BMC Cancer, a comparison of avapritinib with other TKIs in D842V GIST. Not a response-rate paper.
  - PMID 33453089, George S, 2021, Oncologist, third-line-or-later population: "ORR in response-evaluable patients with GIST harboring KIT or non-D842V PDGFRA mutations ... was 17%". Not D842V-specific.
  - PMID 38032349, Heinrich MC, 2024, Clin Cancer Res, KIT-mutant post hoc analysis. Not D842V-specific.
  - PMID 34343033, Kang YK, 2021, J Clin Oncol, VOYAGER (see earlier report).

**2) Olson[au] AND Soriano[au] AND PDGFRalpha AND fibrosis (1 hit)**

- **PMID 19217431.** Olson LE; 2009; Dev Cell; "Increased PDGFRalpha activation disrupts connective tissue development and drives systemic fibrosis."
  - "We have generated conditional knockin mice with mutations in PDGFRalpha that drive increased kinase activity"
  - "leading to a progressive fibrosis phenotype in multiple organs."
  - "demonstrate a pivotal role for PDGFRalpha signaling in systemic fibrosis diseases."

**3) Schildhaus[au] AND inflammatory fibroid polyps AND PDGFRA (4 hits)**

- **PMID 18686281.** Schildhaus HU; 2008; J Pathol; "Inflammatory fibroid polyps harbour mutations in the platelet-derived growth factor receptor alpha (PDGFRA) gene."
  - "Sixteen IFPs (70%) harboured activating mutations in exons 12 and 18, respectively"
  - "we conclude that the vast majority of IFPs harbour gain-of-function mutations in the PDGFRA gene."
  - Mutations include "D842V (n = 7)".
- Also in the same search:
  - PMID 19756614, Schildhaus HU, 2009, Pathologe (German): "The majority of IFP reveal activating PDGFRA mutations."
  - PMID 20107807, Schildhaus HU, 2010, Pathologe (German, review): "Recent data show that the spindle cells express PDGFRA, and the majority of IFP harbour activating PDGFRA mutations."
  - PMID 22394371, Huss S, 2012, Histopathology. Schildhaus is last author, not first. Its key finding: "exon 12 mutations predominate in the small intestine, while exon 18 mutations occur frequently in the stomach"

**4) Ricci[au] AND telocytes AND inflammatory fibroid polyps (1 hit)**

- **PMID 30117724.** Ricci R; 2018; J Cell Mol Med; "Telocytes are the physiological counterpart of inflammatory fibroid polyps and PDGFRA-mutant GISTs."
  - "we demonstrate that this lesion is sustained by hyperplastic telocytes"
  - "our findings support a pathogenetic relationship between telocyte hyperplasia and both IFPs and PDGFRA-mutant GISTs."
  - "Telocytes are a recently described interstitial cell type, CD34+/PDGFRA+."

**5) "familial gastrointestinal stromal tumor" AND PDGFRA AND review AND 2020:2026[dp] (1 hit)**

- Only one hit: PMID 37311038, Yan M; 2023; Oncologist. Already reported in the previous round; the abstract says "only 49 kindreds with germline KIT mutations and 6 kindreds with germline PDGFRA mutations have been reported."

**6) Hirota[au] AND PDGFRA AND gastrointestinal stromal, 2003 (not found)**

- Without a date filter there were 26 hits, and the top 10 PMIDs were not fetched. With a 2003 publication-date filter there were 0 hits. The 2003 Gastroenterology paper by Hirota was therefore not found in PubMed through this query, and I have not filled it in from memory.

**7) Heinrich[au] AND PDGFRA AND "activating mutations" AND 2003 (2 hits)**

- **PMID 12522257.** Heinrich MC; 2003; Science; "PDGFRA activating mutations in gastrointestinal stromal tumors."
  - "approximately 35% (14 of 40) of GISTs lacking KIT mutations have intragenic activation mutations"
  - "KIT and PDGFRA mutations appear to be alternative and mutually exclusive oncogenic mechanisms in GISTs."
- The other hit, PMID 14645423, is Heinrich MC, 2003, J Clin Oncol, "Kinase mutations and imatinib response in patients with metastatic gastrointestinal stromal tumor." Its key sentence: "PDGFRA mutations can explain response and sensitivity to imatinib in some GISTs lacking KIT mutations."

**8) germline PDGFRA AND (pediatric OR child OR adolescent) AND gastrointestinal (26 hits; top 5 reviewed)**

No pediatric germline PDGFRA case appears in the top 5.
- PMID 34107389, Hodan R; 2021; Cancer Genet; "Hereditary inflammatory fibroid polyps caused by germline pathogenic variants in PDGFRA: Refining PDGFRA-mutation syndrome." This is a family with a germline PDGFRA c.1664A>G likely pathogenic variant.
  - "All relatives with IFPs were confirmed to have the same PDGFRA germline likely pathogenic variant"
  - "all were female, and all had IFPs by age 50 years that necessitated surgery."
  - "suggesting a possible genotype/phenotype association for this variant, and a possible female gender penetrance bias."
  - The abstract does not describe children.
- PMID 34012423, Pitsava G; 2021; Front Endocrinol; "Carney Triad, Carney-Stratakis Syndrome, 3PAS and Other Tumors Due to SDH Deficiency." An SDH-deficiency review, not germline PDGFRA. It describes SDH-deficient GISTs as having "early onset (usually childhood or adolescence)". Those GISTs are described as KIT/PDGFRA-negative.
- PMID 39927693, Florou V; 2025; Cancer Med; "A Review of Genomic Testing and SDH- Deficiency in Gastrointestinal Stromal Tumors: Getting to the GIST." An SDH-deficiency review, not germline PDGFRA.
- PMID 37578265, Faucz FR; 2023; Endocr Relat Cancer; FOXD3 germline variants in wild-type GIST. Not PDGFRA.
- PMID 35791894, Brodey A; 2022; Oncologist; KIT-associated familial GIST case. Not PDGFRA.

**Final URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi with the eight queries (items 1 to 8, plus the 2003-filtered Hirota query)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38032349,33740926,33465704,33453089,32615108,19217431,30117724,14645423,12522257
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=22394371,20107807,19756614,18686281,39927693,37578265,35791894,34107389,34012423
- https://www.omim.org/entry/175510 (403 Forbidden, not read)

# GIST-plus syndrome (PDGFRA-mutant syndrome): research report

**How this report was built.** The disease covered here is the one identified as OMIM:175510, caused by heterozygous germline gain-of-function variants in **PDGFRA** (HGNC:8803 (PDGFRA)). It is kept separate from sporadic PDGFRA-mutant gastrointestinal stromal tumour (GIST) and sporadic inflammatory fibroid polyp (IFP). Those are the somatic tumours the syndrome predisposes to.

- **Tools.** Shell and curl access was blocked, and PubMed web pages returned a browser check. Abstracts were therefore retrieved through NCBI E-utilities by a fetch subagent. Ontology IDs come from EBI OLS4 lookups.
- **OMIM.** omim.org returned HTTP 403, so OMIM text was not read. OMIM-level statements below come from MedGen, LOVD or PanelApp, as returned by web search.
- **Quotes.** All quotes are verbatim from the retrieved abstracts. The subagent capped them at 125 characters, so some are partial sentences.

**Identifier problem to settle before curation.** OLS returns **MONDO:0008285 (polyps, multiple and recurrent inflammatory fibroid, gastrointestinal)**. That label is the historic IFP-centred title, not "GIST-plus syndrome." I did not check whether MONDO cross-references it to OMIM:175510. Please confirm the mapping before use.

---

## 1. Disease information

**What it is.** An autosomal dominant syndrome of multiple gastrointestinal mesenchymal tumours, with incomplete penetrance and variable expressivity. The tumours are gastric GISTs, IFPs, fibrous tumours and lipomas.

- Ricci 2015 (PMID 25975287, primary literature): "Germline PDGFRA mutations cause multiple heterogeneous gastrointestinal mesenchymal tumors."
- Wang 2023 (PMID 36802986, case report and review): "forming the basis of an autosomal dominant inherited disorder with incomplete penetrance and variable expressivity"

**Identifiers**

| Type | Identifier | Source / status |
|---|---|---|
| OMIM | 175510 | Not read directly (403). LOVD lists it as "GISTPS (Gastrointestinal stromal tumor/GIST-plus syndrome, somatic or familial)", associated with one gene, PDGFRA ([LOVD](https://databases.lovd.nl/shared/diseases/06607)) |
| MONDO | MONDO:0008285 (polyps, multiple and recurrent inflammatory fibroid, gastrointestinal) | See the identifier problem above |
| MedGen | C5193005 | Surfaced by web search ([MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5193005/index.html)) |
| Gene | PDGFRA, OMIM 173490, HGNC:8803 | PanelApp ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/243/gene/PDGFRA)); OLS / genenames |
| Orphanet, ICD-10/11, MeSH | Not retrieved | Gap |

**Synonyms**
- GIST-plus syndrome
- PDGFRA-mutant syndrome (Ricci 2015, PMID 25975287)
- Familial PDGFRA-mutation syndrome (Manley 2018, PMID 29486293)
- Intestinal neurofibromatosis / NF3b (historic). De Raedt 2006 (PMID 17087943) showed that "intestinal neurofibromatosis is allelic to familial GIST caused by PDGRA mutations" (spelled "PDGRA" in the source).
- Familial GIST, PDGFRA type

**Split call to surface.** Ricci 2015 argues that the "familial GIST" framing misleads, because IFPs often dominate the phenotype: "In this condition, unlike KIT-dependent familial GIST syndromes, if present, GISTs are stomach-restricted" (PMID 25975287). Hodan 2021 describes a family with IFPs only (PMID 34107389).

**Source type.** All of the above is aggregated from case reports and small families. There is no registry or EHR cohort.

## 2. Etiology

**Cause.** Heterozygous germline activating PDGFRA variants.

- Chompret 2004 (PMID 14699510): "PDGFRA is a second familial GIST predisposing gene"
- Yan 2023 review (PMID 37311038): "only 49 kindreds with germline KIT mutations and 6 kindreds with germline PDGFRA mutations have been reported."

**Somatic second events** have been seen within tumours. In the p.G680R carrier, each of 3 tumours had a different secondary somatic exon 12 mutation (Wang 2023, PMID 36802986).

**Risk and modifying factors**
- *Sex:* Hodan 2021 raises "a possible female gender penetrance bias" for one variant (PMID 34107389). This is a single family and is hypothesis-level.
- *Environment, protective factors, gene–environment interaction:* none found in the retrieved literature. There is no known environmental component.

## 3. Phenotypes

All frequencies are unknown. The evidence is case and family level, about 6–7 kindreds plus single patients.

| Phenotype | HPO | Evidence | Notes |
|---|---|---|---|
| Gastric GIST (often multiple) | HP:0100723 (Gastrointestinal stroma tumor) | PMIDs 14699510, 17566086, 25975287 | Stomach-restricted (Ricci 2015) |
| IFPs of stomach and small bowel | HP:0004394 (Multiple gastric polyps), for the gastric polyps only | PMIDs 25975287, 34107389, 36802986 | No exact HPO term for IFP was found |
| Intestinal fibrous tumours ("neurofibroma-like") | HP:0001067 (Neurofibroma), historic label only | PMIDs 17087943, 25975287 | Ricci 2015: fibrous tumours "appear variants of inflammatory fibroid polyps" ([Mod Pathol](https://www.nature.com/articles/modpathol201556)) |
| GI lipomas | HP:0012032 (Lipoma) | Pasini 2007 (PMID 17566086): "multiple fibrous polyps and lipomas of the small intestine and several gastric GISTs"; Carney 2008 (PMID 18670346): duodenal lipoma | |
| Coarse facies and skin | HP:0000280 (Coarse facial features) | Manley 2018 (PMID 29486293): "coarse facies and skin, broad hands and feet" | D846V family only |
| Broad or large hands | HP:0001169 (Broad palm); HP:0001176 (Large hands) | PMID 29486293; Yan 2023 lists "large hands" (PMID 37311038) | |
| Complications | HP:0002239 (Gastrointestinal hemorrhage), HP:0001903 (Anemia), HP:0002027 (Abdominal pain), HP:0005214 (Intestinal obstruction), HP:0002576 (Intussusception) | **Inferred** | Expected for GI polyps and GIST, but not quoted from a retrieved abstract for this syndrome |

**Inheritance terms:** HP:0000006 (Autosomal dominant inheritance), HP:0003829 (Typified by incomplete penetrance), HP:0003828 (Variable expressivity).

**Age of onset**
- Carney 2008 (PMID 18670346): the V561D patient "presented in 1977 at age 22 years with a gastric tumor and a duodenal lipoma"
- Hodan 2021 (PMID 34107389): affected women "all had IFPs by age 50 years that necessitated surgery"
- **Pediatric framing:** I found **no retrieved report of childhood onset** in germline PDGFRA carriers. This sets it apart from SDH-deficient GIST, which Pitsava 2021 (PMID 34012423) describes as having "early onset (usually childhood or adolescence)". A child with GIST should prompt an SDH workup rather than this diagnosis. That last point is my inference.

**Quality of life:** no data found.

## 4. Genetic and molecular information

Germline PDGFRA variants reported, from retrieved abstracts:

| Variant | Domain / exon | Source | Notes |
|---|---|---|---|
| Y555C | Juxtamembrane (exon 12) | de Raedt 2006, PMID 17087943 | "leads to autophosphorylation and thus activation of PDGFRalpha" |
| V561D | Juxtamembrane (exon 12) | Pasini 2007, PMID 17566086 ("in the heterozygote state"); Carney 2008, PMID 18670346 | Carney reports that "None of the patient's primary relatives have had similar tumors" (de novo is possible but unproven) |
| P653L | Kinase domain (exon 14) | Ricci 2015, PMID 25975287 | |
| G680R | Exon 15 | Wang 2023, PMID 36802986 | Novel; single patient |
| c.2675G>T | Exon 18 (codon 846, per the subagent's summary) | Chompret 2004, PMID 14699510 | "perfect cosegregation with the GIST phenotype among the 7 family members tested." The protein-level change (D846Y) is **not verified**: the cDNA numbering is legacy |
| D846V | Exon 18 | Manley 2018, PMID 29486293 | |
| c.1664A>G | Exon 12 | Hodan 2021, PMID 34107389; classified likely pathogenic | **My inference:** this is probably p.Y555C, the same as de Raedt. Not verified |

**Mechanism class.** Gain of function: constitutive, ligand-independent kinase activation (PMID 17087943).

**Not retrieved:** ClinVar classifications, gnomAD allele frequencies, any ClinGen gene–disease validity curation (none found), modifier genes, epigenetics, and chromosomal abnormalities.

**Somatic comparators**
- Heinrich 2003 (PMID 12522257): about 35% of KIT-wild-type GISTs carry PDGFRA activating mutations, and KIT and PDGFRA mutations are "alternative and mutually exclusive".
- Schildhaus 2008 (PMID 18686281): "the vast majority of IFPs harbour gain-of-function mutations in the PDGFRA gene."
- Huss 2012 (PMID 22394371): "exon 12 mutations predominate in the small intestine, while exon 18 mutations occur frequently in the stomach". This site-by-exon pattern may explain the mixed tumour spectrum. That link is my inference.

## 5. Environmental information

Not applicable or none found. There are no known toxic, lifestyle or infectious factors.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous germline PDGFRA missense variant in the juxtamembrane (exon 12), kinase (exons 14/15) or activation-loop (exon 18) domain **leads to** ligand-independent PDGFRα autophosphorylation. Shown for Y555C (PMID 17087943); inferred for the other variants.
2. Constitutive receptor tyrosine kinase activity **results in** downstream signalling: GO:0048008 (platelet-derived growth factor receptor signaling pathway), GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction), GO:0070371 (ERK1 and ERK2 cascade). The pathway nodes are **inferred** from PDGFR biology and were not shown in the retrieved germline papers.
3. Signalling **drives** hyperplasia of PDGFRA+/CD34+ interstitial cells. Ricci 2018 (PMID 30117724): IFP "is sustained by hyperplastic telocytes", supporting "a pathogenetic relationship between telocyte hyperplasia and both IFPs and PDGFRA-mutant GISTs."
4. The pathway then **branches** by site and cell context:
   - **4a.** Gastric GIST: GIST-like interstitial cells, CL:0002088 (interstitial cell of Cajal) and CL:0017004 (telocyte). Stomach-restricted (PMID 25975287). Diffuse ICC hyperplasia is *not* seen, in contrast to KIT germline syndromes (per the Ricci 2015 abstract, via web search, [PMID 25975287](https://www.pubmed.gov/25975287/)).
   - **4b.** IFPs and fibrous tumours in the gastric and small-bowel submucosa, from telocytes and fibroblasts, CL:0000057 (fibroblast). Fibroblast expansion corresponds to GO:0048144 (fibroblast proliferation), which is an inferred annotation.
   - **4c.** Lipomas (PMID 17566086). The mechanism is uncharacterised.
   - **4d.** Coarse facies and skin, and broad hands (PMID 29486293). This is plausibly connective-tissue overgrowth, in line with mouse data (§15), but it is **inference**.
5. Additional somatic PDGFRA hits within individual tumours **are associated with** tumour emergence (PMID 36802986). Whether they are required has not been shown.
6. Tumour mass **results in** bleeding, obstruction or intussusception (inferred clinical sequelae).

Cellular component: GO:0005886 (plasma membrane), where the receptor is located. Molecular function: GO:0004714 (transmembrane receptor protein tyrosine kinase activity).

No omics, single-cell or spatial data were found for germline cases.

## 7. Anatomical structures

- **Primary sites:** UBERON:0000945 (stomach), for GISTs and IFPs; UBERON:0002108 (small intestine), for IFPs, fibrous tumours and lipomas; UBERON:0001200 (submucosa of stomach), for IFPs.
- **Muscularis propria:** no single UBERON term was found for the GIST location.
- **Extraintestinal:** skin, face and hands in the D846V family (PMID 29486293).
- **Laterality:** not applicable.

## 8. Temporal development

- **Onset:** adult. The earliest retrieved is age 22 (PMID 18670346). No pediatric cases were found.
- **Course:** chronic and lifelong, with multifocal and repeated tumours. "Recurrent" is part of the MONDO label.
- **Staging:** no syndrome-specific staging. Individual GISTs follow standard GIST risk stratification, which was not retrieved here.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, with incomplete penetrance and variable expressivity (PMIDs 36802986, 29486293).
- **Prevalence:** extremely rare. About 6 PDGFRA kindreds had been reported as of the Yan 2023 review (PMID 37311038). PanelApp notes "4 published cases of unrelated individuals" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/259/gene/PDGFRA/)).
- **Possible female bias:** reported in one family (PMID 34107389).
- **Not found:** anticipation, founder effects, a role for consanguinity, and mosaicism data.

## 10. Diagnostics

**Germline testing.** Indicated for multiple gastric GISTs, multiple or familial IFPs, or a PDGFRA-mutant GIST alongside IFPs or lipomas. This is my inference from the literature pattern; no guideline was retrieved.

**Panel coverage.** PDGFRA is green-rated on the Genomics England childhood and adult solid-tumour susceptibility panels ([PanelApp 243](https://panelapp.genomicsengland.co.uk/panels/243/gene/PDGFRA), [PanelApp 245](https://panelapp.genomicsengland.co.uk/panels/245/gene/PDGFRA/)).

**Pathology**
- GISTs are typically KIT/DOG1-positive with PDGFRA mutation. These specifics were not retrieved.
- IFPs are CD34+/PDGFRA+ spindle-cell lesions (PMIDs 30117724, 20107807).
- **Germline versus somatic:** finding the same PDGFRA variant in several separate tumours, or in normal tissue, points to germline origin. This is inferred.

**Differential diagnosis**
- KIT germline familial GIST, which shows diffuse ICC hyperplasia and GISTs outside the stomach (PMID 25975287).
- SDH-deficient GIST: Carney triad and Carney–Stratakis syndrome (PMID 34012423).
- NF1-associated GIST (PMID 16461335).

**Clinical criteria and screening:** no formal criteria or surveillance guideline found.

## 11. Prognosis

No syndrome-specific survival data were found. IFPs are benign. Ricci 2015 suggests the stomach restriction of GISTs should focus clinical concern on gastric masses (PMID 25975287). Morbidity comes from repeated surgery: Hodan 2021 reports IFPs "that necessitated surgery" (PMID 34107389).

## 12. Treatment

**Surgery** is the mainstay for symptomatic or high-risk lesions: NCIT:C158758 (Resection), NCIT:C15236 (Gastrectomy).

**Avapritinib** (NCIT:C123827 (Avapritinib), CHEBI:756628 (avapritinib)) for PDGFRA D842V GIST. The evidence is from somatic disease and has not been shown in germline carriers.
- NAVIGATOR (Heinrich 2020, PMID 32615108): "49 (88%; 95% CI 76-95) of 56 patients had an overall response"
- Long-term follow-up (Jones 2021, PMID 33465704): "ORR was 91%"; "median PFS was 34.0 months"
- Preoperative use (Ranjbarian 2026, PMID 42528110): major pathological responses, but "Treatment-related grade ≥ 3 AEs occurred in 50% of patients, including one fatal intracranial hemorrhage."

**Imatinib** (NCIT:C1687 (Imatinib Mesylate), CHEBI:45783 (imatinib))
- Sensitivity depends on the variant. Khosroyani 2026 (PMID 42275235): "imatinib sensitivity was dependent on the amino acid class of the 842-position residue"
- Heinrich 2003 (PMID 14645423): PDGFRA mutations "can explain response and sensitivity to imatinib in some GISTs lacking KIT mutations."
- I found no data on response for the specific germline variants (Y555C, V561D, P653L, G680R, D846V/Y).

**Ripretinib** (NCIT:C124067 (Ripretinib)) is a later-line GIST option. No germline-specific evidence was found.

**Not applicable or none found:** gene, cell or RNA therapies, and germline-specific trials (no NCT numbers retrieved).

## 13. Prevention

- **Cascade testing** of relatives and genetic counselling about the 50% transmission risk follow from autosomal dominant inheritance (inferred).
- **Endoscopic surveillance** of carriers is a logical step, but I retrieved no published protocol. This is a gap.
- No primary-prevention measures are available.

## 14. Other species

Not found. No OMIA entry for naturally occurring disease was retrieved.

## 15. Model organisms

**Mouse** (NCBITaxon:10090 (Mus musculus)). Olson & Soriano 2009 (PMID 19217431): "conditional knockin mice with mutations in PDGFRalpha that drive increased kinase activity", "leading to a progressive fibrosis phenotype in multiple organs."

- Web search indicates the alleles mirror human D842V and V561D ([PMC2664622](https://pmc.ncbi.nlm.nih.gov/articles/PMC2664622)), but this was not confirmed from the abstract.
- **Recapitulation:** the model reproduces connective-tissue overgrowth, plausibly paralleling the coarse facies and skin in the D846V family. Manley 2018 cites the mouse knock-in model (PMID 29486293).
- **GI tumours:** I did not retrieve whether these mice develop GIST or IFP-like lesions. This is a gap.

No zebrafish, fly or cell models specific to germline PDGFRA syndrome were found.

---

## Key gaps

- OMIM text was not read (403).
- The MONDO:0008285 label and mapping need checking.
- Not retrieved: ClinVar/ClinGen status, gnomAD frequencies, Orphanet/ICD/MeSH codes.
- No pediatric cases, surveillance guidance, quality-of-life or survival data were found.
- The protein change for Chompret's c.2675G>T and the identity of Hodan's c.1664A>G are unverified.
- The GI tumour phenotype of the knock-in mice is unknown.

**Sources (beyond the PMIDs above):** [Nature Mod Pathol (Ricci 2015)](https://www.nature.com/articles/modpathol201556) · [LOVD 06607](https://databases.lovd.nl/shared/diseases/06607) · [PanelApp PDGFRA](https://panelapp.genomicsengland.co.uk/panels/243/gene/PDGFRA) · [MedGen C5193005 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5193005/index.html) · [Postow & Robson 2012](https://pubmed.ncbi.nlm.nih.gov/23036227/) · [PMC2664622](https://pmc.ncbi.nlm.nih.gov/articles/PMC2664622) · [MedlinePlus GIST](https://medlineplus.gov/genetics/condition/gastrointestinal-stromal-tumor)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 37 |
| On topic | 19 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:175510` (2 mentions)

36 of 38 terms resolved to a current term; the rest could not be looked up either way.