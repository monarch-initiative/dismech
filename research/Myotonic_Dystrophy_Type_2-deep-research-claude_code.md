---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T21:31:58.394181'
end_time: '2026-12-14T21:38:29.020370'
duration_seconds: 390.63
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Myotonic Dystrophy Type 2
  mondo_id: MONDO:0011266
  category: Mendelian
  causal_genes: CNBP
  omim_id: OMIM:602668
  synonyms: CNBP myotonic dystrophy; myotonic dystrophy caused by mutation in CNBP;
    proximal myotonic dystrophy; proximal myotonic myopathy; ricker disease; ricker
    syndrome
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
  web_search_requests: 8
  num_turns: 27
  total_cost_usd: 1.331270455
  session_id: 0229471b-a295-49aa-9f58-fbdced38377f
  stop_reason: end_turn
  permission_denials: 9
  denied_tools:
  - Bash
  - Write
  tool_calls: 165
  retrieval_calls: 156
  assistant_text_blocks: 3
citation_count: 3
reference_validation:
  total_references: 49
  verified: 49
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 23
  quotes_valid: 21
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:19345584
  - PMID:33458578
  relevance_assessed: 49
  on_topic: 44
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 75
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 38
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:606
  - DOID:0050759
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myotonic Dystrophy Type 2
- **MONDO ID:** MONDO:0011266 (if available)
- **Causal gene(s):** CNBP
- **OMIM:** OMIM:602668
- **Synonyms:** CNBP myotonic dystrophy; myotonic dystrophy caused by mutation in CNBP; proximal myotonic dystrophy; proximal myotonic myopathy; ricker disease; ricker syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myotonic Dystrophy Type 2** covering all of the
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

Writing in the working directory instead.

Still collecting sources: the core clinical and mechanism papers are in hand. Next I'm filling the gaps in identifiers, repeat ranges and models.

**Interpretation:** This report covers myotonic dystrophy type 2 (DM2; MONDO:0011266 (myotonic dystrophy type 2); OMIM 602668). DM2 is caused by an expanded CCTG repeat in intron 1 of **CNBP**, which was formerly called ZNF9 (HGNC:13164; gene at 3q21.3).

**Retrieval limits:**
- The full GeneReviews chapter (NCBI captcha), OMIM, Orphanet, MedlinePlus, HGNC REST and ClinicalTrials.gov could not be fetched. GeneReviews content comes only from its abstract/summary (Europe PMC, PMID 20301639).
- Quotes are verbatim from PubMed abstracts retrieved in this session unless marked otherwise.
- Ontology IDs come from EBI OLS4 lookups run in this session.

---

## 1. Disease Information

