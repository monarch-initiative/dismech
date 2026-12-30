---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T10:15:03.675087'
end_time: '2026-12-09T10:20:24.333797'
duration_seconds: 320.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Brain Small Vessel Disease 5 With Osteoporosis
  mondo_id: MONDO:0979880
  category: Mendelian
  causal_genes: ARHGEF15
  omim_id: OMIM:621331
  synonyms: BSVD5; ARHGEF15-related cerebral small vessel disease; ARHGEF15-related
    cerebral small vessel disease with osteoporotic fracture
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
  web_search_requests: 6
  num_turns: 17
  total_cost_usd: 0.9077805750000001
  session_id: da9cd4e6-994a-4c6c-a74c-f07fe17e757c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 118
  retrieval_calls: 116
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 8
  on_topic: 1
  off_topic: 1
  off_topic_references:
  - PMID:12775584
  unresolved_references:
  - DOI:10.1007/s00401-023-02560-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 2
  not_configured_terms:
  - OMIM:621331
  - DOID:0061235
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Brain Small Vessel Disease 5 With Osteoporosis
- **MONDO ID:** MONDO:0979880 (if available)
- **Causal gene(s):** ARHGEF15
- **OMIM:** OMIM:621331
- **Synonyms:** BSVD5; ARHGEF15-related cerebral small vessel disease; ARHGEF15-related cerebral small vessel disease with osteoporotic fracture
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Brain Small Vessel Disease 5 With Osteoporosis** covering all of the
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

Still researching: retrieving the ARHGEF15 primary paper abstract and related records through PubMed/Europe PMC, since OMIM and Springer are blocked.

# Brain Small Vessel Disease 5 With Osteoporosis (BSVD5; ARHGEF15-related cerebral small vessel disease)

**Scope and limits of this report.** This report covers the disease with MONDO:0979880 (brain small vessel disease 5 with osteoporosis) and OMIM:621331. It is caused by heterozygous variants in **ARHGEF15** (HGNC:15590 (ARHGEF15), Rho guanine nucleotide exchange factor 15, also called Vsm‑RhoGEF or Ephexin5). It is not the same as the other numbered BSVD entries:

- BSVD1 and BSVD2A/2B are caused by COL4A1 and COL4A2.
- BSVD4 is listed in MONDO as MONDO:0979873.
- BSVD6 with leukoencephalopathy is listed as MONDO:0980711.

The fetch proxy blocked most sources: OMIM, Orphanet, Springer full text, UniProt, NCBI Gene, ClinVar, gnomAD, MGI, PanelApp and Monarch. What I could actually retrieve:

- the PubMed record and abstract of the single primary paper (PMID 36929019);
- the PubMed abstracts of background papers on ARHGEF15 function;
- EBI OLS4 ontology lookups;
- web-search snippets of the OMIM, UniProt and PanelApp pages.

Details taken only from search snippets are marked **[snippet]**. Where nothing could be retrieved, the section says so.

---

## 1. Disease Information

**Overview.** BSVD5 is an autosomal dominant, adult-onset monogenic cerebral small vessel disease (CSVD) in which every reported carrier also has osteoporosis and osteoporotic fractures. It was defined by Ding et al., 2023 (Acta Neuropathol 145(5):681–705; PMID 36929019; DOI 10.1007/s00401-023-02560-6). Key statements from the abstract:

> "Here, we reported that the ARHGEF15 gene was a causal gene linked to autosomal dominant inherited CSVD."
>
> "clinical imaging and pathological findings displayed severe osteoporosis and even osteoporotic fractures in all the ARHGEF15 mutation carriers."

