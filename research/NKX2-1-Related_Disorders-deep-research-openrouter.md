---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T00:46:01.062830'
end_time: '2026-12-15T00:48:45.579933'
duration_seconds: 164.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NKX2-1-Related Disorders
  mondo_id: MONDO:0100520
  category: Mendelian
  causal_genes: NKX2-1
  omim_id: not recorded
  synonyms: not recorded
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797313561-aHFM6dXIVoFkwk1JbeMm
run_metadata:
  web_search: true
  upstream_provider: DigitalOcean
  usage:
    prompt_tokens: 9394
    completion_tokens: 29670
    total_tokens: 39064
    cost: 0.3067136
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.2997136
      upstream_inference_prompt_cost: 0.0178486
      upstream_inference_completions_cost: 0.281865
    completion_tokens_details:
      reasoning_tokens: 17016
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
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
- **Disease Name:** NKX2-1-Related Disorders
- **MONDO ID:** MONDO:0100520 (if available)
- **Causal gene(s):** NKX2-1
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NKX2-1-Related Disorders** covering all of the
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

# NKX2-1–Related Disorders: Disease Characteristics Research Report

**NKX2-1–related disorders are caused by heterozygous germline pathogenic variation in *NKX2-1***, which encodes the nuclear homeodomain transcription factor NK2 homeobox 1, also called thyroid transcription factor 1 (TTF-1/TITF1). The condition encompasses benign hereditary chorea, brain–lung–thyroid syndrome, and choreoathetosis with congenital hypothyroidism with or without pulmonary dysfunction. It is usually autosomal dominant, although de novo variants are common, and manifestations range from isolated childhood chorea to severe neonatal lung disease with neurologic and thyroid involvement.

**Primary disease identifier:** `MONDO:0100520 (NKX2-1 related choreoathetosis and congenital hypothyroidism with or without pulmonary dysfunction)`.

This report integrates GeneReviews, ClinGen, OMIM, landmark human genetic studies, and the 2026 international registry. It is a structured narrative synthesis rather than a systematic review. Statements that information was “not identified” or “not established” refer to the evidence available for this synthesis and should not be interpreted as proof of absence.

---

## 1. Disease Information

### Overview

NKX2-1–related disorders constitute a **variable autosomal dominant developmental disorder affecting the brain, lungs, and thyroid**. The principal manifestations are:

1. **Neurologic:** childhood-onset chorea, often preceded by infantile hypotonia and motor delay.
2. **Pulmonary:** neonatal respiratory distress, childhood interstitial lung disease, neuroendocrine cell hyperplasia of infancy, or, less commonly, later pulmonary fibrosis.
3. **Endocrine:** congenital, compensated, or subclinical hypothyroidism related to abnormal thyroid development or function.

The complete brain–lung–thyroid triad is **not required** for diagnosis. GeneReviews summarizes the spectrum as follows:

> “Childhood-onset chorea, the hallmark feature of NKX2-1-related disorders, may or may not be associated with pulmonary disease or congenital hypothyroidism.”  
> —[ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/)

Historically, “benign hereditary chorea” emphasized the nonprogressive neurologic course. That term can be misleading when applied to the entire disorder because neonatal respiratory disease can be life-threatening and pulmonary fibrosis or carcinoma can occur.

### Key identifiers

| Resource | Identifier or status |
|---|---|
| MONDO | `MONDO:0100520 (NKX2-1 related choreoathetosis and congenital hypothyroidism with or without pulmonary dysfunction)` |
| Causal gene | *NKX2-1*, chromosome **14q13.3**; HGNC-approved gene symbol **NKX2-1** |
| OMIM gene | ***600635**, NK2 HOMEOBOX 1; *NKX2-1* |
| OMIM phenotypes | **#118700**, Chorea, benign hereditary; **#610978**, Choreoathetosis and congenital hypothyroidism with or without pulmonary dysfunction |
| ClinGen gene–disease validity | **Definitive**, autosomal dominant, Syndromic Disorders Gene Curation Expert Panel; classification dated **27 July 2023** |
| Orphanet | Brain–lung–thyroid syndrome is represented in rare-disease resources, but an ORPHA number was not verified in the supplied records and is therefore not asserted |
| ICD-10/ICD-11 | No disease-specific code was verified. Symptom codes for chorea, hypothyroidism, or respiratory distress do not adequately encode the molecular diagnosis |
| MeSH | No unique NKX2-1–specific disease descriptor was verified |

Sources: [clinicalgenome.org](https://search.clinicalgenome.org/kb/conditions/MONDO:0100520), [omim.org](https://omim.org/entry/600635), and [ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/).

### Synonyms and alternative names

- NKX2-1–related disorder(s)
- NKX2-1–related choreoathetosis and congenital hypothyroidism with or without pulmonary dysfunction
- Brain–lung–thyroid syndrome; brain-lung-thyroid syndrome
- Benign hereditary chorea; hereditary benign chorea
- Choreoathetosis, congenital hypothyroidism, and neonatal respiratory distress syndrome
- CAHTP
- TTF-1–related disorder
- TITF1-related disorder

### Nature of the evidence

The information is derived from **aggregated disease-level references, published case reports and case series, functional experiments, and cross-sectional patient registries**, not from an individual patient’s electronic health record. Historical phenotype frequencies are affected by referral and ascertainment bias: early series preferentially identified severely affected infants or patients with the complete triad, whereas movement-disorder cohorts may overrepresent chorea.

---

## 2. Etiology

### Disease-causing factors

The primary cause is a **heterozygous pathogenic variant or deletion affecting *NKX2-1***. Established causal lesion classes include:

- Whole-gene or partial-gene deletions.
- Larger 14q13.3 copy-number losses that include *NKX2-1*.
- Nonsense and frameshift variants predicted to cause loss of function.
- Splice-site variants.
- Missense variants, including variants affecting the DNA-binding homeodomain.
- Occasional other small intragenic variants supported by segregation, de novo occurrence, and/or functional evidence.

Whole-gene deletions and the original human genetic studies strongly support **haploinsufficiency or reduced transcription-factor function** as a major mechanism. Not every missense variant should automatically be assumed to cause simple haploinsufficiency; some may impair DNA binding, transactivation, protein stability, or interactions with other transcription factors to different degrees.

Krude and colleagues established human *NKX2-1* haploinsufficiency as a cause of combined choreoathetosis, hypothyroidism, and pulmonary disease in 2002, while Breedveld and colleagues independently connected *TITF1/NKX2-1* variants with benign hereditary chorea ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/11854319/), PMID: **11854319**; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/11971878/), PMID: **11971878**).

### Risk factors

