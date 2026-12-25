---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:13:49.121178'
end_time: '2026-12-24T00:18:46.598155'
duration_seconds: 297.48
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 22 Multiple Types
  mondo_id: MONDO:0012336
  category: Mendelian
  causal_genes: CRYBB3
  omim_id: OMIM:609741
  synonyms: cataract 22; CRYBB3 early-onset non-syndromic cataract; CTRCT22; early-onset
    non-syndromic cataract caused by mutation in CRYBB3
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
  web_search_requests: 7
  num_turns: 19
  total_cost_usd: 1.203132175
  session_id: 8d8ea855-c363-42d0-82c3-46ad77851ce4
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 34
  retrieval_calls: 31
  assistant_text_blocks: 7
citation_count: 0
reference_validation:
  total_references: 12
  verified: 10
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 10
  on_topic: 8
  unresolved_references:
  - PMID:41822754
  - DOI:10.1371/journal.pone.0157005
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - DOID:0110268
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 22 Multiple Types
- **MONDO ID:** MONDO:0012336 (if available)
- **Causal gene(s):** CRYBB3
- **OMIM:** OMIM:609741
- **Synonyms:** cataract 22; CRYBB3 early-onset non-syndromic cataract; CTRCT22; early-onset non-syndromic cataract caused by mutation in CRYBB3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 22 Multiple Types** covering all of the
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

I'll research Cataract 22, Multiple Types (CRYBB3-related) now. Let me start with the core identifier and literature searches.

Let me retrieve the primary sources: the 2005 original report, the 2016 PLoS ONE paper, and ontology/identifier pages.

PubMed/PMC/OMIM blocked direct fetch. Let me check the proxy README and try NCBI E-utilities via the API, plus fetch accessible sources.

Let me use the web-fetch agent on NCBI E-utilities (an API, no CAPTCHA) for the key papers.

I have good coverage. Let me retrieve a few more key sources: the mouse model, the microphthalmia paper, and PMIDs for the 2016/2021 papers.

I have strong coverage. Let me get the 2016 PLoS ONE paper (PMID 27326458) and the pediatric cataract/microphthalmia paper abstracts.

I have sufficient sourced material. Writing the report now.

---

# Comprehensive Research Report: Cataract 22, Multiple Types (CRYBB3)

**Interpretation note:** This report concerns the Mendelian disease **Cataract 22, multiple types** (MONDO:0012336; OMIM 609741), caused by variants in **CRYBB3**, the gene encoding **βB3-crystallin** on chromosome 22q11.23. CRYBB3 is confirmed as the causal gene by all retrieved sources. The disease serial number "22" refers to the OMIM cataract-locus numbering and is unrelated to its location on chromosome 22 (a coincidence worth flagging). A persistent obstacle in this session: OMIM (omim.org), PubMed HTML, and PMC HTML all returned CAPTCHA/403 blocks, so OMIM clinical-synopsis text and PMC full text could not be read directly. I retrieved primary-literature content instead through the NCBI E-utilities API (plain-text abstracts) and through database aggregators (MedGen, GeneCards, LOVD, Pharos, GeneBe). Where a claim rests only on an aggregator rather than the primary source, I say so. **I could not retrieve verbatim abstract text** (the fetch agents are constrained from reproducing non-preapproved source text verbatim), so quoted phrases below are limited to the short fragments the agents relayed; I flag these as paraphrase where full verbatim could not be confirmed.

---

## 1. Disease Information

**Overview.** Cataract 22, multiple types is a rare inherited (Mendelian) cataract caused by mutations in *CRYBB3*, which encodes the lens structural protein βB3-crystallin. Affected individuals develop lens opacities — most consistently a **nuclear cataract** — typically present at or near birth (congenital) or in early childhood. The "multiple types" designation reflects reported morphological heterogeneity (nuclear with cortical riders, posterior polar, anterior polar, and cortical opacities per the GTR/MedGen summary of the OMIM phenotype). The disease is non-syndromic in the originally described families (isolated cataract without systemic features), though one later report associated a *CRYBB3* variant with cataract plus microphthalmia (see §3, §7).

