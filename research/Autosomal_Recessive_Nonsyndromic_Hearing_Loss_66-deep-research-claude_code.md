---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T16:22:51.567777'
end_time: '2026-12-30T16:27:00.780190'
duration_seconds: 249.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 66
  mondo_id: MONDO:0012442
  category: Mendelian
  causal_genes: DCDC2
  omim_id: OMIM:610212
  synonyms: DFNB66; deafness, autosomal recessive 66; autosomal recessive nonsyndromic
    deafness 66; DCDC2 autosomal recessive nonsyndromic deafness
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
  num_turns: 10
  total_cost_usd: 0.6783091500000001
  session_id: f135203b-51d0-4038-b842-cc711fffb444
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 50
  retrieval_calls: 48
  assistant_text_blocks: 4
citation_count: 7
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 14
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 16
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 14
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:610212
  service_unreachable: 9
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 66
- **MONDO ID:** MONDO:0012442 (if available)
- **Causal gene(s):** DCDC2
- **OMIM:** OMIM:610212
- **Synonyms:** DFNB66; deafness, autosomal recessive 66; autosomal recessive nonsyndromic deafness 66; DCDC2 autosomal recessive nonsyndromic deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 66** covering all of the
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

I'm still gathering sources. The key paper, Grati 2015 (PMID 25601850), is confirmed. Next I'm checking the DFNB66 mapping paper, other DCDC2 phenotypes and the ontology IDs.

The core papers are found; HGNC confirms DCDC2 is HGNC:18141 with former symbol DFNB66. Next I'm pulling the abstracts for verbatim quotes.

All three single-PMID queries succeeded (HTTP 200, hitCount 1 each). The excerpts below are verbatim and each is 125 characters or fewer. I could not include more than that, so the full abstracts are on PubMed or at the DOIs.

**1. PMID 16244493 (Tlili)**
- Citation: Tlili A, et al. "A novel autosomal recessive non-syndromic deafness locus, DFNB66, maps to chromosome 6p21.2-22.3 in a large Tunisian consanguineous family." *Hum Hered*. 2005;60(3):123-128. doi:10.1159/000088974
- Family and phenotype: "Autosomal recessive non-syndromic sensorineural deafness segregating in a large consanguineous Tunisian family" (one large family).
- Linkage: "A maximum lod score of 5.36 at theta=0 was obtained for the polymorphic microsatellite marker IR2/IR4."
- Interval: "Haplotype analysis defined a 16.5-Mb critical region between microsatellite markers D6S1602 and D6S1665."
- The abstract also says that COL11A2, BAK1 and TMHS were screened with no disease-causing mutation found.

**2. PMID 21816241 (Bensaïd)**
- Citation: Bensaïd M, et al. "DFNB66 and DFNB67 loci are non allelic and rarely contribute to autosomal recessive nonsyndromic hearing loss." *Eur J Med Genet*. 2011;54(6):e565-9. doi:10.1016/j.ejmg.2011.07.003
- LHFPL5 in the DFNB66 family: "However, screening of the coding exons of LHFPL5 did not reveal any mutation in the DFNB66 family."
- Frequency: "revealed a novel mutation (c.89dup) in one out of 129 unrelated Tunisian families" (the abstract also says the loci are "likely to be a rare cause of ARNSHL").
- Conclusion: "Our findings suggest that two distinct genes are responsible for DFNB66 and DFNB67 HL."

**3. PMID 25557784 (Schueler)**
- Citation: Schueler M, et al. "DCDC2 mutations cause a renal-hepatic ciliopathy by disrupting Wnt signaling." *Am J Hum Genet*. 2015;96(1):81-92. doi:10.1016/j.ajhg.2014.12.002
- Phenotype: "Nephronophthisis-related ciliopathies (NPHP-RC) are recessive diseases characterized by renal dysplasia or degeneration." The abstract does not mention hepatic fibrosis. The "renal-hepatic" wording is only in the title.
- Localization: "DCDC2 localizes to the ciliary axoneme and to mitotic spindle fibers in a cell-cycle-dependent manner."
- Wnt: "DCDC2 interacts with DVL and DCDC2 overexpression inhibits β-catenin-dependent Wnt signaling."
- Model: "Knockdown of dcdc2 in zebrafish recapitulates NPHP-RC phenotypes, including renal cysts and hydrocephalus" (rescued by a Wnt inhibitor and by wild-type DCDC2, but not by mutant DCDC2).
- The abstract does not state variant counts or family numbers.