| Factor | Interpretation |
|---|---|
| Heterozygous pathogenic *NKX2-1* variant | Necessary causal factor for the molecular disorder |
| Affected parent | Confers a 50% transmission probability to each pregnancy, with highly variable clinical expression |
| De novo variant | Can produce disease without a family history |
| Family history of chorea, congenital hypothyroidism, neonatal lung disease, pulmonary fibrosis, or young-onset lung carcinoma | May be incomplete or unrecognized because different relatives can express different components |
| Age | Influences which manifestation is recognized: thyroid/lung disease often presents neonatally, chorea in early childhood, and fibrosis or carcinoma later |
| Sex | No convincing sex-specific causal risk has been established |
| Environmental exposures, infection, diet, occupation | No environmental exposure has been established as a cause of the Mendelian disorder |
| Untreated hypothyroidism and hypotonia | Associated with more severe chorea in the 2026 registry; these are clinical severity associations, not causes of the underlying genetic disease |
| Neonatal respiratory distress | Predicted later respiratory symptoms in the registry |

### Protective factors

- **No protective *NKX2-1* allele or established modifier allele has been validated.**
- No diet, supplement, lifestyle intervention, or exposure has been shown to prevent development of the genetic disorder.
- Early thyroid hormone replacement can prevent complications of hypothyroidism but does not correct the transcription-factor deficiency.
- Registry associations such as relatively better gross motor function in deletion carriers should **not** be interpreted as demonstrating a protective deletion; they are observational, cross-sectional genotype associations.

### Gene–environment interactions

No specific, reproducible gene–environment interaction has been demonstrated. Plausible clinical interactions remain largely unproven:

- Prematurity, neonatal infection, oxygen exposure, and ventilation may complicate respiratory assessment but have not been shown to determine the NKX2-1 phenotype.
- Smoking and other inhaled carcinogens could add to general pulmonary risk, but an NKX2-1–specific exposure–response relationship has not been quantified.
- Adequate thyroid hormone treatment may modify functional severity, but the registry association between untreated hypothyroidism and severe chorea does not by itself prove causation.

---

## 3. Phenotypes

### Major clinical manifestations

| Phenotype | Onset, severity, progression, and frequency | Functional/QoL impact | Candidate HPO concepts for curator lookup |
|---|---|---|---|
| **Chorea/choreoathetosis** | Most often begins in infancy or early childhood, although later childhood or adolescent onset occurs. Severity ranges from subtle distal movements to disabling generalized chorea. May progress into the second decade and then stabilize; improvement or rare remission can occur. Affected **over 90%** of the 2026 registry cohort. | Falls, gait difficulty, impaired handwriting and manual tasks, speech difficulty, limitations in school, work, sports, and independence | Chorea; Choreoathetosis; Gait disturbance; Dysarthria |
| **Motor delay** | Common early presentation; approximately **60%** had motor delay as the presenting feature in the registry. Usually most evident in infancy and early childhood. | Delayed sitting/walking, need for developmental support and physical therapy | Motor delay; Delayed gross motor development |
| **Hypotonia and incoordination** | Common in neonates and infants; often improves or resolves during childhood or adulthood. | Feeding or motor difficulty in infancy; delayed motor acquisition; associated with more severe chorea in the registry | Generalized hypotonia; Incoordination |
| **Other movement abnormalities** | Dystonia, myoclonus, intention tremor, and ataxia are less frequent. Course is variable. | Can add to gait, speech, and fine-motor impairment | Dystonia; Myoclonus; Intention tremor; Ataxia |
| **Psychiatric/behavioral manifestations** | Reported in **over one-third** of the registry cohort, predominantly attention-deficit/hyperactivity symptoms. The range and causal specificity remain incompletely defined. | Attention, learning, school performance, family functioning, and mental-health burden | Attention deficit hyperactivity disorder; Behavioral abnormality |
| **Congenital or compensated hypothyroidism** | Usually congenital or recognized in childhood; severity varies from overt hypothyroidism to isolated TSH elevation with preserved free T4. GeneReviews lists congenital hypothyroidism in approximately **67%**, although frequencies differ among series. Thyroid imaging may be abnormal or relatively unremarkable. | If untreated: poor growth, developmental impairment, fatigue, and worsened neurologic function. Usually manageable with lifelong monitoring and replacement | Congenital hypothyroidism; Thyroid dysgenesis; Elevated thyroid stimulating hormone; Decreased circulating free T4 concentration |
| **Neonatal respiratory distress** | Can occur with or without pulmonary hypertension. Severity ranges from transient support to prolonged ventilation and, rarely, fatal disease. GeneReviews gives an approximate frequency of **50%**, while the registry reported neonatal respiratory distress in **one-third**. | Prolonged intensive care, oxygen dependence, feeding difficulty, neurodevelopmental effects of critical illness | Neonatal respiratory distress; Respiratory failure; Pulmonary hypertension |
| **Childhood interstitial lung disease/NEHI-like disease** | Interstitial disease has been reported from approximately four months to seven years. Neuroendocrine cell hyperplasia can occur in infancy and often improves with age. | Tachypnea, hypoxemia, exercise intolerance, recurrent hospitalization, supplemental oxygen | Interstitial pulmonary abnormality; Tachypnea; Hypoxemia |
| **Recurrent respiratory symptoms** | Variable; may reflect residual developmental lung disease or interstitial lung disease rather than a primary immune defect. | Reduced exercise capacity, school absence, chronic oxygen or medication burden | Recurrent respiratory infections; Chronic pulmonary impairment |
| **Pulmonary fibrosis** | Generally a later manifestation, including older children or adults; not inevitable. | Progressive dyspnea, reduced diffusion capacity, oxygen dependence, limited survival in severe cases | Pulmonary fibrosis; Progressive respiratory failure |
| **Pulmonary carcinoma** | Increased risk is reported, including carcinoma in young adults, but absolute risk and age-specific penetrance are unknown. It remains a rare manifestation relative to chorea and thyroid disease. | Potentially life-threatening; no validated NKX2-1–specific screening program exists | Pulmonary carcinoma; Lung adenocarcinoma, where histologically confirmed |
| **Isolated organ involvement** | Chorea alone, brain–thyroid disease, or other incomplete combinations occur. A normal lung or thyroid evaluation does not exclude the diagnosis. | Variable; diagnosis may be delayed when the full triad is absent | Use the relevant component terms rather than a mandatory syndromic combination |

### Historical and contemporary frequency estimates

A historical review of 46 affected individuals found:

- **50%** with the full brain–lung–thyroid syndrome.
- **30%** with brain and thyroid involvement only.
- **13%** with isolated chorea.

A meta-analysis cited by GeneReviews identified pulmonary manifestations in **61/124 individuals (49%)**. These are descriptive published-series estimates, not population penetrance estimates ([ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/)).

The 2026 international registry included **68 individuals**, 37 female, with a median age of 16 years and a range of 2–60 years. Its abstract states:

> “Motor delay was the commonest presenting feature (~60%); neonatal respiratory distress syndrome occurred in one-third of cases. The brain–lung–thyroid triad was present in almost half.”

and:

> “Chorea affected over 90% and began in early childhood.”

Psychiatric comorbidity occurred in over one-third, mainly attention-deficit/hyperactivity symptoms ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067339/), 2026).

### Quality-of-life evidence

No validated NKX2-1–specific EQ-5D, SF-36, PROMIS, or other quality-of-life norms were identified. Functional burden is inferred from clinical findings:

- Greater involuntary-movement severity correlates with poorer manual and gross motor function.
- Severe neonatal or chronic lung disease can dominate early quality of life through hospitalization, oxygen use, and exercise limitation.
- Lifelong thyroid monitoring is usually less burdensome than severe motor or pulmonary disease.
- ADHD symptoms and other psychiatric comorbidity may contribute substantially and should not be overlooked.

---

## 4. Genetic and Molecular Information

### Causal gene and protein

- **Gene:** *NKX2-1*
- **Location:** chromosome **14q13.3**
- **Protein:** NK2 homeobox 1/thyroid transcription factor 1
- **Protein class:** nuclear, homeodomain-containing DNA-binding transcription factor
- **Core functions:** transcriptional regulation during forebrain, lung, and thyroid development and in postnatal tissue-specific gene expression
- **OMIM gene entry:** *600635 ([omim.org](https://omim.org/entry/600635))

The protein contains a DNA-binding homeodomain and transcriptional regulatory regions. It does not function as an enzyme, ion channel, receptor, or structural extracellular protein.

### Pathogenic variants and functional consequences

| Variant class | Expected or demonstrated consequence | Interpretive caution |
|---|---|---|
| Whole-gene deletion | Loss of one functional allele; strong evidence for dosage sensitivity/haploinsufficiency | Larger deletions can include neighboring genes and cause additional features |
| Nonsense/frameshift | Often loss of function through truncated protein or nonsense-mediated decay | Apply loss-of-function criteria only when transcript and variant location support it |
| Splice-site variant | Abnormal splicing and reduced or altered protein | RNA or strong predictive evidence may be needed for noncanonical sites |
| Homeodomain missense | May impair DNA binding, transcriptional activation, or protein function | Functional consequences are variant-specific |
| Other missense | Variable | Should not be classified solely because it occurs in *NKX2-1* |
| Intragenic deletion/duplication | Variable reading-frame and dosage effect | Requires copy-number analysis; sequencing alone may miss it |
| Deep intronic/regulatory variant | No general diagnostic class established | Usually uncertain without functional evidence |

There is **no established recurrent gain-of-function or dominant-negative mechanism** explaining the typical Mendelian disorder. Pathogenic alleles are generally absent or extremely rare in population reference databases, but each variant requires its own gnomAD assessment; there is no single common pathogenic founder allele.

Thorwarth and colleagues expanded the allelic and phenotypic spectrum through comprehensive genotyping, including 27 novel variants ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/24714694/), PMID: **24714694**, *Journal of Medical Genetics*, June 2014).

### ACMG/AMP interpretation

ClinGen classifies the autosomal dominant gene–disease relationship as **Definitive** ([clinicalgenome.org](https://search.clinicalgenome.org/kb/conditions/MONDO:0100520)). Individual variants still require independent classification using current ACMG/AMP rules and relevant ClinGen specifications:

- Loss-of-function evidence may support a very strong criterion where appropriate.
- Confirmed de novo occurrence, phenotype specificity, segregation, population rarity, and functional evidence can contribute.
- Functional reporter assays should be interpreted using validated assays and controls.
- **A variant of uncertain significance does not establish the diagnosis.**
- A previously reported variant is not automatically pathogenic; current ClinVar/review status and evidence should be checked.

### Germline versus somatic findings

The disorder under review is **germline**. It should be distinguished from somatic *NKX2-1*/TTF-1 biology in cancer:

- TTF-1 immunohistochemistry is commonly a lineage marker in lung and thyroid tumors.
- Somatic *NKX2-1* amplification or expression in lung adenocarcinoma is not equivalent to germline loss-of-function disease.
- A tumor-only sequencing result cannot diagnose or exclude NKX2-1–related disorder.

### Genotype–phenotype associations

Earlier studies did not identify a sufficiently reliable variant-level rule to predict an individual’s outcome. The 2026 registry reported several associations:

- Chorea was more frequent with single-nucleotide variants than with deletions.
- Deletions were associated with better gross motor function.
- Frameshift or nonsense variants showed greater respiratory involvement.
- Variants in the exon-3 homeobox region were associated with age-related reduction of chorea.

These findings are clinically interesting but remain **observational and hypothesis-generating**. The cohort was cross-sectional and modest in size; they should not yet be used to withhold respiratory surveillance or provide deterministic counseling ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067339/)).

### Modifier genes and epigenetics

- **No clinically validated modifier gene** has been established.
- *PAX8* is a biologically important thyroid transcriptional partner. Carré and colleagues demonstrated variant-dependent functional interactions and rescue by PAX8 in an experimental case, but this does not establish common *PAX8* polymorphism as a clinical modifier ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/19318404/), PMID: **19318404**, June 2009).
- No disease-causing *NKX2-1* promoter methylation pattern, histone-modification syndrome, or diagnostic epigenetic signature has been established.
- Epigenetic dysregulation described in lung cancer should not be extrapolated automatically to germline NKX2-1–related disorders.

### Chromosomal abnormalities

- Typical disease is not caused by aneuploidy, translocation, or inversion.
- Heterozygous **14q13.3 deletions involving *NKX2-1*** are an important cause and may be detected by chromosomal microarray or sequencing-based copy-number analysis.
- Large contiguous-gene deletions may produce a broader phenotype than an isolated *NKX2-1* variant.

---

## 5. Environmental Information

### Environmental and lifestyle factors

No toxin, radiation exposure, air pollutant, occupational exposure, diet, medication, alcohol use, or physical-activity pattern has been demonstrated to cause NKX2-1–related disorder.

Clinically prudent but nonspecific measures include:

- Avoidance of smoking and second-hand smoke, particularly with lung disease or possible cancer predisposition.
- Routine management of asthma-like symptoms, air pollution exposure, and respiratory infections according to general pulmonary guidance.
- Adequate nutrition during infancy and chronic respiratory illness.

These measures have not been shown to alter the underlying transcription-factor defect.

### Infectious agents

There is **no infectious etiology and no person-to-person transmission**. Bacteria, viruses, fungi, and parasites do not cause the genetic syndrome. Respiratory infections can be clinically important secondary complications or can mimic worsening interstitial lung disease.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A heterozygous germline pathogenic variant or deletion in *NKX2-1*** leads to reduced functional TTF-1/NKX2-1 dosage or activity.  
   *Demonstrated for human deletions and multiple loss-of-function alleles; the exact functional consequence of each missense variant is variant-dependent.*

