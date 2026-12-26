---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-26T22:30:31.531022'
end_time: '2026-12-26T22:40:42.931813'
duration_seconds: 611.4
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: EED-Related Overgrowth
  mondo_id: MONDO:0060510
  category: Mendelian
  causal_genes: EED
  omim_id: OMIM:617561
  synonyms: COGIS; EED-related overgrowth syndrome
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
  web_search_requests: 6
  num_turns: 22
  total_cost_usd: 1.7687272600000004
  session_id: 08c39d24-19f9-49b8-be1f-53deafc04433
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 185
  retrieval_calls: 183
  assistant_text_blocks: 4
citation_count: 49
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 12
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:30973693
  - PMID:32243864
  relevance_assessed: 34
  on_topic: 24
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 102
  verified: 92
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 52
  not_configured: 4
  not_configured_terms:
  - EXT_ID:30793471
  - ORPHA:659396
  - OMIM:617561
  - MGI:95286
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** EED-Related Overgrowth
- **MONDO ID:** MONDO:0060510 (if available)
- **Causal gene(s):** EED
- **OMIM:** OMIM:617561
- **Synonyms:** COGIS; EED-related overgrowth syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **EED-Related Overgrowth** covering all of the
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

## Summary

Full text was obtained for one article, PMC13635803 (Song et al. 2026), via the NCBI efetch fallback. Most of the other requested sources failed or returned metadata only. Quotes from the non-preapproved sources are short and marked as verbatim. Anything described as "summary" comes from the fetch tool's model-extracted summary, not the page text.

## Failures (not retried)

- **Europe PMC fullTextXML, PMC13635803:** HTTP 500. Permanent for this URL, so re-sending it would fail the same way.
- **Wiley, https://onlinelibrary.wiley.com/doi/10.1002/mgg3.70286:** HTTP 403.
- **Europe PMC fullTextXML, PMC12405997** (the only PMCID in the search results): HTTP 500.
- **Crossref, https://api.crossref.org/works/10.5734/JGM.2021.18.1.70:** HTTP 429. No Retry-After was shown, so I did not retry.
- **koreamed.org:** not fetched. You gave only the host and I did not guess an article URL.

## (a) PMC13635803 via NCBI efetch: read

URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13635803

Verbatim text was read for the front matter, abstract, introduction, and most of the phenotype table. Roughly characters 79,832 to 139,916 were available only as a summary, and I did not read that span verbatim.

- **Bibliographic (verbatim XML):** "Mosaicism for Cohen–Gibson Syndrome in a Female Individual With Overgrowth and Neurodevelopmental Delay." Song F, Michels M, Betz B, Vorhoff W, Neuhann T, Senninger L, Wieczorek D. Mol Genet Genomic Med 2026;14(10):e70286. DOI 10.1002/mgg3.70286. PMCID PMC13635803. PMID 42830684. Epub 05 Oct 2026. CC BY.
- **Case:** A 12-year-old girl, the only affected person in three generations. Born at 36+3 weeks by cesarean, birth weight 4500 g (+3.76 SD), birth OFC 38 cm (+3.05 SD), postnatal hypotonia. Unsupported walking at about 24 months, first words at about 30 months. At age 12: height 173.5 cm (+2.97 SD), OFC 55.5 cm (+1.64 SD). Features included hypertelorism, narrow palpebral fissures, large posteriorly rotated ears, genu valgum, short first and fifth metacarpals, increased patellar reflexes, and a systolic murmur with valvular insufficiency.
- **Variant (verbatim abstract):** "A likely pathogenic mosaic EED variant c.1091G > T; p.(Trp364Leu) was identified" (verbatim). Variant allele fractions were 31% in blood, 30% in saliva, and 11% and 17% in two buccal samples. "Deep sequencing confirmed the variant and its de novo origin in the parents' samples." (verbatim) Summary: NM_003797.5, exon 10, ACMG PS2/PM2_Supporting/PP3/PP4.
- **Phenotype frequencies (verbatim Frequency column, n/N):** fetal/early overgrowth 22/22; macrocephaly 12/17; large hands and feet 15/15; advanced bone age 7/10; global developmental delay/ID 22/22; gross motor delay 6/6; fine motor delay 5/7; language disorder 11/13; social development delay 4/5; advanced osseous maturation 6/10; metaphyseal flaring 4/6; cervical spine abnormalities 4/8; flattened metaphyses 1/2; coxa valga/hip dislocation/leg length discrepancy 3/6; osteopenia 3/6; joint hypermobility 6/9; round face/broad forehead 19/20; hypertelorism 17/22; depressed nasal bridge 13/19; large/prominent ears 15/15; retrognathia/micrognathia 11/17; prominent philtrum/horizontal chin crease 16/20; facial hypotonia/open mouth 5/12; epicanthus 5/12; high anterior hairline 6/15; ophthalmological abnormalities 14/14; myopia 7/10; strabismus 4/9.
  - From the summary only: ptosis 6/10; scoliosis/kyphosis 8/12; hypotonia 9/12; hernias 6/10; feeding difficulties 1/4; congenital heart defect 8/14; valvular anomaly/murmur 2/4; epilepsy 8/22; normal endocrine labs 7/9.
- **EED variants reported (verbatim table row, distinct entries):** c.906A>C p.(Arg302Ser); c.772C>T p.(His258Tyr); c.904A>G p.(Arg302Gly); c.707G>C p.(Arg236Thr); c.581A>G p.(Asn194Ser); c.706A>G p.(Arg236Gly); c.917_919delinsCGG p.(Arg306_Asn307delinsThrAsp); c.710A>G p.(Asp237Gly) and p.(Asn237Gly) (the two spellings both appear in the table); c.773A>T p.(His258Leu); c.1091G>T p.(Trp364Leu) (this study). The table lists P5-6 as c.581A>G plus c.706A>G. The table column alignment is uncertain, and the summary's count of "11 disease-causing variants" does not match what I can count.
- **Inheritance:** Per-patient inheritance is not given in the text I read. The introduction says the 21 published individuals carry "heterozygous germline pathogenic variants" (verbatim quote, most commonly de novo). The summary adds that the variant was absent in both parents.
- **Published individuals:** The table has 21 patient columns (patients 1–21), plus this patient. The verbatim introduction says "All 21 published individuals with EED-related conditions" (verbatim).
- **Familial Korean case (Kang and Kim 2021):** The table labels patients 14 (proband), 15 (younger sister), 16 (younger brother), and 17 (mother) as Kang and Kim 2021. Their variant column reads c.581A>G p.(Asn194Ser), subject to the alignment caveat above.
- **Functional and structural (verbatim intro and abstract, plus summary):** "EED plays a key role by recognizing H3K27me3 marks" (verbatim). The abstract says DNA methylation "revealed a high-confidence epigenetic signature consistent with a PRC2" complex-associated disorder (paraphrased). Summary: Trp364 lies in the WD40 repeat domain and forms part of the H3K27me3-binding aromatic cage. No functional assays were performed.
- **Tumour data:** None in the article (summary).
- **Management (verbatim abstract):** "Deep sequencing and multi-tissue analysis are crucial for accurate diagnosis, management, and genetic counseling" (verbatim). The article gives no clinical management guidance.
- **Prevalence (summary):** described as "ultra-rare"; gnomAD v4.1.0 allele frequency 6.284 × 10⁻⁷ for this variant.
- **Limitations (summary):** single case, no functional assays, unclear link between mosaic level and severity.

## (b) Europe PMC search (resultType=lite)

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30793471%20OR%20EXT_ID:40539649%20OR%20EXT_ID:30973693%20OR%20EXT_ID:37840385%20OR%20EXT_ID:31724824&format=json&resultType=lite (HTTP 200, 5 hits)

| PMID | PMCID | isOpenAccess | Citation |
|---|---|---|---|
| 40539649 | PMC12405997 | Y | Cyrus SS et al. Functional analysis of human EED variants using Drosophila. Genetics 2025;231(1):iyaf120. DOI 10.1093/genetics/iyaf120. Full text failed (HTTP 500). |
| 30973693 | none | Y | Sequerra Amram Cohen A, Gibson WT. EED-Related Overgrowth. GeneReviews, bookid NBK540017 (1993 record). |
| 37840385 | none | N | Goel H et al. EED related overgrowth: First report of multiple members in a single family. Am J Med Genet A 2024;194(2):374-382. DOI 10.1002/ajmg.a.63438. |
| 31724824 | none | N | Cyrus S et al. PRC2-complex related dysfunction in overgrowth syndromes. Am J Med Genet C 2019;181(4):519-531. |
| 30793471 | none | N | Griffiths S et al. EED and EZH2 constitutive variants: A study to expand the Cohen-Gibson syndrome phenotype. Am J Med Genet A 2019;179(4):588-594. |