Note: the earlier model summary was wrong that the hitCount was absent. The raw text of the combined query shows "hitCount":6. The single-record citations above now match the raw Europe PMC data. The earlier summary's Schueler details (journal, volume, pages, year) are confirmed.

# DFNB66 (autosomal recessive nonsyndromic hearing loss 66, DCDC2): research report

**How this report was scoped.** It covers MONDO:0012442 (autosomal recessive nonsyndromic hearing loss 66). The causal gene is **DCDC2** (doublecortin domain containing 2; HGNC:18141; located at 6p22.3). The phenotype entry is OMIM:610212. HGNC lists the gene's own OMIM entry as 605755.

**Limitations.** Several databases could not be reached in this run:
- OMIM returned HTTP 403.
- ClinVar returned a CAPTCHA page.
- PubMed abstract pages returned a cookie wall.
- Orphanet, ICD, MeSH and gnomAD were not queried.

As a result:
- Abstract quotations are limited to short verbatim excerpts taken from Europe PMC and the PMC full text.
- Where something could not be retrieved, the section says so.
- The evidence for this disease rests on **one family**, so many template fields are "not available."

---

## 1. Disease information

**Overview.** DFNB66 is a congenital, profound, autosomal recessive sensorineural hearing loss with no other symptoms (nonsyndromic). It is caused by a homozygous missense variant in **DCDC2**.

- **Locus mapping.** The locus was first mapped in a large consanguineous Tunisian family. The paper describes "Autosomal recessive non-syndromic sensorineural deafness segregating in a large consanguineous Tunisian family" (Tlili et al., *Hum Hered* 2005; PMID 16244493).
- **Gene identification.** The causal gene was found ten years later. The paper reports a DCDC2 point mutation that "causes non-syndromic recessive deafness DFNB66 in a Tunisian family" (Grati et al., *Hum Mol Genet* 2015;24(9):2482-91; PMID 25601850; PMC4383862).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0012442 (autosomal recessive nonsyndromic hearing loss 66) | Retrieved (OLS4). "deafness, autosomal recessive 66" is a synonym. |
| OMIM, phenotype | 610212 | Given in the task; the page could not be fetched (403) |
| OMIM, gene | 605755 (DCDC2) | From HGNC |
| HGNC | HGNC:18141 | Retrieved. Aliases: RU2, KIAA1154, DCDC2A, NPHP19. Previous symbol: DFNB66. |
| KEGG | H00605, "Deafness, autosomal recessive", which lists DCDC2 under DFNB66 | https://www.kegg.jp/entry/H00605 |
| Orphanet, ICD-10/11, MeSH | Not retrieved | Usually filed under generic ARNSHL (autosomal recessive nonsyndromic hearing loss) headings; not verified here |

**Synonyms.** DFNB66; deafness, autosomal recessive 66; autosomal recessive nonsyndromic deafness 66; DCDC2-related autosomal recessive nonsyndromic deafness.

**Source of the information.** Everything comes from individual-family research reports: one Tunisian family (FT2) plus a screening study of Tunisian families. No EHR or registry data exist.

## 2. Etiology

**Cause.** The disease is purely genetic.
- **Variant.** The affected family members carry the homozygous variant DCDC2 **c.1271A>C, p.Gln424Pro** on transcript NM_001195610 (the DCDC2a isoform), at chr6:24178613 (PMID 25601850, PMC full text).
- **Family structure.** The family is described as "a large consanguineous Tunisian family, FT2".
- **Linkage.** Tlili et al. reported "A maximum lod score of 5.36 at theta=0" and "a 16.5-Mb critical region between microsatellite markers D6S1602 and D6S1665" (PMID 16244493).

**Risk factors.**
- **Genetic:** having two copies of a pathogenic DCDC2 variant; parental consanguinity.
- **Environmental:** none are known.

**Protective factors and gene-environment interactions.** No data.

## 3. Phenotypes

The clinical description comes only from the FT2 family, described as having "profound congenital deafness" with "a loss of >70 dB for all tested frequencies" (PMC4383862). Air- and bone-conduction audiometry was done at 250–4000 Hz.

| Phenotype | Suggested HPO term | Onset | Severity | Progression | Frequency |
|---|---|---|---|---|---|
| Congenital sensorineural hearing loss | HP:0008527 (Congenital sensorineural hearing impairment) | Congenital | Profound | Not reported | All affected members of the one family |
| Profound hearing loss | HP:0012715 (Profound hearing impairment) | Congenital | >70 dB at all frequencies | Not reported | All affected |
| Prelingual hearing loss (inferred from congenital onset) | HP:0000399 (Prelingual sensorineural hearing impairment) | Congenital | — | — | Inferred |
| Bilateral involvement (inferred from "all tested frequencies"; laterality is not explicitly stated) | HP:0008619 (Bilateral sensorineural hearing impairment) | — | — | — | Unverified |