**Overview.** DM2 is an autosomal dominant, multisystem muscle disease.
- GeneReviews (Kleefeld, Erdmann & Schoser; first posted 2006, revised 2025-09-25; PMID 20301639) describes the core features as myotonia and muscle dysfunction, with fluctuating or episodic muscle pain and proximal and axial weakness. Less common features are posterior subcapsular cataract, cardiac conduction defects, insulin-insensitive type 2 diabetes and other endocrine problems.
- Onset "is typically in the third to fourth decade" (PMID 20301639).
- DM2 "tends to be less severe than myotonic dystrophy type 1 and does not occur in a congenital form" (StatPearls, PMID 32491378).
- DM1 and DM2 "are now called 'spliceopathies' and are mediated by a primary disorder of RNA rather than proteins" (Meola 2020, PMID 33458578).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011266 (myotonic dystrophy type 2) | OLS4 |
| OMIM | 602668 (phenotype); CNBP gene *116955 | GARD record; OMIM mirror in search results |
| Orphanet | ORPHA:606 | GARD JSON (https://rarediseases.info.nih.gov/assets/singles/9728.json); Disease Ontology |
| ICD-10(-CM) | G71.1, which covers myotonic disorders generally, not DM2 specifically | Disease Ontology DOID:0050759 (https://disease-ontology.org/term/DOID:0050759/owl); gesund.bund.de |
| ICD-11 | Not verified in this session | — |
| MedGen | 419137 | https://ncbi.nlm.nih.gov/medgen/419137 |
| GeneReviews | NBK1466 / PMID 20301639 | — |
| Related MONDO terms | MONDO:0008056 (myotonic dystrophy type 1); MONDO:0016107 (myotonic dystrophy), the parent grouping | OLS4 |

**Synonyms:** proximal myotonic myopathy (PROMM); proximal myotonic dystrophy (PDM); Ricker disease/syndrome; CNBP-related myotonic dystrophy; myotonic dystrophy caused by mutation in CNBP.
- The pre-molecular PROMM literature by Ricker et al. described "PROMM is a more benign disorder" and noted that "In PROMM these CTG repeats are normal, and no genetic test is so far available" (Ricker 1999, PMID 10399862).
- Bachinski 2003 (PMID 12970845) confirmed the DM2 (CCTG)n expansion in PROMM/PDM patients.

**Data source type:** The information here is disease-level, aggregated from cohorts, case series, reviews and GeneReviews, not individual EHR data.

## 2. Etiology

**Causal factor.** The cause is genetic: a heterozygous CCTG expansion within the complex repeat motif (TG)n(TCTG)n(CCTG)n of CNBP intron 1.
- Liquori 2001 (PMID 11486088): "DM2 is caused by a CCTG expansion (mean approximately 5000 repeats) located in intron 1" of ZNF9.
- Pathogenic expansions range "from approximately 75 to more than 11,000, with a mean of approximately 5,000 repeats" (PMID 20301639).

**Genetic risk and modifier factors**
- **European founder haplotype** (Bachinski 2003, PMID 12970845): "a single shared haplotype of at least 132 kb among patients from the different populations … these data suggest a single founding mutation in DM2 patients of European origin." The founding event is estimated at about 200–540 generations ago.
- **Further founder-haplotype evidence:**
  - Liquori 2003 (PMID 14505273): "Several conserved haplotypes spanning >700 kb appear to converge into a single haplotype near the repeat tract."
  - Coenen 2011 (PMID 21224892): Dutch patients and a North-African family carry the common European haplotype.
  - Damen 2021 (PMID 34024776): "Twelve patients from India and Suriname, however, carried a haplotype that seems distinct."
- **Premutation pool.** Large uninterrupted (CCTG)22–33 alleles are more unstable than interrupted alleles and have been proposed as a premutation pool for full expansions. This finding is from a search-result summary of a CCTG-allele study (PMC1180607); the PMID was not verified.
- **Allele classes.** Normal alleles are usually interrupted by GCTG/TCTG motifs and have fewer than about 25–26 CCTG units. Alleles of about 25/27–74 units are of uncertain significance (German population study, PMC6020772; Frontiers in Genetics 2021, doi:10.3389/fgene.2021.668094).
- **CLCN1 modifier** (Suominen 2008, PMID 18807109): "The frequency of heterozygous recessive chloride channel (CLCN1) mutations is disproportionally higher (5 %) in currently diagnosed DM2 patients compared to 1.6 % in the control population (p = 0.037)." Co-inherited CLCN1 variants are thought to enhance myotonia.
- **SCN4A modifier.** Proposed from a single patient (Binda 2018, PMID 30038349): "We suggest SCN4A as a modifier factor."

**Environmental risk factors:** No environmental cause has been established. Statins can worsen weakness; GeneReviews lists "cholesterol-lowering medications when associated with increased weakness" among agents to avoid (PMID 20301639).

**Protective factors:**
- Interrupted repeat alleles are thought to stabilize the locus (PMC6020772; Frontiers 2021). This counts only as a protective factor against expansion, not a clinically validated protective variant.
- No environmental protective factors were identified.

**Gene–environment interactions:** No data beyond the drug sensitivities listed under management (Section 12).

## 3. Phenotypes

Frequencies come from the US cohort of Day 2003 (PMID 12601109): "Among affected individuals 90% had electrical myotonia, 82% weakness, 61% cataracts, 23% diabetes, and 19% cardiac involvement."

| Phenotype | HPO | Frequency / characteristics | Source |
|---|---|---|---|
| Myotonia (electrical, clinical) | HP:0002486 (Myotonia) | 90% electrical; can appear in the first decade; often milder than in DM1 | 12601109; 20301639 |
| Proximal weakness | HP:0003701 (Proximal muscle weakness) | 82% weakness; proximal and axial; progressive | 12601109; 20301639 |
| Neck/hip flexor weakness | HP:0003722 (Neck flexor weakness); HP:0012515 (Hip flexor weakness) | Characteristic distribution | 20301639 (summary) |
| Myalgia / muscle pain | HP:0003326 (Myalgia) | Fluctuating or episodic, can be debilitating. "Fatigue, sleep-related disorders and pain are also frequent in DM2" (Peric 2021, PMID 34244019). About 65% pain prevalence was reported in van Vliet 2018 (PMID 29601898), but this figure is unverified | 20301639; 34244019 |
| Muscle stiffness | HP:0003552 (Muscle stiffness) | Common | 20301639 |
| Posterior subcapsular cataract | HP:0007787 (Posterior subcapsular cataract) | 61% | 12601109 |
| Cardiac conduction defect / arrhythmia | HP:0031546 (Cardiac conduction abnormality); HP:0005110 (Atrial fibrillation); HP:0011705 (First degree atrioventricular block) | 19% cardiac involvement; sudden death reported (see Section 11) | 12601109; 15623712 |
| Type 2 diabetes / insulin resistance | HP:0005978 (Type II diabetes mellitus); HP:0000855 (Insulin resistance) | 23% diabetes | 12601109; 15114529 |
| Hypogonadism, other endocrine | HP:0000135 (Hypogonadism); HP:0000821 (Hypothyroidism) | "Other endocrine abnormalities"; frequency not retrieved | 20301639 |
| Hyperhidrosis | HP:0000975 (Hyperhidrosis) | Reported in GeneReviews keywords/summary; frequency not retrieved | — |
| Fatigue, daytime sleepiness | HP:0012378 (Fatigue); HP:0001262 (Excessive daytime somnolence) | Frequent | 34244019 |
| Cerebral white-matter changes / cognitive | HP:0002500 (Abnormal cerebral white matter morphology); HP:0100543 (Cognitive impairment) | Detail below | 22131273; 41091219 |
| Elevated CK, GGT; hypercholesterolemia; low IgG | HP:0003236 (Elevated circulating creatine kinase activity); HP:0030948 (Elevated gamma-glutamyltransferase level); HP:0003124 (Hypercholesterolemia); HP:0004313 (Decreased circulating immunoglobulin concentration) | Commonly described laboratory features; no frequencies retrieved in this session | — |
| Calf hypertrophy, tremor | HP:0008981 (Calf muscle hypertrophy); HP:0001337 (Tremor) | Described in the DM2 literature; frequency not retrieved | — |
| Muscle histology | HP:0003554 (Type 2 muscle fiber atrophy); HP:0003557 (Increased variability in muscle fiber diameter) | Mitochondrial changes: "an age-inappropriate amount of COX-deficient fibers" (Kleefeld 2024, PMID 38240888) | 38240888 |
| Inheritance / onset | HP:0000006 (Autosomal dominant inheritance); HP:0003581 (Adult onset) | Onset typically in the third to fourth decade | 20301639 |

**Brain imaging detail:**
- Minnerop 2011 (PMID 22131273) found "extensive white matter involvement in all cerebral lobes, brainstem and corpus callosum", with "more prominent white matter affection in myotonic dystrophy type 1 than myotonic dystrophy type 2."
- A 10-year follow-up (Krieger 2025, PMID 41091219) found that cortical thickness "was significantly reduced over time in several brain areas in DM2 patients."

**Quality of life:** Pain, fatigue and sleep disturbance are the dominant quality-of-life drivers (PMID 34244019). A 13-year follow-up of health-related quality of life, pain and fatigue exists (Damen 2026, PMID 41173243), but its results were not retrieved verbatim.

## 4. Genetic/Molecular Information

**Gene.** CNBP (HGNC:13164; previous symbols ZNF9 and DM2) at 3q21.3, GRCh38 3:129,167,827-129,183,896.
- It encodes "a nucleic-acid binding protein with seven zinc-finger domains" (NCBI Gene via GeneCards; identifiers.org/hgnc:13164).
- OMIM describes broad expression, highest in heart and skeletal muscle (OMIM *116955, via search summary).

**Variant**
- **Type:** an intronic tetranucleotide (CCTG) repeat expansion, germline and heterozygous.
- **Instability:** Repeats are highly somatically unstable. Only 30% of positive samples showed a single band on Southern blot, and "70% showed multiple bands or smears" (PMID 12601109).
- **Dynamics:** The repeat "appears to contract when passed on" and then grows with age (PMID 20301639).
- **De novo cases:** "de novo pathogenic CCTG repeat expansions have not been reported" (PMID 20301639).
- **Population frequency:** In 5,535 Finnish individuals, mostly blood donors, "the DM2 mutation frequency is significantly higher in the general population (1/1830; P-value = 0.0326)" (Suominen 2011, PMID 21364698).
- **gnomAD / ClinVar:** Standard SNV databases do not capture expansions; ClinVar was not queried in this session.

**Functional consequence:** The main mechanism is a toxic RNA gain of function, with possible contributions from partial CNBP loss of function and RAN translation (Section 6).

**Modifier genes:** CLCN1 (PMID 18807109) and SCN4A (PMID 30038349). A review covering modifier genes is Meola 2017 (PMID 28078562).

**Epigenetics:** No DM2-specific methylation data were retrieved.

**Chromosomal abnormalities:** Not applicable.

## 5. Environmental Information

No environmental, infectious or lifestyle cause has been established. The only relevant exposures are drug sensitivities (statins; depolarizing muscle relaxants and anesthesia; PMID 20301639). Infectious agents: not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A germline CCTG expansion in CNBP intron 1 (PMID 11486088) **leads to** transcription of expanded CCUG-repeat RNA, which is retained in the nucleus as ribonuclear foci. Lukáš 2012 (PMID 22520280): "CCUG(exp) RNA transcripts of the ZNF9 gene associated with the formation of ribonuclear foci."
2. The CCUG foci **result in** sequestration of MBNL1 (muscleblind-like splicing regulator) (PMID 22520280; Cardani 2009, PMID 19345584). A small-molecule study summarized the hallmarks as "aggregation into nuclear foci; sequestration of muscleblind-like-1 (MBNL1) protein, leading to splicing defects" (PMID 31981476).
3. MBNL1 loss of function **leads to** reversion to fetal alternative-splicing patterns ("spliceopathy", PMID 33458578).
   - Cardani 2009: "the presence of ribonuclear inclusions and MBNL1 nuclear foci are involved in alteration of alternative splicing."
   - The splicing defects occur early: "comparable splicing abnormalities occur in DM2 muscle prior to the development of muscle histopathology" (Savkur 2004, PMID 15114529).
4. **Branch 4a.** Mis-spliced insulin receptor (INSR) **leads to** insulin resistance and type 2 diabetes. This is demonstrated in muscle (PMID 15114529) and in DM2 adipocytes: "aberrant insulin receptor splicing in myotonic dystrophy type 2 adipocytes" (PMID 22520280).
   - **Branch 4b.** Chloride-channel dysfunction **leads to** myotonia. In DM2 this is inferred by analogy with DM1 and supported by the CLCN1 modifier data (PMID 18807109) and by reduced Clc1 in the Znf9+/- mouse (PMID 17335846). Direct DM2 splicing data for CLCN1 were not retrieved.
   - **Branch 4c.** Cardiac splicing and conduction-system involvement **leads to** arrhythmia and cardiomyopathy. The cardiac histopathology in sudden death "showed dilated cardiomyopathy in all" (PMID 15623712); the splicing link is inferred.
5. **Parallel branch: CNBP haploinsufficiency.** The expansion **causes** retention of intron 1 and reduced CNBP expression.
   - Wagner-Griffin 2021 (PMID 34101465): "r(CCUG)exp causes retention of intron 1 in the mature CNBP mRNA."
   - Raheem 2010 (PMID 20971734): "there was an overall reduction in both the mRNA and protein levels."
   - Intron retention "is readily detectable in affected tissues and peripheral blood lymphocytes" (Sznajder 2018, PMID 29610297).
   - This branch is contested: lymphoblastoid cells showed no change (Botta 2006, PMID 16376058).
6. **Parallel branch: RAN translation.** Bidirectional CCTG·CAGG transcripts **produce** tetrapeptide RAN proteins.
   - Zu 2017 (PMID 28910618): "the DM2 CCTG⋅CAGG expansion expresses sense and antisense tetrapeptide poly-(LPAC) and poly-(QAGR) RAN proteins."
   - In the same study, "RNA foci and nuclear sequestration of CCUG transcripts by MBNL1 is inversely correlated with LPAC expression." These RAN proteins are found in patient brain and are proposed to contribute to CNS involvement; this is inferred.
7. **Downstream tissue effects.** Mitochondrial dysfunction in muscle (COX-deficient fibers; "reduction of mtDNA copy numbers", Kleefeld 2024, PMID 38240888), together with type 2 fiber atrophy, **leads to** proximal weakness, myalgia and fatigue. The causal ordering among these is inferred.
8. White-matter disease (PMID 22131273) **leads to** fatigue, sleepiness and cognitive symptoms. The mechanism linking steps 1–6 to the brain findings is not established.

**Suggested GO terms:**
- GO:0000381 (regulation of alternative mRNA splicing, via spliceosome)
- GO:0008380 (RNA splicing)
- GO:0006417 (regulation of translation), for the CNBP function and RAN context
- GO:0006412 (translation)
- GO:0006821 (chloride transport)
- GO:0006936 (muscle contraction)
- Cellular components: GO:0005634 (nucleus), GO:0016607 (nuclear speck), GO:0005737 (cytoplasm)

**Suggested CL terms:** CL:0008002 (skeletal muscle fiber), CL:0002212 (type II muscle cell), CL:0000746 (cardiac muscle cell), CL:0000540 (neuron), CL:0011004 (lens fiber cell), CL:0000594 (skeletal muscle satellite cell), CL:0000056 (myoblast).

Cardani 2009 also reported that foci and MBNL1 sequestration "do not affect myoblast differentiation" (PMID 19345584).

**Omics:**
- **Multi-level profiling** of 8 + 40 patients (PMID 38240888) identified mitochondrial dysfunction.
- **Intron-retention RNA biomarker:** PMID 29610297.
- No single-cell, spatial or CRISPR-screen data were retrieved.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0001134 (skeletal muscle tissue), proximal and axial; UBERON:0000974 (neck), for neck-flexor involvement.
- **Secondary:**
  - UBERON:0000948 (heart) and UBERON:0002350 (conducting system of heart)
  - UBERON:0000965 (lens of camera-type eye)
  - UBERON:0000955 (brain) and UBERON:0002437 (cerebral hemisphere white matter)
  - UBERON:0000473 (testis), for hypogonadism
  - Adipose tissue (PMID 22520280)
- **Body systems:** neuromuscular, cardiovascular, ocular, endocrine/metabolic, central nervous system.
- **Subcellular:** nucleus (RNA foci), mitochondria (PMID 38240888).
- **Lateralization:** Bilateral and symmetric; no lateralization data were retrieved.

## 8. Temporal Development

- **Onset:** Adult and insidious, typically in the third to fourth decade. Myotonia can appear in the first decade. There is no congenital form (PMIDs 20301639, 32491378).
- **Course:** Slowly progressive and chronic, lifelong.
  - Pain fluctuates or comes in episodes.
  - In the Rome cohort, DM2 patients were on average 8 years older than DM1 patients (PMID 26882032).
- **Stages, remission and critical periods:** No formal staging or remission. Anesthesia and pregnancy are recognized periods of heightened risk (PMID 20301639; PMID 35971866).

## 9. Inheritance and Population

**Inheritance:** Autosomal dominant with a 50% transmission risk (PMID 20301639).
- **Anticipation:** "Anticipation is not confirmed in DM2."
- **Parental origin:** "no confirmed maternal or paternal preference."
- **Genotype–phenotype:** "no significant correlation between CCTG repeat size and age of onset of weakness or other measures of disease severity" (PMID 20301639).
- **Expressivity:** Variable.
- **Penetrance:** Not quantified in the sources retrieved. The large number of undiagnosed carriers in Finland suggests mild or late expression is common.

**Prevalence**

| Population | Estimate | Source |
|---|---|---|
| Finland | 1/1830 mutation frequency in the general population; "DM2 appears more frequent than DM1, with most DM2 patients currently undiagnosed" | PMID 21364698 |
| Rome province, Italy | 0.99/100,000 age-standardized (females 1.07, males 0.90); "Prevalence of DM2 was 10% that of DM1" | PMID 26882032 |

The Orphanet prevalence class could not be retrieved.

**Demographics:**
- DM2 "is present in a large number of families of northern European ancestry" (PMID 12601109). European founder effect: PMIDs 12970845, 14505273.
- Distinct haplotypes have been found in Indian and Surinamese patients (PMID 34024776).
- Sex ratio: a slight female predominance was seen in Rome (PMID 26882032).

**Mosaicism and consanguinity:** Germline mosaicism has not been described. Consanguinity is not relevant to this dominant disorder.

## 10. Diagnostics

**Genetic testing**
- **Approach:** Short-range PCR, Southern blot and repeat-primed PCR together detect over 99% of CNBP CCTG expansions (PMID 20301639).
- **Southern blot alone** missed many carriers: "expansions were detectable by Southern analysis in only 80% of known carriers," and a repeat assay "increased the molecular detection rate to 99%" (PMID 12601109).
- **Short-range PCR** can exclude DM2 when two normal alleles are present. Southern blot is needed to size large expansions (PMC6020772).
- **Short-read exome/genome sequencing and chromosomal microarray** do not reliably detect expansions of this size. This is inferred from repeat size, and no validation study was retrieved.

**Other tests**
- **EMG:** Myotonic discharges; electrical myotonia in 90% (PMID 12601109).
- **Muscle biopsy:** Type 2 fiber atrophy and COX-deficient fibers (PMID 38240888).
- **Ribonuclear foci:** Detection by FISH in tissue (PMIDs 22520280, 19345584).
- **Blood biomarker:** CNBP intron retention in peripheral blood lymphocytes (PMID 29610297).
- **Brain MRI/DTI:** White-matter changes (PMIDs 22131273, 37706668).
- **Laboratory:** Glucose and insulin, lipids, CK, GGT.
- **Cardiac:** ECG and Holter monitoring. The 2022 Heart Rhythm Society (HRS) consensus statement on arrhythmic risk in neuromuscular disorders has a DM1/DM2 section (PMID 35500790).

**Differential diagnosis**
- DM1 (DMPK CTG expansion; distal weakness; congenital form exists)
- Non-dystrophic myotonias (CLCN1, SCN4A)
- Limb-girdle muscular dystrophies
- Inflammatory myopathies and fibromyalgia, because pain is prominent

These are general clinical considerations; GeneReviews' detailed differential list was not retrievable.

**Screening:** No population screening. Cascade, predictive and prenatal/preimplantation testing are possible once the familial expansion is known (PMID 20301639).

## 11. Outcome/Prognosis

- **Survival:** No life-expectancy or survival statistics were retrieved. DM2 is generally considered more benign than DM1 (PMIDs 10399862, 32491378).
- **Sudden death:** In 297 genetically confirmed patients, "Sudden death occurred in four patients, three of whom were cardiological asymptomatic," and cardiac histopathology "showed dilated cardiomyopathy in all" (Schoser 2004, PMID 15623712).
- **Cancer:** "cancer frequency in patients with DM appears to be higher than in the general population" (D'Ambrosio 2023, PMID 36902726; DM1 and DM2 combined).
- **Morbidity:** Pain, fatigue, progressive proximal weakness with mobility limits, cataract, diabetes, arrhythmia.
- **Prognostic factors:** Repeat size does not predict severity (PMID 20301639). No validated prognostic biomarker exists.

## 12. Treatment

There is no disease-modifying therapy. "There is currently no cure … but effective management significantly reduces the morbidity and mortality" (Meola 2020, PMID 33458578). International consensus care recommendations were developed by 15 clinicians (Myotonic Dystrophy Foundation (MDF); Schoser 2019, PMID 31583190).

| Intervention | Terms | Evidence |
|---|---|---|
| Mexiletine for myotonia | NCIT:C62047 (Mexiletine); CHEBI:6916 (mexiletine) | GeneReviews (PMID 20301639); expert opinion on cardiac safety (PMID 38677940). The Cochrane review states "No RCTs reported improvement in clinical myotonia according to validated scales" for myotonic dystrophy (PMID 40197813) |
| Lamotrigine for myotonia | NCIT:C38703 (Lamotrigine); CHEBI:6367 (lamotrigine) | PMID 20301639 |
| Ranolazine (investigational sodium-channel option) | CHEBI:87681 (ranolazine) | No DM2-specific source retrieved; listed for completeness only |
| Pain management | — | Several myalgia drugs are listed in PMID 20301639 (names not retrieved) |
| Diabetes management | NCIT:C61612 (Metformin); CHEBI:6801 (metformin) | Standard care; no DM2-specific trial retrieved |
| Pacemaker / ICD for conduction disease | NCIT:C94198 (Cardiac Pacemaker); NCIT:C93238 (Implantable Cardioverter-Defibrillator) | HRS 2022 (PMID 35500790); cardiology recommendations (PMID 32067592) |
| Exercise / physical therapy, assistive devices | NCIT:C15302 (Physical Therapy) | PMID 20301639 |
| Cataract surgery | — | When vision is affected (PMID 20301639) |
| Anesthesia precautions | — | Avoid depolarizing relaxants; "Monitor ventilation before, during, and after anesthesia" (PMID 20301639); European Neuromuscular Centre (ENMC) anesthesia consensus (PMID 35971866) |
| Statin caution | CHEBI:35664 (HMG-CoA reductase inhibitor) | PMID 20301639 |

**Experimental and preclinical:**
- RNA-targeting small molecules against r(CCUG) (PMIDs 34101465, 31981476).
- Fly studies found PKR inhibition reversed CCUG-induced apoptosis but pentamidine did not (Yenigun 2017, Dis Model Mech, PMC5560059).

ClinicalTrials.gov could not be accessed, so no NCT IDs are given. A large DM1 mexiletine RCT was negative on 6-minute walk distance (PMID 33046619), but it does not apply directly to DM2. No pharmacogenomic or gene/cell therapy data specific to DM2 were found.

## 13. Prevention

- **Primary prevention:** Not possible except through reproductive options, namely prenatal and preimplantation genetic testing (PMID 20301639).
- **Genetic counseling:** 50% recurrence risk; no confirmed anticipation; predictive testing of relatives (NCIT:C15240 (Genetic Counseling)).
- **Tertiary prevention:** Annual surveillance (cardiac, endocrine, respiratory, ophthalmic; PMID 20301639); careful drug and anesthesia selection; cardiac rhythm monitoring (PMID 35500790).
- **Vaccination and public health measures:** Not applicable.

## 14. Other Species / Natural Disease

- **Horses:** "Equine myotonic dystrophy" has been characterized in horses (Valberg 2026, PMID 41610137), but it is not a natural CNBP disease: "unlike human myotonic dystrophy, trinucleotide repeat expansions were not found," and the CNBP CCTG expansion was absent. The horse NCBITaxon ID was not looked up.
- **Other species:** No naturally occurring CNBP-expansion disease is reported. OMIA was not searched.
- **Conservation:** The repeat tract shows evolutionary conservation (Liquori 2003, PMID 14505273).
- **Zoonotic potential:** None.

## 15. Model Organisms

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| Mouse Znf9+/- (NCBITaxon:10090 (Mus musculus)) | Cnbp haploinsufficiency | "multiorgan abnormalities resembling myotonic dystrophy"; "Clc1 expression was dramatically decreased"; transgenic Znf9 "rescued the myotonic dystrophy phenotype" | Chen 2007, PMID 17335846 |
| Drosophila (NCBITaxon:7227 (Drosophila melanogaster)) | (CCUG)n transgenes: 16–720 repeats (2014, Hum Mol Genet doi:10.1093/hmg/ddu507); 16/106 repeats | 106-repeat RNA forms nuclear foci and induces apoptosis (Yenigun 2017, PMC5560059); muscle loss and cardiac dysfunction (Cerro-Herreros 2017, Sci Rep); fly CNBP-ortholog knockdown causes locomotor defects (FlyBase) | Reviews: PMID 37762484 ("DM2 disease has been successfully modeled in Drosophila melanogaster", unverified quote); PMID 30061855 |
| Drosophila / patient myoblasts, RAN | RAN tetrapeptide expression | polyQAGR accumulated in the nucleolus and impaired rRNA processing (unverified quote) | Marzullo 2026, PMID 42003432 |
| Human cells (NCBITaxon:9606 (Homo sapiens)) | Patient myoblasts, cell RAN models, autopsy tissue | Foci, MBNL1 sequestration, mis-splicing, RAN proteins | PMIDs 19345584, 28910618 |

**Model limitations:**
- No retrieved mouse model expresses a full-length, unstable CCTG expansion in the native CNBP locus. HSA-CCTG transgenic mouse data could not be retrieved.
- Fly models use short, uninterrupted CCUG repeats.
- No DM2 zebrafish (NCBITaxon:7955 (Danio rerio)) or iPSC studies were retrieved.

---

### Gaps (not retrieved this session)
- The full GeneReviews text: per-feature frequencies beyond Day 2003 and the exact normal and uncertain allele ranges.
- OMIM and Orphanet pages, including the prevalence class.
- ICD-11 code.
- HGNC IDs for MBNL1, CLCN1 and DMPK.
- ClinicalTrials.gov NCT IDs.
- Survival and life-expectancy data.
- DM2-specific pregnancy data.
- iPSC, zebrafish and CCTG-transgenic mouse papers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 49 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 49 |
| On topic | 44 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19345584` *(abstract only)*: "do not affect myoblast differentiation"
  - closest text in source: "By using fluorescence in situ hybridization in combination with MBNL1-immunofluorescence, we have observed the presence of ribonuclear inclusions and MBNL1 nuclear sequestration at different time points of in vitro myoblast differentiation in each DM2 patient examined"
- `PMID:33458578` *(abstract only)*: "There is currently no cure … but effective management significantly reduces the morbidity and mortality"
  - closest text in source: "There is currently no cure for the myotonic dystrophies but effective management significantly reduces the morbidity and mortality of patients"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 75 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 39 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:35664` (1 mention) - the report calls it "HMG-CoA reductase inhibitor"; CHEBI calls it **EC 1.1.1.34/EC 1.1.1.88 (hydroxymethylglutaryl-CoA reductase) inhibitor**, and lists "HMG-CoA reductase inhibitor" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:606` (1 mention), reported as "Orphanet"
- `DOID:0050759` (3 mentions)

72 of 75 terms resolved to a current term; the rest could not be looked up either way.