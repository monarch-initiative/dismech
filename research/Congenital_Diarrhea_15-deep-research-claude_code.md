---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.521568'
end_time: '2026-12-08T21:43:34.087182'
duration_seconds: 378.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Diarrhea 15
  mondo_id: MONDO:0976268
  category: Mendelian
  causal_genes: MYO1A
  omim_id: OMIM:621179
  synonyms: DIAR15; congenital diarrhea-15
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
  web_search_requests: 2
  num_turns: 11
  total_cost_usd: 0.9743816300000002
  session_id: c5bf6806-07fb-416b-8a7b-f498646c0e3c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 76
  retrieval_calls: 74
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:22510086
  quotes_not_checkable: 1
  relevance_assessed: 10
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 1
  not_configured_terms:
  - OMIM:621179
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Diarrhea 15
- **MONDO ID:** MONDO:0976268 (if available)
- **Causal gene(s):** MYO1A
- **OMIM:** OMIM:621179
- **Synonyms:** DIAR15; congenital diarrhea-15
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Diarrhea 15** covering all of the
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

I'm pulling the full text of the 2025 NEJM paper (PMID 40174224) through Europe PMC to get the MYO1A patient and functional details. Next I'll check the gene, mouse and zebrafish records.

# Congenital Diarrhea 15 (DIAR15; MYO1A-related congenital diarrhea): disease characteristics report

**How I read the request:** this report covers the disease with MONDO:0976268 (diarrhea 15, congenital) and OMIM:621179, caused by biallelic variants in **MYO1A** (myosin IA, HGNC:7595). I did not research other numbered "congenital diarrhea" entries. The causal gene is **MYO1A**. One **compound-heterozygous** proband is published so far: a male infant described in Gaibee et al., *N Engl J Med* 2025 (PMID 40174224). Almost every disease-level statement below therefore rests on a single patient plus cell-based work and existing mouse knockout data.

**Retrieval limits:**
- omim.org returned HTTP 403, and the PubMed and PMC web pages showed bot-check pages.
- The primary paper was read through the Europe PMC full-text API. That copy is the author-accepted manuscript, and quotes are excerpted.
- Where something could not be retrieved, the section says so.

---

## 1. Disease Information

