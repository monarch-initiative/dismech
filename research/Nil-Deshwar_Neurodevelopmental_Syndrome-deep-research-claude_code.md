---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-12T15:03:14.973795'
end_time: '2026-12-12T15:07:41.055137'
duration_seconds: 266.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nil-Deshwar Neurodevelopmental Syndrome
  mondo_id: MONDO:0979246
  category: ''
  causal_genes: DOT1L
  omim_id: OMIM:621265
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
  - claude-opus-5-5
  web_search_requests: 5
  num_turns: 13
  total_cost_usd: 0.8267279650000001
  session_id: 0a80f358-cd15-42a4-9239-c506ae4b1896
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 78
  retrieval_calls: 76
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 5
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:37827158
  - PMID:40494548
  relevance_assessed: 9
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 44
  not_configured: 4
  not_configured_terms:
  - OMIM:621265
  - MIM:621265
  - DOID:0070652
  - MGI:2143886
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nil-Deshwar Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0979246 (if available)
- **Causal gene(s):** DOT1L
- **OMIM:** OMIM:621265
- **Synonyms:** not recorded
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nil-Deshwar Neurodevelopmental Syndrome** covering all of the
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

I'm looking up ontology identifiers, the Brain paper's PMID, and data on mouse models and DOT1L inhibitors. After that I'll write the report.

# Nil-Deshwar Neurodevelopmental Syndrome (NDNS; DOT1L-related): research report

**How this report was scoped.** It covers the disease identified by MONDO:0979246 (Nil-Deshwar neurodevelopmental syndrome) and OMIM:621265. The causal gene is **DOT1L** (HGNC:24948 (DOT1L); NCBI Gene 84444), which encodes the only known histone H3 lysine-79 (H3K79) methyltransferase.

- **Defining cohort.** OMIM:621265 and MONDO define the disease from the gain-of-function (GoF) missense cohort of Nil et al. 2023 (PMID 37827158).
- **Related loss-of-function work.** A second study (Maroni et al., *Brain* 2025/2026; PMID 40494548, as listed in the ZFIN record) describes a monoallelic, mostly loss-of-function (LoF) DOT1L cohort. The authors call it a neurodevelopmental disorder too. Whether OMIM includes LoF cases under 621265 is unconfirmed, because the OMIM page returned HTTP 403. I report the LoF data separately and label it.

**Limits of what I could retrieve:**
- **OMIM and MalaCards.** Both returned HTTP 403. OMIM content is quoted second-hand, through FlyBase and search snippets.
- **Nil et al. 2023.** Table 1 was behind a CAPTCHA, so per-patient HGVS c. nomenclature was not obtained. Part of the Results and Discussion came only as a summary.
- **Maroni et al.** Roughly the last quarter of the paper (Discussion and later results) was not read verbatim.

I did not run direct PubMed or ClinVar API queries; my shell access was restricted.

---

## 1. Disease information

