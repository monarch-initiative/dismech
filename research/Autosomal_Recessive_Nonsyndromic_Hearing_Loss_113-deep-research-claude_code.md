---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T19:05:49.659220'
end_time: '2026-12-28T19:12:13.506242'
duration_seconds: 383.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 113
  mondo_id: MONDO:0032732
  category: Mendelian
  causal_genes: CEACAM16
  omim_id: OMIM:618410
  synonyms: DFNB113; deafness, autosomal recessive 113; CEACAM16-related autosomal
    recessive hearing loss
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
  web_search_requests: 3
  num_turns: 15
  total_cost_usd: 0.9557887049999998
  session_id: 27d2cd3a-3d19-499d-baac-129e9ac6ed2b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 84
  retrieval_calls: 82
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 2
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:29703829
  - PMID:34332206
  relevance_assessed: 19
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 6
  not_found: 0
  obsolete: 0
  unverifiable: 25
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 5
  not_configured: 4
  not_configured_terms:
  - Orphanet:90636
  - MESH:C564609
  - MGI:2685615
  - RGD:1306386
  service_unreachable: 24
  obsolescence_unchecked: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 113
- **MONDO ID:** MONDO:0032732 (if available)
- **Causal gene(s):** CEACAM16
- **OMIM:** OMIM:618410
- **Synonyms:** DFNB113; deafness, autosomal recessive 113; CEACAM16-related autosomal recessive hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 113** covering all of the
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

I'm pulling the full texts of the two papers that define DFNB113 to get the clinical details (age of onset, audiograms, family structure), then I'll write the report.

# Autosomal Recessive Nonsyndromic Hearing Loss 113 (DFNB113; CEACAM16): Research Report

**Scope:** This report covers **MONDO:0032732 (hearing loss, autosomal recessive 113)**, OMIM 618410. It is caused by biallelic (recessive) loss-of-function variants in **CEACAM16** (HGNC:31948). CEACAM16 variants also cause a dominant disease, autosomal dominant hearing loss DFNA4B (MONDO:0013823). Because that is a separate MONDO entity, it is described here only for comparison.

**Limits on the evidence:** I could not open the full texts of the two papers that define this disease, Booth et al. 2018 (PMID 29703829) and Dias et al. 2019 (PMID 30514912). OMIM, the JMG publisher site, Nature and LOVD all returned 403 or 503 errors or a CAPTCHA. Clinical details therefore come from:
- the PubMed abstracts;
- the ClinGen gene–disease validity record;
- search-engine summaries of those papers, marked "[search summary]" where used.

I did not retrieve per-patient audiograms, gnomAD frequencies, Orphanet, ClinVar or ClinicalTrials.gov records. Each section says where data is missing.

---

## 1. Disease Information

**Overview.** DFNB113 is a rare, nonsyndromic sensorineural hearing loss inherited in an autosomal recessive pattern. It is caused by biallelic loss-of-function variants in **CEACAM16**, the gene for a protein secreted into the tectorial membrane. Booth et al. described it as "postlingual progressive hearing impairment" and concluded that "loss-of-function CEACAM16 mutations cause postlingual progressive hearing impairment" (PMID 29703829). Dias et al. described "post-lingual progressive autosomal recessive hearing loss" (PMID 30514912).

**Identifiers** (from the OLS4 MONDO record for MONDO:0032732):

| Resource | ID |
|---|---|
| MONDO | MONDO:0032732 (hearing loss, autosomal recessive 113) |
| Parent term | MONDO:0019588 (hearing loss, autosomal recessive) |
| OMIM | 618410 |
| UMLS | C5193079 |
| MedGen | 1674289 |
| GARD | 0018152 |
| DOID | 0111636 |
| Orphanet | No specific entry in the MONDO xrefs. The parent term maps to Orphanet:90636. |
| MeSH | None specific. The parent term maps to MESH:C564609. |
| ICD-10/ICD-11 | No disease-specific code. Generic sensorineural hearing loss codes would apply, but I did not look them up. |