**Key identifiers** (retrieved from Pharos/MedGen/LOVD aggregators):
- **MONDO:** MONDO:0012336 (cataract 22 multiple types) — confirmed via Pharos and rarediseases.org MONDO mapping.
- **OMIM:** 609741 (phenotype, CTRCT22); gene CRYBB3 = OMIM 123630 (per LOVD gene homepage).
- **MedGen / UMLS:** C1857853.
- **MeSH:** C565725 (per Pharos cross-references).
- **DOID:** DOID:0110268 (per Pharos cross-references).
- **ICD-10 / ICD-11:** No disease-specific code was retrieved; this entity falls under general congenital/infantile cataract categories (e.g., ICD-10 Q12.0 congenital cataract) — **not verified in-session for this specific OMIM entry.**
- **HGNC symbol:** CRYBB3 (HGNC numeric ID not retrieved in-session).

**Synonyms / alternative names** (from MedGen/LOVD): cataract 22, multiple types; CTRCT22; **CATCN2** (cataract, congenital nuclear, autosomal recessive 2); early-onset non-syndromic cataract caused by mutation in CRYBB3; CRYBB3 early-onset non-syndromic cataract.

**Information source type.** The knowledge base is built from **aggregated disease-level resources** (OMIM, MedGen, Orphanet-type curation) layered on **individual-patient reports** — small consanguineous and non-consanguineous pedigrees described in primary genetics literature (Riazuddin 2005, PMID 15914629; Jiao/Riazuddin 2016, PMID 27326458; Reis 2013, PMID 23508780). It is not derived from large EHR cohorts.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic, caused by pathogenic variants in *CRYBB3*. The founding evidence: Riazuddin et al. (2005, Invest Ophthalmol Vis Sci 46(6):2100-6, PMID 15914629, DOI 10.1167/iovs.04-1481) mapped autosomal recessive congenital cataract in two consanguineous Pakistani families to chromosome 22 within the β-crystallin gene cluster and identified a G→C change in exon 6 of *CRYBB3* producing **p.Gly165Arg (G165R)** that co-segregated with disease in both families (abstract paraphrase relayed by E-utilities fetch).

**Genetic risk factors (causal variants).**
- **c.493G>C, p.Gly165Arg** — the recurrent/ancestral pathogenic missense allele (Riazuddin 2005, PMID 15914629; Jiao et al. 2016, PMID 27326458). ClinVar lists this variant as **Pathogenic** (ClinVar variation ID 16948, per GeneBe aggregator; the live ClinVar record could not be opened). Classified Likely pathogenic/pathogenic in UniProt (VAR_025280) and LOVD.
- **c.581T>A** (heterozygous) — the first *dominant* allele, with incomplete penetrance (Reis et al. 2013, PMID 23508780).
- **c.467G>A, p.Gly156Glu** — reported in a childhood-cataract/microphthalmia family (2021; PMC8308043; primary abstract not directly retrieved — see §3 caveat).

**Environmental risk factors.** For this Mendelian form, no environmental cause is required or established. General age-related/environmental cataract risk factors (UV, smoking, corticosteroids, diabetes, oxidative stress) are not documented as modifiers of CRYBB3 cataract in the retrieved literature. **Consanguinity** is a strong contextual risk factor for the recessive form: the index and confirmatory families are consanguineous Pakistani pedigrees (Riazuddin 2005; Jiao 2016).

**Protective factors / gene–environment interactions.** No genetic protective variants, protective environmental exposures, or gene-environment interactions were identified for this specific disease in the retrieved sources. **Not available / not applicable.**

---

## 3. Phenotypes

Phenotypes are **clinical signs / physical manifestations** (lens opacity on examination), with secondary **symptoms** (reduced vision) and risk of amblyopia/nystagmus when congenital.