Only 40539649 has a PMCID. No other fullTextXML fetches were attempted, since those articles have no PMCID.

## (c) rarediseases.org (NORD)

URL read: https://rarediseases.org/rare-diseases/cohen-gibson-syndrome/ (HTTP 200, HTML)

Verbatim text was read to about character 39,930 of 63,778. The rest is a summary. "Last updated: 3/13/2024". Acknowledgment: William T. Gibson.

- **Verbatim (no n/N tables):** Signs listed as developmental delay (including speech), intellectual disability, tall stature, large head size, unusual facial features, and large hands and feet.
- **Inheritance:** "Cohen-Gibson syndrome is considered to be an autosomal dominant condition" (quote).
- **Prevalence:** "As of 2024, fewer than 10 patients with this disorder have been reported in the medical literature." (quote). Also: "the true incidence and prevalence of the condition is unknown" (quote snippet).
- **Management:** "There is no curative treatment for Cohen-Gibson syndrome." (quote). Standard care is supportive, with early intervention.
- **Tumour:** The verbatim text says variants have been reported in tissue from peripheral nerve sheath tumours. "No specific cancer screening protocols are yet being recommended" (quote).
- **Summary only:** seizures, cervical spine instability (one patient needed surgery for spinal cord compression), hypoglycaemia, strabismus, myopia, trial and registry information (no trials currently; a natural history registry at UBC), and a reference list of 11 items. The summary also says the page lacks prevalence figures, which conflicts with the verbatim "fewer than 10" line above; I trust the verbatim text.

## (d) Korean familial case

URL read: https://www.researchgate.net/publication/352859263 (HTTP 200, metadata only)

- Title: "Cohen–Gibson syndrome in a family: The first familial case report." Journal of Genetic Medicine 2021 Jun;18(1):70-74. DOI 10.5734/JGM.2021.18.1.70. Authors: Yeo Jin Kang, Young Kim (Korea University).
- The page states "No full-text available" and has no abstract. Affected numbers, variant, and phenotype for this family are not available from the page itself. The only details are the Kang and Kim table labels in the PMC13635803 table described above.

I've got the clinical and mechanistic sources in hand. I'm doing one last retrieval, covering mouse models, GeneReviews clinical detail and trial listings, and then I'll write the report.

The coordinator's requests (1) to (8) are answered below from text I read verbatim in the bookXML fetches (offsets 0, 39919, 79838, 119838 and 139919). Nothing here is summary-only. Two corrections to my earlier report: Table 2 and the mechanism sentence are verbatim, and the earlier "Missing" claims for them were wrong. One tool summary (offset 79838) said Table 5 rest, Table 6, Molecular Genetics and Table 7 were absent, but the verbatim text it returned contained them. Gaps: the text "Bilateral clef" to "t palate" at the offset-39919 boundary, a few characters only. Life expectancy is not stated anywhere in the text read.

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/NBK540017/bookXML

## (1) Clinical Description (verbatim unless noted)

- **Overall:** "EED-related overgrowth is characterized by fetal or early childhood overgrowth (tall stature, macrocephaly, large hands and feet, and advanced osseous maturation), psychomotor delay, and intellectual disability that ranges from mild to severe."
- **Prenatal:** gestation 36 to 42 weeks. Birth weight "appropriate to large for gestational age," 3,550 g (male, 38 wk) to 5,160 g (male, 40 wk), z 0 to 4.2. "birth weights below the mean for gestational age have not been reported." Birth length 52 cm (z 0.5) to 57 cm (z 3.0). Birth head circumference 35 cm (z 0) to 37.2 cm (z 2.0).
- **Postnatal growth:** z scores in childhood and adolescence: height 0.84 to 5.1; weight 1.0 to 3.8; head circumference 0.6 to 4.0. BMI z about 1.4 to 1.8; "obesity does not appear to be a major feature."
- **Adults:** height z 1.85 to 3.1 and head circumference z 1.46 to 3.9 (WHO curves). Two adults in Griffiths 2019 had BMI 32.6 and 38.2 "in the obese range" in their mid-20s. "Registry-based longitudinal growth curves are not yet available."
- **Bone age and skeleton:** diagnostic criterion is "Advanced bone age (bone age z score ≥2 for chronologic age)." Skeletal surveys showed flattened glenoid fossae, humeral and femoral heads, and flattened acetabulum. Other findings: small iliac wings, coxa valga or congenital hip dislocation, asymmetric limb length (1 individual), flaring of distal clavicles and ribs (1). "Osteopenia has been documented on skeletal survey; however, to date no increased risk of fractures has been documented."
- **Head size:** macrocephaly (z ≥2) is a suggestive finding. Adult and childhood z-score ranges as above.
- **Face:** "a round face; prominent (tall, wide, or broad) forehead; hypertelorism; low, wide, and/or depressed nasal bridge; large ears… prominent and/or long philtrum; horizontal chin crease; and retrognathia." Voice "may be hypernasal, low, or hoarse." Features "tend to become less evident with age."
- **Development and ID:** psychomotor delay in 100% (Table 2, "Mild to severe"). "Intellectual disability, present in all individuals reported to date, may be mild… moderate… or severe." "Difficulties with coordination and balance may persist into adulthood."
- **Behaviour:** "Two affected individuals had relatively sociable, friendly personalities; a third was somewhat hyperactive and lacking inhibition, with occasional aggression toward peers." In one with detailed testing, "specific weaknesses were noted in problem solving and memory, whereas visual memory was a relative strength." Later section: "Autism or other major behavior problems have not been reported to date."
- **Seizures:** "Epilepsy has been reported in six individuals; one of them had seizures associated with hyperinsulinemic hypoglycemia."
- **Hypotonia and motor:** "Low muscle tone with delayed gross motor milestones is common. Gait may appear clumsy; coordination is often poor." Facial hypotonia may give an open-mouthed appearance.
- **Cervical spine:** "Stenosis of the cervical spine has been reported in three individuals, one of whom required laminectomy and arthrodesis; another had associated myelopathy at the level of the third cervical vertebra." "Laminectomy and fusion have also been required in a fourth individual, in the context of atlantoaxial instability with C1-C2 instability." Ages are not given. Table 4 and 5 say CT and neurosurgical advice only when indicated. Agents section: "In one individual, neurologic compromise resulting from neck motion during gymnastics required surgical intervention." Lumbar stenosis or spondylolisthesis in 2.
- **Scoliosis:** "Scoliosis and/or kyphoscoliosis of the thoracic spine have been reported frequently." Table 2: 6/19 (scoliosis); "Kyphosis & other spinal anomalies may be present."
- **Hands and feet:** "Large hands and feet are notable in childhood and into adulthood. Fingers may be long and slender. Broad thumbs were seen in two individuals." "Camptodactyly, joint contractures, flat feet (pes planovalgus), and/or clubfoot may be seen." Hypermobility of small joints, recurrent patellar subluxation and dislocation are also described. Skin fragility is reported.
- **Hernias:** Table 2, 6/19. "Inguinal and femoral hernias may be seen. Umbilical hernias may be large enough to require surgical management."
- **Cardiovascular:** Table 2, 9/19: "Small ASDs, VSDs, & PDAs may close spontaneously; major malformations are rare." Narrative: "Structural cardiac anomalies (patent ductus arteriosus, septal defects, and mild or moderate mitral valve prolapse) have been reported." Septal defect subtypes (ASD vs VSD counts) are not given separately.
- **Cryptorchidism:** Table 2, 6/10 males ("May be unilateral or bilateral"). "Bilateral cryptorchidism has been reported in males and may require surgical correction." Female: "One female had nephromegaly and a duplicated collecting system."
- **Ophthalmologic:** Table 2, 12 of 19 (myopia, strabismus, ptosis). Narrative: hypertelorism; "narrow and/or short palpebral fissures with a downward slant." One individual each: ptosis requiring surgery; "Early-onset cataracts (age 30 years)"; chorioretinal degeneration.
- **Skin and nails:** multiple pigmented nevi (3 individuals); soft doughy skin (1); small nails (2); fragile fingernails and toenails (1); poor wound healing with hyperpigmentation and keloid overgrowth of a surgical scar (1).
- **Palate and oropharynx:** "…t palate has been reported in one individual, and bifid uvula has been reported in another." The start of the sentence falls at the chunk boundary. Table 5: "Surgical correction of cleft palate."
- **Neuroimaging:** "nonspecific enlargement of the ventricles, white matter volume loss, an arachnoid cyst, a cyst of the septum pellucidum that required surgical decompression, and a pituitary microadenoma in one individual each." "Thinning or shortening of the corpus callosum has been described in two individuals. Cerebral imaging has also been normal in several individuals."
- **Hearing:** "Bilateral hypoacusis of 50 dB (frequencies not specified) (1 individual)"; "Mild-to-moderate conductive hearing loss (1 individual)."
- **Endocrine:** "Neonatal hyperinsulinemic hypoglycemia; treated by glucose infusion and resolved at 21 days (1 individual)"; "Childhood-onset hyperinsulinemic hypoglycemia; treated with octreotide (1 individual)"; "Calcification of one of the adrenal glands with hypocortisolism (1 individual)." Table 6 footnote: hyperinsulinemic hypoglycemia "was confirmed in two individuals (1 as a neonate)."
- **Respiratory:** "Neonatal respiratory distress may be seen." One individual had "significant tracheomalacia requiring surgical intervention"; one was readmitted with pneumonia.
- **GI:** gastrostomy feeds in infancy and later partial bowel resection (1); chronic constipation (1); intestinal malrotation and Hirschsprung disease (1).
- **Cancer predisposition:** see (6).