The Disease Ontology definition, quoted in a search snippet **[snippet]**, reads: "A brain small vessel disease characterized by onset of neurologic symptoms in adulthood." The same snippet lists cognitive decline, psychiatric disturbances, osteoporosis with frequent fractures, and cerebral infarctions with imaging abnormalities (https://disease-ontology.org/term/DOID:0061235).

**Identifiers** (from the OLS4 MONDO record unless stated otherwise):

| Resource | ID |
|---|---|
| MONDO | MONDO:0979880 (brain small vessel disease 5 with osteoporosis) |
| OMIM (phenotype) | 621331, "Brain small vessel disease 5 with osteoporosis; BSVD5" |
| OMIM (gene) | *608504, ARHGEF15 **[snippet]** |
| DOID | DOID:0061235 |
| GARD | 0028126 |
| MedGen | 1896134 |
| UMLS | C6065905 |
| Orphanet / ICD‑10 / ICD‑11 / MeSH | No disease-specific code found. The disease would fall under general CSVD/stroke codes, but I could not verify this. |

The MONDO record has no textual definition and no synonyms. Its only asserted parent is MONDO:0020496 (familial porencephaly). That is a curation placement, not a description of the phenotype.

**Synonyms:** BSVD5; ARHGEF15-related cerebral small vessel disease; ARHGEF15-related CSVD with osteoporotic fracture.

**Source of information:** Everything comes from aggregated, literature-based resources, essentially one Chinese multi-family case series. There are no EHR-derived or registry data.

## 2. Etiology

- **Causal factors:** Germline heterozygous ARHGEF15 variants, which the authors interpret as loss of function. The abstract states: "our findings provide strong evidence that loss-of-function mutations of the ARHGEF15 gene cause CSVD accompanied by osteoporotic fracture" (PMID 36929019).
- **Genetic risk factors:**
  - One recurrent missense variant, reported by OMIM/UniProt **[snippet]** as c.1078G>A (p.Val360Met), co-segregated in two families.
  - A second missense variant and a stop-gain variant were each found in one sporadic patient (PMID 36929019).
  - No susceptibility loci, GWAS signals or modifier genes have been reported.
  - One 2026 PubMed record (PMID 43076155) links ARHGEF15 to epilepsy in a GWAS/transcriptomic analysis. This is not related to BSVD5.
- **Environmental risk, protective factors and gene–environment interactions:** None reported. Vascular risk factors (hypertension, smoking, diabetes) plausibly add to small-vessel injury, as they do in other monogenic CSVDs, but this has not been studied in ARHGEF15 carriers.

## 3. Phenotypes

Sources:
- the abstract of PMID 36929019;
- the OMIM/PanelApp summary **[snippet]**: "7 individuals from 4 unrelated Chinese families who presented between 38 and 46 years of age, with cognitive and memory decline, psychiatric disturbances, and small-vessel cerebral infarction…".

I could not retrieve per-feature counts.

| Phenotype | Type | Onset | Frequency | HPO |
|---|---|---|---|---|
| Osteoporosis / reduced BMD | Clinical sign, imaging | Adult | "all the ARHGEF15 mutation carriers" (PMID 36929019) | HP:0000939 (Osteoporosis); HP:0004349 (Reduced bone mineral density) |
| Osteoporotic (fragility) fractures | Physical manifestation | Adult | Reported in carriers; the abstract says "even osteoporotic fractures" | HP:0002659 (Increased susceptibility to fractures); HP:0002953 (Vertebral compression fracture), if vertebral; not confirmed |
| Small-vessel (lacunar) infarction / stroke | Sign | 38–46 y **[snippet]** | Frequent | HP:0032325 (Lacunar stroke); HP:0001297 (Stroke) |
| White matter hyperintensities / leukoencephalopathy | Imaging | Adult | Expected in CSVD; not quantified | HP:0030890 (Hyperintensity of cerebral white matter on MRI); HP:0002352 (Leukoencephalopathy) |
| Cognitive and memory decline | Symptom | 38–46 y | Frequent **[snippet]** | HP:0100543 (Cognitive impairment); HP:0002354 (Memory impairment); HP:0000726 (Dementia), in progression |
| Psychiatric disturbances | Behavioural | Adult | Reported **[snippet]** | HP:0000708 (Atypical behavior); HP:0000716 (Depression) is possible but not confirmed |
| Microbleeds | Imaging | Adult | Mentioned in Disease Ontology text **[snippet]** | No HPO term found in OLS |

Other details:
- **Inheritance and onset terms:** HP:0000006 (Autosomal dominant inheritance); HP:0003581 (Adult onset).
- **Severity and progression:** The disease is presumed progressive, like other CSVDs. Natural history data are not available.
- **Quality of life:** No EQ‑5D, SF‑36 or similar data exist. The expected burden comes from stroke-related disability, cognitive impairment and fracture-related immobility.

## 4. Genetic / Molecular Information

**Gene**
- ARHGEF15, HGNC:15590 (ARHGEF15). Aliases: Ephexin5, Vsm‑RhoGEF, KIAA0915, ARGEF15 (OLS HGNC record).
- Location: chromosome 17p13.1 **[snippet: OMIM]**.
- Protein: a Dbl-family Rho GEF (GO:0005085 (guanyl-nucleotide exchange factor activity)).

**Variants** (PMID 36929019 and OMIM/UniProt **[snippet]**)

| Variant | Class | Setting | Notes |
|---|---|---|---|
| c.1078G>A, p.(Val360Met) | Missense | Co-segregated in 2 families | UniProt VAR_091091, "likely pathogenic" **[snippet]**. The mouse equivalent is V368M. |
| Second missense variant (exact nomenclature not retrieved) | Missense | 1 sporadic patient | — |
| Stop-gain variant (exact nomenclature not retrieved; a "c.61C>T" fragment appeared in a figure legend **[snippet]** but could not be confirmed) | Nonsense | 1 sporadic patient | — |

- **ACMG and ClinVar classifications:** not retrievable here.
- **Population frequencies:** gnomAD frequencies and constraint metrics (pLI/LOEUF) were not retrievable.
- **Origin:** germline. No somatic involvement has been reported.
- **Functional consequence:** loss of function. The variants reduce RhoA/ROCK2 activation (in vitro work, PMID 36929019). Whether the missense variant acts through haploinsufficiency or a dominant-negative effect has not been resolved in the retrieved material.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** none reported.
- **Gene-curation status:** PanelApp Australia rates ARHGEF15 green (monoallelic) for BSVD5 **[snippet]**. No ClinGen curation could be retrieved.

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been described. The disease is not infectious.

## 6. Mechanism / Pathophysiology

**Causal chain** (based on PMID 36929019 unless stated otherwise; inferred steps are marked):

1. A heterozygous ARHGEF15 missense or stop-gain variant **leads to** loss of ARHGEF15 GEF function.
2. Loss of GEF activity **results in** reduced RhoA activation and reduced ROCK2 signalling. This was shown in vitro: "ARHGEF15 mutations resulted in RhoA/ROCK2 inactivation". The pathway then branches:
   - **Vascular branch**
     - 3a. RhoA/ROCK2 inactivation **causes** "F-actin cytoskeleton disorganization in vascular smooth muscle cells and endothelial cells" (in vitro).
     - 4a. Cytoskeletal disorganisation in VSMCs and endothelial cells **leads to** structural and functional failure of small penetrating arteries and arterioles. *This step is inferred.* It is consistent with the CSVD-like vessel pathology seen in mice.
     - 5a. Small-vessel dysfunction **results in** lacunar infarcts, white-matter injury and possibly microbleeds. These **lead to** stroke, cognitive and memory decline, and psychiatric symptoms (human clinical findings; mouse "CSVD-like pathological and behavioral phenotypes").
   - **Skeletal branch**
     - 3b. Mutant ARHGEF15 **causes** "osteoblast dysfunction by inhibiting the Wnt/β-catenin signaling pathway in osteoblast cells" (in vitro). Whether this works through RhoA is implied but not established in the abstract.
     - 4b. Reduced osteoblast bone formation **leads to** low bone mass, which is "severe osteoporosis" in both patients and Arhgef15‑V368M mice.
     - 5b. Osteoporosis **results in** fragility fractures.

**Background biology supporting the vascular branch**

- Vsm‑RhoGEF/ARHGEF15 "was expressed specifically in VSMCs of several organs including the heart, aorta, liver, kidney, and spleen."
- When EphA4 is stimulated by ephrin‑A1, it tyrosine-phosphorylates Vsm‑RhoGEF and "enhanced the Vsm-RhoGEF activity for RhoA". This is needed for "ephrin-A1-induced assembly of actin stress fibers in VSMCs" (PMID 12775584, Circ Res 2003).
- In endothelial cells, Arhgef15 "acted as an EC-specific GEF to mediate VEGF-induced Cdc42 activation". Knockout mice showed "delayed extension of vascular networks" in the retina (PMID 23029280, PLoS One 2012).
- ARHGEF15 promotes endothelial migration through STAT3 phosphorylation (PMID 41359253, 2025).
- In neurons, as Ephexin5, it is a RhoA GEF that restrains excitatory synapse formation and is degraded after EphB signalling through Ube3A (PMID 21029865). Its relevance to BSVD5 is unknown.

**Suggested GO terms (biological process and component)**
- GO:0005085 (guanyl-nucleotide exchange factor activity)
- GO:0035023 (regulation of Rho protein signal transduction)
- GO:0048013 (ephrin receptor signaling pathway)
- GO:0051056 (regulation of small GTPase mediated signal transduction)
- GO:0001525 (angiogenesis)
- GO:0001568 (blood vessel development)
- GO:0001649 (osteoblast differentiation)
- GO:0001503 (ossification)
- GO:0030282 (bone mineralization)
- GO:0005737 (cytoplasm)

**Cell types**
- CL:0000359 (vascular associated smooth muscle cell)
- CL:0002590 (smooth muscle cell of the brain vasculature)
- CL:0000115 (endothelial cell)
- CL:0002139 (endothelial cell of vascular tree)
- CL:0000062 (osteoblast)
- CL:0000669 (pericyte) is possible but not studied.

**Not available:** transcriptomic, proteomic, metabolomic, single-cell, spatial and CRISPR-screen data specific to BSVD5.

## 7. Anatomical Structures Affected

- **Primary organs and systems:** the brain, specifically its small vessels (nervous and cardiovascular systems), and the skeleton.
  - UBERON:0000955 (brain)
  - UBERON:0002437 (cerebral hemisphere white matter)
  - UBERON:0010011 (collection of basal ganglia), as a typical lacune site in CSVD; not specifically confirmed for BSVD5
  - UBERON:0000988 (pons), with the same caveat
  - UBERON:0001980 (arteriole)
  - UBERON:0004449 (cerebral artery)
  - UBERON:0001434 (skeletal system)
  - UBERON:0002481 (bone tissue)
  - UBERON:0001130 (vertebral column) and UBERON:0000981 (femur), as plausible fracture sites; not confirmed
- **Cells:** see Section 6.
- **Subcellular level:** the actin cytoskeleton (F-actin, stress fibres) and the cytoplasm (GO:0005737).
- **Laterality:** CSVD changes are typically bilateral and diffuse. Specific data for BSVD5 were not retrieved.

## 8. Temporal Development

- **Onset:** adulthood. Neurological presentation was at 38–46 years in the 7 reported patients **[snippet: OMIM/PanelApp]**. Onset is insidious (cognitive and psychiatric symptoms) with acute stroke events.
- **Progression:** presumed chronic and progressive. Staging, progression rate and remission patterns have not been described.
- **Critical period:** the time before the first stroke and fracture may be a window for risk-factor and bone-health management. This is inferred.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (PMID 36929019; OMIM).
- **Penetrance:** apparently complete for the osteoporosis feature among reported carriers ("all the ARHGEF15 mutation carriers"). Age-dependent penetrance of CSVD has not been quantified.
- **Expressivity, anticipation, mosaicism:** not reported.
- **Founder effect:** the recurrent p.Val360Met variant occurs in two unrelated Chinese families. Haplotype analysis was not retrieved.
- **Prevalence and incidence:** unknown. Only 7 patients from 4 families have been reported, all Chinese (Han ethnicity not confirmed). For context, all monogenic CSVDs together account for 1–5% of strokes (Manini & Pantoni, Neurology 2023 review [snippet]).
- **Sex ratio and carrier frequency:** not available.

## 10. Diagnostics

**Imaging**
- Brain MRI (T2/FLAIR, SWI) to look for white-matter hyperintensities, lacunes and microbleeds.
- DXA bone densitometry and spine radiographs or vertebral fracture assessment, for osteoporosis and fractures.

**Pathology**
- The original study reported pathological findings, but the detailed histology could not be retrieved.

**Genetic testing**
- ARHGEF15 should be included in monogenic CSVD panels and exome or genome analysis. These typically already cover NOTCH3, HTRA1, COL4A1/2, TREX1 and CTSA.
- Suspect BSVD5 in particular when early-onset CSVD occurs with unexplained osteoporosis or fragility fractures.
- PanelApp Australia already lists the gene as green **[snippet]**.
- CMA, karyotype, repeat-expansion testing and mtDNA testing are not relevant.

**Biomarkers**
- None specific. Biochemical work-up for secondary osteoporosis is advisable. This is a clinical recommendation, not drawn from the literature.

**Differential diagnosis**

| Condition | Gene | Distinguishing feature |
|---|---|---|
| CADASIL | NOTCH3 | Migraine; anterior temporal WMH; GOM deposits |
| CARASIL / HTRA1-CSVD | HTRA1 | Alopecia, spondylosis or lumbago; this is the main overlap for "CSVD + skeletal" |
| COL4A1/2-related BSVD1/2 | COL4A1/2 | Porencephaly, ocular and renal findings, haemorrhage |
| RVCL-S | TREX1 | Retinopathy, liver/kidney involvement |
| CARASAL | CTSA | — |
| Sporadic hypertensive CSVD with age-related osteoporosis | — | Older age, vascular risk factors |

**Screening:** cascade testing of at-risk relatives once a familial variant is known. There is no newborn or population screening.

## 11. Outcome / Prognosis

There are no survival, mortality or QoL data. Expected morbidity comes from recurrent stroke, vascular cognitive impairment or dementia, psychiatric illness, and fracture-related disability and immobility. Prognostic factors and biomarkers are unknown.

## 12. Treatment

No disease-specific or trial-tested therapy exists, and no NCT trials were found. Management can only be extrapolated from CSVD and osteoporosis care. **None of the following has been evaluated in BSVD5.**

- **Vascular secondary prevention**
  - Control blood pressure: NCIT:C270 (Antihypertensive Agent).
  - Antiplatelet therapy after ischaemic lacunar stroke: NCIT:C1327 (Antiplatelet Agent). Weigh this against bleeding risk if microbleeds are present.
- **Bone health**
  - Calcium and vitamin D: NCIT:C137864 (Calcium Supplement); NCIT:C941 (D Vitamin); CHEBI:27300 (vitamin D).
  - Antiresorptive drugs: NCIT:C198585 (Bisphosphonate Therapy), for example NCIT:C1699 (Zoledronic Acid); NCIT:C61313 (Denosumab).
  - Because the proposed defect is reduced osteoblast and Wnt/β-catenin activity, anabolic agents could be mechanistically attractive. This is speculative.
- **Rehabilitation and support:** NCIT:C15302 (Physical Therapy), fall prevention, and cognitive and psychiatric support.
- **Gene therapy, ASOs and targeted therapy:** none.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary:** genetic counselling (NCIT:C15240 (Genetic Counseling)) for families. Prenatal testing and PGT are technically possible once the familial variant is known.
- **Secondary:** presymptomatic carriers could have baseline MRI and DXA scans. This is a reasoned recommendation without evidence.
- **Tertiary:** vascular risk-factor control, fall and fracture prevention, and bone-protective therapy.
- **Immunisation and public health measures:** not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease is reported. The OMIA check could not be performed.
- **Orthologues:**
  - Mouse Arhgef15 (NCBI Gene 442801; NCBITaxon:10090 (Mus musculus)).
  - Zebrafish arhgef15b (ZFIN ZDB-GENE-060810-103; NCBITaxon:7955 (Danio rerio)), identified from search results.
- Human: NCBI Gene 22899 (NCBITaxon:9606 (Homo sapiens)).
- **Zoonotic potential:** none.

## 15. Model Organisms

- **Arhgef15‑e(V368M)1 mouse.** This line is described as transgenic and models human p.Val360Met. The abstract says it "developed CSVD-like pathological and behavioral phenotypes accompanied by severe osteoporosis" (PMID 36929019). It reproduces both the vascular/behavioural and the skeletal branches of the disease. The microCT, histology and behavioural specifics could not be retrieved.
- **Arhgef15 knockout mice:**
  - delayed postnatal retinal angiogenesis (PMID 23029280);
  - normal fertility and spermatogenesis (PMID 36603298);
  - a Sertoli-cell immune-privilege role (PMID 36001358).

  Whether knockouts develop CSVD or osteoporosis has not been reported in the retrieved literature.
- **Cellular models:** VSMCs, endothelial cells and osteoblast lines expressing mutant ARHGEF15 (PMID 36929019); HUVEC knockdown and overexpression (PMID 41359253).
- **Limitations:** a single model from a single group, with no independent replication. Rodents do not develop human-type lacunar infarcts.
- **Resources:** MGI lists OMIM:621331, but the page could not be accessed.

---

## Evidence summary

| PMID | Evidence type | Key point |
|---|---|---|
| 36929019 | Human genetics, in vitro, mouse | Defines BSVD5. Two co-segregating families and two sporadic cases. Osteoporosis in all carriers. RhoA/ROCK2 and Wnt/β-catenin mechanism. V368M mouse. |
| 12775584 | In vitro / animal | ARHGEF15 is VSMC-specific and mediates EphA4 → RhoA → actin stress fibres. |
| 23029280 | Mouse KO, in vitro | Endothelial Arhgef15 mediates VEGF → Cdc42; retinal angiogenesis delay in KO. |
| 41359253 | In vitro | ARHGEF15 drives endothelial migration through STAT3. |
| 21029865 | In vitro / mouse | Ephexin5 is a RhoA GEF that restrains synapse formation. |
| 36603298, 36001358 | Mouse KO | Testis phenotypes only. |

**Main gaps:**
- Only one primary clinical report, with no independent replication, as of these searches.
- Exact nomenclature for the second missense variant and the stop-gain variant.
- Per-patient phenotype frequencies, and gnomAD and ClinVar data.

All of these need verification against the full text of PMID 36929019 and the OMIM entries 621331 and 608504.

### Sources
- PubMed records: [36929019](https://pubmed.ncbi.nlm.nih.gov/36929019/), [12775584](https://pubmed.ncbi.nlm.nih.gov/12775584/), [23029280](https://pubmed.ncbi.nlm.nih.gov/23029280/), [41359253](https://pubmed.ncbi.nlm.nih.gov/41359253/), [21029865](https://pubmed.ncbi.nlm.nih.gov/21029865/), [36603298](https://pubmed.ncbi.nlm.nih.gov/36603298/), [36001358](https://pubmed.ncbi.nlm.nih.gov/36001358/)
- [Ding et al. 2023, Acta Neuropathologica](https://link.springer.com/article/10.1007/s00401-023-02560-6)
- [OMIM #621331](https://omim.org/entry/621331) and [OMIM *608504](https://omim.org/entry/608504) (search snippets only)
- [UniProt VAR_091091](https://web.expasy.org/variant_pages/VAR_091091.html) (snippet)
- [MGI OMIM:621331](https://www.informatics.jax.org/disease/OMIM:621331), [DOID:0061235](https://disease-ontology.org/term/DOID:0061235), [PanelApp Australia ARHGEF15](https://panelapp-aus.org/panels/3141/gene/ARHGEF15/) (snippets)
- [NCBI Gene 22899](https://www.ncbi.nlm.nih.gov/gene/22899), [NCBI Gene 442801 (mouse)](https://www.ncbi.nlm.nih.gov/gene/442801), [ZFIN arhgef15b](https://zfin.org/ZDB-GENE-060810-103)
- [Manini & Pantoni, Neurology 2023 review](https://air.unimi.it/retrieve/b17db9b9-5dfd-42d8-9d70-7c60dd6f2a02/Genetic%20causes%20of%20SVD_review_Neurology%202023.pdf)
- EBI OLS4 API (MONDO, HP, GO, CL, UBERON, NCIT, CHEBI, HGNC, NCBITaxon lookups): https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 1 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s00401-023-02560-6` (3 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:12775584` (3 mentions) - EphA4-mediated Rho activation via Vsm-RhoGEF expressed specifically in vascular smooth muscle cells.
  - shared terms: vascular

Weighed against this report's own most characteristic terms: `arhgef15`, `snippet`, `osteoporosis`, `bsvd5`, `csvd`, `variant`, `fracture`, `gene`, `vascular`, `stroke`, `abstract`, `disease`, `carrier`, `mouse`, `cognitive`, `familie`, `panelapp`, `psychiatric`, `brain`, `phenotype`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621331` (5 mentions)
- `DOID:0061235` (5 mentions), reported as "DOID"

58 of 61 terms resolved to a current term; the rest could not be looked up either way.