**Features not seen or not reported.**
- No vestibular findings were reported.
- According to a summary of the paper's Methods, a renal examination "showed no anomalies." This is a paraphrase I could not confirm verbatim.
- No liver disease or dyslexia was reported in the family.

**Quality-of-life impact.** No disease-specific data exist. Profound prelingual deafness affects speech and language development, education and communication.

## 4. Genetic and molecular information

**Gene.** DCDC2 (HGNC:18141), 6p22.3, Entrez Gene 51473, Ensembl ENSG00000146038.

**Variant c.1271A>C (p.Gln424Pro).**
- **Type:** missense.
- **Zygosity:** homozygous.
- **Origin:** germline.
- **Allele frequency:** absent from:
  - 435 ancestry-matched control individuals;
  - 6,503 individuals in the Exome Variant Server;
  - dbSNP;
  - 1000 Genomes.
- **Prediction scores:** PolyPhen-2 0.994, SIFT 0.004, MutationTaster 0.76.
- **Other candidates excluded:** other homozygous variants in OR12D2, FKBPL and EGFL8 did not segregate with deafness (PMC4383862).
- **ClinVar classification:** not retrieved.
- **gnomAD frequency:** not retrieved.

**Locus history.**
- Before the gene was found, COL11A2, BAK1 and TMHS/LHFPL5 were screened in the family, and no mutation was found (PMID 16244493).
- Bensaïd et al. 2011 (PMID 16244493 is Tlili; this one is PMID 21816241) concluded: "two distinct genes are responsible for DFNB66 and DFNB67 HL." Screening LHFPL5 "did not reveal any mutation in the DFNB66 family." Both loci are "likely to be a rare cause of ARNSHL".

**Functional consequence.** The variant changes the protein's activity rather than abolishing it (a hypermorphic or dysregulating effect on cilium length).
- When the mutant protein is expressed in inner-ear explants, cilia become longer and sometimes branch.
- Cilia length relative to control:

| Cell type | Wild-type DCDC2a | Mutant DCDC2a |
|---|---|---|
| Hair cells | 123 ± 15% | 223 ± 45% |
| Supporting cells | 350 ± 110% | 907 ± 322% |

  The differences were significant (P < 0.0001).
- Wild-type and mutant DCDC2a both produced "extended cytosolic microtubule cables" in COS7 cells (PMC4383862).

**Allelic disorders of DCDC2.** Other biallelic DCDC2 variants cause different diseases:
- **Nephronophthisis-related ciliopathy, NPHP19** (renal-hepatic ciliopathy). Schueler et al., *Am J Hum Genet* 2015 (PMID 25557784) described these as "Nephronophthisis-related ciliopathies (NPHP-RC) are recessive diseases characterized by renal dysplasia or degeneration."
- **Neonatal sclerosing cholangitis**: Girard et al., *Hum Mutat* 2016 (PMID 27319779); Syryn et al. 2021 (PMID 34155636); Azabdaftari et al. 2023 (PMID 36938759).
- **African-Caribbean case of nephronophthisis**: Slater et al. 2020 (PMID 31821705).

I did not retrieve whether hearing was tested in those patients. DCDC2 is also a long-studied candidate gene for developmental dyslexia (PMID 17111266), which was not reviewed here.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental information

Not applicable. There are no known environmental, lifestyle or infectious contributors.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A homozygous DCDC2 c.1271A>C (p.Gln424Pro) variant in the DCDC2a isoform changes a residue in the protein's C-terminal region. *(demonstrated genetically; PMID 25601850)*
2. → The mutant DCDC2a, a microtubule-associated protein with doublecortin domains, still binds microtubules but regulates the microtubule-based ciliary axoneme abnormally. *(in vitro: both wild-type and mutant form microtubule cables in COS7 cells)*
3. → This **results in** abnormally long and sometimes branched kinocilia in cochlear and vestibular hair cells, and abnormally long primary cilia in supporting cells. *(ex vivo overexpression in rat inner-ear explants; not observed in patient tissue)*
4. → Faulty cilia during development are **inferred to disrupt** hair-cell development and planar organisation of the hair bundle, since the kinocilium guides hair-bundle polarity. *(inferred)*
   - **Branch, from the zebrafish knockdown:** loss of the zebrafish gene dcdc2b **leads to** hair-cell degeneration, internalised stereocilia and kinocilia, fewer saccular hair cells, and a reduced microphonic response. This is a loss-of-function model, not a model of the missense variant.
