---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-27T12:24:26.874684'
end_time: '2026-12-27T12:33:38.699996'
duration_seconds: 551.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Phosphoserine Phosphatase Deficiency
  mondo_id: MONDO:0013531
  category: Mendelian
  causal_genes: PSPH
  omim_id: OMIM:614023
  synonyms: PSPHD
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 31
  total_cost_usd: 2.515436855
  session_id: 8d5c0fb2-0efd-484e-8928-3e74a8545954
  stop_reason: end_turn
  permission_denials: 10
  denied_tools:
  - Bash
  - mcp__claude_ai_PubMed__search_articles
  - mcp__plugin_bio-research_c-trials__search_trials
  tool_calls: 214
  retrieval_calls: 204
  assistant_text_blocks: 3
citation_count: 40
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 11
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:25152457
  - PMID:25903138
  - PMC:PMC4505526
  - PMID:34089226
  - PMC:PMC8330494
  quotes_not_checkable: 2
  relevance_assessed: 42
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 75
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  not_configured: 2
  not_configured_terms:
  - OMIM:614023
  - MGI:97788
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Phosphoserine Phosphatase Deficiency
- **MONDO ID:** MONDO:0013531 (if available)
- **Causal gene(s):** PSPH
- **OMIM:** OMIM:614023
- **Synonyms:** PSPHD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Phosphoserine Phosphatase Deficiency** covering all of the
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

I've got the case reports, databases, and mouse data; now I'm doing one last pass on treatment dosing, serine-pathway mechanisms and any newer patients.

# Phosphoserine Phosphatase Deficiency (PSPH): Disease Characteristics Report

**Scope.** This report covers MONDO:0013531 (PSPH deficiency), OMIM 614023. The causal gene is **PSPH**, HGNC:9577 (PSPH). I treat the prenatal-lethal PSPH form (Neu-Laxova spectrum) as the severe end of the same gene defect and label it separately.

**Evidence limits**
- **Few patients.** I found 11 individually described postnatal patients in 4 families, plus 1 Neu-Laxova family. Pooled frequencies below are my own tallies from these.
- **Sources I could not open.** The full text of Jaeken 1997, Vincent 2015, OMIM and GeneReviews was unavailable. Details of the first two come from abstracts or from later papers that describe them.
- **Borrowed evidence.** Data from PHGDH or PSAT1 deficiency, the neighbouring enzyme defects, are labelled as such.
- **Quotes.** They come from abstracts or article text read through a page-extraction tool. Some are sentence fragments, so check them against the source before curation.

---

## 1. Disease Information