2. **Reduced nuclear NKX2-1 transcriptional output** results in altered activation of tissue-specific target genes in the developing forebrain, thyroid, and pulmonary epithelium.  
   *This is the central upstream mechanism; downstream pathways differ by tissue.*

3. **Forebrain branch:** altered NKX2-1–dependent ventral forebrain/basal-ganglia developmental programs lead to abnormal basal-ganglia network maturation or function, resulting in infantile hypotonia/motor delay and later chorea.  
   *The organogenesis requirement is demonstrated in mouse models; the precise human neuronal cell-type chain is inferred because routine MRI usually shows no destructive basal-ganglia lesion and human cellular pathology is limited.*

4. **Thyroid branch:** reduced transcriptional regulation of thyroid differentiation and thyroid-specific gene expression results in variable thyroid dysgenesis or impaired hormone production, leading to congenital, compensated, or subclinical hypothyroidism.  
   *Low free T4 can produce secondary TSH elevation; a morphologically near-normal thyroid does not exclude functional disease.*

5. **Pulmonary branch:** abnormal pulmonary epithelial differentiation and reduced or dysregulated expression of surfactant-related and other epithelial genes leads to impaired surfactant homeostasis and alveolar stability, resulting in neonatal respiratory distress and impaired gas exchange.

6. **Persistent pulmonary epithelial developmental and repair abnormalities** can result in a second branch of childhood interstitial lung disease or neuroendocrine cell hyperplasia and, in a minority, later fibrosis.  
   *The transitions from early epithelial dysfunction to NEHI, fibrosis, or carcinoma are incompletely understood and should not be treated as inevitable sequential stages.*

7. **Developmental compensation, age-related network changes, and treatment** result in stabilization or improvement of chorea in many patients and improvement of infant respiratory function in many survivors; these changes do not reverse the germline lesion.

### Molecular pathways and target networks

NKX2-1–related disease is primarily a **transcriptional developmental disorder**, not a canonical Wnt, MAPK, mTOR, or PI3K–AKT pathway disorder.

#### Thyroid

NKX2-1 participates with other thyroid transcription factors, including PAX8, in regulating thyroid differentiation and thyroid-specific genes. Experimental work supports regulation of promoters associated with thyroid hormone synthesis, including thyroglobulin- and thyroid-peroxidase-related transcriptional programs. Carré et al. showed that functional consequences can depend on interaction with PAX8, including experimental rescue in one case ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/19318404/), PMID: **19318404**).

The downstream biochemical abnormality is therefore **insufficient thyroid hormone production**, not autoimmunity. The compensated state reflects residual thyroid capacity plus increased TSH stimulation.

#### Lung

NKX2-1 is a major regulator of respiratory epithelial identity and maturation. Its transcriptional network includes genes involved in:

- Pulmonary surfactant production, including surfactant protein programs.
- Distal lung epithelial differentiation.
- Alveolar maturation and postnatal surfactant homeostasis.
- Epithelial host defense and repair.

The resulting phenotype is heterogeneous: normal or near-normal lung function, neonatal respiratory distress, NEHI-like disease, interstitial lung disease, fibrosis, or carcinoma. Hamvas and colleagues documented heterogeneous pulmonary phenotypes associated with *NKX2-1* variation, including severe developmental lung disease and later fibrotic/neoplastic manifestations ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/23538261/), PMID: **23538261**, *Chest*, September 2013).

**Cancer mechanism:** the relationship between germline NKX2-1 insufficiency and lung carcinoma is unresolved. It should not be reduced to “less surfactant causes cancer.” NKX2-1 also has context-dependent lineage and tumor-suppressive/oncogenic roles in lung cancer biology.

#### Brain

Mouse organogenesis studies demonstrate that Nkx2-1 is necessary for ventral forebrain development. In humans, the chorea is thought to reflect **developmental basal-ganglia circuit dysfunction**, rather than progressive neuronal loss. Supporting observations include:

- Early developmental onset.
- Relative stabilization after childhood.
- Absence of a consistent destructive MRI pattern.
- Lack of evidence for a primary toxic, metabolic, inflammatory, or protein-aggregate process.

The exact neuronal population whose dysfunction produces human chorea has not been conclusively established.

### Protein dysfunction

- Haploinsufficiency reduces the amount of functional transcription factor.
- Selected missense variants impair DNA binding or transactivation.
- Protein misfolding, amyloid formation, aggregation, mitochondrial toxicity, and dominant-negative sequestration are **not established general mechanisms**.
- The relevant subcellular compartment is the **nucleus/chromatin**, where NKX2-1 binds regulatory DNA.

### Cellular processes and tissue injury

- **Upstream:** altered transcription-factor dosage, developmental cell specification, epithelial differentiation, and tissue-specific gene expression.
- **Downstream pulmonary:** impaired surfactant homeostasis, alveolar instability, abnormal gas exchange, abnormal epithelial repair, and sometimes fibrosis.
- **Downstream thyroid:** reduced hormone synthetic capacity.
- **Downstream neurologic:** circuit dysfunction causing abnormal involuntary movements and motor impairment.

Apoptosis, autophagy failure, chronic inflammation, oxidative stress, ischemia, and necrosis are not established primary upstream mechanisms. They may occur secondarily in severe lung disease but should not be encoded as core causal processes without additional evidence.

### Immune and metabolic involvement

- No primary autoimmune or immunodeficiency mechanism has been established.
- Recurrent infection is not evidence of an NKX2-1–specific immune defect.
- Hypothyroidism produces secondary systemic metabolic effects if untreated, but there is no primary mitochondrial, amino-acid, lipid, or energy-metabolism defect.
- Surfactant abnormalities are best regarded as **developmental epithelial/surfactant-homeostasis abnormalities**, not a generalized lipid-metabolism disorder.

### Molecular profiling and advanced technologies

No validated clinical disease signature was identified for:

- Bulk transcriptomics or RNA sequencing.
- Proteomics.
- Metabolomics or lipidomics.
- Single-cell RNA sequencing.
- Spatial transcriptomics.
- Integrated multi-omics.
- Genome-wide CRISPR or RNAi screens.

Expression atlases can support the anatomical plausibility of NKX2-1 activity in relevant tissues, but they do not constitute patient-level mechanistic evidence. Surfactant-related expression findings in experimental systems or lung specimens should not be represented as a validated blood biomarker panel.

### Candidate ontology labels for mechanism mapping

Identifiers should be resolved in the respective ontology before import. Appropriate labels include:

- **GO biological processes:** forebrain development; lung development; thyroid gland development; epithelial cell differentiation; pulmonary surfactant homeostasis; regulation of transcription by RNA polymerase II.
- **GO molecular/cellular concepts:** DNA-binding transcription factor activity; sequence-specific DNA binding; nucleus; chromatin.
- **Cell types:** thyroid follicular cell; type II pneumocyte; club cell; pulmonary neuroendocrine cell; basal-ganglia GABAergic neuron populations, with the human neuronal specificity marked as inferred.

---

## 7. Anatomical Structures Affected

| Level | Structures and cell populations | Evidence and qualifications |
|---|---|---|
| **Primary organs** | Brain, lung, thyroid gland | Defines the classic syndrome, although any one organ can be clinically silent |
| **Brain region** | Basal ganglia/ventral forebrain developmental circuitry | Strong developmental and clinical inference; no consistent focal destructive lesion |
| **Lung tissue** | Distal respiratory epithelium, alveolar epithelium, interstitium | Surfactant dysfunction, impaired gas exchange, ILD, and fibrosis |
| **Lung cell populations** | Alveolar type II epithelial cells and other NKX2-1–dependent respiratory epithelial populations; pulmonary neuroendocrine cells in NEHI-like pathology | Cell-specific involvement varies by manifestation |
| **Thyroid tissue/cells** | Thyroid follicular epithelium | Abnormal development and/or thyroid-specific transcription and hormone synthesis |
| **Secondary cardiovascular involvement** | Pulmonary vasculature/right heart in patients with pulmonary hypertension or advanced lung disease | Secondary complication, not a primary cardiac malformation syndrome |
| **Subcellular** | Nucleus and chromatin | Site of transcription-factor activity; no primary lysosomal, mitochondrial, or ER-storage disorder |
| **Laterality** | Chorea is commonly generalized/bilateral; lung disease is generally bilateral; no characteristic unilateral or asymmetric anatomical pattern | Focal or markedly asymmetric chorea should prompt evaluation for alternative or additional causes |

Candidate UBERON labels: **brain; basal ganglion; lung; respiratory epithelium; alveolus of lung; thyroid gland; pulmonary interstitium**.

The pituitary abnormalities seen in severe null mouse models should not be treated as established human core disease; human hypopituitarism is not a defining manifestation.

---

## 8. Temporal Development

### Onset

- **Genetic lesion:** present from conception in germline disease.
- **Neonatal period:** respiratory distress, pulmonary hypertension, hypotonia, feeding/motor difficulties, and congenital hypothyroidism may appear.
- **Infancy:** hypotonia and motor delay commonly precede obvious chorea; NEHI-like lung disease may be recognized.
- **Early childhood:** most typical period for chorea onset.
- **Later childhood/adolescence:** later chorea onset is possible; compensated hypothyroidism may be detected.
- **Adulthood:** stable or improving chorea is common, but pulmonary fibrosis or carcinoma can emerge in a minority.

### Progression and course

There is no validated universal staging system. A useful clinical chronology is:

1. **Developmental/neonatal phase:** thyroid and pulmonary manifestations plus hypotonia.
2. **Early motor phase:** motor delay followed by chorea.
3. **Childhood consolidation:** chorea may increase or fluctuate while respiratory disease improves, persists, or evolves.
4. **Post-adolescent phase:** chorea usually stabilizes and may lessen; thyroid disease generally remains a management issue.
5. **Late pulmonary complications in susceptible individuals:** fibrosis or malignancy, not an obligatory end stage.

The disorder is **chronic lifelong at the genetic level**, but individual manifestations can improve. GeneReviews notes that chorea may progress into the second decade and thereafter remain static or rarely remit ([ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/)).

### Critical intervention windows

- Immediate neonatal respiratory support when severe lung disease is present.
- Early detection and treatment of congenital hypothyroidism to prevent avoidable neurodevelopmental injury.
- Early developmental and rehabilitative intervention for hypotonia and motor delay.
- Ongoing respiratory assessment after neonatal respiratory distress, because it predicts later respiratory symptoms.

---

## 9. Inheritance and Population

### Inheritance and counseling

- **Pattern:** autosomal dominant.
- **Origin:** inherited from an affected heterozygous parent or arising de novo.
- **Offspring risk:** an affected heterozygote has a **50%** probability of transmitting the variant with each pregnancy.
- **Expressivity:** markedly variable, including within families.
- **Penetrance:** a reliable overall percentage is not established. The full triad is clearly not fully penetrant; penetrance of at least one subtle manifestation may be higher than penetrance of clinically diagnosed disease.
- **Anticipation:** not established; there is no repeat-expansion mechanism.
- **Consanguinity:** not a risk mechanism for this dominant disorder.
- **Carrier frequency:** not applicable in the recessive-carrier sense.
- **Mosaicism:** parental blood testing can reduce the likelihood of inherited disease but does not absolutely exclude low-level somatic/gonadal mosaicism. An NKX2-1–specific recurrence rate after negative parental testing has not been established.

Prenatal testing and preimplantation genetic testing for a monogenic disorder are feasible when the familial pathogenic variant has been established. Severity cannot be reliably predicted from transmission of the variant alone.

### Epidemiology

- **Prevalence:** unknown; no robust cases-per-100,000 estimate is available.
- **Incidence:** unknown.
- More than 120 affected individuals had been identified in earlier GeneReviews-cited literature, and larger subsequent series have expanded the allelic spectrum. This is a count of reported cases, **not a prevalence estimate**.
- The 2026 registry’s 68 participants represent a multicenter study cohort, not the total number of known patients.

### Demographics and geography

- Reported internationally without a convincing geographic restriction.
- No well-established ethnic enrichment, founder population, or regional pathogenic variant distribution.
- No consistent male:female difference has been demonstrated. The registry contained 37 females among 68 participants, but this should not be interpreted as a population sex ratio.
- Reported ages range from infancy to older adulthood; published cohorts are enriched for children and young adults because of early neurologic and pulmonary ascertainment.

---

## 10. Diagnostics

### Diagnostic standard

There are no validated purely clinical diagnostic criteria. GeneReviews states:

> “The diagnosis of NKX2-1-related disorders is established in a proband with a heterozygous pathogenic variant in NKX2-1 identified by molecular genetic testing.”  
> —[ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/)

The classic triad is supportive but neither necessary nor sufficiently specific.

### Recommended genetic testing approach

1. **Consider the diagnosis** in:
   - Childhood chorea with hypotonia/motor delay, particularly with hypothyroidism or lung disease.
   - Unexplained severe neonatal respiratory distress with hypothyroidism or later chorea.
   - Familial pulmonary fibrosis or young-onset lung carcinoma accompanied by childhood chorea or congenital hypothyroidism.
   - Isolated apparent benign hereditary chorea.

2. **Perform *NKX2-1* sequence analysis**, usually through a single-gene test or an appropriate multigene panel.