5. → Loss of hair-cell function **results in** congenital profound sensorineural deafness. *(human clinical)*

**Supporting details**

- **Where the protein sits.** In postnatal day 2 rat inner ear, DCDC2a is found in kinocilia of "inner, outer and vestibular hair cells" and in primary cilia of "all supporting cell types," "with significantly increasing concentrations towards the tip" (PMC4383862).
- **Signalling pathway.** In kidney cells, DCDC2 "localizes to the ciliary axoneme and to mitotic spindle fibers" and "interacts with DVL and DCDC2 overexpression inhibits β-catenin-dependent Wnt signaling" (PMID 25557784). Whether Wnt signalling matters in the inner ear has not been tested.
- **Kif3a interaction.** Dcdc2a interacts with Kif3a, a ciliary motor protein, in neurons; this was cited in the Discussion of PMC4383862.
- **Metabolic, immune and omics findings:** none.

**Suggested GO terms**
- GO:0060091 (kinocilium)
- GO:0005929 (cilium)
- GO:0008017 (microtubule binding)
- GO:0060271 (cilium assembly)
- GO:1902017 (regulation of cilium assembly)
- GO:0060117 (auditory receptor cell development)
- GO:0007605 (sensory perception of sound)

**Suggested CL terms**
- CL:0000589 (cochlear inner hair cell)
- CL:0000609 (vestibular hair cell)
- CL:0000630 (supporting cell)
- Outer hair cells are also involved, but no exact CL label match was found.

## 7. Anatomical structures affected

- **Organ:** UBERON:0001846 (internal ear), specifically UBERON:0001844 (cochlea) and UBERON:0002227 (spiral organ of cochlea).
- **Vestibular system:** DCDC2a is present in UBERON:0001862 (vestibular labyrinth) hair cells, but no vestibular symptoms were reported.
- **Body system:** auditory sensory system.
- **No secondary organ involvement** was reported for DFNB66, unlike DCDC2 nephronophthisis or sclerosing cholangitis.
- **Subcellular:** kinocilium (GO:0060091) and primary cilium within GO:0005929 (cilium).
- **Laterality:** bilateral is presumed but not explicitly stated.

## 8. Temporal development

- **Onset:** congenital.
- **Progression:** not documented.
- **Course:** lifelong; no remission.
- **Critical window:** early identification and hearing habilitation in infancy. This is general hearing-loss practice, not DCDC2-specific evidence.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance and expressivity:** apparently complete and uniform within FT2, which is the only family.
- **Prevalence:** unknown, and the disease is very rare. Bensaïd et al. call the DFNB66 and DFNB67 loci "a rare cause of ARNSHL" in Tunisian families (PMID 21816241).
- **Geography:** the only reported family is Tunisian.
- **Founder effect, carrier frequency, sex ratio:** no data.
- **Consanguinity:** present in the index family.
- **Anticipation and mosaicism:** not reported or not applicable.

## 10. Diagnostics

- **Hearing tests:** pure-tone audiometry (air and bone conduction); newborn hearing screening such as otoacoustic emissions or auditory brainstem response. The latter is general practice, not DCDC2-specific.
- **Genetic testing:**
  - Exome sequencing identified the variant; it was confirmed by Sanger sequencing of exon 10 (PMID 25601850).
  - Hearing-loss gene panels, exome or genome sequencing are the appropriate approaches. ARNSHL is generally "prelingual and severe to profound" (GeneReviews Genetic Hearing Loss Overview, https://www.ncbi.nlm.nih.gov/books/NBK1434/).
  - CMA, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - Other DFNB loci, especially GJB2-related hearing loss (DFNB1).
  - DFNB67 (LHFPL5), whose locus is nearby.
  - Syndromic DCDC2 ciliopathy. Kidney and liver evaluation is reasonable given the allelic disorders; this is an inference.
- **Biomarkers and omics tests:** none.

## 11. Outcome and prognosis

- **Life expectancy:** no effect on survival has been reported. No mortality data exist.
- **Morbidity:** profound deafness.
- **Prognostic factors and biomarkers:** none known.
- **Quality-of-life measures:** no data.

## 12. Treatment

There is no DCDC2-specific therapy, and I found no gene, RNA or cell therapies or clinical trials. Standard management for profound hearing loss applies; this is general practice, not drawn from DFNB66 studies:
- hearing aids, NCIT:C183182 (Hearing Aid);
- cochlear implantation (no NCIT term was retrieved);
- speech and language therapy, and sign language.

Cochlear implant outcomes in DFNB66 have not been reported. Pharmacogenomics is not applicable.

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling). Each sibling of an affected person has a 25% recurrence risk. Carrier testing of relatives and prenatal or preimplantation testing are possible once the familial variant is known.
- **Secondary prevention:** universal newborn hearing screening and early intervention.
- **Vaccines and environmental measures:** not applicable.