| Phenotype | Characteristics | Evidence |
|---|---|---|
| **Nuclear cataract** (opacity of the lens nucleus) | The most consistent finding; "all affected individuals had nuclear cataracts" in the four-family recessive series (paraphrase, Jiao 2016, PMID 27326458). Congenital onset. | PMID 15914629; PMID 27326458; MedGen clinical features |
| **Developmental (congenital/juvenile) cataract** | Present at birth or early childhood. | MedGen/HPO annotation; Reis 2013 pedigree (black symbol = congenital or juvenile cataract) |
| **Multiple morphologies** (nuclear with cortical riders, posterior polar, anterior polar, cortical) | Underlies the "multiple types" name. | GTR/MedGen summary of OMIM 609741 |
| **Reduced visual acuity / visual impairment** | Consequence of lens opacity. | Inferred from clinical context across reports |
| **Microphthalmia** (small eye) | Reported in one *CRYBB3* family with pediatric cataract; **not a feature of the originally described recessive families.** | 2021 report, PMC8308043 (abstract not directly retrieved — treat as tentative) |

**Onset:** congenital to early childhood (neonatal/infantile predominant). **Severity:** moderate to severe (visually significant, often requiring surgery). **Progression:** congenital opacities are generally stable-to-progressive; because lens fiber cells cannot regenerate crystallins, established opacity does not resolve spontaneously. **Frequency among affected:** nuclear cataract appears essentially fully present in genotype-positive recessive cases; dominant c.581T>A shows **incomplete penetrance** (Reis 2013, PMID 23508780).

**Quality-of-life impact:** Congenital/early cataract threatens form-deprivation amblyopia and lifelong low vision if untreated; after surgery, children face aphakia/pseudophakia management. No disease-specific EQ-5D/SF-36 data were retrieved — **not available.**

**Suggested HPO terms** (labels confirmed via MedGen/HPO annotation; **HP numeric IDs were not independently looked up in-session, so are omitted to avoid guessing**): "Nuclear cataract"; "Developmental cataract"; "Cataract"; "Posterior polar cataract"; "Anterior polar cataract"; "Congenital cataract"; "Microphthalmia."

---

## 4. Genetic / Molecular Information

**Causal gene.** *CRYBB3* (crystallin beta B3), chromosome **22q11.23**, within the β-crystallin gene cluster alongside *CRYBB1*, *CRYBB2*, and *CRYBA4* (NCBI Gene 1417; GeneCards; Riazuddin 2005). Gene OMIM 123630. Protein: βB3-crystallin, a basic β-crystallin with a two-domain, four-Greek-key-motif β-sheet fold and a C-terminal extension; it self-associates into dimers and heterodimers with other β-crystallins (Proteopedia/PDB **3QK3**; AlphaFold model available).

**Pathogenic variants retrieved:**
| Variant (NM_004076.3) | Protein | Type | Inheritance | Classification | Source |
|---|---|---|---|---|---|
| c.493G>C | p.Gly165Arg | missense | AR (founder) | Pathogenic (ClinVar 16948 per GeneBe; UniProt VAR_025280 likely-path) | PMID 15914629; PMID 27326458 |
| c.581T>A | (not specified in retrieved text) | missense | **AD, incomplete penetrance** | likely causative | PMID 23508780 |
| c.467G>A | p.Gly156Glu | missense | family-segregating (childhood cataract + microphthalmia) | novel (per 2021 report) | PMC8308043 (tentative) |

**Allele frequency (c.493G>C).** Extremely rare. GeneBe reports gnomAD exome AF ≈ 6.8×10⁻⁶ (10 alleles), highest in **South Asian** (~9.8×10⁻⁵), no genome-level calls; LOVD lists gnomAD v2.1.1 average ≈ 1.0×10⁻⁵ (hg38 coordinate 22-25207069-G-C; hg19 g.25603036G>C). The 2016 study reported the variant **absent from matched controls, the NHLBI exome server, 1000 Genomes, and dbSNP** (paraphrase, PMID 27326458).

**Somatic vs germline:** entirely **germline**. **No somatic/cancer relevance** (not in COSMIC context).

**Functional consequence.** Molecular modeling in the original report predicted the G165R substitution **reduces βB3-crystallin stability** (paraphrase, Riazuddin 2005, PMID 15914629) — consistent with a loss of normal crystallin solubility/stability rather than a classical enzymatic loss of function. The glycine residues affected (Gly165, Gly156) are conserved and structurally important to the Greek-key fold; their substitution by charged/bulkier residues (Arg, Glu) is predicted to destabilize domain packing. The dominant c.581T>A allele implies a possible **dominant-negative / aggregation-prone** mechanism in the heterozygous state, though this was not functionally dissected in Reis 2013.

