---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T17:19:48.424866'
end_time: '2026-12-24T17:25:14.423972'
duration_seconds: 326.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Optic Atrophy 11
  mondo_id: MONDO:0015011
  category: Mendelian
  causal_genes: YME1L1
  omim_id: OMIM:617302
  synonyms: optic atrophy type 11; OPA11; YME1L1 autosomal recessive isolated optic
    atrophy; autosomal recessive isolated optic atrophy caused by mutation in YME1L1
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
  web_search_requests: 10
  num_turns: 18
  total_cost_usd: 1.288645605
  session_id: f54a9fb4-d02b-446d-92a6-329aeef81455
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 22
  assistant_text_blocks: 7
citation_count: 16
reference_validation:
  total_references: 7
  verified: 6
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.143
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 6
  on_topic: 5
  unresolved_references:
  - DOI:10.7554/eLife.16078
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 3
  not_configured: 4
  not_configured_terms:
  - OMIM:617302
  - DOID:0111436
  - OMIM:607472
  - MGI:1351651
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Optic Atrophy 11
- **MONDO ID:** MONDO:0015011 (if available)
- **Causal gene(s):** YME1L1
- **OMIM:** OMIM:617302
- **Synonyms:** optic atrophy type 11; OPA11; YME1L1 autosomal recessive isolated optic atrophy; autosomal recessive isolated optic atrophy caused by mutation in YME1L1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Optic Atrophy 11** covering all of the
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

I'll research Optic Atrophy 11 (OPA11), caused by the *YME1L1* gene. Let me start by loading the search tool and retrieving sources.

Let me fetch the primary paper and search for additional sources on YME1L1 function and models.

The eLife/PMC fetch hit a CAPTCHA. Let me get the content from alternative mirrors.

Let me retrieve the abstracts verbatim via the NCBI E-utilities API, plus the gene/Orphanet identifiers.

Let me use the fetch agent on the E-utilities URLs instead.

I have strong material. Let me confirm a few ontology identifiers before writing.

I now have enough well-sourced material to write the report. Note that OPA11 is an ultra-rare disease described in a single family, so several template sections will have limited or no disease-specific data — I'll flag these honestly rather than fill them from memory.

---

# Comprehensive Research Report: Optic Atrophy 11 (OPA11)

**Interpretation note:** This report covers **Optic Atrophy 11 (OPA11)**, `MONDO:0015011`, `OMIM:617302`, an autosomal recessive mitochondrial disorder caused by biallelic mutation in the **YME1L1** gene (*YME1 like 1 ATPase*; `HGNC:12843`, NCBI Gene 10730, Ensembl ENSG00000136758, protein UniProt Q96TA2) on chromosome 10p12.1. Despite the "optic atrophy" name and its OPA-series numbering, OPA11 is **not** an isolated optic neuropathy like the dominant *OPA1* disease — it is a multisystem infantile mitochondriopathy in which optic atrophy is one feature among neurodevelopmental, neurological and leukoencephalopathic findings. The entire clinical literature on this disorder rests essentially on **one consanguineous Saudi Arabian family with four affected children** (Hartmann et al., *eLife* 2016, PMID 27495975), supplemented by mechanistic cell and mouse studies of YME1L/YME1L1.

