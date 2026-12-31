---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-14T17:39:40.244609'
end_time: '2026-12-14T17:41:56.123643'
duration_seconds: 135.88
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mucormycosis
  mondo_id: MONDO:0019136
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Zygomycota infectious disease
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797287980-pBTG11UXroVENYz9YrBp
run_metadata:
  web_search: true
  upstream_provider: Particle AI
  usage:
    prompt_tokens: 9675
    completion_tokens: 26792
    total_tokens: 36467
    cost: 0.2195798
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.2125798
      upstream_inference_prompt_cost: 0.014319
      upstream_inference_completions_cost: 0.1982608
    completion_tokens_details:
      reasoning_tokens: 14473
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 7
  off_topic: 1
  off_topic_references:
  - PMID:20484864
  needs_review: true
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
- **Disease Name:** Mucormycosis
- **MONDO ID:** MONDO:0019136 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Zygomycota infectious disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mucormycosis** covering all of the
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

# Mucormycosis: disease-characteristics research report

**Mucormycosis has no causal human gene and is not an inherited Mendelian disorder.** It is an environmentally acquired, often rapidly progressive invasive fungal infection caused principally by molds of the order **Mucorales**. The requested identifier is **MONDO:0019136 (Zygomycosis)**, whose ontology record lists “Mucormycosis” and “Zygomycota infectious disease” as synonyms. That record uses the historical, broad term *zygomycosis*; in current clinical usage, mucormycosis generally denotes Mucorales infection and should be distinguished from the usually chronic subcutaneous infections caused by Entomophthorales ([ebi.ac.uk](https://www.ebi.ac.uk/ols4/ontologies/mondo/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMONDO_0019136?lang=en); [kegg.jp](https://www.kegg.jp/entry/H02033)).

This report synthesizes **aggregated disease-level resources, cohort studies, reviews, animal experiments, and in-vitro studies**; it does not contain information derived from an individual patient or EHR.

> **Key evidence quote:** “Mucormycosis (MCR) is an emerging and frequently lethal fungal infection caused by the Mucorales family, with *Rhizopus*, *Mucor*, and *Lichtheimia*, accounting for >90% of all cases.”  
> —Alqarihi, Kontoyiannis, and Ibrahim, published September 21, 2023; PMID: **37808914** ([pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/37808914/); full text: [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10552646/)).

**Ontology caution:** MONDO:0019136 was verified in the supplied ontology record. Other HPO, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, and HGNC identifiers were not independently looked up, so identifiers are not guessed below. Plain-language mapping candidates are supplied where useful and should be resolved against the relevant ontology before database import.

---

## 1. Disease information

### Overview

Mucormycosis is an invasive mycosis acquired by inhalation, traumatic inoculation, or, less commonly, ingestion of Mucorales spores. In susceptible hosts, spores germinate into hyphae that invade tissue and blood vessels. Vascular invasion produces thrombosis, infarction, and characteristic tissue necrosis. Major clinical forms are:

- Rhino-orbital or rhino-orbital-cerebral disease
- Sino-pulmonary and pulmonary disease
- Cutaneous and soft-tissue disease
- Gastrointestinal disease
- Renal or other localized single-organ disease
- Disseminated infection

The most recent comprehensive review supplied emphasizes that disease can affect severely immunocompromised patients, people with diabetes, and otherwise immunocompetent people with major trauma. Early detection, antifungal treatment, surgical source control, and correction of the predisposing condition are central to survival ([nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565), published February 11, 2026).

### Identifiers and nomenclature

| Field | Value |
|---|---|
| Preferred clinical name | Mucormycosis |
| MONDO | **MONDO:0019136 (Zygomycosis)** |
| MONDO exact synonyms | Mucormycosis; mucormycosis; Zygomycota infectious disease |
| KEGG disease entry | **H02033**, Mucormycosis |
| ICD-11 | **1F2C**, Mucormycosis, cross-referenced by KEGG |
| MeSH cross-references in KEGG | **D009091**, **D020096** |
| ICD-10 family commonly used | **B46**, zygomycosis; local ICD-10-CM subcodes distinguish pulmonary, rhinocerebral, cutaneous, gastrointestinal, disseminated, and unspecified disease |
| OMIM causal-gene entry | **Not applicable/not recorded** |
| Orphanet identifier | Not asserted here because it was not verified in the supplied sources |
| Category | Infectious disease; invasive fungal disease |

The legacy term *zygomycosis* can encompass a broader group than modern mucormycosis. KEGG specifically distinguishes angioinvasive Mucorales infection from chronic entomophthoromycosis ([kegg.jp](https://www.kegg.jp/entry/H02033)).

---

## 2. Etiology

### 2.1 Infectious causes

The principal pathogens are environmental Mucorales molds:

- ***Rhizopus*** species, especially *R. arrhizus* and organisms described in older literature as *R. oryzae* or *R. delemar*
- ***Mucor*** species
- ***Lichtheimia*** species, formerly often classified as *Absidia*
- Less commonly, ***Rhizomucor, Cunninghamella, Apophysomyces, Saksenaea, Syncephalastrum, Cokeromyces,*** and ***Actinomucor*** species

*Rhizopus, Mucor,* and *Lichtheimia* together account for more than 90% of reported cases, while *Rhizopus* accounts for more than 70% globally in the reviewed literature. *Apophysomyces* is relatively more prominent in India, particularly after trauma. Species frequencies vary by geography, host population, and diagnostic method (PMID: **37808914**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/37808914/)). KEGG provides an expanded pathogen list, including *Mucor racemosus, M. indicus, R. microsporus, Rhizomucor pusillus,* and *Cunninghamella bertholletiae* ([kegg.jp](https://www.kegg.jp/entry/H02033)).

### 2.2 Routes of acquisition

1. **Inhalation** of sporangiospores leads to sinus or pulmonary infection.
2. **Direct inoculation** through trauma, burns, surgery, contaminated dressings, or other disruptions of the skin barrier leads to cutaneous or soft-tissue infection.
3. **Ingestion** can lead to gastrointestinal disease, particularly in highly susceptible hosts.
4. **Healthcare-associated exposure** is uncommon but important during outbreaks linked to contaminated materials, procedures, or construction-related environmental disturbance.

Mucormycosis is **not ordinarily transmitted from person to person**.

### 2.3 Major host and environmental risk factors

| Risk factor | Mechanistic or epidemiological relevance | Typical clinical association |
|---|---|---|
| Uncontrolled diabetes mellitus, especially diabetic ketoacidosis | Acidosis and hyperglycemia increase available iron, impair phagocyte function, and can enhance host-receptor interactions | Rhino-orbital/rhino-orbital-cerebral disease |
| Hematological malignancy and prolonged neutropenia | Loss of neutrophil-mediated hyphal killing | Pulmonary or disseminated disease |
| Hematopoietic stem-cell transplantation | Neutropenia, graft-versus-host disease, corticosteroids, and other immunosuppression | Pulmonary/disseminated disease |
| Solid-organ transplantation | Combined immunosuppression and, in some patients, metabolic or renal risk factors | Pulmonary, disseminated, or localized disease |
| High-dose or prolonged corticosteroids | Impair macrophage and other immune functions and can worsen hyperglycemia | Multiple forms |
| Severe trauma, burns, or extensive wounds | Direct inoculation and loss of the epithelial barrier; disease can occur without classic immunodeficiency | Cutaneous/soft-tissue disease |
| Deferoxamine treatment and iron-overload states | Deferoxamine can act as an exogenous siderophore for some Mucorales; iron promotes fungal growth | Historically disseminated or aggressive disease |
| Prematurity, severe malnutrition, or major gastrointestinal compromise | Important in subsets of gastrointestinal disease | Gastrointestinal disease |
| SARS-CoV-2 infection in the presence of diabetes and corticosteroid exposure | The 2021 Indian surge was strongly associated with uncontrolled diabetes and steroid use; SARS-CoV-2 alone is not sufficient explanation | Predominantly rhino-orbital disease |
| Environmental disturbance, construction, natural disasters, or contaminated medical material | Increased spore exposure or direct inoculation | Outbreaks or traumatic disease |
| Prior mold-active prophylaxis lacking Mucorales activity, especially voriconazole exposure | Can shift the fungal ecology in high-risk hematology patients; breakthrough mucormycosis is recognized | Pulmonary/disseminated disease |

These associations are supported by large case reviews and contemporary pathogenesis reviews, although their relative frequency differs substantially between India, Europe, and North America (PMIDs: **16080086**, **30899607**, **37808914**; [Roden et al., 2005](https://pubmed.ncbi.nlm.nih.gov/16080086/), [Prakash and Chakrabarti, 2019](https://pubmed.ncbi.nlm.nih.gov/30899607/), [Alqarihi et al., 2023](https://pubmed.ncbi.nlm.nih.gov/37808914/)).

Smoking, alcohol consumption, diet, exercise, and occupation are **not established independent causes** in the general population. Their relevance is mainly indirect—for example, through diabetes control, trauma exposure, or environmental spore contact.

### 2.4 Genetic risk and protective factors

- **No human causal variants, susceptibility loci, modifier genes, or protective alleles have been validated for routine clinical use.**
- ClinVar, ClinGen, GWAS, or pharmacogenomic findings should not be represented as established mucormycosis causal variants.
- Primary immunodeficiency can increase susceptibility to invasive fungal disease generally, but a specific inherited mucormycosis syndrome is not established.
- Protective host factors are principally **functional rather than genotypic**: intact skin and mucosal barriers, adequate neutrophil and macrophage function, controlled glucose and acid–base status, and avoidance of unnecessary deferoxamine or immunosuppression.
- Posaconazole prophylaxis in selected high-risk hematology populations reduces invasive fungal infection overall, but it is not universal mucormycosis prophylaxis and breakthrough infection remains possible.

### 2.5 Gene–environment interactions

No validated inherited **G×E interaction** is available for clinical prediction. The best-established interactions are instead **host physiological state–pathogen interactions**:

- Hyperglycemia and acidosis alter iron binding and phagocyte function, increasing environmental Mucorales’ ability to germinate and invade.
- Corticosteroid exposure can combine with diabetes or transplantation-related immunosuppression.
- Trauma converts an otherwise poorly invasive environmental exposure into direct tissue inoculation.
- Experimental changes in expression of host receptor genes such as **HSPA5**—which encodes GRP78—are not inherited pathogenic variants.

---

## 3. Phenotypes

### General phenotype pattern

Mucormycosis can occur at **any age**. Most invasive forms are **acute or subacute, severe, and progressive**, although occasional rhino-orbital or cutaneous infections follow a more indolent course. Phenotype frequencies depend heavily on the underlying host population; therefore, qualitative frequencies are more defensible than a single universal percentage.

Black necrotic eschar is characteristic when present but is **neither universal nor required for diagnosis**. Fever may also be absent in deeply immunosuppressed patients.

| Clinical form and relative occurrence | Symptoms, signs, and laboratory/imaging abnormalities | Onset, severity, and progression | Major quality-of-life effects | Candidate phenotype strings for HPO mapping |
|---|---|---|---|---|
| **Rhino-orbital/rhino-orbital-cerebral:** common, especially with diabetes | Nasal obstruction or blood-tinged discharge; facial, dental, sinus, or periorbital pain; headache; facial swelling; nasal or palatal ulcer/necrosis; ophthalmoplegia, diplopia, ptosis, proptosis, reduced vision; cranial neuropathy; with cerebral extension, altered mental status, focal deficits, or seizures | Usually acute to subacute and progressive over days; can occasionally be indolent. Orbital or cerebral involvement marks advanced local extension | Vision loss, facial disfigurement after debridement, pain, anosmia, neurologic disability, communication and eating difficulties | Fever; Headache; Facial pain; Nasal obstruction; Proptosis; Ophthalmoplegia; Diplopia; Ptosis; Visual impairment; Cranial neuropathy; Seizure; Altered consciousness |
| **Pulmonary/sino-pulmonary:** common in malignancy and transplantation | Fever, cough, dyspnea, pleuritic chest pain, hemoptysis; CT may show nodules, consolidation, cavitation, halo or reversed-halo signs, or vessel invasion. Massive hemoptysis can occur when a major vessel is eroded | Often rapidly progressive; hypoxemic respiratory failure and dissemination are possible | Respiratory limitation, oxygen dependence, hemoptysis-related anxiety, prolonged hospitalization, loss of lung tissue after surgery | Fever; Cough; Dyspnea; Chest pain; Hemoptysis; Respiratory failure |
| **Cutaneous/soft-tissue:** the third major presentation in the 2023 review; often trauma-associated | Painful erythema, swelling, induration, pustules or plaques followed by necrosis and black eschar; possible extension to muscle, bone, or vessels | Can progress quickly from a deceptively small lesion to deep necrosis; occasional subacute lesions occur | Pain, scarring, contractures, amputation or major reconstructive surgery, impaired mobility | Skin ulcer; Cutaneous necrosis; Pain; Edema; Reduced mobility |
| **Gastrointestinal:** uncommon overall; overrepresented in selected neonatal, malnourished, or critically ill populations | Abdominal pain and distension, nausea, vomiting, gastrointestinal bleeding, bowel necrosis, perforation, peritonitis | Often nonspecific initially, followed by abrupt clinical deterioration | Major abdominal surgery, short-bowel or nutritional problems, prolonged critical illness | Abdominal pain; Abdominal distension; Nausea; Vomiting; Gastrointestinal hemorrhage; Intestinal perforation |
| **Renal or other isolated-organ disease:** geographically variable and uncommon | Flank pain, fever, hematuria or renal dysfunction in renal disease; other single-organ syndromes depend on the site | May initially mimic bacterial infection, malignancy, or infarction | Organ loss, chronic kidney impairment, or site-specific disability | Hematuria; Flank pain; Acute kidney injury |
| **Disseminated disease:** uncommon but especially lethal | Fever and nonspecific systemic deterioration with two or more noncontiguous sites; pulmonary, CNS, hepatic, splenic, renal, cardiac, or other involvement | Fulminant or rapidly progressive, particularly with persistent neutropenia or hematological malignancy | Critical illness, multiorgan dysfunction, severe neurologic or functional sequelae in survivors | Fever; Sepsis; Multiorgan dysfunction; Altered consciousness |

**Evidence source:** human clinical reviews and case series, especially PMIDs **37808914** and **16080086**, and the 2026 clinical review ([nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565)).

No disease-specific behavioral phenotype exists beyond delirium, altered consciousness, or neuropsychiatric impairment secondary to CNS disease, critical illness, or treatment.

---

## 4. Genetic and molecular information

### 4.1 Human causal genes, variants, and chromosomal abnormalities

**Not applicable.** Mucormycosis is caused by fungal infection, not by a germline or somatic human mutation.

Accordingly:

- There are no ACMG/AMP-classified causal human variants.
- There are no relevant gnomAD causal-allele frequencies.
- Germline versus somatic variant origin, loss- versus gain-of-function inheritance, penetrance, and human chromosomal abnormalities are not applicable.
- Human WES/WGS, karyotyping, chromosomal microarray, and single-gene testing are not diagnostic tests for mucormycosis itself.
- Testing for an underlying immunodeficiency may be appropriate in an unusual clinical context, but that evaluates host susceptibility rather than establishing the fungal diagnosis.

### 4.2 Molecular determinants relevant to pathogenesis

These are **virulence factors or infection-induced host responses**, not human disease-causing mutations.

| Molecule/process | Role and evidence |
|---|---|
| **HSPA5/GRP78** | GRP78 can function as an epithelial or endothelial receptor for selected Mucorales. Endothelial GRP78 was required for *Rhizopus*-mediated invasion and disease in experimental diabetic-mouse models. Evidence is principally in-vitro and animal based, not a human genetic association (PMID: **20484864**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/20484864/)). |
| **CotH invasins, especially CotH3** | Fungal CotH proteins participate in attachment and invasion. CotH3-mediated host-cell invasion and antibody experiments support a pathogenic role in experimental models (PMID: **24355926**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/24355926/)). |
| **Integrin α3β1 and EGFR signaling** | Experimental airway-epithelial studies implicate integrin α3β1 and EGFR phosphorylation in alveolar epithelial invasion. EGFR inhibitors protected cultured airway cells, but this does **not** establish cetuximab or gefitinib as clinical treatments (PMID: **37808914**). |
| **Iron-acquisition systems** | Mucorales use high-affinity iron uptake, siderophore-mediated acquisition, and other iron-scavenging mechanisms. Increased host free iron is an important driver of experimental and clinical susceptibility. |
| **Mucoricin** | A ricin-like toxin identified in *R. delemar* and related organisms; deletion and antibody studies support its importance in mouse pathogenesis. The precise contribution across all human pathogens and clinical syndromes remains under investigation (Soliman et al., 2021, [nature.com](https://www.nature.com/articles/s41564-020-00837-0); reviewed in PMID **37808914**). |
| **Fungal genome features** | Genome expansion and families involved in invasion, iron acquisition, and stress adaptation are research targets. Fungal genomic findings should not be entered as human pathogenic variants. |

### 4.3 Modifier genes and epigenetics

- No validated human modifier genes are available.
- No clinically validated disease-associated human DNA-methylation, histone-modification, or chromatin signature exists.
- Infection-induced transcriptional changes should not be mislabeled as inherited epigenetic defects.
- Fungal gene regulation remains an active research area; RNA interference and CRISPR-based methods are promising, but the Mucorales molecular toolbox remains less developed than that for many other fungi (PMID: **37808914**).

---

## 5. Environmental information

### Environmental and lifestyle contributors

Mucorales are widespread in soil, decaying vegetation, food material, dust, and other organic substrates. Exposure alone is common and usually insufficient to cause invasive disease; the critical determinant is the combination of **inoculum, route, and host susceptibility**.

Relevant environmental circumstances include:

- Soil or plant-material inoculation during major trauma
- Burns and extensive wound contamination
- Construction activity near highly immunocompromised patients
- Natural disasters involving traumatic wounds and environmental fungal contamination
- Contaminated healthcare materials during uncommon outbreaks

No specific dietary pattern, exercise level, smoking behavior, or alcohol exposure has been shown to prevent or cause mucormycosis independently. Good diabetes management and avoiding unnecessary corticosteroid exposure are more actionable risk-reduction measures.

### Infectious-agent taxonomy

The etiologic agents are fungi in the order Mucorales. NCBITaxon identifiers are intentionally omitted because they were not independently verified. The pathogen list should be stored at genus/species level with synonyms preserved, because names such as *Rhizopus arrhizus/R. oryzae*, *R. delemar*, and historical *Absidia* nomenclature can otherwise lead to fragmented records.

---

## 6. Mechanism and pathophysiology

### 6.1 Ordered causal chain

1. **Environmental exposure plus inhalation, traumatic inoculation, or ingestion** delivers Mucorales spores to the respiratory tract, damaged skin/soft tissue, or gastrointestinal tract.

2. **A disrupted epithelial barrier or impaired phagocyte defense leads to failure to contain the spores.** Neutropenia, transplantation-related immunosuppression, corticosteroids, severe wounds, uncontrolled diabetes, and ketoacidosis are the major clinical settings. In an immunologically intact host, macrophages inhibit spore germination and neutrophils contribute to hyphal damage.

3. **Failure of containment results in spore germination and hyphal growth.** Hyperglycemia, acidosis, corticosteroid-related immune impairment, and increased iron availability favor this transition in experimental systems.

4. **Fungal adhesion and receptor-mediated host-cell interaction lead to epithelial or endothelial invasion.**  
   - **Sinonasal branch:** fungal CotH-family interactions and epithelial GRP78 contribute to nasal epithelial invasion in experimental models.  
   - **Alveolar branch:** integrin α3β1 and EGFR-associated signaling contribute to airway/alveolar epithelial invasion in cultured-cell experiments.  
   - **Vascular branch:** endothelial GRP78 participates in endothelial invasion by *Rhizopus* in experimental models.  
   These receptor mechanisms are demonstrated for particular organism–cell systems; their universality across every Mucorales genus and every human case is **inferred, not established**.

5. **Iron acquisition and fungal virulence-factor production lead to continued hyphal growth and tissue injury.** Acidosis reduces the effectiveness of normal host iron sequestration; Mucorales acquire iron through high-affinity uptake and siderophore-related systems. Mucoricin provides an additional tissue-injury mechanism in experimental models.

6. **Hyphal invasion of arterial and other vascular walls leads to endothelial damage, intravascular thrombosis, and vascular occlusion.**

7. **Vascular occlusion results in ischemia, infarction, and coagulative tissue necrosis.** This produces necrotic nasal or palatal tissue, cutaneous eschar, pulmonary infarction, or bowel necrosis. Angioinvasion also compromises delivery of leukocytes and antifungal drug to infected tissue.

8. **Local extension or hematogenous spread leads to the clinical syndrome:**  
   - Sinus disease **leads to** orbital extension, visual loss, cavernous-sinus or cerebral involvement.  
   - Pulmonary disease **leads to** respiratory failure, major-vessel erosion and hemoptysis, or dissemination.  
   - Cutaneous disease **leads to** progressive soft-tissue, muscle, bone, or vascular necrosis.  
   - Gastrointestinal disease **leads to** transmural infarction, hemorrhage, perforation, and peritonitis.  
   - Hematogenous dissemination **results in** multifocal organ infection and frequently death.

9. **Delayed diagnosis, persistent immune suppression, unresectable disease, or irreversible metabolic derangement leads to continued tissue destruction and adverse outcome.** The precise sequence in an individual patient is often inferred from pathology and imaging because early human tissue is rarely available for serial study.

### 6.2 Cellular and immune processes

- **Alveolar and tissue macrophages:** important early defense against spore germination; corticosteroids and some diabetic states impair this defense.
- **Neutrophils:** major effectors against hyphae through oxidative and nonoxidative mechanisms. Prolonged neutropenia is therefore a major risk factor.
- **Nasal and airway epithelial cells:** initial barriers and participants in experimental receptor-mediated invasion.
- **Vascular endothelial cells:** targets of angioinvasion, linking fungal invasion to thrombosis and infarction.
- **Platelets, coagulation pathways, and inflammatory cells:** participate in vascular occlusion and tissue injury, although no single host pathway is a validated clinical biomarker.

Candidate biological-process labels for later GO mapping include: spore germination; phagocytosis; leukocyte chemotaxis; iron ion homeostasis; receptor-mediated endocytosis; inflammatory response; blood coagulation; thrombosis; ischemia; and necrotic cell death. Candidate cell-type labels for CL mapping include alveolar macrophage, neutrophil, nasal epithelial cell, alveolar epithelial cell, and vascular endothelial cell.

### 6.3 Protein, metabolic, and tissue-level abnormalities

- There is no inherited human protein-folding defect.
- The key biochemical abnormalities are **hyperglycemia, ketoacidosis/acidosis, increased accessible iron, and infection-induced receptor signaling**.
- Tissue damage is driven principally by **angioinvasion–thrombosis–ischemia–necrosis**, supplemented by direct fungal injury and inflammatory responses.
- Mucoricin is a fungal toxic effector rather than a defective human protein.

### 6.4 Molecular profiling and advanced technologies

**Established research findings**

- Host RNA sequencing and cell-based studies helped identify EGFR-associated responses during early *Rhizopus* interaction with airway epithelial cells.
- Fungal transcriptomic and genomic studies have identified invasion, iron-acquisition, stress-response, and toxin candidates.
- Mouse experiments provide causal evidence for selected GRP78, CotH3, iron, and mucoricin mechanisms.

**Not established for routine clinical use**

- No validated human blood transcriptomic, proteomic, metabolomic, lipidomic, or epigenomic diagnostic signature.
- No clinically actionable single-cell or spatial-transcriptomic atlas of human mucormycosis.
- No standardized multi-omics prognostic classifier.
- No human genome-wide CRISPR screen that defines routine clinical susceptibility.
- No validated molecular biomarker that replaces tissue diagnosis or predicts individual survival.

The 2023 review specifically identifies rapid molecular diagnosis, better genetic tools, iron biology, and mycotoxins as important research areas. The 2026 review additionally highlights new antifungals, host-directed immune augmentation, antivirulence immune therapeutics, and risk-based management as research priorities ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10552646/); [nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565)).

---

## 7. Anatomical structures affected

### Organ level

**Primary sites**

- Nasal cavity and paranasal sinuses
- Orbit and eye, by direct extension
- Brain, meninges, cavernous sinus, and cranial nerves
- Lung and pleura
- Skin, subcutaneous tissue, muscle, and occasionally bone
- Gastrointestinal tract
- Kidney in geographically variable isolated renal disease

**Secondary/disseminated sites**

- Liver, spleen, heart, and other organs
- Major arteries and other vascular structures
- Multiple noncontiguous organs in disseminated infection

Body systems involved include respiratory, nervous, visual, integumentary, musculoskeletal, digestive, renal, cardiovascular, and—through diabetes and ketoacidosis—endocrine/metabolic systems.

### Tissue, cell, and subcellular levels

- **Epithelial tissue:** nasal, sinus, airway, alveolar, skin, and gastrointestinal barriers.
- **Vascular tissue:** endothelium and vessel walls; angioinvasion is a central pathological feature.
- **Immune cells:** macrophages and neutrophils are the principal early cellular defenses.
- **Connective tissue, muscle, and bone:** involved by contiguous extension in cutaneous or rhino-orbital infection.
- **Subcellular sites:** cell-surface receptor complexes, GRP78-associated host membranes, EGFR signaling machinery, phagocyte phagolysosomal compartments, and fungal iron-acquisition systems. GRP78 is also an endoplasmic-reticulum chaperone, but infection experiments concern its stress-associated cell-surface role.

### Localization and lateralization

- Rhino-orbital disease often begins **unilaterally**, but contralateral or intracranial extension can occur.
- Pulmonary lesions may be solitary, multifocal, unilateral, or bilateral.
- Cutaneous disease usually begins at the inoculation or wound site.
- Disseminated disease is multifocal rather than lateralized.

Candidate UBERON mapping strings include nasal cavity, paranasal sinus, orbit, eye, brain, lung, skin, skeletal muscle, bone, stomach, intestine, kidney, and vascular endothelium; identifiers require ontology verification.

---

## 8. Temporal development

### Onset

- **Age:** any age; distribution follows the underlying risk population. Gastrointestinal disease has particular relevance in some premature neonates and severely compromised children, whereas diabetic and transplant-associated disease is more frequent in adults.
- **Pattern:** usually acute or subacute after the vulnerable period begins. A precise incubation period is generally unknown because environmental exposure cannot usually be timed.
- **Exceptions:** indolent rhino-orbital, cutaneous, or isolated-organ infections can evolve over weeks.

### Progression and course

There is no universally accepted cancer-like staging system. A practical pathological sequence is:

1. Localized epithelial or soft-tissue infection
2. Hyphal tissue invasion
3. Angioinvasion and necrosis
4. Contiguous extension or hematogenous dissemination
5. Organ failure or death if uncontrolled

This sequence is useful mechanistically but should not be presented as a validated prognostic staging instrument.

- **Rate:** often rapid, with meaningful progression over days.
- **Course:** progressive rather than episodic or relapsing-remitting.
- **Duration:** acute infection requiring weeks to months of treatment; not normally a lifelong chronic infection.
- **Spontaneous remission:** not an expected outcome of invasive disease.
- **Relapse:** possible if treatment is stopped prematurely or profound immunosuppression recurs.
- **Critical intervention window:** there is no validated numerical “golden hour,” but diagnostic sampling, active antifungal therapy, metabolic correction, and surgical assessment should proceed urgently and in parallel rather than sequentially over several days.

---

## 9. Inheritance and population

### Epidemiology

Mucormycosis is uncommon but probably substantially underdiagnosed, especially where tissue sampling and molecular mycology are limited.

- A 2024 modeling study estimated approximately **211,000 mucormycosis cases annually worldwide**. This is a model-based global burden estimate, not a registry count, and substantial uncertainty remains (Denning, *Lancet Infectious Diseases*, 2024; PMID: **38224789**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/38224789/)).
- A single dependable global incidence per 100,000 person-years or point prevalence is not available because denominators, diagnostic intensity, and host populations differ greatly.
- India bears a disproportionate reported burden, driven in part by diabetes, trauma-related disease, diagnostic recognition, and population size. The 2021 COVID-associated surge occurred principally against a background of uncontrolled diabetes and corticosteroid use (PMIDs: **30899607**, **37808914**).
- In Europe and North America, hematological malignancy and transplantation account for a larger share of many reported series than in diabetes-predominant settings.
- A modest male predominance is reported in several case series, but no fixed biological sex ratio is established; occupational exposure and underlying-disease distributions are potential confounders.

### Genetic inheritance fields

All of the following are **not applicable to mucormycosis itself**:

- Autosomal dominant, autosomal recessive, X-linked, mitochondrial, or polygenic inheritance
- Penetrance and expressivity
- Genetic anticipation
- Germline mosaicism
- Founder variants
- Consanguinity-related risk
- Carrier frequency
- Geographic distribution of causal human variants

Population differences reflect pathogen ecology, healthcare access, diabetes, transplantation, trauma, and reporting—not established population-specific causal alleles.

---

## 10. Diagnostics

### 10.1 Diagnostic approach

Diagnosis requires the integration of host risk, clinical syndrome, imaging, and mycological evidence. Treatment should not be delayed until species-level identification when invasive mucormycosis is strongly suspected.

#### Histopathology and direct microscopy

- Obtain tissue from necrotic and viable margins when feasible.
- Broad, ribbon-like, pauciseptate or sparsely septate hyphae with irregular/right-angle branching support Mucorales infection.
- Angioinvasion, thrombosis, infarction, and necrosis are important findings.
- Morphology alone cannot reliably identify the genus or species and can occasionally be confused with other molds.
- Direct KOH, fluorescent brightener, or histological examination can provide rapid evidence before culture results.
- Histopathology can establish invasive disease even when culture is negative.

#### Culture and identification

- Culture fresh tissue or other appropriate specimens using fungal culture methods.
- Culture sensitivity is imperfect; excessive tissue grinding can reduce recovery of viable hyphae.
- Blood cultures are usually negative and are not a useful exclusion test.
- Species identification may use morphology combined with ITS or other fungal sequencing, depending on laboratory capability.
- Susceptibility testing is specialized; clinical breakpoints and treatment interpretation are less straightforward than for common bacteria.

#### Molecular tests

- Mucorales-specific PCR on tissue, bronchoalveolar-lavage fluid, or blood/serum is an important emerging culture-independent approach.
- Circulating Mucorales DNA can support earlier diagnosis and is a research/monitoring tool in specialist settings.
- Assays are not uniformly standardized or available, and a negative result does not exclude localized disease.
- PCR should supplement, not automatically replace, histopathology and culture.

The global guideline provides detailed recommendations for tissue diagnosis, imaging, culture, and molecular methods (Cornely et al., 2019; PMID: **31699664**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/31699664/)).

#### Nonspecific biomarkers

- Serum **galactomannan** is intended primarily for aspergillosis and is generally not a Mucorales marker.
- Serum **1,3-β-D-glucan** is often negative because Mucorales produce little of the target relative to several other pathogenic fungi.
- Negative galactomannan or β-D-glucan therefore does not exclude mucormycosis.
- Positive tests can reflect another fungal infection or coinfection and must be interpreted in context.
- There is no sufficiently sensitive and specific stand-alone blood biomarker for screening.

### 10.2 Imaging and procedural tests

| Site | Preferred evaluation |
|---|---|
| Suspected sinus/orbital/CNS disease | CT of sinuses to assess bone and sinus involvement; MRI of orbits and brain for soft-tissue, orbital, vascular, and intracranial extension; urgent nasal endoscopy and biopsy |
| Pulmonary disease | High-resolution chest CT; bronchoscopy with BAL and/or biopsy when safe and informative |
| Cutaneous disease | Deep biopsy including subcutaneous tissue; imaging if muscle, bone, or vascular extension is suspected |
| Gastrointestinal disease | Endoscopy or surgical exploration according to presentation; cross-sectional imaging for infarction or perforation |
| Disseminated disease | Imaging directed by symptoms and organ involvement; biopsy the safest accessible diagnostic site |

The reversed-halo sign on chest CT can be suggestive in an appropriate host but is not specific. CT and MRI findings alone cannot prove the diagnosis.

### 10.3 Clinical criteria and differential diagnosis

The revised **EORTC/MSGERC consensus definitions** classify invasive fungal disease as proven, probable, or possible principally for research and clinical-trial consistency; they should not be used to withhold treatment from a patient outside those definitions (Donnelly et al., 2020; PMID: **31802125**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/31802125/)).

Important differential diagnoses include:

- Invasive aspergillosis or another invasive mold infection
- Bacterial sinusitis, orbital cellulitis, or cavernous-sinus thrombosis
- Malignancy involving the sinuses, orbit, or lung
- Tuberculosis and other necrotizing pulmonary infections
- Necrotizing bacterial soft-tissue infection
- Vasculitis, embolic infarction, or noninfectious tissue necrosis
- Other causes of bowel ischemia or perforation

Distinguishing features include host context, broad pauciseptate hyphae, angioinvasion, culture/PCR results, and radiological pattern; no single feature is sufficient in every case.

### 10.4 Human genetic testing and other test modalities

| Test | Utility for mucormycosis |
|---|---|
| Human WGS/WES | Not indicated to diagnose the infection; isolate WGS may support outbreak or research studies |
| Human gene panels/single-gene testing | Only if separately evaluating a suspected underlying immunodeficiency |
| CMA, karyotype, FISH | Not applicable |
| Mitochondrial DNA or repeat-expansion testing | Not applicable |
| RNA-seq, proteomics, metabolomics, epigenomics | Research only; no validated routine clinical assay |
| Liquid biopsy | Circulating Mucorales DNA is promising in specialist settings, but not equivalent to standardized cancer liquid biopsy |
| Pulmonary-function testing | No diagnostic role; may assess reserve before/after major pulmonary disease or surgery |
| EEG/EMG/nerve-conduction testing | No routine role; use only for an independent neurologic question |
| Population screening | Not recommended for asymptomatic general-population or diabetic individuals |

---

## 11. Outcome and prognosis

### Survival and mortality

Mucormycosis is an acute, high-mortality infection, so conventional **5- or 10-year cancer-style survival rates are not meaningful**. Outcome is determined by site, extent, underlying host condition, speed of treatment, feasibility of surgery, and immune recovery.

- Historical review of **929 reported cases** found survival of only **3% among untreated patients**. Survival was approximately **70% among patients treated with both surgery and antifungal therapy**, but these were nonrandomized cases collected over decades and should not be interpreted as a modern comparative treatment effect (Roden et al., 2005; PMID: **16080086**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/16080086/)).
- Contemporary case fatality varies widely—roughly from substantial double-digit mortality in treated localized cohorts to very high mortality in disseminated, CNS, or uncontrolled hematological disease. A single universal percentage would be misleading.
- Disseminated infection, extensive CNS disease, persistent neutropenia, uncontrolled hematological malignancy, and delayed effective therapy are consistently adverse features.
- Patients whose diabetes/ketoacidosis or neutropenia can be rapidly corrected and whose localized infection can be resected generally have a better opportunity for cure.

### Morbidity and recovery

Survivors may experience:

- Monocular or binocular visual loss
- Cranial neuropathy, stroke-like deficits, seizures, or cognitive impairment
- Major facial tissue loss and disfigurement
- Loss of lung tissue or persistent respiratory limitation
- Limb dysfunction, amputation, scarring, or reconstructive surgery
- Renal impairment or electrolyte disorders from amphotericin B
- Nutritional problems after gastrointestinal surgery
- Psychological distress and prolonged hospitalization-related deconditioning

Recovery can be complete after limited disease, but extensive necrosis and CNS/orbital involvement often leave permanent deficits. No robust disease-specific EQ-5D, SF-36, PROMIS, or other quality-of-life norm is established.

### Prognostic biomarkers

No molecular biomarker is clinically validated for individual prognostication. Serial clinical examination, imaging, immune status, metabolic control, and treatment response remain primary. Circulating Mucorales DNA clearance is investigational rather than a universal treatment-stopping rule.

---

## 12. Treatment

> **Key evidence quote:** “Successful treatment depends on early detection and staging of the disease, timely initiation of antifungal therapy, surgical resection of infected tissue, reversal of immunodeficiencies, and correction of metabolic abnormalities.”  
> —*New England Journal of Medicine*, February 11, 2026 ([nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565)).

### 12.1 Treatment algorithm

1. **Treat suspected invasive disease as an emergency.** Obtain tissue and imaging promptly but do not postpone active antifungal therapy when suspicion is high.
2. **Start liposomal amphotericin B** unless a specialist identifies a compelling reason for an alternative.
3. **Obtain early surgical evaluation** for debridement or resection of devitalized infected tissue when feasible.
4. **Reverse predisposing conditions:** correct DKA and hyperglycemia, restore neutrophils where possible, and reduce corticosteroids or other immunosuppression when clinically safe.
5. **Assess response serially** using symptoms, examination, imaging, surgical findings, and immune recovery.
6. **Step down or switch to isavuconazole or posaconazole** in appropriate patients after initial control, when oral/extended outpatient therapy is needed, or when polyene therapy is unsuitable.
7. **Continue therapy for weeks to months**, individualized to immune reconstitution, clinical response, radiological stabilization/improvement, and adequacy of source control. No single duration fits all forms.

These principles are consistent with the ECMM/MSG global guideline and the 2026 review (PMID: **31699664**; [nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565)).

### 12.2 Pharmacotherapy

| Treatment | Role and mechanism | Important limitations/adverse effects |
|---|---|---|
| **Liposomal amphotericin B** | Preferred initial therapy. Global guidance generally uses **5–10 mg/kg/day**, with **10 mg/kg/day** recommended for CNS involvement. Amphotericin B binds fungal ergosterol and disrupts membrane integrity | Nephrotoxicity, potassium and magnesium wasting, infusion reactions, anemia; renal function and electrolytes require close monitoring |
| **Other amphotericin B lipid formulations** | Alternatives when liposomal amphotericin B is unavailable, according to specialist guidance | Still substantial toxicity; not all formulations are interchangeable |
| **Amphotericin B deoxycholate** | May be used in resource-limited circumstances when safer active options are unavailable | Greater nephrotoxicity and infusion-related toxicity |
| **Isavuconazonium sulfate**, converted to **isavuconazole** | IV/oral triazole option for initial therapy in selected patients, salvage treatment, or step-down. Inhibits fungal lanosterol 14α-demethylase and ergosterol synthesis | Drug interactions through CYP3A-related pathways, hepatic adverse effects, and **QT shortening**; contraindicated in familial short-QT syndrome. Evidence is not equivalent to a large randomized comparison with liposomal amphotericin B |
| **Posaconazole**, preferably delayed-release tablets or IV formulation when appropriate | Step-down or salvage option; same broad triazole target | Absorption and interaction problems, hepatotoxicity, QT prolongation; therapeutic drug monitoring is often useful, especially with uncertain exposure |
| **Voriconazole** | **Not active against Mucorales and not treatment for mucormycosis** | Prior exposure can be associated with breakthrough mucormycosis in high-risk settings |
| **Fluconazole and echinocandin monotherapy** | Not reliable Mucorales therapy | Should not be substituted for a Mucorales-active regimen |

The isavuconazole **VITAL study and matched case-control analysis** supported its use but was a single-arm study rather than a definitive randomized equivalence trial (Marty et al., 2016; PMID: **26969258**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/26969258/)). Posaconazole evidence includes salvage cohorts, which are vulnerable to selection and survivor bias.