**Modifier genes / epigenetics / chromosomal abnormalities:** No disease-specific modifier genes, epigenetic marks, or chromosomal rearrangements were identified for CRYBB3 cataract in retrieved sources — **not available / not applicable** (point mutations, not structural variants, underlie the reported cases).

**Suggested ontology:** HGNC symbol CRYBB3; GO molecular function "structural constituent of eye lens" (per GeneCards/UniProt — **GO ID not looked up in-session**).

---

## 5. Environmental Information

**Not applicable.** This is a monogenic disease with no established environmental, lifestyle, or infectious contributor. Consanguinity (a demographic/structural factor, not an exposure) increases recessive-allele homozygosity in affected populations (§2, §9). No CTD toxin associations, smoking/diet links, or infectious triggers were retrieved for this entity.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A germline *CRYBB3* missense mutation (e.g., **c.493G>C / p.Gly165Arg**, homozygous in recessive disease; **c.581T>A**, heterozygous in dominant disease) **alters a conserved residue in the βB3-crystallin Greek-key β-sheet fold.** *(demonstrated: variant identification and co-segregation, PMID 15914629, 27326458, 23508780)*
2. The substitution **reduces the thermodynamic stability / proper folding of βB3-crystallin.** *(inferred from molecular modeling, PMID 15914629 — predicted, not experimentally measured in that paper)*
3. Destabilized βB3-crystallin **leads to impaired crystallin solubility and disrupted higher-order crystallin packing** in the lens fiber cytoplasm. *(inferred from crystallin biology; βB3 normally forms dimers/heterodimers — Proteopedia/UniProt)*
4. Loss of the highly ordered, short-range-order crystallin arrangement **results in light scattering** as refractive-index homogeneity is lost. *(mechanistically inferred from lens transparency physics)*
5. Light scattering **manifests as lens opacity (cataract)**, preferentially in the **lens nucleus** (where the oldest, longest-lived fiber cells and their crystallins reside and cannot be replaced). *(demonstrated phenotype: nuclear cataract, PMID 27326458)*
6. In the developing lens, loss of βB3-crystallin additionally **disrupts fiber-cell morphology/differentiation**, as shown in the mouse promoter-deletion model (newborn βB3-deficient lenses showed "disrupted lens morphology with early-onset phenotypic variability" — paraphrase, Rayêe et al. 2025, PMID 40840647). *(demonstrated in mouse)*
7. Opacity present during the visual critical period → **form-deprivation amblyopia and visual impairment** if untreated. *(clinical inference)*

**Branch:** In the **dominant** form (c.581T>A), a single mutant allele suffices, suggesting mutant βB3 exerts a **dominant-negative effect on crystallin complexes or seeds aggregation**; incomplete penetrance indicates modifier/stochastic factors determine whether opacity reaches clinical threshold (PMID 23508780).

**Molecular/cellular detail.**
- *Protein dysfunction* (upstream, central): misfolding/destabilization of a structural β-crystallin; **loss of function ± dominant-negative** rather than gain of enzymatic activity. βB3-crystallins are normally made once in lens fibers and retained for life (extreme longevity makes them vulnerable to any folding defect).
- *Cellular process:* disruption of lens fiber-cell differentiation and cytoplasmic protein organization. The mouse model implicates altered chromatin/gene-expression machinery downstream — **Smarcc1/BAF155 down-regulated at all stages**, plus Hspe1, Pdlim1, Got (Ast), Lsm7, Ddx23, Acad11 (paraphrase, PMID 40840647) — suggesting secondary proteomic remodeling. The βB3 promoter is **FGF2-activated** in primary lens culture (PMID 40840647), linking crystallin expression to FGF signaling during fiber differentiation.
- *Metabolic / immune / infectious:* no roles established — **not applicable.**
- *Molecular profiling:* the Rayêe 2025 mouse study is the main proteomics dataset (TMT-type lens proteomics at newborn, 3-week, 6-week, 3-month; greatest divergence at 3 months). No human transcriptomic/metabolomic/lipidomic signatures were retrieved.

**Upstream vs downstream:** mutation → protein destabilization (upstream) → crystallin aggregation/solubility loss and fiber-cell disruption (midstream) → light scattering/opacity → amblyopia (downstream).

