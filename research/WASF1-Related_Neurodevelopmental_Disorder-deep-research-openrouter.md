---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T12:16:23.414327'
end_time: '2026-12-15T12:17:56.750084'
duration_seconds: 93.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: WASF1-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0032876
  category: Mendelian
  causal_genes: WASF1
  omim_id: OMIM:618707
  synonyms: NEDALVS
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797354984-tpkJxpcrla6crRj5fQNJ
run_metadata:
  web_search: true
  upstream_provider: Inferact vLLM
  usage:
    prompt_tokens: 9408
    completion_tokens: 25975
    total_tokens: 35383
    cost: 0.285566
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.278566
      upstream_inference_prompt_cost: 0.018816
      upstream_inference_completions_cost: 0.25975
    completion_tokens_details:
      reasoning_tokens: 15647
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
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  service_unreachable: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** WASF1-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0032876 (if available)
- **Causal gene(s):** WASF1
- **OMIM:** OMIM:618707
- **Synonyms:** NEDALVS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **WASF1-Related Neurodevelopmental Disorder** covering all of the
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

# WASF1-Related Neurodevelopmental Disorder: Disease Characteristics Report

**WASF1-related neurodevelopmental disorder is caused by heterozygous pathogenic variants in _WASF1_**—WAS protein family member 1, encoding WAVE1; gene OMIM \*605035. The disorder is an autosomal dominant Mendelian neurodevelopmental condition, with all patients in the two foundational clinical series having **de novo** variants. Its principal manifestations are developmental delay/intellectual disability, markedly impaired or absent expressive language, autistic features, hypotonia and motor impairment, and variable epilepsy. The preferred OMIM disease name is **neurodevelopmental disorder with absent language and variable seizures (NEDALVS; OMIM #618707)**, also called **Ito–Raymond syndrome**. ([omim.org](https://www.omim.org/entry/618707); [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/30057030/))

**Evidence scope.** The clinical evidence is exceptionally limited: five unrelated adults in the 2018 discovery study and six additional individuals—including monozygotic twins—in the 2021 phenotypic expansion. These reports supply patient-level case-series evidence, while OMIM and KEGG supply aggregated disease-level summaries; none is an EHR-derived population study. The supplied search did not identify a newer 2023–2024 WASF1-specific cohort, natural-history study, or treatment trial, so no recent advance is inferred beyond these sources.

**Ontology identifier note.** `MONDO:0032876 (WASF1-related neurodevelopmental disorder)` is the user-supplied MONDO mapping and was not independently re-resolved. The supplied sources did not expose HPO, GO, CL, UBERON, NCIT, HGNC, or NCBITaxon numeric identifiers. Accordingly, candidate ontology **labels** are suggested below without guessed CURIEs; identifiers should be resolved against current ontology releases before database ingestion.

---

## 1. Disease Information

### Overview

NEDALVS is a rare, genetically determined developmental encephalopathy. It is not characterized by a consistent malformation pattern or diagnostic brain-imaging signature. Instead, the combination of:

- early developmental delay;
- usually severe intellectual disability, although milder impairment is now documented;
- absent or very limited speech in many patients;
- autistic behavior;
- hypotonia and delayed or absent independent walking;
- childhood-onset seizures in most reported patients; and
- a de novo heterozygous _WASF1_ variant

should prompt consideration of the diagnosis.

The discovery paper stated:

> “using exome sequencing and whole-genome sequencing, we identified three de novo truncating mutations in WAS protein family member 1 (WASF1) in five unrelated individuals with moderate to profound intellectual disability with autistic features and seizures.”  
> —Ito et al., 2018 ([cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30194-0); PMID: **30057030**)

The 2021 expansion demonstrated that the phenotype is not invariably severe-to-profound:

> “We demonstrate a broader spectrum of neurodevelopmental impairment including more mildly affected individuals.”  
> —*Expansion of the Genotypic and Phenotypic Spectrum of WASF1-Related Neurodevelopmental Disorder*, 2021 ([mdpi.com](https://www.mdpi.com/2076-3425/11/7/931))

### Identifiers and nomenclature

| Resource | Identifier or name | Comment |
|---|---|---|
| OMIM phenotype | **OMIM #618707** | Neurodevelopmental disorder with absent language and variable seizures; NEDALVS |
| OMIM gene | **OMIM \*605035** | _WASF1_ |
| MONDO | **MONDO:0032876** | User-supplied mapping |
| KEGG DISEASE | **H03010** | NEDALVS entry |
| Chromosomal locus | **6q21** | As listed by OMIM |
| ICD-11 | **LD90.Y** | Cross-referenced by KEGG; this should not be interpreted as a uniquely specific WASF1 code |
| Reference transcript used in the 2021 report | **NM_003931.2** | Used for sequence-variant nomenclature |
| Orphanet, disease-specific ICD-10, and MeSH identifiers | **Not verified in the supplied sources** | No identifier should be inferred |

Sources: [omim.org](https://www.omim.org/entry/618707), [omim.org](https://www.omim.org/entry/605035), and [kegg.jp](https://www.kegg.jp/entry/H03010).

### Synonyms

- WASF1-related neurodevelopmental disorder
- Neurodevelopmental disorder with absent language and variable seizures
- NEDALVS
- Ito–Raymond syndrome
- WASF1-related intellectual disability with seizures, descriptive rather than a separately established disease

---

## 2. Etiology

### Primary causal factor

The cause is a **heterozygous constitutional pathogenic variant affecting _WASF1_**, including:

1. C-terminal nonsense or frameshift variants;
2. missense variants clustered at or near the end of the WH1 domain; and
3. a partial _WASF1_ deletion reported as a de novo copy-number variant in monozygotic twins.

All patients in both clinical series had de novo variants. The 2021 authors concluded:

> “This report adds further evidence that de novo variants in WASF1 cause an autosomal dominant NDD.”  
> ([mdpi.com](https://www.mdpi.com/2076-3425/11/7/931))

### Genetic risk factors

- **Causal variants:** the variants detailed in Section 4.
- **Family history:** usually absent in the published cases because the variants arose de novo. A positive family history is therefore not required.
- **Inherited susceptibility loci or polygenic risk:** none established.
- **Modifier genes:** none established.
- **Parental age, sex, ethnicity, or geographic ancestry as risk factors:** not studied in these small cohorts.
- **Consanguinity:** no special role is expected for a de novo autosomal dominant disorder, and none was demonstrated.

### Environmental, infectious, and lifestyle risk factors

No toxin, occupational exposure, dietary factor, infection, medication exposure, or lifestyle behavior has been shown to cause NEDALVS or modify its expression. Seizures, feeding problems, or recurrent infections in affected individuals should not be mistaken for evidence that environmental exposures caused the underlying disorder.

### Protective factors and gene–environment interactions

- No protective _WASF1_ allele, modifier allele, or resilience genotype has been reported.
- No diet, supplement, lifestyle intervention, or environmental exposure has been shown to prevent the disorder or reduce penetrance.
- No formal gene–environment interaction study was identified.
- Early developmental therapy and appropriate seizure management may improve function or reduce complications, but there is no evidence that they alter the underlying genetic lesion or prevent disease occurrence.

---

## 3. Phenotypes

The frequencies below are **descriptive counts within very small case series**, not validated population frequencies. The two reports should not be used to derive precise penetrance or prevalence estimates. Candidate HPO labels are supplied without numeric IDs for the reason given above.

| Phenotype domain | Characteristics, onset, severity, and course | Reported frequency | Functional and quality-of-life impact | Candidate HPO labels |
|---|---|---|---|---|
| **Development and cognition** | Developmental impairment becomes evident in infancy or early childhood. Severity ranges from relatively mild global delay to profound intellectual disability. In the 2021 cohort, one 32-month-old child had visual-motor/problem-solving and language developmental quotients of 77% and 72%, respectively. Among the other five, one had moderate and four severe-to-profound ID. | 2018: 5/5 had moderate-to-profound impairment in the abstract; OMIM summarizes these adults as severe-to-profound. 2021: 6/6 had GDD or ID. | Ranges from need for special educational support to lifelong dependence for communication, self-care, and safety. | Global developmental delay; Intellectual disability; Moderate intellectual disability; Severe intellectual disability; Profound intellectual disability |
| **Speech and language** | Often the most disabling feature. Speech may remain absent into adulthood, although some patients can say a few words. A milder 2021 patient used jargon, 50–100 words, and two-word phrases at 32 months. | 2018: absent language in all five, with occasional few words. 2021: five patients had no spontaneous, specific spoken words; one younger, milder patient had phrase speech. | Severe limitation of expressive communication and social participation; augmentative and alternative communication may be important, although its efficacy has not been studied specifically in NEDALVS. | Absent speech; Delayed speech and language development; Impaired expressive language |
| **Autism and behavior** | Autistic features were characteristic of the original cohort and described as nearly universal in 2021. Repetitive midline hand movements and hand-wringing can mimic Rett-spectrum disorders. Aggression, anxiety, abnormal pain threshold, and self-injury occur variably. | 2021: repetitive hand movements 3/6; aggression 3/6; anxiety 1/6. 2018: autistic features in all five; abnormal pain threshold and automutilation in some. | May interfere with learning, sleep, caregiving, and safety. Self-injury and aggression can add substantial caregiver burden. No standardized behavioral-quality-of-life results were reported. | Autistic behavior; Stereotypy; Hand-wringing; Aggressive behavior; Anxiety; Self-mutilation; Abnormal pain threshold |
| **Hypotonia and motor development** | Hypotonia is common and often early. Motor severity ranges from delayed independent walking to nonambulation. One 2021 patient was only beginning to crawl at age four. Spasticity and dystonia occurred in one patient. | 2021: hypotonia 6/6; three patients walked independently at 2–3 years; the twins could not walk independently for long distances. 2018: four had delayed motor skills/walking, sometimes up to age 10; one was nonambulant at age 23. | Can restrict mobility, independent living, feeding, and daily care. No evidence establishes primary muscle degeneration. | Hypotonia; Delayed gross motor development; Delayed ability to walk; Abnormal gait; Spasticity; Dystonia |
| **Epilepsy** | Usually begins in childhood when present. Semiology is heterogeneous, including generalized, focal, tonic, myoclonic, reflex seizures, and infantile spasms. Seizures are episodic; their long-term remission or refractoriness has not been defined. | 2018: 4/5. 2021: 5/6. Descriptively, 9/11 individuals across the two reports had seizures. Seizure-type counts in 2021 were not necessarily mutually exclusive. | May cause injury, hospitalization, medication burden, and additional limitation of development and independence. | Seizure; Generalized tonic-clonic seizure; Tonic seizure; Focal-onset seizure; Reflex seizure; Myoclonic seizure; Infantile spasms |
| **EEG abnormalities** | Among 2021 patients with epilepsy, EEG showed slowing and focal and/or generalized epileptiform activity. EEG is supportive but not disease-specific. | Exact denominator for each EEG pattern was not provided. | Helps characterize epilepsy but has no established prognostic value for NEDALVS. | EEG abnormality; EEG with generalized epileptiform discharges; EEG with focal epileptiform discharges |
| **Developmental regression/course** | No participant in the 2021 series had developmental regression. This supports a nonregressive course in that cohort but does not prove that regression never occurs. | Regression 0/6 in 2021. | Helps distinguish the condition from some regressive developmental encephalopathies, although diagnosis remains molecular. | No regression-specific HPO term is suggested without ontology verification |
| **Brain MRI** | Frequently normal or nonspecifically abnormal. Original findings included enlarged ventricles and mild Sylvian atrophy; no consistent malformation or neurodegenerative pattern was identified. | 2018: normal 2/5, enlarged ventricles 2/5, mild Sylvian atrophy 1/5. 2021: normal 3/6 and nonspecific abnormalities 3/6. | MRI mainly excludes alternative structural causes; it is not a reliable diagnostic biomarker. | Ventriculomegaly; Cerebral atrophy, only where clinically and anatomically appropriate |
| **Ocular manifestations** | Strabismus is recurrent. Other reported features include deep-set eyes, gray sclera, exophthalmia, optic atrophy, and vision loss, without a consistent ocular pattern. | 2021: strabismus 3/6; one patient also had optic atrophy. 2018: mild ocular anomalies in several patients and vision loss in one. | Visual impairment or abnormal ocular alignment can compound communication and motor disability. | Strabismus; Optic atrophy; Visual impairment; Deeply set eye |
| **Growth, feeding, and endocrine features** | Variable rather than defining. Failure to thrive, short stature, feeding difficulties, growth hormone deficiency, hypothyroidism, and precocious puberty have been reported. | 2021: failure to thrive 2/6; short stature 2/6; growth hormone deficiency, hypothyroidism, and precocious puberty each 1/6. | Feeding/growth problems may require nutritional surveillance; endocrine abnormalities may require separate treatment. | Failure to thrive; Short stature; Feeding difficulties; Growth hormone deficiency; Hypothyroidism; Precocious puberty |
| **Other systemic findings** | Variable skeletal findings include joint hypermobility, ankle valgus, pes planus, short toes, and long tapered fingers. Constipation, recurrent urinary tract infections, nipple anomalies, and vasomotor instability have also been reported. | Mostly variable findings in the original five adults; vasomotor instability occurred in both 2021 twins. | May affect mobility, comfort, nutrition, and medical-care needs. Recurrent urinary infection is not evidence of a primary immune defect. | Joint hypermobility; Pes planus; Constipation; Recurrent urinary tract infections |
| **Dysmorphism and congenital anomalies** | Mild midfacial or ocular findings were described originally, but there is no recognizable facial gestalt. The 2021 patients had neither congenital anomalies nor consistent dysmorphic features. | No reliable frequency. | Physical appearance is not sufficiently specific for diagnosis. | Midface retrusion or related terminology should only be applied after case-level review |

### Quality-of-life evidence

No EQ-5D, SF-36, PROMIS, caregiver-burden, or disease-specific quality-of-life study was identified. Statements about communication, mobility, independence, and caregiver burden are therefore **clinical inferences from the phenotypes**, not measured patient-reported outcomes.

---

## 4. Genetic and Molecular Information

### Causal gene

- **Gene:** _WASF1_
- **Approved symbol:** WASF1, as indicated in the OMIM gene record
- **Protein:** WAVE1, a component of the WAVE complex
- **Gene OMIM:** \*605035
- **Disease OMIM:** #618707
- **Inheritance:** autosomal dominant
- **Location:** 6q21

The protein normally participates in Rac-GTPase-linked regulation of actin polymerization. The discovery abstract states:

> “WASF1, also known as WAVE1, is part of the WAVE complex and acts as a mediator between Rac-GTPase and actin to induce actin polymerization.”  
> ([cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30194-0))

### Published disease-associated variants

The table summarizes evidence in the clinical papers; it is **not a fresh ACMG/AMP classification or a current ClinVar assertion**.

| Variant | Type and location | Patients/evidence | Functional interpretation |
|---|---|---|---|
| **c.1516C>T; p.Arg506Ter**, also p.R506*/R506X | Nonsense; C-terminal region affecting the actin-binding WCA region | Three unrelated patients in 2018; recurrent in patient P3 in 2021. Original variants were de novo and absent from gnomAD at that time. | Predicted to disrupt WCA. Fibroblasts from two patients had approximately 50% residual wild-type WASF1 and a variable smaller amount of truncated protein, arguing against simple complete protein loss for this allele. |
| **c.1558C>T; p.Gln520Ter** | Nonsense; C-terminal WCA region | One patient in the 2018 series | Predicted partial or full WCA disruption; no variant-specific functional assay reported separately. |
| **c.1482delinsGCCAGG; p.Ile494MetfsTer23** | Frameshift deletion-insertion; C-terminal region | One patient in the 2018 series | Predicted partial or full WCA disruption. |
| **Partial deletion of _WASF1_** | Intragenic/partial-gene copy-number variant | De novo in monozygotic twin sisters in 2021; coordinates and precise breakpoints were not supplied in the abstract-level evidence | Establishes a structural-variant route to disease, but its protein-level consequence was not functionally characterized. |
| **c.514A>G; p.Lys172Glu**, p.K172E | Missense; at or near the end of the WH1 domain | Patient P4 in 2021, who was comparatively mildly affected | Disease-associated in the report; biochemical consequence and current ACMG classification not independently established. |
| **c.483G>T; p.Trp161Cys**, p.W161C | Missense; WH1-region variant | Patient P5 in 2021 | Functional consequence not established. |
| **c.481T>A; p.Trp161Arg**, p.W161R | Missense; affects the same residue as W161C | Patient P6 in 2021, who had severe motor disease and infantile spasms | Functional consequence not established; recurrence at the residue supports further investigation but does not by itself prove a genotype–severity relationship. |

Sources: [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/30057030/) and [mdpi.com](https://www.mdpi.com/2076-3425/11/7/931).

### Variant interpretation and population frequency

- The three original truncating alleles were identified by exome or genome sequencing, confirmed by Sanger sequencing, occurred de novo, and were absent from gnomAD at the time of the 2018 study.
- Current population frequencies for every allele, and current ClinVar review status, were not established by the supplied search. Absence from gnomAD in 2018 should not be represented as a permanent database assertion.
- No splice-site variant, recurrent inherited founder allele, or common susceptibility allele was reported.
- The published variants are constitutional disease variants, not somatic cancer-driver findings.
- **Loss of function versus altered function:** simple haploinsufficiency has not been established as the universal mechanism. The retained wild-type and truncated protein in R506X fibroblasts favors altered protein function for that allele, but dominant-negative activity, gain of function, and partial loss of function have not been quantitatively distinguished.
- No genotype–phenotype algorithm can yet predict language, ambulation, seizure risk, or survival from variant type or domain.

### Modifiers, epigenetics, and chromosomal abnormalities

- **Modifier genes:** none reported.
- **DNA methylation, histone modification, chromatin, or epigenetic signature:** none reported.
- **Large chromosomal abnormalities:** no recurrent aneuploidy, translocation, or inversion is associated with NEDALVS. The relevant structural finding is the de novo partial _WASF1_ deletion in the twins.
- **Somatic mosaicism:** not characterized in the published patients.

---

## 5. Environmental Information

There is no established environmental form of NEDALVS.

- **Toxins/radiation/pollution/occupational exposures:** no demonstrated association.
- **Smoking, diet, exercise, alcohol, or other lifestyle factors:** no demonstrated causal or modifying effect.
- **Infectious agents:** no bacterium, virus, fungus, or parasite causes or triggers the genetic disorder.
- **Recurrent urinary tract infections:** reported as variable clinical comorbidity, not evidence of infection-driven etiology or immunodeficiency.
- **Seizure precipitants:** one patient had reflex seizures, but this does not establish an environmental cause of the underlying epilepsy.

No environmental intervention has been shown to prevent _WASF1_-related disease.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A de novo heterozygous _WASF1_ sequence variant or partial deletion** creates one abnormal _WASF1_ allele; this is **demonstrated in patients**.

2. **The lesion branches by variant class:**
   - **Branch A—C-terminal truncating variant:** the nonsense or frameshift lesion is predicted to **lead to** partial or complete disruption of the C-terminal actin-binding WCA region. This prediction is supported by variant location and, for R506X, detection of truncated protein.
   - **Branch B—WH1-region missense variant:** W161C, W161R, or K172E **results in** an amino-acid substitution near the WH1 domain. The effect on WAVE-complex assembly, protein stability, localization, or actin regulation is **not yet demonstrated**.
   - **Branch C—partial _WASF1_ deletion:** the deletion **results in** loss of part of one allele. Its precise transcript and protein consequences are **not established**.

3. **For the R506X C-terminal variant, the abnormal allele leads to an altered cellular protein state:** patient fibroblasts retained approximately 50% wild-type WASF1 and a variable lesser amount of truncated protein. This is **human in-vitro evidence** and argues against complete absence of WASF1 protein as the sole explanation. ([omim.org](https://www.omim.org/entry/618707))

4. **The altered protein state results in defective actin remodeling and abnormal lamellipodium formation at the cell periphery**, demonstrated in patient fibroblasts. The discovery abstract summarizes this as:
   > “Functional studies using fibroblast cells from two affected individuals with the c.1516C>T mutation showed a truncated WASF1 and a defect in actin remodeling.”  
   > ([cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30194-0))

5. **The same patient-fibroblast pathway branches to mitochondrial morphology:** defective actin remodeling was accompanied by elongated mitochondria, suggesting disturbance of the normal mitochondrial fission/fusion balance. This is **demonstrated as a cellular association**, but a primary mitochondrial metabolic disorder or a causal contribution to the neurological phenotype has **not** been demonstrated.

6. **Disrupted WAVE1-dependent actin regulation is inferred to perturb development of the nervous system.** WAVE1 normally links Rac-GTPase/WAVE-complex signaling to actin polymerization, making abnormal neuronal cytoskeletal development biologically plausible. However, the supplied studies did not examine patient neurons, brain organoids, synapses, or developing brain tissue; this neuronal step is therefore **inferred, not demonstrated**.

7. **The inferred neurodevelopmental defect results in the clinical developmental branch:** global developmental delay, intellectual disability, impaired speech, autistic behavior, hypotonia, and delayed or absent ambulation. The association between _WASF1_ variants and these manifestations is clinically established, but the intermediate neuronal events remain unresolved.

8. **A separate, incompletely understood network branch results in epilepsy:** altered brain development is presumed to produce abnormal network excitability and variable seizure semiology. No study in the supplied evidence directly measured cortical excitability, synaptic transmission, or an epileptogenic circuit in a WASF1 model.

### Upstream versus downstream processes

- **Upstream:** the de novo _WASF1_ lesion and its allele-specific effects on transcript/protein structure.
- **Intermediate:** altered WAVE-actin biology, truncated protein, abnormal lamellipodia, and altered mitochondrial morphology.
- **Downstream:** presumed abnormal nervous-system development, followed by cognitive, language, motor, behavioral, and seizure phenotypes.
- **Not established:** neurodegeneration, chronic inflammation, autoimmunity, oxidative tissue injury, fibrosis, apoptosis, a metabolic enzyme deficiency, or an ion-channel defect.

### Molecular profiling and advanced technologies

- **Protein analysis:** Western blotting of patient fibroblasts is the principal published protein-level evidence.
- **Transcriptomics, proteomics, metabolomics, lipidomics:** no disease-specific datasets were identified.
- **Single-cell or spatial transcriptomics:** none identified.
- **Patient iPSC neurons or cerebral organoids:** none described in the supplied primary reports.
- **CRISPR/RNAi screens or multi-omics integration:** none identified.
- **Metabolic significance of elongated mitochondria:** mitochondrial morphology alone does not demonstrate impaired oxidative phosphorylation or a metabolite biomarker.

### Candidate ontology labels, without unverified IDs

- **GO biological-process candidates:** actin polymerization; actin cytoskeleton organization; lamellipodium assembly; mitochondrial fission; mitochondrial fusion; nervous system development—the last being an inferred disease-relevant process.
- **GO cellular-component candidates:** WAVE regulatory complex; actin cytoskeleton; lamellipodium; mitochondrion.
- **CL candidates:** fibroblast for the demonstrated experimental cell type; neuron only as an inferred disease-relevant cell population, not as a directly studied patient cell type.

---

## 7. Anatomical Structures Affected

### Organ and system level

| Level | Involvement |
|---|---|
| **Primary** | The nervous system is unequivocally affected clinically, producing global developmental impairment, absent/limited language, autistic behavior, motor disability, and seizures. |
| **Brain structure** | No consistent focal lesion or malformation. MRI may be normal, show ventriculomegaly, mild atrophy, or nonspecific abnormalities. |
| **Motor system** | Hypotonia, gait abnormality, poor balance, delayed walking, and occasionally spasticity/dystonia. Primary skeletal-muscle pathology has not been demonstrated. |
| **Ocular system** | Variable strabismus, optic atrophy, other ocular findings, and occasional vision loss. |
| **Secondary systems** | Variable feeding/growth, endocrine, gastrointestinal, urinary, and skeletal manifestations. These are not universal and do not define the core disorder. |

### Tissue, cell, and subcellular localization

- The critical human disease cell populations have not been mapped. Neurons and neural developmental circuits are plausible but were not directly examined.
- Patient-derived **fibroblasts** are an experimental system, not evidence that skin is clinically affected.
- Subcellular findings implicate the peripheral actin cytoskeleton/lamellipodia and mitochondrial morphology.
- There is no established unilateral or asymmetric anatomical pattern. Focal seizures or focal EEG abnormalities in individual patients do not establish a consistent lateralized lesion.

Candidate UBERON labels, pending ID verification, include **nervous system**, **brain**, **eye**, **skeletal system**, **gastrointestinal tract**, **urinary tract**, and **endocrine system**. The latter five represent variable rather than obligatory involvement.

---

## 8. Temporal Development

### Onset

- The causal variant is constitutional, but symptoms should not automatically be coded as congenital onset.
- Developmental delay and hypotonia generally become apparent in **infancy or early childhood**, with an insidious developmental rather than acute onset.
- Epilepsy, when present, commonly begins in **childhood**; infantile spasms demonstrate that onset can occur early in infancy.
- No adult-onset form has been described.

### Progression and course

- NEDALVS is best regarded as a **chronic, lifelong neurodevelopmental disorder**, not an episodic systemic disease.
- Developmental impairments persisted into adulthood in the original five patients.
- None of the six patients in the 2021 cohort had regression, but this is insufficient to declare the disorder universally nonprogressive.
- Motor and cognitive severity vary substantially. Some patients acquire independent walking and phrase speech; others remain nonverbal or nonambulant.
- Seizures follow an episodic course, but seizure remission, relapse, and treatment resistance have not been systematically studied.
- There are no validated early/intermediate/advanced stages, remission criteria, or disease-duration scales.
- No genetically defined critical treatment window has been established. Early diagnosis and developmental intervention are reasonable general practices, not proven methods of altering the molecular disease course.

---

## 9. Inheritance and Population

### Inheritance and expression

- **Pattern:** autosomal dominant.
- **De novo occurrence:** all patients in both foundational series had de novo variants.
- **Penetrance:** cannot be calculated from affected-only case series. It should not be labeled “complete” on the present evidence.
- **Expressivity:** clearly variable, ranging from milder global delay with phrase speech to profound intellectual disability, absent speech, nonambulation, and severe epilepsy.
- **Anticipation:** not reported and not expected from the currently known variant mechanism.
- **Germline/gonadal mosaicism:** not demonstrated in the supplied reports, but it cannot be excluded in recurrence counseling.
- **Founder effects:** none reported.
- **Consanguinity:** no established role.
- **Carrier frequency:** not estimated; the concept is of limited use for a severe, predominantly de novo dominant condition.

### Epidemiology and demographics

- **Prevalence:** unknown.
- **Incidence:** unknown.
- **Published-case counts:** the 2018 and 2021 reports together describe 11 affected individuals—five unrelated adults plus six additional individuals—in approximately 10 families. This is a literature count, not an estimate of all diagnosed or living patients.
- **Sex ratio:** not reliably estimable.
- **Ethnic or geographic enrichment:** none demonstrated. International ascertainment and GeneMatcher/Matchmaker Exchange recruitment do not provide population denominators.
- **Age distribution:** reported patients include young children and adults aged 21–30 years at publication; this demonstrates observation across age groups but not a population age distribution.

---

## 10. Diagnostics

### Diagnostic approach

There are no validated clinical diagnostic criteria based solely on phenotype. Diagnosis should combine a compatible neurodevelopmental presentation with molecular identification of a disease-causing _WASF1_ variant.

A practical approach is:

1. **Trio-based exome or genome sequencing**, or a comprehensive developmental-delay/intellectual-disability/epilepsy panel that includes _WASF1_, with careful assessment of sequence variants.
2. **Deletion/duplication analysis**, either through validated exome/genome CNV calling, chromosomal microarray, or another appropriate method. This matters because exome sequence analysis alone could miss the partial-gene deletion found in the twins.
3. **Parental testing** to establish whether the variant is de novo and to assist interpretation and recurrence counseling.
4. **Variant interpretation under current ACMG/AMP principles**, integrating de novo status, population frequency, gene/disease validity, variant type, and any functional evidence. Published disease association should not be substituted for a current laboratory classification.
5. **Single-gene or targeted familial-variant testing** when a familial variant is already known or when a laboratory has a specific validated indication.

The original study directly supports exome/genome utility:

> “The mutations, which were found by whole-exome or whole-genome sequencing and confirmed by Sanger sequencing, were not present in the gnomAD database.”  
> —OMIM summary of Ito et al. ([omim.org](https://www.omim.org/entry/618707))

### Utility and limitations of specific tests

| Test | Role in NEDALVS |
|---|---|
| **WES** | Demonstrated utility for SNVs and small indels; CNV sensitivity depends on the analytical pipeline. |
| **WGS** | Demonstrated utility in the discovery study and can potentially detect SNVs and structural/CNV lesions in one assay, subject to pipeline validation. |
| **Gene panel** | Appropriate if it includes _WASF1_ and adequate deletion/duplication analysis; panel content varies by laboratory. |
| **Chromosomal microarray** | Can detect a sufficiently large partial-gene deletion; resolution may not detect very small intragenic events. |
| **Single-gene sequencing** | Useful for targeted confirmation or known familial variants, but sequencing alone is incomplete without deletion/duplication analysis. |
| **Karyotyping** | Not a primary test for the small variants reported; no recurrent large cytogenetic rearrangement defines NEDALVS. |
| **FISH** | Potentially useful only for targeted confirmation of a suitably large deletion; not a standard first-line diagnostic test. |
| **Mitochondrial DNA testing** | No WASF1-specific indication; elongated mitochondria in fibroblasts do not make this a primary mtDNA disorder. |
| **Repeat-expansion testing** | No indication based on the established mechanism. |
| **RNA sequencing, epigenomics, proteomics, metabolomics, or liquid biopsy** | No validated diagnostic role. |

### Supportive clinical investigations

- **EEG:** indicated when seizures are suspected; findings include slowing and focal or generalized epileptiform activity but are not pathognomonic.
- **Brain MRI:** useful for characterizing abnormalities and excluding alternative structural causes; normal MRI does not exclude NEDALVS.
- **Blood/urine metabolic tests:** no diagnostic biomarker has been established.
- **Biopsy/histopathology:** not required for diagnosis. Fibroblast studies were research assays.
- **Additional testing:** feeding, growth, endocrine, ophthalmologic, gastrointestinal, and urinary evaluation should be guided by symptoms rather than performed as a uniform diagnostic panel.

### Differential diagnosis

The differential is broad and includes other severe developmental encephalopathies with absent speech, hypotonia, autistic behavior, stereotypies, and seizures.

- **MECP2-related Rett-spectrum disease:** considered because of midline hand stereotypies and hand-wringing. Three 2021 patients underwent _MECP2_ sequencing with normal results. Regression is common in classic Rett syndrome but was absent in the 2021 WASF1 cohort, although this distinction is not absolute.
- **CDKL5 deficiency disorder:** can produce early epilepsy and severe motor/language impairment; one 2021 patient had normal _CDKL5_ sequencing before exome diagnosis.
- Other nonspecific intellectual-disability/epilepsy syndromes and copy-number disorders cannot reliably be distinguished clinically. Broad genomic testing is generally more efficient than sequential phenotype-guided guesses.

### Screening

There is no established population newborn-screening test, routine carrier-screening program, or screening protocol for asymptomatic individuals. Testing is generally undertaken after clinical presentation or when a familial pathogenic variant is known.

---

## 11. Outcome and Prognosis

### Survival and mortality

- No survival rate, mortality rate, or life-expectancy estimate is available.
- The five discovery patients were alive and evaluated at ages 21–30 years, demonstrating that **survival into adulthood is possible**, but this is not a cohort survival estimate.
- No disease-specific causes of death or excess mortality have been quantified.

### Morbidity and function

The dominant long-term burdens are:

- intellectual disability, often severe or profound;
- absent or markedly restricted expressive language;
- autistic behavior and occasional self-injury or aggression;
- hypotonia and impaired independent mobility;
- variable epilepsy;
- feeding, growth, ocular, gastrointestinal, urinary, or endocrine comorbidity in a subset.

Many severely affected patients are likely to require lifelong, high-intensity support, although formal dependency scales and health-related quality-of-life measurements have not been published.

### Course, recovery, and prognostic factors

- The genetic disorder is not expected to resolve spontaneously, but developmental skills may improve over time, particularly in milder patients.
- No regression was observed in the 2021 series.
- No validated predictor exists for seizure remission, independent walking, phrase speech, or adult independence.
- Variant type and domain are **not established prognostic biomarkers**. The small cohorts contain suggestive clinical variation but insufficient numbers for genotype–phenotype correlation.
- No molecular, EEG, MRI, or biochemical prognostic biomarker has been validated.

---

## 12. Treatment

### Overall strategy

There is **no disease-specific, curative, or genotype-directed treatment** established for NEDALVS. Management is supportive and based on each patient’s developmental, neurological, behavioral, nutritional, and systemic manifestations. No treatment response rates or WASF1-specific adverse-event profiles have been published.

| Clinical need | Supportive approach | Evidence limitation |
|---|---|---|
| **Epilepsy** | Specialist evaluation and antiseizure treatment selected according to seizure type, EEG, age, and general epilepsy guidance. Infantile spasms require urgent specialist management. | The WASF1 reports do not identify a preferred drug, drug class, response rate, or refractory-epilepsy rate. |
| **Motor impairment and hypotonia** | Early physical therapy, occupational therapy, mobility and positioning support, and orthotic/orthopedic assessment when indicated. | No controlled rehabilitation outcomes are available for NEDALVS. |
| **Speech, language, and learning** | Early speech/language intervention, augmentative and alternative communication when appropriate, individualized education, and developmental support. | No study establishes which communication or educational strategy works best. |
| **Autism, anxiety, aggression, stereotypies, or self-injury** | Individualized behavioral and developmental support; assessment for pain, seizures, sleep problems, communication frustration, or other treatable contributors. Medication should follow general indications rather than a WASF1-specific protocol. | No disease-specific behavioral or psychopharmacological trial exists. |
| **Feeding and growth** | Feeding assessment, nutritional support, growth monitoring, and management of constipation or other gastrointestinal symptoms. | No standardized nutritional protocol or outcome data. |
| **Endocrine findings** | Standard evaluation and treatment of hypothyroidism, growth hormone deficiency, or precocious puberty when present. | These are variable comorbidities, not universal treatment requirements. |
| **Ocular disease** | Ophthalmologic assessment and standard management of strabismus, optic atrophy, or visual impairment. | No WASF1-specific surgical or visual-outcome data. |
| **Skeletal and urinary problems** | Symptom-directed orthopedic, rehabilitation, or urinary evaluation. | Recurrent urinary infection does not imply a need for immunotherapy. |

### Pharmacotherapy and pharmacogenomics

- No drug has been approved specifically for NEDALVS.
- No preferred antiseizure medication or genotype-guided medication selection has been demonstrated.
- No _WASF1_-related pharmacogenomic guidance, drug-metabolism interaction, or specific toxicity warning has been established.
- Because no specific chemical treatment is supported, no CHEBI treatment annotation is proposed.

### Surgery, advanced therapeutics, and experimental treatment

- **Surgery:** no disease-specific operation is established. Standard ophthalmologic, orthopedic, feeding, or other procedures may be appropriate for individual complications, but outcomes in NEDALVS are unreported.
- **Gene replacement or editing:** no clinical or preclinical therapeutic efficacy was identified. Because at least R506X may act through altered rather than simply absent protein, simple gene replacement should not be assumed to be sufficient.
- **ASOs, siRNA, mRNA therapy, or allele-specific silencing:** hypothetical research approaches only; none has demonstrated efficacy.
- **Cell therapy or immunotherapy:** no rationale or clinical evidence specific to this disorder.
- **Clinical trials:** no WASF1-specific NCT-registered treatment trial was identified in the supplied evidence.
- **Combination therapy and response rates:** not available.

Candidate NCIT intervention labels for later identifier resolution include **anticonvulsant therapy**, **physical therapy**, **occupational therapy**, **speech therapy**, **nutritional support**, **rehabilitation**, and **genetic counseling**. These are supportive-care categories, not evidence of disease-specific efficacy.

---

## 13. Prevention

### Primary prevention

There is no known behavioral, dietary, infectious, or environmental intervention that prevents a de novo _WASF1_ variant. Vaccination, toxin avoidance, or lifestyle modification cannot presently be recommended as disease-specific primary prevention.

### Secondary prevention and early detection

- Early recognition of developmental delay and prompt genomic evaluation may reduce diagnostic delay.
- Exome/genome testing combined with appropriate CNV analysis can detect affected infants or children before the full phenotype is evident.
- There is no evidence that earlier molecular diagnosis changes the underlying neurodevelopmental trajectory, although it may facilitate surveillance, therapy, and family counseling.
- Population newborn or carrier screening is not established.

### Tertiary prevention

Reasonable complication-prevention measures include:

- seizure recognition, treatment, and safety planning;
- early motor, communication, and educational intervention;
- feeding and growth surveillance;
- evaluation of self-injury or aggression for treatable contributors;
- symptom-directed ophthalmologic, endocrine, gastrointestinal, orthopedic, and urinary care.

These measures aim to reduce avoidable complications rather than eliminate NEDALVS.

### Genetic counseling and reproductive prevention

General autosomal dominant counseling applies, with WASF1-specific uncertainty acknowledged:

- If a parent carries the pathogenic variant, each pregnancy has a **50% chance** of inheriting it.
- If parental testing supports a de novo event, the recurrence risk for future pregnancies is much lower than 50%, but it is not necessarily zero because gonadal mosaicism remains a general possibility. No WASF1-specific empirical recurrence percentage is available.
- Once a familial pathogenic variant is known, targeted prenatal testing or preimplantation genetic testing may be technically possible through appropriately qualified services.
- Testing of asymptomatic siblings or other relatives should be guided by the proband’s variant, parental results, and formal genetic counseling.

There is no prophylactic medication or procedure for unaffected individuals.

---

## 14. Other Species and Natural Disease

- The supplied evidence documents naturally occurring NEDALVS only in humans.
- No naturally occurring companion-animal, livestock, or wildlife homolog was identified.
- No affected breed, veterinary syndrome, or animal-health importance has been established.
- No zoonotic potential, transmission, or cross-species infection is applicable because this is a noninfectious genetic disorder.
- Orthologous gene identifiers and formal cross-species phenotype mappings were not verified in the supplied sources and should not be inferred from general conservation of the WAVE-actin pathway.
- No comparative pathology study demonstrates that an animal spontaneously recapitulates human absent speech, intellectual disability, autism, and epilepsy.

---

## 15. Model Organisms and Experimental Models

### Established patient-derived cellular model

| Model | Findings | Recapitulation and limitations |
|---|---|---|
| **Fibroblasts from two patients carrying p.Arg506Ter/R506X** | Western blot showed approximately 50% residual wild-type WASF1 and variable lesser truncated protein. Cells had defective actin remodeling, abnormal lamellipodia at the periphery, and elongated mitochondria. | Provides direct human in-vitro evidence for altered protein and cellular actin biology. It does **not** model neuronal development, cognition, language, autism, hypotonia, or epilepsy, and fibroblasts are not known to be the clinically affected cell type. |

Source: [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/30057030/); [omim.org](https://www.omim.org/entry/618707).

### Models not established in the supplied disease-specific evidence

No patient-variant knock-in mouse, rat, zebrafish, _Drosophila_, _C. elegans_, humanized organism, patient iPSC-neuron, or cerebral-organoid model was described in the two primary clinical reports. Consequently:

- organismal phenotype recapitulation cannot be scored;
- no model has validated a treatment;
- no knockout phenotype should automatically be equated with NEDALVS, especially because simple haploinsufficiency has not been proven for all human alleles;
- no induced seizure model, single-cell atlas, spatial-transcriptomic model, or CRISPR therapeutic screen is available from the cited evidence.

### High-value future models

Research priorities, rather than existing findings, include:

1. isogenic knock-in lines for R506X, W161R, W161C, and K172E;
2. patient-derived iPSC neurons and brain organoids to test actin organization, neuronal differentiation, neurite development, and network activity;
3. mitochondrial functional assays to determine whether elongated morphology has metabolic significance;
4. organismal models assessing motor development, learning, social behavior, and seizure susceptibility;
5. direct comparison of truncating, missense, and deletion alleles to distinguish loss of function, dominant-negative activity, and other altered-function mechanisms.

---

## Principal Knowledge-Base Conclusions

- **Causal gene:** _WASF1_ / WAVE1, OMIM \*605035.
- **Disease:** NEDALVS, OMIM #618707; autosomal dominant, predominantly or exclusively de novo in reported cases.
- **Core phenotype:** GDD/ID, severe speech impairment, autistic behavior, hypotonia/motor delay, and variable childhood epilepsy.
- **Severity:** broader than initially recognized, ranging from relatively mild developmental delay to profound disability and nonambulation.
- **Allelic spectrum:** C-terminal nonsense/frameshift variants, WH1-region missense variants, and partial-gene deletion.
- **Best-supported mechanism:** altered WAVE1-associated actin remodeling; simple universal haploinsufficiency is not established.
- **Direct experimental evidence:** patient-fibroblast protein, actin/lamellipodium, and mitochondrial-morphology findings.
- **Major inferred gap:** the neuronal mechanism linking cytoskeletal abnormalities to cognition, language, motor development, and seizures.
- **Diagnosis:** genomic testing with de novo analysis and attention to CNVs; MRI and EEG are supportive, not diagnostic.
- **Management:** symptom-directed developmental, neurological, rehabilitative, nutritional, and comorbidity care; no gene-specific therapy or clinical response data.
- **Epidemiology and prognosis:** prevalence, incidence, penetrance, life expectancy, and long-term seizure/functional outcomes remain unknown.

### Core references

1. Ito Y, et al. **De Novo Truncating Mutations in WASF1 Cause Intellectual Disability with Seizures.** *American Journal of Human Genetics*. 2018;103(2):199–210. PMID: **30057030**. DOI: 10.1016/j.ajhg.2018.06.001. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/30057030/) · [cell.com](https://www.cell.com/ajhg/fulltext/S0002-9297(18)30194-0)
2. **Expansion of the Genotypic and Phenotypic Spectrum of WASF1-Related Neurodevelopmental Disorder.** *Brain Sciences*. 2021;11(7):931. DOI: 10.3390/brainsci11070931. [mdpi.com](https://www.mdpi.com/2076-3425/11/7/931)
3. OMIM. **#618707—Neurodevelopmental disorder with absent language and variable seizures; NEDALVS.** [omim.org](https://www.omim.org/entry/618707)
4. OMIM. **\*605035—WASP protein family, member 1; WASF1.** [omim.org](https://www.omim.org/entry/605035)
5. KEGG DISEASE. **H03010—Neurodevelopmental disorder with absent language and variable seizures.** [kegg.jp](https://www.kegg.jp/entry/H03010)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 3 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 0 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0032876` - called "WASF1-related neurodevelopmental disorder", "MONDO"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032876` (2 mentions)

No term could be looked up either way, so nothing here was confirmed or contradicted.