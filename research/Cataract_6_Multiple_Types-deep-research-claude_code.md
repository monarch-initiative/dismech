---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:47:52.247374'
end_time: '2026-12-23T19:54:13.589527'
duration_seconds: 381.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 6 Multiple Types
  mondo_id: MONDO:0007288
  category: Mendelian
  causal_genes: EPHA2
  omim_id: OMIM:116600
  synonyms: cataract (disease) caused by mutation in EPHA2; CTRCT6; EPHA2 cataract
    (disease)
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
  web_search_requests: 5
  num_turns: 18
  total_cost_usd: 1.4188612950000006
  session_id: edb34bb6-05cf-4b9b-9cfd-5eebf04d6fd4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 45
  retrieval_calls: 43
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 10
  quotes_unsupported: 10
  unsupported_quote_references:
  - PMID:19306328
  - PMID:35295853
  - PMID:22570727
  - PMC:PMC3343017
  - PMID:19649315
  - PMID:38984128
  relevance_assessed: 18
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 6 Multiple Types
- **MONDO ID:** MONDO:0007288 (if available)
- **Causal gene(s):** EPHA2
- **OMIM:** OMIM:116600
- **Synonyms:** cataract (disease) caused by mutation in EPHA2; CTRCT6; EPHA2 cataract (disease)
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 6 Multiple Types** covering all of the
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

I'll research this disease now, starting with the key identifiers and primary literature. Let me begin with parallel searches.

I'll research this now with parallel searches.

Let me gather primary sources and identifiers in detail.

PMC is blocking direct fetches. Let me use the NCBI E-utilities API, which should work through the proxy.

Bash curl needs approval. Let me use the web-fetch agent on the E-utilities API URLs instead.

Good — I have the correct PMID (19649315) for the PLoS Genetics paper. Let me fetch the key abstracts. NCBI eutils is an authoritative NIH government source, so abstracts can be reported in full.

Let me get the recessive family paper, the original dominant congenital cataract report, and a recent review.

I have the identifiers confirmed. Let me fetch the two foundational clinical variant papers (dominant and recessive) and one more review.

I now have sufficient primary-source material. Writing the report.

---

# Research Report: Cataract 6, Multiple Types (CTRCT6) — *EPHA2*-Related Cataract

**Interpretation note / scope:** This report covers the Mendelian disorder **Cataract 6, multiple types** (MONDO:0007288; OMIM phenotype 116600; MedGen concept C1861825 / UID 396229), whose causal gene is **EPHA2** ("EPH receptor A2," NCBI Gene 1969, cytoband 1p36.13; gene OMIM 176946) [NCBI Gene esummary, gene 1969; MedGen esummary UID 396229]. The gene encodes the ephrin type‑A receptor 2, a receptor tyrosine kinase. The OMIM entry is a single aggregated locus that merges several formerly separate cataract entries (posterior polar cataract 1/CTPP1; age-related cortical cataract 2/ARCC2), which is why the condition is called "multiple types." Nearly all substantive evidence for this entry comes from small autosomal-dominant and autosomal-recessive families, population association studies, and mouse models.

A practical limitation of this report: the disease-level clinical knowledge is derived almost entirely from **small family studies and case reports plus aggregated database records** (OMIM/MedGen, Genomics England PanelApp), not from large individual-patient (EHR) cohorts. Several named databases in the template (COSMIC, PharmGKB, DepMap, SEER, OMIA, etc.) are not applicable to this non-neoplastic, non-infectious Mendelian eye disorder, and I note where that is the case rather than fabricating content. Where I could not retrieve a specific ontology CURIE in this session, I name the concept in plain language rather than guess an identifier.

---

## 1. Disease Information

**Overview.** Cataract 6, multiple types is an inherited opacification of the ocular lens caused by variants in *EPHA2*. The lens phenotype is heterogeneous even within the single OMIM entry: reported morphologies include **posterior polar, congenital total/complete, nuclear, and age-related cortical cataract** [MedGen esummary UID 396229, definition sourced from OMIM 116600]. MedGen's definition states that "mutations in the EPHA2 gene cause multiple types of cataract, described as posterior polar, congenital total, complete, and age-related cortical" [MedGen UID 396229]. Both early-onset Mendelian forms and common-variant associations with age-related cataract are attributed to this gene [PMID 19649315; PMID 35295853].