**Overview.** DIAR15 is an autosomal recessive congenital diarrhea and enteropathy (CODE) caused by biallelic MYO1A variants. It was found in a trio exome/genome study of children with suspected monogenic CODE.
- Cohort: causal variants were found "in 62 of 129 probands" (48%) in known genes. "three novel CODE genes, GRWD1, MYO1A, and MON1A" were described.
- Abstract: "Using cell and zebrafish models, we also uncovered and functionally characterized three novel genes associated with CODEs" (Gaibee et al. 2025, PMID 40174224; DOI 10.1056/NEJMoa2405333; PMCID PMC11968080).
- The zebrafish work in that paper concerns GRWD1 and MON1A. **No MYO1A zebrafish experiment is described.**

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0976268 (diarrhea 15, congenital) | OLS4 search; no xrefs shown in the search response |
| OMIM (phenotype) | 621179 | From the template. KEGG H01174 (congenital diarrhea) lists 621179 and "(DIAR15) MYO1A" (https://www.kegg.jp/entry/H01174). The OMIM page itself could not be retrieved. |
| OMIM (gene) | 601478 (MYO1A) | HGNC |
| Parent MONDO class | MONDO:0000824 (congenital diarrhea) | OLS4 |
| Orphanet, ICD-10/11, MeSH | Not retrieved | No disease-specific codes found. The generic congenital diarrhea codes would apply. |

**Synonyms:** DIAR15; congenital diarrhea-15; "diarrhea 15, congenital" (MONDO label); MYO1A-related congenital diarrhea.

**Data source type:** an individual-patient case report within a cohort (one proband), backed by aggregated resources (MONDO, KEGG, PanelApp).

## 2. Etiology

- **Causal factor:** germline biallelic (compound-heterozygous) MYO1A missense variants, paternal p.I678F and maternal p.D240N (PMID 40174224).
- **Genetic risk:** being biallelic for damaging MYO1A variants. No susceptibility loci, GWAS signals or modifier genes have been reported.
  - Mouse data suggest a possible genetic buffer: in Myo1a-knockout mice, other class I myosins move into the brush border. Myo1c is recruited ("ectopic recruitment of another short-tailed class I motor, myosin-1c"; Tyska et al. 2005, PMID 15758024), and "Myo1d may be the primary compensating class I myosin in the Myo1a KO model" (Benesh et al. 2010, PMID 20089841).
  - Gaibee et al. suggest this compensation explains why knockout mice survive (PMID 40174224). Whether MYO1C or MYO1D act as modifiers in humans is **untested (inference)**.
- **Environmental risk, protective factors, gene–environment interactions:** none reported. CTD and GWAS sources give no disease-specific data.

## 3. Phenotypes

All data come from the one proband (PMID 40174224). Frequency is 1/1 for each feature in that case.

| Phenotype | HPO | Details |
|---|---|---|
| Severe watery/liquid diarrhea | HP:0002014 (Diarrhea) | Abrupt onset "peaking at 150 ml/kg/day"; continued on total parenteral nutrition, i.e. it persists without feeding. Type (secretory vs osmotic) is not formally stated; HP:0005208 (Secretory diarrhea) is plausible but unconfirmed. |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | "At 12 months, his stool remained liquid, averaging 20–50 ml/kg/day." |
| Weight loss | HP:0001824 (Weight loss) | "15% weight loss" at presentation |
| Abnormal enterocyte morphology on duodenal biopsy | (no specific HPO term looked up) | "closely packed enterocytes, some of which had a rounded teardrop shape"; "a reduction of MYO1A at the brush border". No villous atrophy or electron microscopy reported. |
| Onset | HP:0003593 (Infantile onset) or HP:0003623 (Neonatal onset) | The manuscript says presentation "at two months of age". A secondary summary of the published article says onset was "day three of life" (https://pdfs.semanticscholar.org/44dc/b96a95d20d2dd4d4090f5cef21b883fe7a7d.pdf). **The two versions differ; check the final NEJM text.** |
| Course | — | Self-resolving: "severe diarrhea that resolved by his 2nd birthday" |
| Possible consequences of the diarrhea | HP:0001944 (Dehydration), HP:0001508 (Failure to thrive), HP:0001942 (Metabolic acidosis), HP:0002902 (Hyponatremia) | **Not documented for this patient.** Expected for high-output diarrhea in infants, so they are inferred only. |

- **Quality of life:** no formal measures. The impact is implied by the need for total parenteral nutrition (TPN) and about two years of high-output stools.
- **Hearing:** no hearing phenotype is reported. MYO1A was earlier proposed as the DFNA48 deafness gene (Donaudy et al. 2003, PMID 12736868; MONDO:0011920 (autosomal dominant nonsyndromic hearing loss 48)). That association was later refuted:
  - Eisenberger et al. 2014 (PMID 24616153): "Targeted and genomewide NGS data disqualify mutations in MYO1A…"
  - Patton et al. 2016 (PMID 27759032): "These data do not support a causal relationship of variants in MYO1A to sensorineural hearing loss."
  - The Genomics England PanelApp hearing-loss panel marks MYO1A "curated_removed".

## 4. Genetic/Molecular Information

**Gene:** MYO1A, HGNC:7595 ("myosin IA"); 12q13.3; Entrez 4640; Ensembl ENSG00000166866; UniProt Q9UBC5; OMIM 601478 (HGNC REST).

**Pathogenic variants (PMID 40174224):**

| Variant (genomic, as reported) | Protein | Inheritance | CADD |
|---|---|---|---|
| 12:57037571 T/A | p.I678F (p.Ile678Phe) | paternal | 25 |
| 12:57044132 C/T | p.D240N (p.Asp240Asn) | maternal | 24 |

- **Transcript and genome build:** not stated in the retrieved text. The coordinates look like GRCh37, but that is unverified.
- **Variant class:** missense, in trans (compound heterozygous by parental segregation).
- **Classification:** no ClinVar or ACMG classification was retrieved. With one family and functional data, ACMG evidence would at best support "likely pathogenic/VUS"; this is my assessment, not a published classification.
- **Population frequency:** described as "rare". gnomAD frequencies were not retrieved.
- **Origin:** germline.
- **Functional effect:** loss of function through mislocalization. In CACO-2BBE cells, "the MYO1A I678F and D240N variants both exhibited aberrant localization when compared to a wild-type construct". Wild type showed "strong enrichment in apical microvilli". Quantified by Pearson correlation with F-actin (n = 40/87/58 cells; Kruskal–Wallis). A secondary source reports p<0.001.
  - The authors conclude: "the patient's MYO1A variants result in the mislocalization from the microvilli of MYO1A."
- **Variant positions in the protein:** D240 is likely in the motor domain and I678 nearer the neck/tail. This is an inference from typical class I myosin domain layout and was not checked in UniProt.
- **Modifier genes:** MYO1C and MYO1D are candidates based on mouse data only (see section 2).
- **Epigenetics and chromosomal abnormalities:** none reported.

**Gene curation:** PanelApp Australia's "Congenital Diarrhoea" panel lists MYO1A (https://panelapp-aus.org/panels/89/gene/MYO1A/). Ratings come from a search summary only: Genomics England Amber and a VCGS (Victorian) panel Red, not checked directly.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes. This is a monogenic disease. Infection (infectious diarrhea) is a differential diagnosis, not a cause.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 1–3 come from human data; steps 4–6 are partly inferred from mouse models):

1. **Biallelic loss-of-function MYO1A missense variants** (p.D240N / p.I678F) **lead to** MYO1A protein failing to enrich in apical microvilli (shown in CACO-2BBE cells and in patient duodenum, which has "reduction of MYO1A at the brush border"; PMID 40174224).
2. **Loss of MYO1A from microvilli results in** loss of its membrane–cytoskeleton linking and motor work. MYO1A normally "induces a plus end-directed translation of apical membrane along microvillar actin bundles", and "BBs lacking Myo1a fail to undergo membrane translation" (McConnell & Tyska 2007, PMID 17502425; mouse/in vitro).
3. **This leads to** an abnormal brush border. In knockout mice there are "defects in microvillar membrane morphology", "loss of numerous cytoskeletal and membrane components from the brush border", and "redistribution of intermediate filament proteins into the brush border" (PMID 15758024). Gaibee et al. add that knockout mice show "extensive membrane herniations and fused microvilli". In the patient, this matches abnormal teardrop-shaped, crowded enterocytes; the link is **inferred**.
4. **Branch A: membrane transport proteins are misrouted (inferred for humans).** In Myo1a-knockout mouse small intestine, "CFTR accumulated in syntaxin-3 positive subapical endosomes" and "cAMP-stimulated CFTR anion transport… was reduced by 58%" (Kravtsov et al. 2012, PMID 22510086). This points to a general defect in delivering or keeping transporters at the brush border membrane. How this produces *net* fluid loss in humans (for example through loss of absorptive transporters) has **not been shown**.
5. **Branch B: compensation.** MYO1C and MYO1D are recruited into the brush border (PMIDs 15758024, 20089841). This may explain the mild mouse phenotype and could explain why the human disease resolved by age two (**inferred**).
6. **Result:** reduced absorptive function of the small-intestinal enterocytes **leads to** high-output watery diarrhea that persists on TPN, then weight loss and TPN dependence. Over about two years, the diarrhea improves, possibly through maturation or compensation (mechanism unknown).

**Checklist coverage:**
- **Pathways and processes:** actin-based motility and brush border assembly. GO:0030048 (actin filament-based movement), GO:0030033 (microvillus assembly).
- **Cellular components:** GO:0005903 (brush border), GO:0005902 (microvillus), GO:0031526 (brush border membrane), GO:0031528 (microvillus membrane), GO:1903561 (extracellular vesicle). The vesicle term reflects McConnell 2007's description of membrane shed as vesicles at microvillar tips.
- **Cell types:** CL:0019033 (enterocyte), CL:0002563 (intestinal epithelial cell).
- **Protein dysfunction:** mislocalization / loss of function. No structural data.
- **Immune, metabolic, epigenetic, omics, single-cell, CRISPR-screen data:** none reported for this disease.

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0002108 (small intestine); biopsy from UBERON:0002114 (duodenum). The body system is digestive.
- **Tissue:** UBERON:0001902 (epithelium of small intestine), UBERON:0001277 (intestinal epithelium).
- **Colon:** in mice, colonic anion transport was "comparable to WT" (Myo1a is low there; PMID 22510086). This suggests the disease is mainly small-intestinal (inferred).
- **Cells:** CL:0019033 (enterocyte).
- **Subcellular:** apical brush border and microvilli (GO terms above).
- **Laterality:** not applicable.

## 8. Temporal Development

- **Onset:** early infancy. The manuscript says presentation at 2 months; a secondary summary of the published version says day 3. Onset was abrupt.
- **Course:** severe at first (up to 150 ml/kg/day), still liquid at 12 months (20–50 ml/kg/day), then **resolved by age 2 years**. This makes DIAR15 a self-limited CODE, unlike lifelong forms such as microvillus inclusion disease or EPCAM-related tufting enteropathy.
- **Critical period:** infancy, when fluid, electrolyte and nutritional support are essential.
- **Disease stages and natural history beyond n = 1:** not available.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007 (Autosomal recessive inheritance)), from compound heterozygosity with unaffected heterozygous parents (PMID 40174224).
- **Prevalence and incidence:** unknown; one reported case. In the cohort, 1 of 129 families.
- **Penetrance and expressivity:** cannot be assessed.
- **Heterozygous carriers:** carriers (the parents) were unaffected. The older idea that heterozygous MYO1A variants cause dominant deafness has been refuted (PMIDs 24616153, 27759032).
- **Consanguinity, founder effects, ethnicity, geography:** not reported for this family. Consanguinity was discussed only for other families in the cohort.
- **Sex:** the one patient was male; no sex bias would be expected for an autosomal recessive disease.
- **Carrier frequency:** not available.

## 10. Diagnostics

- **Genetic testing (main approach):** trio exome or genome sequencing (NCIT:C101295 (Whole Exome Sequencing)), as in PMID 40174224. MYO1A is on PanelApp Australia's Congenital Diarrhoea panel, so CODE gene panels may include it. Single-gene testing is suitable for cascade testing in a known family.
- **Histopathology:** duodenal biopsy with H&E (crowded, teardrop-shaped enterocytes) and MYO1A immunostaining (reduced at the brush border). Electron microscopy was not reported, but would be expected to show microvillar membrane herniation based on the mouse model (inference).
- **Supportive tests:** stool volume monitoring and a trial of stopping feeds (diarrhea continued on TPN). Stool electrolytes/osmolality are not reported.
- **Differential diagnosis:** other CODE genes such as MYO5B (microvillus inclusion disease), EPCAM (tufting enteropathy), SLC9A3, DGAT1, TTC7A, NEUROG3 and XIAP (all present in the same cohort; PMID 40174224), plus infectious and allergic enteropathies.
- **Standard diagnostic criteria, newborn screening, omics-based diagnostics:** none exist.

## 11. Outcome/Prognosis

- In the one case, the infant survived and the diarrhea resolved by 2 years.
- Survival rates, life expectancy, long-term growth and neurodevelopment, and quality-of-life measures are **not available**.
- Expected complications in infancy are those of high-output diarrhea and TPN (dehydration, central-line and TPN complications). These are generic and inferred, not reported for this patient.
- The milder outcome may reflect compensation by other class I myosins (hypothesis; PMIDs 15758024, 20089841).

## 12. Treatment

- **Supportive care is the only reported treatment:** total parenteral nutrition, NCIT:C29484 (Total Parenteral Nutrition), followed by weaning as the diarrhea resolved. Fluid and electrolyte replacement is also used; no NCIT term was found for oral rehydration.
- **Drugs, gene or cell therapy, targeted therapy, clinical trials:** none.
- **Pharmacogenomics, treatment algorithms, outcome data:** none.
- The paper's general framing is that genetic diagnosis in CODE allows tailored diet, drug or surgical decisions. For DIAR15 specifically, the self-limited course may argue against irreversible steps such as intestinal transplant (inference).

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)): 25% recurrence risk for each pregnancy of carrier parents. Carrier testing, prenatal testing or preimplantation genetic testing are possible once the familial variants are known.
- **Tertiary prevention:** careful management of fluids, nutrition and central lines.
- No vaccines, public-health measures or prophylactic medications apply.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found; OMIA was not searched.
- **Orthologs:**
  - Mouse *Myo1a*, NCBI Gene 17911 (Mus musculus, NCBITaxon:10090; chromosome 10).
  - Zebrafish: an NCBI Gene symbol search for myo1a in Danio rerio returned no hits. No ortholog ID was confirmed.