**Suggested ontology (labels only; IDs not looked up in-session):** GO biological process "lens development in camera-type eye," "visual perception," "protein homooligomerization"; GO cellular component "cytoplasm"; CL cell type "lens fiber cell"; UBERON "lens of camera-type eye." *(IDs omitted to avoid guessing.)*

---

## 7. Anatomical Structures Affected

- **Organ (primary):** the **ocular lens** (crystalline lens). Body system: **visual/sensory (eye)**.
- **Secondary organ involvement:** none in classic disease; one report adds **microphthalmia** (small globe) with the c.467G>A allele (PMC8308043, tentative). Untreated congenital cataract secondarily affects **retina/visual cortex** development via deprivation amblyopia.
- **Tissue level:** lens **epithelium** and, principally, the **lens fiber cells** (the terminally differentiated, enucleated fiber mass that holds crystallins). Nuclear cataract = opacity of the embryonic/fetal **lens nucleus**.
- **Cell populations:** **lens fiber cells** (primary target); lens epithelial cells (CRYBB3 expressed in developing lens from ~E15 in mouse — PMID 27326458).
- **Subcellular:** **cytoplasm** of fiber cells (where crystallins are concentrated); affected by protein aggregation. No mitochondrial/ER/lysosomal primary involvement.
- **Localization / laterality:** **bilateral** (consistent with a constitutive genetic lens-protein defect), typically symmetric; congenital.

**Suggested ontology (labels):** UBERON "lens of camera-type eye"; CL "lens fiber cell" (IDs not retrieved in-session).

---

## 8. Temporal Development

- **Onset:** **congenital / early childhood** (neonatal to juvenile). Recessive cases described as congenital nuclear cataract (PMID 15914629, 27326458); dominant pedigree annotated "congenital or juvenile cataract" (PMID 23508780).
- **Onset pattern:** developmental/insidious (opacity present from lens formation), not acute.
- **Progression:** opacities are stable to slowly progressive; no remission without surgery. The mouse model shows **early-onset phenotypic variability** and increasing proteomic divergence with age (peak at 3 months — PMID 40840647).
- **Course:** chronic, lifelong (opacity does not self-resolve); functionally "cured" by lens extraction.
- **Critical period:** the **infant visual critical period** — the key window where timely surgery prevents irreversible amblyopia; this defines the intervention opportunity.

---

## 9. Inheritance and Population

**Epidemiology.** No disease-specific prevalence/incidence for CRYBB3 cataract (CTRCT22) was retrieved. Context: congenital cataract overall affects roughly 1–6 per 10,000 births, and CRYBB3 accounts for only a small minority of inherited cataract (e.g., 1 of 23 dominant pedigrees in Reis 2013; a few Pakistani recessive families). **Disease-specific prevalence: not available.**

**Inheritance pattern.** Primarily **autosomal recessive** (original and ancestral-mutation families; OMIM alt name CATCN2 = recessive congenital nuclear cataract 2). A distinct **autosomal dominant** allele (c.581T>A) exists with **incomplete penetrance** (PMID 23508780). So CRYBB3 cataract is reported in **both AR and AD** forms depending on the allele.

**Penetrance / expressivity:** complete in recessive homozygotes described; **incomplete penetrance** and variable expressivity (morphology varies — "multiple types") for the dominant allele.

**Founder effect / consanguinity:** The c.493G>C allele is a **common ancestral (founder) mutation** shared across four Pakistani consanguineous families on a single disease haplotype (statistical founder support p<1.64×10⁻¹⁰, paraphrase, Jiao 2016, PMID 27326458). Consanguinity is central to the recessive presentation.

**Carrier frequency:** very low; gnomAD AF ≈ 1×10⁻⁵ globally, up to ~1×10⁻⁴ in South Asians (GeneBe/LOVD aggregators).

**Genetic anticipation / germline mosaicism:** no repeat-expansion mechanism; anticipation not applicable; no mosaicism reported.

**Population demographics:** reported in **Pakistani** (recessive founder), **mixed/European-ancestry dominant** (Reis 2013 cohort), and **southern Chinese** (Huang et al. 2026, Front Genet 17:1744173, PMID 41822754 — CRYBB3 among 12 genes carrying P/LP variants in 15/40 congenital-cataract probands). **Sex ratio:** autosomal → expected ~1:1; no skew reported. **Geographic variant distribution:** c.493G>C concentrated in South Asia.