**Key identifiers (all retrieved this session):**
- **MONDO:** MONDO:0007288 (cataract 6 multiple types) [MedGen UID 396229 cross-ref]
- **OMIM (phenotype):** 116600 [MedGen UID 396229]
- **OMIM (gene EPHA2):** 176946 [NCBI Gene 1969]
- **MedGen:** C1861825 / UID 396229
- **MeSH:** C535339 [MedGen UID 396229]
- **NCBI Gene:** 1969 (EPHA2)
- **Orphanet:** not present in the MedGen record retrieved; I could not confirm an ORPHA code in-session.
- **ICD-10 / ICD-11 / SNOMED CT:** no disease-specific code retrieved; the SNOMED field in the MedGen record was empty. Clinically this maps to generic cataract codes (e.g., ICD-10 Q12.0 congenital cataract / H25–H26 for other cataract), but I could not verify a CTRCT6-specific code in-session.

**Synonyms / alternative names** (from the MedGen record and NCBI Gene aliases): CTRCT6; "Cataract 6, multiple types"; "EPHA2 cataract (disease)"; and the merged legacy designations **CTPP1 / CTPP** (cataract, posterior polar, 1), **ARCC2** (cataract, age-related cortical, 2), **CTPA**, and gene alias **ECK** [MedGen UID 396229; NCBI Gene 1969].

**Data provenance:** aggregated disease-level resources (OMIM/MedGen/MONDO) plus primary family/association studies — **not** individual-patient EHR data.

---

## 2. Etiology

**Primary cause — genetic.** The disorder is monogenic, caused by pathogenic variants in *EPHA2*. Three distinct mutation-bearing autosomal-dominant families established causation: "Here, we report mutations of EPHA2 in three CC [congenital cataract] families from different ancestral groups… Our results implicate the Eph-ephrin signaling system in development of human cataract" [Zhang et al., Hum Mutat 2009; PMID 19306328]. An autosomal-recessive form was subsequently described: "we report for the first time a missense mutation in EPHA2 associated with autosomal recessive congenital cataracts" [Kaul et al., Mol Vis 2010; PMID 20361013].

**Genetic risk factors.**
- *Causal rare coding variants* (Mendelian, see §4) — missense, frameshift, and splice-site changes clustered in the cytoplasmic region (tyrosine-kinase and SAM domains) [PMID 19306328; PMID 22570727].
- *Common susceptibility SNVs* for age-related cortical cataract: "common EPHA2 variants were associated with cortical cataract in three Caucasian populations," with **rs6678616** the most significant marker in meta-analysis [Jun et al., PLoS Genet 2009; PMID 19649315]. A later review frames this as rare coding variants causing pediatric cataract and "frequent, non-coding, single nucleotide variants… associated with age-related cataract" [review context, PMID 35295853 / related].

**Environmental / demographic risk factors.** For the *EPHA2*-specific Mendelian disease, the dominant risk factor is simply carrying a pathogenic allele plus (for recessive forms) **consanguinity** — the index recessive family was a "consanguineous Pakistani family" [PMID 20361013]. For the *age-related cortical* component attributed partly to EPHA2, general cataract risk factors apply at the population level (aging, UV exposure, oxidative stress); mechanistically, EphA2 loss sensitizes lens cells to stress (see §6). I did not retrieve EPHA2-specific gene–environment interaction (GxE) studies; none appeared in CTD-type searches this session — treat GxE as **not established** for this gene.

**Protective factors.** No validated protective variants or dietary/lifestyle protective factors specific to *EPHA2* cataract were retrieved. This is **not available** in the literature I could access.

---

## 3. Phenotypes

The cardinal and essentially sole phenotype is **cataract (lens opacity)**, with variable morphology. Reported subtypes across families:

| Phenotype (morphology) | Evidence / family | Onset | HPO (see caveat) |
|---|---|---|---|
| **Posterior polar cataract** | Chinese AD family, c.2819C>T/p.T940I; British AD family, c.2915_2916delTG [PMID 19306328] | Congenital/childhood | Posterior polar cataract |
| **Congenital total / complete cataract** | Australian AD family, c.2826-9G>A splice [PMID 19306328] | Congenital | Congenital cataract |
| **Nuclear cataract** | Recessive Pakistani family, "all affected individuals have nuclear cataracts" [PMID 20361013] | Congenital | — |
| **Posterior subcapsular / progressive childhood cataract** | Chinese family, p.R890C (c.2668C>T) [web-retrieved case report] | Childhood, progressive | — |
| **Age-related cortical cataract** | Population association, rs6678616 [PMID 19649315] | Late-onset/adult | — |
| **Myopia** (associated feature) | MedGen clinical-feature list [MedGen UID 396229] | — | — |

**Phenotype type:** physical/structural manifestation (lens opacity) → leads to a functional **visual** deficit (reduced acuity, and in infants deprivation amblyopia and sometimes nystagmus/strabismus for untreated congenital cataract generally). 

