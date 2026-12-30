---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.497946'
end_time: '2026-12-30T17:05:12.065803'
duration_seconds: 607.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 2, Autosomal Dominant
  mondo_id: MONDO:0013139
  category: Mendelian
  causal_genes: GFI1
  omim_id: OMIM:613107
  synonyms: neutropenia, severe congenital 2, autosomal dominant; GFI1 autosomal dominant
    severe congenital neutropenia; autosomal dominant severe congenital neutropenia
    caused by mutation in GFI1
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
  web_search_requests: 7
  num_turns: 33
  total_cost_usd: 2.6808509700000003
  session_id: 91eeaac1-4b2f-495c-b4c6-7f28f07585c5
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 268
  retrieval_calls: 264
  assistant_text_blocks: 4
citation_count: 48
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 9
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:37008163
  - PMID:19775295
  - PMID:32066420
  - PMID:26447191
  relevance_assessed: 35
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 59
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 58
  not_configured: 3
  not_configured_terms:
  - DOID:0112131
  - ORPHA:486
  - OMIM:613107
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 2, Autosomal Dominant
- **MONDO ID:** MONDO:0013139 (if available)
- **Causal gene(s):** GFI1
- **OMIM:** OMIM:613107
- **Synonyms:** neutropenia, severe congenital 2, autosomal dominant; GFI1 autosomal dominant severe congenital neutropenia; autosomal dominant severe congenital neutropenia caused by mutation in GFI1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 2, Autosomal Dominant** covering all of the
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

The article pages are blocked to automated readers, so I'm now pulling the abstracts and full texts through NCBI's and Europe PMC's public APIs.

Two PDFs were saved locally in the session folder, so I'll read those directly.

## Summary

I read all four papers at the later offsets. Several first-pass summaries were wrong: the GFI1 text in Xia 2009 and the GFI1 row in the 2023 guideline are verbatim in the pages, and the "225" figure in Muench 2020 is verbatim too. Quotes below are kept under 125 characters, since all four sources are non-preapproved. Everything else is paraphrase.

**Gaps:** None of the four papers gives per-patient age, ANC, G-CSF dose, infection history, marrow findings or leukaemia status for the GFI1 patients. Xia 2009 does not link any table row to a named GFI1 variant.

## 1. Xia 2009 (PMC2783282, Br J Haematol)

Read: offsets 0 and 39917 verbatim. Table 2 rows 34–73 and the footnotes past offset 79834 are summary only.

- **Cohort:** 162 SCN patients were ELANE-genotyped. 73 were resequenced for other genes: 28 with ELANE variants and 45 without. The GFI1 variants below come from this resequencing.
- **N382S:** One patient. No other mutation was found. The text notes a "high basal level of circulating monocytes" and "striking monocytosis after treatment with G-CSF" (cites Table 2). It matches a previously published case (Person 2003). Counted as pathogenic because it was previously reported.
- **R412X:** Novel, not in SNP databases. SIFT predicts it is deleterious. No ELANE co-variant is mentioned.
- **L400F and P107A:** Both novel. Each was seen in a patient who also had an ELANE variant. L400F is predicted deleterious by SIFT.
- **Pathogenicity rule:** For GFI1, only previously reported variants were counted as pathogenic, so R412X, L400F and P107A were not counted.
- **Leukaemia:** No statement for the GFI1 patients. The authors recommend "GFI1 genotyping should be considered in patients with SCN who exhibit extreme monocytosis."
- **Tables:** Only Tables 1 and 2 exist in the read text. Table 1 covers 28 ELANE-mutant patients and Table 2 covers 45 ELANE-wild-type patients. Both have the same columns: patient ID, sex, AML/MDS, WBC, RBC, MCV, platelets, ANC, AMC, ALC, post-G-CSF ANC, post-G-CSF AMC. There is no age, G-CSF dose, infection, marrow or co-mutation column, and no Table 3.
- **Mapping:** The text does not give IDs for the GFI1 patients. Table 2 contains the N382S patient, because the text cites it there, but not which ID. Row 22 has pre-G-CSF AMC 4.69 and post-G-CSF AMC 10.71. Nothing in the text links it to N382S, so treat that as unmatched.
- Figure 3 (genotypes) is an image and was not readable.

## 2. Muench 2020 (PMC8041154, Nature)

Read: offsets 0, 39917 and 79834 verbatim. Methods and most Extended Data legends are verbatim. The Figure 4 legend itself was not in the verbatim text.

- **Human resequencing:** "Clinical resequencing of 225 neutropenia-patients identified" previously reported and novel GFI1 polymorphisms of unknown significance. The number carrying variants is not stated. The variant list is in Supplementary Information, which I could not read.
- **Human SCN neutrophils (Results, verbatim):** SCN-patient and age-matched donor neutrophils were captured by Fluidigm C1v4. The authors state "SCN patients display innate immune defects in spite of G-CSF therapy." SCN-patient blood neutrophils showed a "blunted oxidative burst response" (Fig 4k). The conclusion is that "genetic or cytokine rescue of granulocyte specification is not sufficient" to rescue post-commitment effector programs.
- **Fig 4 content (from Results):** Panel g shows genes differentially expressed in SCN neutrophils. Panel h shows enrichment for Gfi1-ZnF6-dependent processes such as translation, chemotaxis and defense response. Panels j and k show the oxidative burst defect in mouse and human cells.
- **Patient numbers and clinical features:** Not stated in the read text. ED Fig 10 says only "representative of one experiment per donor" and gives no donor count.
- **Patient consent:** Patient and donor samples were obtained under an approved IRB protocol at Cincinnati Children's Hospital, with informed consent.
- **Patient variants:** The human patient variants are not named in the read text. The mouse knock-ins are N382S, K403R and R412X, made by ZFN editing.
- **Extended Data Fig 1 (legend):** Panel b maps FACS results for patient-derived GFI1 variants in LSK cells onto the protein. Panels m–o are "representative of two independent experiments."
- **Human GFI1 expression:** GFI1 is predicted to be imprinted. RNAscope with intronic probes showed a monoallelic pattern.
- **iPSC:** The authors wrote that iPSCs with one R412X allele express only the mutant allele and are blocked in granulopoiesis. They used CRISPR-Cas9 to introduce R412X into iPSC line iPSC286C11, derived from a healthy individual. Clones were confirmed by PCR, digestion, Sanger sequencing and karyotype. Differentiation was a three-step protocol: STEMdiff, then SCF, IL-3 and GM-CSF for 5 days, then G-CSF for 5 days.