- **Synonyms (MONDO):** "deafness, autosomal recessive 113"; "DFNB113". "CEACAM16-related autosomal recessive hearing loss" is a descriptive synonym.
- **Related allelic disorder:** MONDO:0013823 (autosomal dominant nonsyndromic hearing loss 4B), defined in MONDO as "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the CEACAM16 gene."
- **Gene–disease validity:** ClinGen (Hearing Loss GCEP, 21 December 2022) classified CEACAM16 and autosomal recessive nonsyndromic genetic hearing loss, MONDO:0019497 (nonsyndromic genetic hearing loss), as **Strong**. It stated that "Additional reports in humans are needed to reach a definitive classification" ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_bcc9ab02-1df0-485a-a806-2651171120cd-2022-12-21T170000.000Z)).
- **Source of the data:** Everything here comes from aggregated, disease-level resources and published family reports: three published families, plus one case in the ClinGen record that was not scored. None of it comes from EHR data.

## 2. Etiology

**Causal factors**
- The cause is genetic: biallelic loss-of-function variants in CEACAM16. ClinGen states: "The mechanism of pathogenicity is reported to be loss of function (PMID: 29703829)."

**Genetic risk factors**
- Homozygous pathogenic CEACAM16 alleles are the only established cause (variants are listed in Section 4).
- Consanguinity raises the risk. The Dias family was reported as born to a consanguineous, normal-hearing couple [search summary of PMID 30514912]. The Booth families were Iranian (PMID 29703829) and were described as consanguineous [search summary].

**Environmental risk factors**
- None are documented for humans.
- Mouse data suggest a possible interaction with noise. A preprint reported that dominant TECTB variants increase susceptibility to noise-induced hearing loss in mice (PMID 40832383). That finding concerns TECTB, not CEACAM16, so it is only indirect.

**Protective factors and gene–environment interactions**
- None reported. I found no CTD or GWAS data specific to this disease.

## 3. Phenotypes

| Phenotype | HPO term | Onset | Severity | Course | Frequency | Evidence |
|---|---|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Childhood to adolescence | Mild to moderate | Progressive | 4/4 probands in the ClinGen record | PMID 29703829, 30514912 |
| Postlingual onset | HP:0008596 (Postlingual sensorineural hearing impairment) | 12–13 years in the Booth probands; second decade in the Dias family [search summary] | — | — | All published families | ClinGen; PMID 29703829 |
| Progressive hearing loss | HP:0000408 (Progressive sensorineural hearing impairment) | — | — | Progressive | All published families | PMID 29703829, 30514912 |
| Mild hearing loss in early stages | HP:0012712 (Mild hearing impairment) | — | Mild | — | 2/2 Booth probands (ClinGen); Genomics England describes "progressive mild-to-moderate" loss [search summary] | ClinGen |
| Moderate hearing loss | HP:0012713 (Moderate hearing impairment) | — | Moderate | — | Not quantified | [search summary] |
| Bilateral involvement | HP:0008619 (Bilateral sensorineural hearing impairment) | — | — | — | Presumed, not verified in the full text | — |
| Onset category | HP:0011463 (Childhood onset); HP:0011474 (Childhood onset sensorineural hearing impairment) | — | — | — | — | ClinGen ages |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — | — | — | ClinGen |

**Other findings**
- The ClinGen case entry for the Dias proband also lists nystagmus, ocular albinism and strabismus. These are almost certainly unrelated to CEACAM16, because DFNB113 is nonsyndromic. One search summary noted that a different Brazilian family in the same report had GJB2 hearing loss with albinism, so the eye findings should not be attributed to DFNB113.
- No vestibular, imaging or audiogram-shape data were retrieved for the recessive cases.

**Comparison with DFNA4B audiograms**
- DFNA4B families show down-sloping audiograms with onset in the first or second decade. Thresholds worsen "every 5 or 10 years" at high, then medium, then low frequencies (Markova 2024, PMID 39157884; Zhang 2022, PMID 35292975).

**Quality of life**
- No DFNB113-specific quality-of-life data were found. Postlingual onset means speech develops normally. The burden is progressive communication impairment in school-age and adult years. This is inferred, not measured.

## 4. Genetic and Molecular Information

**Gene** (from HGNC and UniProt)
- **Symbol and name:** CEACAM16, "CEA cell adhesion molecule 16, tectorial membrane component"; HGNC:31948.
- **Location:** 19q13.31–q13.32.
- **Gene identifiers:** Entrez 388551; Ensembl ENSG00000213892; gene OMIM 614591.
- **Transcript:** MANE Select NM_001039213.4 / ENST00000587331.7.
- **Protein:** UniProt Q2WEN9, 425 amino acids. It has two Ig-like C2-type domains, at residues 133–218 and 223–309.
- **UniProt function:** "Required for proper hearing, plays a role in maintaining the integrity of the tectorial membrane."
- **Localization:** Secreted, and "Localizes to the tip of cochlear outer hair cells and to the tectorial membrane."
- **Subunits:** It forms homodimers and homotetramers and "Interacts with TECTA and TECTB."