**Overview.** NDNS is an autosomal dominant neurodevelopmental disorder caused by de novo heterozygous variants in DOT1L.
- OMIM, as relayed by FlyBase, says: "Nil-Deshwar neurodevelopmental syndrome (NDNS) is caused by heterozygous mutation in the DOT1L gene" ([FlyBase FBhh0001545](https://flybase.org/reports/FBhh0001545), citing MIM:621265, dated 2025-07-30).
- The core features are global developmental delay, intellectual disability, poor or absent speech, hypotonia and feeding difficulties. A variable set of congenital anomalies affects the brain, heart and urogenital tract ([OMIM 621265](https://omim.org/entry/621265), via search snippet).
- The Disease Ontology definition reads: "A syndrome characterized by a range of congenital anomalies and central nervous system dysfunction…". It names a heterozygous DOT1L mutation at 19p13 as the material basis ([MGI/DO DOID:0070652](https://www.informatics.jax.org/disease/OMIM:621265)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0979246 (Nil-Deshwar neurodevelopmental syndrome) |
| OMIM (phenotype) | 621265 |
| OMIM (gene) | 607375 (DOT1L) |
| Disease Ontology | DOID:0070652 |
| MedGen | 1876470 |
| UMLS | C6012751 |
| Orphanet | None found |
| ICD-10 / ICD-11 | No specific code. Coding would use a general category, such as ICD-10 F88 or Q87.8, by convention; not verified. |
| MeSH | No specific heading |

MONDO cross-references were retrieved through EBI OLS4.

**Synonyms**
- NDNS
- "Neurodevelopmental disorder with global developmental delay, DOT1L-related"
- "Nil-Deshwan neurodevelopmental syndrome", a misspelling used by FlyBase ([FlyBase](https://flybase.org/reports/FBhh0001545))

MONDO lists no synonyms.

**Source type.** Everything is aggregated from published case series. These were collected through the Undiagnosed Diseases Network (UDN), the SickKids Complex Care genomics project and GeneMatcher (PMID 37827158). There are no EHR or registry data.

## 2. Etiology

**Causal factors.** The disease is genetic: heterozygous de novo missense variants in DOT1L that increase H3K79 methyltransferase output (gain of function). Nil et al. state: "Our data support that de novo missense variants in DOT1L cause a KMT disorder through a gain-of-function mechanism" (PMID 37827158).

**Genetic risk factors**
- The only established risk factor is a pathogenic DOT1L variant (section 4).
- Maroni et al. argue that monoallelic **partial loss** of DOT1L causes a related neurodevelopmental disorder. They found 13/16 missense variants, 1 in-frame deletion, 1 frameshift and 1 nonsense variant (PMID 40494548; [Brain](https://academic.oup.com/brain/article/149/1/343/8159995)).

**Environmental risk factors, protective factors and gene–environment interactions.** None reported. None are expected for a de novo Mendelian disorder.

**Protective or modifier alleles.** None identified in humans. In Drosophila, *gpp* alleles modify other disease models: they exacerbate Huntington's disease, tauopathy, cancer and AML models ([FlyBase](https://flybase.org/reports/FBhh0001545)). These are model-organism findings that do not concern NDNS.

## 3. Phenotypes

The frequencies below come from two sources:
- **GoF cohort:** Nil et al. 2023 (n=9; PMID 37827158). OMIM summarizes 8 patients; the reason for the difference is unknown.
- **LoF / monoallelic cohort:** Maroni et al. (n=16; PMID 40494548).

Some GoF counts came from a summary of the paper rather than verbatim text.

| Phenotype | HPO | GoF frequency (Nil 2023 / OMIM) | LoF-cohort frequency (Maroni) | Notes |
|---|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 9/9 (OMIM: 8/8; severe in 4) | Motor delay 9/16 | Universal in GoF; onset in infancy |
| Intellectual disability | HP:0001249 (Intellectual disability) | Reported "GDD/ID" in all probands | 4/16 | Abstract: "All probands had some degree of global developmental delay/intellectual disability" |
| Speech/language delay | HP:0000750 (Delayed speech and language development) | 7 with details | 13/16 | — |
| Absent speech | HP:0001344 (Absent speech) | 2 non-verbal | — | — |
| Hypotonia | HP:0001290 (Generalized hypotonia) | 5/9 (OMIM: 4/8) | Not reported in text read | — |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | OMIM: 6/8 | — | — |
| Brain anomalies | HP:0012443 (Abnormal brain morphology) | 7 | — | MRI specifics not retrieved |
| Cardiac anomalies | HP:0001626 (Abnormality of the cardiovascular system) | 5 | — | Congenital anomaly |
| Urogenital anomalies | HP:0000119 (Abnormality of the genitourinary system) | 5 | — | — |
| Postnatal microcephaly | HP:0005484 (Secondary microcephaly) | 5 | — | Postnatal onset |
| Short stature | HP:0004322 (Short stature) | 4 | — | — |
| Joint/hip laxity | HP:0001382 (Joint hypermobility) | 3/9 | — | — |
| Ophthalmologic features | HP:0000478 (Abnormality of the eye) | 3/9 | — | — |
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | 3/9 | — | — |
| Craniofacial dysmorphism | HP:0001999 (Abnormal facial shape) | Not quantified | 14/16 | Maroni: "non-specific", with "no recognizable pattern" |
| Midface hypoplasia | HP:0011800 (Midface retrusion) | — | Included in the 14/16 | — |
| Autism | HP:0000717 (Autism) | — | 4/16 | — |
| Seizures | HP:0001250 (Seizure) | Not retrieved | 3/16 | — |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | — | Listed in figure; count not retrieved | — |

**Onset, severity and course.**
- The disorder is congenital. Developmental delay appears in infancy.
- Severity varies from mild to severe; OMIM reports severe GDD in 4 of 8.
- No progression or regression has been reported. The course appears to be a static neurodevelopmental one, an inference from the case-series design.

**Quality of life.** No QoL instruments (EQ-5D, PedsQL and so on) have been applied in published reports. The likely burdens come from ID and absent speech, feeding difficulty requiring support, and surgical or medical management of cardiac and urogenital anomalies. These are inferred, not measured.

## 4. Genetic and molecular information

**Gene.** DOT1L (HGNC:24948 (DOT1L); OMIM 607375; chromosome 19p13.3).
- The reference transcript is NM_032482.3, "which encodes the canonical full-length DOT1L isoform" (PMID 37827158).
- Domains: the DOT1 catalytic domain spans residues 16–330. A coiled-coil region contains an RNAPII-CTD-binding patch (residues 618–627). The C-terminus is disordered (PMID 37827158, summary).

**GoF variants (NDNS; Nil 2023).** There are seven distinct de novo heterozygous missense variants in nine individuals.

| Variant | Location | Recurrence and functional findings | Source |
|---|---|---|---|
| p.Cys45Gly | Catalytic domain | — | Verbatim in paper; modelled in flies |
| p.Thr100Met | Catalytic domain | — | FlyBase allele list |
| p.Glu123Lys | Catalytic domain | Recurrent in 3 families. Gives about a 4-fold H3K79me increase in HEK293T cells. In the LoF study's in vitro assay it also increased activity, "as previously reported" | — |
| p.Glu129Lys | Catalytic domain | — | — |
| p.Arg292Cys | Catalytic domain | Did not raise methylation in flies, and FlyBase records it as "not modelling" the disease. Maroni found reduced in vitro activity, so this variant's mechanism is ambiguous | — |
| p.Leu626Val | RNAPII-CTD-binding coiled-coil patch | — | — |
| p.Arg853Cys | Disordered region | Non-significant H3K79me increase | — |
| p.Lys1025Met | Disordered region | — | — |

FlyBase lists eight variant names in total (the seven above plus p.Arg853Cys) because its allele list includes p.Thr100Met while the PMC summary did not show it. The exact set of seven variants should be reconciled with Table 1 of Nil et al. 2023, which I could not open.

- **ACMG/ClinVar classification:** not retrieved.
- **Population frequency:** all variants were reported as de novo and rare. gnomAD constraint is LoF pLI 1.0, LoF o/e 0.046 and missense Z 2.72 (PMID 37827158).
- **Origin:** germline, de novo. The summary noted one family with unknown inheritance. Mosaicism was not discussed.
- **Argument against haploinsufficiency for the GoF cohort.** The authors cite 40 DGV individuals with DOT1L deletions and two gnomAD stop-gain carriers. They write: "Therefore, we hypothesize that DOT1L variants harbored by the individuals may be gain-of-function mutations."

**LoF / monoallelic variants (Maroni et al.)**
- Missense: p.D157N, p.G137R, p.E134K, p.D189N, p.S269L, p.P332R, plus the previously reported p.R292C and p.E123K.
- Truncating: nonsense p.Q598\* and frameshift p.L1067Dfs\*66. Both are predicted to undergo nonsense-mediated decay and to truncate DOT1L upstream of its nuclear localisation sequences.
- "all but two of the missense variants (11/13) were within the catalytic domain."
- Inheritance: de novo 10/16, maternal 1/16, unknown 5/16. The authors note: "we cannot rule out the possibility of incomplete penetrance."
- They report gnomAD LOEUF 0.32 (PMID 40494548).

**Functional consequence.** The data point to a bidirectional dosage model:
- **NDNS variants (Nil cohort):** gain of function, with increased H3K79 methylation.
- **Variants such as p.D157N:** loss of function. In patient fibroblasts, all three H3K79 methylation states (me1, me2, me3) were decreased.

**Modifier genes.** None known.

**Epigenetics.** The disease is a primary chromatin-modifier ("KMT") disorder. FlyBase reports that Nil et al. describe a DOT1L-specific blood DNA-methylation signature. The paper's Methods include a DNAm analysis, from which p.Cys45Gly and p.Lys1025Met were excluded for technical reasons. Details of the signature, and whether it is validated as an episignature, were not retrieved.

**Chromosomal abnormalities.** None are causal. DGV lists DOT1L deletions in apparently unaffected individuals (cited in PMID 37827158).

## 5. Environmental information

None. No environmental, lifestyle or infectious contributors are known or expected.

## 6. Mechanism and pathophysiology

**Causal chain for NDNS (gain of function)**

1. A de novo heterozygous missense variant arises in DOT1L, mostly in the catalytic domain (residues 16–330), with others in the coiled-coil or disordered regions. *Human genetic evidence.*
2. → The variant **leads to** increased methyltransferase output of DOT1L. DOT1L uses S-adenosyl-L-methionine (CHEBI:15414 (S-adenosyl-L-methionine)) as its methyl donor and acts through GO:0031151 (histone H3K79 methyltransferase activity). *Shown in flies and in HEK293T cells:* human reference DOT1L raised fly H3K79me 4.41-fold, the variants raised it further, and p.Glu123Lys raised it about 4-fold in HEK293T cells.
3. → Global H3K79 hypermethylation on chromatin (GO:0000785 (chromatin), GO:0005634 (nucleus)) **is expected to result in** misregulated transcription elongation by RNA polymerase II (GO:0034243 (regulation of transcription elongation by RNA polymerase II)). *This step is inferred from DOT1L biology.* The p.Leu626Val variant lies in the RNAPII-CTD-binding patch, which suggests a branch in which RNAPII coupling is altered.
4. → Misregulated developmental transcription in neurons and in other progenitors **results in** abnormal development. *Shown in flies:* overexpressing variant DOT1L under the *gpp* driver reduced viability, and p.Glu123Lys and p.Glu129Lys gave the most severe effects, with wing defects at over 95% penetrance. Which human gene targets are affected is undetermined.
5. → Clinical outcome:
   - **(a) Neural branch:** abnormal brain development and function cause GDD/ID, absent speech, hypotonia and microcephaly.
   - **(b) Somatic branch:** disrupted organogenesis causes cardiac, urogenital, ocular and auditory anomalies.

   *This step is inferred.*

**Causal chain for the related LoF disorder (Maroni et al.; reported separately)**

1. A monoallelic LoF variant (destabilizing catalytic missense, nonsense or frameshift) occurs.
2. → It **leads to** reduced H3K79me1, me2 and me3, shown in patient fibroblasts with p.D157N and in the cortex of Dot1l+/- mice by H3K79me2 ChIP-seq.
3. → It **leads to** downregulation of synaptic genes in excitatory neurons:
   - In primary neurons with Dot1l knockdown, about 1,050 genes went down and 677 up. Downregulated genes included Gria2 and Grin1 (GO:0035249 (synaptic transmission, glutamatergic)).
   - In heterozygous cortex by single-nucleus RNA-seq, 880 genes went down in excitatory clusters, with sex-specific effects.
4. → It **results in** reduced dendritic arborization (GO:0048812 (neuron projection morphogenesis)), reduced GluA2 protein and reduced burst firing on multielectrode arrays.
5. → It **results in** altered behaviour. *Zebrafish:* exaggerated sensorimotor responses. *Mice:* delayed developmental milestones and altered ultrasonic vocalisations.
6. → Humans develop language and motor delay, craniofacial anomalies, autism or ADHD and seizures.

The authors conclude: "Overall, we define how DOT1L loss leads to neurological dysfunction" (PMID 40494548).

**Interpretation.** Both increased and decreased H3K79 methylation appear harmful to neurodevelopment, with H3K79 dosage as the upstream variable. Nil et al. also showed that knocking down Dot1l in mouse primary neurons reduced axon and neurite length (PMID 37827158).

**Checklist of other mechanism categories**
- **Pathways:** chromatin modification and transcription elongation. DOT1L's established role in KMT2A (MLL) fusion leukaemia is background biology, not part of NDNS.
- **Immune, metabolic and tissue-damage mechanisms:** none reported.
- **Omics:** transcriptomics only, from the LoF mouse and neuron studies. No proteomics, metabolomics or spatial data.

**Cell types:** CL:0000540 (neuron) and CL:0000679 (glutamatergic neuron) in the LoF model; CL:0000057 (fibroblast) for patient cells.

## 7. Anatomical structures affected

- **Primary:** UBERON:0001017 (central nervous system), UBERON:0000955 (brain) and UBERON:0000956 (cerebral cortex), where the mouse transcriptomic work was done.
- **Secondary or congenital:** UBERON:0000948 (heart), the genitourinary tract, the eye and the inner ear (sensorineural hearing loss).
- **Subcellular:** nucleus and chromatin (GO:0005634 (nucleus), GO:0000785 (chromatin)).
- **Laterality:** not applicable or not reported.

## 8. Temporal development

- **Onset:** congenital anomalies are present at birth, and developmental delay becomes apparent in infancy. Microcephaly is postnatal.
- **Course:** described as static and lifelong. No natural-history studies, staging, remission or regression data exist.
- **Critical window:** inferred to be embryonic and early postnatal brain development. In mice, phenotypes of Dot1l+/- pups appear in the early postnatal period (PMID 40494548).

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Variants in the GoF cohort are de novo. One maternally inherited variant appears in the LoF cohort.
- **Penetrance:** complete in reported de novo cases. Incomplete penetrance cannot be excluded for LoF variants (PMID 40494548).
- **Expressivity:** variable.
- **Not reported:** anticipation, founder effects, a role for consanguinity, carrier frequency and germline mosaicism. Germline mosaicism is a theoretical recurrence risk for de novo disorders.
- **Epidemiology:** about 9 GoF and 16 monoallelic or LoF patients are published, together roughly 25. One variant, p.E123K, appears in both papers, so the two counts overlap. The patients are geographically diverse (North America, Europe, Chile and elsewhere). Prevalence and incidence are unknown.
- **Sex ratio:** not reported for the GoF cohort. The LoF cohort was 12 female to 4 male, which the authors call "suggestive of possible sex bias" but underpowered.

## 10. Diagnostics

**Genetic testing.** Exome or genome sequencing is the way to diagnose this disorder; all cases were found through ES/GS in undiagnosed-disease programmes. DOT1L is not yet routinely included on ID panels, which is an inference.
- Chromosomal microarray, karyotype and FISH are not informative, because the variants are single-nucleotide changes.
- Mitochondrial DNA and repeat-expansion testing are not relevant.

**Supporting tests**
- Brain MRI: anomalies in about 7/9.
- Echocardiography, renal and urogenital ultrasound, audiology and ophthalmology, given the congenital-anomaly profile.
- EEG if seizures occur.
- No standardized clinical criteria exist.

**Variant interpretation**
- Functional assays: H3K79 methylation by western blot in cells, and the Drosophila *gpp* assays.
- A possible blood DNA-methylation signature, which is unvalidated in the sources I retrieved.
- Distinguishing GoF from LoF matters: catalytic-domain missense variants can go either way (p.E123K increases activity; p.D157N and p.R292C decrease it in vitro).

**Differential diagnosis.** Other chromatin-modifier or KMT neurodevelopmental disorders with GDD and multiple congenital anomalies; also syndromic ID with cardiac and genitourinary anomalies of other causes. I did not retrieve a source-based list of distinguishing features.

**Screening.** None (no newborn or carrier screening).

## 11. Outcome and prognosis

No data are available on survival, life expectancy or mortality. Morbidity comes from ID and speech impairment, feeding difficulties and the complications of congenital anomalies. No prognostic factors or biomarkers have been established. The fly data hint at variant-dependent severity: p.Glu123Lys and p.Glu129Lys were most severe and p.Leu626Val moderate (PMID 37827158). This has not been validated clinically.

## 12. Treatment

- **No disease-specific therapy** exists. Management is supportive and multidisciplinary:
  - developmental services
  - speech-language therapy (NCIT:C159273 (Speech Language Therapy))
  - physical therapy (NCIT:C15302 (Physical Therapy))
  - occupational therapy (NCIT:C121351 (Occupational Therapy))
  - feeding support
  - cardiac, urological, audiological and ophthalmological management as indicated
  - antiseizure medication when needed
- **Possible targeted therapy (speculative).** For the GoF mechanism, DOT1L inhibitors are a theoretical option. According to a summary of Nil et al., the authors suggest that understanding the mechanism "may allow for the use of specific DOT1L inhibitors"; this is a paraphrase, not a verbatim quote.
  - The clinically tested inhibitor is **pinometostat** (EPZ-5676; CHEBI:230493 (pinometostat); NCIT:C103179 (Pinometostat)).
  - In adult acute leukaemia it "reduces H3K79 methylation" with "modest clinical activity." It was given by continuous IV infusion of 54–90 mg/m²/day, and the maximum tolerated dose was not reached (Stein et al., *Blood* 2018;131:2661–2669, PMID 29724899; NCT01684150).
  - It has never been tested in NDNS. It would be contraindicated in principle for LoF cases, where H3K79 methylation is already reduced.
- **Gene or RNA therapy, cell therapy, clinical trials and pharmacogenomics:** none for this disorder.

## 13. Prevention

- **Primary prevention:** not applicable (de novo).
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)): recurrence risk for parents of a child with a de novo variant is low but includes a small risk from germline mosaicism. An affected individual has a 50% transmission risk (autosomal dominant).
- **Reproductive options:** prenatal testing and preimplantation genetic testing are possible once the familial variant is known.
- **Tertiary prevention:** surveillance for cardiac, urogenital, hearing and vision complications.
- **No** vaccines, prophylaxis or public-health measures apply.

## 14. Other species and natural disease

- No naturally occurring animal disease is reported; I found no OMIA entry.
- **Orthologues:**
  - mouse *Dot1l*: NCBI Gene 208266, MGI:2143886 (NCBITaxon:10090 (Mus musculus))
  - Drosophila *grappa* (*gpp*): NCBI Gene 40793 (NCBITaxon:7227 (Drosophila melanogaster)); FlyBase calls it a one-to-one orthologue
  - zebrafish *dot1l* (NCBITaxon:7955 (Danio rerio))

  The mouse and fly Gene IDs came from esearch hits that were not checked against the gene records.
- **Conservation:** H3K79 methylation by DOT1-family enzymes is conserved from yeast to human. Grappa is "highly divergent from DOT1L" in sequence (PMID 40494548), yet the fly assays still detect GoF effects.
- **Zoonotic potential:** not applicable.

## 15. Model organisms

| Model | Type | Key phenotype | How well it models NDNS | Source |
|---|---|---|---|---|
| *Drosophila gpp* LoF (gpp^XXV, gpp^CR70526-TG4.1) | Mutant or knockdown | Larval lethality, developmental delay, reduced H3K79me | Shows the gene is essential; not a GoF model | PMID 37827158; FlyBase |
| *Drosophila* UAS-human DOT1L reference and variants (C45G, T100M, E123K, E129K, L626V, K1025M) driven by *gpp*-TG4 | Humanized overexpression | Reduced eclosion (≤60% observed/expected), wing vein defects and blistering, increased H3K79me; variants worse than reference | Best GoF model available; non-neural readouts | PMID 37827158 |
| HEK293T cells expressing variants | In vitro | About 4-fold H3K79me increase (E123K) | Biochemical GoF | PMID 37827158 |
| Mouse primary neurons, Dot1l shRNA | In vitro | Shorter axons and neurites (Nil); reduced synaptic gene expression, arborization and firing (Maroni) | LoF model | PMID 37827158; PMID 40494548 |
| *Dot1l*+/- mice | Heterozygous knockout | Reduced cortical H3K79me2; sex-specific excitatory-neuron transcriptional changes; delayed visual placing and negative geotaxis; altered pup vocalisations; normal open field | Models the LoF disorder, not GoF | PMID 40494548 |
| *Dot1l*-/- mice | Knockout | Embryonic lethal (about E10.5–E11.5); heterochromatin defects, aneuploidy and telomere elongation in ES cells | Shows the gene is essential | Jones et al. 2008, PLoS Genet ([PMC2527135](https://pmc.ncbi.nlm.nih.gov/articles/PMC2527135)); PMID not retrieved |
| Zebrafish *dot1l* crispants | F0 CRISPR | Exaggerated motor responses, acoustic hypersensitivity, increased prepulse inhibition | LoF neurobehavioural model | PMID 40494548 |
| Patient fibroblasts (p.D157N) | Primary cells | Reduced H3K79me1, me2 and me3 | LoF | PMID 40494548 |

**Gaps:**
- No knock-in mouse carries an NDNS GoF variant such as p.Glu123Lys.
- MGI lists 0 models directly linked to OMIM:621265.
- No iPSC-derived or organoid models have been reported.

**Resources:** FlyBase FBhh0001545, MGI DOID:0070652, ZFIN (ZDB-PUB-250611-8).

---

### Key evidence quotes
- "The identified DOT1L variants behave as gain-of-function alleles in flies and lead to increased H3K79 methylation levels in flies and human cells." (PMID 37827158)
- "All probands had some degree of global developmental delay/intellectual disability, and most had one or more major congenital anomalies." (PMID 37827158)
- "Our results show that human DOT1L and fly grappa are required for proper development and that de novo heterozygous variants in DOT1L are associated with a Mendelian disease." (PMID 37827158)
- "all but two of the missense variants (11/13) were within the catalytic domain." (PMID 40494548)
- "Overall, we define how DOT1L loss leads to neurological dysfunction." (PMID 40494548)

### Sources
- Nil Z, Deshwar AR, et al. *Am J Hum Genet* 2023;110(11):1919–1937. doi:10.1016/j.ajhg.2023.09.009. PMID 37827158. https://pmc.ncbi.nlm.nih.gov/articles/PMC10645550/
- Maroni MJ, …, Costain G, Korb E. "Loss of DOT1L disrupts neuronal transcription and leads to a neurodevelopmental disorder." *Brain* 2026;149(1):343–359 (online 11 June 2025). doi:10.1093/brain/awaf212. PMID 40494548, per ZFIN; medRxiv preprint PMID 39574879. https://academic.oup.com/brain/article/149/1/343/8159995 ; https://www.zfin.org/ZDB-PUB-250611-8
- OMIM 621265: https://omim.org/entry/621265 (direct access blocked; content via snippets and FlyBase)
- FlyBase FBhh0001545: https://flybase.org/reports/FBhh0001545
- MGI / Disease Ontology: https://www.informatics.jax.org/disease/OMIM:621265
- MalaCards (not accessible): https://www.malacards.org/card/nil_deshwar_neurodevelopmental_syndrome
- Jones B, et al. *PLoS Genet* 2008 (Dot1L knockout): https://pmc.ncbi.nlm.nih.gov/articles/PMC2527135
- Stein EM, et al. *Blood* 2018;131:2661–2669 (pinometostat). PMID 29724899: https://www.ncbi.nlm.nih.gov/pubmed/29724899 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6265654
- Ontology IDs were retrieved from EBI OLS4 (https://www.ebi.ac.uk/ols4) and HGNC REST (https://rest.genenames.org).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37827158` *(abstract only)*: "Our data support that de novo missense variants in DOT1L cause a KMT disorder through a gain-of-function mechanism"
  - closest text in source: "Our results show that human DOT1L and fly grappa are required for proper development and that de novo heterozygous variants in DOT1L are associated with a Mendelian disease."
- `PMID:37827158` *(abstract only)*: "which encodes the canonical full-length DOT1L isoform"
  - closest text in source: "To assess the pathogenicity of the DOT1L variants, functional studies were performed in Drosophila and human cells"
- `PMID:40494548` *(abstract only)*: "all but two of the missense variants (11/13) were within the catalytic domain."
  - closest text in source: "We present a cohort of 16 individuals (12 females, 4 males) with neurodevelopmental disorders and monoallelic DOT1L variants, including a frameshift deletion, an in-frame deletion, a nonsense, and missense variants clustered in the catalytic domain"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 44 |
| Terms named correctly | 44 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621265` (6 mentions)
- `MIM:621265` (1 mention)
- `DOID:0070652` (3 mentions), reported as "Disease Ontology"
- `MGI:2143886` (1 mention)

44 of 49 terms resolved to a current term; the rest could not be looked up either way.