---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T10:34:31.088908'
end_time: '2026-12-15T10:37:22.916743'
duration_seconds: 171.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Occipital Pachygyria and Polymicrogyria
  mondo_id: MONDO:0013583
  category: Mendelian
  causal_genes: LAMC3
  omim_id: OMIM:614115
  synonyms: occipital MCD; occipital malformations of cortical development
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797348871-109ERGJN77MVOq96GVuw
run_metadata:
  web_search: true
  upstream_provider: Particle AI
  usage:
    prompt_tokens: 9700
    completion_tokens: 21106
    total_tokens: 30806
    cost: 0.169076698
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.162076698
      upstream_inference_prompt_cost: 0.0136382
      upstream_inference_completions_cost: 0.148438498
    completion_tokens_details:
      reasoning_tokens: 11148
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 5
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 3
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - ORPHA:280640
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Occipital Pachygyria and Polymicrogyria
- **MONDO ID:** MONDO:0013583 (if available)
- **Causal gene(s):** LAMC3
- **OMIM:** OMIM:614115
- **Synonyms:** occipital MCD; occipital malformations of cortical development
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Occipital Pachygyria and Polymicrogyria** covering all of the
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

# Occipital Pachygyria and Polymicrogyria: Disease Characteristics Report

**Occipital pachygyria and polymicrogyria** (MONDO:0013583; OMIM phenotype **614115**) is caused by **biallelic pathogenic variants in _LAMC3_**, the laminin gamma-3 gene at **9q34.12** (_LAMC3_ OMIM **604349**). It is an autosomal-recessive malformation of cortical development classically characterized by **bilateral pachygyria and polymicrogyria restricted predominantly to the lateral occipital cortex**, childhood-onset seizures, and sometimes transient visual symptoms or impaired visual function. Development and cognition can be normal, and the severity of epilepsy and visual involvement is variable. The landmark molecular study identified a homozygous two-base-pair deletion, a homozygous nonsense variant, and compound-heterozygous variants in three unrelated affected individuals. [nature.com](https://www.nature.com/articles/ng.836) [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/21572413/) [omim.org](https://omim.org/entry/614115)

**Evidence-scope note:** The disease-specific evidence retrieved for this report consists principally of the 2011 three-family study, subsequent small case reports summarized in a 2021 study, that 2021 single-case genetic/functional study, and aggregated database entries. No disease-specific 2023–2024 natural-history study, therapeutic trial, or large cohort was present in the retrieved source set. Consequently, frequencies below describe reported cases—not population prevalence—and many requested categories remain genuine evidence gaps rather than established negative findings.

---

## 1. Disease Information

### Overview

Occipital cortical malformation is a developmental brain disorder in which the normal folding and organization of the occipital cortex are disrupted. The characteristic MRI pattern combines:

- **Pachygyria:** abnormally broad gyri with thickened, smoothed cortex.
- **Polymicrogyria:** an excessive number of abnormally small gyri.
- **Occipital predominance:** in the original patients, abnormalities involved both lateral occipital lobes, often extending toward the parieto-occipital junction, rather than producing a diffuse whole-brain malformation.
- **Gray–white matter junction indistinctness:** reported on MRI in the original series.

The principal clinical manifestation is epilepsy, usually beginning in childhood. Seizures may be accompanied by staring, blinking, altered consciousness, eye deviation, autonomic symptoms, or transient loss or alteration of vision. Intellectual outcome is not uniformly poor: one original patient had mild delayed psychomotor development, whereas another had normal intelligence and normal visual acuity as an adult. [omim.org](https://omim.org/entry/614115)

A 2021 report described a Chinese female with childhood-onset seizures and compound-heterozygous truncating _LAMC3_ variants but **normal cranial MRI**. This is an important individual genotype–phenotype observation, but one case is insufficient to redefine the classic imaging phenotype or establish how often MRI is normal. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/)

### Key identifiers

| Resource | Identifier | Comment |
|---|---|---|
| MONDO | **MONDO:0013583 (occipital pachygyria and polymicrogyria)** | Target disease identifier |
| OMIM phenotype | **614115** | “Cortical malformations, occipital; OCCM”; phenotype-mapping key 3, indicating a known molecular basis |
| OMIM gene | **604349** | _LAMC3_ |
| Orphanet | **ORPHA:280640** | Cross-referenced by OMIM/MedGen |
| KEGG Disease | **H02501** | “Occipital cortical malformation” |
| ICD-11 | **LA05.Y** | KEGG cross-reference; a residual “other specified” mapping, not a unique OCCM-specific code |
| MeSH | **D054220** | KEGG cross-reference to the broader cortical-malformation terminology, not a unique OCCM descriptor |
| MedGen | **C3279875**, MedGen UID 481505 | “Occipital pachygyria and polymicrogyria” |
| Cytogenetic location | **9q34.12** | _LAMC3_ locus |

Sources: [omim.org](https://omim.org/entry/614115), [kegg.jp](http://www.kegg.jp/entry/H02501), [ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/medgen/481505).

### Synonyms and alternative names

- Occipital cortical malformation
- Occipital cortical malformations
- OCCM
- Occipital pachygyria and polymicrogyria
- Cortical malformations, occipital
- Occipital malformation of cortical development
- Occipital MCD
- _LAMC3_-related occipital cortical malformation

### Nature of the information

This is **aggregated disease-level information derived from very small published clinical series and individual case reports**, not evidence derived from a population electronic-health-record cohort. OMIM, MedGen, Orphanet-derived records, and KEGG aggregate the primary observations; they do not constitute independent patient cohorts.

---

## 2. Etiology

### Primary causal factor

The established cause is **germline biallelic loss-of-function-type variation in _LAMC3_**, either:

- **Homozygous**, particularly in consanguineous families; or
- **Compound heterozygous**, with a different pathogenic allele inherited from each parent.

The 2011 study used whole-exome sequencing to identify a homozygous two-base-pair deletion producing an immediate premature termination codon, followed by identification of a homozygous nonsense variant and compound-heterozygous variants in two other patients. In 2021, segregation analysis in a Chinese family showed a maternally inherited nonsense variant and a paternally inherited splice-donor variant. [nature.com](https://www.nature.com/articles/ng.836) [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/)

There is no evidence that environmental exposure, infection, autoimmune disease, or an acquired somatic mutation is the usual initiating cause.

### Genetic risk factors

- **Pathogenic biallelic _LAMC3_ variants:** necessary for the established molecular diagnosis.
- **Family history:** having two carrier parents creates a recurrence risk.
- **Consanguinity:** increases the probability that two related parents carry the same rare recessive allele. All three original patients were born to consanguineous Turkish parents. Consanguinity is a risk context, not a biological requirement; compound-heterozygous disease can occur without it.
- **Truncating variants:** nonsense, frameshift, and splice-disrupting alleles predominate among the specifically documented reports.
- **No validated common susceptibility locus or polygenic risk score** has been identified.
- **No modifier gene** has been demonstrated to account for variation in seizure severity, MRI findings, development, or visual function.

### Environmental risk factors

None have been established for _LAMC3_-related OCCM. Prenatal infection, ischemia, toxins, and other disruptive events can produce other cortical malformations, but they should not be inferred to cause this monogenic disorder without patient-specific evidence.

### Protective factors

No protective _LAMC3_ allele, modifier haplotype, diet, lifestyle measure, supplement, or environmental exposure has been demonstrated to prevent the cortical malformation or modify its severity.

### Gene–environment interactions

No validated gene–environment interaction has been reported. In particular, there is no evidence that a specific exposure unmasks OCCM in a genetically susceptible individual or determines whether an affected person develops epilepsy or visual impairment.

---

## 3. Phenotypes

The frequencies below are descriptive observations from the original three patients, supplemented where indicated by the 2021 case. They should not be treated as stable estimates for future patients.

| Phenotype | Type, onset, severity and course | Reported frequency/qualification | Functional and quality-of-life impact | Ontology annotation |
|---|---|---|---|---|
| Occipital pachygyria | Congenital structural MRI sign; bilateral cortical smoothing and thickening, especially on lateral occipital surfaces; structurally stable rather than episodic | Present in all three original patients; absent on cranial MRI in the 2021 genetically supported case | Indirect effect through epilepsy and visual processing; MRI severity has not been validated as a prognostic scale | Suggested HPO label: **Pachygyria**, with occipital localization; no HP identifier was verified in the retrieved terminology records |
| Occipital polymicrogyria | Congenital structural sign consisting of numerous small gyri, including near the parieto-occipital junction | Present in all three original patients | Same indirect considerations as pachygyria | Suggested HPO label: **Polymicrogyria**, occipital; HP identifier not verified |
| Seizures | Clinical symptom/sign; onset in the original series ranged from 2 to 11 years; episodic, with semiology and later evolution varying between patients | Present in all three original patients and in the 2021 patient | Can interrupt schooling and daily activities and create risks associated with impaired consciousness or falls; actual quality-of-life scores were not measured | A general seizure HPO identifier was not verified |
| Absence or absence-like seizures/staring episodes | Brief staring, blinking, or impaired awareness; childhood onset; episodic | OMIM lists absence seizures; the first patient had EEG abnormalities suggestive of absence seizures, and the second presented with staring/blinking spells | Brief events may still disrupt attention, learning, and safety | **HP:0002121 (Seizures, absence)** |
| Generalized tonic-clonic seizures | Convulsive seizure with loss of consciousness; episodic | Explicitly reported in one original patient, developing at age 18 | Potentially substantial injury and activity restrictions; frequency and treatment response not reported | **HP:0002069 (Seizures, tonic-clonic)** |
| Delayed psychomotor development | Developmental manifestation; identified during early childhood in the first patient | One of the three original patients; described as mild | May require developmental and educational support, but long-term functional measurements were not reported | **HP:0001263 (Delayed psychomotor development)** |
| EEG abnormalities | Electrophysiological laboratory sign; not itself a symptom | Reported in the original series, including absence-suggestive abnormalities | Supports seizure characterization; no quantitative prognostic EEG biomarker has been established | **HP:0002353 (EEG abnormalities)** |
| Transient visual loss or visual changes with seizures | Episodic neurologic/visual symptom | Reported in the original series; seizure-associated visual loss occurred in two patients, and the first had reduced visual acuity | Can impair reading, mobility, and seizure warning/recognition; permanence varied | Suggested labels include **Visual impairment**, **Transient visual loss**, and **Visual aura**, subject to patient-specific terminology review |
| Reduced visual acuity | Clinical sign; decreased acuity was noted at age 3 in the first patient | Not universal; another patient had normal visual acuity at age 33 | Potential educational and daily-living impact when persistent | HP identifier not verified |
| Eye deviation during seizures | Episodic clinical seizure sign | Reported in the third original patient | Primarily relevant to seizure semiology and localization | No verified HP CURIE |
| Autonomic symptoms | Episodic clinical manifestation | Listed by OMIM, without sufficient detail to calculate frequency or specify semiology | Impact cannot be quantified | Patient-level HPO mapping requires more clinical detail |
| Impaired visual function beyond simple acuity | Functional visual manifestation attributed to compromised cortical architecture in subsequent work | The 2021 paper cites Urgen et al., 2019; the primary study was not included in the retrieved full evidence set | Potentially affects higher visual processing even when acuity or gross visual-area organization is preserved | Exact HPO terms should follow the deficits actually measured |

Clinical details: [omim.org](https://omim.org/entry/614115). Later visual-function literature is summarized secondarily in [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/).

### Important phenotype qualifications

- **Normal intelligence is compatible with OCCM.** Severe intellectual disability should not be treated as an obligatory feature.
- **Visual symptoms do not necessarily indicate primary eye disease.** The available evidence favors cerebral visual involvement, although individual patients still require appropriate ophthalmologic assessment.
- **Structural and clinical severity may dissociate.** One original patient’s functional MRI showed that the location and function of primary visual areas were broadly similar to controls despite abnormal occipital anatomy, with possible microstructural/fiber disorganization.
- **No disease-specific EQ-5D, SF-36, PROMIS, or other validated quality-of-life dataset** was identified. The quality-of-life statements above are mechanistic or clinical inferences, not measured patient-reported outcomes.

---

## 4. Genetic and Molecular Information

### Causal gene

| Field | Annotation |
|---|---|
| Approved symbol | **_LAMC3_** |
| Full name | Laminin subunit gamma 3 |
| Protein | Laminin gamma-3 chain |
| Chromosomal location | 9q34.12 |
| OMIM gene | 604349 |
| Disease mechanism | Biallelic pathogenic variation, predominantly truncating or splice-disrupting, consistent with loss of normal full-length protein function |
| Inheritance | Autosomal recessive: **HP:0000007 (Autosomal recessive inheritance)** |
| Variant origin | Germline in the documented inherited cases; no somatic OCCM mechanism has been demonstrated |
| HGNC identifier | The approved symbol is established, but an HGNC numeric CURIE was not verified in the retrieved sources and is therefore not supplied |

### Documented pathogenic-variant evidence

| Variant or variant class | Zygosity/inheritance | Evidence and consequence | Classification caveat |
|---|---|---|---|
| Homozygous two-base-pair deletion, OMIM _LAMC3_ variant 604349.0001 | Homozygous in the first Turkish patient | Detected by exome sequencing; produced an immediate premature termination codon | Reported as disease-causing in the primary paper/OMIM; a current ClinVar accession and review status were not verified |
| Homozygous nonsense variant and two compound-heterozygous alleles, OMIM 604349.0002–.0004 | Biallelic in two additional original patients | Associated with nearly identical occipital phenotypes | Same caveat; exact current ACMG/AMP database assertions should be checked variant by variant |
| **c.470G>A, p.Trp157\***, exon 2; transcript reported as NM_006059 | Maternal allele in the 2021 compound-heterozygous patient | Nonsense variant; functional experiments reported premature truncation of laminin gamma-3 | Literature-supported pathogenic candidate; no current ClinVar star rating was verified |
| **c.4030+1G>A**, splice-donor region adjacent to exon 24 | Paternal allele in the same patient | Segregated with the maternal allele; functional experiments also supported production of a prematurely truncated protein | Literature-supported pathogenic candidate; no current ClinVar star rating was verified |

The 2021 authors reported that five unrelated families and six _LAMC3_ variants had previously been described before their case; their study added two variants. This is a historical publication count, not a current exhaustive ClinVar census. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/)

### Functional consequence

The most supported interpretation is **loss of normal laminin gamma-3 function**, because:

1. The original deletion introduced an immediate termination codon.
2. Other original alleles were nonsense or compound-heterozygous mutations.
3. The 2021 variants were shown experimentally to result in premature truncation.

However, the studies do **not** establish that every allele produces complete protein absence, nor do they quantify residual laminin gamma-3 activity in patients’ occipital cortex. Nonsense-mediated decay, truncated-protein stability, and possible allele-specific residual function should therefore not be assumed without direct evidence.

### Population frequency and database status

- Numeric gnomAD, TOPMed, ExAC, or 1000 Genomes frequencies were not supplied in the retrieved studies.
- No carrier frequency can be calculated reliably from the small number of reported families.
- No common risk allele has been described.
- Current ClinVar classifications, accession numbers, and population frequencies require transcript-matched database review before knowledge-base deployment.

### Other genetic categories

- **Modifier genes:** none established.
- **Epigenetic causes:** no validated DNA-methylation, histone-modification, imprinting, or chromatin mechanism.
- **Chromosomal abnormalities:** no recurrent aneuploidy, translocation, inversion, or large 9q34.12 deletion syndrome is required for OCCM.
- **Somatic variation:** not implicated; COSMIC/TCGA cancer associations are not relevant to the established disease mechanism.
- **Genetic anticipation:** not reported.
- **Germline mosaicism:** not documented in the retrieved cases, although standard recurrence counseling should account for the general limitations of excluding rare mosaicism.

---

## 5. Environmental Information

### Environmental and lifestyle factors

No occupational exposure, air pollutant, radiation exposure, medication, toxin, smoking behavior, diet, alcohol use, or exercise pattern has been demonstrated to cause or modify _LAMC3_-related OCCM. No Comparative Toxicogenomics Database-style causal exposure annotation was present in the retrieved evidence.

General prenatal care and avoidance of established neuroteratogens remain good health practice, but they have not been shown to prevent this biallelic genetic disorder.

### Infectious agents

No bacterium, virus, fungus, or parasite is an established cause or trigger. Congenital infections that can injure the developing brain belong in the differential diagnosis of other cortical malformations, not in the established etiology of OCCM.

### Chemical and biomarker annotation

There is no disease-specific chemical exposure, metabolic toxin, or diagnostic metabolite for which a CHEBI annotation can be responsibly assigned.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic germline pathogenic _LAMC3_ variants lead to** premature termination, aberrant splicing, and/or other loss of normal full-length laminin gamma-3 production. This is supported by human genetics and, for the two 2021 alleles, in-vitro variant experiments. [nature.com](https://www.nature.com/articles/ng.836) [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/)

2. **Loss of normal laminin gamma-3 activity is proposed to alter** extracellular-matrix/laminin-related interactions and neuron-intrinsic somatodendritic developmental functions during late fetal and early postnatal cortical development. The timing and cellular localization are demonstrated expression observations; the exact causal biochemical function lost in patients is **inferred**, not directly measured.

3. **Altered developmental signaling and cellular organization are inferred to disrupt** maturation, dendritic development, synaptic organization, and/or fiber organization in postmitotic occipital cortical-plate neurons. The original expression pattern supports biological plausibility, but no study has yet reconstructed the complete sequence from laminin gamma-3 loss to abnormal gyrification.

4. **This developmental disruption results in** regionally restricted abnormal occipital cortical folding and organization, visible classically as pachygyria plus polymicrogyria, cortical smoothing/thickening, and gray–white junction indistinctness. The regional selectivity remains incompletely explained.

5. **The malformed occipital network leads to abnormal cortical excitability**, which results in childhood-onset seizures and EEG abnormalities. This is the most direct clinicopathologic downstream branch, although seizure semiology and severity vary.

6. **A parallel visual branch:** compromised occipital cortical architecture and possibly fiber organization result in transient visual loss, altered acuity, or other impaired visual function in some patients. Preservation of gross primary-visual-area organization on functional MRI indicates that visual dysfunction need not imply complete loss or displacement of visual cortex.

7. **A possible MRI-occult branch:** in one 2021 patient, biallelic functionally truncating variants and childhood seizures occurred despite normal cranial MRI. A subtle malformation below conventional MRI resolution or a functional developmental defect is plausible, but **neither explanation was demonstrated**.

8. **The structural malformation remains static**, while seizures are episodic and may change over time. There is no demonstrated downstream autoimmune, neurodegenerative, metabolic, ischemic, fibrotic, or neoplastic disease process.

### Molecular pathways

The 2021 study performed interaction-network and enrichment analyses:

- Ten genes were predicted to interact with _LAMC3_ at the authors’ selected interaction score, with a reported enrichment **P value of 1.0 × 10⁻¹⁶**.
- Related proteins were predominantly associated with basement-membrane and extracellular-matrix components.
- Gene Ontology enrichment emphasized protein-containing-complex binding and signaling-receptor binding.
- KEGG analysis predicted involvement of **extracellular-matrix–receptor interaction** and **PI3K–Akt signaling**.

These are **computational hypotheses**, not demonstrations that PI3K–Akt activity is altered in patient cortex or that pathway modulation would treat the disease. No causal Wnt, MAPK, mTOR, ion-channel, or neurotransmitter-receptor defect has been established. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/)

### Protein dysfunction and cellular processes

_LAMC3_ encodes a laminin gamma chain. The original study found an unusual and important expression pattern:

> “In human but not mouse fetal brain, LAMC3 is enriched in postmitotic cortical plate neurons, localizing primarily to the somatodendritic compartment.”

It further reported:

> “LAMC3 expression peaks between late gestation and late infancy, paralleling the expression of molecules that are important in dendritogenesis and synapse formation.”

These findings support investigation of dendrite development, synapse formation, neuronal maturation, and extracellular-matrix interactions. They do not, by themselves, prove that a defect in any one of these processes is the initiating cellular lesion. [nature.com](https://www.nature.com/articles/ng.836)

### Upstream versus downstream processes

- **Upstream:** biallelic _LAMC3_ variation and loss of normal laminin gamma-3 function.
- **Intermediate, partly inferred:** altered ECM/neuronal interactions and somatodendritic developmental processes during cortical development.
- **Structural downstream lesion:** occipital pachygyria/polymicrogyria or, potentially in the MRI-normal case, occult cortical dysfunction.
- **Clinical downstream effects:** epilepsy, EEG abnormalities, visual dysfunction, and—in a minority of reported original patients—developmental delay.

### Mechanisms not currently supported

There is no disease-specific evidence for:

- Apoptotic or necrotic neurodegeneration
- Chronic inflammation, autoimmunity, or immunodeficiency
- Oxidative-stress-mediated tissue injury
- Ischemia or fibrosis
- A primary metabolic or mitochondrial disorder
- Protein aggregation or toxic gain of function
- An epigenetic disease signature

### Molecular profiling and advanced technologies

No patient-derived disease-specific transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial-transcriptomic, multi-omic, CRISPR-screen, or RNAi-screen dataset was identified. The original expression study and the 2021 network analysis should not be mislabeled as comprehensive multi-omics.

### Suggested ontology mappings requiring identifier verification

- **GO biological-process concepts:** cerebral cortex development; dendrite development; synapse organization; extracellular matrix organization; visual system development.
- **GO cellular-component concepts:** somatodendritic compartment; extracellular matrix; basement membrane—the last principally as a network-enrichment concept.
- **Cell Ontology concepts:** postmitotic cortical plate neuron; cortical neuron; visual cortical neuron if supported by future cell-resolved studies.

No GO or CL numeric identifiers were verified in the retrieved sources, so none are supplied.

---

## 7. Anatomical Structures Affected

### Organ and system level

- **Primary organ:** brain.
- **Primary system:** central nervous system.
- **Primary region:** bilateral occipital lobes, particularly the lateral occipital cortical surfaces.
- **Additional local involvement:** parieto-occipital junction in the original MRI descriptions.
- **Functional system:** visual processing networks and seizure-generating cortical networks.

No primary cardiac, respiratory, gastrointestinal, renal, endocrine, musculoskeletal, or peripheral-nerve involvement has been established. Visual symptoms should not automatically be annotated as retinal or ocular disease.

### Tissue and cell level

- Abnormal **cerebral cortical gray matter**, including cortical thickness, folding, and gray–white differentiation.
- **Postmitotic cortical-plate neurons** are the key cell population implicated by human fetal expression data.
- Possible abnormalities of cortical fiber organization were suggested by imaging in one original patient, but histopathologic confirmation was not reported.

### Subcellular level

The best-supported compartment is the **somatodendritic compartment** of human postmitotic cortical-plate neurons. Extracellular-matrix and basement-membrane compartments are relevant to laminin biology and the 2021 computational network, but this does not prove that the human cortical lesion begins exclusively in a vascular or pial basement membrane.

### Localization and laterality

- **Bilateral** in all three original MRI-characterized patients.
- Predominantly **lateral occipital**, not a diffuse symmetric lissencephaly.
- No established unilateral or consistently asymmetric form.

Suggested UBERON concepts for subsequent identifier lookup are **occipital lobe**, **cerebral cortex**, **visual cortex**, and **cortical gray matter**. No UBERON numeric identifiers were verified.

---

## 8. Temporal Development

### Onset

- **Structural onset:** developmental, arising during formation and maturation of the cerebral cortex. The malformation is therefore expected to be congenital in origin even if recognized later.
- **Critical developmental expression window:** _LAMC3_ expression was reported to peak between late gestation and late infancy.
- **Clinical onset:** usually childhood epilepsy. In the original three patients, seizure onset ranged from **2 to 11 years**.
- **Onset pattern:** seizures are episodic; the underlying malformation is chronic and static rather than acutely developing at the time of the first seizure.

### Progression and course

There is no validated staging system. A practical descriptive course is:

1. **Presymptomatic structural phase:** cortical malformation present before clinical recognition.
2. **Childhood clinical presentation:** seizures, sometimes with visual symptoms; EEG evaluation may reveal abnormalities.
3. **Variable later course:** seizure type and severity can change—for example, generalized tonic-clonic seizures developed at age 18 in one original patient—while the underlying malformation remains structural.
4. **Adult outcome:** insufficient longitudinal data. One original patient had normal intelligence and visual acuity at age 33.

No evidence supports inevitable progressive cognitive decline. Remission rates, seizure-free intervals, and treatment-induced remission cannot be estimated from the available cases. The late-gestation/infancy expression peak is a developmental clue, **not yet a demonstrated therapeutic window**.

---

## 9. Inheritance and Population

### Inheritance

OCCM follows **autosomal-recessive inheritance**. When both parents are heterozygous carriers, each pregnancy has, under standard Mendelian assumptions:

- 25% probability of an affected child with biallelic variants
- 50% probability of an unaffected carrier
- 25% probability of inheriting neither familial variant

These recurrence figures apply when both familial variants are known and standard assumptions hold.

### Penetrance and expressivity

- **Penetrance:** unknown; the number of families is too small for a reliable estimate.
- **Expressivity:** variable. Differences include seizure age and semiology, developmental delay versus normal development, visual symptoms versus normal acuity, and classic MRI abnormalities versus the single reported normal-MRI case.
- The normal-MRI case demonstrates variable radiologic expression but does not establish incomplete disease penetrance, because that individual did have seizures.

### Epidemiology

- **Prevalence:** not established.
- **Incidence:** not established.
- **Carrier frequency:** not established.
- **Reported-case scale:** the 2021 authors stated that five unrelated families had previously been reported and then described an additional Chinese patient. This should be interpreted as a publication count, not a complete census of diagnosed individuals.
- **Geography:** the original families were Turkish; the 2021 proband was Chinese. There is no evidence of geographic endemicity.
- **Founder effect:** not demonstrated. Different variants in Turkish families do not, by themselves, establish a founder mutation.
- **Sex ratio:** the original three patients were girls and the 2021 proband was female, but this small ascertainment does not demonstrate female predominance or sex-linked inheritance.
- **Age distribution:** reported clinical presentation is pediatric, with too few longitudinal observations to characterize diagnosis rates in adults.

---

## 10. Diagnostics

### Recommended diagnostic approach

There is no formally validated society diagnostic algorithm specific to OCCM. A defensible approach combines imaging, electroclinical assessment, and molecular testing:

1. **High-quality brain MRI**, reviewed by a pediatric neuroradiologist or cortical-malformation specialist, with attention to lateral occipital cortex, parieto-occipital junction, cortical thickness, small-gyri morphology, and gray–white junction definition.
2. **EEG**, with video-EEG when events are frequent or seizure classification is uncertain.
3. **Molecular testing for biallelic _LAMC3_ variants**, including sequence analysis and assessment of copy-number/structural variants where appropriate.
4. **Parental segregation testing** to confirm phase and support interpretation.
5. **Ophthalmologic and cerebral-visual-function assessment**, guided by symptoms; normal acuity does not necessarily exclude higher visual-processing impairment.
6. **Developmental, cognitive, and educational assessment** when clinically indicated.

### Imaging and functional tests

**MRI is the characteristic clinical test.** Typical findings are bilateral occipital pachygyria and polymicrogyria, cortical smoothing/thickening, and indistinct gray–white differentiation. Normal MRI in the 2021 case means a normal scan should not be used in isolation to overturn strong molecular evidence, but neither should that single case be generalized into a new diagnostic rule.

Functional MRI was used as a research tool in the original study; it is not established as a routine diagnostic requirement. No diagnostic PET, CT, ultrasound, biomarker panel, or biopsy procedure has been validated.

### Laboratory, pathology, and electrophysiology

- **Blood/urine chemistry:** no disease-specific diagnostic abnormality is known.
- **CSF:** no established biomarker.
- **Biopsy/autopsy histopathology:** not required and no standardized OCCM histologic criteria were identified.
- **EEG:** useful for detecting and classifying seizure activity but not specific for _LAMC3_ disease.
- **EMG/ECG/nerve-conduction studies:** not routine disease-specific tests.

### Genetic-testing modalities

| Test | Utility |
|---|---|
| **_LAMC3_ single-gene sequencing with deletion/duplication analysis** | Reasonable when the imaging phenotype is highly suggestive; phase should be confirmed in parents |
| **Cortical-malformation or epilepsy gene panel** | Useful when the imaging pattern is not definitive or alternative genetic malformations remain under consideration |
| **Whole-exome sequencing** | Established utility: both the landmark 2011 study and the 2021 case used exome-based discovery/testing; particularly useful for compound-heterozygous or atypical presentations |
| **Whole-genome sequencing** | Potentially useful when WES/panel testing is negative or noncoding/structural variation is suspected, but no OCCM-specific incremental yield has been quantified |
| **Chromosomal microarray** | Not expected to detect the small intragenic variants documented in most reports; useful if a broader developmental disorder or larger CNV is suspected |
| **Karyotyping/FISH** | Not first-line for typical OCCM |
| **Mitochondrial DNA or repeat-expansion testing** | No specific indication based on the established mechanism |
| **RNA sequencing** | Could help resolve selected splice variants in an appropriate expressing tissue, but no validated clinical OCCM assay was identified |
| **Proteomics, metabolomics, epigenomics, liquid biopsy** | No established diagnostic role |

Variant interpretation should follow current ACMG/AMP principles with phenotype correlation, segregation, population-frequency review, and avoidance of assuming that every rare _LAMC3_ loss-of-function variant is independently diagnostic.

### Differential diagnosis

Important categories include:

- **Posterior-predominant lissencephaly/pachygyria**, including _PAFAH1B1/LIS1_- or _DCX_-related disorders, which generally have a broader or characteristic anterior–posterior gradient rather than the original highly restricted occipital pattern.
- **Other genetic polymicrogyria syndromes**, distinguished by distribution, associated brain anomalies, systemic findings, and genotype.
- **Cobblestone cortical malformations/dystroglycanopathies**, often accompanied by characteristic cortical, ocular, cerebellar, or muscular findings.
- **Acquired or disruptive occipital cortical injury**, including prenatal infection or vascular disruption, where clinical history and imaging differ.
- **Genetic or structural occipital-lobe epilepsy without visible OCCM**, particularly relevant to the differential of childhood visual seizures.

### Screening

There is no population newborn-screening program or validated screening test for asymptomatic members of the general population. Family-specific carrier, cascade, prenatal, and preimplantation testing are appropriate once both pathogenic familial variants have been established.

---

## 11. Outcome and Prognosis

### Survival and mortality

No reliable survival rate, mortality rate, disease-specific death rate, or life-expectancy estimate is available. There is no demonstrated pattern of premature death, but the small number and limited follow-up of reported patients do not justify asserting normal life expectancy.

### Morbidity and function

The major potential sources of morbidity are:

- Recurrent or drug-resistant seizures, although resistance rates are unknown
- Seizure-associated impaired consciousness or convulsions
- Transient or persistent visual dysfunction
- Developmental or educational difficulty in a subset
- General epilepsy-related activity and safety limitations

There is no evidence of inevitable severe intellectual disability, progressive motor degeneration, cerebral palsy, or multiorgan failure.

### Recovery potential

The cortical malformation itself is not expected to resolve. Functional outcome depends principally on seizure control, developmental status, and visual function. One original patient’s normal adult intelligence and acuity demonstrate that favorable functional outcomes are possible, but they do not provide a prognosis percentage.

### Prognostic factors and biomarkers

No validated prognostic model exists. In particular:

- Variant type has not been correlated reliably with severity.
- MRI extent has not been validated as a predictor of epilepsy or cognitive outcome.
- EEG pattern, age at seizure onset, and visual MRI findings have not been converted into prognostic scores.
- No molecular prognostic biomarker has been identified.
- No standardized EQ-5D, SF-36, PROMIS, or disease-specific quality-of-life outcomes are available.

---

## 12. Treatment

### Pharmacotherapy

There is **no _LAMC3_-targeted or OCCM-specific medication**. Treatment is symptomatic and follows the patient’s electroclinical seizure classification.

- Antiseizure medication selection should be individualized by a neurologist or pediatric epileptologist.
- General epilepsy examples include ethosuximide for appropriately selected absence-only epilepsy and broader-spectrum agents such as lamotrigine or valproate for certain generalized seizure patterns; these are **not OCCM-tested regimens**, and the retrieved reports do not establish superiority or response rates.
- Valproate requires particular attention to its substantial adverse-effect and pregnancy-related risks where relevant.
- There is no evidence supporting prophylactic medication before seizures occur.
- No _LAMC3_-specific pharmacogenomic prescribing rule exists. Standard pharmacogenomic guidance, when applicable to the chosen drug and the patient’s other genotypes, is independent of the cortical-malformation diagnosis.

### Drug-resistant epilepsy and intervention

Patients with ongoing seizures despite appropriately selected medication should undergo specialist epilepsy evaluation. No published OCCM-specific outcomes were identified for:

- Cortical resection or lesionectomy
- Laser ablation
- Vagus-nerve stimulation
- Responsive neurostimulation
- Corpus callosotomy

Because the classic malformation is bilateral and involves occipital/visual cortex, resective treatment would require especially careful localization and assessment of visual risk; it cannot be presented as a standard treatment.

### Supportive and rehabilitative care

Depending on individual deficits:

- Seizure-safety education and an individualized emergency seizure plan
- Educational and developmental support
- Occupational, physical, or speech therapy when indicated
- Ophthalmologic and cerebral-visual-impairment rehabilitation
- Psychological and family support
- Monitoring of medication adverse effects and quality of life

No nutritional supplement or metabolic therapy has been shown to correct the malformation.

### Advanced and experimental therapeutics

No clinical gene replacement, CRISPR gene editing, antisense oligonucleotide, siRNA, mRNA, stem-cell, immunotherapy, or pathway-targeted treatment was reported in the retrieved disease-specific literature. No OCCM-specific NCT trial identifier was supplied. PI3K–Akt enrichment is not sufficient justification for PI3K–Akt-directed treatment.

### Treatment outcomes and terminology

- Disease-specific response rates and adverse-event frequencies are unavailable.
- Suggested NCIT intervention concepts for later identifier mapping include antiseizure pharmacotherapy, EEG monitoring, developmental rehabilitation, visual rehabilitation, epilepsy surgery evaluation, and genetic counseling. No NCIT numeric identifiers were verified.

---

## 13. Prevention

### Primary prevention and reproductive risk reduction

The cortical malformation cannot currently be prevented by diet, vaccination, infection control, or lifestyle modification. For families with known pathogenic variants, options that can reduce recurrence risk or inform reproductive decisions include:

- Carrier testing of the reproductive partner and at-risk relatives
- Non-directive genetic counseling
- Preimplantation genetic testing for monogenic disease
- Prenatal diagnosis using the established familial variants
- Discussion of other reproductive options according to family preferences and local practice

Testing should evaluate both familial alleles; detecting only one does not exclude compound-heterozygous disease.

### Secondary prevention

Early recognition can reduce avoidable complications:

- Prompt MRI and EEG assessment of compatible childhood seizures
- Molecular testing when the clinical/imaging pattern is suggestive
- Early developmental and visual assessment
- Cascade testing where appropriate

There is no evidence that early treatment prevents formation of the congenital malformation, but timely seizure treatment and developmental support may reduce secondary morbidity.

### Tertiary prevention

- Optimize seizure control and medication safety.
- Reduce seizure-related injury through individualized safety planning.
- Provide visual and educational rehabilitation.
- Monitor development, mental health, and quality of life.

### Measures not applicable

- No vaccine strategy
- No population public-health or vector-control intervention
- No environmental remediation shown to prevent OCCM
- No prophylactic drug or procedure for asymptomatic carriers

---

## 14. Other Species and Natural Disease

- **Natural disease:** documented in humans only in the retrieved sources.
- **Natural veterinary disease:** no spontaneous canine, feline, livestock, wildlife, or breed-specific disorder was identified.
- **Breeds:** none.
- **Orthologous gene:** mouse **_Lamc3_** was examined comparatively in the original study.
- **Zoonotic potential/transmission:** not applicable; OCCM is neither infectious nor contagious.
- **Comparative biology:** the key observation is a species difference in neural expression—_LAMC3_ enrichment in postmitotic cortical-plate neurons was found in human, but not mouse, fetal brain. This may be relevant to human cortical development, but it does not alone explain human occipital selectivity or prove that mice cannot develop any related phenotype.

Human and mouse taxonomy or NCBI Gene numeric identifiers were not verified in the retrieved records and are therefore omitted rather than guessed.

---

## 15. Model Organisms

### Models actually used

1. **Human clinical/genetic model:** the 2011 study combined patient exome sequencing, MRI/EEG/fMRI, and human fetal-brain expression analysis. This remains the strongest evidence for the human disease mechanism.
2. **Comparative mouse expression system:** mouse fetal brain was used to compare _Lamc3_ expression with human brain. The original study did not establish a phenotype-recapitulating occipital-malformation mouse model in the retrieved abstract.
3. **In-vitro variant assays:** the 2021 study used functional experiments to support premature truncation caused by the two newly reported variants. These assays tested molecular consequences, not cortical gyrification, epilepsy, or visual dysfunction.
4. **Computational models:** protein-interaction, GO, and KEGG enrichment analyses generated ECM-receptor and PI3K–Akt hypotheses.

### Model limitations

- Mouse cerebral cortex differs markedly from human cortex in gyrification and developmental expression.
- The demonstrated human-versus-mouse expression difference limits direct extrapolation.
- A truncating-protein assay cannot establish regional neuronal circuitry abnormalities.
- No model has yet reproduced the full combination of bilateral occipital pachygyria/polymicrogyria, childhood seizures, and variable visual dysfunction.

### Models not identified

No validated patient-derived iPSC cortical-neuron model, cerebral organoid, zebrafish, _Drosophila_, _C. elegans_, rat, conditional knock-in, or humanized model was identified in the retrieved disease-specific evidence. No confirmed MGI/IMSR strain or model accession should therefore be entered into the knowledge base without further verification.

### Research applications for future models

Human iPSC-derived occipital neurons or regionally patterned cortical organoids could test:

- Laminin gamma-3 localization and secretion
- Dendrite and synapse development
- Neuronal positioning and cortical organization
- Allele-specific residual function
- Network hyperexcitability
- ECM-receptor and PI3K–Akt hypotheses

These are proposed research directions, not existing validated disease models.

---

## Key Primary Evidence and Abstract Support

### Barak et al., 2011 — landmark human genetic and expression study

**Citation:** “Recessive LAMC3 mutations cause malformations of occipital cortical development.” *Nature Genetics* 43:590–594, 2011. DOI: [10.1038/ng.836](https://doi.org/10.1038/ng.836). PMID: [21572413](https://pubmed.ncbi.nlm.nih.gov/21572413/).

Key abstract quotations:

> “By using whole-exome sequencing, we initially identified a homozygous 2-bp deletion in LAMC3, the laminin γ3 gene, leading to an immediate premature termination codon.”

> “In two other affected individuals with nearly identical phenotypes, we identified a homozygous nonsense mutation and a compound heterozygous mutation.”

> “In human but not mouse fetal brain, LAMC3 is enriched in postmitotic cortical plate neurons, localizing primarily to the somatodendritic compartment.”

**Evidence types:** human clinical case series; human germline genetics; human and mouse developmental expression analysis; human imaging.

### 2021 Chinese case — variant expansion, functional assays, and computational pathway analysis

**Citation:** “Variants in LAMC3 Causes Occipital Cortical Malformation.” *Frontiers in Genetics* 12:616761, published **20 July 2021**. DOI: [10.3389/fgene.2021.616761](https://doi.org/10.3389/fgene.2021.616761). PMID: [34354730](https://pubmed.ncbi.nlm.nih.gov/34354730/). Full text: [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329496/).

Key abstract quotations:

> “In the present study, we identified novel complex heterozygous variants (c.470G > A and c.4030 + 1G > A) of the LAMC3 gene in a Chinese female with childhood-onset seizures.”

> “Cranial magnetic resonance imaging was normal.”

> “Functional experiments confirmed that both variant sites caused premature truncation of the laminin γ3 chain.”

On pathway evidence:

> “KEGG pathway enrichment predicted that the LAMC3 gene variant was most likely to participate in the occurrence and development of OCCM through extracellular matrix receptor interaction and PI3K-Akt signaling pathway.”

**Evidence types:** single human case; familial segregation; in-vitro variant experiments; computational interaction/pathway analysis. The pathway statement is explicitly predictive and should not be upgraded to experimentally demonstrated patient-brain pathophysiology.

## Knowledge-Base Interpretation Summary

The highest-confidence annotations are: **MONDO:0013583**, **_LAMC3_**, OMIM 614115/604349, autosomal-recessive inheritance, germline biallelic truncating-type variants, bilateral lateral occipital cortical involvement, childhood seizures, variable visual manifestations, and variable development. The mechanism beyond laminin gamma-3 loss—particularly dendritic/synaptic dysfunction, ECM-receptor signaling, PI3K–Akt involvement, and the explanation for occipital selectivity—remains partly inferred. Prevalence, penetrance, treatment response, life expectancy, quality-of-life burden, and validated animal-model recapitulation are not established.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 4 |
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
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 5 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002069` (1 mention) - the report calls it "Seizures, tonic-clonic"; HP calls it **Bilateral tonic-clonic seizure**, and lists "Seizures, tonic-clonic" among its other names
- `HP:0001263` (1 mention) - the report calls it "Delayed psychomotor development"; HP calls it **Global developmental delay**, and lists "Delayed psychomotor development" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:280640` (1 mention), reported as "Orphanet"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0013583` (3 mentions)

5 of 7 terms resolved to a current term; the rest could not be looked up either way.