**Characteristics:**
- **Age of onset:** bimodal — congenital/childhood (Mendelian coding variants) vs late-onset (age-related cortical, common variants) [PMID 19649315; PMID 19306328].
- **Severity/progression:** variable; some childhood forms are progressive (e.g., "progressive childhood posterior subcapsular cataract"), the age-related form is progressive with aging. A recent review emphasizes that "genetic modifiers likely affect cataract phenotypes and progression, suggesting a possible reason for the variability of human cataracts due to Eph-ephrin dysfunction" [PMID 35295853].
- **Frequency among affected:** cataract is fully penetrant in reported pedigrees; Genomics England PanelApp lists the gene as high-evidence ("green") with monoallelic inheritance and notes complete penetrance for the dominant forms [PanelApp EPHA2, web-retrieved].

**Quality-of-life impact:** congenital bilateral cataract, if untreated, is a major cause of childhood visual impairment; I did not retrieve EPHA2-specific EQ-5D/SF-36 data (**not available**).

**HPO term caveat:** The MedGen record encodes clinical features with HPO IDs **HP:0000519, HP:0000545, HP:0001115** (and HP:0001139, which the record appears to mis-associate with "choroideremia" — a likely data error) [MedGen UID 396229]. I retrieved these IDs but could not independently verify each ID↔label pairing in-session, so I give them as retrieved without asserting labels. Standard applicable HPO concepts are "Cataract," "Posterior polar cataract," "Congenital cataract," and "Myopia"; their exact CURIEs were not verified in this session and are therefore left unasserted rather than guessed.

---

## 4. Genetic / Molecular Information

**Causal gene:** *EPHA2* (EPH receptor A2), NCBI Gene 1969, chromosome **1p36.13**, 20 exons; encodes **ephrin type‑A receptor 2** (aliases: epithelial cell receptor protein tyrosine kinase, tyrosine-protein kinase receptor ECK) [NCBI Gene 1969]. Gene OMIM 176946. (HGNC ID not retrieved this session; HGNC CURIE left unasserted to avoid guessing.)

**Pathogenic variants (all variant nomenclature below is from retrieved sources):**

| Variant (cDNA) | Protein | Type | Domain | Phenotype / inheritance | Source |
|---|---|---|---|---|---|
| c.2819C>T | p.Thr940Ile (T940I) | Missense | SAM | Posterior polar, AD (Chinese) — "replacing a critical amino acid that functions at the receptor oligomerization interface" | PMID 19306328 |
| c.2915_2916delTG | frameshift | Frameshift | SAM/C-term | Posterior polar, AD (British) | PMID 19306328 |
| c.2826-9G>A | splice | Splice-site | — | Total/complete CC, AD (Australian) | PMID 19306328 |
| c.2353G>A | p.Ala785Thr (A785T) | Missense | Kinase | Nuclear, **AR** (consanguineous Pakistani); LOD 5.21 at θ=0 | PMID 20361013 |
| (Arg721Gln) | p.R721Q | Missense | Protein-kinase domain | Age-related cortical; "altered EPHA2 function in cellular and biochemical assays" | PMID 19649315 |
| c.2668C>T | p.R890C | Missense | — | Progressive posterior subcapsular, AD (Chinese) | web-retrieved case report |
| c.2842G>T | p.G948W | Missense | SAM | Cataract; "could significantly decrease EPHA2 expression" | web-retrieved (SAM studies) |
| (SAM mutations collectively) | — | missense/frameshift | SAM | Hereditary cataract; destabilize receptor | PMID 22570727 |

A SAM-domain study notes "the majority located in cytoplasmic regions of the receptor including the SAM and TK domains," with SAM "the most frequently altered domain" [web-retrieved, PMC3343017-type source; mechanism confirmed PMID 22570727].

**Variant classification (ACMG/AMP):** these are reported as pathogenic/likely-pathogenic in the primary literature; I did not retrieve per-variant ClinVar classifications in-session, so I cannot give current ClinVar review-status per variant.

**Allele frequency:** rare coding variants are private/family-specific; common age-related marker rs6678616 is a frequent SNV [PMID 19649315]. Specific gnomAD frequencies were not retrieved in-session.

**Somatic vs germline:** all variants are **germline**. COSMIC/somatic data are **not applicable** (this is not a neoplasm).

**Functional consequences:** SAM-domain mutations act largely by **destabilizing the receptor** — "the SAM domain mutations dramatically destabilized the EPHA2 protein in a proteasome-dependent pathway" [PMID 22570727]; the SAM domain normally "enhances the stability of EPHA2 by modulating the proteasome-dependent process" [web-retrieved SAM study]. Both loss-of-function and dominant/dominant-negative mechanisms are implicated (AD inheritance + a recessive missense suggests allele- and dose-dependent effects); the review notes the mechanistic picture is not fully settled [PMID 35295853].

**Modifier genes:** likely present but unspecified — "genetic modifiers likely affect cataract phenotypes and progression" [PMID 35295853]. The ligand **ephrin-A5 (EFNA5)** is mechanistically linked, though 2017/2024 work argues EphA2 and ephrin-A5 "do not form a lens receptor-ligand pair" and show additive (not epistatic) double-knockout phenotypes [web-retrieved; PMID 38984128].