## (2) Genotype-phenotype

"With only 19 probands reported to date, data are insufficient to consider genotype-phenotype correlations."

## (3) Penetrance, prevalence, nomenclature

- **Penetrance:** "Because most germline EED coding variants associated with overgrowth are de novo, penetrance is expected to be high. Estimates of penetrance for inherited EED coding variants are not yet available."
- **Prevalence:** "To date, 19 individuals have been reported with EED-related overgrowth." No population prevalence is given.
- **Nomenclature:** Table 7 lists NM_003797.4 / NP_003788.2, c.707G>C, p.Arg236Thr. Footnote: "Variants listed in the table have been provided by the authors. GeneReviews staff have not independently verified the classification of variants." HGVS naming is used.

## (4) Table 4 and Table 5 (verbatim, row by row)

**Table 4, recommended evaluations after diagnosis:**
- Growth: plot prenatal ultrasound and/or birth parameters. "Z scores may be unusually high relative to norms for gestational age (e.g., birth head circumference of 2.4 SD above the mean at 36 wks)."
- Neurologic, development: "Consider eval by speech therapist, occupational therapist, & physiotherapist."
- Neurologic, neuropsychological assessment: "For behavioral issues."
- Neurologic, EEG: "if seizures are suspected"; "Refer to neurologist for seizure disorder mgmt."; "Rule out hyperinsulinism."
- Neurologic, CT cervical spine: "to assess for spinal cord impingement & spinal stenosis." "Only if signs or symptoms warrant; refer to neurosurgeon as needed."
- Neurologic, brain MRI: "May be done electively to look for structural brain abnormalities."
- Oropharynx: exam for palatal anomalies; refer craniofacial team or otolaryngologist as needed.
- Musculoskeletal: assessment for scoliosis, kyphosis, limited joint mobility, recurrent dislocations; refer to orthopedist. Osteopenia: "If fracture has occurred, consider bone mineral density scan to quantify risk of future fractures."
- Skin: exam for pigmented nevi; "Examine for change in size/shape/color over time."
- Cardiac: echocardiogram, "To assess for structural heart defects."
- Hernias: examine for inguinal and umbilical hernias.
- Genitourinary: "Males: examine for undescended testes." Kidney ultrasound: "Assess for structural kidney abnormalities."
- Eyes: ophthalmologic eval, "Assess for strabismus, myopia, & refractive error."
- Hearing: audiologic eval. "Newborn audiology screening may be insufficient; consider additional audiology screening if speech is delayed."
- Endocrine: glucose in neonatal period. "If lethargy &/or poor feeding"; "If seizures occur, measure glucose & insulin simultaneously."
- Genetic counseling: by genetics professionals, for pedigree and information on MOI.

**Table 5, treatment of manifestations:**
- Developmental delay / ID / neurobehavioural: see the Developmental Delay section (IEP, 504 plan, early intervention, DDA, PT/OT/speech, AAC, ABA; no drug-specific therapy).
- Seizure disorder: "Standardized treatment w/ASM by experienced neurologist." "Many ASMs may be effective; none has been demonstrated effective specifically for this disorder."
- Cleft palate: cleft/craniofacial team; "Surgical correction of cleft palate"; orthodontics for retrognathia.
- Scoliosis/kyphosis: "Standard treatment per orthopedist."
- Cervical spine instability: "Surgical intervention if instability is severe & neurologic compromise is present or likely." "Expert neurosurgical advice recommended, particularly for prophylactic intervention."
- Other musculoskeletal (contractures, clubfoot): "PT/surgery as needed."
- Undescended testes, inguinal hernia: "Standard treatment per urologist."
- Cardiovascular: "Standard therapy per cardiologist."
- Strabismus, refractive error, cataracts: "Standard treatment per ophthalmologist."
- Hearing loss: "Standard treatment per audiologist/ENT."
- Hyperinsulinemic hypoglycemia: "Glucose; consider octreotide." "Endocrine eval recommended if hypoglycemia persists &/or insulin levels ↑."
- Overall: "Treatment is symptomatic; no therapy specific to the disorder is available."

**Table 6, surveillance (verbatim):**
- Neurologic, developmental assessments: "Annually or as needed, to adjust therapies & adapt educational needs."
- Neurologic, neurologist: "Per routine for persons w/epilepsy."
- Cervical spine / stenosis: "As dictated by signs & symptoms." Footnote 1: "data are insufficient to recommend routine imaging of the cervical spine… practitioners should have a low threshold for imaging when signs and symptoms are consistent with cord impingement, such as gait deterioration (particularly when of rapid onset)." "Elective cervical spine imaging should be considered when activities involve possible sudden movement of the neck and/or head and neck (e.g., contact sports, amusement park thrill rides)."
- Musculoskeletal: "Eval for scoliosis, spine deformities, joint contractures" at each visit.
- Skin: "Assess for changes in nevi concerning for potential malignancy," annually or as needed.
- Eyes: "Ophthalmologist to screen for refractive errors, myopia, & strabismus."
- Endocrine: "Glucose/insulin levels to assess for hyperinsulinemic hypoglycemia." "In infancy & as needed in those w/lethargy, poor feeding, seizures, & other clinical manifestations of hypoglycemia."

**Other management (verbatim):** "Avoid": "Caution is advised for activities that involve rapid neck motion and/or possible trauma to the head and neck region." Side effects of PRC2 inhibitors "may be increased (e.g., tazemetostat)."

## (5) Molecular genetics and mechanism

- **Table A:** EED, locus 11q14.2, "Polycomb protein EED."
- **Table B (OMIM):** 605984 "EMBRYONIC ECTODERM DEVELOPMENT; EED"; 617561 "COHEN-GIBSON SYNDROME; COGIS."
- **Pathogenesis (verbatim):** EED is "a highly conserved, ubiquitously expressed protein that is a core member of the polycomb repressive complex 2 (PRC2)." "There are seven WD40 domains." "The C-terminal domain of EED binds specifically to trimethylated H3K27 (i.e., H3K27me3) histone tails."
- **Functional evidence:** "a lymphoblastoid cell line derived from a Japanese individual with EED pathogenic variant p.Arg236Thr showed reduced levels of H3K27 trimethylation by Western blotting" (Imagawa 2017). "These data suggest that EED-related overgrowth is caused by partial loss of function of EED protein."
- **Mechanism statement:** "Mechanism of disease causation. Loss of function."
- **Table 7:** one variant only: c.707G>C, p.Arg236Thr, with a cross-reference to Molecular Pathogenesis.

## (6) Cancer section (verbatim)

- Table 3 cancer notes for the differential: EZH2 "Hematologic malignancies occur at a slightly ↑ frequency." NSD1 "Tumors occur in ~3% of affected persons." NFIX "overall prevalence of malignancy of ~2%." GPC3 "Significant risk of embryonal tumors." PTEN: "Cancer predisposition."
- Cancer predisposition: "No instances of benign or malignant tumors in childhood among individuals with germline EED pathogenic variants have been reported to date. One adult was reported with an anal squamous cell carcinoma at age 61 years." "The risk for certain cancers, such as hematologic cancers and malignant peripheral nerve sheath tumors, could theoretically be increased."
- Cancer and Benign Tumors: "have not been reported in individuals with EED-related overgrowth caused by germline EED pathogenic variants," but somatic EED variants occur in MPNST (Lee 2014), "suggests that persons with EED-related overgrowth may also be at increased risk for these tumors."
- MPNST surveillance: "lesions with features suspicious for MPNSTs should be followed with clinical examination and/or imaging as per guidelines for such lesions in individuals with neurofibromatosis type 1."

