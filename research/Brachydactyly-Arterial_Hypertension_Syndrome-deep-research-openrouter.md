---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T15:23:54.758335'
end_time: '2026-12-15T15:27:11.363340'
duration_seconds: 196.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Brachydactyly-Arterial Hypertension Syndrome
  mondo_id: MONDO:0007211
  category: Mendelian
  causal_genes: PDE3A
  omim_id: OMIM:112410
  synonyms: Bilginturan brachydactyly; Bilginturan syndrome; brachydactyly type E,
    with short stature and hypertension
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797366235-9eFZcgfudI9SkoAZQF7H
run_metadata:
  web_search: true
  upstream_provider: PrimaLabs
  usage:
    prompt_tokens: 9786
    completion_tokens: 21071
    total_tokens: 30857
    cost: 0.17973016
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.17273016
      upstream_inference_prompt_cost: 0.00205506
      upstream_inference_completions_cost: 0.1706751
    completion_tokens_details:
      reasoning_tokens: 11890
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 3
  verified: 3
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 3
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 3
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - ORPHA:1276
  - DO:0111247
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Brachydactyly-Arterial Hypertension Syndrome
- **MONDO ID:** MONDO:0007211 (if available)
- **Causal gene(s):** PDE3A
- **OMIM:** OMIM:112410
- **Synonyms:** Bilginturan brachydactyly; Bilginturan syndrome; brachydactyly type E, with short stature and hypertension
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Brachydactyly-Arterial Hypertension Syndrome** covering all of the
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

# Brachydactyly–Arterial Hypertension Syndrome: Disease Characteristics Research Report