### 12.3 Surgery and interventional care

- Repeated surgical debridement may be necessary for necrotic sinus, facial, orbital, cutaneous, or soft-tissue disease.
- Surgery removes poorly perfused infected tissue and improves source control.
- Pulmonary resection is considered for localized disease, persistent lesions in selected patients, or threatened/actual major-vessel hemoptysis.
- Gastrointestinal perforation or extensive infarction may require emergency resection.
- Orbital exenteration is individualized; it is not automatically required for every patient with orbital involvement. Decisions depend on visual potential, extent, progression, and overall prognosis.
- Surgery-associated survival benefit is supported mainly by observational evidence and is subject to confounding by operability and disease severity.

### 12.4 Supportive and rehabilitative care

- Insulin, fluids, electrolytes, and acid–base management for diabetes/DKA
- Neutrophil recovery and reduction of immunosuppression where feasible
- Renal-friendly medication review, electrolyte replacement, and monitoring during polyene therapy
- Pain control, wound care, nutrition, and management of bacterial coinfection when present
- Ophthalmology, neurology, maxillofacial, plastic-surgery, and reconstructive care
- Physical and occupational rehabilitation after critical illness, amputation, or neurologic injury
- Visual rehabilitation and psychological support after orbital/facial disease

### 12.5 Treatments not routinely recommended