## 3. EHA/EuNet-INNOCHRON treatment guideline 2025 (PMC12001981, HemaSphere 9:e70113)

Read: body text verbatim from offsets 0 to about 119,748, which covers the whole body. The reference list is not reported.

- **HSCT (Box 13, verbatim):** Evaluate individually and share with the patient or family (93%).
  - *Strong (100%):* (1) established transformation to MDS/AL or high-risk dysplasia, including monosomy 7, trisomy 8, trisomy 21, RUNX1, ASXL1 or SETBP1 mutations. "CSF3R mutations alone are not an indication of HSCT." (2) GATA2, high-risk ELANE, or biallelic TP53 clones in SDS. (3) No G-CSF response, poor response, or poor infection control at any dose.
  - *Potential (93%):* G-CSF at intermediate doses of 10–15 mcg/kg/d with an HLA-identical sibling or matched donor.
  - *Weak (100%):* Response at doses up to 10 mcg/kg/d, good tolerability and adherence, controlled infections, and no matched donor.
- **Poor-response definition, inconsistent:** Box 13 gives "no response" as doses above 20 mcg/kg/d and "poor response" as doses of 10–20 mcg/kg/d failing to reach ANC 1.0 × 10^9/L. The main text calls poor responders those "requiring more than 10 mcg/kg/d." The text also cites SCNIR data: 15-year MDS/AL incidence of 34% above 8 mcg/kg/d versus 15% below.
- **Vaccination (Box 12, all 100%):** Patients without T-, B- or NK-cell immunodeficiency should receive routine inactivated and live vaccines per national schedules. Consult an immunologist if there is underlying immunodeficiency. All patients should get an approved influenza and COVID-19 vaccine. Immunise close contacts. Live vaccines are indicated if immunodeficiency is excluded, using CD4+ thresholds of >0.5 × 10^9/L in adults, >1.0 at ages 1–6, and >1.5 under age 1.
- **Monitoring:** No monitoring-frequency section. The read text includes only: ANC nadirs should be measured before subsequent injections; "Strict hematologic surveillance of SDS patients is required"; and frequent periodontal examinations in severe CN and CyN (Box 10).
- **CSF3R:** Only the HSCT statement above.
- **Pregnancy:** Not covered in this guideline.
- **Novel therapies (verbatim-based):**
  - High-dose nicotinamide may reduce G-CSF dose and infections. It was well tolerated, and some patients took it for over a year. The evidence is limited.
  - Novel granulopoietic proteins: "no clinical studies have been reported so far."
  - Mavorixafor, an oral CXCR4 antagonist, was "approved in April 2024 as the first oral therapy for WHIM syndrome" in the US, for ages 12 and up. Other chronic neutropenia trials are ongoing.
  - SGLT-2 inhibitors such as empagliflozin improved neutropenia in GSD-Ib and G6PC3 patients. The G6PC3 literature is limited.
  - Gene therapy: CRISPR/Cas9 ELANE knockout or HDR correction. "The gene therapy approach is certainly promising but still experimental."

## 4. EHA/EuNet-INNOCHRON diagnosis and management guideline 2023 (PMC10065839, HemaSphere 7:e872)

Read: full body text verbatim from offsets 0 to about 119,748. This includes Table 2, Table 3, all boxes and the pregnancy and neonatal sections. The reference list is not reported.

- **Table 2, GFI1 row (verbatim):** Under "Associated with various extrahematological manifestations." Inheritance AD. Notes: "Sometimes maturation arrest, lymphopenia, increased numbers of immature myeloid cells in the peripheral blood", plus an inner ear defect. For context, ELANE is AD with maturation arrest, and CSF3R is AD and "unresponsive to G-CSF."
- **Follow-up (Box 8):**
  - "CBC with differential white blood cell counts and morphological evaluation every 3–4 months."
  - Patients with MDS/leukaemia-gene mutations, especially VAF >10%, need closer follow-up at more than 4 times a year.
  - "When approaching adulthood, CN patients should be transferred to a dedicated hematology specialist."
  - Annual BM with cytogenetics for congenital BM failure syndromes, independent of ANC and G-CSF (Box 4). "Annual BM evaluation is highly recommended in children with CN."
  - Annual NGS leukaemia panel and SNP array, or deep CSF3R/RUNX1/TP53 sequencing, are recommended in the natural-history text.
- **Pregnancy (Box 10, verbatim):** G-CSF for all patients on G-CSF before pregnancy and all with severe CN. For others, G-CSF "might be considered." Check ANC frequently in pregnancy, especially in AIN. The newborn's neutrophil count should be checked after delivery. The text says "Available data support the continuation of G-CSF treatment in women with different types of SCN throughout the pregnancy."
- **Neonatal (verbatim):**
  - "In healthy and at term newborns between 6 and 24 hours of age, neutropenia is defined as an ANC <6.0–7.0 × 10^9/L." It falls to about 3 × 10^9/L by about 72 hours. Preterm thresholds are lower.
  - NAN: a G-CSF dose of 10 μg/kg has been reported as beneficial. Giving G-CSF "up to recovery of ANC" should probably be considered.
  - NAN secondary to maternal AIN: "We, therefore, suggest that G-CSF should be offered to the mothers."
  - Transient neutropenia of infants: typically about 3–4 weeks in former preterm infants with anaemia of prematurity.
- **Bone density:** No such section appears in the body text.
- **Genetic counselling:**
  - Testing helps to "offer genetic counseling to affected patients and family members."
  - Unaffected related HSCT donors should undergo genetic screening.
  - Box 6: "Screening for known mutations is recommended in family members."
  - Genetic counselling before conception is "crucial" (pregnancy section).