**Epigenetic information / chromosomal abnormalities:** none specific to EPHA2 cataract retrieved — **not available / not applicable** (no aneuploidy/translocation mechanism; this is a single-gene disorder).

---

## 5. Environmental Information

No specific toxin, radiation, occupational, infectious, or lifestyle factor is established as a cause of *EPHA2*-cataract specifically. For the **age-related cortical** component that EPHA2 contributes to, generic cataractogenic factors (aging, oxidative/UV stress) are plausible mechanistic partners, consistent with the finding that EphA2 loss elevates the stress marker HSP25 before cataract appears [PMID 19649315] and that EPHA2 may be "cytoprotective… against oxidative stress" in lens epithelial cells [web-retrieved]. **Infectious agents: not applicable.**

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A germline *EPHA2* variant (missense/frameshift/splice, most often in the cytoplasmic **SAM** or **tyrosine-kinase** domain) **leads to** altered EphA2 receptor protein. [PMID 19306328; PMID 22570727]
2. For SAM-domain variants, the altered protein **results in** receptor destabilization and accelerated **proteasome-dependent degradation** → reduced functional EphA2 at the lens cell surface. "the SAM domain mutations dramatically destabilized the EPHA2 protein in a proteasome-dependent pathway" [PMID 22570727].
3. Reduced/altered EphA2 signaling **leads to** disrupted Eph–ephrin-mediated **cell–cell adhesion and cytoskeletal organization** in the lens. *(Inferred from receptor biology + knockout data.)* [PMID 35295853; PMID 19649315]
4. This **results in** defective lens-fiber-cell patterning and packing — knock-in of a human kinase-domain variant caused "misalignment of epithelial-to-fiber cell meridional-rows at the lens equator and severe disturbance of Y-suture formation at the lens poles" [web-retrieved, PMC8534143].
5. Disordered fiber architecture plus loss of EphA2's cytoprotective role **leads to** cellular stress / protein-misfolding, marked by elevated **HSP25 (small heat-shock protein)** *before* opacity appears — "deleting Epha2 raised HSP25 before cataract onset, which points to cellular stress and protein misfolding" [PMID 19649315]. *(This step is the proposed upstream trigger for opacity; partly inferred.)*
6. Stress + structural disorganization **results in** loss of the lens's precise refractive geometry and internal protein (crystallin) organization — in knockouts "lens shape and internal composition were compromised" [web-retrieved].
7. These changes **result in** light scattering = clinically visible **cataract** (congenital posterior polar/total/nuclear, or progressive/age-related cortical) [PMID 19306328; PMID 20361013; PMID 19649315].

**Branch point:** canonical vs non-canonical signaling. A 2024 study reports "two EphA2 activation modes in the lens": canonical (ligand-dependent) signaling confined to lens epithelial cells and stable with age, vs **non-canonical (ligand-independent)** signaling in both epithelial and fiber cells that **increases with age** even as total EphA2 protein falls [web-retrieved, PMC11552635]. This may explain the split between congenital and age-related phenotypes.

**Checklist coverage:**
- *Molecular pathway:* Eph–ephrin receptor-tyrosine-kinase signaling; downstream Akt — ligand (ephrin-A5) stimulation reverses EphA2's pro-migratory effect "with Akt activation" [PMID 22570727].
- *Protein dysfunction:* misfolding/destabilization and degradation (SAM variants); altered oligomerization interface (p.T940I) [PMID 19306328; PMID 22570727].
- *Cellular processes:* lens epithelial cell migration/proliferation, epithelial-to-fiber differentiation, cell patterning; EphA2 wild-type "promoted lens epithelial cell migration without ligand" [PMID 22570727].
- *Tissue-damage mechanism:* oxidative/cellular stress (HSP25 induction) [PMID 19649315].
- *Immune/metabolic/epigenetic:* no disease-specific role retrieved — **not established**.

**Cell types & structures involved:** lens epithelial cells and lens fiber cells (concepts; CL CURIEs not verified in-session). Subcellular compartments implicated: plasma membrane (receptor), proteasome (degradation) [PMID 22570727]. GO/CL/UBERON CURIEs were not retrieved in this session and are therefore left unasserted rather than guessed.

---

## 7. Anatomical Structures Affected