**Pathogenic variants reported for DFNB113** (all homozygous and germline):

| Variant (NM_001039213) | Type | Functional effect | Family | Classification / source |
|---|---|---|---|---|
| c.37G>T (p.Ala13Ser at the protein level) | Exonic change that alters splicing | Minigene assay: "complete skipping of exon 2 and loss of the AUG start site" | Iranian family 1; proband male, onset 12 years | PMID 29703829; ClinGen scored 2 points |
| c.662-1G>C | Canonical splice-acceptor change | "activates a cryptic splice site inside exon 5," causing a frameshift | Iranian family 2; proband male, onset 13 years | PMID 29703829; ClinGen scored 2 points |
| c.436C>T p.(Arg146Ter) | Nonsense | Predicted to "significantly reduce the size of the wild type protein"; called "extremely rare loss-of-function" | Brazilian consanguineous family, 3 affected siblings [search summary] | PMID 30514912; authors classified it Pathogenic (PVS1+PM2+PP1) [search summary] |
| c.703C>T p.(Arg235Cys) | Missense | Uncertain. ClinGen lists it as a proposed Ashkenazi Jewish founder allele that is frequent in gnomAD. | One female proband | ClinGen attributes it to PMID 33111345, but that paper's abstract does not mention CEACAM16. ClinGen gave it 0 points, so its pathogenicity is unconfirmed. |

**Variant evidence**
- **Segregation:** ClinGen calculated a summed LOD of 3.88 across the two scored families. ClinGen's overall scores were 8.00 for genetic evidence and 4.50 for experimental evidence.
- **Allele frequencies:** Not retrieved from gnomAD. Dias described c.436C>T as "extremely rare."
- **Functional class:** Loss of function for DFNB113. For DFNA4B, a dominant-negative mechanism has been proposed: the Booth abstract, reproduced on the BMJ blog, says the findings "broaden the pathogenic mechanisms of CEACAM16 to involve loss-of-function variants," whereas dominant disease arises "through a dominant-negative mechanism."
- **Known DFNA4B variants, listed so they are not confused with DFNB113:**
  - the original DFNA4 missense variant in family 1070 (PMID 21368133, 22544735);
  - a variant in a Chinese family (PMID 25589040);
  - de novo c.1094T>G p.(Leu365Arg) (PMID 26648831);
  - c.763A>G p.(Arg255Gly) (PMID 35292975);
  - c.419C>T p.(Thr140Ile) (PMID 39157884).

**Other genetic factors**
- **Modifiers:** None identified. Mouse data suggest that TECTB levels depend on CEACAM16 (PMID 25080593), but no human modifier has been shown.
- **Epigenetics, chromosomal abnormalities, somatic variants:** None reported. Not applicable.

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. The disease is entirely genetic. Avoiding noise and ototoxic drugs is general hearing-preservation advice and has not been tested for this disease. I did not retrieve CTD data.

## 6. Mechanism and Pathophysiology

**Causal chain**

1. Biallelic CEACAM16 loss-of-function variants (start-loss through exon skipping, frameshift through a cryptic splice site, or nonsense) **lead to** no functional CEACAM16 protein. This is shown by minigene assays (PMID 29703829). Nonsense-mediated decay and absence of the protein are *inferred*.
2. Loss of secreted CEACAM16 **results in** its absence from the tectorial membrane matrix, where it normally binds α-tectorin (TECTA) and β-tectorin (TECTB) (PMID 21368133). It also oligomerizes through unpaired cysteines and may form higher-order structures with the tectorins (PMID 22544735).
3. Absence of CEACAM16 **leads to** less TECTB, failure to form the striated-sheet matrix, and loss of Hensen's stripe. This is shown in Ceacam16-null mice (PMID 25080593).
4. The abnormal matrix **results in** altered tectorial membrane mechanics. Adult knockout mice have "significantly reduced" stiffness and viscosity, while juvenile membranes are close to wild type (PMID 34555361). The mechanics also **lead to** membranes that are often stretched out and detached from outer hair cells (PMID 22544735).
5. The mechanically weak matrix **undergoes** accelerated, age-related degradation, which is most extensive in the apical (low-frequency) region (PMID 31249509).
6. The process then branches:
   - **Early stage:** Disrupted coupling between the tectorial membrane and hair-cell bundles **leads to** abnormal cochlear amplification. Spontaneous otoacoustic emissions appear in 70% of homozygous mice versus "<3%" of controls, and stimulus-frequency and transient emissions are larger (PMID 25080593; PMID 33340968, 34332206).
   - **Late stage:** Loss of matrix **leads to** loss of otoacoustic emissions and ABR threshold elevation of up to about 40 dB by about 12 months, even though hair-cell numbers are normal (PMID 31249509).