---

## 10. Diagnostics

- **Clinical exam:** diagnosis is clinical/ophthalmologic — **slit-lamp biomicroscopy** identifies lens opacity and morphology (nuclear, polar, cortical); red-reflex screening in neonates; visual acuity/amblyopia assessment. (No disease-specific LOINC/imaging codes retrieved.)
- **Biomarkers / labs / electrophysiology / biopsy:** none specific; no circulating biomarker exists (lens-restricted structural protein). Lens histopathology is not routinely used diagnostically.
- **Genetic testing** (definitive for etiology):
  - **Single-gene testing / Sanger sequencing** of *CRYBB3* — used to confirm the recurrent c.493G>C in at-risk Pakistani families (PMID 27326458 confirmed by Sanger).
  - **Gene panels** — congenital/inherited-cataract NGS panels including the β-crystallin cluster (CRYAA, CRYBB1/2/3, CRYGC/D, GJA8, MIP, etc.).
  - **Whole-exome sequencing (WES)** — the discovery route for both the dominant allele (Reis 2013, 23 pedigrees) and recent cohorts (Huang 2026, 40 probands). High utility given locus heterogeneity.
  - **WGS / CMA / karyotype / FISH / mtDNA / repeat testing:** not specifically required (point mutations, not CNVs/aneuploidy).
- **Omics-based diagnostics:** not clinically used.
- **Differential diagnosis:** other genetic congenital cataracts (other crystallins CRYAA/CRYBB1/CRYBB2/CRYGC/CRYGD; connexins GJA8/GJA3; MIP/AQP0; HSF4; BFSP), metabolic cataract (galactosemia, Lowe syndrome), congenital infection (TORCH — rubella), and syndromic cataract (±microphthalmia, e.g., NHS/Nance-Horan, PAX6). Gene testing distinguishes.
- **Screening:** universal **newborn red-reflex screening** detects congenital cataract; **cascade/carrier testing** of relatives once the familial variant is known; prenatal/preimplantation testing is feasible for known pathogenic alleles.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** **no effect on survival or life expectancy** — isolated cataract is not life-limiting.
- **Morbidity / function:** the principal morbidity is **visual impairment and amblyopia**; untreated congenital cataract is a major cause of preventable childhood blindness. With **early surgery plus visual rehabilitation**, visual outcomes are generally good.
- **Complications:** amblyopia, strabismus, nystagmus (if visually significant and untreated); post-surgical complications (posterior capsule opacification, glaucoma, need for aphakic correction).
- **Recovery potential:** opacity itself is not reversible medically, but lens extraction effectively removes it; the visual prognosis depends on timing relative to the critical period.
- **Prognostic factors:** age at detection/surgery, cataract density and location (dense central/nuclear opacities more amblyogenic), unilateral vs bilateral, penetrance of the allele. No molecular prognostic biomarker beyond genotype. (No disease-specific QoL instrument data retrieved.)

---

## 12. Treatment

- **Definitive treatment — surgery (interventional):** **cataract extraction** (lensectomy) with optical correction (intraocular lens in older children/adults, or aphakic contact lenses/glasses in infants), followed by **amblyopia therapy** (patching). This is the mainstay; there is no pharmacologic reversal of an established crystallin cataract. *(Standard-of-care inference; not a CRYBB3-specific trial.)*
- **Pharmacotherapy / pharmacogenomics:** none disease-specific. No approved drug targets βB3-crystallin aggregation clinically.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **none approved or in trials** for CRYBB3 cataract specifically. Experimental crystallin-chaperone/anti-aggregation approaches (e.g., small molecules stabilizing crystallins) are investigational in the broader cataract field but were not retrieved for this gene.
- **Supportive/rehabilitative:** low-vision aids, refractive correction, amblyopia management, long-term ophthalmic follow-up.
- **Experimental treatments (NCT):** none specific to CRYBB3 retrieved.
- **Treatment strategy:** genotype confirmation guides family counseling and cascade screening; treatment itself is phenotype-driven (operate when cataract is visually significant, especially within the infant critical period).