- Class I myosin brush-border function appears conserved between mouse and human (PMIDs 15758024, 40174224).
- Not zoonotic.

## 15. Model Organisms

**Mouse Myo1a knockout** (Tyska et al. 2005, PMID 15758024):
- No overt whole-animal phenotype: "Myosin-1a knockout mice demonstrate no overt phenotypes at the whole animal level".
- Brush border defects: microvillar membrane defects, loss of brush-border components, and ectopic Myo1c and intermediate filament proteins.
- Kravtsov 2012 (PMID 22510086): CFTR is trapped in subapical endosomes and cAMP-stimulated anion transport falls by 58%.
- Benesh 2010 (PMID 20089841): Myo1d compensates.
- **Recapitulation:** the model reproduces the brush-border and cell-level defects. It does **not** reproduce the severe infant diarrhea, probably because of compensation and/or species differences.

**Cellular model:** CACO-2BBE cells overexpressing EGFP-MYO1A wild type or variants, read out by microvillar localization (PMID 40174224).

**Not available:** zebrafish MYO1A models (none reported, despite the secondary-source claim), patient-derived organoids, and iPSC models. Organoids would be a natural next step.

Mouse model databases (MGI, IMPC) were not queried.

---

## Key evidence summary

| PMID | Type | Key point |
|---|---|---|
| 40174224 | Human cohort plus in vitro | Defines DIAR15: one compound-heterozygous proband (p.I678F/p.D240N), variants mislocalize from microvilli, diarrhea resolved by age 2 |
| 15758024 | Mouse KO | Brush-border structure and composition defects; Myo1c recruited |
| 20089841 | Mouse KO | Myo1d is the main compensating class I myosin |
| 17502425 | Mouse/in vitro | Myo1a powers apical membrane movement along microvilli |
| 22510086 | Mouse KO | CFTR trafficking and anion transport defects in small intestine |
| 12736868; 24616153; 27759032 | Human genetics | DFNA48 proposed (2003), then refuted (2014, 2016) |