- **Deferasirox adjunctive therapy:** biologically attractive as an iron chelator, but the small randomized DEFEAT Mucor trial raised safety/outcome concerns and did not establish benefit. It is not routine adjunctive treatment (PMID: **21937461**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/21937461/)).
- **Routine combination antifungal therapy:** preclinical and retrospective data exist, but no universal polyene–triazole or polyene–echinocandin combination has established superiority.
- **Hyperbaric oxygen, interferon-γ, granulocyte transfusions, or other immune augmentation:** highly selected or investigational, with insufficient evidence for routine use.
- **EGFR inhibitors, anti-GRP78 treatment, anti-CotH antibodies, and anti-mucoricin antibodies:** experimental mechanisms, not standard clinical care.

Gene therapy, CAR-T therapy, RNA therapy, and genotype-guided treatment are **not applicable as established mucormycosis treatments**. Stem-cell transplantation may treat an underlying malignancy but is itself a major risk context for mucormycosis.

No specific human pharmacogenomic variant currently guides initial drug selection or dose. Drug–drug interactions, absorption, organ function, and therapeutic drug monitoring are more immediately relevant than host genotype.

Candidate NCIT intervention labels include liposomal amphotericin B therapy, isavuconazonium sulfate therapy, posaconazole therapy, surgical debridement, and therapeutic surgical resection; identifiers were not verified.