**A note on evidence strength:** Genomics England PanelApp and GenCC rate the YME1L1–OPA11 gene–disease association as **limited/low ("Red")**, because it is supported by a single family ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/186/gene/YME1L1/); [GenCC via DOAJ listing](https://rarediseases.org/mondo-disease/optic-atrophy-11/)). Readers should treat frequency and clinical-spectrum statements as provisional.

---

## 1. Disease Information

**Overview.** OPA11 is a rare autosomal recessive mitochondrial disease (mitochondriopathy) presenting in infancy. Per OMIM/MedGen, "*Optic atrophy-11 (OPA11) is an autosomal recessive disorder characterized by delayed psychomotor development, intellectual disability, ataxia, optic atrophy, and leukoencephalopathy on brain imaging. Laboratory studies are consistent with mitochondrial dysfunction (summary by Hartmann et al., 2016)*" ([NCBI MedGen C4310628](https://www.ncbi.nlm.nih.gov/medgen/C4310628); OMIM 617302). The disorder was defined by Hartmann et al. 2016 in a paper titled "*Homozygous YME1L1 mutation causes mitochondriopathy with optic atrophy and mitochondrial network fragmentation*" (PMID 27495975, [eLife 2016;5:e16078](https://elifesciences.org/articles/16078)).

**Key identifiers:**
- Phenotype: `OMIM:617302`; `MONDO:0015011`; `DOID:0111436` ([Disease Ontology](https://disease-ontology.org/term/DOID:0111436)); MedGen Concept ID C4310628 (UID 934595)
- Gene/protein OMIM: `OMIM:607472` (YME1L1)
- Gene: `HGNC:12843`, NCBI Gene 10730, Ensembl ENSG00000136758
- ICD-10 / ICD-11 / MeSH: **No OPA11-specific code identified.** It would fall under a general hereditary optic atrophy / mitochondrial disease rubric; no disease-specific mapping was retrieved.
- Orphanet: **No distinct ORPHA number for OPA11 was retrieved** in this session (search did not surface one). Related but distinct entities are autosomal dominant optic atrophy (ORPHA98673) and DOAplus (ORPHA1215), which are *OPA1*-related, not *YME1L1* ([search result summary](https://pubmed.ncbi.nlm.nih.gov/27495975/)).

**Synonyms / alternative names:** optic atrophy type 11; OPA11; *YME1L1* autosomal recessive isolated optic atrophy; autosomal recessive isolated optic atrophy caused by mutation in YME1L1 ([GARD/NORD](https://rarediseases.org/mondo-disease/optic-atrophy-11/); MedChemExpress gene card). Note that "isolated optic atrophy" is somewhat misleading given the multisystem phenotype.

**Source type:** Disease-level knowledge here derives from an **individual-patient case series** (four siblings in one family, Hartmann et al. 2016) aggregated into disease-level resources (OMIM, MedGen, MONDO). It is **not** EHR/registry-derived; there is no cohort registry.

---

## 2. Etiology

**Primary cause (genetic).** OPA11 is caused by **biallelic (homozygous or compound heterozygous) loss-of-function–type mutation in YME1L1**. In the index family the cause was a **homozygous missense variant** in YME1L1 (Disease Ontology: "*caused by homozygous or compound heterozygous mutation in the YME1L1 gene on chromosome 10p12.1*"; [DOID:0111436](https://disease-ontology.org/term/DOID:0111436)). YME1L1 encodes the i-AAA protease of the inner mitochondrial membrane; its functional loss produces a primary mitochondrial energy/proteostasis defect.

**Genetic risk factors.** The disease-causing determinant is the biallelic YME1L1 genotype itself. **Consanguinity** is the key contextual risk factor — the only reported family was consanguineous (Saudi Arabian), consistent with autosomal recessive inheritance of a rare allele (PMID 27495975). No susceptibility loci, modifier genes, or GWAS associations are known for this ultra-rare Mendelian disease (none retrieved).

**Environmental risk factors.** None established or implicated. OPA11 is a monogenic disease; no toxin, infectious, occupational, lifestyle, age, or sex risk factor has been reported.

**Protective factors.** None identified in humans. **Mechanistically relevant from models:** in the cardiac *Yme1l* mouse model, a **high-fat diet** or concurrent skeletal-muscle *Yme1l* deletion restored cardiac metabolism and prevented heart failure (Wai et al., *Science* 2015, PMID 26785494) — a metabolic "protective" manipulation in a model, **not** a human protective factor. In neuronal models, deleting *Oma1* restored mitochondrial morphology but **worsened** axonal degeneration, so it is not protective (Sprenger et al., PMID 30389680).

**Gene–environment interactions.** None documented in patients. The model data above (diet/tissue-specific context modifying outcome) illustrate that metabolic environment can shape the consequences of YME1L loss, but this is not established in human OPA11.

---

## 3. Phenotypes

All frequencies below are drawn from the **single family of 4 affected children** (ages ~5–16 years at report), so percentages are low-denominator and qualitative (Hartmann et al. 2016, PMID 27495975; [MedGen C4310628](https://www.ncbi.nlm.nih.gov/medgen/C4310628)). Phenotype types are indicated. Ontology CURIEs are given only where the ID was retrieved this session; for other concepts the suggested term label is given with its ID flagged as not retrieved.

**Neurodevelopmental (clinical signs / behavioral-cognitive):**
- **Global developmental delay / delayed psychomotor development** — present in all patients. Suggested: HP "Global developmental delay" (ID not retrieved this session).
- **Intellectual disability** — 4/4 patients. `HP:0001249 (Intellectual disability)` (ID confirmed via [MedGen](https://www.ncbi.nlm.nih.gov/medgen)).
- **Motor developmental delay** and **expressive speech delay / absent speech** — all patients.

**Ophthalmologic (clinical signs / physical manifestations):**
- **Optic atrophy** — core feature; `HP:0000648 (Optic atrophy)` (confirmed; HPO defines it as death of retinal ganglion cell axons, pale optic disc on fundoscopy). Onset by ~age 5.
- **Optic nerve hypoplasia** — reported in all patients, raising the possibility of a **congenital** component. Suggested HP "Hypoplasia of the optic nerve" (ID not retrieved).
- **Visual impairment** — associated with the optic atrophy. Suggested HP "Visual impairment" (ID not retrieved).
- **Refractive/other eye findings:** myopia (3/4), hypermetropia, strabismus, amblyopia (per MedGen HPO-derived list). A "cherry-red spot of the macula" appears in the MedGen feature list but a secondary source flagged possible annotation error, so treat with caution.

**Neurological (clinical signs):**
- **Ataxia / cerebellar ataxia**, **dysmetria**, **athetosis / athetotic movements** — variably present.
- **Seizures** and EEG focal sharp waves — listed among features.
- **Hearing impairment / decreased hearing** — common among the sibs.

**Neuroimaging (laboratory/imaging abnormalities):**
- **Leukoencephalopathy** — present in **all** patients (white-matter signal change / delayed CNS myelination). Suggested `HP:0002352 (Leukoencephalopathy)` (ID from secondary listing; verify).
- **Brain atrophy** — at least 1 patient (described in patients II.9 and II.11 in the original report).
- **Cerebellar hypoplasia** — ~2/4 patients.

**Growth / other (physical manifestations):**
- **Short stature**, **microcephaly** — reported as common.
- Other MedGen-listed items: macrotia, constipation, splenomegaly, bilateral clubfoot (single-patient–level findings; not clearly generalizable).
- **No facial dysmorphism** was noted (an explicit negative in the original report).

**Laboratory abnormalities:**
- **Elevated lactate** and **elevated lactate/pyruvate ratio** in blood and CSF (3 patients) — biochemical signature of mitochondrial dysfunction. Suggested HP "Increased circulating lactate concentration" / "Increased CSF lactate" (IDs not retrieved).

**Age of onset / severity / progression:** Infantile onset of developmental delay; optic atrophy manifesting in early childhood (~age 5). Severity is **moderate-to-severe** and the course is **chronic**; the mitochondrial/leukoencephalopathy features and reported brain atrophy suggest a **progressive/neurodegenerative** element, though formal natural-history data do not exist. 

**Quality-of-life impact:** Not formally measured (no EQ-5D/SF-36/PROMIS data for this disease). Qualitatively, combined visual impairment, intellectual disability, absent/limited speech, hearing impairment, ataxia and motor delay imply **high dependency and major impact on daily functioning**.

---

## 4. Genetic / Molecular Information

**Causal gene.** *YME1L1* (*YME1 like 1 ATPase*), `HGNC:12843`, NCBI Gene 10730, Ensembl ENSG00000136758, chromosome **10p12.1**; protein OMIM 607472, UniProt **Q96TA2** (ATP-dependent zinc metalloprotease YME1L1, "YMEL1_HUMAN"). Gene aliases: FTSH1, YME1L, MEG4, PAMP (presenilin-associated metalloprotease), and OPA11 ([NCBI Gene 10730](https://www.ncbi.nlm.nih.gov/gene/10730); [Qiagen GeneGlobe](https://geneglobe.qiagen.com/bw/knowledge/gene/ENSG00000136758)).

**Pathogenic variant (index family).**
- cDNA **c.616C>T**, protein **p.Arg149Trp (p.R149W)** — a **missense** variant (PMID 27495975).
- **Zygosity:** homozygous, in 4 siblings of a consanguineous family; parents presumed heterozygous carriers.
- **Location/consequence:** the residue lies in a **conserved region of the mitochondrial presequence (mitochondrial targeting sequence)** of YME1L1; the change impairs normal presequence cleavage (functional consequence = effective **loss of function** of the mature protein via precursor instability — see §6).
- **Discovery method:** whole-exome sequencing combined with autozygosity/homozygosity mapping in the consanguineous pedigree.
- **ACMG/AMP classification:** not explicitly reported in a 2015-ACMG framework in the source; the variant is the sole reported pathogenic allele. ClinVar-level curation was not retrieved in this session.
- **Population allele frequency:** a specific gnomAD frequency for c.616C>T was **not retrieved** this session; the variant is consistent with an extremely rare/private allele.
- **Origin:** **germline**, recessive (not somatic). No somatic/cancer (COSMIC) role is relevant to this disease.

**Functional consequence class.** Loss of function (the mutant precursor is degraded, so mature i-AAA protease activity is lost). No gain-of-function or dominant-negative mechanism is implicated for OPA11.

**Modifier genes.** None established in patients. Model work identifies **OMA1** (the stress-activated inner-membrane protease) as a key epistatic partner — *Oma1* deletion changes mitochondrial morphology outcomes in *Yme1l*-null tissues (PMID 30389680; PMID 26785494) — but OMA1 is a mechanistic partner rather than a validated human modifier.

**Epigenetic information.** None reported for OPA11 (no DNA-methylation/histone studies retrieved).

**Chromosomal abnormalities.** None; OPA11 is caused by a point mutation, not aneuploidy/CNV/translocation.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation / pollution:** none implicated. OPA11 is monogenic.
- **Lifestyle factors:** none established. (As above, high-fat diet is protective only in a mouse cardiac model, PMID 26785494, and has no demonstrated human relevance.)
- **Infectious agents:** not applicable; OPA11 is not infectious and has no reported infectious trigger.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Homozygous YME1L1 c.616C>T (p.R149W)** introduces an amino-acid change in the **conserved mitochondrial presequence** of the YME1L1 precursor protein. *(demonstrated — genetics + biochemistry, PMID 27495975)*
2. This **leads to** failure/inhibition of cleavage of the YME1L1 precursor by the **mitochondrial processing peptidase (MPP)**. Per the authors, the mutation "*inhibits cleavage of YME1L1 by the mitochondrial processing peptidase*." *(demonstrated)*
3. The unprocessed precursor **results in** rapid degradation of the YME1L1 precursor protein ("*culminates in the rapid degradation of YME1L1 precursor protein*"), so **mature, functional i-AAA protease is lost** from the inner mitochondrial membrane. *(demonstrated)*
4. Loss of i-AAA protease activity **leads to** two coupled downstream effects:
   - **4a.** Abnormal **OPA1 processing** — YME1L1 normally performs constitutive cleavage of the dynamin-family GTPase OPA1 at site **S2**; its loss disturbs the balance of long/short OPA1 isoforms. *(demonstrated in patient cells; mechanism corroborated by basic studies, e.g. [JCB 2014, Anand et al.](https://rupress.org/jcb/article-split/204/6/919/37849/); OPA1-processing/Yme1L work PMID 17709429)*
   - **4b.** Impaired **mitochondrial proteostasis** (loss of i-AAA quality-control proteolysis of IMM proteins). *(mechanistically inferred from YME1L function; emphasized in mouse model PMID 30389680)*
5. Altered OPA1 processing **results in** **mitochondrial network fragmentation** and a **cell-proliferation defect**, shown directly in patient-derived cells: "*Impaired YME1L1 function causes a proliferation defect and mitochondrial network fragmentation due to abnormal processing of OPA1.*" *(demonstrated)*
6. Fragmentation + proteostatic stress → **mitochondrial dysfunction** (bioenergetic/OXPHOS impairment), reflected clinically in **elevated lactate and lactate/pyruvate ratio** in blood/CSF. *(demonstrated biochemically in patients)*
7. In high-energy / vulnerable tissues — **retinal ganglion cells / optic nerve, CNS white matter, cerebellum, cerebral cortex, auditory system** — this energy/proteostasis failure **leads to** neuronal/axonal dysfunction and degeneration, producing **optic atrophy, leukoencephalopathy, cerebellar signs/ataxia, developmental delay/intellectual disability, hearing impairment, and brain atrophy.** *(clinical correlation; tissue-selective vulnerability supported by the neuronal mouse model PMID 30389680, which attributes axon degeneration to impaired proteostasis rather than fragmentation per se)*

**Branch point / mechanistic debate:** whether the neurological damage is driven primarily by **(a)** OPA1-dependent mitochondrial **fragmentation** or **(b)** loss of **proteostatic quality control** is unresolved. The Sprenger et al. mouse data favor proteostasis: deleting *Oma1* restored tubular mitochondria but **worsened** spinal axonopathy, i.e. correcting fragmentation did not rescue neurodegeneration (PMID 30389680). A secondary aggregator also proposes a fragmentation route via increased Drp1 recruitment; this is lower-quality evidence.

**Checklist detail:**
- **Molecular pathways:** mitochondrial IMM proteostasis / AAA-protease quality control; **OPA1 proteolytic processing** regulating mitochondrial fusion–fission dynamics (YME1L + OMA1 "two-protease rheostat"). KEGG/Reactome mitochondrial dynamics pathways apply (specific pathway IDs not retrieved).
- **Cellular processes:** mitochondrial fusion/fission balance, cristae morphology maintenance, Complex I respiration, apoptosis regulation (YME1L has antiapoptotic function), cell proliferation. Suggested GO process labels: "proteolysis," "mitochondrial fusion," "mitochondrion organization," "cristae formation" (GO IDs not retrieved this session — flagged).
- **Protein dysfunction:** loss of a membrane-embedded **ATP-dependent zinc metalloprotease** (AAA ATPase domain N-terminal; peptidase **M41** domain C-terminal, MEROPS M41.026, peptidase unit ~547–773; [UniProt Q96TA2](https://www.ebi.ac.uk/merops/cgi-bin/pepsum?id=M41.026)). Mechanism = **loss of function via precursor degradation** (not misfolding/aggregation of mature protein).
- **Metabolic changes:** impaired oxidative phosphorylation → lactic acidosis (elevated lactate, raised lactate/pyruvate ratio).
- **Immune involvement:** none (not an immunologic disease).
- **Tissue-damage mechanism:** bioenergetic failure and proteostatic stress in neurons/glia → white-matter (myelination) failure and axonal/neuronal degeneration; retinal ganglion cell axon loss → optic atrophy.
- **Subcellular compartment:** **mitochondrion, inner membrane** (and intermembrane space–facing catalytic domain). Suggested GO cellular-component "mitochondrial inner membrane" (ID not retrieved).
- **Molecular profiling (omics):** transcriptomics/proteomics/metabolomics/lipidomics signatures specific to OPA11 patients were **not reported**; mechanistic readouts were OPA1 isoform western blots and mitochondrial-morphology imaging in patient fibroblasts/cell models.

**Suggested CL cell type:** retinal ganglion cell (CL ID not retrieved); **UBERON:** optic nerve, cerebral white matter, cerebellum (UBERON IDs not retrieved this session — flagged rather than guessed).

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** **eye / optic nerve** (optic atrophy, optic nerve hypoplasia) and **central nervous system / brain** (white matter, cerebellum, cerebrum). **Secondary/associated:** auditory system (hearing loss); possible systemic (short stature, splenomegaly in individual cases).
- **Body systems:** **nervous system** (central, visual, auditory) is dominant; mitochondrial/metabolic system broadly.
- **Tissue / cell level:** **nervous tissue** — **retinal ganglion cells/their axons** (optic nerve), **CNS white-matter / myelinating oligodendrocyte territory** (leukoencephalopathy, delayed myelination), **cerebellar neurons** (hypoplasia, ataxia/dysmetria), **spinal proprioceptive axons** (from the mouse model, PMID 30389680).
  - Suggested Cell Ontology: retinal ganglion cell; oligodendrocyte; cerebellar neuron (CL IDs not retrieved).
- **Subcellular level:** **mitochondrion — inner mitochondrial membrane / intermembrane space** (site of YME1L i-AAA protease). Suggested GO-CC "mitochondrial inner membrane," "mitochondrial intermembrane space" (IDs not retrieved).
- **Localization / laterality:** optic atrophy and most CNS findings are **bilateral**. Suggested UBERON terms: optic nerve, white matter of brain, cerebellum (IDs not retrieved; not guessed).

---

## 8. Temporal Development

- **Onset:** **infantile / early childhood**; developmental delay evident in infancy, optic atrophy by ~age 5. Onset pattern is **insidious/chronic** rather than acute.
- **Progression / course:** **chronic, lifelong**; features (leukoencephalopathy in all, brain atrophy in some) and the mitochondrial nature suggest a **slowly progressive / neurodegenerative** course, but formal staging and progression-rate data do **not exist** (single family, cross-sectional ages ~5–16). No defined early/intermediate/advanced stages.
- **Disease course pattern:** progressive/stable-impairment with developmental involvement; not episodic or relapsing-remitting.
- **Remission:** none reported; no spontaneous or treatment-induced remission.
- **Critical periods:** infancy/early childhood is the period of symptomatic emergence; optic nerve hypoplasia hints at a prenatal/developmental component. No intervention window is established.

---

## 9. Inheritance and Population

- **Epidemiology — prevalence/incidence:** **Not established.** No prevalence or incidence figures exist; the disorder is known from **one family (4 affected individuals)** worldwide (PMID 27495975). Treat as **ultra-rare**; no ORPHA prevalence class retrieved.
- **Inheritance pattern:** **autosomal recessive** (homozygous or compound heterozygous YME1L1; [DOID:0111436](https://disease-ontology.org/term/DOID:0111436), OMIM 617302).
- **Penetrance / expressivity:** all four homozygous siblings were affected (suggesting high penetrance within the family), but with limited data penetrance and expressivity cannot be formally characterized; intrafamilial variability was seen (e.g., brain atrophy and cerebellar hypoplasia in a subset).
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** none reported.
- **Founder effect / consanguinity:** the reported family was **consanguineous (Saudi Arabian)**; consanguinity is the classic setting for this recessive disease. No founder allele established in a population.
- **Carrier frequency:** unknown/not retrieved (gnomAD-specific carrier data for the pathogenic allele not retrieved).
- **Population demographics / geographic distribution:** only the single Middle Eastern (Saudi) family is reported; no established ethnic predilection beyond the expectation that consanguineous populations are more likely to manifest recessive disease.
- **Sex ratio:** not determinable from the data (autosomal, so expected ~1:1).
- **Age distribution:** affected individuals reported as children/adolescents (~5–16 years).

---

## 10. Diagnostics

**Diagnostic approach.** Diagnosis rests on (a) the **clinical/mitochondrial phenotype** (infantile developmental delay + optic atrophy + leukoencephalopathy + elevated lactate) and (b) **molecular confirmation of biallelic YME1L1 variants**.

- **Laboratory tests / biomarkers:** **elevated blood and CSF lactate and lactate/pyruvate ratio** (supportive mitochondrial markers; PMID 27495975). No specific OPA11 biomarker exists. Suggested LOINC "Lactate" (ID not retrieved).
- **Imaging:** **Brain MRI** is key — shows **leukoencephalopathy** (all patients), **delayed myelination**, **cerebellar hypoplasia** (subset), and **brain atrophy** (subset). Ophthalmic imaging/exam shows **optic disc pallor/atrophy** and **optic nerve hypoplasia**.
- **Ophthalmology / electrophysiology:** fundoscopy (pale disc), visual acuity/refraction (myopia common); OCT/visual-evoked potentials would be expected to document optic nerve involvement (not detailed in the source).
- **Audiology:** hearing assessment (hearing impairment present).
- **Biopsy/histopathology:** no disease-specific muscle/pathology criterion reported; patient **fibroblasts** were used for functional confirmation (OPA1-processing defect, fragmented mitochondrial network).
- **Genetic testing:** **WES/WGS** is the diagnostic modality that identified the gene (WES + homozygosity mapping). Options include **whole-exome sequencing**, **whole-genome sequencing**, **mitochondrial-disease / optic-atrophy / optic-neuropathy gene panels** (YME1L1 is included on optic-neuropathy panels, e.g. Genomics England [PanelApp panel 186](https://panelapp.genomicsengland.co.uk/panels/186/gene/YME1L1/)), and **single-gene / targeted-variant testing** once a familial variant is known. Chromosomal microarray, karyotype, FISH, mtDNA testing, and repeat-expansion testing are **not** the primary route (the cause is a nuclear point mutation, not a CNV/mtDNA/repeat lesion).
- **Omics-based diagnostics:** functional validation via OPA1-processing western blot / mitochondrial-morphology imaging in patient cells can support variant interpretation (research-level, PMID 27495975). No routine metabolomic/epigenomic diagnostic exists.
- **Clinical criteria:** no formal society diagnostic criteria exist for this ultra-rare disorder.
- **Differential diagnosis:** other inherited/mitochondrial optic atrophies and leukoencephalopathies — dominant optic atrophy (*OPA1*), Leber hereditary optic neuropathy (mtDNA), Behr syndrome, Leigh syndrome and other mitochondrial encephalopathies, and other causes of early leukoencephalopathy with optic atrophy. Distinguishing features: autosomal recessive inheritance, biallelic YME1L1, combination of optic atrophy + leukoencephalopathy + lactate elevation + developmental delay.
- **Screening:** no population or newborn screening. **Cascade/carrier testing** of relatives for a known familial YME1L1 variant is the relevant approach; **preconception/prenatal testing** possible in known-variant families.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** **Not established.** Reported patients were alive as children/adolescents (~5–16 y); no survival, mortality rate, or life-expectancy data exist. Given the severe multisystem mitochondrial phenotype, significant morbidity is expected, but quantitative prognosis cannot be stated from one family.
- **Morbidity / disability:** **high** — combined visual impairment (optic atrophy), intellectual disability, limited/absent speech, hearing impairment, ataxia, and motor delay imply substantial lifelong disability and care dependence.
- **Quality-of-life measures:** none formally applied to this disease.
- **Complications / disease course:** progressive neurological and visual impairment; seizures in some; potential for feeding/constipation issues noted at individual-patient level. 
- **Recovery potential:** none — no disease-modifying treatment exists; optic atrophy and neurodevelopmental deficits are not expected to be reversible.
- **Prognostic factors / biomarkers:** none validated. (Lactate elevation reflects mitochondrial dysfunction but has no validated prognostic role here.)

---

## 12. Treatment

- **Disease-specific / curative therapy:** **None.** Multiple sources state explicitly that **no treatment has been reported** for OPA11 ([Arizona Hereditary Ocular Diseases summary via search](https://disorders.eyes.arizona.edu/disorders/optic-atrophy-11); search summaries of MedGen/eLife). There is **no approved pharmacotherapy, gene therapy, cell therapy, RNA therapy, targeted therapy, or immunotherapy** for this disorder.
- **Pharmacogenomics:** not applicable/none reported.
- **Advanced therapeutics (experimental):** none in clinical trials specific to OPA11 (no NCT identifiers retrieved). The mechanism (recessive loss of function of a nuclear-encoded mitochondrial protein) is in principle a **gene-replacement candidate**, but no such program was found.
- **Surgical/interventional:** none disease-specific.
- **Supportive / rehabilitative care (the mainstay):** symptomatic and multidisciplinary — **low-vision support/visual rehabilitation**, **hearing aids/audiologic support**, **developmental/early-intervention, physical, occupational and speech therapy**, **seizure management** where present, and general mitochondrial-disease supportive care. These are inferred from the phenotype and standard practice (no OPA11-specific protocol published).
- **Treatment outcomes / adverse events / algorithms / personalized medicine:** not defined for this disease.

Suggested NCIT intervention labels (IDs not retrieved this session): "Supportive Care," "Physical Therapy," "Occupational Therapy," "Low Vision Rehabilitation" — flagged as label suggestions, not verified CURIEs.

---

## 13. Prevention

- **Primary prevention:** no behavioral/environmental prevention (monogenic disease). The main primary-prevention tools are **genetic counseling** and **reproductive options** for consanguineous/carrier families — carrier testing, prenatal diagnosis, and preimplantation genetic testing for a known familial YME1L1 variant.
- **Secondary prevention / early detection:** **cascade genetic testing** of at-risk relatives; early ophthalmologic, audiologic and developmental assessment in known-variant families to enable early supportive intervention. No population or newborn screening exists.
- **Tertiary prevention:** management of complications (vision/hearing aids, developmental therapies, seizure control) to limit disability.
- **Immunization / infectious prophylaxis / public-health/environmental interventions:** not applicable.
- **Counseling:** **genetic counseling** is central — recurrence risk of **25%** for offspring of two carriers (autosomal recessive), with emphasis on consanguinity. 

---

## 14. Other Species / Natural Disease

- **Orthologous gene / taxonomy:** *YME1L1* is conserved; the mouse ortholog is *Yme1l1* (MGI:1351651, [informatics.jax.org/marker/MGI:1351651](https://www.informatics.jax.org/marker/MGI:1351651)). It is the metazoan counterpart of **yeast *YME1*** (the founding "Yeast Mitochondrial Escape 1" i-AAA protease), reflecting deep evolutionary conservation of the i-AAA protease mechanism ([Qiagen GeneGlobe](https://geneglobe.qiagen.com/bw/knowledge/gene/ENSG00000136758)). (NCBITaxon CURIEs for human/mouse are standard but were not independently looked up this session, so are not asserted as CURIEs here.)
- **Naturally occurring disease in other species:** none specifically retrieved (no OMIA entry retrieved for a natural YME1L1 disease in companion animals/wildlife). The animal evidence is **engineered models**, not natural disease.
- **Comparative biology / evolutionary conservation:** the OPA1-processing and mitochondrial-proteostasis functions of the i-AAA protease are conserved from yeast (*Yme1p*) to mammals; tissue-selective phenotypes (heart vs nervous system) emerge in mammalian conditional models (PMID 26785494; PMID 30389680).
- **Zoonotic / cross-species transmission:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

**Mouse (*Mus musculus*, *Yme1l1*/*Yme1l*)** is the principal model system; no fly/worm/fish/yeast *disease* model of OPA11 per se was retrieved, though yeast *yme1* established the protease's biology.

- **Cardiac conditional knockout (Wai et al., *Science* 2015, PMID 26785494):** cardiomyocyte-specific *Yme1l* deletion triggers **OMA1 activation → accelerated OPA1 cleavage → mitochondrial fragmentation → dilated cardiomyopathy and heart failure.** Notably, **high-fat diet or concurrent skeletal-muscle *Yme1l* deletion restored cardiac metabolism and preserved heart function without reversing fragmentation**, dissociating fragmentation from the metabolic failure. Demonstrates a tissue-specific (cardiac) consequence not prominent in the human patients.
- **Nervous-system conditional knockout (Sprenger et al., *EMBO Mol Med* 2019;11(1):e9288, PMID 30389680):** neuron-specific loss of YME1L causes **ocular dysfunction with microphthalmia and cataracts** and **locomotor deficits from degeneration of spinal proprioceptive axons.** Mitochondrial fragmentation occurred throughout the nervous system **but did not track with degeneration**; deleting *Oma1* restored tubular mitochondria yet **worsened** axonopathy — supporting **impaired mitochondrial proteostasis (not fragmentation) as the driver** of the neurological phenotype. This is the model most relevant to the human neuro-ophthalmic disease.
- **Cellular models:** **patient-derived fibroblasts** (and cell lines) showing the OPA1-processing defect, mitochondrial network fragmentation, and proliferation defect (PMID 27495975) — the direct in vitro model of the human variant.

**Model types available:** conditional/tissue-specific knockouts (cardiac, nervous system); patient fibroblasts; cell-based OPA1-processing assays. Humanized/knock-in p.R149W animal models were **not** retrieved.

**Phenotype recapitulation:** models reproduce the **core molecular lesion** (loss of i-AAA protease → OPA1 mis-processing → fragmentation/proteostatic stress) and **ocular dysfunction**, and the neuronal model recapitulates **neurodegeneration**. **Limitations:** the mouse phenotypes are tissue-restricted conditionals (not the whole-body recessive hypomorph of patients), the cardiac phenotype is not prominent in reported patients, and none fully reproduce the human **optic atrophy + leukoencephalopathy + intellectual disability** constellation together.

**Resources:** MGI (`MGI:1351651`) for the mouse gene/alleles; model details in PMID 26785494 and PMID 30389680.

---

## Key References (retrieved this session)

1. **Hartmann B, Wai T, Hu H, et al.** Homozygous YME1L1 mutation causes mitochondriopathy with optic atrophy and mitochondrial network fragmentation. *eLife.* 2016 Aug 6;5:e16078. **PMID 27495975**, PMCID PMC4991934, DOI 10.7554/eLife.16078. — *Defining clinical + mechanistic paper (index family; c.616C>T/p.R149W).* [eLife](https://elifesciences.org/articles/16078) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/27495975/)
2. **Sprenger HG, Wani G, Hesseling A, et al.** Loss of the mitochondrial i-AAA protease YME1L leads to ocular dysfunction and spinal axonopathy. *EMBO Mol Med.* 2019 Jan;11(1):e9288. **PMID 30389680**, PMCID PMC6328943. — *Neuronal mouse model; proteostasis vs fragmentation.* [PubMed](https://pubmed.ncbi.nlm.nih.gov/30389680/)
3. **Wai T, García-Prieto J, Baker MJ, et al.** Imbalanced OPA1 processing and mitochondrial fragmentation cause heart failure in mice. *Science.* 2015 (cardiac *Yme1l* model). **PMID 26785494**. [PubMed](https://pubmed.ncbi.nlm.nih.gov/26785494/)
4. **OPA1 processing controls mitochondrial fusion and is regulated by mRNA splicing, membrane potential, and Yme1L.** *J Cell Biol.* 2007. **PMID 17709429**. [PubMed](https://pubmed.ncbi.nlm.nih.gov/17709429/)
5. **Anand R, Wai T, Baker MJ, et al.** The i-AAA protease YME1L and OMA1 cleave OPA1 to balance mitochondrial fusion and fission. *J Cell Biol.* 2014;204(6):919. (PMID not independently retrieved this session) [JCB](https://rupress.org/jcb/article-split/204/6/919/37849/)
6. Reference/ontology resources: [NCBI MedGen C4310628](https://www.ncbi.nlm.nih.gov/medgen/C4310628); [Disease Ontology DOID:0111436](https://disease-ontology.org/term/DOID:0111436); [NCBI Gene 10730](https://www.ncbi.nlm.nih.gov/gene/10730); [UniProt/MEROPS M41.026](https://www.ebi.ac.uk/merops/cgi-bin/pepsum?id=M41.026); [Genomics England PanelApp 186](https://panelapp.genomicsengland.co.uk/panels/186/gene/YME1L1/); [NORD/GARD MONDO entry](https://rarediseases.org/mondo-disease/optic-atrophy-11/).

---

### Data-gap summary (honesty flags)
- **Epidemiology, survival, QoL, natural history, treatment-outcome, pharmacogenomics, omics-profiling, and formal diagnostic-criteria data do not exist** for OPA11 — it is a single-family disease with low-rated gene–disease evidence.
- **Ontology CURIEs** were asserted only where retrieved (MONDO, OMIM, DOID, HGNC, NCBI Gene, Ensembl, UniProt, MedGen, MGI, HP:0000648, HP:0001249, and tentatively HP:0002352). **GO, CL, UBERON, CHEBI, and NCIT numeric IDs were not retrieved in this session** and are given only as suggested term labels, per the instruction not to guess identifiers.
- Verbatim journal abstracts could not be quoted in full (access/copyright limits); mechanism and clinical quotations shown are from OMIM/MedGen summaries and indexed search abstracts as cited.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.7554/eLife.16078` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 3 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617302` (2 mentions)
- `DOID:0111436` (9 mentions)
- `OMIM:607472` (1 mention)
- `MGI:1351651` (5 mentions)

4 of 9 terms resolved to a current term; the rest could not be looked up either way.