## (7) Risk to family members, mosaicism, de novo

- **Mode:** "EED-related overgrowth is an autosomal dominant disorder."
- **De novo proportion:** "Most probands reported to date… whose parents have undergone molecular genetic testing have the disorder as a result of a de novo EED pathogenic variant." No percentage is given.
- **Affected parents:** "Some individuals diagnosed with EED-related overgrowth have an affected parent. Two families with multiple affected individuals have been reported; in each of these, an affected mother gave birth to more than one affected child."
- **Non-detected variant:** if the variant is not in either parent, consider "de novo" or "gonadal (or somatic and gonadal) mosaicism." Note: "Testing of parental leukocyte DNA may not detect all instances of somatic mosaicism and will not detect a pathogenic variant that is present in the germ (gonadal) cells only."
- **Mildly affected parent:** "Subtle features such as tall stature, larger-than-normal head circumference, mild facial dysmorphisms, and a history of mild developmental delay may not be obvious unless sought specifically."
- **Sibs:** "the risk to the sibs of inheriting the pathogenic variant is 50%" if a parent is affected or carries it. "the recurrence risk to sibs is estimated to be 1% because of the possibility of parental gonadal mosaicism" if the variant is undetectable in parental leukocytes.
- **Offspring:** "Each child of an individual with EED-related overgrowth has a 50% chance of inheriting the EED pathogenic variant."
- **Prenatal and PGT:** "Once a family member has a confirmed molecular diagnosis… prenatal and preimplantation genetic testing are possible."
- **Epigenetic signature:** "A distinctive epigenetic signature… in peripheral blood leukocytes has been identified in individuals with EED-related overgrowth [Choufani et al 2020]." This is cited text only; I did not read Choufani.

## (8) Differential (Table 3, verbatim rows)

| Gene / mechanism | Disorder | MOI | Overlapping features | Distinguishing features |
|---|---|---|---|---|
| EZH2 | EZH2-related overgrowth (incl. Weaver) | AD | Macrosomia; craniofacial dysmorphism similar; advanced bone age | Haematologic malignancies "occur at a slightly ↑ frequency"; less frequent cervical spine anomalies |
| NSD1 (PV or deletion) | Sotos | AD | Macrosomia; craniofacial dysmorphism; advanced bone age | "Tumors occur in ~3% of affected persons." |
| SUZ12 | Imagawa-Matsumoto (OMIM 618786) | AD | Postnatal overgrowth; craniofacial; advanced bone age | Prenatal overgrowth "apparently less severe"; postnatal "apparently more severe" |
| 11p15.5 (BWS) | Beckwith-Wiedemann | see footnote | Macrosomia; neonatal hypoglycaemia; umbilical hernia | "↑ risk for variety of tumors, in particular Wilms tumor & hepatoblastoma"; organomegaly; macroglossia |
| DNMT3A | Tatton-Brown-Rahman | AD | Macrosomia; craniofacial similar in childhood | Adult facial dysmorphism distinct; "Dilatation of aortic root is more common" in DNMT3A |
| FBN1 | Marfan | AD | Tall stature; scoliosis; camptodactyly | Aortic root dilatation more common; "Lack of intellectual disability" |
| FBN2 | CCA (Beals) | AD | Scoliosis; kyphosis; camptodactyly | "True joint contractures are rare" in EED; hypertelorism and macrocephaly more common in EED |
| GPC3 (PV or deletion) | Simpson-Golabi-Behmel type 1 | XL | Macrosomia; macrocephaly; hernias; vertebral fusion; scoliosis; large hands | Postaxial polydactyly; "Significant risk of embryonal tumors" |
| H1-4 (HIST1H1E) | HIST1H1E syndrome | AD | Camptodactyly; kyphoscoliosis | Abnormal tone in neonates or early childhood |
| NFIX (PV or deletion) | Malan | AD | Macrosomia; craniofacial; advanced bone age | "overall prevalence of malignancy of ~2%"; less frequent cervical spine anomalies |
| PTEN | PTEN hamartoma tumour syndrome | AD | Macrocephaly; intellectual disability | "Cancer predisposition"; mucocutaneous lesions |

Footnote 2 on BWS: "Recurrence risk depends on the genetic mechanism in the proband." Footnote 3 on GPC3: contiguous GPC3/GPC4 deletions in SGBS families.

# EED-Related Overgrowth (Cohen-Gibson Syndrome): Disease Characteristics Report

**Scope and causal gene.** This report covers MONDO:0060510 (Cohen-Gibson syndrome), OMIM 617561. It is caused by heterozygous germline variants in **EED**, HGNC:3188 (EED), at 11q14.2. It is distinct from Weaver syndrome, MONDO:0010193 (Weaver syndrome), which is caused by EZH2. It is also unrelated to the similarly named Cohen syndrome.

**How the evidence was gathered**
- **Read in full or in large part:** the GeneReviews chapter (updated May 2025), the 2025 *Drosophila* variant study, and the 2026 mosaic case report.
- **Read as abstracts only:** most other papers. The OMIM entry itself could not be opened.
- **Quotes:** these are short excerpts captured through a page-reading tool. Check them against the source before using them as exact-match evidence.
- **"[summary]" tag:** the detail came from a machine summary of the article, not from text I could check word for word.

**Key points**
- About 20 people have been reported, so every frequency below has wide uncertainty.
- The best-supported mechanism is partial loss of EED function, which reduces H3K27 trimethylation by Polycomb repressive complex 2 (PRC2).
- The features most relevant to safety are cervical spine stenosis or instability, heart defects, epilepsy and hyperinsulinemic hypoglycemia.
- There is no disease-specific treatment and no published practice guideline.

---

## 1. Disease information

**Overview.** GeneReviews describes the condition as "characterized by fetal or early childhood overgrowth (tall stature, macrocephaly, large hands and feet, and advanced osseous maturation), psychomotor delay, and intellectual disability that ranges from mild to severe" ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/); [NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). The first human case was published in 2015: "This is the first report of overgrowth and related phenotypes associated with a constitutional mutation in human EED" ([PMID 25787343](https://pubmed.ncbi.nlm.nih.gov/25787343/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0060510 (Cohen-Gibson syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0060510&ontology=mondo) |
| OMIM phenotype / gene | 617561 / 605984 | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0060510&ontology=mondo); [HGNC](https://rest.genenames.org/fetch/symbol/EED) |
| Orphanet | ORPHA:659396 | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/659396?lang=en) |
| ICD-10 | Q87.3 (broader than this disease) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/659396?lang=en) |
| UMLS / MedGen / GARD | C4479654 / 1386939 / 0016235 | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0060510&ontology=mondo) |
| SNOMED CT | 1388885002 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1386939) |
| MeSH, ICD-11 | No mapping found in the Mondo or Orphadata records | same |