# Severe Congenital Neutropenia 2, Autosomal Dominant (GFI1): Disease Characteristics Report

**Scope.** This report covers the disease caused by heterozygous germline variants in ***GFI1*** (growth factor independent 1 transcriptional repressor), MONDO:0013139 (neutropenia, severe congenital, 2, autosomal dominant), OMIM 613107. It is not the *ELANE* disease (SCN1, OMIM 202700).

**How to read the evidence**
- GFI1 disease is ultra-rare. Statements tagged **[SCN-general]** come from mixed or mainly non-GFI1 cohorts and are extrapolations.
- Evidence types are tagged **[human]**, **[mouse]**, **[zebrafish]**, **[in vitro]** and **[computational]**.
- Person 2003 and part of the Möröy 2015 review were read directly as PDFs. Other papers were read through a retrieval tool as abstracts or full text, so check their quotes against the source before curation.
- Not accessible: the OMIM entry, the Orphanet page, GeneReviews, the Zarebski 2008 full text and the Boutakoglou 2022 text. Two GFI1 patient reports have no abstract (PMID 36112213, PMID 38899356), so their findings are not represented here.

---

## 1. Disease Information

**Overview.** SCN2 is a dominantly inherited failure of neutrophil production. UniProt describes maturation arrest at the promyelocyte level, absolute neutrophil count (ANC) below 0.5 × 10⁹/L and early severe bacterial infections ([UniProt Q99684](https://rest.uniprot.org/uniprotkb/Q99684.txt)). Three features help distinguish it from other SCN types:
- marked monocytosis
- reduced lymphocyte subsets
- circulating immature-appearing myeloid cells

All three were described in the discovery paper ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013139; parent MONDO:0008742 (autosomal dominant severe congenital neutropenia) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013139) |
| OMIM | 613107 (phenotype); 600871 (gene) | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/GFI1) |
| Disease Ontology / GARD / MedGen / UMLS / MeSH | DOID:0112131 / 0015616 / 413975 / C2751288 / C567748 | OLS4 |
| Orphanet | ORPHA:486, which maps to the autosomal dominant SCN parent and not specifically to GFI1 | OLS4 |
| ICD-10 | D70, seen only in search results for an Orphanet mirror; verify before use | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5705) |
| ICD-11 | Not found | – |

**Synonyms:** SCN2; neutropenia, severe congenital 2, autosomal dominant; GFI1 autosomal dominant severe congenital neutropenia; autosomal dominant severe congenital neutropenia caused by mutation in GFI1 (OLS4).

**Data source type.** Disease-level resources, built on a small number of individually described patients and families.

---

## 2. Etiology

**Primary cause [human].** Heterozygous germline *GFI1* variants. Person et al. screened 105 unrelated *ELA2* (*ELANE*)-negative neutropenic probands: 49 with SCN and 56 with nonimmune chronic idiopathic neutropenia of adults (NI-CINA). They found two *GFI1*-mutant probands and reported "dominant negative zinc finger mutations that disable transcriptional repressor activity" ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)).