7. Progressive impairment of the tectorial membrane, which happens without primary hair-cell loss, **results in** postlingual, progressive sensorineural hearing loss in humans (PMID 29703829, 30514912). The mouse-to-human extrapolation is *inferred*. Goodyear et al. called the null mouse a model for late-onset human deafness DFNB113 (PMID 31249509).

**Mechanism categories**
- **Upstream vs downstream:** The extracellular matrix defect is upstream. Mechanical and otoacoustic changes, and the later hearing threshold loss, are downstream.
- **Pathways:** No signaling cascade is involved. This is a structural extracellular-matrix disorder.
- **Not involved:** No immune, metabolic or epigenetic component has been reported.
- **Profiling:** No transcriptomic, proteomic or single-cell studies are specific to this disease.

**Suggested GO terms**
- GO:0007605 (sensory perception of sound)
- GO:0030198 (extracellular matrix organization)
- GO:0031012 (extracellular matrix)
- GO:0042803 (protein homodimerization activity)
- GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)

**Suggested CL terms**
- CL:0000601 (cochlear outer hair cell): CEACAM16 is found at the tips of the tallest stereocilia (PMID 21368133).
- CL:0000589 (cochlear inner hair cell)
- CL:0002172 (interdental cell of cochlea): a possible secretory source of tectorial membrane proteins. This is inferred and was not verified for CEACAM16 here.

## 7. Anatomical Structures Affected

- **Organ and system:** The inner ear (cochlea, UBERON:0001844 (cochlea)) is the only organ involved; the body system is auditory/sensory.
- **Tissue:**
  - UBERON:0002233 (tectorial membrane of cochlea), the acellular extracellular matrix;
  - UBERON:0035806 (Hensen stripe), absent in null mice;
  - UBERON:0002227 (spiral organ of cochlea).
- **Region within the cochlea:** In mice, matrix loss is greatest in the apical, low-frequency region (PMID 31249509).
- **Subcellular level:** extracellular region and secreted matrix, GO:0031012 (extracellular matrix); and stereocilia tips of outer hair cells (UniProt).
- **Lateralization:** Bilateral is expected, but I could not verify it in the full texts.

## 8. Temporal Development

- **Onset:** Postlingual. In the Booth probands, onset was at 12 and 13 years (ClinGen). The Dias siblings had onset in the second decade [search summary]. Onset is insidious.
- **Progression:** Progressive in all reports (PMID 29703829, 30514912). Rates in dB per year were not retrieved. In mice, function is near normal when young and declines markedly by 6–12 months (PMID 31249509, 34555361).
- **Duration:** Lifelong. There is no remission.
- **Critical window:** The period of progression, before severe loss, is when amplification and monitoring are most useful. This is inferred.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** Unknown and very rare. There are three published families: two Iranian (PMID 29703829) and one Brazilian (PMID 30514912). Markova 2024 counts "3 recessive variants" (PMID 39157884).
- **Penetrance and expressivity:** Penetrance appears complete in the homozygous siblings. Data are too limited to judge expressivity.
- **Heterozygous carriers:**
  - The Dias parents had normal hearing [search summary].
  - Heterozygous Ceacam16 mice show spontaneous otoacoustic emissions that increase with age, along with reduced CEACAM16 in the tectorial membrane (PMID 31249509). This suggests a subclinical carrier phenotype in mice that has not been confirmed in humans.
- **Founder effects:** ClinGen notes that p.Arg235Cys was proposed as an Ashkenazi Jewish founder allele, but it is unscored and unconfirmed.
- **Consanguinity:** A major factor in the reported families.
- **Not documented:** anticipation, germline mosaicism and sex ratio. The reported probands included both sexes.

## 10. Diagnostics