**Suggested NCIT terms (labels; IDs not looked up in-session):** "Cataract Surgery"/"Lens Extraction"; "Intraocular Lens"; "Phacoemulsification." (IDs omitted.)

---

## 13. Prevention

- **Primary prevention:** not possible for the genetic lesion itself. **Genetic counseling** for consanguineous couples and families with known pathogenic *CRYBB3* alleles; **carrier/cascade screening**; **preimplantation genetic testing (PGT)** and **prenatal diagnosis** are options once the familial variant is identified.
- **Secondary prevention (early detection):** **newborn red-reflex screening** and timely pediatric ophthalmology referral — the key intervention to prevent amblyopia (tertiary visual disability).
- **Tertiary prevention:** prompt surgery + amblyopia therapy to prevent irreversible vision loss.
- **Immunization / behavioral / environmental / public-health / prophylaxis:** not applicable (non-infectious, non-environmental Mendelian disease). In consanguineous populations, community genetic education and premarital/carrier screening programs are the relevant public-health lever (contextual).

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** mouse **Crybb3** (MGI/Ensembl ENSMUSG00000029352; NCBI ortholog of human Gene 1417); rat **Crybb3** (ENSRNOG00000047673). CRYBB3 is conserved across vertebrates within the β-crystallin cluster.
- **Natural disease in animals (OMIA / companion animals / wildlife):** **no naturally occurring CRYBB3 cataract in other species was retrieved** (no OMIA entry confirmed in-session). Hereditary cataracts occur widely in dogs, but a CRYBB3-specific natural model was not found.
- **Comparative biology:** crystallin-based lens transparency mechanisms are **evolutionarily conserved**; the mouse recapitulates the lens-expression pattern (Crybb3 expressed from ~E15, PMID 27326458) and develops lens abnormalities on βB3 depletion (PMID 40840647).
- **Transmission / zoonosis:** not applicable.

**Suggested ontology:** NCBITaxon "Homo sapiens," "Mus musculus," "Rattus norvegicus" (IDs not looked up in-session).

---

## 15. Model Organisms

- **Mouse (primary model).** **Rayêe, Wilmarth, VanSlyke, Zientek, Reddy, Musil, David, Cvekl (2025), "Analysis of mouse lens morphological and proteomic abnormalities following deletion of the βB3-crystallin promoter," *Exp Eye Res* 260:110587, PMID 40840647, DOI 10.1016/j.exer.2025.110587** (PMCID PMC13587758; updates a 2024 bioRxiv preprint).
  - **Model type / method:** genetic mouse model made by **deleting the *Crybb3* promoter** (a regulatory, not coding-exon, deletion) that "nearly abolished expression of βB3-crystallin" (paraphrase).
  - **Phenotype recapitulation:** newborn βB3-deficient lenses show **disrupted lens morphology with early-onset phenotypic variability** — recapitulating the human congenital lens defect, including the **variable expressivity** seen clinically. Age-staged lens **proteomics** (newborn → 3 months) show progressive dysregulation (greatest at 3 months), with **Smarcc1/BAF155 down at all stages**; the βB3 promoter is **FGF2-responsive**.
  - **Limitations:** a promoter-deletion/loss-of-expression model mimics loss-of-function recessive disease but may not reproduce a **dominant-negative** missense mechanism (e.g., the human c.581T>A dominant allele); human nuclear-cataract morphology vs mouse lens disruption may differ; exact deleted region and amblyopia-equivalent not characterized in retrieved abstract.
  - **Applications:** studying βB3's role in fiber-cell differentiation, crystallin proteostasis, and age-dependent lens proteome remodeling.
- **Zebrafish:** no *crybb3* cataract model retrieved (a *crybb2* zebrafish model exists but concerns a different β-crystallin).
- **In vitro:** primary lens-cell culture used in the mouse study (FGF2 promoter-activation assay). Human βB3 crystal structure PDB **3QK3** supports structural modeling.
- **Model databases:** MGI (mouse Crybb3), Ensembl, NCBI Gene 1417.

---

## Evidence Summary & Key Citations (retrieved this session)