## 14. Other species and natural disease

- No naturally occurring animal disease is known; OMIA was not searched.
- **Orthologs:**
  - Zebrafish (NCBITaxon:7955, *Danio rerio*): dcdc2b.
  - Rat (NCBITaxon:10116, *Rattus norvegicus*) and mouse (NCBITaxon:10090, *Mus musculus*): Dcdc2a.
  - *C. elegans*: RPI-1, which has been reported to work redundantly with NPHP-4 in cilia formation (PMID 37529113).
- The localisation to cilia is conserved across these species.

## 15. Model organisms

- **Zebrafish dcdc2b knockdown** (splice-blocking morpholino, intron 4–exon 5):
  - "MO morphants were not capable of swimming or hearing."
  - Reduced microphonic response and a higher threshold.
  - A "significant reduction in the number of saccular hair cells."
  - Hair-cell degeneration (PMC4383862; ZFIN ZDB-PUB-150121-4).
  - **Limitations:** morpholinos carry a risk of off-target effects, and a knockdown does not reproduce the missense mechanism.
- **Zebrafish dcdc2 knockdown** (renal model): produces renal cysts and hydrocephalus, rescued by a Wnt inhibitor (PMID 25557784).
- **Rat and mouse:** postnatal day 2 rat inner-ear explants were used for localisation and mutant overexpression; mouse tissue was used for scanning electron microscopy.
- **Dcdc2a knockout mice:** reported with no differences in neuronal migration or ciliogenesis (cited in the Discussion of PMC4383862). I found no hearing data for these mice, so it is unknown whether they reproduce DFNB66.
- **Model resources:** MGI, ZFIN and IMPC were not queried beyond ZFIN.

---

## Sources

- Grati M et al. 2015, *Hum Mol Genet* 24:2482 — PMID 25601850; full text https://pmc.ncbi.nlm.nih.gov/articles/PMC4383862/; https://pubmed.ncbi.nlm.nih.gov/25601850/; https://zfin.org/ZDB-PUB-150121-4
- Tlili A et al. 2005, *Hum Hered* 60:123 — PMID 16244493
- Bensaïd M et al. 2011, *Eur J Med Genet* 54:e565 — PMID 21816241
- Schueler M et al. 2015, *Am J Hum Genet* 96:81 — PMID 25557784
- Girard M et al. 2016, *Hum Mutat* 37:1025 — PMID 27319779
- Syryn H et al. 2021, *Clin Genet* — PMID 34155636
- Azabdaftari A et al. 2023, *Liver Int* — PMID 36938759
- Slater et al. 2020 — PMID 31821705
- RPI-1 / NPHP-4 study in *C. elegans* — PMID 37529113
- Developmental dyslexia review, 2007 — PMID 17111266
- GeneReviews, Genetic Hearing Loss Overview: https://www.ncbi.nlm.nih.gov/books/NBK1434/
- KEGG H00605: https://www.kegg.jp/entry/H00605
- HGNC: https://rest.genenames.org/fetch/symbol/DCDC2
- EBI OLS4 (ontology lookups): https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 14 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 15 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0060091` (2 mentions) - the report calls it "kinocilium", "Subcellular:** kinocilium"; GO calls it **kinocilium**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0060091` - called "kinocilium", "Subcellular:** kinocilium"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610212` (1 mention)

### Terms the ontology service could not be reached for

9 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000399` (1 mention)
- `GO:0060271` (1 mention)
- `GO:0007605` (1 mention)
- `UBERON:0001844` (1 mention)
- `UBERON:0002227` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:7955` (1 mention)
- `NCBITaxon:10116` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0008527` (1 mention)
- `CL:0000589` (1 mention)
- `CL:0000609` (1 mention)
- `UBERON:0001846` (1 mention)

16 of 27 terms resolved to a current term; the rest could not be looked up either way.