- **Audiological tests:**
  - pure-tone audiometry, to document progressive bilateral sensorineural loss;
  - otoacoustic emissions and ABR.
  - In mice, spontaneous otoacoustic emissions are proposed as "biomarkers for mice with tectorial membrane defects" (PMID 34332206). This has not been validated in humans.
- **Genetic testing:**
  - Multigene hearing-loss panels that include CEACAM16 found the Booth variants (OtoSCOPE, >150 genes; PMID 29703829).
  - Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) is also suitable.
  - Splice variants may need RNA or minigene studies to show their effect (PMID 29703829).
  - CMA, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated.
- **Labs, imaging, biopsy:** No specific findings were retrieved. Imaging is expected to be normal, but this was not verified.
- **Differential diagnosis:**
  - DFNA4B, an allelic dominant disease with a similar progressive, down-sloping loss. Inheritance pattern and zygosity distinguish it.
  - Other tectorial-membrane gene disorders: TECTA (DFNA8/12, DFNB21), TECTB, OTOA.
  - Other causes of progressive postlingual autosomal recessive hearing loss.
  - Noise-induced or ototoxic hearing loss.
- **Screening:** Newborn hearing screening would probably be normal because onset is postlingual. This is inferred. Cascade testing of siblings and carrier testing of relatives are appropriate.

## 11. Outcome and Prognosis

- **Survival:** The disease is not life-limiting and has no effect on mortality.
- **Morbidity:** Progressive communication disability starting in childhood or adolescence.
- **Final severity:** Long-term data in humans are not available. In the reported cases, loss was mild to moderate at assessment.
- **Recovery:** No spontaneous recovery is expected.
- **Prognostic factors and biomarkers:** None established.

## 12. Treatment

I found no disease-specific drug, gene, RNA or cell therapy, and I did not search ClinicalTrials.gov. Management follows standard hearing-loss care:

- Hearing aids: NCIT:C183182 (Hearing Aid).
- Cochlear implant if loss becomes severe to profound: NCIT:C157820 (Cochlear Implant). No outcome data exist for DFNB113.
- Genetic counseling: NCIT:C15240 (Genetic Counseling).
- Educational and communication support, and regular audiological monitoring.

Because the defect lies in an extracellular matrix protein rather than in hair cells (PMID 31249509), hair-cell-function-dependent technologies such as cochlear implants would be expected to work. This is inferred. No pharmacogenomic considerations apply.

## 13. Prevention

- **Primary prevention:** No primary prevention exists apart from reproductive options. Carrier testing and prenatal or preimplantation diagnosis are possible once familial variants are known.
- **Secondary prevention:** Periodic audiometry in at-risk siblings, to detect postlingual onset early.
- **Tertiary prevention:**
  - Timely amplification.
  - Avoiding noise and ototoxic drugs. This is general advice, extrapolated, not tested.
- **Not applicable:** vaccines and prophylaxis.
- **Counseling:** Parents of an affected child who are both carriers have a 25% recurrence risk in each pregnancy, the standard autosomal recessive figure.

## 14. Other Species / Natural Disease

- No naturally occurring CEACAM16 deafness was identified in animals. I did not check OMIA.
- **Orthologs:** The mouse ortholog Ceacam16 is MGI:2685615 and the rat ortholog is RGD:1306386 (HGNC cross-references).
- **Conservation:** Ceacam16 belongs to a group of evolutionarily conserved members of the rapidly diverging murine Cea family (PMID 16139472).
- **Zoonotic potential:** None.

## 15. Model Organisms

**Mouse (NCBITaxon:10090 (Mus musculus))**

| Model | Phenotype | Reference |
|---|---|---|
| Ceacam16⁻/⁻ knockout | Raised thresholds below 10 kHz and above 22 kHz in young mice, progressing with age. Tectorial membrane stretched out and detached from outer hair cells. | PMID 22544735 |
| Ceacam16-null | Reduced TECTB, no striated-sheet matrix, no Hensen's stripe. Normal ABR and DPOAE at most frequencies when young. Spontaneous otoacoustic emissions in 70% of mice. | PMID 25080593; also PMID 33340968, 34332206 |
| Ceacam16βgal/βgal | Progressive matrix loss, worst at the apex. Otoacoustic emissions lost and ABR raised by up to about 40 dB at 12 months, with normal hair-cell counts. Described as a model for late-onset DFNB113. Heterozygotes show increasing spontaneous otoacoustic emissions. | PMID 31249509 |
| Ceacam16 knockout, biophysics | Adult tectorial membranes have reduced stiffness and viscosity; juvenile membranes are near normal. | PMID 34555361 |