---

## 13. Prevention

### Primary prevention

- Optimize diabetes prevention and glycemic control; promptly treat DKA.
- Avoid unnecessary or excessively prolonged corticosteroids and other immunosuppression.
- Avoid deferoxamine when an appropriate alternative exists in a patient at high risk.
- Use meticulous wound, burn, and surgical care.
- Protect highly immunocompromised patients from construction dust and major mold exposure using hospital engineering and infection-prevention measures.
- Investigate healthcare clusters promptly for contaminated products, procedures, or environmental sources.
- Counsel selected high-risk patients about avoiding intense soil, compost, and construction exposure when clinically appropriate.

There is **no licensed vaccine** against mucormycosis. WHO included Mucorales in the **high-priority group** of its 2022 fungal priority pathogens list, reflecting unmet research and public-health needs ([who.int](https://www.who.int/publications/i/item/9789240060241), published 2022).

### Secondary prevention and early detection

- No general-population, newborn, carrier, or cascade screening is indicated.
- Routine asymptomatic screening with serum β-D-glucan or galactomannan is not effective for excluding mucormycosis.
- In high-risk patients, new sinus pain, facial swelling, black nasal discharge, focal neurologic/orbital signs, necrotic skin lesions, or compatible pulmonary infiltrates should trigger urgent endoscopy/imaging and tissue sampling.
- Serial Mucorales PCR may assist specialist early-diagnosis strategies but is not a universal screening standard.

### Prophylaxis

Posaconazole prophylaxis is used in selected patients with prolonged neutropenia or other very high-risk hematological conditions to prevent invasive fungal infections overall. It should not be generalized to all people with diabetes or transplant recipients, and its mucormycosis-specific preventive effect is difficult to quantify. Prophylaxis choices should follow local epidemiology, susceptibility, interactions, and hematology/transplant guidance.

### Tertiary prevention

- Complete an adequate individualized treatment course.
- Continue surgical, clinical, and radiological follow-up until disease is controlled.
- Minimize recurrent immunosuppression and metabolic decompensation.
- Monitor renal function, electrolytes, hepatic function, drug exposure, and interactions.
- Provide reconstructive, visual, neurologic, nutritional, and functional rehabilitation.
- Reassess promptly for recurrence if new symptoms develop during renewed immune suppression.

Genetic counseling for familial transmission is **not applicable**. Counseling instead focuses on modifiable host risks, exposure reduction, and recognition of warning symptoms.

---

## 14. Other species and natural disease

Naturally occurring Mucorales infections have been reported in multiple animal groups, including ruminants, pigs, horses, dogs, cats, birds, and other species. Reported manifestations include gastrointestinal infection, lymph-node or disseminated disease, cutaneous lesions, and reproductive/placental involvement in some veterinary settings. Companion-animal disease is uncommon and often associated with major wounds, gastrointestinal compromise, or immunosuppression.

Comparative features include:

- **Similarities:** environmental acquisition, hyphal tissue invasion, necrosis, and, in many forms, vascular involvement.
- **Differences:** common anatomical presentations and host risk factors differ by species; veterinary case numbers are smaller and diagnostic reporting is less standardized.
- **Transmission:** mucormycosis is not considered a routine directly transmissible zoonosis. Humans and animals generally acquire infection independently from shared environmental reservoirs.
- **Cross-species susceptibility:** the same or related fungal genera can infect multiple hosts, but this does not imply an animal-to-human transmission cycle.

No breed-specific inherited predisposition, VBO identifier, causal animal ortholog, or NCBI Gene susceptibility ortholog is established for a mucormycosis knowledge-base entry. NCBITaxon identifiers for affected species and pathogens should be added only after direct lookup. A classic broad review of zygomycete disease remains useful background but predates many current taxonomy and diagnostic changes (Ribes et al., 2000; PMID: **10756000**, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/10756000/)).

---

## 15. Model organisms

| Model | Typical induction/system | Features recapitulated | Main uses | Limitations |
|---|---|---|---|---|
| **Diabetic/ketoacidotic mice** | Chemically induced diabetes or other DKA models, followed by intravenous, intranasal, or other challenge | Marked susceptibility to *Rhizopus*, tissue invasion, fungal growth, and aspects of vascular pathology | Iron biology, GRP78/CotH mechanisms, toxin studies, antifungal and antibody experiments | Artificial challenge and metabolic induction do not reproduce the full complexity of human diabetes |
| **Neutropenic or otherwise immunosuppressed mice** | Cytotoxic treatment, corticosteroids, or other immunosuppression plus challenge | Pulmonary or disseminated infection, tissue invasion, high fungal burden | Antifungal efficacy, host defense, dissemination, combination therapy | Regimens and inocula vary; survival results may not translate directly to patients |
| **Drosophila melanogaster** | Immunologically susceptible fly hosts infected with Mucorales | Conserved innate-defense and fungal-growth phenotypes | Higher-throughput pathogenesis, immune-pathway, and drug studies | No mammalian vasculature, adaptive immunity, or human-like diabetes/organ anatomy |
| **Galleria mellonella larvae** | Direct larval inoculation | Dose-dependent killing and treatment response | Virulence comparison and preliminary antifungal screening | Simple immune system; limited pharmacokinetic and anatomical relevance |
| **Zebrafish larvae** | Local or systemic infection, sometimes with immune manipulation | Live imaging of fungal–phagocyte interactions and dissemination | Innate immunity, vascular interaction, drug screening | Larval immunity and temperature/drug-exposure differences limit clinical extrapolation |
| **Cultured epithelial and endothelial cells** | *Rhizopus* or other Mucorales exposure in primary cells or lines such as airway epithelial models | Attachment, receptor signaling, endocytosis/invasion, and cell injury | GRP78, integrin α3β1, EGFR, CotH, and inhibitor experiments | Lack intact immunity, blood flow, thrombosis, and tissue architecture |
| **Primary macrophages/neutrophils and ex-vivo systems** | Spore or hyphal exposure | Phagocyte inhibition/killing and effects of steroids, glucose, or other host conditions | Innate host defense and immune-augmentation research | Short-lived systems and donor variability |

### Genetic and functional-genomics models

- Standardized humanized or transgenic mouse models specifically for mucormycosis are not routine.
- Fungal gene deletion, silencing, and complementation have been more informative than host knockout models for several virulence factors.
- CotH3 and mucoricin studies provide examples of fungal genetic perturbation combined with animal testing.
- RNAi and CRISPR/Cas-based approaches are promising but remain technically less mature in Mucorales than in model yeasts or *Aspergillus* (PMID: **37808914**).

### Overall model validity

Mouse models reproduce important elements of susceptibility, angioinvasive pathology, fungal burden, and treatment response, and therefore provide stronger causal evidence than association alone. Nevertheless, receptor pathways, antibody protection, toxin neutralization, and antifungal combinations demonstrated in mice or cultured cells must be labeled **preclinical** until confirmed in human trials. No current model captures the full combination of human diabetes, critical illness, immune suppression, mixed microbial exposure, diagnostic delay, and surgical management.

---

## Knowledge-base evidence summary

**Well supported by human clinical/pathological evidence**

- Mucorales etiology and major clinical syndromes
- Association with diabetes/DKA, neutropenia, transplantation, corticosteroids, trauma, and iron-related risk
- Angioinvasion causing thrombosis, ischemia, and necrosis
- Need for urgent Mucorales-active antifungal therapy, surgical source control when feasible, and host-factor reversal
- Poor prognosis with disseminated/CNS disease or persistent severe immunosuppression

**Supported mainly by in-vitro and animal evidence**

- GRP78-, CotH3-, integrin α3β1-, and EGFR-associated invasion mechanisms
- Mucoricin as a virulence factor
- Anti-CotH or anti-mucoricin immune strategies
- Several host-directed and combination-treatment approaches

**Not available or not applicable**

- Human causal gene, pathogenic variant, modifier allele, protective allele, or chromosomal abnormality
- Human inheritance, penetrance, carrier frequency, anticipation, or founder effect
- Clinically validated multi-omics, single-cell, spatial, epigenetic, or prognostic molecular signature
- Universal screening biomarker or population-screening program
- Licensed vaccine
- Established gene, cell, RNA, or genotype-guided therapy
- Disease-specific quality-of-life norms
- A single reliable global incidence per 100,000 or universal contemporary mortality rate

The most appropriate recent anchor references for the entry are the 2023 pathogenesis/management review (PMID: **37808914**), the ECMM/MSG global guideline (PMID: **31699664**), the 2024 global-burden analysis (PMID: **38224789**), and the comprehensive 2026 *New England Journal of Medicine* review ([nejm.org](https://www.nejm.org/doi/full/10.1056/NEJMra2412565)).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:20484864` (1 mention) - Sustained exposure to 3,4-methylenedioxymethamphetamine induces the augmentation of exocytotic serotonin release in rat organotypic raphe slice cultures.
  - shared terms: exposure

Weighed against this report's own most characteristic terms: `disease`, `tissue`, `host`, `fungal`, `mucorale`, `mucormycosis`, `clinical`, `infection`, `treatment`, `human`, `diabete`, `patient`, `gastrointestinal`, `pulmonary`, `immune`, `invasive`, `exposure`, `cutaneous`, `immunosuppression`, `disseminated`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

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