3. **Perform deletion/duplication analysis** if sequencing is negative or if the phenotype strongly suggests NKX2-1 disease. This is essential because whole-gene deletions are an established cause.

4. **Use a broader panel, exome, or genome approach** when the presentation is nonspecific:
   - Chorea/neurodevelopmental panels.
   - Congenital hypothyroidism panels.
   - Childhood interstitial lung disease/surfactant-dysfunction panels.
   - Exome/genome testing for complex or undiagnosed presentations.

5. **Chromosomal microarray** is appropriate when a contiguous-gene deletion is suspected, when sequencing is negative with strong suspicion, or when additional congenital/developmental abnormalities suggest a larger copy-number variant.

6. **Confirm and interpret the result:**
   - Assess ACMG/AMP classification and current evidence.
   - Test parents where possible to determine inheritance and establish de novo status.
   - Use segregation cautiously because expression is variable.
   - Do not use a VUS as definitive confirmation.

### Utility and limitations of individual technologies

| Test | Utility |
|---|---|
| **Single-gene sequencing plus deletion/duplication analysis** | Usually the most direct approach when suspicion is high |
| **Gene panel** | Efficient when chorea, congenital hypothyroidism, or diffuse lung disease has several plausible genetic causes |
| **WES** | Useful for atypical or undiagnosed disease; may miss some copy-number, deep intronic, and regulatory lesions unless specifically analyzed |
| **WGS** | Can improve detection of some structural/noncoding lesions, but no added diagnostic yield specific to NKX2-1 has been quantified |
| **CMA** | Detects larger deletions involving *NKX2-1* and adjacent genes; may miss small intragenic variants |
| **Karyotype** | Not routinely useful because most causal lesions are submicroscopic |
| **FISH** | Mainly historical or targeted confirmation of a known deletion |
| **Mitochondrial DNA testing** | Not indicated for typical NKX2-1 disease |
| **Repeat-expansion testing** | Not part of routine NKX2-1 testing; may be appropriate for alternative chorea diagnoses |

### Clinical laboratory and functional evaluation

| Domain | Evaluation | Interpretation |
|---|---|---|
| **Thyroid** | TSH and free T4; age-appropriate neonatal screening and confirmatory testing | Elevated TSH with low free T4 supports overt primary hypothyroidism; elevated TSH with normal free T4 can represent compensated disease |
| **Thyroid imaging** | Ultrasound; nuclear medicine imaging only when clinically indicated | May show dysgenesis/hypoplasia, but relatively normal imaging does not exclude NKX2-1 disease |
| **Neurologic** | Standardized motor and movement examination, developmental assessment, ADHD/psychiatric screening when indicated | Quantifies functional burden and establishes a longitudinal baseline |
| **Brain MRI** | Mainly to exclude structural, metabolic, or acquired alternatives | No pathognomonic NKX2-1 imaging pattern; normal MRI is compatible with disease |
| **Respiratory** | Oxygen saturation, chest radiograph, pulmonary consultation; HRCT and pulmonary function testing when clinically indicated | May demonstrate neonatal lung disease, hyperinflation/NEHI-like disease, ILD, or fibrosis; no single imaging pattern is diagnostic |
| **Pulmonary function** | Spirometry, lung volumes, and diffusing capacity when age and condition permit | Useful for longitudinal assessment of older children and adults |
| **EEG/EMG/nerve conduction** | Not routine | Reserve for an independent seizure, neuromuscular, or other electrophysiologic question |
| **Lung biopsy/BAL** | Not routinely required once molecular diagnosis is established | Reserve for unresolved severe or atypical lung disease; histology can show ILD, neuroendocrine cell hyperplasia, fibrosis, or surfactant-dysfunction-related changes |
| **Tumor pathology** | Standard histology and immunohistochemistry when malignancy occurs | TTF-1 staining is a tumor lineage marker, not a germline diagnostic test |

No validated circulating protein, metabolite, surfactant, RNA, or imaging biomarker can substitute for molecular diagnosis.

### Differential diagnosis