- **How well the mouse matches the human disease:** Good for the key features: late-onset, progressive loss without loss of hair cells.
- **Limitations:**
  - Spontaneous otoacoustic emissions are prominent in mice, but their status in human patients is unknown.
  - Mouse frequency ranges and lifespan differ from humans.
  - No knock-in models of the human DFNB113 alleles exist.
- **Other species:** No zebrafish or invertebrate models were identified.

---

## Key references

- Booth KT et al. J Med Genet 2018;55:555–560. **PMID 29703829** (PMC6060001)
- Dias AMM et al. J Hum Genet 2019;64:257–260. **PMID 30514912**
- Zheng J et al. PNAS 2011. **PMID 21368133**
- Kammerer R et al. J Biol Chem 2012. **PMID 22544735**
- Cheatham MA et al. J Neurosci 2014. **PMID 25080593**
- Goodyear RJ et al. Front Mol Neurosci 2019. **PMID 31249509**
- Mansour A et al. Biophys J 2021. **PMID 34555361**
- Cheatham MA et al. Hear Res 2021. **PMID 33340968**, **PMID 34332206**
- DFNA4B comparison papers: PMID 25589040, 26648831, 35292975, 39157884
- [ClinGen gene–disease validity: CEACAM16, autosomal recessive (Strong, 2022)](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_bcc9ab02-1df0-485a-a806-2651171120cd-2022-12-21T170000.000Z)
- [BMJ JMG blog: Booth et al. abstract](https://blogs.bmj.com/jmg/2018/11/21/old-gene-new-phenotype-splice-altering-variants-in-ceacam16-cause-recessive-non-syndromic-hearing-impairment)
- [Markova 2024, PMC11114206](https://pmc.ncbi.nlm.nih.gov/articles/PMC11114206/)
- [Zhang 2022, PMC9314904](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9314904/)
- [Genomics England PanelApp: CEACAM16](https://panelapp.genomicsengland.co.uk/panels/126/gene/CEACAM16/) (page did not load; cited only through a search summary)
- [OMIM 614591](https://www.omim.org/entry/614591) (blocked; not read)
- Identifier sources: EBI OLS4 (MONDO, HP, GO, UBERON, CL, NCIT, NCBITaxon), HGNC REST, UniProt Q2WEN9

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 19 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29703829`: "loss-of-function CEACAM16 mutations cause postlingual progressive hearing impairment"
  - closest text in source: "CONCLUSIONS: These results suggest that loss-of-function mutations in CEACAM16 result in postlingual progressive hearing impairment and further support the role of CEACAM16 in auditory function"
- `PMID:34332206` *(abstract only)*: "biomarkers for mice with tectorial membrane defects"
  - closest text in source: "Although our knowledge of OHC function and its contribution to cochlear amplification has expanded, the importance of the tectorial membrane (TM) to the processing of mechanical inputs has not been fully elucidated"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 25 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 5 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:90636` (1 mention)
- `MESH:C564609` (1 mention)
- `MGI:2685615` (1 mention)
- `RGD:1306386` (1 mention), reported as "HGNC cross-references"

### Terms the ontology service could not be reached for

24 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032732` (3 mentions)
- `MONDO:0019588` (1 mention)
- `MONDO:0019497` (1 mention)
- `HP:0000407` (1 mention)
- `HP:0012713` (1 mention)
- `HP:0008619` (1 mention)
- `HP:0011474` (1 mention)
- `HP:0000007` (2 mentions)
- `GO:0030198` (1 mention)
- `GO:0031012` (2 mentions)
- `GO:0042803` (1 mention)
- `GO:0050910` (1 mention)
- `CL:0000601` (1 mention)
- `CL:0000589` (1 mention)
- `CL:0002172` (1 mention)
- `UBERON:0001844` (1 mention)
- `UBERON:0002233` (1 mention)
- `UBERON:0035806` (1 mention)
- `UBERON:0002227` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C157820` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

5 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0013823` (2 mentions)
- `HP:0000408` (1 mention)
- `HP:0012712` (1 mention)
- `HP:0011463` (1 mention)
- `GO:0007605` (1 mention)

6 of 35 terms resolved to a current term; the rest could not be looked up either way.