**Synonyms.** Cohen-Gibson syndrome, COGIS, EED-related overgrowth, and EED-related overgrowth syndrome ([OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0060510&ontology=mondo)). Early cases were published as "Weaver syndrome" ([PMID 27868325](https://pubmed.ncbi.nlm.nih.gov/27868325/); [PMID 29410511](https://pubmed.ncbi.nlm.nih.gov/29410511/)).

**Data origin.** The information is aggregated from published case reports, small series and curated databases. It does not come from electronic health records or a population cohort.

---

## 2. Etiology

**Primary cause.** The cause is a heterozygous germline (occasionally postzygotic) pathogenic variant in EED. GeneReviews states: "Mechanism of disease causation. Loss of function" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).

**Genetic risk factors**
- Most probands whose parents were tested have a de novo variant ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/)).
- An affected parent confers a 50% risk to each child ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/)).
- Parental mosaicism is possible. In a 2026 case the father "carried the same variant with reduced Sanger peak height, suggesting possible mosaicism" ([PMID 42971750](https://pubmed.ncbi.nlm.nih.gov/42971750/)).

**Not established.** I found no evidence for susceptibility loci, modifier genes, protective variants, environmental risk or protective factors, or gene-environment interactions.

---

## 3. Phenotypes

Two sources give counts, and they overlap in patients:
- **GR:** GeneReviews, 19 individuals ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).
- **Song:** Song et al. 2026, up to 22 individuals including the new case ([PMID 42830684](https://pubmed.ncbi.nlm.nih.gov/42830684/); [PMC13635803](https://pmc.ncbi.nlm.nih.gov/articles/PMC13635803/)).

Denominators differ because not every feature was assessed in every patient. HPO's own annotations for this disease show "1/1" for many terms because they rest on a single case, so they should not be read as 100% ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:617561)).

### 3.1 Growth and skeleton

| Phenotype | HPO term | Frequency | Characteristics |
|---|---|---|---|
| Overgrowth | HP:0001548 (Overgrowth); HP:0000098 (Tall stature) | GR 15/16; Song 22/22 | Prenatal and/or postnatal onset. Childhood height z 0.84–5.1; adult z 1.85–3.1 (GR) |
| Large birth size | HP:0001520 (Large for gestational age) | Not counted | Birth weight z 0–4.2; none below the mean (GR) |
| Macrocephaly | HP:0000256 (Macrocephaly) | Song 12/17 | Head circumference z 0.6–4.0 in childhood, 1.46–3.9 in adults (GR) |
| Large hands and feet | HP:0001176 (Large hands); HP:0001833 (Long foot) | Song 15/15 | Persists into adulthood (GR) |
| Advanced bone age | HP:0005616 (Accelerated skeletal maturation) | Song 7/10 | Childhood |
| Scoliosis or kyphosis | HP:0002650 (Scoliosis); HP:0002751 (Kyphoscoliosis) | GR 6/19; Song 8/12 [summary] | Needs ongoing surveillance |
| Cervical spine abnormality | HP:0003319 (Abnormality of the cervical spine); HP:0010646 (Cervical spine instability) | Song 4/8; GR reports stenosis in 3 individuals and instability in a fourth | Can be severe; myelopathy and fusion surgery reported |
| Metaphyseal flaring | HP:0003015 (Flared metaphysis) | Song 4/6 | Radiographic sign |
| Osteopenia | HP:0000938 (Osteopenia) | Song 3/6 | No increase in fractures documented (GR) |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | Song 6/9 | Patellar dislocation described (GR) |
| Camptodactyly, contractures | HP:0012385 (Camptodactyly); HP:0001371 (Flexion contracture) | Not counted | Variable |

### 3.2 Neurological and developmental

| Phenotype | HPO term | Frequency | Characteristics |
|---|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability) | GR 100%; Song 22/22 (combined with delay) | Mild to severe |
| Global developmental delay | HP:0001263 (Global developmental delay) | GR 100% | Infantile onset |
| Language disorder | HP:0000750 (Delayed speech and language development) | Song 11/13 | Childhood |
| Gross motor delay, poor coordination | HP:0002311 (Incoordination); HP:0001288 (Gait disturbance) | Gross motor delay 6/6 (Song) | May persist into adulthood (GR) |
| Hypotonia | HP:0001290 (Generalized hypotonia); HP:0001319 (Neonatal hypotonia) | Song 9/12 [summary] | Often neonatal |
| Epilepsy | HP:0001250 (Seizure) | GR 6 individuals; Song 8/22 [summary] | One GR case was linked to hyperinsulinemic hypoglycemia |

Epilepsy was once thought rare. A 2022 report stated that it "was only diagnosed in one other individual with Cohen-Gibson syndrome before" ([PMID 34533271](https://pubmed.ncbi.nlm.nih.gov/34533271/)). The later counts suggest it is a recurrent feature.

**Behavior.** GeneReviews describes two individuals as sociable and one as hyperactive with occasional aggression. It adds that "Autism or other major behavior problems have not been reported to date" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).

**Brain imaging.** Findings are non-specific and sometimes normal. A thin or short corpus callosum was described in two individuals. Ventricular enlargement and white matter volume loss were described in one each ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).

### 3.3 Craniofacial features (Song et al.)

| Phenotype | HPO term | Frequency |
|---|---|---|
| Round face, broad forehead | HP:0000311 (Round face); HP:0000337 (Broad forehead) | 19/20 |
| Large or prominent ears | HP:0000400 (Macrotia) | 15/15 |
| Hypertelorism | HP:0000316 (Hypertelorism) | 17/22 |
| Prominent philtrum or chin crease | HP:0011823 (Chin with horizontal crease) | 16/20 |
| Depressed nasal bridge | HP:0005280 (Depressed nasal bridge) | 13/19 |
| Retrognathia or micrognathia | HP:0000278 (Retrognathia) | 11/17 |
| Epicanthus | HP:0000286 (Epicanthus) | 5/12 |

Facial features "tend to become less evident with age" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).

### 3.4 Other systems

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Cardiovascular anomaly | HP:0001643 (Patent ductus arteriosus); HP:0001631 (Atrial septal defect); HP:0001629 (Ventricular septal defect); HP:0001634 (Mitral valve prolapse); HP:0001653 (Mitral regurgitation) | GR 9/19; Song 8/14 [summary] | Small defects may close on their own; major malformations are rare (GR) |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | GR 6/10 males | Unilateral or bilateral |
| Any eye finding | HP:0000545 (Myopia); HP:0000486 (Strabismus); HP:0000508 (Ptosis); HP:0000518 (Cataract) | GR 12/19; Song any 14/14, myopia 7/10, strabismus 4/9, ptosis 6/10 [summary] | One cataract at age 30 (GR) |
| Hernias | HP:0001537 (Umbilical hernia) | GR 6/19; Song 6/10 [summary] | May need surgery |
| Multiple pigmented nevi | HP:0000995 (Melanocytic nevus) | GR 3 individuals | |
| Cleft palate | HP:0000175 (Cleft palate) | Isolated case | Bifid uvula in one other (GR) |
| Hyperinsulinemic hypoglycemia | No term looked up | GR 2 individuals | One neonatal and resolved at 21 days; one childhood-onset, treated with octreotide |
| Hearing loss | No term looked up | GR 2 individuals | One conductive |

**Variable expression in adults.** A 37-year-old man with p.His258Tyr had normal head circumference, normal weight, a long face, normal gait and no history of cryptorchidism ([PMID 42971750](https://pubmed.ncbi.nlm.nih.gov/42971750/)).

**Quality of life.** I found no EQ-5D, SF-36 or PROMIS data. Functional impact can only be inferred from the universal intellectual disability, the persistent coordination problems, and the spinal, visual and seizure complications.

---

## 4. Genetic and molecular information

**Causal gene.** EED encodes Polycomb protein EED.
- HGNC:3188 (EED); NCBI Gene 8726; UniProt O75530; MANE transcript NM_003797.5 ([HGNC](https://rest.genenames.org/fetch/symbol/EED)).
- UniProt describes the protein as a component of the PRC2/EED-EZH2 complex, which methylates histone H3 at Lys-9 and Lys-27 and represses transcription ([UniProt O75530](https://rest.uniprot.org/uniprotkb/O75530.json)).

**Reported pathogenic and likely pathogenic variants (NM_003797.5)**

| Variant | ClinVar classification | Other evidence |
|---|---|---|
| c.581A>G p.(Asn194Ser) | Pathogenic/Likely pathogenic | Recurrent and familial; used as a pathogenic control in the fly assay |
| c.581A>T p.(Asn194Ile) | Likely pathogenic | |
| c.706A>G p.(Arg236Gly) | Pathogenic | Tested in the fly study |
| c.707G>C p.(Arg236Thr) | Pathogenic | Reduced H3K27me3 |
| c.710A>G p.(Asp237Gly) | Likely pathogenic | Tested in the fly study |
| c.772C>T p.(His258Tyr) | Pathogenic | Pathogenic control in the fly assay |
| c.773A>T p.(His258Leu) | Likely pathogenic | Reclassified from uncertain significance |
| c.904A>G p.(Arg302Gly) | Pathogenic | Tested in the fly study |
| c.906A>C p.(Arg302Ser) | Likely pathogenic | Reduced H3K27me3; pathogenic control in the fly assay |
| c.917_919delinsCGG p.(Arg306_Asn307delinsThrAsp) | Not in the ClinVar set retrieved | De novo ([PMID 29410511](https://pubmed.ncbi.nlm.nih.gov/29410511/)) |
| c.923A>G p.(Tyr308Cys) | Pathogenic | ClinVar only |
| c.1091G>T p.(Trp364Leu) | Not in the ClinVar set retrieved | Mosaic ([PMID 42830684](https://pubmed.ncbi.nlm.nih.gov/42830684/)) |
| c.1097T>C p.(Met366Thr) | Likely pathogenic | ClinVar only |

Sources:
- ClinVar classifications: [E-utilities query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=EED[gene]+AND+(clinsig_pathogenic[prop]+OR+clinsig_likely_pathogenic[prop])+AND+single_gene[prop]&retmax=100), which returned 14 single-gene records. The entries for Arg236Thr, Arg302Gly, His258Tyr and Arg302Ser were read from a summary.
- Functional evidence: [PMID 40539649](https://pubmed.ncbi.nlm.nih.gov/40539649/) and [PMID 28229514](https://pubmed.ncbi.nlm.nih.gov/28229514/).

Three further ClinVar likely pathogenic records are not labeled Cohen-Gibson syndrome: p.Gln94His (condition not provided), p.Met256Thr (autism spectrum disorder) and p.Arg414Gln (neurodevelopmental delay). I would not add them to this disease entry without review.

**Variant pattern**
- Almost all are missense, with one in-frame deletion-insertion.
- In a 2019 series, all missense variants fell in the WD40 domains. Among 10 patients, "all of the reported pathogenic variants except one occurred at one of four amino acid residues in the EED protein" ([PMID 30858506](https://pubmed.ncbi.nlm.nih.gov/30858506/)).
- No gene-level deletions or duplications have been reported ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).

**Functional consequence.** The evidence supports partial loss of function.
- Imagawa et al. found that "the identified EED and SUZ12 missense mutations cause decreased trimethylation of lysine 27 of histone H3" ([PMID 28229514](https://pubmed.ncbi.nlm.nih.gov/28229514/)).
- In flies, "Known likely benign variants functioned wildtype and known pathogenic variants were LoF" ([PMID 40539649](https://pubmed.ncbi.nlm.nih.gov/40539649/)).
- Dominant-negative action has been shown for EZH2 variants (section 6). It was not tested for EED in the fly study [summary].

**Population frequency.** p.(Trp364Leu) has a gnomAD v4.1.0 allele frequency of 6.284 × 10⁻⁷ ([PMC13635803](https://pmc.ncbi.nlm.nih.gov/articles/PMC13635803/) [summary]). I did not query gnomAD for the others. Rare variants of uncertain significance are common: "up to 1% of the general population will have a rare variant in one of these genes" (EZH2, EED or SUZ12) ([PMID 40539649](https://pubmed.ncbi.nlm.nih.gov/40539649/)).

**Germline versus somatic.** The syndrome is germline or postzygotic. Somatic EED loss-of-function variants occur separately in hematological malignancies and in malignant peripheral nerve sheath tumors ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/); [PMC12405997](https://pmc.ncbi.nlm.nih.gov/articles/PMC12405997/)).

**Epigenetic information.** A blood DNA methylation signature derived from EZH2 variants also classifies EED and SUZ12 variants. It can "distinguish loss-of-function from gain-of-function missense variants and … detect somatic mosaicism" (187 individuals with overgrowth-intellectual disability and 969 controls; [PMID 32243864](https://pubmed.ncbi.nlm.nih.gov/32243864/)).

**Modifier genes and chromosomal abnormalities.** None identified.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributor has been reported in the sources I retrieved. This section is effectively not applicable to a Mendelian disorder.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **A heterozygous EED missense variant** in the WD40 repeat region **leads to** an altered EED protein. *(Demonstrated: human genetics.)*
2. The altered protein **results in** impaired EED structure, EZH2 interaction and/or H3K27me3 recognition. *(Predicted by in silico modeling, [PMID 30858506](https://pubmed.ncbi.nlm.nih.gov/30858506/).)*
3. This **leads to** weaker allosteric activation of PRC2. *(Inferred for patient variants. Demonstrated in vitro for engineered EED mutants, [PMID 19767730](https://pubmed.ncbi.nlm.nih.gov/19767730/).)*
4. This **results in** reduced H3K27 trimethylation. *(Demonstrated for p.Arg236Thr and p.Arg302Ser in cell systems.)*
5. This **leads to** loss of Polycomb repression at developmental and growth-control genes. *(Inferred for EED. Demonstrated for Weaver EZH2 variants, [PMID 40846643](https://pubmed.ncbi.nlm.nih.gov/40846643/).)*
6. The mechanism then branches:
   - **6a. Skeleton:** derepression **leads to** excess osteoblast activity and BMP pathway dysregulation, which **results in** skeletal overgrowth. *(Demonstrated in Ezh2 mutant mice, [PMID 38015625](https://pubmed.ncbi.nlm.nih.gov/38015625/). Inferred for EED.)*
   - **6b. Brain:** loss of H3K27me3 **leads to** disturbed cortical neurogenesis and glial differentiation, which **results in** intellectual disability, motor delay and seizures. *(Demonstrated in conditional Eed knockout mice for the cellular steps. The clinical link is inferred.)*
   - **6c. Heart, eye, palate, testis and connective tissue:** a similar developmental derepression probably **results in** the variable anomalies. *(Inferred; no direct evidence found.)*
   - **6d. Blood and tumor suppression:** reduced EED dosage **leads to** leukemia susceptibility in mice. *(Not demonstrated in patients.)*

### Supporting detail

**Protein dysfunction**
- EED contains seven WD repeats, and an aromatic cage formed by Phe-97, Tyr-148 and Tyr-365 binds H3K27me3 ([UniProt O75530](https://rest.uniprot.org/uniprotkb/O75530.json)).
- Song et al. also place Trp-364 in this cage [summary] ([PMC13635803](https://pmc.ncbi.nlm.nih.gov/articles/PMC13635803/)).
- Binding of repressive marks "leads to the allosteric activation of the methyltransferase activity of PRC2" ([PMID 19767730](https://pubmed.ncbi.nlm.nih.gov/19767730/)).
- Mouse Eed "is required not only for 2m- and 3mH3K27 but also global 1mH3K27" ([PMID 15916951](https://pubmed.ncbi.nlm.nih.gov/15916951/)).

**Lessons from EZH2 (Weaver syndrome)**
- Ten Weaver variants modeled in embryonic stem cells "reduce global H3K27me2/3 with concomitant increases in H3K27ac and chromatin decompaction". The pattern "indicated dominant-negative interference on PRC2 activity" ([PMID 40846643](https://pubmed.ncbi.nlm.nih.gov/40846643/)).
- "Ezh2R684C/+ mice had abnormal bone parameters, indicative of skeletal overgrowth". RNA-seq pointed to BMP pathway dysregulation ([PMID 38015625](https://pubmed.ncbi.nlm.nih.gov/38015625/)).

**Neural development in Eed models**
- Forebrain Eed deletion reduced upper-layer cortical neurons. Promoters of neurogenesis genes lost H3K27me3 and gained H3K27ac. Hedgehog activation partly rescued the defect ([PMID 35931079](https://pubmed.ncbi.nlm.nih.gov/35931079/)).
- EED depletion impaired oligodendrocyte progenitor differentiation through derepressed WNT, BMP and senescence programs ([PMID 32851157](https://pubmed.ncbi.nlm.nih.gov/32851157/)).

**Not found for this disease:** primary metabolic defects, immune involvement, patient transcriptomics beyond DNA methylation, proteomics, metabolomics, single-cell data or spatial data.

### Suggested ontology terms

- **Biological process:** GO:0140718 (facultative heterochromatin formation); GO:0045892 (negative regulation of DNA-templated transcription); GO:0006338 (chromatin remodeling); GO:0001649 (osteoblast differentiation); GO:0001503 (ossification); GO:0030509 (BMP signaling pathway); GO:0022008 (neurogenesis); GO:0021987 (cerebral cortex development)
- **Molecular function:** GO:0140951 (histone H3K27 trimethyltransferase activity)
- **Cell types:** CL:0000062 (osteoblast); CL:0011020 (neural progenitor cell); CL:0002453 (oligodendrocyte precursor cell). CL:0000138 (chondrocyte) is plausible given the growth phenotype, but I found no direct EED evidence.
- **Related genes:** HGNC:3527 (EZH2); HGNC:17101 (SUZ12); HGNC:3526 (EZH1); HGNC:12637 (KDM6A); HGNC:29012 (KDM6B)

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organs and systems | UBERON:0001434 (skeletal system); UBERON:0000955 (brain) |
| Frequently involved | UBERON:0001130 (vertebral column); UBERON:0002413 (cervical vertebra); UBERON:0000948 (heart); UBERON:0000970 (eye); UBERON:0000473 (testis); UBERON:0003128 (cranium) |
| Tissue | UBERON:0001474 (bone element). UBERON:0004129 (growth plate cartilage) is inferred from the growth and bone age findings |
| Subcellular | GO:0005634 (nucleus); GO:0035098 (ESC/E(Z) complex) |

**Laterality.** Cryptorchidism "may be unilateral or bilateral". Asymmetric limb length was reported in one individual ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). No consistent lateralization is described.

---

## 8. Temporal development

- **Onset:** HP:0003577 (Congenital onset) is annotated by [HPO](https://ontology.jax.org/api/network/annotation/OMIM:617561). Overgrowth may be prenatal.
- **Infancy:** hypotonia, delayed milestones and occasionally hypoglycemia or respiratory distress.
- **Childhood:** tall stature, advanced bone age and learning difficulties. Seizures and scoliosis may appear.
- **Adulthood:** tall stature and intellectual disability persist while facial features soften. Two adults had a BMI in the obese range in their mid-20s ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).
- **Course:** lifelong and mostly non-degenerative. This is my reading of the case descriptions, because no longitudinal study exists. Cervical cord compression can cause acute or progressive deterioration.
- **Critical periods:** the neonatal period for hypoglycemia, and early childhood for developmental support.
- **Stages and remission:** no formal staging or remission pattern applies.

---

## 9. Inheritance and population

**Epidemiology**
- Orphanet lists a point prevalence below 1 in 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/659396)). Incidence is unknown.
- Reported cases: 19 as of May 2025 ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). Song et al. counted 21 published individuals plus their own in 2026 ([PMC13635803](https://pmc.ncbi.nlm.nih.gov/articles/PMC13635803/)). A further adult appeared in November 2026 ([PMID 42971750](https://pubmed.ncbi.nlm.nih.gov/42971750/)).
- NORD's statement of "fewer than 10 patients" as of 2024 ([NORD](https://rarediseases.org/rare-diseases/cohen-gibson-syndrome/)) conflicts with the primary literature and appears outdated.
- Six epigenetic regulation genes, EED among them, explained 44% (311/710) of an overgrowth-intellectual disability cohort ([PMID 28475857](https://pubmed.ncbi.nlm.nih.gov/28475857/)). I could not retrieve EED's individual share.

**Genetics**

| Item | Finding |
|---|---|
| Inheritance | HP:0000006 (Autosomal dominant inheritance) |
| De novo proportion | "Most probands"; no percentage given |
| Familial cases | An affected mother with more than one affected child in each of two families ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). Goel et al. reported three affected members in one family ([PMID 37840385](https://pubmed.ncbi.nlm.nih.gov/37840385/)). Kang and Kim reported a [family with p.Asn194Ser](https://www.e-kjgm.org/journal/view.html?doi=10.5734%2FJGM.2021.18.1.70) |
| Penetrance | "expected to be high"; not estimated for inherited variants |
| Expressivity | Variable, especially for intellectual disability and organ anomalies |
| Mosaicism | Proven in one proband (31% in blood, 30% in saliva, 11% and 17% in buccal samples; [PMID 42830684](https://pubmed.ncbi.nlm.nih.gov/42830684/)); suspected in one father |
| Sibling recurrence | 50% if a parent carries the variant; about 1% if it is undetectable in parental blood ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)) |
| Anticipation, founder effect, consanguinity, carrier frequency | None reported, or not applicable |

**Demographics.** Both sexes are affected. The first two families were of different ethnicities ([PMID 27193220](https://pubmed.ncbi.nlm.nih.gov/27193220/)). Numbers are too small for a reliable sex ratio or geographic pattern.

---

## 10. Diagnostics

**Diagnostic standard.** Diagnosis is "established in a proband with suggestive findings and a heterozygous germline EED pathogenic variant" ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/)). No clinical-only criteria have been validated.

**Genetic testing**
- **Exome sequencing** or a multigene overgrowth-intellectual disability panel is the practical first step, because the clinical features overlap heavily with related disorders. NCIT:C101295 (Whole Exome Sequencing). Trio exome sequencing identified several published cases.
- **Sequence analysis** of the coding region has detected the variant in all reported individuals. Deletion/duplication analysis has found none ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).
- **Reanalysis** of a negative exome can succeed, as in one early case ([PMID 27868325](https://pubmed.ncbi.nlm.nih.gov/27868325/)).
- **DNA methylation signature** testing helps with variants of uncertain significance or suspected mosaicism ([PMID 32243864](https://pubmed.ncbi.nlm.nih.gov/32243864/)).
- **Deep sequencing of several tissues** is useful when mosaicism is suspected ([PMID 42830684](https://pubmed.ncbi.nlm.nih.gov/42830684/)).
- **Microarray, karyotype, FISH, mitochondrial and repeat-expansion tests** have no reported yield for EED. They may still be used to exclude other diagnoses.

**Evaluations after diagnosis** ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/))
- Growth measurements plotted as z scores
- Developmental and speech assessment
- Spine and joint examination
- NCIT:C16525 (Echocardiography Test)
- Kidney ultrasound
- Eye and hearing assessment
- Neonatal glucose if there is lethargy or poor feeding
- EEG if seizures are suspected
- CT of the cervical spine "Only if signs or symptoms warrant"
- Brain MRI is optional

There is no diagnostic blood chemistry marker or biopsy finding.

**Differential diagnosis** ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/))

| Disorder | Gene | Distinguishing points |
|---|---|---|
| MONDO:0010193 (Weaver syndrome) | EZH2 | Fewer cervical spine anomalies; slightly more hematologic malignancy |
| MONDO:0032916 (Imagawa-Matsumoto syndrome) | SUZ12 | Prenatal overgrowth appears milder and postnatal overgrowth more severe |
| MONDO:0019349 (Sotos syndrome) | NSD1 | Tumors in about 3% |
| MONDO:0014382 (Tatton-Brown-Rahman overgrowth syndrome) | DNMT3A | Distinct adult face; aortic root dilatation more common |
| Malan syndrome | NFIX | Fewer cervical spine anomalies; malignancy about 2% |
| Beckwith-Wiedemann syndrome | 11p15.5 | Macroglossia, organomegaly, embryonal tumors |
| Simpson-Golabi-Behmel syndrome type 1 | GPC3 | X-linked; polydactyly; embryonal tumor risk |
| Marfan syndrome | FBN1 | No intellectual disability; aortic root dilatation |

Compared with 56 people with Weaver syndrome, "individuals with EED variants more frequently have cardiac problems and cervical spine abnormalities" ([PMID 30793471](https://pubmed.ncbi.nlm.nih.gov/30793471/)). That comparison included only eight people with EED variants.

**Screening.** I found no newborn or population screening program. Cascade testing of relatives is reasonable once the family variant is known.

---

## 11. Outcome and prognosis

- **Survival:** no survival rate, life expectancy or mortality data were found. Affected adults are documented, including one aged 61.
- **Cancer:**
  - "No instances of benign or malignant tumors in childhood" have been reported with germline EED variants.
  - One adult had an anal squamous cell carcinoma at 61.
  - Risk of hematologic cancer and nerve sheath tumors "could theoretically be increased" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).
  - With about 20 cases, the absence of childhood tumors does not exclude a modest risk.
- **Morbidity:** driven by intellectual disability, motor incoordination, epilepsy, and spinal, cardiac and eye disease.
- **Serious complications:** cervical stenosis with myelopathy, and atlantoaxial instability. In one person, neck motion during gymnastics caused neurologic compromise that required surgery ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)).
- **Prognostic factors:** none established. Data are "insufficient to consider genotype-phenotype correlations" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). It is unclear whether the level of mosaicism predicts severity.

---

## 12. Treatment

"Treatment is symptomatic; no therapy specific to the disorder is available." In addition, "No clinical practice guidelines for EED-related overgrowth have been published" ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). The table follows GeneReviews.

| Problem | Management | NCIT term |
|---|---|---|
| Developmental delay, intellectual disability | Early intervention, individualized education, therapies | NCIT:C159269 (Special Education); NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) |
| Epilepsy | Standard antiseizure medication; none proven better for this disorder | NCIT:C264 (Anticonvulsant Agent) |
| Cervical instability or stenosis | Neurosurgical advice; surgery if severe with neurologic compromise present or likely | NCIT:C15329 (Surgical Procedure) |
| Scoliosis, contractures, clubfoot | Orthopedic care, physical therapy, surgery as needed | NCIT:C15302 (Physical Therapy) |
| Cryptorchidism | Standard urologic care | NCIT:C111066 (Orchiopexy) |
| Heart, eye, hearing, palate, hernia | Standard specialty care | NCIT:C15329 (Surgical Procedure), when needed |
| Hyperinsulinemic hypoglycemia | Glucose; consider octreotide | None looked up |
| Overall | Multidisciplinary support | NCIT:C15747 (Supportive Care) |

**Caution with PRC2 inhibitors.** GeneReviews warns that side effects of PRC2 inhibitors may be increased, naming tazemetostat ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)). Terms: CHEBI:231598 (tazemetostat); NCIT:C107506 (Tazemetostat).

**Experimental approaches**
- In the Ezh2 mouse model, "Inhibition of the opposing H3K27 demethylases KDM6A and KDM6B substantially reversed the excessive osteogenesis" ([PMID 38015625](https://pubmed.ncbi.nlm.nih.gov/38015625/)). This is preclinical and has not been shown in an EED model.
- A ClinicalTrials.gov search for Cohen-Gibson or Weaver syndrome returned [no studies](https://clinicaltrials.gov/api/v2/studies?query.cond=Cohen-Gibson%20syndrome%20OR%20Weaver%20syndrome&pageSize=20).
- NORD mentions a natural history registry at the University of British Columbia [summary] ([NORD](https://rarediseases.org/rare-diseases/cohen-gibson-syndrome/)).

I found no gene, cell, RNA or immune therapy, no pharmacogenomic guidance and no treatment response data for this disorder.

---

## 13. Prevention

- **Primary prevention:** none, because most cases are de novo. Families with a known variant can consider prenatal or preimplantation genetic testing ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/)).
- **Counseling:** NCIT:C15240 (Genetic Counseling). Cover the 50% transmission risk, the roughly 1% sibling risk when parents test negative, and the limits of blood testing for mosaicism.
- **Secondary prevention (surveillance)** ([NBK540017](https://www.ncbi.nlm.nih.gov/books/NBK540017/)):
  - Development: annually or as needed.
  - Spine and joints: at each visit.
  - Eyes: refractive errors, myopia and strabismus.
  - Nevi: annually or as needed.
  - Glucose and insulin: in infancy, and later if symptoms suggest hypoglycemia.
  - Cervical spine: "low threshold for imaging" when gait deteriorates or cord compression is suspected.
- **Tertiary prevention:** avoid "Activities that involve rapid neck motion and/or possible trauma to the head and neck region", such as contact sports and thrill rides ([PMID 30973693](https://pubmed.ncbi.nlm.nih.gov/30973693/)).
- **Cancer screening:** "No specific cancer screening protocols are yet being recommended" ([NORD](https://rarediseases.org/rare-diseases/cohen-gibson-syndrome/)).
- **Immunization, public health and environmental measures:** no disease-specific recommendations found.

---

## 14. Other species and natural disease

- **Natural disease:** an OMIA search for EED returned [no records](https://omia.org/results?search_type=advanced&gene_symbol=EED). No affected breed was identified.
- **Orthologs:**
  - Mouse, NCBITaxon:10090 (Mus musculus): *Eed*, MGI:95286 ([HGNC](https://rest.genenames.org/fetch/symbol/EED)). An NCBI Gene search returned three IDs (13626, 110319262, 110297776), and I did not confirm which is the canonical record.
  - Fruit fly, NCBITaxon:7227 (Drosophila melanogaster): *esc* (extra sex combs), identified as the homolog ([PMID 9778508](https://pubmed.ncbi.nlm.nih.gov/9778508/)).
  - Zebrafish: *eed*, NCBI Gene 550463.
- **Conservation:** human EED missense changes can be modeled in fly *esc*, which shows strong functional conservation ([PMID 40539649](https://pubmed.ncbi.nlm.nih.gov/40539649/)).
- **Transmission:** not applicable.

---

## 15. Model organisms

I found no published mouse carrying a Cohen-Gibson missense variant that reproduces the human syndrome.

| Model | Main findings | Relevance and limits |
|---|---|---|
| Fly *esc* variant assay ([PMID 40539649](https://pubmed.ncbi.nlm.nih.gov/40539649/)) | 22 EED variants tested; known pathogenic variants were loss of function | Good for variant interpretation. The readout is homeotic change, not growth |
| Mouse *Eed* null ([PMID 9778508](https://pubmed.ncbi.nlm.nih.gov/9778508/)) | Failed gastrulation: "Very little embryonic mesoderm is produced" | Far more severe than the human disease |
| Mouse viable hypomorph ([PMID 11803473](https://pubmed.ncbi.nlm.nih.gov/11803473/)) | Thymocyte block; more and earlier carcinogen-induced lymphoma, including in heterozygotes | Shows dosage sensitivity; no overgrowth reported in the abstract |
| Mouse I363M knock-in ([PMID 27578866](https://pubmed.ncbi.nlm.nih.gov/27578866/)) | Homozygotes had reduced H3K27me3 and died at midgestation; heterozygotes were leukemia-prone | Models a myeloid-disorder variant, not a syndrome variant |
| Mouse *Eed* haploinsufficiency ([PMID 27432459](https://pubmed.ncbi.nlm.nih.gov/27432459/)) | "Eed heterozygous mice were susceptible to malignant transformation" | Leukemia developed with added Evi1 overexpression |
| Mouse forebrain *Eed* deletion ([PMID 38960704](https://pubmed.ncbi.nlm.nih.gov/38960704/)) | Homozygotes had smaller forebrain structures. Heterozygotes had dysregulated neuronal genes but no clear anatomical or behavioral change | Does not reproduce intellectual disability in heterozygotes |
| Mouse oocyte *Eed* deletion ([PMID 30005706](https://pubmed.ncbi.nlm.nih.gov/30005706/)) | "a significant overgrowth phenotype that persisted into adult life", with raised adiposity and bone mineral density | Overgrowth occurs, but through maternal epigenetic inheritance rather than the offspring's own variant |
| Follow-up oocyte study ([PMID 38813868](https://pubmed.ncbi.nlm.nih.gov/38813868/)) | Early fetal delay, then accelerated late growth | Links to loss of non-canonical imprinting |
| Mouse *Ezh2* R684C ([PMID 38015625](https://pubmed.ncbi.nlm.nih.gov/38015625/)) | Skeletal overgrowth and excess osteogenesis | Closest skeletal model, but for Weaver syndrome |

**Key gap.** The mouse data separate two routes to overgrowth: a patient's own PRC2 defect, and maternal loss of EED in the oocyte. Oocyte findings should not be entered as direct evidence for the human syndrome's mechanism.

---

## Conflicts and gaps to flag in the knowledge base

1. **Frequencies differ by source.** Hernias are 6/19 in GeneReviews and 6/10 in Song et al. The gap probably reflects different denominators. Record the source with each value.
2. **Scoliosis** is 6/19 in GeneReviews, while scoliosis or kyphosis is 8/12 in Song et al. for the same reason.
3. **Dominant-negative action** is shown for EZH2 variants, not EED.
4. **The skeletal, neural and cardiac branches** of the mechanism are inferred from related models.
5. **No data were found** on life expectancy, quality of life, incidence, modifiers or treatment response.
6. **Variant attribution.** Song et al.'s variant table had uncertain column alignment in the version I read. Confirm which patient carries which variant against the original article.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 34 |
| On topic | 24 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30973693` *(abstract only)*: "characterized by fetal or early childhood overgrowth (tall stature, macrocephaly, large hands and feet, and advanced osseous maturation), psychomotor delay, and intellectual disability that ranges from mild to severe"
  - closest text in source: "CLINICAL CHARACTERISTICS: EED-related overgrowth is characterized by fetal or early childhood overgrowth (tall stature, macrocephaly, large hands and feet, and advanced bone age) and intellectual disability that ranges from mild to severe"
- `PMID:32243864` *(abstract only)*: "distinguish loss-of-function from gain-of-function missense variants and … detect somatic mosaicism"
  - closest text in source: "This signature can be used to distinguish loss-of-function from gain-of-function missense variants and to detect somatic mosaicism"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 102 |
| Resolved | 92 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 52 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:30793471` (2 mentions)
- `ORPHA:659396` (1 mention), reported as "Orphanet"
- `OMIM:617561` (3 mentions)
- `MGI:95286` (1 mention)

92 of 102 terms resolved to a current term; the rest could not be looked up either way.