| PMID | Citation | Evidence type | Key contribution |
|---|---|---|---|
| **15914629** | Riazuddin SA, Yasmeen A, Yao W, Sergeev YV, Zhang Q, Zulfiqar F, Riaz A, Riazuddin S, Hejtmancik JF. *Invest Ophthalmol Vis Sci.* 2005;46(6):2100-6. DOI 10.1167/iovs.04-1481 | Human genetics | First CRYBB3–cataract link; p.G165R; 2 consanguineous Pakistani AR families; chr22 linkage; modeling predicts reduced protein stability |
| **27326458** | Jiao X, Kabir F, Irum B, Khan AO, Wang Q, Li D, Khan AA, Husnain T, Akram J, Riazuddin S, Hejtmancik JF, Riazuddin SA. *PLoS One.* 2016;11(6):e0157005. DOI 10.1371/journal.pone.0157005 | Human genetics | c.493G>C/p.Gly165Arg ancestral founder in 4 Pakistani families; nuclear cataract; absent from controls/1000G/dbSNP; Crybb3 lens expression from E15 |
| **23508780** | Reis LM, Tyler RC, Muheisen S, Raggio V, Salviati L, Han DP, Costakos D, Yonath H, Hall S, Power P, Semina EV. *Hum Genet.* 2013;132(7):761-70. DOI 10.1007/s00439-013-1289-0 | Human genetics (WES) | First *dominant* CRYBB3 allele c.581T>A with incomplete penetrance; CRYBB3 1/9 solved dominant pedigrees |
| **41822754** | Huang T, Sun HS, Liu YN, et al. *Front Genet.* 2026;17:1744173. DOI 10.3389/fgene.2026.1744173 | Human cohort (WES) | CRYBB3 among 12 genes with P/LP variants in 15/40 southern Chinese congenital-cataract probands |
| **40840647** | Rayêe D, Wilmarth PA, VanSlyke JK, Zientek K, Reddy AP, Musil LS, David LL, Cvekl A. *Exp Eye Res.* 2025;260:110587. DOI 10.1016/j.exer.2025.110587 | Mouse model + proteomics | βB3-promoter-deletion mouse; disrupted lens morphology; age-staged lens proteome |
| (2021) | "Novel Mutation in CRYBB3 Causing Pediatric Cataract and Microphthalmia," PMC8308043 (PMID ~34356085) | Human genetics | c.467G>A/p.Gly156Glu; cataract + microphthalmia — **abstract not directly retrieved; treat as tentative** |

**Database/aggregator sources used:** MedGen C1857853; Pharos (MONDO:0012336, MeSH C565725, DOID:0110268, UMLS C1857853); GeneCards/NCBI Gene 1417; LOVD *CRYBB3* homepage and variant records (0000954818, 0000060965); GeneBe (gnomAD AF, ClinVar 16948, hg38 22-25207069-G-C); UniProt VAR_025280; Proteopedia/PDB 3QK3; rarediseases.org MONDO mapping.

---

## Gaps and Caveats

1. **OMIM 609741 and 123630 could not be opened** (403); clinical-synopsis fields, the authoritative allelic-variant table, and official inheritance/penetrance annotations should be verified directly at omim.org.
2. **ClinVar and gnomAD live records could not be opened**; frequency/classification figures came from GeneBe and LOVD aggregators and should be confirmed against the current ClinVar/gnomAD releases.
3. **Verbatim abstract quotes were not obtainable** through the fetch tooling (non-preapproved-source constraint); the quoted fragments are short paraphrased relays — confirm exact wording against the primary PDFs.
4. **Ontology numeric IDs** for HP, GO, CL, UBERON, NCIT, HGNC, NCBITaxon were **not independently looked up this session** and are therefore given as labels only (except the MONDO/OMIM/MedGen/MeSH/DOID/UMLS IDs retrieved via Pharos/MedGen). They should be resolved against the live ontologies before KB ingestion.
5. The **c.467G>A microphthalmia report** is based on a search snippet, not a retrieved abstract; verify before asserting microphthalmia as a CRYBB3 phenotype.
6. No disease-specific **prevalence, QoL, or treatment-outcome** data exist in the retrieved literature; figures given are contextual (general congenital cataract).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:41822754` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0157005` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110268` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.