**Brachydactyly–arterial hypertension syndrome**, also called hypertension and brachydactyly syndrome (HTNB) or Bilginturan syndrome, is an extremely rare autosomal-dominant disorder caused by **heterozygous germline variants in *PDE3A***, encoding phosphodiesterase 3A. Its defining combination is brachydactyly type E and severe, salt-independent but age-dependent hypertension; short stature is characteristic, and untreated historical kindreds experienced fatal stroke before age 50. The established molecular mechanism is **gain of PDE3A function**, with increased protein kinase A–mediated phosphorylation, increased cAMP-hydrolytic activity, enhanced cell proliferation, diminished phosphorylated VASP, and dysregulated parathyroid hormone–related protein (PTHrP). The causal gene is therefore ***PDE3A***, not *PTHLH* or *VASP*, whose products are downstream experimental findings. [omim.org](https://www.omim.org/entry/112410) [nature.com](https://www.nature.com/articles/ng.3302)

The principal molecular evidence comes from six unrelated families and in-vitro studies of mesenchymal stem cell–derived vascular smooth muscle cells and chondrocytes reported by Maass and colleagues in 2015. A 2018 mother–daughter report added a de novo three-base-pair *PDE3A* deletion and documented medically responsive hypertension. Thus, much of the evidence is family- or patient-level rather than derived from large cohorts, electronic health records, clinical trials, or population registries. No disease-specific 2023–2024 clinical trial, natural-history cohort, or approved targeted treatment was identified in the supplied search results.

> **Ontology note:** To avoid guessing, CURIEs below are restricted to identifiers explicitly present in the supplied records. Where a suitable ontology label can be suggested but its identifier was not verified, only the label is given.

---

## 1. Disease Information

### Overview

HTNB is a Mendelian disorder combining:

- **Brachydactyly type E**, with shortening of metacarpals, metatarsals, and/or phalanges;
- **Severe hypertension**, often beginning in childhood and increasing with age;
- **Short stature**, with low birth weight relative to unaffected family members, stocky build, and round face also described;
- Research findings of **increased fibroblast growth rate**, **neurovascular contact at the rostral ventrolateral medulla**, and **altered baroreflex blood-pressure regulation**; and
- A major risk of **premature stroke when hypertension remains untreated**.

The hypertension is described as **salt-independent**, meaning that the Mendelian phenotype does not require salt sensitivity or excessive salt exposure. This should not be interpreted as proof that dietary sodium or conventional cardiovascular risk factors can never influence an individual’s blood pressure. [omim.org](https://www.omim.org/entry/112410) [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/967/brachydactyly-arterial-hypertension-syndrome)

The 2015 discovery paper summarizes the syndrome as follows:

> “The syndrome features brachydactyly type E (BDE), severe salt-independent but age-dependent hypertension, an increased fibroblast growth rate, neurovascular contact at the rostral-ventrolateral medulla, altered baroreflex blood pressure regulation and death from stroke before age 50 years when untreated.”  
> —Maass et al., *Nature Genetics*, published online 11 May 2015; PMID: **25961943**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/25961943/)

### Key identifiers and names

| Identifier or name | Value |
|---|---|
| Disease | Brachydactyly–arterial hypertension syndrome; hypertension and brachydactyly syndrome |
| MONDO | `MONDO:0007211 (hypertension and brachydactyly syndrome)` |
| OMIM phenotype | **#112410** |
| Causal gene | ***PDE3A*** |
| OMIM gene | **123805** |
| Chromosomal location | **12p12.2**; earlier linkage was reported across 12p12.2–p11.2 |
| Orphanet | **ORPHA:1276** |
| Disease Ontology identifier listed by OMIM | **DO:0111247** |
| SNOMED CT identifier listed by OMIM | **720568003** |
| GARD record | Brachydactyly-arterial hypertension syndrome, GARD disease 967 |
| Common synonyms | Bilginturan syndrome; Bilginturan brachydactyly; brachydactyly and arterial hypertension syndrome; brachydactyly type E with short stature and hypertension |
| ICD-10/ICD-11 and MeSH | No disease-specific identifiers were verified in the supplied sources; general hypertension or brachydactyly codes should not be represented as specific identifiers for HTNB |

### Evidence-source type

- **Aggregated disease-level resources:** OMIM and GARD provide consolidated phenotype, inheritance, and gene information.
- **Human family-level evidence:** The 2015 study included six unrelated families, segregation analysis, population-database comparison, and functional experiments.
- **Human case-level evidence:** The 2018 report concerned an affected mother and daughter.
- **Not represented:** Large EHR-derived cohorts, population prevalence studies, randomized treatment trials, or prospective natural-history studies.

---

## 2. Etiology

### Primary causal factor

The primary cause is a **heterozygous germline pathogenic variant in *PDE3A***. In the original Turkish family, whole-exome sequencing identified the missense variant **p.Thr445Asn (T445N)**, corresponding to OMIM allelic variant **123805.0001**. It segregated with disease and was absent, at the time of analysis, from 200 unrelated Caucasian controls, the 1000 Genomes Project, and the Exome Variant Server. Sequencing in five additional unrelated families identified five further missense variants, OMIM **123805.0002–123805.0006**. All six initial variants clustered in **exon 4**, and two involved the same codon. [omim.org](https://www.omim.org/entry/112410) [nature.com](https://www.nature.com/articles/ng.3302)

A subsequent report identified a **novel three-base-pair deletion** in a mother and daughter; the deletion arose **de novo in the mother**. The abstract does not provide complete HGVS cDNA/protein nomenclature, so no more precise variant name should be inferred from it. [pubmed.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/pubmed/30209282)

There is no established infectious, toxic, autoimmune, nutritional, or environmental cause of the syndrome.

### Genetic risk factors

1. **Pathogenic *PDE3A* variant:** The central disease-causing factor.
2. **Family history:** An affected heterozygous parent creates a 50% transmission probability for each pregnancy, apart from exceptional reproductive circumstances. A negative family history does not exclude disease because de novo occurrence is documented.
3. **Age-dependent expression:** Hypertension may not yet be severe in a young variant carrier. Absence of hypertension at one childhood assessment is therefore not equivalent to absence of the genetic disorder.
4. **No established modifier genes:** No replicated modifier locus, protective haplotype, or genotype-specific severity scale has been reported in the supplied evidence.

### Environmental and other risk factors

- **Age** is the clearest documented disease-expression factor: blood pressure rises with age.
- **Sex:** No reliable sex-specific penetrance or severity effect has been demonstrated.
- **Lifestyle and cardiovascular exposures:** Smoking, obesity, diabetes, dyslipidemia, physical inactivity, and other conventional risk factors could plausibly add to hypertensive or stroke risk, but they have not been shown to cause HTNB or to explain its Mendelian segregation.
- **Consanguinity:** Not a recognized requirement for this autosomal-dominant disorder.

### Protective factors

No genetic variant or environmental exposure is known to prevent development of the syndrome in a pathogenic-variant carrier. Early diagnosis and effective blood-pressure treatment are the most credible protective interventions against downstream cardiovascular complications, although quantitative stroke-risk reduction in HTNB has not been established.

### Gene–environment interactions

No formal gene–environment interaction study was identified. In particular:

- Salt independence is a defining experimental/clinical description, not evidence of immunity from all dietary effects.
- No occupational exposure, toxin, infection, medication, diet, or lifestyle factor has been demonstrated to determine whether a *PDE3A* variant carrier develops brachydactyly.
- Antihypertensive treatment can modify the blood-pressure phenotype, but treatment response should not be confused with modification of the underlying skeletal developmental mechanism.

---

## 3. Phenotypes

Exact frequencies are generally unavailable because the literature consists of a small number of families. “Hallmark” or “characteristic” below should therefore not be converted into a numerical percentage.

| Phenotype | Type and characteristics | Onset, severity, progression, and frequency | HPO mapping |
|---|---|---|---|
| **Brachydactyly type E** | Physical skeletal sign involving hands and feet; shortening may affect metacarpals, metatarsals, and phalanges | Developmental and persistent; a defining feature in the original families. Exact frequency and age at first recognition are not available | `HP:0005863 (Brachydactyly type E)` |
| **Shortened metacarpals and phalanges** | Clinical/radiographic physical manifestation | Present as part of the hand skeletal phenotype; no separate frequency reported | Suggested labels: “Short metacarpal” and “Short phalanx of hand”; identifiers not verified |
| **Thickened metacarpals and phalanges** | Radiographic skeletal sign | Reported by OMIM; frequency not quantified | Suggested labels require phenotype-specific review rather than assuming a generic bone-sclerosis term |
| **Shortened/thickened metatarsals and foot phalanges** | Clinical/radiographic skeletal sign | Feet are affected as well as hands; individual severity can vary | Suggested labels: “Short metatarsal” and relevant foot-phalanx terms; identifiers not verified |
| **Cone-shaped epiphyses** | Radiographic sign | Documented only **in some patients** | `HP:0010579 (Cone-shaped epiphyses)` |
| **Fusion of middle and distal phalanges of the fifth toes** | Structural skeletal anomaly | Documented only **in some patients** | Suggested label: fifth-toe phalangeal symphalangism; identifier not verified |
| **Severe hypertension** | Clinical sign | Often begins in childhood; severe, salt-independent, and age-dependent. Chronic and progressive without effective treatment | Suggested HPO label: “Hypertension”; identifier not verified |
| **Increasing blood pressure with age** | Longitudinal clinical feature | OMIM reports that by age 50 affected family members had an approximately **50 mmHg higher mean arterial pressure** than unaffected relatives. This is a family-level comparison, not an individual prediction | Suggested label: age-dependent/progressive hypertension; exact ontology representation requires review |
| **Short stature** | Growth/physical sign | Characteristic; evident during growth and persistent into adulthood. Exact frequency is unavailable | `HP:0004322 (Short stature)` |
| **Low birth weight relative to unaffected relatives** | Growth-history feature | Congenital/perinatal feature listed by GARD; no standardized birth-weight threshold or frequency supplied | Suggested HPO label: “Low birth weight” or “Small for gestational age,” but these are not interchangeable and should not be assigned without patient data |
| **Stocky build and round face** | Physical examination findings | Additional features summarized by GARD; frequency and diagnostic specificity unknown | Suggested labels: “Stocky build” and “Round face”; identifiers not verified |
| **Increased fibroblast growth rate** | Experimental cellular/laboratory abnormality | A research finding, not a validated clinical biomarker | No direct HPO assignment recommended |
| **Neurovascular contact at the rostral ventrolateral medulla** | Imaging/anatomical finding | Reported in the syndrome; prevalence, necessity for diagnosis, and causal significance are unresolved | No direct HPO identifier asserted |
| **Altered baroreflex blood-pressure regulation** | Functional physiological abnormality | Research finding; severity and frequency are not established | Suggested label: abnormal baroreflex regulation; identifier not verified |
| **Stroke** | Major downstream complication | Untreated historical families experienced stroke death before age 50. Stroke is not an invariant feature at birth or in every treated patient | Suggested HPO label: “Stroke”; identifier not verified |

### Symptoms, behavior, and laboratory findings

- There is **no established behavioral, psychiatric, cognitive, or neurodevelopmental phenotype** specific to HTNB in the supplied evidence.
- There is no routine diagnostic electrolyte, hormone, metabolite, or inflammatory-marker signature.
- Reduced phosphorylated VASP and dysregulated PTHrP are **mechanistic research findings**, not validated clinical laboratory tests.
- Hypertension may remain asymptomatic until severe; brachydactyly and short stature may be recognized before blood-pressure complications.

### Quality-of-life impact

No disease-specific EQ-5D, SF-36, PROMIS, or other quantitative quality-of-life study was identified. The best-supported long-term concern is morbidity from severe hypertension and stroke. Functional limitation from brachydactyly, psychosocial effects of short stature, and treatment burden are plausible individual concerns but have not been quantified and should not be presented as universal consequences.

---

## 4. Genetic and Molecular Information

### Causal gene and variants

| Feature | Current evidence |
|---|---|
| Gene | ***PDE3A***; OMIM **123805** |
| Protein | cGMP-inhibited phosphodiesterase 3A |
| Disease mechanism | Gain of function with increased cAMP-hydrolytic activity |
| Original disease allele | Heterozygous **p.Thr445Asn (T445N)**; OMIM **123805.0001** |
| Additional original alleles | Five missense variants, OMIM **123805.0002–123805.0006** |
| Variant distribution | All six original missense variants clustered in exon 4; two affected the same codon |
| Additional variant type | Three-base-pair deletion reported in 2018; de novo in the mother and transmitted to her daughter |
| Germline versus somatic | Familial and de novo **germline** disease; somatic mosaic or cancer-related causation is not established |
| Chromosomal mechanism | Point variants/small indel; no aneuploidy, translocation, or large copy-number mechanism demonstrated |

### Variant classification and population frequency

The 2015 paper described the six variants as disease-causing based on the combined phenotype, familial segregation, rarity, and functional evidence. The 2018 deletion was supported by the characteristic phenotype and de novo occurrence. However, **current ClinVar accession-level classifications and full ACMG/AMP evidence codes were not verified in the supplied sources**; they should not be invented.

For T445N specifically, absence from 200 controls, 1000 Genomes, and EVS supports rarity **at the time of the 2015 analysis**. It is not equivalent to a current assertion that the allele is absent from every release of gnomAD, TOPMed, or other population databases.

### Functional consequence

The disease is not explained by simple *PDE3A* haploinsufficiency. The primary study states:

> “The mutations increased protein kinase A–mediated PDE3A phosphorylation and resulted in gain of function, with increased cAMP-hydrolytic activity and enhanced cell proliferation.”  
> —Maass et al., 2015; PMID: **25961943**. [nature.com](https://www.nature.com/articles/ng.3302)

Associated experimental findings were diminished phosphorylated VASP and dysregulated PTHrP. Neither finding establishes *VASP* or *PTHLH* as an additional causal gene.

### Modifiers, epigenetics, and chromosomal abnormalities

- **Modifier genes:** None established.
- **Epigenetic mechanism:** No replicated DNA-methylation, histone-modification, or chromatin-accessibility mechanism has been demonstrated.
- **Genomic structural features:** Disease maps to 12p12.2, but this is not evidence for a recurrent deletion or other structural chromosome abnormality.
- **Anticipation:** No mechanism such as repeat expansion and no convincing evidence of genetic anticipation.
- **Germline mosaicism:** Not demonstrated. The documented de novo event alone does not prove parental or maternal mosaicism.

---

## 5. Environmental, Lifestyle, and Infectious Information

No environmental exposure or infectious agent is known to cause HTNB. There is no evidence for bacterial, viral, fungal, parasitic, toxic, radiation-related, or occupational causation.

Lifestyle measures appropriate for general cardiovascular health may be reasonable adjuncts, but:

1. They do not remove the underlying *PDE3A* variant.
2. They have not been shown to prevent brachydactyly or short stature.
3. They should not replace indicated antihypertensive treatment.
4. The description “salt-independent” argues against treating sodium restriction as the sole disease-modifying intervention.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **A heterozygous germline pathogenic variant in *PDE3A*** leads to an abnormally regulated PDE3A enzyme. The initial disease alleles were missense variants clustered in exon 4; a small deletion has subsequently been reported.

2. **The variant leads to increased protein kinase A–mediated PDE3A phosphorylation**, which results in **gain of function and increased cAMP-hydrolytic activity**. This was demonstrated experimentally, not merely inferred from the phenotype.

3. **Increased cAMP hydrolysis results in altered intracellular cyclic-nucleotide signaling.** Experimentally, this was accompanied by **reduced phosphorylated VASP**, **dysregulated PTHrP**, and **enhanced cell proliferation**. The findings support altered compartmental signaling; they do not establish a uniform reduction in total cAMP in every tissue.

4. **Vascular branch:** In mesenchymal stem cell–derived **vascular smooth muscle cells**, abnormal PDE3A signaling and enhanced proliferation lead to altered vascular-cell behavior. Maass and colleagues **suggested** that this contributes to a generalized increase in peripheral vascular resistance. The complete sequence from cellular proliferation to a specific human vascular-wall lesion and measured resistance was not directly demonstrated.

5. **Increased peripheral vascular resistance is proposed to result in severe systemic hypertension.** The clinical hypertension is severe, salt-independent, and age-dependent. Vascular resistance is therefore a strongly supported pathophysiological hypothesis, but not a fully quantified causal biomarker in patients.

6. **Skeletal branch:** In mesenchymal stem cell–derived **chondrocytes**, enhanced proliferation together with dysregulated PTHrP alters growth-plate–relevant signaling. This is proposed to result in abnormal endochondral skeletal development, producing brachydactyly type E, shortened tubular hand/foot bones, and short stature. The precise developmental sequence from the cellular observations to each radiographic feature remains partly inferred.

7. **Parallel/neuroregulatory branch:** Patients have also shown **neurovascular contact at the rostral ventrolateral medulla** and **altered baroreflex blood-pressure regulation**. These findings may influence or amplify hypertension, but their position in the causal chain is unresolved: the supplied evidence does not prove that mutant PDE3A directly creates the neurovascular contact or that baroreflex dysfunction is the primary initiating mechanism.

8. **Persistent, age-worsening hypertension leads to hypertensive vascular injury and premature cerebrovascular complications.** Stroke, including fatal stroke before age 50 in untreated historical kindreds, is the major described downstream clinical outcome. Detailed molecular steps from hypertension to an individual patient’s stroke were not specifically studied.

### Pathway and protein interpretation

- **Upstream initiating lesion:** Germline *PDE3A* variant.
- **Proximal biochemical defect:** Increased PKA-mediated PDE3A phosphorylation and cAMP-hydrolytic activity.
- **Intermediate signaling findings:** Reduced phosphorylated VASP and dysregulated PTHrP.
- **Cellular process:** Enhanced proliferation in experimentally derived vascular smooth muscle cells and chondrocytes; increased fibroblast growth has also been described clinically/experimentally.
- **Proposed tissue-level consequences:** Increased peripheral vascular resistance and abnormal skeletal growth.
- **Clinical endpoints:** Progressive hypertension, brachydactyly/short stature, and untreated stroke risk.

There is no evidence that protein misfolding, aggregation, dominant-negative interference, or loss of catalytic function explains the syndrome.

### Processes not established

- **Immune involvement:** No established autoimmune, immunodeficiency, or chronic inflammatory mechanism.
- **Systemic metabolic change:** Cyclic-nucleotide signaling is central, but no systemic energy-, lipid-, or amino-acid-metabolism signature has been demonstrated.
- **Tissue-destruction mechanism:** Hypertensive ischemic/hemorrhagic brain injury is clinically plausible and stroke is documented; disease-specific fibrosis, necrosis, oxidative-stress signatures, or renal histopathology were not established in the supplied evidence.
- **Epigenetic changes:** None demonstrated.
- **Transcriptomics, proteomics, metabolomics, lipidomics:** No disease-defining clinical signatures were identified.
- **Single-cell, spatial, multi-omics, or CRISPR-screen findings:** None identified for this syndrome in the supplied results.

### Suggested ontology labels for curation

Identifiers require verification before use:

- **GO biological-process labels:** cAMP catabolic process; regulation of cAMP-mediated signaling; vascular smooth muscle cell proliferation; chondrocyte proliferation; endochondral ossification; regulation of systemic arterial blood pressure; baroreflex.
- **GO molecular-function label:** 3′,5′-cyclic-AMP phosphodiesterase activity.
- **CL cell-type labels:** vascular smooth muscle cell; chondrocyte; fibroblast; mesenchymal stem cell as an experimental starting population.
- **Evidence distinction:** The vascular and skeletal experiments are **human-cell/in-vitro evidence**, whereas segregation, hypertension, skeletal findings, neurovascular contact, and stroke history are **human clinical/family evidence**.

---

## 7. Anatomical Structures Affected

### Organ and system level

| Level | Structures and interpretation |
|---|---|
| Primary cardiovascular involvement | Peripheral vasculature and vascular smooth muscle are implicated in blood-pressure dysregulation |
| Primary skeletal involvement | Hands and feet, particularly metacarpals, metatarsals, and phalanges; growth-plate/chondrocyte mechanisms are implicated |
| Growth | Generalized short stature, with low birth weight relative to unaffected relatives reported |
| Brainstem/neurovascular | Rostral ventrolateral medulla and adjacent neurovascular contact; baroreflex circuitry is functionally implicated |
| Secondary brain involvement | Stroke is the principal documented severe complication of untreated hypertension |
| Possible general hypertensive complications | Cardiac, renal, retinal, and other target-organ injury are clinically relevant to severe hypertension but were not established as syndrome-specific phenotypes in the supplied evidence |

Suggested **UBERON labels**, without unverified identifiers, include metacarpal bone, metatarsal bone, phalanx, growth plate, vascular smooth muscle, rostral ventrolateral medulla, brain, and systemic arterial vasculature.

### Tissue, cell, and subcellular levels

- **Tissues:** Vascular smooth muscle and developing cartilage/bone are the best-supported disease-relevant tissues.
- **Cells:** Vascular smooth muscle cells and chondrocytes were experimentally investigated; fibroblasts showed altered growth.
- **Subcellular mechanism:** Intracellular cyclic-nucleotide signaling and PDE3A phosphorylation are central. A disease-specific mitochondrial, lysosomal, nuclear, or endoplasmic-reticulum pathology has not been shown, and no GO cellular-component identifier is asserted.

The skeletal phenotype affects both hands and feet in the syndrome descriptions. Exact bilateral symmetry, lateralization, and side-to-side severity frequencies have not been quantified.

---

## 8. Temporal Development

### Onset

- **Skeletal phenotype:** Developmental and potentially recognizable early in life; precise congenital-versus-childhood recognition rates are unavailable.
- **Low birth weight:** Present at birth when documented.
- **Hypertension:** Often begins in **childhood**, with an insidious/chronic rather than acute onset.
- **Stroke:** A later complication, not a defining childhood feature.

### Progression and course

HTNB is a **lifelong genetic disorder**. The skeletal differences persist after growth, whereas hypertension is notably **age-dependent and progressive**. There are no validated HTNB-specific early/intermediate/advanced stages.

The most useful temporal distinction is:

1. **Early developmental phase:** Brachydactyly and growth differences; hypertension may be absent, mild, or unrecognized.
2. **Progressive hypertensive phase:** Blood pressure rises during childhood and adulthood.
3. **Complicated phase if inadequately treated:** Severe hypertensive vascular disease and premature stroke.

No spontaneous remission of the genetic disorder or skeletal phenotype is expected. Blood pressure can improve with treatment, but the 2018 case report does not establish long-term remission or a universal treatment response. Early childhood and the period immediately after diagnosis in an at-risk family are important opportunities for detection and prevention of complications.

---

## 9. Inheritance and Population Characteristics

### Inheritance, penetrance, and expressivity

- **Inheritance:** `HP:0000006 (Autosomal dominant inheritance)`.
- **Transmission:** A heterozygous affected individual generally has a 50% chance of transmitting the variant in each pregnancy.
- **De novo disease:** Documented in the mother reported in 2018.
- **Penetrance:** Familial segregation supports strong pathogenicity, but an exact penetrance estimate cannot be calculated from the available families. Hypertension is age-dependent, so penetrance must be assessed separately from early skeletal manifestations.
- **Expressivity:** Variable for some skeletal findings—cone-shaped epiphyses and fifth-toe phalangeal fusion occur only in some patients—and for clinical severity/treatment course.
- **Anticipation:** Not established.
- **Founder effect:** Not established. The original Turkish kindred is historically important but does not demonstrate population restriction.

### Epidemiology

No defensible numerical prevalence, incidence, carrier frequency, or sex ratio is available. The disorder is known from a very small number of published families and cases; absence of a prevalence estimate should not be replaced by a guessed “per million” value.

The original Turkish family and additional unrelated families demonstrate that the syndrome is not confined to one pedigree. Current evidence is insufficient to determine:

- Ethnic or geographic enrichment;
- Variant-specific geographic distributions;
- Male-to-female ratio;
- Population allele frequencies;
- Whether consanguinity influences occurrence; or
- The total number of living affected individuals.

---

## 10. Diagnostics

### Clinical recognition

The most suggestive presentation is:

1. Brachydactyly type E, often with short stature;
2. Childhood-onset or otherwise unexplained severe hypertension; and/or
3. Autosomal-dominant family history of similar skeletal findings, early hypertension, or premature stroke.

No formal society-endorsed HTNB-specific diagnostic criteria were identified. Diagnosis is strongest when the compatible phenotype is combined with a heterozygous pathogenic/likely pathogenic *PDE3A* variant interpreted using current ACMG/AMP standards.

### Clinical tests

- **Blood pressure:** Repeated standardized measurements; ambulatory or home monitoring can help confirm persistent hypertension and assess treatment, although no HTNB-specific validation study was identified.
- **Hand and foot radiographs:** Evaluate metacarpal, metatarsal, and phalangeal shortening/thickening, cone-shaped epiphyses, and fifth-toe fusion.
- **Growth assessment:** Height, growth trajectory, and birth-weight history, preferably compared with family context.
- **General hypertension evaluation:** Renal function, urinalysis, electrolytes, cardiovascular assessment, and other testing as clinically indicated to evaluate alternative causes and target-organ damage. None is a specific HTNB biomarker.
- **Brain/posterior-fossa MRI:** May demonstrate neurovascular contact in selected cases but is not established as a required diagnostic test.
- **Baroreflex testing:** Research/specialist physiological assessment, not routine diagnosis.
- **Biopsy and pathology:** No diagnostic biopsy or histopathological signature is established.

Reduced phosphorylated VASP, PTHrP dysregulation, increased fibroblast growth, and PDE3A enzymatic measurements remain research findings rather than validated clinical biomarkers.

### Genetic testing strategy

1. **Single-gene *PDE3A* sequencing** is the most direct test when the clinical combination is characteristic. The test should reliably detect small variants and small insertions/deletions, not merely large copy-number changes.
2. **A monogenic-hypertension or skeletal-dysplasia gene panel including *PDE3A*** may be appropriate when the presentation is incomplete or the differential diagnosis is broad.
3. **Whole-exome sequencing** has proven discovery utility: it identified T445N in the original Turkish family. It remains useful in unresolved or atypical cases, but no comparative diagnostic-yield estimate is available.
4. **Whole-genome sequencing** could be considered in a research or unresolved-diagnosis setting, but added routine yield over sequencing/panel testing has not been demonstrated.
5. **Chromosomal microarray, karyotyping, FISH, mitochondrial testing, and repeat-expansion testing** are not expected to diagnose typical HTNB because it is caused by small *PDE3A* variants. They may be useful only when another disorder is suspected.
6. **Segregation testing** in affected and unaffected relatives and confirmation of de novo status, where relevant, can strengthen variant interpretation.

RNA sequencing, proteomics, metabolomics, epigenomics, and liquid biopsy have no established clinical diagnostic role.

### Differential diagnosis

- **Other monogenic hypertension disorders:** Consider when hypertension dominates, but these generally do not explain brachydactyly type E and short stature.
- **Non-Mendelian primary or secondary hypertension with coincidental brachydactyly:** Requires careful family history, skeletal assessment, and genetic testing.
- **Isolated or syndromic brachydactyly/short-stature disorders:** These may share radiographic findings but do not necessarily produce early severe hypertension.
- **Neurovascular compression as a nonspecific finding:** Its presence alone should not be treated as proof of HTNB.

### Screening

There is no population newborn-screening or general carrier-screening program for HTNB. The highest-value approach is **cascade evaluation**:

- Offer genetic counseling and testing to at-risk relatives once a familial variant is known.
- Begin blood-pressure surveillance in childhood for affected or at-risk individuals.
- Do not rely solely on childhood normotension to exclude future hypertension.
- Evaluate brachydactyly or short stature with attention to blood pressure, as recommended by the 2018 report. [pubmed.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/pubmed/30209282)

---

## 11. Outcome and Prognosis

### Survival and mortality

No five-year survival, ten-year survival, median life expectancy, or treated-versus-untreated mortality rate is available. The strongest historical observation is **death from stroke before age 50 in untreated patients**, as summarized in the 2015 abstract. This is a severe natural-history warning, not a deterministic prediction for every variant carrier or for patients receiving effective modern treatment. [nature.com](https://www.nature.com/articles/ng.3302)

OMIM’s family-level observation of an approximately 50 mmHg higher mean arterial pressure by age 50 in affected relatives illustrates the progressive blood-pressure burden but is not an individual prognostic calculator. [omim.org](https://www.omim.org/entry/112410)

### Morbidity, function, and quality of life

- Major potential morbidity is hypertensive cardiovascular and cerebrovascular disease.
- Brachydactyly and short stature are persistent but have not been linked to a standardized disability score.
- No disease-specific quality-of-life or long-term rehabilitation-outcome data were identified.
- Post-stroke disability, when it occurs, would be expected to drive major functional impairment, but HTNB-specific rates are unavailable.

### Prognostic factors and recovery

Likely clinically relevant factors include age, achieved blood-pressure control, treatment adherence, and conventional cardiovascular comorbidities. None has been validated as an HTNB-specific prognostic model. No prognostic biomarker or variant-specific severity scale exists. The genetic and skeletal features do not “recover,” but blood pressure may be medically controllable; long-term prognosis with sustained treatment remains unquantified.

---

## 12. Treatment

### Pharmacotherapy

There is no disease-specific drug algorithm or evidence that one antihypertensive class is superior. Treatment generally requires timely, individualized blood-pressure control using standard antihypertensive approaches, with agent selection based on age, severity, pregnancy considerations, comorbidities, contraindications, and response. Commonly used general classes include renin–angiotensin-system inhibitors, calcium-channel blockers, thiazide/thiazide-like diuretics, and other agents when clinically appropriate; their inclusion here does not constitute evidence of HTNB-specific comparative efficacy.

The 2018 mother–daughter report provides limited but direct evidence of treatability:

> “The hypertension was medically responsive to anti-hypertensive treatment.”  
> —PMID: **30209282**, *Hypertension Research*, November 2018;41(11):981–988. [pubmed.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/pubmed/30209282)

This is a case-level observation, not a response rate or proof of long-term stroke prevention.

### Molecularly targeted and advanced therapies

- **PDE3A as a target:** Maass and colleagues proposed that vascular smooth muscle–expressed PDE3A merits investigation as a hypertension target. This is a research hypothesis, not an established indication for existing PDE3 inhibitors.
- **Gene therapy, genome editing, RNA therapy, cell therapy:** None established or reported as clinically tested for HTNB in the supplied sources.
- **Pharmacogenomics:** No *PDE3A* genotype-guided dosing or drug-selection recommendation exists.
- **Immunotherapy:** Not applicable.

### Surgical, supportive, and rehabilitative care

- No surgery corrects the underlying hypertension mechanism.
- Neurovascular decompression is not an established HTNB treatment based solely on the reported rostral-medullary contact.
- Hand or foot procedures are not routine syndrome treatments and would require an independent functional indication.
- Supportive care includes blood-pressure monitoring, medication adherence support, conventional cardiovascular risk management, and stroke rehabilitation when needed.

### Outcomes and adverse effects

No comparative response rates, remission rates, combination-therapy trials, or HTNB-specific adverse-event profiles are available. Adverse effects should be assessed according to the particular antihypertensive drug and patient context. No clinical-trial NCT identifier was verified.

Suggested intervention labels for later NCIT mapping include antihypertensive therapy, blood-pressure monitoring, cardiovascular risk-factor management, genetic counseling, cascade genetic testing, and stroke rehabilitation; NCIT identifiers were not verified.

---

## 13. Prevention

### Primary prevention

There is no lifestyle, vaccine, medication, or environmental intervention known to prevent occurrence of the inherited *PDE3A* variant or the skeletal developmental phenotype. Reproductive options after identification of a familial variant may include prenatal diagnosis or preimplantation genetic testing following appropriate counseling.

### Secondary prevention: early detection

- Cascade *PDE3A* testing in at-risk relatives;
- Blood-pressure surveillance beginning in childhood;
- Prompt investigation when brachydactyly type E, short stature, and hypertension co-occur;
- Radiographic and growth assessment to support recognition; and
- Avoidance of false reassurance from an absent family history, because de novo disease is possible.

### Tertiary prevention: avoiding complications

The central goal is prevention of hypertensive target-organ injury and premature stroke through sustained blood-pressure management and conventional cardiovascular risk reduction. Lifestyle measures can complement but should not replace pharmacotherapy when indicated.

### Genetic counseling

Counseling should address:

- Autosomal-dominant transmission and the usual 50% transmission probability from a heterozygous affected parent;
- Age-dependent hypertension and variable expressivity;
- The possibility of de novo variants;
- Limitations of prevalence and prognosis data;
- Testing of minors when childhood blood-pressure surveillance or management would benefit; and
- Reproductive testing options without implying that treatment eliminates transmission risk.

No disease-specific vaccine, public-health environmental intervention, or prophylactic procedure is applicable.

---

## 14. Other Species and Natural Disease

No naturally occurring HTNB equivalent, affected veterinary breed, or zoonotic transmission has been established in the supplied evidence. The disorder is genetic and noninfectious.

Although *PDE3A* has orthologs in other species, orthology alone does not demonstrate natural disease. No NCBITaxon, breed, or species-specific gene identifier is asserted without verification. There is consequently no established comparative veterinary pathology or breed-associated prevalence for this syndrome.

---

## 15. Model Organisms and Experimental Systems

### Best-documented model: human-cell/in-vitro system

Maass and colleagues used **mesenchymal stem cell–derived vascular smooth muscle cells and chondrocytes** to investigate disease mechanisms. These systems supported:

- Increased PKA-mediated PDE3A phosphorylation;
- Increased cAMP-hydrolytic activity;
- Enhanced cell proliferation;
- Reduced phosphorylated VASP; and
- Dysregulated PTHrP.

Their principal value is mechanistic separation of the vascular and skeletal branches. Their limitations are substantial: they do not reproduce lifelong age-dependent hypertension, integrated baroreflex control, rostral-medullary neurovascular contact, human skeletal development in full, or premature stroke.

### Animal and genetic models

No validated disease-specific *Pde3a* knock-in animal model with demonstrated recapitulation of the full human phenotype was identified in the supplied sources. A *Pde3a* knockout should not automatically be considered an appropriate HTNB model because the human disorder is caused by **gain of function**, not simple loss of PDE3A.

Important features that a future knock-in model should assess include:

1. The precise human-equivalent variant and biochemical gain of function;
2. Vascular smooth muscle proliferation and peripheral resistance;
3. Age-dependent blood pressure;
4. Growth-plate and hand/foot skeletal phenotypes;
5. Baroreflex and brainstem neurovascular findings; and
6. Long-term hypertensive complications.

No MGI, IMPC, IMSR, or other model-resource accession was verified. At present, the most defensible knowledge-base entry is therefore a **human genetic disorder supported by patient/family observations and human-cell mechanistic experiments**, with no established natural animal counterpart or fully validated animal disease model.

---

## Core Evidence Record for Knowledge-Base Curation

| Evidence item | Source and evidence type | Supported assertion | Principal limitation |
|---|---|---|---|
| Six missense *PDE3A* variants in six unrelated families | Maass et al., 2015; human genetics plus in-vitro experiments; PMID **25961943** | *PDE3A* is causal; variants produce gain of function and abnormal vascular/skeletal cell behavior | Small number of families; not a prevalence or treatment study |
| T445N segregation and population absence | Same study; original Turkish kindred | Supports pathogenicity and rarity at the time of analysis | Does not substitute for current population-database and ClinVar review |
| Increased PKA-mediated phosphorylation, cAMP hydrolysis, proliferation, reduced pVASP, dysregulated PTHrP | Same study; in-vitro human-cell evidence | Defines proximal molecular mechanism and supports vascular and skeletal branches | Complete tissue-level and clinical causal links remain partly inferred |
| De novo three-base-pair deletion in mother, transmitted to daughter | 2018 report; PMID **30209282** | Expands variant types and demonstrates de novo occurrence | Single family; full HGVS nomenclature not supplied in abstract |
| Medically responsive hypertension | Same 2018 report | Supports feasibility of pharmacological blood-pressure control | No comparative response rate or long-term stroke-prevention outcome |
| Phenotype and natural-history summary | [omim.org](https://www.omim.org/entry/112410), aggregated from published patients/families | Defines skeletal, cardiovascular, neurological, and untreated stroke features | Aggregated secondary resource; phenotype frequencies mostly unavailable |
| Low birth weight, stocky build, round face, and childhood hypertension summary | [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/967/brachydactyly-arterial-hypertension-syndrome), aggregated disease resource | Expands clinical recognition features | No quantitative frequency or independent cohort data |

### Principal references

1. **Maass PG et al.** “PDE3A mutations cause autosomal dominant hypertension with brachydactyly.” *Nature Genetics*. Published online **11 May 2015**;47:647–653. PMID: **25961943**. DOI: 10.1038/ng.3302. [nature.com](https://www.nature.com/articles/ng.3302)  
2. **“PDE3A gene screening improves diagnostics for patients with Bilginturan syndrome (hypertension and brachydactyly syndrome).”** *Hypertension Research*. **November 2018**;41(11):981–988. PMID: **30209282**. [pubmed.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/pubmed/30209282)  
3. **OMIM #112410:** Hypertension and brachydactyly syndrome; HTNB. [omim.org](https://www.omim.org/entry/112410)  
4. **GARD:** Brachydactyly-arterial hypertension syndrome. [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/967/brachydactyly-arterial-hypertension-syndrome)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 3 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 5 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0007211` (1 mention) - the report calls it "hypertension and brachydactyly syndrome"; MONDO calls it **brachydactyly-arterial hypertension syndrome**, and lists "hypertension and brachydactyly syndrome" among its other names
- `HP:0010579` (1 mention) - the report calls it "Cone-shaped epiphyses"; HP calls it **Cone-shaped epiphysis**, and lists "Cone-shaped epiphyses" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1276` (1 mention), reported as "Orphanet"
- `DO:0111247` (1 mention), reported as "Disease Ontology identifier listed by OMIM"

5 of 7 terms resolved to a current term; the rest could not be looked up either way.