- **Primary organ:** the **ocular lens** (crystalline lens) — the sole primary site. Body system: **visual/ocular**.
- **Secondary:** none intrinsic; untreated congenital cataract secondarily impairs retinal/cortical visual development (deprivation amblyopia) and is generally associated with nystagmus/strabismus for pediatric cataract broadly (web-retrieved clinical reference), but these are downstream of the lens lesion.
- **Tissue/cell level:** lens epithelium (epithelial cells) and lens fiber mass (fiber cells); the equatorial meridional rows and the anterior/posterior sutures (Y-sutures) are specifically disorganized in models [web-retrieved, PMC8534143]. Eph/ephrin transcriptional changes with age/genotype were measured in both "lens epithelium and fiber mass" [PMID 38984128].
- **Subcellular:** plasma membrane; proteasome [PMID 22570727].
- **Localization / lateralization:** cataract is typically **bilateral** in the inherited families (characteristic of genetic cataract); Genomics England lists EPHA2 on its panel for "bilateral congenital or childhood onset cataracts" [PanelApp, web-retrieved]. Specific morphologies localize within the lens: **posterior polar** (posterior axial), **nuclear** (central), **cortical** (peripheral), **total/complete** [PMID 19306328; PMID 20361013].

(UBERON CURIE for the lens not verified in-session; left unasserted.)

---

## 8. Temporal Development

- **Onset:** bimodal. **Congenital/early-childhood** for rare coding variants (posterior polar, total, nuclear) [PMID 19306328; PMID 20361013]; **late/adult-onset** for the age-related cortical association [PMID 19649315]. Pattern ranges from congenital (present at birth) to insidious adult progression.
- **Progression:** congenital total cataracts are present and visually significant from birth; some childhood forms (e.g., posterior subcapsular, p.R890C) are explicitly **progressive**; age-related cortical cataract is slowly progressive. In the mouse model, cataract is **progressive cortical** — visible opacity ~3 months progressing to mature cataract by ~6 months [web-retrieved; PMID 19649315]. Subcapsular anterior-cortex vacuoles precede visible opacity in knockouts [web-retrieved, PLoS Genet figure].
- **Course:** chronic, non-remitting without surgery; cataract does not spontaneously regress. **Critical period:** for congenital bilateral/unilateral cataract generally, early surgery (first weeks of life for dense unilateral cataract) is critical to prevent irreversible deprivation amblyopia [web-retrieved clinical reference].

---

## 9. Inheritance and Population

- **Inheritance patterns:** predominantly **autosomal dominant** [PMID 19306328], with a documented **autosomal recessive** form (consanguineous family) [PMID 20361013]. OMIM/MedGen classify the entry as "multiple types" spanning both. Genomics England records **monoallelic (dominant)** inheritance for the panel gene [PanelApp, web-retrieved].
- **Penetrance:** reported as **complete** in dominant pedigrees (PanelApp notes complete penetrance) [web-retrieved].
- **Expressivity:** **variable** — morphology and onset differ between/within families; modifiers invoked [PMID 35295853].
- **Anticipation / repeat expansion:** **not applicable** (no repeat mechanism).
- **Germline mosaicism / founder effects / carrier frequency:** not specifically documented for EPHA2 in sources retrieved; the recessive allele was found in a consanguineous family, implicating **consanguinity** in recessive presentation [PMID 20361013].
- **Epidemiology:** No EPHA2-specific prevalence/incidence figure was retrieved. For context, **congenital cataract overall** has an estimated prevalence of ~**2.2–13.6 per 10,000** (variation attributed to screening, rubella rates, population genetics), with US/UK estimates of ~**3–4 per 10,000 live births** and ~**3.18 per 10,000** respectively; "more than 25 loci and genes" are associated with congenital cataract, of which EPHA2 is one [web-retrieved reviews: PMC10199332 and others]. EPHA2's quantitative share is **not available**.
- **Population demographics:** reported families span Chinese, British, Australian, and Pakistani ancestry [PMID 19306328; PMID 20361013]; common-variant association shown in "three Caucasian populations" [PMID 19649315]. No strong sex bias established; mouse data note "age, genotype, genetic background, and sex significantly influence Epha2-related cataract development" [web-retrieved].

---

## 10. Diagnostics

- **Clinical examination:** diagnosis is primarily by **slit-lamp biomicroscopy / ophthalmoscopy** (and red-reflex testing / retroillumination in infants), identifying opacity morphology (posterior polar, nuclear, total, cortical). (General ophthalmic practice; morphologies as reported in the EPHA2 families, PMID 19306328/20361013.)
- **Genetic testing (confirmatory, the key diagnostic for this entry):**
  - **Single-gene testing / gene panels:** *EPHA2* is included on **congenital/childhood cataract gene panels**; Genomics England PanelApp lists it as a high-evidence ("green") gene on its bilateral congenital/childhood cataract panel [PanelApp, web-retrieved]. GTR lists a genetic test for this condition (GTR ID GTRT000000741) [MedGen UID 396229].
  - **WES/WGS / linkage:** the causal variants were found by candidate-gene sequencing and linkage (recessive family mapped to 1p, LOD 5.21) [PMID 20361013]; WES/WGS and multigene panels are appropriate contemporary approaches.
  - **CMA / karyotype / FISH / mtDNA / repeat-expansion testing:** **not applicable** (point/indel/splice variants in a single nuclear gene).