**Main limitations:**
- The evidence base is a single proband.
- The age at onset differs between the manuscript and a secondary summary of the published paper.
- The OMIM clinical synopsis, ClinVar/gnomAD data, Orphanet and ICD codes could not be retrieved.

Sources: [Gaibee et al. NEJM 2025 (PMC11968080)](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11968080/fullTextXML); [Semantic Scholar PDF of Gaibee et al.](https://pdfs.semanticscholar.org/44dc/b96a95d20d2dd4d4090f5cef21b883fe7a7d.pdf); [KEGG H01174](https://www.kegg.jp/entry/H01174); [PanelApp Australia MYO1A](https://panelapp-aus.org/panels/89/gene/MYO1A/); [Genomics England PanelApp API](https://panelapp.genomicsengland.co.uk/api/v1/genes/MYO1A/); [GeneCards MYO1A](https://www.genecards.org/card/MYO1A); [GeneBe MYO1A](https://genebe.net/gene/hg38/MYO1A); [Boston Children's Answers](https://answers.childrenshospital.org/genetics-congenital-diarrhea-enteropathy/); [HGNC](https://rest.genenames.org/fetch/symbol/MYO1A); [EBI OLS4](https://www.ebi.ac.uk/ols4/); [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/search); [NCBI Gene 17911](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=17911).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 10 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22510086` *(abstract only)*: "cAMP-stimulated CFTR anion transport… was reduced by 58%"
  - closest text in source: "cAMP-stimulated CFTR anion transport in the small intestine was reduced by 58% in the KO, while anion transport in the colon was comparable to WT"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1056/NEJMoa2405333`: "Using cell and zebrafish models, we also uncovered and functionally characterized three novel genes associated with CODEs"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621179` (1 mention)

31 of 33 terms resolved to a current term; the rest could not be looked up either way.