| Presentation | Important alternatives | Distinguishing considerations |
|---|---|---|
| Childhood/familial chorea | *ADCY5*-related dyskinesia, *GNAO1*-related disorder, Huntington disease and other neurodegenerative choreas, Sydenham chorea, autoimmune/drug-induced chorea, Wilson disease in appropriate age groups | Paroxysmal/nocturnal pattern, severe developmental encephalopathy, acquired infectious/autoimmune context, psychiatric/cognitive progression, or HTT expansion suggest alternatives |
| Neonatal respiratory distress | Prematurity, infection, *SFTPB*, *SFTPC*, or *ABCA3*-related surfactant dysfunction, alveolar capillary dysplasia/*FOXF1*-related disease | Associated chorea/family history/hypothyroidism supports NKX2-1; severe isolated surfactant disease often requires broader testing |
| Congenital hypothyroidism | Common thyroid dysgenesis, *PAX8*, *TSHR*, *FOXE1*, and thyroid hormone synthesis defects | NKX2-1 testing is especially relevant when chorea/hypotonia or unexplained lung disease coexists |
| Childhood ILD/NEHI | Idiopathic NEHI, surfactant disorders, other genetic diffuse lung diseases | NKX2-1 is not the cause of most idiopathic NEHI; neurologic and thyroid findings increase suspicion |

### Omics-based diagnostics

RNA sequencing, proteomics, metabolomics, epigenomics, and liquid biopsy are **not established routine diagnostics** for this disorder. Tumor liquid biopsy, if performed for lung carcinoma, must not be confused with germline testing.

### Screening

- No general-population screening program is recommended.
- Standard newborn thyroid screening may detect some cases but can miss mild or compensated thyroid dysfunction.
- Cascade testing should be offered to at-risk relatives after identification of a familial pathogenic variant.
- Clinically unaffected relatives who carry the variant warrant baseline thyroid, neurologic, and respiratory assessment.
- No validated NKX2-1–specific population cancer-screening protocol exists.

---

## 11. Outcome and Prognosis

### Survival and mortality

- No reliable overall, 5-year, or 10-year survival estimates are available.
- Many individuals with mild neurologic and thyroid disease have a near-normal life expectancy.
- Severe neonatal respiratory disease can be fatal.
- Progressive pulmonary fibrosis and lung carcinoma can shorten survival in a minority.
- “Benign” applies to the typical nonprogressive chorea, not necessarily to the entire syndrome.

### Morbidity and disability

Major sources of disability include:

- Impaired gait, balance, handwriting, speech, and fine motor function.
- Early motor delay and need for developmental support.
- ADHD and other psychiatric comorbidity.
- Chronic oxygen use, exercise limitation, and recurrent hospitalization in pulmonary disease.
- Lifelong thyroid hormone monitoring.

There are no validated NKX2-1–specific disability or quality-of-life scores.

### Prognostic factors

The 2026 registry identified:

- **Neonatal respiratory distress** as a predictor of later respiratory symptoms.
- Greater abnormal involuntary-movement severity as a correlate of poorer manual and gross motor function.
- Hypotonia and untreated hypothyroidism as associations with more severe chorea.
- Several exploratory genotype–phenotype associations.

The abstract concludes:

> “Neonatal respiratory distress predicted later respiratory symptoms. Greater abnormal involuntary movement severity correlated with poorer manual and gross motor function.”

These findings support surveillance but do not constitute a validated prognostic calculator ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067339/)).

### Prognostic biomarkers and recovery

- No molecular prognostic biomarker has been validated.
- Chorea often stabilizes and can improve with age; complete remission is uncommon.
- Infant respiratory function frequently improves, but later respiratory symptoms remain possible.
- Hypothyroidism is usually biochemically correctable, although this does not cure the developmental disorder.
- Established pulmonary fibrosis generally has less recovery potential than infantile NEHI-like disease.

---

## 12. Treatment

There is **no curative or gene-directed treatment**. Management is multidisciplinary and directed at thyroid function, respiratory disease, movement symptoms, development, and psychiatric comorbidity.

### Pharmacotherapy and supportive interventions

| Manifestation | Intervention | Evidence, limitations, and adverse effects |
|---|---|---|
| Hypothyroidism | **Levothyroxine**, with pediatric/endocrine monitoring of TSH and free T4 | Standard treatment. Prevents consequences of hormone deficiency but does not reliably reverse chorea or lung disease. Excess replacement can cause symptoms and signs of hyperthyroidism |
| Functionally limiting chorea | Specialist trial of **levodopa** in selected patients | Benefit reported in some patients/series; response is variable and no controlled NKX2-1 response rate exists. Nausea, somnolence, behavioral effects, or dyskinesia can occur |
| Functionally limiting chorea | **Tetrabenazine** or another chorea-directed therapy in selected specialist settings | Off-label for NKX2-1 disease. Evidence is from small series and extrapolation. Tetrabenazine can cause somnolence, depression, parkinsonism, and other adverse effects |
| Mild chorea without functional impairment | Observation and rehabilitation rather than automatic drug treatment | Many patients do not require pharmacotherapy |
| Neonatal respiratory distress | Oxygen, ventilatory support, exogenous surfactant when clinically indicated, nutritional support, and management of pulmonary hypertension | Supportive neonatal care; response to surfactant or ventilation does not distinguish NKX2-1 disease from other causes |
| Chronic ILD/hypoxemia | Supplemental oxygen, pulmonary rehabilitation where appropriate, nutrition, treatment of intercurrent infection, and routine preventive respiratory care | Individualized; no controlled NKX2-1–specific drug regimen |
| Interstitial lung disease | Corticosteroids or other anti-inflammatory treatment only after specialist assessment | No convincing controlled evidence of a genotype-specific response; long-term toxicity may be substantial |
| Motor delay/hypotonia | Physical therapy, occupational therapy, developmental intervention | Aims to improve motor acquisition and independence |
| Speech/oromotor impairment | Speech and language therapy; feeding assessment where needed | Supports communication, feeding, and school participation |
| ADHD/psychiatric symptoms | Standard behavioral and pharmacologic management after appropriate assessment | No NKX2-1–specific treatment algorithm |
| Lung carcinoma | Standard stage- and histology-directed oncology treatment | No distinct NKX2-1 germline-specific chemotherapy, targeted therapy, or immunotherapy regimen has been established |

Management principles are summarized in [GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK185066/); treatment-response observations also derive from small clinical series such as Gras et al. ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/22735176/), PMID: **22735176**, October 2012).

### Surgical and interventional treatment

- Thyroid surgery is not a treatment for the underlying developmental disorder.
- Deep brain stimulation or other chorea surgery is not established for NKX2-1–related chorea.
- Lung transplantation is not a standard genotype-specific treatment; referral could only be considered individually for end-stage pulmonary disease using general transplant criteria.
- Lung cancer surgery or other intervention follows ordinary oncologic indications.

### Advanced and experimental therapeutics

No NKX2-1–specific clinical application was verified for:

- Gene replacement or gene editing.
- Viral-vector therapy.
- Antisense oligonucleotides, siRNA, or mRNA therapy.
- Stem-cell or other cell therapy.
- NKX2-1–targeted immunotherapy.
- Disease-modifying small molecules.

No NKX2-1–specific clinical-trial NCT identifier was verified. Experimental PAX8 rescue in a functional assay is **not a clinically available treatment**.

### Pharmacogenomics

There is no NKX2-1–specific pharmacogenomic dosing algorithm. Levothyroxine is adjusted by biochemical and clinical response. General prescribing precautions for any chorea medication—including relevant metabolic drug interactions—remain applicable but are not determined by the patient’s *NKX2-1* genotype.

### Suggested treatment strategy

1. Confirm the molecular diagnosis and assess all three organ systems.
2. Treat hypothyroidism promptly and monitor growth/development.
3. Stabilize neonatal or chronic pulmonary disease with pulmonary specialists.
4. Treat chorea pharmacologically only when functional burden justifies adverse-effect risk.
5. Provide physical, occupational, speech, educational, and psychological support.
6. Reassess respiratory symptoms over time, especially after neonatal respiratory distress.
7. Avoid smoking and evaluate pulmonary symptoms or radiographic abnormalities promptly; do not impose an unvalidated intensive cancer-screening regimen.

Candidate NCIT intervention labels for later mapping include **Levothyroxine Sodium; Levodopa; Tetrabenazine; Oxygen Therapy; Physical Therapy; Occupational Therapy; Speech Therapy; Pulmonary Rehabilitation; Genetic Counseling**.

---

## 13. Prevention

### Primary prevention

There is no vaccine, exposure avoidance strategy, diet, or medication that prevents occurrence of the germline disorder. Reproductive options after identification of a familial pathogenic variant include:

- Preconception genetic counseling.
- Prenatal diagnostic testing.
- Preimplantation genetic testing for a monogenic disorder.
- Donor gametes or adoption, according to family preferences.

These options require nondirective counseling because phenotype severity is unpredictable.

### Secondary prevention and early detection

- Early molecular testing in a compatible phenotype.
- Parental and cascade testing where appropriate.
- Baseline and periodic thyroid function testing.
- Early pulmonary evaluation of symptomatic individuals and careful follow-up after neonatal respiratory distress.
- Early developmental assessment and treatment of ADHD or other psychiatric symptoms.

### Tertiary prevention

- Thyroid hormone replacement to prevent hypothyroid complications.
- Rehabilitation to reduce falls and motor disability.
- Oxygen and nutritional support when indicated.
- Prompt treatment of respiratory infections.
- Routine immunizations according to age and chronic-lung-disease guidance; no NKX2-1–specific vaccine exists.
- Smoking avoidance and minimization of second-hand smoke.
- Prompt investigation of hemoptysis, unexplained radiographic lesions, progressive dyspnea, or other cancer warning signs.

No prophylactic medication or prophylactic organ surgery is recommended solely because of an *NKX2-1* pathogenic variant.

---

## 14. Other Species and Naturally Occurring Disease

### Taxonomy and natural disease

The established Mendelian disease is a human disorder. No well-validated naturally occurring companion-animal, livestock, or wildlife NKX2-1 brain–lung–thyroid syndrome was identified in the supplied evidence, and no breed-specific disorder can be asserted.

### Comparative biology

- The mouse ortholog **Nkx2-1/Nkx2.1** is highly relevant to developmental biology.
- Conservation of the homeodomain and its roles in forebrain, thyroid, and pulmonary organogenesis explains the value of mouse models.
- Severe null-mouse phenotypes should not be equated with human heterozygous disease.
- Fish and invertebrate NK2-family genes can help investigate conserved transcriptional functions but cannot reproduce the complete human brain–lung–thyroid phenotype; zebrafish, for example, do not model the mammalian pulmonary component.

### Transmission

There is no zoonotic potential, cross-species transmission, or infectious susceptibility dimension.

---

## 15. Model Organisms

### Mouse models

| Model | Main findings and applications | Recapitulation and limitations |
|---|---|---|
| **Homozygous Nkx2-1/Ttf1-null mouse** | Demonstrated that Nkx2-1 is essential for organogenesis of the thyroid, lung, ventral forebrain, and pituitary | Establishes developmental necessity but is much more severe than human heterozygous disease and does not model the usual lifelong clinical course |
| **Heterozygous or hypomorphic models** | Potentially useful for dosage sensitivity and motor/pulmonary investigation | Do not uniformly reproduce the complete human triad; phenotype depends on allele and genetic background |
| **Conditional/tissue-specific knockout models** | Allow separation of forebrain and pulmonary epithelial functions and avoid some limitations of global null lethality | Timing and cell specificity of deletion may differ from lifelong human haploinsufficiency |
| **Lung epithelial experimental systems** | Study surfactant gene regulation, epithelial differentiation, and pulmonary developmental mechanisms | Do not model chorea or thyroid disease and may not capture fibrosis/cancer predisposition |

The foundational null-mouse study was Kimura et al., “The T/ebp null mouse: thyroid-specific enhancer-binding protein is essential for the organogenesis of the thyroid, lung, ventral forebrain, and pituitary,” *Genes & Development*, January 1996 ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/8557195/), PMID: **8557195**).

### Cellular and in vitro models

Patient-variant expression constructs and transcriptional reporter assays have been used to assess:

- DNA binding and transactivation.
- Promoter-specific effects.
- Functional interaction with PAX8.
- Consequences of selected missense variants.

These systems provide **variant-level functional evidence**, but a reporter defect does not by itself predict clinical severity. Carré et al. provide an important example, including experimental PAX8 rescue in one case ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/19318404/), PMID: **19318404**).

### iPSC, organoid, and other model systems

No widely validated patient-derived iPSC, cerebral organoid, lung organoid, or multi-organ system that reproduces the complete human disorder was established in the supplied evidence. Such models could eventually address:

- Cell-type-specific transcriptional responses.
- Human basal-ganglia development.
- Pulmonary epithelial and surfactant abnormalities.
- Variant-specific functional rescue.

Until then, they should not be cited as established disease models.

### Research resources

Relevant model resources include MGI, IMSR, IMPC, and mouse repositories for available alleles. Each allele should be evaluated for zygosity, deletion timing, genetic background, perinatal survival, and whether heterozygotes were actually phenotyped.

---

## Ontology Mapping Note

The only disease ontology CURIE explicitly verified in the supplied records is:

- `MONDO:0100520 (NKX2-1 related choreoathetosis and congenital hypothyroidism with or without pulmonary dysfunction)`

To avoid inventing identifiers, numeric HPO, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, and HGNC CURIEs have not been supplied from memory. The labels identified above are candidate concepts for lookup and validation before knowledge-base import. The HGNC-approved gene symbol **NKX2-1** is verified by the supplied OMIM record.

---

## Key References

1. **NKX2-1-Related Disorders. GeneReviews.** Clinical characteristics, diagnosis, management, surveillance, and historical phenotype frequencies. [ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK185066/).

2. **International Registry of NKX2-1-Related Disorders: Clinical, Genetic, and Imaging Perspectives.** *Movement Disorders*, **2026**. Sixty-eight-person multicenter cross-sectional study; current clinical and genotype–phenotype evidence. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067339/).

3. **ClinGen gene–disease validity curation.** Autosomal dominant *NKX2-1* relationship classified **Definitive**, **27 July 2023**. [clinicalgenome.org](https://search.clinicalgenome.org/kb/conditions/MONDO:0100520).

4. **Krude H, et al.** “Choreoathetosis, hypothyroidism, and pulmonary alterations due to human NKX2-1 haploinsufficiency.” *Journal of Clinical Investigation*, **February 2002**. PMID: **11854319**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/11854319/).

5. **Breedveld GJ, et al.** “Mutations in TITF-1 are associated with benign hereditary chorea.” *Human Molecular Genetics*, **April 2002**. PMID: **11971878**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/11971878/).

6. **Carré A, et al.** “Five new TTF1/NKX2.1 mutations in brain-lung-thyroid syndrome: rescue by PAX8 synergism in one case.” *Human Molecular Genetics*, **June 2009**. PMID: **19318404**. Human genetics and in vitro functional evidence. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/19318404/).

7. **Gras D, et al.** “Benign hereditary chorea: phenotype, prognosis, therapeutic outcome, and long term follow-up in a large series with new mutations in the TITF1/NKX2-1 gene.” *Journal of Neurology, Neurosurgery & Psychiatry*, **October 2012**. PMID: **22735176**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/22735176/).

8. **Hamvas A, et al.** “Heterogeneous pulmonary phenotypes associated with mutations in the thyroid transcription factor gene NKX2-1.” *Chest*, **September 2013**. PMID: **23538261**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/23538261/).

9. **Thorwarth A, et al.** “Comprehensive genotyping and clinical characterisation reveal 27 novel NKX2-1 mutations and expand the phenotypic spectrum.” *Journal of Medical Genetics*, **June 2014**. PMID: **24714694**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/24714694/).

10. **Kimura S, et al.** “The T/ebp null mouse: thyroid-specific enhancer-binding protein is essential for the organogenesis of the thyroid, lung, ventral forebrain, and pituitary.” *Genes & Development*, **January 1996**. PMID: **8557195**. Mouse developmental evidence. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/8557195/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.