**Overview.** PSPH deficiency is an autosomal recessive inborn error of L-serine synthesis. PSPH catalyses the last, irreversible step, converting O-phospho-L-serine to L-serine ([UniProt P78330](https://rest.uniprot.org/uniprotkb/P78330.txt)). Patients have low serine with variable growth restriction, microcephaly, intellectual disability, epilepsy, spasticity and, in adulthood, axonal neuropathy. It is the rarest of the three serine-synthesis enzyme defects, and "serine deficiency syndrome is treatable" ([Byers 2016, PMID:26589312](https://pmc.ncbi.nlm.nih.gov/articles/PMC5110570/)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013531 (PSPH deficiency) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013531) |
| OMIM | Phenotype 614023; gene 172480 | [HGNC](https://rest.genenames.org/fetch/symbol/PSPH), UniProt |
| Orphanet | 79350 (infantile/juvenile form); 583612 (Neu-Laxova syndrome due to PSPH deficiency) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/79350?lang=en) |
| ICD-10 | E72.8 (broader); Q87.8 for the Neu-Laxova form | Orphadata |
| ICD-11 | 5C50.6 (broader); LD20.1 for the Neu-Laxova form | Orphadata |
| Other | UMLS C1291463; GARD 0016717; DOID 0050724; SNOMED CT 124432005; KEGG H02116 | OLS; [KEGG](https://www.genome.jp/entry/H02116) |
| MeSH | None listed in the Mondo record | OLS |

- **Synonyms:** PSPHD; phosphoserine phosphatase deficiency; 3-phosphoserine phosphatase deficiency; "3-phosphoserine phosphatase deficiency, prenatal form" (for the Neu-Laxova form).
- **Related terms:** MONDO:0018162 (neurometabolic disorder due to serine deficiency); MONDO:0000179 (Neu-Laxova syndrome).
- **Data origin:** case reports and family studies, not health-record cohorts.
- **Outdated definition:** Mondo and Orphanet still describe a single reported case with Williams syndrome. Later reports supersede this.

---

## 2. Etiology

- **Cause:** biallelic germline PSPH variants that reduce enzyme function. A serine deficiency disorder is "established in a proband with biallelic pathogenic variants in PHGDH, PSAT1, or PSPH" ([GeneReviews abstract, PMID:37347880](https://www.ncbi.nlm.nih.gov/books/NBK592681/)).
- **Genetic risk factors:** two affected alleles. Parental consanguinity was present in the Pakistani family (PMID:25080166, described in Byers 2016) and the Neu-Laxova family ([Acuna-Hidalgo 2014, PMID:25152457](https://pmc.ncbi.nlm.nih.gov/articles/PMC4157144/)).
- **Environmental risk factors:** none identified.
- **Protective factors:** no protective variants or exposures are documented.
- **Gene-environment interaction:** serine intake is a plausible modifier. In the first patient, plasma serine normalised after meals (Jaeken 1997, described in Byers 2016). Whether habitual diet changes severity is untested.

---

## 3. Phenotypes

### Reported patients

| Report | Patients | PSPH genotype | Main features |
|---|---|---|---|
| [Jaeken 1997, PMID:9222972](https://doi.org/10.1136/jmg.34.7.594) | 1 boy, also with Williams syndrome | p.Asp32Asn / p.Met52Thr | Pre- and postnatal growth retardation, moderate psychomotor retardation, dysmorphism, microcephaly; no seizures |
| [Vincent 2015, PMID:25080166](https://doi.org/10.1111/cge.12445) | 7, aged 5–19, one Pakistani family | Homozygous c.103G>A, p.Ala35Thr | Moderate to profound intellectual disability, seizures, hypertonia |
| [Byers 2016, PMID:26589312](https://doi.org/10.1007/8904_2015_510) | 1 woman, 38 | c.131T>G, p.Val44Gly / c.421G>A, p.Gly141Ser | Growth restriction, childhood epilepsy, intellectual disability; later myeloneuropathy, contractures, ulcers |
| [Pollegioni 2024, PMID:38816452](https://doi.org/10.1038/s41598-024-63164-y) | 2 siblings, 36 and 32 | Homozygous c.398A>G, p.Asn133Ser (classified VUS) | Neurodevelopmental syndrome, epilepsy, spastic gait |
| [Acuna-Hidalgo 2014, PMID:25152457](https://doi.org/10.1016/j.ajhg.2014.07.012) | 1 Neu-Laxova family | Homozygous c.267delC, p.Gly90Alafs*2 | Neu-Laxova syndrome; individual clinical details not retrieved |

### Phenotype table (postnatal disease)

| Phenotype | HPO term | Frequency | Onset and course |
|---|---|---|---|
| Low plasma serine | HP:0012279 (Hyposerinemia) | All patients with reported values | Lifelong biochemical trait; can normalise after meals |
| Low plasma glycine | HP:0012277 (Hypoglycinemia) | Reported in 3 of 4 families; normal in the first patient | As above |
| Low CSF serine | HP:0500228 (Decreased CSF serine concentration) | 1/1 tested | CSF rarely sampled |
| Intellectual disability | HP:0001249 (Intellectual disability) | 7/7 in the Pakistani family; also the 1997 and 2016 patients | Early childhood; moderate to profound, milder in some adults |
| Developmental delay | HP:0001263 (Global developmental delay) | 1/1 in the first patient | Infancy |
| Speech delay | HP:0000750 (Delayed speech and language development) | Both siblings (2024) | Early childhood |
| Seizures | HP:0001250 (Seizure) | 10/11 | Reported onset at 4, 6 and 7 years in three patients; often controllable |
| Absence seizures | HP:0002121 (Generalized non-motor (absence) seizure) | 3 patients (2016, 2024) | 4–7 years |
| Tonic-clonic seizures | HP:0002069 (Bilateral tonic-clonic seizure) | Both siblings (2024) | Childhood |
| Febrile seizures | HP:0002373 (Febrile seizure (within the age range of 3 months to 6 years)) | 1 sibling (2024) | Infancy |
| Increased tone | HP:0001276 (Hypertonia); HP:0001257 (Spasticity) | All 4 families except the first patient; no count in the Pakistani family | From age 3 in one patient, age 19 in another; progressive in the latter |
| Spastic paraparesis | HP:0002313 (Spastic paraparesis) | 1 sibling; brother has a milder spastic gait | Age 3 |
| Dystonia, dysarthria | HP:0001332 (Dystonia); HP:0001260 (Dysarthria) | 1 and 2 siblings | Childhood |
| Microcephaly | HP:0000252 (Microcephaly) | Conflicting, see below | Congenital |
| Prenatal growth restriction | HP:0001511 (Fetal growth restriction) | 2 patients (1997, 2016) | Prenatal; birth weight 3 SD below average in the 2016 case |
| Postnatal growth failure | HP:0008897 (Postnatal growth retardation) | First patient; adult height −2.4 SD in the 2016 case | Childhood |
| Axonal neuropathy | HP:0003477 (Peripheral axonal neuropathy) | 1 adult | Foot drop at 27; progressive |
| Neuropathic pain | HP:6000040 (Neuropathic pain) | 1 adult | Adult; improved on serine |
| Contractures | HP:0001371 (Flexion contracture) | 1 adult | Hands from age 32 |
| Non-healing ulcers | HP:0200042 (Skin ulcer); HP:0001058 (Poor wound healing) | 1 adult | Ages 27–37; healed on serine |
| Unusual facial features | HP:0001999 (Abnormal facial shape) | First patient (confounded by Williams syndrome); mild in both siblings | Congenital |
| Memory or attention deficit | HP:0002354 (Memory impairment) | 1 sibling | Found at age 29 |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | 1/1 in [HPO annotation](https://ontology.jax.org/api/network/annotation/OMIM:614023) | Brain MRI normal in the three later adults |

**Curation conflict.** HPO annotates microcephaly as 1/7 from Vincent 2015. Byers 2016 says most of that family had microcephaly. This needs the original letter to resolve.

**Quality of life.** No standardised instruments were reported. Functionally, the 2016 patient lived independently but had fingertip amputations, osteomyelitis and repeated debridement. One 2024 sibling works in sheltered employment.

---

## 4. Genetic and Molecular Information

**Gene.** PSPH is at 7p11.2 (NCBI Gene 5723, ENSG00000146733, MANE transcript NM_004577.4) ([HGNC](https://rest.genenames.org/fetch/symbol/PSPH)). The protein has 225 amino acids, is cytosolic, and forms a homodimer with one Mg²⁺ per subunit ([UniProt](https://rest.uniprot.org/uniprotkb/P78330.txt)).

### Variants

| Variant | Type | Functional evidence (in vitro unless stated) | Classification or frequency |
|---|---|---|---|
| p.Asp32Asn | Missense | 50% lower Vmax ([PMID:14673469](https://doi.org/10.1038/sj.ejhg.5201083)); later "behaved like the wild-type enzyme" ([PMID:38278334](https://doi.org/10.1016/j.bbadis.2024.167034)); weak rescue in yeast ([PMID:42552870](https://pmc.ncbi.nlm.nih.gov/articles/PMC13439035/)) | Uncertain significance; gnomAD genomes 0.047% overall, 0.15% African ([Ensembl](https://rest.ensembl.org/variation/human/rs104894035?content-type=application/json;pops=1)) |
| c.155T>C, p.Met52Thr | Missense | "almost abolished the enzymatic activity" (PMID:14673469); milder effect in PMID:38278334 | ClinVar Pathogenic, no assertion criteria; 4 gnomAD exome alleles ([Ensembl](https://rest.ensembl.org/variation/human/rs104894036?content-type=application/json;pops=1)) |
| c.103G>A, p.Ala35Thr | Missense | "the most detrimental", 50-fold lower catalytic efficiency (PMID:38278334); weak yeast rescue | ClinVar Pathogenic, no assertion criteria |
| c.131T>G, p.Val44Gly | Missense | Computational prediction only | Absent from the databases checked in 2016 |
| c.421G>A, p.Gly141Ser | Missense | Computational prediction only | ExAC 0.0025% (Byers 2016) |
| c.398A>G, p.Asn133Ser | Missense | Near-normal catalysis but unstable (section 6) | VUS |
| c.267delC, p.Gly90Alafs*2 | Frameshift | Predicted loss of function | Absent from EVS |
| c.148C>T, p.Arg50Ter | Nonsense | Not tested | ClinVar Pathogenic, single submitter, no condition given |

ClinVar data are from [NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=4088159,189253,13624). It held 198 single-gene PSPH records, 3 of them classed Pathogenic. My query did not capture Likely Pathogenic records.

**Interpretation cautions**
- **p.Asp32Asn is questionable as a strong pathogenic allele.** It has near-normal kinetics in one study, is relatively common in African-ancestry genomes, and is classed as uncertain.
- **p.Asn133Ser is not proven causal.** The authors report it as a VUS.
- **p.Gly221Glu should not be curated as causal.** It was found in a Neu-Laxova family, but "this variant is not considered disease causing" (PMID:25152457).

**Other genetic points**
- **Origin and mechanism:** germline, partial or complete loss of function. No gain-of-function or dominant-negative effect is reported.
- **Constraint:** gnomAD pLI is about 0.0002 and the loss-of-function observed/expected ratio is 0.68 ([gnomAD](https://gnomad.broadinstitute.org/)). This fits a gene that tolerates heterozygous loss.
- **Modifier genes and epigenetic changes:** none established.
- **Chromosomal abnormalities:** the first patient also had a 7q11.23 deletion causing MONDO:0008678 (Williams syndrome). PSPH lies at 7p11.2, outside that region, so the deletion does not explain the enzyme defect. It does confound his facial and developmental features.

---

## 5. Environmental Information

No toxic, occupational, lifestyle or infectious contributor has been identified. Infectious agents are not applicable. The only documented non-genetic influence is the effect of recent meals on plasma serine.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. Biallelic PSPH variants **lead to** reduced catalysis or reduced protein stability. *Demonstrated in vitro and in patient fibroblasts.*
2. Reduced PSPH activity **results in** less conversion of O-phospho-L-serine to L-serine. *Demonstrated: about 25% of normal activity in the first patient's cells.*
3. Lower synthesis **leads to** low plasma and CSF serine, often with low glycine. *Demonstrated in patients.*
4. Low serine in the developing brain **causes** loss of serine-derived products. *Inferred for PSPH; demonstrated in Phgdh-deficient mice.* The mechanism then branches:
   - **4a. Growth branch.** Low serine **impairs** neural progenitor proliferation, which **leads to** microcephaly and growth restriction. *Inferred from Phgdh mice.*
   - **4b. Neurotransmission branch.** Low L-serine **reduces** D-serine, a co-agonist at NMDA receptors, which **may contribute to** cognitive impairment and seizures. *Inferred.*
   - **4c. Lipid branch.** A low serine-to-alanine ratio **causes** the lipid-synthesis enzyme SPT to make toxic deoxysphingolipids, which **may cause** axonal neuropathy. *Shown in Phgdh models; inferred for PSPH.*
   - **4d. Skin and wound branch.** Impaired lipid supply and sensory neuropathy **may lead to** ulcers and poor healing. *Inferred; supported by healing on serine in one patient.*
5. Near-complete loss before birth **results in** Neu-Laxova syndrome. *Supported by one human family and by lethal mouse knockouts.*

### Supporting detail

**Protein dysfunction** (in vitro and patient cells). Variants act in at least two ways:
- *Catalytic defect.* p.Ala35Thr and p.Met52Thr reduce enzyme function (section 4).
- *Stability defect.* p.Asn133Ser keeps the same catalytic efficiency as wild type (0.9 × 10⁶ M⁻¹s⁻¹), but its melting temperature falls from 58.5 to 52.8 °C. After 3 hours at 37 °C it retains about 20% of activity, versus about 80% for wild type. Protein half-life in patient fibroblasts was 900–1200 minutes, versus at least 3000 in the control. The authors propose a "dysfunctional serinosome", meaning disrupted assembly of the three pathway enzymes ([PMID:38816452](https://pmc.ncbi.nlm.nih.gov/articles/PMC11139964/)).

**Metabolic changes** (human)

| Patient group | Plasma or serum serine | Glycine | CSF serine |
|---|---|---|---|
| Jaeken 1997 (via Byers 2016) | 53–80 µmol/L (ref 70–187) | Normal | 18 µmol/L (ref 27–57) |
| Vincent 2015 (via Byers 2016) | 26–29 µmol/L (ref 75–175) | 102–129 µmol/L (ref 148–324) | Not described |
| Byers 2016 | 31 µmol/L (ref 60–170) | 114 µmol/L (ref 130–400) | Declined |
| Pollegioni 2024 | 29–35% below control | 27–29% below control | Not reported |

Phosphoserine was normal in the first patient (PMID:38816452, citing PMID:14673469). Substrate build-up is therefore not an established marker or mechanism.

**Brain development** (Phgdh model organisms, not PSPH)
- Global Phgdh knockout is embryonic lethal with severe neurodevelopmental defects ([PMID:14645240](https://doi.org/10.1074/jbc.c300507200)).
- Embryonic spinal cord neurogenesis is impaired ([PMID:19114063](https://doi.org/10.1016/j.neures.2008.12.002)).
- With brain-specific deletion, "both L- and D-serine levels were markedly decreased in the cerebral cortex and hippocampus" ([PMID:20966073](https://doi.org/10.1074/jbc.m110.187443)).

**Toxic lipids** (Phgdh-deficient cells and mice). "Reduced l-Serine promotes the accumulation of 1-deoxysphingolipids and the formation of lipid bodies" ([PMID:25903138](https://pmc.ncbi.nlm.nih.gov/articles/PMC4505526/)). A separate human study found raised deoxydihydroceramides in primary serine deficiency, but its abstract does not say whether PSPH patients were included ([PMID:29789193](https://pubmed.ncbi.nlm.nih.gov/29789193/)).

**An apparent paradox about seizures.** A PSPH inhibitor reduced epileptic discharges in mouse and macaque models of temporal lobe epilepsy ([PMID:40456963](https://doi.org/10.1038/s41589-025-01920-5)), yet PSPH deficiency causes epilepsy. One explanation is that acute inhibition in a mature epileptic brain differs from lifelong deficiency during development. This has not been tested.

**Not available for PSPH deficiency:** patient transcriptomics, proteomics, single-cell, spatial or CRISPR-screen data. No immune mechanism has been described.

### Suggested ontology terms
- **Pathways:** Reactome R-HSA-977347 (Serine metabolism); KEGG hsa00260.
- **Molecular function:** GO:0036424 (L-phosphoserine phosphatase activity); GO:0000287 (magnesium ion binding).
- **Biological process:** GO:0006564 (L-serine biosynthetic process); GO:0070179 (D-serine biosynthetic process); GO:0006545 (glycine biosynthetic process); GO:0030148 (sphingolipid biosynthetic process); GO:0006730 (one-carbon metabolic process); GO:0022008 (neurogenesis); GO:0061351 (neural precursor cell proliferation).
- **Chemicals:** CHEBI:17115 (L-serine); CHEBI:15811 (O-phospho-L-serine); CHEBI:15428 (glycine); CHEBI:16523 (D-serine); CHEBI:67106 (1-deoxysphinganine); CHEBI:18420 (magnesium(2+)).
- **Cells:** CL:0000127 (astrocyte); CL:0000540 (neuron); CL:0011020 (neural progenitor cell); CL:0000057 (fibroblast). Only fibroblasts have been studied directly in patients.

---

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Primary organs | UBERON:0000955 (brain) | Intellectual disability, seizures |
| | UBERON:0002240 (spinal cord); UBERON:0002707 (corticospinal tract) | Spasticity and pyramidal signs |
| | UBERON:0000010 (peripheral nervous system) | Sensorimotor axonal polyneuropathy on nerve studies |
| Secondary | UBERON:0002097 (skin of body) | Ulcers and eczema in the 2016 patient |
| | Joints and bone | Contractures and osteomyelitis in the same patient |
| Diagnostic fluids | UBERON:0001969 (blood plasma); UBERON:0001359 (cerebrospinal fluid) | Low serine |
| Subcellular | GO:0005829 (cytosol) | Normal PSPH location |

**Lateralisation:** the reported deficits were broadly bilateral (bilateral foot drop, spasticity in all four limbs).

---

## 8. Temporal Development

- **Onset:** prenatal in the Neu-Laxova form, otherwise infancy or childhood. Orphanet lists infancy.
- **Pattern:** insidious and chronic.
- **Course:** the 2016 patient gives the only detailed adult timeline: growth restriction at birth, absence seizures at 4, leg stiffness at 19, foot drop at 27, and hand contractures at 32.
- **Progression:** cognitive disability appears stable, while motor and nerve disease can progress over decades. This rests on very few patients.
- **Staging:** no formal system exists.
- **Remission:** none reported spontaneously. Partial improvement followed serine treatment.
- **Critical period:** treatment "might" help most before neurological damage occurs, according to a review of serine defects ([PMID:27161889](https://doi.org/10.1016/j.ymgme.2016.04.010)). This is not demonstrated in PSPH.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** below 1 in 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/79350)). Incidence is unknown.
- **Penetrance:** no unaffected person with two pathogenic alleles was found in the sources, but the numbers are too small to call it complete.
- **Expressivity:** highly variable, from prenatal lethality to adults living independently.
- **Anticipation and germline mosaicism:** anticipation is not expected for this variant type; mosaicism is not reported.
- **Founder effects:** none established for PSPH. The founder variant discussion in the Neu-Laxova study concerns PSAT1.
- **Carrier frequency:** no reliable estimate exists. The p.Asp32Asn frequency should not be used as a proxy, given its uncertain significance.
- **Reported ancestry:** Pakistani (7 patients); Polish and Northern European (1 patient). This reflects who was tested, not true distribution.
- **Sex ratio:** cannot be estimated.

---

## 10. Diagnostics

**Biochemical testing**
- Measure **fasting** plasma amino acids. "Plasma levels of serine can be normal, especially in non-fasting samples" ([PMID:34089226](https://pmc.ncbi.nlm.nih.gov/articles/PMC8330494/), a PSAT1 report).
- Measure CSF amino acids where possible, since plasma alone can mislead.
- One group advises measuring CSF and plasma serine in all severe congenital microcephaly ([PMID:26610677](https://pubmed.ncbi.nlm.nih.gov/26610677/), PHGDH/PSAT1 cases).
- An enzyme assay in fibroblasts or lymphoblasts was used in the first patient. Biochemical results do not identify which of the three enzymes is defective.

**Imaging and electrophysiology**
- Brain MRI can be normal, as in the 2016 patient (ages 27, 32 and 38) and both 2024 siblings.
- Nerve studies in the 2016 patient showed "chronic sensory and motor axonal polyneuropathy".
- EEG supports seizure classification. No PSPH-specific pattern is described.
- No characteristic biopsy finding was identified.

**Genetic testing**
- Use a panel or NCIT:C101295 (Whole Exome Sequencing) covering **PHGDH, PSAT1 and PSPH** together. Exome sequencing identified the 2024 family.
- Genome sequencing is reasonable if one allele is missing, though its added yield is unmeasured here.
- Microarray is useful when features suggest a second diagnosis, as with Williams syndrome in the first patient.
- Mitochondrial DNA and repeat-expansion tests are only for excluding alternatives.
- Because many variants are uncertain, pair sequencing with serine levels and parental testing.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0011152 (PHGDH deficiency) | Same biochemistry; gene testing required. Severe congenital microcephaly and drug-resistant epilepsy are typical ([PMID:28440900](https://pubmed.ncbi.nlm.nih.gov/28440900/)) |
| MONDO:0012596 (PSAT deficiency) | Same biochemistry; can present as neuropathy with ichthyosis |
| Serine transporter (ASCT1) defect | Overlapping neurological features, but a transport rather than synthesis defect (PMID:27161889) |
| MONDO:0008678 (Williams syndrome) | 7q11.23 deletion; may coexist |
| Hereditary neuropathy or spastic paraplegia | Check serine, since this cause is treatable |

**Newborn screening.** I found no evidence of routine screening. PSPH deficiency is in the condition list of the completed Baby Detect genomic screening study ([NCT05687474](https://clinicaltrials.gov/study/NCT05687474)).

---

## 11. Outcome and Prognosis

- **Survival:** no survival statistics or life expectancy estimates exist. Postnatal patients have reached at least their late 30s. Neu-Laxova syndrome leads "to prenatal or early postnatal lethality" (PMID:25152457).
- **Morbidity:** intellectual disability, epilepsy, gait impairment and hand disability.
- **Complications:** chronic ulcers, osteomyelitis and amputations in one adult with neuropathy.
- **Recovery potential:** pain, sensation, energy and wound healing improved with serine in one adult. Reversal of intellectual disability has not been shown.
- **Likely prognostic factors (inferred):** residual enzyme function and timing of treatment. The Neu-Laxova family had a frameshift, while survivors carried missense variants. This is suggestive only.
- **Prognostic biomarkers:** none validated.

---

## 12. Treatment

### L-serine supplementation
Terms: NCIT:C29613 (Serine); NCIT:C1505 (Dietary Supplement).

| Patient | Regimen | Result |
|---|---|---|
| Jaeken 1997 | Oral serine from about age 1; dose not retrieved | "normalised the plasma and CSF levels of this amino acid and seemed to have some clinical effect"; some catch-up head growth; lost to follow-up after age 2 |
| Byers 2016 | 2.5 g three times daily | At 4 months, serine rose from 31 to 96 µmol/L and glycine from 114 to 222 µmol/L; foot ulcer healed, sensation and energy improved, pain medication reduced |
| Pollegioni 2024 | Suggested, not tested | No data |

**Dosing.** No PSPH-specific dose has been validated.
- An adult with PSAT1 deficiency received about 100 mg/kg/day, extrapolated from childhood cases (PMID:34089226).
- Search excerpts attribute a target of 500–700 mg/kg/day to [GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK592681/). I could not open the chapter, so confirm this before clinical use.

**Expected benefit**
- For serine deficiency disorders overall, "L-serine therapy is more effective than anti-seizure medication for treatment of seizures" (GeneReviews abstract, PMID:37347880).
- In two PHGDH/PSAT1 patients, serine reduced seizures but "failed to improve substantially neurocognitive impairment" (PMID:26610677).

**Glycine.** NCIT:C524 (Glycine) has been added in some serine-deficient patients (PMID:37347880; [PMID:16763900](https://doi.org/10.1007/s10545-006-0269-0)). PSPH-specific benefit is unproven.

**Adverse effects.** The PSPH reports I read described none, which does not establish safety.

### Supportive care
- **Seizures:** NCIT:C264 (Anticonvulsant Agent). Ethosuximide controlled seizures in the 2016 patient. NCIT:C38703 (Lamotrigine) with topiramate or clobazam was used in the 2024 siblings.
- **Rehabilitation:** NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy). These are reasonable for the deficits but untested here.
- **Surgery:** wound debridement as needed; no disease-specific operation.
- **Surveillance:** "Monitor for seizures, changes in tone, contractures, developmental and educational needs", plus "Dental evaluation every six months" (PMID:37347880).

### Practical sequence (my synthesis, not a published guideline)
1. Take fasting plasma, and CSF if feasible, before treatment.
2. Start L-serine under metabolic specialist care without waiting for genetic results.
3. Titrate to plasma serine and clinical response, and consider glycine if it stays low.
4. Continue antiseizure and rehabilitation care.

### Advanced and experimental therapies
I found no gene, cell, RNA or targeted therapy for PSPH deficiency. The [ClinicalTrials.gov search](https://clinicaltrials.gov/) returned no interventional trial. PSPH inhibitors in development for epilepsy would be expected to worsen this deficiency (inference). No pharmacogenomic guidance was found.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling). Each sibling of an affected person has a 25% chance of being affected and a 50% chance of being a carrier. Once the family variants are known, "prenatal and preimplantation genetic testing are possible" (PMID:37347880).
- **Secondary:** test newborn siblings and apparently unaffected older and younger siblings (PMID:37347880), so treatment can start early.
- **Tertiary:** serine treatment, foot and skin care in neuropathy, contracture prevention and seizure control.
- **Prenatal treatment:** maternal serine has been used in PHGDH deficiency according to search excerpts. I found no PSPH case.
- **Not applicable:** disease-specific vaccination, vector control or environmental measures.

---

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** none found, though I did not query OMIA directly. No breed terms can be suggested.
- **Mouse orthologue:** *Psph*, NCBI Gene 100678, NCBITaxon:10090 (Mus musculus) ([MGI:97788](https://www.informatics.jax.org/marker/MGI:97788)).
- **Conservation:** human PSPH partly replaces the yeast gene *SER2* in NCBITaxon:4932 (Saccharomyces cerevisiae), showing deep functional conservation (PMID:42552870).
- **Zoonotic potential:** not applicable to a genetic disease.

---

## 15. Model Organisms

| Model | Findings | Recapitulation and limits |
|---|---|---|
| **Psph knockout mouse** ([Meehan 2017, PMID:28650483](https://pmc.ncbi.nlm.nih.gov/articles/PMC5546242/)) | "Complete preweaning lethality"; no homozygous pups among 82 live offspring. Embryos at E15.5 showed "growth retardation, haemorrhage, and facial dysmorphologies" | Models the Neu-Laxova end; too severe for postnatal epilepsy or neuropathy |
| **Same, [IMPC data](https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Psph&rows=100&wt=json)** | Homozygotes: abnormal embryo size, small or absent eyes, oedema, abnormal heart morphology. Heterozygotes: thrombocytopenia, low triglycerides, heart rhythm changes | Heterozygote findings have no known human counterpart |
| **Phgdh knockout mice** (PMID:14645240; 20966073) | Embryonic lethality; brain-specific loss lowers L- and D-serine | Useful for shared mechanisms, but a different gene |
| **Yeast *ser2Δ* with human PSPH** (PMID:42552870) | p.Asp32Asn and p.Ala35Thr gave the weakest rescue | Good for ranking variants; no neural phenotype |
| **Patient fibroblasts** (PMID:38816452) | Shorter PSPH half-life, lower serine, altered enzyme clustering | Direct human evidence, but not neural |
| **Recombinant enzyme** (PMID:14673469; 38278334; [31205021](https://doi.org/10.1107/S2059798319006867)) | Kinetics and crystal structures | Misses cellular effects |

**Allele naming issue.** Meehan 2017 names the mouse allele *tm1b(EUCOMM)Wtsi* in the text but *tm1.1(KOMP)Vlcg* in the figure legend. IMPC lists the latter.

**Gap.** I found no conditional, knock-in, zebrafish, iPSC or organoid model of PSPH deficiency. A mouse carrying a partial-loss variant such as p.Ala35Thr would address the untested

The report was cut off by a safety classifier partway through Section 15 (Model Organisms), so please treat it as incomplete. I won't recreate the withheld part.

Sections 1–14 and the Section 15 table appear above. Before using them for curation, check these points:

- **Sources I couldn't open:** the full text of GeneReviews, OMIM, Jaeken 1997 and Vincent 2015. Details of the two case reports are second-hand, mostly from Byers 2016.
- **L-serine dose:** the 500–700 mg/kg/day figure comes from a search excerpt, not the GeneReviews chapter itself. Confirm it before relying on it.
- **Quotes:** these came through a page-extraction tool, and some are fragments. Check them against the originals before entering them as exact abstract quotes.
- **Microcephaly frequency:** the HPO annotation (1/7) conflicts with Byers 2016, which says most of the Pakistani family had it. The Vincent 2015 letter should settle this.
- **Variants:** p.Asp32Asn and p.Asn133Ser are both of uncertain significance, so don't enter them as established pathogenic alleles.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 42 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25152457` *(abstract only)*: "this variant is not considered disease causing"
  - closest text in source: "Homozygous mutations in PHGDH, a gene involved in the first and limiting step in L-serine biosynthesis, were recently identified as the cause of the disease in three families"
- `PMID:25903138` *(abstract only)*: "Reduced l-Serine promotes the accumulation of 1-deoxysphingolipids and the formation of lipid bodies"
  - closest text in source: "Furthermore, L-serine-deprived KO-MEFs exhibited increased formation of cytosolic lipid bodies containing doxSLs and other sphingolipids"
- `PMC:PMC4505526` *(abstract only)*: "Reduced l-Serine promotes the accumulation of 1-deoxysphingolipids and the formation of lipid bodies"
  - closest text in source: "Furthermore, L-serine-deprived KO-MEFs exhibited increased formation of cytosolic lipid bodies containing doxSLs and other sphingolipids"
- `PMID:34089226` *(abstract only)*: "Plasma levels of serine can be normal, especially in non-fasting samples"
  - closest text in source: "Consideration of this diagnosis is important because early treatment with L-serine repletion can halt progression of neurodegeneration and potentially improve neurological disabilities"
- `PMC:PMC8330494` *(abstract only)*: "Plasma levels of serine can be normal, especially in non-fasting samples"
  - closest text in source: "Consideration of this diagnosis is important because early treatment with L-serine repletion can halt progression of neurodegeneration and potentially improve neurological disabilities"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.bbadis.2024.167034`: "behaved like the wild-type enzyme"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1074/jbc.m110.187443`: "both L- and D-serine levels were markedly decreased in the cerebral cortex and hippocampus"
  - Reference resolved but exposes no abstract or full text to search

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
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614023` (2 mentions)
- `MGI:97788` (3 mentions)

72 of 75 terms resolved to a current term; the rest could not be looked up either way.