**Genetic risk factors**
- An affected parent, or a de novo variant. One patient carried two de novo changes on a single allele ([PMID 20560965](https://pubmed.ncbi.nlm.nih.gov/20560965/)).
- The common variant p.Ser36Asn is not an SCN2 cause. ClinVar lists it as benign/likely benign ([VCV000259699](https://www.ncbi.nlm.nih.gov/clinvar/variation/259699/)). It is associated with acute myeloid leukemia (AML), with an odds ratio of 1.6 ([PMID 20075157](https://pubmed.ncbi.nlm.nih.gov/20075157/)).

**Environmental risk factors.** None is known to cause the disease.

**Protective factors.** No genetic or environmental protective factor for SCN2 was found.

**Gene–environment interaction [mouse].** Microbial exposure modifies the phenotype in Gfi1-deficient mice:
- *Gfi1*-null mice "demonstrate normal bone mass and survival" under strict pathogen-free conditions, but have low bone mass after pathogen exposure ([PMID 29879182](https://pubmed.ncbi.nlm.nih.gov/29879182/)).
- They also "succumb to low doses" of endotoxin that wild-type mice tolerate ([PMID 11810106](https://pubmed.ncbi.nlm.nih.gov/11810106/)).

No equivalent human data were found.

---

## 3. Phenotypes

The Human Phenotype Ontology annotates only four terms to OMIM:613107, all without frequencies ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:613107)):
- HP:0000006 (Autosomal dominant inheritance)
- HP:0001875 (Decreased total neutrophil count)
- HP:0012311 (Increased total monocyte count)
- HP:0010976 (Decreased total B cell count)

### Detailed patients [human]

| Report | Variant | Findings |
|---|---|---|
| Person 2003, proband, 4-month-old boy | N382S | ANC zero; monocytes 2,756/µL |
| Person 2003, paternal half-brother, 3 y | N382S | "identically affected"; poor lymphocyte proliferation; immunoglobulin isotypes and vaccine titers present |
| Person 2003, father, 27 y | N382S | ANC 900/µL; monocytes 1,200/µL; childhood recurrent pneumonia and pyogenic abscesses that abated; CD4 T cells 624/µL (normal comparator 1,186); naive CD4 T cells 78/µL (comparator 379); B cells 3.5% (comparator 6.2%) |
| Person 2003, woman, 66 y | K403R | NI-CINA; neutrophils <1,700/µL; monocytes >600/µL; no known infectious complications |
| Xia 2009, one patient ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)) | N382S | High basal monocytes and "striking monocytosis after treatment with G-CSF" |
| Venugopal 2020, one family ([PMID 32066420](https://pubmed.ncbi.nlm.nih.gov/32066420/)) | N382S | 10 individuals with neutropenia, 8 of them with monocytosis; confirmed carriers aged 20–75 y |
| Armistead 2010, man, 25 y ([PMID 20560965](https://pubmed.ncbi.nlm.nih.gov/20560965/)) | N382S + K403R, same allele, de novo | Cyclic neutropenia, 18–21-day cycle; frequent childhood infections |

### Phenotype summary

| Phenotype | HPO term | Type | Onset and course | Frequency |
|---|---|---|---|---|
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | Lab | Infancy; severe in children, sometimes milder in adults | Nearly all described; it is the ascertainment criterion |
| Monocytosis | HP:0012311 (Increased total monocyte count) | Lab | Persistent; can rise on G-CSF | 8/10 in one family; reported in all four Person 2003 carriers and the Xia patient |
| Low CD4 T cells | HP:5210418 (Decreased total CD4+ T cell count) | Lab | Documented in an adult; similar trend in his son | Two people in one family |
| Low naive CD4 T cells | HP:0410378 (Decreased naive CD4+ T cell proportion) | Lab | As above | As above |
| Low B cells | HP:0010976 (Decreased total B cell count) | Lab | As above | As above |
| Poor lymphocyte proliferation | HP:0031378 (Abnormal lymphocyte proliferation) | Lab | As above | As above |
| Immature circulating myeloid cells | HP:0032236 (Increased circulating immature neutrophil count) | Lab | Adult carrier | Closest HPO term; cells had mixed features |
| Promyelocytic arrest | HP:0033607 (Bone marrow arrest at the promyelocytic stage) | Marrow | – | "Sometimes maturation arrest" ([2023 guideline](https://pubmed.ncbi.nlm.nih.gov/37008163/)) |
| Recurrent pneumonia | HP:0006532 (Recurrent pneumonia) | Clinical | Childhood; abated in one adult | Case-level |
| Pyogenic abscesses | HP:0002722 (Recurrent abscess formation) | Clinical | Childhood | Case-level |
| Recurrent bacterial infection | HP:0002718 (Recurrent bacterial infections) | Clinical | Childhood | Not quantified |

**Hearing.** This is an open question.
- *Gfi1*-null mice have inner ear defects, but Person et al. found "no evidence of these or other developmental problems" in humans.
- The 2023 guideline table nonetheless lists an inner ear defect for GFI1.
- In the Venugopal family, hearing loss was attributed to a separate *MYO6* variant. One GFI1 carrier without the *MYO6* variant had slight hearing loss.
- HP:0000365 (Hearing impairment) should not be annotated as an established feature.

**Not demonstrated for GFI1 specifically [SCN-general].** HP:0000230 (Gingivitis), HP:0000704 (Periodontitis), HP:0000155 (Oral ulcer), HP:0100806 (Sepsis) and HP:0000938 (Osteopenia). About 40% of people with SCN overall have decreased bone density ([MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/)).

**Quality of life.** No GFI1-specific measures were found. In *ELANE* neutropenia, infections left permanent consequences in 33% of patients, most often tooth loss ([PMID 34340247](https://pubmed.ncbi.nlm.nih.gov/34340247/)).

---

## 4. Genetic and Molecular Information

**Causal gene.** HGNC:4237 (GFI1); NCBI Gene 2672; 1p22.1; MANE transcript NM_005263.5 ([HGNC](https://rest.genenames.org/fetch/symbol/GFI1)). The protein has 422 amino acids, an N-terminal SNAG domain (residues 1–20) and six C2H2 zinc fingers ([UniProt](https://rest.uniprot.org/uniprotkb/Q99684.txt)).

### Variants

| Variant (NM_005263.5) | Domain | ClinVar status | Population frequency | Functional evidence |
|---|---|---|---|---|
| c.1145A>G, p.Asn382Ser (rs28936381); originally "1412A→G" | Zinc finger 5 | **Pathogenic**, multiple submitters, no conflicts ([VCV000008739](https://www.ncbi.nlm.nih.gov/clinvar/variation/8739/)) | No gnomAD frequency returned by Ensembl | Abolishes DNA binding and repression; dominant negative [in vitro, mouse] |
| c.1208A>G, p.Lys403Arg (rs28936382); originally "1475A→G" | Zinc finger 6 | **Conflicting classifications** ([VCV000008740](https://www.ncbi.nlm.nih.gov/clinvar/variation/8740/)) | About 5.8 × 10⁻⁵ exomes; 5.3 × 10⁻⁵ genomes ([Ensembl](https://rest.ensembl.org/variation/human/rs28936382?content-type=application/json;pops=1)) | DNA binding retained; repression diminished; dominant negative in reporter assays |
| p.Arg412Ter (R412X) | Zinc finger 6 | Not found in the ClinVar records reviewed | Novel when reported | Smaller, less abundant protein; blocks granulopoiesis [mouse, human iPSC] |
| p.Leu400Phe, p.Pro107Ala | Zinc finger 6 / intermediate region | Not found in the records reviewed | Novel when reported | Each occurred with an *ELANE* variant, so causality is doubtful ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)) |
| p.Ser36Asn | Intermediate region | Benign/likely benign | About 4–5% in gnomAD | AML association only |

**Curation notes**
- N382S is the only variant with strong, convergent evidence. It segregated with neutropenia in six tested relatives, and the authors classified it as pathogenic under ACMG criteria ([PMID 32066420](https://pubmed.ncbi.nlm.nih.gov/32066420/)).
- K403R should be treated cautiously. It was found in one patient with adult-diagnosed neutropenia and no family available for study, it is present in population databases, and hemizygous K403R mice have normal steady-state neutrophils (section 15).
- Most other single-gene missense records reviewed in ClinVar are of uncertain or conflicting significance. This was not an exhaustive review; the gene has 916 ClinVar records.
- In silico tools disagree on N382S [computational]: SIFT deleterious (0), PolyPhen benign (0.446) ([Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_005263.5:c.1145A%3EG?content-type=application/json&refseq=1)).

**Variant class.** Mostly missense, plus one nonsense variant in the last zinc finger.

**Origin.** Germline. Mosaicism was excluded in the mildly affected father in Person 2003. A separate report describes transient *GFI1* sequence changes with mosaic tetraploidy in a 15-year-old with neutropenia ([PMID 17096407](https://pubmed.ncbi.nlm.nih.gov/17096407/)); its relationship to SCN2 is unclear.

**Modifier genes.** No human modifier is established. In mice, *Irf8* dosage modifies granulocyte specification ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)). Lowering *HoxA9* corrects progenitor defects but not the granulopoietic block ([PMID 19346496](https://pubmed.ncbi.nlm.nih.gov/19346496/)).

**Epigenetics.** GFI1 is an epigenetic repressor. It recruits histone deacetylases, the demethylase LSD1 (KDM1A) and the methyltransferase G9A (EHMT2) to target genes ([PMID 26447191](https://pubmed.ncbi.nlm.nih.gov/26447191/)). Muench et al. also observed a monoallelic *GFI1* expression pattern and noted that *GFI1* is predicted to be imprinted ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)). The clinical meaning is unproven.

**Chromosomal abnormalities.** No recurrent constitutional rearrangement causing SCN2 was found. Large 1p copy-number gains in ClinVar include *GFI1* among many genes and should not be read as SCN2 alleles.

---

## 5. Environmental Information

- **Toxins, radiation and lifestyle:** no causal role was found.
- **Infectious agents:** these are consequences, not causes. In *ELANE* neutropenia without G-CSF **[SCN-general]**, common pathogens were *Staphylococcus aureus* (37.4%), *Escherichia coli* (20%) and *Pseudomonas aeruginosa* (16%). Fungal infections were 1% ([PMID 34340247](https://pubmed.ncbi.nlm.nih.gov/34340247/)).
- **Mouse correlates:** *Gfi1* R412X mice are susceptible to *Candida albicans* and *S. aureus* ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)). Clinical relevance in humans is not established.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **A heterozygous germline *GFI1* variant**, typically N382S, **alters** a C-terminal zinc finger. *Demonstrated [human].*
2. **N382S abolishes DNA binding, which results in** loss of repressor activity and dominant-negative interference with the wild-type protein. *Demonstrated [in vitro, mouse].* How the interference occurs is *inferred*: the mutant probably still engages partner proteins.
   - *Branch, K403R:* DNA binding is kept but repression is reduced; failed cofactor association is *inferred*.
   - *Branch, R412X:* the truncated, less abundant protein still occupies most loci but **fails to** control chromatin accessibility, including at *Irf8*. *Demonstrated [mouse].*
3. **Lost repression leads to** abnormal expression of GFI1 targets. *Demonstrated.* Targets include *CSF1* and its receptor, *Irf8*, *ELANE*, *HoxA9/Pbx1/Meis1*, miR-21 and miR-196b.
4. **The effect then branches:**
   - **4a. Lineage diversion.** De-repressed monocytic genes **cause** granulocyte–monocyte progenitors to become monocytic, which **results in** monocytosis and fewer neutrophil precursors. *Demonstrated [mouse]; consistent with human blood findings.*
   - **4b. Differentiation block.** Raised miR-21 and miR-196b together, and impaired G-CSF signaling, **block** granulocyte maturation. *Demonstrated [mouse, in vitro].*
   - **4c. Elastase excess and cell death.** Lost repression **raises** neutrophil elastase. *Demonstrated in two human carriers.* That this injures precursors as in *ELANE* disease is *inferred*. Premature apoptosis was shown only in N382S-expressing 32D cells.
   - **4d. Lymphoid effects.** Impaired GFI1 function **reduces** naive CD4 T cells and B cells. *Association in humans; Gfi1-deficient mice have T- and B-cell developmental defects.*
5. **Branches 4a–4c lead to** severe neutropenia with sometimes promyelocytic arrest.
6. **Neutropenia leads to** recurrent bacterial infection.
   - *Parallel branch:* neutrophils that do form have intrinsic effector defects, which **may leave** residual infection risk even when counts improve. *Demonstrated in mice; supported by human SCN neutrophils.*

### Supporting evidence

**DNA binding and dominant negativity.** Asn382 contacts DNA in the minor groove. In reporter assays "N382S abolished and K403R diminished repressor activity" ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)). Zarebski et al. confirmed that "The N382S mutation inhibited GFI1 DNA binding and resulted in a dominant-negative block to murine granulopoiesis" ([PMID 18328744](https://pubmed.ncbi.nlm.nih.gov/18328744/)). Mice lacking one *Gfi1* copy are normal, which argues against simple haploinsufficiency for N382S.

**CSF1 axis.** "Gfi1N382S selectively derepressed the monopoietic cytokine CSF1 and its receptor" ([PMID 18328744](https://pubmed.ncbi.nlm.nih.gov/18328744/)). *Csf1*-deficient cells expressing the mutant still formed neutrophils, which places CSF1 downstream and makes it functionally important.

**Elastase axis.**
- GFI1 binds and represses the *ELANE* promoter.
- Elastase activity in the N382S father's cells was 2.33 times the mean of two controls ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)).
- N4BP2L2 (PFAAP5) lets elastase potentiate GFI1 repression, forming a feedback loop ([PMID 19506020](https://pubmed.ncbi.nlm.nih.gov/19506020/)).

**Apoptosis.** N382S in 32D cells raised C/EBPε and elastase and "resulted in premature apoptosis and reduced proliferation of cells induced to differentiate with G-CSF" ([PMID 16500901](https://pubmed.ncbi.nlm.nih.gov/16500901/)).

**G-CSF signaling.** Gfi1 promotes RasGRP1. "Expression of RasGRP1 in Gfi1-deficient cells rescues Erk1/2 activation by G-CSF" ([PMID 20203268](https://pubmed.ncbi.nlm.nih.gov/20203268/)).

**MicroRNA.** "GFI1-mutant SCN patient and Gfi1(-/-) mice display deregulated expression of miR-21 and miR-196B" ([PMID 19278956](https://pubmed.ncbi.nlm.nih.gov/19278956/)).

**Chromatin.** The SNAG domain must be methylated to recruit LSD1; without this it "lacks repressor function due to failure of LSD1 recruitment" ([PMID 27480105](https://pubmed.ncbi.nlm.nih.gov/27480105/)).

**Single-cell and multi-omics [mouse, human cells]** ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)):
- "GFI1-target genes are altered sequentially, as cells go through successive states of differentiation."
- 51–55% of R412X granulocyte–monocyte progenitors were monocytic, about three times control levels. Cells beyond the first pro-neutrophil stage fell 6.5-fold.
- Correcting specification, by *Irf8* reduction or a second mutant allele, restored some neutrophils but not normal function.
- SCN-patient neutrophils showed a "blunted oxidative burst response" despite G-CSF. The accessible text does not state these donors' genotypes.

**Metabolic, proteomic, lipidomic and spatial data.** No SCN2-specific studies were found.

### Ontology terms

- **Processes:**
  - GO:0030223 (neutrophil differentiation)
  - GO:0030851 (granulocyte differentiation)
  - GO:0030224 (monocyte differentiation)
  - GO:0045165 (cell fate commitment)
  - GO:0000122 (negative regulation of transcription by RNA polymerase II)
  - GO:0038158 (granulocyte colony-stimulating factor signaling pathway)
  - GO:0038145 (macrophage colony-stimulating factor signaling pathway)
  - GO:0006915 (apoptotic process)
  - GO:0042742 (defense response to bacterium)
- **Molecular function:** GO:0001227 (DNA-binding transcription repressor activity, RNA polymerase II-specific)
- **Cells:**
  - CL:0000557 (granulocyte monocyte progenitor cell)
  - CL:0000836 (promyelocyte)
  - CL:0000775 (neutrophil)
  - CL:0000576 (monocyte)
  - CL:0000895 (naive thymus-derived CD4-positive, alpha-beta T cell)
  - CL:0000236 (B cell)

---

## 7. Anatomical Structures Affected

- **Primary site:** UBERON:0002371 (bone marrow), where granulopoiesis fails.
- **Also affected:** UBERON:0000178 (blood).
- **Secondary sites of infection:** UBERON:0002048 (lung), documented as recurrent pneumonia. Pyogenic abscesses are documented without a stated site. UBERON:0001828 (gingiva) and UBERON:0002097 (skin of body) are **[SCN-general]** sites.
- **Spleen:** UBERON:0002106 (spleen) enlargement occurs in N382S mice and as a G-CSF effect. It was not reported in the human GFI1 cases reviewed.
- **Subcellular:** GO:0005634 (nucleus) and GO:0017053 (transcription repressor complex).
- **Lateralization:** not applicable to this systemic blood disorder.

---

## 8. Temporal Development

- **Onset:** congenital. The index child was identified at 4 months. Milder carriers may be recognized only as adults.
- **Course:** chronic. The N382S father's infections abated during childhood, and his ANC was 900/µL at 27 years. The authors suggested aging-related accumulation of indistinct myeloid cells or ascertainment bias as explanations ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)).
- **Pattern:** usually persistent. The double-mutant patient had cyclic neutropenia, which shortened to 15–18-day cycles on G-CSF. His authors regarded GFI1 causality as unproven ([PMID 20560965](https://pubmed.ncbi.nlm.nih.gov/20560965/)).
- **Stages:** no formal staging exists. Transformation to myelodysplasia or AML is the feared late stage in SCN generally.
- **Critical period:** the first year of life carried the highest infection risk in *ELANE* neutropenia **[SCN-general]** ([PMID 34340247](https://pubmed.ncbi.nlm.nih.gov/34340247/)).

---

## 9. Inheritance and Population

**Epidemiology**
- No SCN2-specific prevalence or incidence was found.
- All SCN: about 1 in 200,000 ([MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/)).

**Contribution of *GFI1* to SCN cohorts**

| Cohort | GFI1-positive |
|---|---|
| 49 *ELANE*-negative SCN probands ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)) | 1 |
| 162 mostly North American SCN patients, 73 resequenced ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)) | 1 with N382S; 1 more with R412X, not counted as pathogenic |
| 27 Iranian SCN patients ([PMID 23454784](https://pubmed.ncbi.nlm.nih.gov/23454784/)) | 0 |
| 60 children with chronic neutropenia ([PMID 37993852](https://pubmed.ncbi.nlm.nih.gov/37993852/)) | 0 |

**Genetic features**
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** neutropenia appears high. Five of six tested N382S carriers in one family had blood-confirmed neutropenia, and the sixth self-reported low counts. Monocytosis is "partially penetrant" ([PMID 32066420](https://pubmed.ncbi.nlm.nih.gov/32066420/)). These estimates rest on very few families.
- **Expressivity:** variable, both within and between families.
- **Anticipation, founder effects, germline mosaicism:** no evidence found.
- **Consanguinity and carrier frequency:** not relevant to a dominant disorder.
- **Sex ratio, ethnicity and geography:** too few cases to assess.

---

## 10. Diagnostics

**Laboratory and marrow evaluation**
- Severity cutoffs: moderate at ANC 0.5–1.0 × 10⁹/L, severe at <0.5 × 10⁹/L; agranulocytosis is used below 0.2 × 10⁹/L ([2023 European guideline, PMID 37008163](https://pubmed.ncbi.nlm.nih.gov/37008163/)).
- Marrow should be examined before G-CSF is started (same guideline): NCIT:C15644 (Bone Marrow Aspiration) and NCIT:C15193 (Bone Marrow Biopsy).
- Lymphocyte subsets and function are worth measuring in suspected GFI1 disease. This is a suggestion based on the Person 2003 findings, not a guideline statement.

**The key clinical clue.** "GFI1 genotyping should be considered in patients with SCN who exhibit extreme monocytosis" ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)).

**Genetic testing.** NCIT:C15709 (Genetic Testing)
- The 2023 guideline supports *ELANE* Sanger sequencing first, or "a targeted NGS panel including all genes known to be mutated in CN (>30)" as a reasonable first step. A panel is the more practical route to a GFI1 diagnosis.
- Exome sequencing found N382S in the Venugopal family and exposed a second disorder (*MYO6* hearing loss). It is useful when features do not fit one diagnosis.
- Karyotype and FISH serve to detect clonal evolution, not to diagnose SCN2. Mitochondrial and repeat-expansion testing have no role.
- Omics-based tests are not in clinical use for this disease.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| *ELANE* neutropenia (SCN1) | Most common cause; gene test. Monocytosis is not specific to GFI1 |
| MONDO:0008090 (cyclic neutropenia) | Regular oscillation of about 21 days |
| MONDO:0012548 (Kostmann syndrome) | Recessive, *HAX1* |
| MONDO:0023880 (WHIM syndrome) | Also neutropenia with lymphopenia, but neutrophils look hypermature rather than undifferentiated (Person 2003) |
| MONDO:0011922 (nonimmune chronic idiopathic neutropenia of adults) | Milder and diagnosed in adulthood; K403R was reported here |
| *G6PC3*, *JAGN1*, *CSF3R*, *WAS*, *SBDS*, *GATA2* disorders | Extra-hematologic features or panel result |
| Autoimmune neutropenia | Anti-neutrophil antibodies. A 2024 title links a familial GFI1 variant with autoimmune neutropenia ([PMID 38899356](https://pubmed.ncbi.nlm.nih.gov/38899356/)); no abstract was available |

**Screening.** No newborn screening program for SCN2 was found. The guideline recommends testing family members for a known variant and genetically screening related stem cell donors.

---

## 11. Outcome and Prognosis

**GFI1-specific [human]**
- Survival into adulthood is documented, with confirmed N382S carriers aged 20–75 years.
- "To date, there have been no reports of MDS or AML in individuals with GFI1 variants alone" ([PMID 32066420](https://pubmed.ncbi.nlm.nih.gov/32066420/)). This statement dates from 2020 and rests on few people, so it does not show that risk is absent.
- *Gfi1*-null mice observed over years did not develop MDS or AML ([PMID 26447191](https://pubmed.ncbi.nlm.nih.gov/26447191/)).

**SCN-general figures**

| Outcome | Result | Source |
|---|---|---|
| Sepsis mortality on G-CSF, 10 y | 8% | [PMID 16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/) |
| MDS/AML on G-CSF, 10 y | 21% | [PMID 16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/) |
| MDS/AML annual risk after 10 y | 2.3% per year (plateau) | [PMID 20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/) |
| MDS/acute leukemia, French registry (231 patients, several neutropenia types) | 2.7% at 10 y; 8.1% at 20 y | [PMID 15642668](https://pubmed.ncbi.nlm.nih.gov/15642668/) |
| 3-year survival after transplant (136 patients) | 82%; transplant-related mortality 17% | [PMID 26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/) |

**Prognostic factors [SCN-general].** G-CSF dose need is informative: 15-year MDS/leukemia incidence was 34% above 8 µg/kg/day versus 15% below ([2025 guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC12001981)). Acquired *CSF3R* mutations are "strongly associated with malignant progression" ([PMID 22053285](https://pubmed.ncbi.nlm.nih.gov/22053285/)). Neither has been validated in GFI1 disease.

---

## 12. Treatment

No treatment has been trialed specifically in SCN2. Recommendations below are **[SCN-general]** unless stated.

### G-CSF: NCIT:C1474 (Filgrastim)
- **Dose:** start at 5 µg/kg/day in severe congenital neutropenia. An ANC above 1.0 × 10⁹/L is treated as the protective threshold ([2025 European guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC12001981)).
- **Adverse effects:** bone pain and splenomegaly.
- **Response in GFI1 disease is unsettled:**
  - A 2015 review states that neutropenia in GFI1 patients "cannot be alleviated with G-CSF administration" ([PMID 26447191](https://pubmed.ncbi.nlm.nih.gov/26447191/)).
  - The double-mutant patient had fewer infections and shorter cycles on alternate-day G-CSF ([PMID 20560965](https://pubmed.ncbi.nlm.nih.gov/20560965/)).
  - The Xia patient developed striking monocytosis on treatment.
- **Practical reading:** a G-CSF trial is reasonable, with monocytes and neutrophils tracked separately so that a rise in total white cells is not mistaken for neutrophil recovery.

### Stem cell transplantation: NCIT:C15431 (Hematopoietic Cell Transplantation)
- Described as "the only curative treatment" of SCN ([PMID 26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/)). Survival was better under age 10 and with matched donors.
- Strong indications in the 2025 guideline: transformation to MDS or leukemia, high-risk clones, and no or poor G-CSF response. "CSF3R mutations alone are not an indication of HSCT."
- No transplant outcome for a confirmed GFI1 patient was found.

### Supportive care
- Prompt treatment of infection and regular dental review.
- The 2025 panel "suggests avoiding antibiotic prophylaxis in any type of neutropenia": NCIT:C51993 (Antibiotic Prophylaxis).

### Experimental and other
- **Mavorixafor**, NCIT:C126660 (Mavorixafor), an oral CXCR4 antagonist, is in a recruiting phase 3 trial of chronic neutropenia ([NCT06056297](https://clinicaltrials.gov/study/NCT06056297)).
  - Enrollment target: 126, reduced from 176 ([company release, 8 Sept 2026](https://www.sec.gov/Archives/edgar/data/1501697/000150169726000072/a991_x4typecoutcome.htm)); topline data are expected in the first half of 2028.
  - The eligibility text gives non-cyclic congenital examples but does not name GFI1.
- **Gene editing** is being developed for *ELANE*, not GFI1, and is "still experimental" (2025 guideline).
- **GFI1-directed therapy:** no interventional trial for GFI1 neutropenia was found on ClinicalTrials.gov. No RNA-based or targeted therapy exists.
- **Pharmacogenomics, surgery and rehabilitation:** no SCN2-specific information found.

### Suggested pathway (synthesis from the sources above)
Confirm the genotype → baseline marrow and cytogenetics → G-CSF, titrated to ANC and infections → early donor search → transplant if response is poor or a high-risk clone appears.

---

## 13. Prevention

- **Primary:** the disease itself cannot be prevented by lifestyle or environmental measures. NCIT:C15240 (Genetic Counseling) should explain the 50% risk to each child of a heterozygous parent and the variable severity. Prenatal or preimplantation testing is possible in principle once a variant is known; no GFI1-specific reports were found.
- **Secondary:** family testing for the known variant, with a blood count in carriers.
- **Tertiary, monitoring** ([2023 guideline](https://pubmed.ncbi.nlm.nih.gov/37008163/)):
  - blood count with differential every 3–4 months
  - annual marrow with cytogenetics in congenital neutropenia
  - more frequent review if leukemia-associated mutations appear
- **Vaccination:** NCIT:C15346 (Vaccination).
  - Routine inactivated and live vaccines are indicated if there is no accompanying immunodeficiency (2025 guideline).
  - GFI1 patients can have low CD4 T and B cells, so immune testing before live vaccines is prudent. The guideline sets CD4 thresholds of >0.5 × 10⁹/L in adults, >1.0 at ages 1–6 and >1.5 under age 1.
- **Pregnancy:** G-CSF is advised for women with severe congenital neutropenia or already on G-CSF, and the newborn's count should be checked (2023 guideline).
- **Public health and environmental measures:** not applicable.

---

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** none recorded. OMIA returned no entries for *GFI1* ([OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=GFI1)). No breeds are implicated.
- **Orthologs (NCBI Gene):**
  - NCBITaxon:10090 (Mus musculus): *Gfi1*, 14581
  - NCBITaxon:7955 (Danio rerio): *gfi1aa*, 553814; *gfi1ab*, 798697
  - rat *Gfi1*: 24388
  - dog *GFI1*: 490156
- **Conservation:** Asn382 and Lys403 are identical in Gfi1 homologs of divergent species and in the paralog GFI1B ([PMID 12778173](https://pubmed.ncbi.nlm.nih.gov/12778173/)). The fly homolog is Senseless.
- **Transmission:** not applicable; the disease is not infectious.

---

## 15. Model Organisms

Mouse Genome Informatics lists no formally annotated models for OMIM 613107 ([MGI](https://www.informatics.jax.org/disease/OMIM:613107)), although several relevant ones are published.

| Model | Key findings | Fit to human disease |
|---|---|---|
| ***Gfi1* knockout mouse** ([PMID 11810106](https://pubmed.ncbi.nlm.nih.gov/11810106/), [PMID 12530980](https://pubmed.ncbi.nlm.nih.gov/12530980/)) | "severely neutropenic and accumulate immature monocytic cells"; endotoxin sensitivity; gram-positive abscesses | Reproduces neutropenia and monocytosis. Recessive loss, with runting and ear defects not seen in humans |
| **N382S knock-in, hemizygous (N382S/−)** ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)) | Monocytosis, no mature marrow neutrophils, runting, lymphopenia, splenomegaly; rarely survives to adulthood | Patient allele, but more severe than human heterozygotes |
| **R412X knock-in** (same) | Monocytic skewing, abnormal neutrophils, *Candida* and *S. aureus* susceptibility | Best for studying specification versus function |
| **K403R knock-in, hemizygous** (same; [search summary](https://www.sciencedirect.com/science/article/pii/S0006497119360677)) | Normal steady-state neutrophils; more susceptible to *S. aureus* | Consistent with a mild or uncertain human allele |
| **"Genista" ENU point mutant** ([PMID 22684987](https://pubmed.ncbi.nlm.nih.gov/22684987/)) | Block just after the metamyelocyte stage; atypical neutrophils; mild autoimmune arthritis | Hypomorphic; later block than typical SCN |
| **N382S expression in 32D cells** ([PMID 16500901](https://pubmed.ncbi.nlm.nih.gov/16500901/)) | Premature apoptosis with G-CSF | In vitro overexpression only |
| **R412X-edited human iPSC** ([PMID 32494068](https://pubmed.ncbi.nlm.nih.gov/32494068/)) | One mutant allele blocks granulopoiesis | Human cells, heterozygous edit |
| **Zebrafish *gfi1aa* mutant** ([PMID 34373913](https://pubmed.ncbi.nlm.nih.gov/34373913/)) | Immature neutrophil accumulation from *cebpa* upregulation | Useful for the Lsd1–*cebpa* pathway; models MDS-like features |

**Main limitation.** Human disease is heterozygous, while the strongest mouse phenotypes need loss or absence of the second allele.

**Applications.** Lineage choice, G-CSF response, chromatin repression, and testing whether restoring neutrophil number also restores function.

---

## Key Gaps and Cautions for Curation

1. **Very few patients.** The reports read here describe about a dozen genotyped carriers. Phenotype frequencies should be entered as counts, not percentages.
2. **N382S carries most of the evidence.** K403R is contested and R412X lacks published segregation data in the sources reviewed.
3. **G-CSF response** in GFI1 disease is contradictory in the literature.
4. **Leukemia risk** is unquantified for GFI1. The 21% figure should not be entered as SCN2-specific.
5. **Literature discrepancy.** The Möröy 2015 review implies that N382S and K403R came from one family. The original paper shows two unrelated pedigrees.
6. **To check manually:** OMIM 613107, Boutakoglou 2022 ([PMID 36112213](https://pubmed.ncbi.nlm.nih.gov/36112213/)), Cerqueira 2024 ([PMID 38899356](https://pubmed.ncbi.nlm.nih.gov/38899356/)), the Venugopal supplementary blood counts, and ICD codes.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 35 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37008163` *(abstract only)*: "Sometimes maturation arrest"
  - Text part not found as substring: 'Sometimes maturation arrest' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:19775295` *(abstract only)*: "GFI1 genotyping should be considered in patients with SCN who exhibit extreme monocytosis"
  - closest text in source: "In patients without ELANE mutations, other known SCN-associated gene mutations will be found rarely and genotyping can be guided by the clinical features of each patient."
- `PMID:32066420` *(abstract only)*: "To date, there have been no reports of MDS or AML in individuals with GFI1 variants alone"
  - closest text in source: "This is important for correct genetic diagnosis of families and disentangling the range and severity of phenotypes associated with high impact variants."
- `PMID:26447191` *(abstract only)*: "cannot be alleviated with G-CSF administration"
  - Text part not found as substring: 'cannot be alleviated with G-CSF administration' (note: only abstract available for PMID:26447191, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 58 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0112131` (1 mention)
- `ORPHA:486` (1 mention)
- `OMIM:613107` (5 mentions)

59 of 63 terms resolved to a current term; the rest could not be looked up either way.