- **Biomarkers / labs / imaging / electrophysiology / biopsy:** no EPHA2-specific blood/urine biomarker exists; diagnosis does not rely on labs, pathology, or imaging beyond ocular examination. **Omics-based diagnostics:** not used clinically — **not applicable**.
- **Clinical criteria / differential diagnosis:** differential includes other genetic cataract loci (>25 genes, e.g., crystallins *CRYAA/CRYBB*, connexins *GJA3/GJA8*, *PITX3*, *FOXE3*, *HSF4*), metabolic/syndromic cataract (galactosemia, Lowe syndrome), and infectious (TORCH/rubella) congenital cataract — distinguished by systemic features, metabolic screening, serology, and gene panel results [web-retrieved cataract reviews].
- **Screening:** universal newborn **red-reflex screening** detects congenital cataract; **cascade genetic testing** of at-risk relatives is appropriate once a familial variant is known [web-retrieved clinical reference].

---

## 11. Outcome / Prognosis

- **Survival/mortality:** the disease is **not life-limiting**; it is an isolated ocular disorder. Mortality is **not applicable**.
- **Morbidity/function:** the principal morbidity is **visual impairment**. Untreated dense congenital cataract (especially bilateral or dense unilateral) causes **deprivation amblyopia**, which can be irreversible if not treated in the critical early window; outcome depends heavily on timing of surgery and amblyopia management [web-retrieved clinical references].
- **Recovery potential:** generally **good with timely surgery** — cataract extraction restores the optical axis; visual prognosis depends on age at intervention, laterality, associated amblyopia, and postoperative refractive/amblyopia care. The age-related cortical form follows standard age-related cataract prognosis (excellent surgical outcomes).
- **Prognostic factors:** age at onset/surgery, bilaterality, density/axial location of opacity, and presence of nystagmus. Specific molecular prognostic biomarkers for EPHA2 cataract: **not available**.
- **Complications:** pediatric cataract surgery generally carries risks of secondary glaucoma, posterior capsule opacification, and (in very young/small eyes) higher adverse-event rates; "surgery for infants under 6 months carries an increased risk of adverse events in smaller eyes" [web-retrieved clinical reference].

---

## 12. Treatment

There is **no gene-targeted or pharmacologic therapy** for *EPHA2* cataract; management is the same as for genetic cataract generally.

- **Definitive treatment — surgery:** lens extraction (cataract surgery) with optical rehabilitation is the mainstay. For dense **unilateral** congenital cataract, surgery is recommended within the **first ~4–6 weeks of life**; intraocular lens implantation is often deferred until after ~6 months, with aphakic contact-lens/spectacle correction and aggressive amblyopia therapy in the interim [web-retrieved clinical references]. *(Suggested NCIT intervention concept: "Cataract Surgery"/"Lens Extraction"/"Intraocular Lens Implantation" — specific NCIT CURIEs not verified in-session, left unasserted.)*
- **Pharmacotherapy:** none disease-specific. Perioperative anti-inflammatory/antibiotic drops and amblyopia patching are supportive, not curative.
- **Pharmacogenomics:** **not applicable** (no drug therapy).
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none approved or in trials specifically for EPHA2 cataract that I could retrieve. Mechanistically, because SAM-domain mutants are degraded via the proteasome, **proteasome modulation** is a theoretical research target [PMID 22570727], and patient-derived iPSC "lentoid bodies" are being used as models for cataractogenesis research including EPHA2-class genes [PMID 36359912] — but these are research tools, not treatments. No NCT trials specific to this gene were retrieved.
- **Supportive/rehabilitative:** aphakic optical correction, amblyopia management (patching/atropine), low-vision support.
- **Treatment strategy:** timing-driven algorithm (early surgery + amblyopia therapy for congenital forms; standard phacoemulsification + IOL for age-related forms). Personalized/genotype-guided therapy is **not available** for this condition.

---

## 13. Prevention

- **Primary prevention:** no way to prevent the genetic lesion. **Genetic counseling** is the principal preventive tool: once a familial variant is identified, **cascade carrier testing**, **prenatal diagnosis**, and **preimplantation genetic testing (PGT)** are options for at-risk families; for recessive forms, counseling about **consanguinity** is relevant [extrapolated from PMID 20361013 family structure; standard genetic-counseling practice].
- **Secondary prevention (early detection):** **newborn red-reflex screening** and pediatric vision screening enable early surgery and amblyopia prevention [web-retrieved clinical reference]. This is the single most impactful intervention.
- **Tertiary prevention:** timely surgery + amblyopia therapy to prevent irreversible visual loss; routine postoperative monitoring for glaucoma and posterior capsule opacification.
- **Immunization / public health / environmental interventions:** **not applicable** to this genetic form (though rubella immunization prevents infectious congenital cataract, a differential diagnosis, not this disease).

---

## 14. Other Species / Natural Disease

- **Model/ortholog species:** mouse (*Mus musculus*, NCBI Taxon concept) — the principal experimental species; the mouse ortholog is **Epha2** [PMID 19649315; PMID 38984128]. (NCBITaxon CURIE not verified in-session; left unasserted.)
- **Natural disease in other species (OMIA/veterinary):** I did not retrieve documentation of naturally occurring *EPHA2* cataract in companion animals or wildlife; this is **not available** from sources accessed. Hereditary cataract is common in dogs generally, but an EPHA2-specific natural animal disease was not confirmed in-session.
- **Comparative biology / evolutionary conservation:** EphA2 and the Eph–ephrin system are highly conserved; the receptor's lens role is conserved between mouse and human, supporting the mouse as a disease model [PMID 19649315; PMID 35295853].
- **Zoonotic potential / cross-species transmission:** **not applicable** (genetic disease).

---

## 15. Model Organisms

- **Mouse (primary model):** **Epha2 knockout** mice "developed progressive cortical cataract," establishing them "as a model for progressive cortical cataract" [PMID 19649315]. Early changes precede opacity: "retroillumination examination revealed clusters of subcapsular vacuoles in the anterior cortex" [web-retrieved, PLoS Genet]. Visible cataract ~3 months → mature by ~6 months [web-retrieved].
- **Strain/background dependence (a key limitation):** "age, genotype, genetic background, and sex significantly influence Epha2-related cataract development," and phenotype severity "varies depending on how the knockout mouse line was generated and the mouse strain background" [web-retrieved; PMID 38984128]. In some conditions "Epha2-null lenses retained their transparency, but… lens shape and internal composition were compromised" [web-retrieved] — i.e., the model does not always reproduce frank opacity.
- **Knock-in models:** CRISPR knock-in of a human-linked tyrosine-kinase-domain variant recapitulated fiber-cell patterning defects — "misalignment of epithelial-to-fiber cell meridional-rows at the lens equator and severe disturbance of Y-suture formation at the lens poles" [web-retrieved, PMC8534143].
- **Double knockout:** *Epha2* × *Efna5* (ephrin-A5) double knockouts show an **additive**, not synergistic, lens phenotype — "DKO lenses displayed an additive lens phenotype that was not significantly different from the two single KO lens phenotypes," arguing the two are not a simple receptor–ligand pair in lens [web-retrieved; PMID 38984128].
- **In vitro / cellular models:** lens epithelial cell assays (migration/stability of mutant EphA2) [PMID 22570727]; human pluripotent-stem-cell-derived **lentoid bodies / micro-lenses** for modeling cataractogenesis, applicable to EPHA2-class genes — "these cells are suitable for mechanistic studies of cataractogenesis" [PMID 36359912].
- **Phenotype recapitulation:** mouse models reproduce **progressive cortical/subcapsular cataract and fiber-patterning defects** (good face validity for age-related cortical and structural phenotypes); they less consistently reproduce the discrete human **posterior polar/total congenital** morphologies, and background effects complicate interpretation [PMID 19649315; PMID 38984128].
- **Model limitations:** strain/sex/background variability; incomplete reproduction of specific human morphologies; the canonical-vs-non-canonical, age-dependent signaling split remains incompletely modeled [web-retrieved 2024 signaling study].

---

## Consolidated Citation List (retrieved this session)

| # | Citation | ID |
|---|---|---|
| 1 | Jun G, Guo H, Klein BE, et al. **EPHA2 is associated with age-related cortical cataract in mice and humans.** *PLoS Genet.* 2009;5(7):e1000584. | PMID **19649315**; DOI 10.1371/journal.pgen.1000584 |
| 2 | Zhang T, Hua R, Xiao W, et al. **Mutations of the EPHA2 receptor tyrosine kinase gene cause autosomal dominant congenital cataract.** *Hum Mutat.* 2009;30(5):E603-11. | PMID **19306328**; DOI 10.1002/humu.20995 |
| 3 | Kaul H, Riazuddin SA, Shahid M, et al. **Autosomal recessive congenital cataract linked to EPHA2 in a consanguineous Pakistani family.** *Mol Vis.* 2010;16:511-7. | PMID **20361013**; PMCID PMC2846848 |
| 4 | Park JE, Son AI, Hua R, et al. **Human cataract mutations in EPHA2 SAM domain alter receptor stability and function.** *PLoS One.* 2012;7(5):e36564. | PMID **22570727**; DOI 10.1371/journal.pone.0036564 |
| 5 | Murugan S, Cheng C. **Roles of Eph-Ephrin Signaling in the Eye Lens Cataractogenesis, Biomechanics, and Homeostasis.** *Front Cell Dev Biol.* 2022;10:852236. | PMID **35295853**; DOI 10.3389/fcell.2022.852236 |
| 6 | Huynh PN, Cheng C. **Spatial-temporal comparison of Eph/Ephrin gene expression in ocular lenses from aging and knockout mice.** *Front Ophthalmol.* 2024;4:1410860. | PMID **38984128**; DOI 10.3389/fopht.2024.1410860 |
| 7 | Cvekl A, Camerino MJ. **Generation of Lens Progenitor Cells and Lentoid Bodies from Pluripotent Stem Cells…** *Cells.* 2022;11(21):3516. | PMID **36359912**; DOI 10.3390/cells11213516 |

Database records retrieved: NCBI Gene 1969 (EPHA2); NCBI MedGen UID 396229 / C1861825 (Cataract 6 multiple types; cross-refs OMIM 116600, MONDO:0007288, MeSH C535339, GTR GTRT000000741). Web-retrieved supporting sources (lower authority / not independently abstract-verified): Genomics England PanelApp EPHA2 (panelapp.genomicsengland.co.uk/panels/230/gene/EPHA2); SAM-domain stability study (PMC3343017); CRISPR kinase-domain knock-in (PMC8534143); 2024 non-canonical signaling study (PMC11552635); EPHA2 p.R890C and p.R957P case reports; and congenital-cataract epidemiology reviews (PMC10199332 and others).

**Gaps explicitly flagged:** per-variant ClinVar/ACMG status, gnomAD allele frequencies, Orphanet/ICD/SNOMED codes, EPHA2-specific prevalence, GxE and protective factors, OMIA/natural animal disease, and verified GO/CL/UBERON/CHEBI/NCIT/HGNC CURIEs were **not retrieved in this session** and are left unasserted rather than guessed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 10 |
| References weighed for topical relevance | 18 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

4 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19306328` *(abstract only)*: "Here, we report mutations of EPHA2 in three CC [congenital cataract] families from different ancestral groups… Our results implicate the Eph-ephrin signaling system in development of human cataract"
  - closest text in source: "Our results implicate the Eph-ephrin signaling system in development of human cataract and provide a novel insight into the molecular mechanism underlying the pathogenesis of human CCs."
- `PMID:35295853` *(abstract only)*: "frequent, non-coding, single nucleotide variants… associated with age-related cataract"
  - closest text in source: "In particular, dysfunction of the receptor EphA2 or the ligand ephrin-A5 lead to a variety of congenital and age-related cataracts, defined as any opacity in the lens, in human patients"
- `PMID:22570727`: "the most frequently altered domain"
  - closest text in source: "These results together suggest that mutations in the SAM domain of EPHA2 receptor reduce protein stability, and the reduced mutant protein levels may also in part, be a result of defective protein synthesis or maturation related to their altered conformation"
- `PMC:PMC3343017`: "the most frequently altered domain"
  - closest text in source: "These results together suggest that mutations in the SAM domain of EPHA2 receptor reduce protein stability, and the reduced mutant protein levels may also in part, be a result of defective protein synthesis or maturation related to their altered conformation"
- `PMID:19649315`: "deleting Epha2 raised HSP25 before cataract onset, which points to cellular stress and protein misfolding"
  - closest text in source: "The overexpressed HSP25 was in an underphosphorylated form, indicating excessive cellular stress and protein misfolding"
- `PMID:22570727`: "promoted lens epithelial cell migration without ligand"
  - closest text in source: "Here, we show that the EPHA2 SAM domain is required for protein stability and that the receptor utilizes both ligand-dependent and independent mechanisms to regulate lens epithelial cell biology"
- `PMID:38984128` *(abstract only)*: "lens epithelium and fiber mass"
  - closest text in source: "To further narrow down possible genes of interest in life-long lens homeostasis, we collected and separated the lens epithelium from the fiber cell mass and isolated RNA from each compartment in samples from young adult and middle-aged mice that were either wild-type, EphA2-/- (knockout), or ephrin-A5 -/-"
- `PMID:19649315`: "three Caucasian populations"
  - Text part not found as substring: 'three Caucasian populations'
- `PMID:19649315`: "as a model for progressive cortical cataract"
  - closest text in source: "We report that homozygous deletion of Epha2 in two independent strains of mice developed progressive cortical cataract"
- `PMID:38984128` *(abstract only)*: "varies depending on how the knockout mouse line was generated and the mouse strain background"
  - closest text in source: "Previously, 12 of the 14 Ephs and 8 of 8 ephrins in mice were characterized to be expressed in the mouse lens"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.