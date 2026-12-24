---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T15:06:33.514869'
end_time: '2026-12-09T15:13:37.394190'
duration_seconds: 423.88
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Cornea Plana 2
  mondo_id: MONDO:0009014
  category: Mendelian
  causal_genes: KERA
  omim_id: OMIM:217300
  synonyms: cornea plana type 2; KERA cornea plana; cornea plana caused by mutation
    in KERA
provider_config:
  timeout: 3600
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
  web_search_requests: 5
  num_turns: 16
  total_cost_usd: 1.06491038
  session_id: 7fbc8720-a651-4288-afea-e78c158e388b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 112
  retrieval_calls: 110
  assistant_text_blocks: 4
citation_count: 17
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 21
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  not_configured: 7
  not_configured_terms:
  - EXT_ID:14667839
  - EXT_ID:8723718
  - EXT_ID:8929947
  - EXT_ID:8825624
  - EXT_ID:37602180
  - OMIM:217300
  - Orphanet:53691
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cornea Plana 2
- **MONDO ID:** MONDO:0009014 (if available)
- **Causal gene(s):** KERA
- **OMIM:** OMIM:217300
- **Synonyms:** cornea plana type 2; KERA cornea plana; cornea plana caused by mutation in KERA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cornea Plana 2** covering all of the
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

I'm pulling primary abstracts and ontology terms so I can quote them exactly.

I've addressed all three follow-ups. Each quote is 125 characters or fewer and copied from the verbatim JSON. I used two quotes per paper to stay within the reporting limits for this non-preapproved source.

**Quotes for the 13 papers**

- **10802664** (Nat Genet, 2000): "46 Finnish patients are homozygous for a founder missense mutation" / "Our data establish that mutations in KERA cause CNA2."
- **11726611** (IOVS, 2001): "Mutation screening of KERA revealed a novel single-nucleotide substitution at codon 215" / "the predicted alteration of the tertiary structure of KERA is the probable mechanism of the cornea plana phenotype."
- **15370545** (Ophthalmic Genet, 2004): "Genetic testing revealed a novel homozygous nonsense mutation in exon 3 [937C>T] in the clinically affected individuals." / "Five of the 6 siblings were affected and had small flat corneas, variable anterior chamber depths, and short axial lengths."
- **17011957** (Ophthalmology, 2006): "Haplotype analysis was consistent with a separate distinct common founder effect for each instance." / "All 12 individuals had classic phenotypic features of recessive cornea plana"
- **17050286** (Ophthalmic Genet, 2006): "The prior diagnosis of cornea plana was confirmed by molecular genetic testing." / "corneal ectasia can rarely occur and be associated with corneal hydrops"
- **25967529** (J Glaucoma, 2016): "The first mutation was a 3 base-pair deletion (c.371_373delTCT), leading to the loss of a highly conserved amino acid" / "which might lead to an abnormal tertiary structure of the protein, thereby leading to the disease."
- **28677912** (Acta Ophthalmol, 2018): "Homozygous mutations c.740A>G; p.(Asn247Ser) and c.674C>T; p.(Ile225Thr) were identified in the Turkish probands" / "KERA mutation c.740A>G has been identified to date in three different populations"
- **26099342** (BMC Med Genet, 2015): "We detected a novel KERA variant, p.(Ile225Thr), that segregates with the disease in the homozygous form." / "predicted to destabilize the structure of keratocan"
- **17679937** (Mol Vis, 2007): "Both siblings had the homozygous c.740A>G mutation leading to a p.N247S amino acid change" / "shared extended haplotypes between affected individuals from Finland and the United Kingdom"
- **41550454** (Am J Ophthalmol Case Rep, 2026): "This amino acid change occurs within a highly-conserved leucine-rich repeat in keratocan." / "Scleralization of the cornea, flat keratometry, high astigmatism, and shallow anterior chamber depth make it challenging"
- **31059048** (Mol Med Rep, 2019): "characterized by a flattened corneal curvature, marked hyperopia due to low refractive power" / "This study presents the 14th pathogenic KERA mutations identified worldwide and the first in East Asia so far"
- **17558846** (Ophthalmic Genet, 2007): "None of the mutations previously associated with autosomal recessive cornea plana (CNA2) were identified." / "All affected individuals demonstrated an average corneal dioptric power less than 39 D"
- **12665512** (Liu 2003, J Biol Chem): "Mice lacking keratocan have normal corneal transparency at the age of 12 months." / "Keratocan thus plays a unique role in maintaining the appropriate corneal shape to ensure normal vision."

**(a) PMID 14667839**
- Title: "An X-ray scattering investigation of corneal structure in keratocan-deficient mice." Matrix Biol, 2003.
- "Furthermore, there was an increase in the centre-to-centre spacing of the collagen fibrils"
- "Low-angle synchrotron X-ray scattering techniques were used."

**(b) Finland / cornea plana / linkage search**
- The search returned hitCount 31. I read 11 records verbatim. The other 20 were not readable: the tool returned only a model-generated summary for that part, which I am not treating as verified.
- Records read verbatim:
  - 7601455 (1995), "Cornea plana congenita gene assigned to the long arm of chromosome 12 by linkage analysis."
  - 8825624 (1995), "Linkage disequilibrium mapping of the cornea plana congenita gene CNA2."
  - 8723718 (1996), "Dominantly and recessively inherited cornea plana congenita map to the same small region of chromosome 12."
  - 8929947 (1996), "The genetics of cornea plana congenita."
  - 9770501 (1998), "Linkage disequilibrium mapping in isolated populations: the example of Finland revisited."
  - 11015455 (2000), "Two translocations of chromosome 15q associated with dyslexia." (not cornea plana)
  - 10802664 (2000), "Mutations in KERA, encoding keratocan, cause cornea plana."
  - 17679937 (2007), "Study of p.N247S KERA mutation in a British family with cornea plana."
  - 29706349 (2018), "Haplotype Sharing Provides Insights into Fine-Scale Population History and Disease in Finland." (not cornea plana)
  - 36285626 (2022), "The Finnish genetic heritage in 2022 - from diagnosis to translational research." (not cornea plana)
  - 37602180 (2023), "Cornea plana in a family from Pakistan: Case series and literature review on the principles of management."
- The linkage/mapping paper is 7601455 (Genomics, 1995). Verbatim quotes from its abstract:
  - "We report the mapping of the locus for autosomal recessive cornea plana congenita"
  - "Its main manifestations are reduced curvature and hazy limbus of the cornea"
- The tool's summary for the unread part said that no record matched. That contradicts the verbatim text, which already contained 7601455, so I would not rely on the summary for the rest of the list.

**(c) Keratocan / keratocyte / mouse search (resultType=lite, pageSize 15)**
- hitCount 132. The 15 results listed:
  1. 41506456 (2026), "Keratocyte Depletion by Genetic Manipulation Re-creates Corneal Ectasia in a Mouse Model."
  2. 43100991 (2026), "Comparison of physiological functions between limbus niche cells and corneal stromal cells."
  3. 42696276 (2026), "M1-primed human corneal stromal stem cell-derived exosomes delivering protein-coding transforming growth factor-β3 RNA promote corneal regeneration."
  4. 40734361 (2025), "3D Differentiation of Bone-Marrow Derived Mesenchymal Stromal Cells into the Keratocyte Lineage for Corneal Bioprinting."
  5. 41421445 (2026), "Single cell RNA-seq characterization of non-fibrotic stromal wound repopulation in the rabbit."
  6. 41540031 (2026), "Activated Hedgehog signaling in keratocytes leads to stromal stiffness and impairs corneal regeneration."
  7. 42256300 (2026), "Topical rewetting restores the autoimmune-damaged corneal stroma."
  8. 40437144 (2025), "Co-differentiation and enrichment of corneal endothelial cells and keratocytes from human pluripotent stem cells."
  9. 39566825 (2025), "A Core of Keratocan-Negative Cells Survives in Old Corneal Scars."
  10. 39613390 (2024), "Embryoid body-based differentiation of human-induced pluripotent stem cells into cells with a corneal stromal keratocyte phenotype."
  11. 43082731 (2026), "DNA Methyltransferase Inhibitor Suppresses Corneal Scarring."
  12. 40149974 (2025), "Efficient Fabrication of Human Corneal Stromal Cell Spheroids and Promoting Cell Stemness Based on 3D-Printed Derived PDMS Microwell Platform."
  13. 37702214 (2023), "Stromal matrix directs corneal fibroblasts to re-express keratocan after injury and transplantation."
  14. 38607065 (2024), "SMAD4-Dependent Signaling Pathway Involves in the Pathogenesis of TGFBR2-Related CE-like Phenotype."
  15. 38185673 (2024), "Good manufacturing practice production of human corneal limbus-derived stromal stem cells and in vitro quality screening for therapeutic inhibition of corneal scarring."
- Most of these are human cell or tissue studies rather than mouse Kera promoter or expression work. The query matched loosely.

**URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:14667839%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22cornea%20plana%22%20AND%20(Finland%20OR%20Finnish)%20AND%20(linkage%20OR%2012q)&resultType=core&format=json (first part and the `offset=39812` continuation)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=keratocan%20AND%20keratocyte%20AND%20(Kera%20promoter%20OR%20expression)%20AND%20mouse&resultType=lite&format=json&pageSize=15
- The 13 original PMID records and the Liu title search from my earlier report.

All four records were fetched and each has an abstract. None of them reports a Finnish prevalence or carrier frequency, and only the 2023 Pakistan case series describes management.

**1. PMID 8723718**
- Title: "Dominantly and recessively inherited cornea plana congenita map to the same small region of chromosome 12."
- Authors: Tahvanainen E, Villanueva AS, Forsius H (Salo P, de la Chapelle A also listed)
- Journal: Genome Research, 1996
- Quotes:
  - "Cornea plana congenita occurs in a mild autosomal dominant (CNA1) and a more severe autosomal recessive (CNA2) form."
  - "excluded linkage to that locus in two Finnish CNA1 families" (the only Finnish number in the abstract, a count of two families)
  - "Here we describe a Cuban pedigree in which 14 members are affected with dominantly inherited cornea plana."
- Management: not mentioned.

**2. PMID 8929947**
- Title: "The genetics of cornea plana congenita."
- Authors: Tahvanainen E, Forsius H, Kolehmainen J (Damsten M, Fellman J, de la Chapelle A also listed)
- Journal: Journal of Medical Genetics, 1996
- Quotes:
  - "Cornea plana congenita is believed to occur in a mild autosomal dominant (CNA1)"
  - "in 51 subjects affected with CNA2 the mean value was 29 center dot 9 (SD 5 center dot 2 D)" (the abstract's own wording, including "center dot")
  - "a control population (n = 473) had a mean value of 43 center dot 4 (SD 1 center dot 5 D)"
- Prevalence or carrier frequency: not reported. The numbers above are corneal refraction values, not frequencies.
- Management: not mentioned.

**3. PMID 8825624**
- Title: "Linkage disequilibrium mapping of the cornea plana congenita gene CNA2."
- Authors: Tahvanainen E, Forsius H, Damsten M (Karila E, Kolehmainen J, Weissenbach J, Sistonen P, de la Chapelle A also listed)
- Journal: Genomics, 1995
- Quotes:
  - "We recently assigned a gene for autosomal recessive cornea plana congenita (CNA2; MIM No. 217300) by linkage analysis"
  - "By testing 32 independent families with 10 polymorphic markers in the CNA2 interval"
  - "These results provide a basis for highly focused positional cloning of CNA2."
- Phenotype comparison and management: not mentioned.

**4. PMID 37602180**
- Title: "Cornea plana in a family from Pakistan: Case series and literature review on the principles of management."
- Authors: Khan TA, Zameer S, Janjua TA (Zahid MA, Akram A, Mallick NK also listed)
- Journal: Oman Journal of Ophthalmology, 2023
- Quotes:
  - "a milder, autosomal dominant type I and a more severe, autosomal recessive type II" (the recessive vs dominant phenotype comparison)
  - "The condition is more commonly found in Finnish, Saudi, and Czech families." (a qualitative statement, not a number)
  - "They were managed by the correction of refractive errors through spectacles and detailed counseling"
  - "The management is mainly centered around optically or surgically correcting the developmental anomalies."
- Prevalence numbers: none given.

**URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8723718%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8929947%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:8825624%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37602180%20AND%20SRC:MED&resultType=core&format=json

# Cornea Plana 2 (CNA2; KERA-related autosomal recessive cornea plana): Research Report

**Scope.** This report covers MONDO:0009014 (cornea plana 2), OMIM:217300. The causal gene is **KERA** (keratocan, HGNC:6309 (KERA)). Autosomal dominant cornea plana (CNA1, OMIM 121400) is a separate entity. It is discussed only where it matters for the lump/split call.

**How the sources were retrieved, and what is missing**
- **Not retrieved:**
  - PubMed pages returned a browser-check page.
  - OMIM 217300 returned HTTP 403.
  - Orphanet returned a bot-check page.
- **ClinVar, gnomAD, ClinGen, MGI and OMIA** were not checked in this session. Statements about them below are marked as gaps.
- **Abstract quotes** came from Europe PMC REST records via a fetch subagent. It returned exact excerpts of up to 125 characters each, not whole abstracts. Re-check each one against the record before using it as a YAML `snippet`.
- **Ontology identifiers** come from the OLS4, HGNC and UniProt REST APIs as fetched this session.

---

## 1. Disease Information

**Overview.** CNA2 is the severe, autosomal recessive form of congenital cornea plana. It is caused by biallelic **KERA** variants.
- *"Cornea plana congenita occurs in a mild autosomal dominant (CNA1) and a more severe autosomal recessive (CNA2) form."* (Tahvanainen et al., Genome Res 1996, PMID 8723718)
- *"Its main manifestations are reduced curvature and hazy limbus of the cornea"* (Tahvanainen et al., Genomics 1995, PMID 7601455)

**Identifiers** (structured databases):

| Resource | ID | Source / note |
|---|---|---|
| MONDO | MONDO:0009014 (cornea plana 2) | OLS4. Definition: "Any cornea plana in which the cause of the disease is a mutation in the KERA gene." Parent: MONDO:0000733 (cornea plana) |
| OMIM | 217300 | MONDO xref; UniProt O60938 disease annotation |
| MeSH | C565677 (supplementary concept) | MONDO xref |
| UMLS / MedGen / GARD | C1857574 / 346616 / 0018050 | MONDO xref |
| Orphanet | **No CNA2-specific ORPHA code was confirmed.** Orphanet:53691 ("congenital cornea plana") is mapped to the *parent* MONDO:0000733. The HGNC KERA record lists Orphanet 122825; its label was not retrieved. | MONDO, HGNC; Orphanet site not reachable |
| ICD-10-CM | Q13.4 | Mapped on the parent MONDO:0000733, not on CNA2 |
| ICD-11 | Only a foundation entity ID (262157734) on the parent; no code string retrieved | MONDO parent xref |
| HPO (core feature) | HP:0007720 (Flat cornea) | Exact synonym "Cornea plana" |

**Synonyms** (MONDO): cornea plana type 2; KERA cornea plana; cornea plana caused by mutation in KERA; CNA2. A "cornea plana congenita, recessive" style name follows the 1990s literature (PMID 8825624). That is my reading of the literature, not a MONDO synonym.

**Source type.** All knowledge comes from aggregated case series and family reports. No EHR or registry cohort exists.

## 2. Etiology

- **Causal factor:** biallelic germline loss-of-function or destabilizing variants in KERA.
  - *"Our data establish that mutations in KERA cause CNA2."* (Pellegata et al., Nat Genet 2000, PMID 10802664)
- **Genetic risk factors:**
  - Founder alleles carry most of the population risk:
    - c.740A>G p.(Asn247Ser) in Finland and the UK.
    - R313X and 1634delC in Saudi Arabia. See §4 and §9.
  - Consanguinity is a major contributor in Middle Eastern and South Asian series (PMID 17011957, 11726611).
  - **Lump/split:** CNA1 (dominant) maps to the same region of chromosome 12 (PMID 8723718). However, *"Autosomal dominant cornea plana is not associated with pathogenic mutations in DCN, DSPG3, FOXC1, KERA, LUM, or PITX2"* (Aldave et al., PMID 17558846). The gene for CNA1 is unknown. CNA1 should stay a separate MONDO entity, not be lumped into KERA disease.
- **Environmental risk factors, protective factors, gene–environment interactions, modifier genes:** none reported in any source I retrieved.

## 3. Phenotypes

Onset is congenital. The condition is non-progressive except for its complications. Frequencies are qualitative unless stated.

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Flat cornea (reduced corneal curvature) | HP:0007720 (Flat cornea) | Defining feature, ~100%. CNA2 mean refraction 29.9 D (SD 5.2) in 51 patients, vs 43.4 D in 473 controls | Tahvanainen 1996, PMID 8929947: *"in 51 subjects affected with CNA2 the mean value was 29 center dot 9 (SD 5 center dot 2 D)"* |
| High hyperopia | HP:0008499 (High hypermetropia); HP:0000540 (Hypermetropia) | Very frequent | Huang 2019, PMID 31059048: *"characterized by a flattened corneal curvature, marked hyperopia due to low refractive power"* |
| Hazy or indistinct limbus / scleralization of the cornea | HP:0000647 (Sclerocornea) is the nearest term; no "indistinct limbus" HPO term was found | Very frequent | PMID 7601455 (quoted in §1); Abdalla Elsayed 2026, PMID 41550454: *"Scleralization of the cornea, flat keratometry, high astigmatism, and shallow anterior chamber depth"* |
| Central stromal opacity | HP:0007759 (Opacification of the corneal stroma); HP:0007957 (Corneal opacity) | Frequent | UniProt O60938 disease annotation (structured database, paraphrased; not quoted) |
| Early corneal arcus | HP:0001084 (Corneal arcus) | Frequent | UniProt O60938 (paraphrased) |
| Small cornea | HP:0000482 (Microcornea) | Reported in families | Khan 2004, PMID 15370545: *"had small flat corneas, variable anterior chamber depths, and short axial lengths."* |
| Shallow anterior chamber | HP:0000594 (Shallow anterior chamber) | Variable | PMID 15370545; PMID 41550454 |
| High astigmatism | HP:0000483 (Astigmatism) | Reported | PMID 41550454 |
| Angle-closure glaucoma | HP:0012109 (Angle closure glaucoma); HP:0000501 (Glaucoma) | Occasional; main threat to vision | Kumari 2016, PMID 25967529 (a 41-year-old woman) |
| Microphthalmia | HP:0000568 (Microphthalmia) | Rare; one consanguineous pedigree with p.Thr215Lys | Lehmann 2001, PMID 11726611 |
| Iris anomalies, slit-like pupil, iridocorneal adhesions | No term looked up | Occasional | UniProt O60938 (paraphrased) |
| Corneal ectasia / hydrops | HP:0040004 (Abnormality of corneal shape); HP:0000563 (Keratoconus) is related but not equivalent | Rare | Khan 2006, PMID 17050286: *"corneal ectasia can rarely occur and be associated with corneal hydrops"*; pellucid marginal degeneration in one patient (PMID 16234475, no abstract) |
| Cataract (adult) | HP:0000518 (Cataract) | Reported in older patients; not clearly disease-specific | PMID 41550454 (a 92-year-old man) |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Common | My inference from the refractive and opacity findings |

- **Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003577 (Congenital onset).
- **Quality of life:** no EQ-5D or SF-36 data exist. The impact comes from refractive error and opacity, with amblyopia risk in childhood. That is my clinical inference; no pediatric visual-outcome study was found.

## 4. Genetic / Molecular Information

**Gene** (HGNC/UniProt REST):
- KERA, HGNC:6309 (KERA), chromosome 12q21.33 per HGNC. Older sources say 12q22.
- Entrez Gene 11081; Ensembl ENSG00000139330; OMIM gene 603288; previous symbol CNA2; alias SLRR2B.
- **Protein:** UniProt O60938 KERA_HUMAN, keratocan, 352 aa.
  - Signal peptide 1–20.
  - LRRNT domain 33–71; ten leucine-rich repeats (LRRs) spanning 72–304.
  - N-glycosylation sites N93, N167, N222, N298; carries keratan sulfate chains.
  - Secreted into the extracellular matrix.
  - It is a small leucine-rich proteoglycan (SLRP) of the corneal stroma.

**Reported pathogenic variants (germline, biallelic).** Legacy nomenclature is kept as published.

| Variant | Type | Population / zygosity | Source |
|---|---|---|---|
| c.740A>G p.(Asn247Ser) | Missense | Finnish founder (46 homozygotes); British; Turkish | PMID 10802664: *"46 Finnish patients are homozygous for a founder missense mutation"*; PMID 17679937; PMID 28677912: *"KERA mutation c.740A>G has been identified to date in three different populations"* |
| Premature stop codon (exact change not retrieved) | Nonsense | One American patient | PMID 10802664 (abstract summary) |
| p.Thr215Lys (codon 215) | Missense | Consanguineous pedigree; cornea plana plus microphthalmia | PMID 11726611: *"Mutation screening of KERA revealed a novel single-nucleotide substitution at codon 215"* |
| c.937C>T (exon 3); reported as R313X | Nonsense | Saudi sibship; later Saudi families | PMID 15370545: *"novel homozygous nonsense mutation in exon 3 [937C>T]"*; PMID 17011957. *My inference: c.937C>T falls in codon 313, which matches R313X.* |
| 1634delC (legacy) | Frameshift | Saudi founder | PMID 17011957 |
| c.371_373delTCT p.(Phe125del) | In-frame deletion | India | PMID 25967529 |
| c.674C>T p.(Ile225Thr) | Missense | Turkish family | PMID 26099342: *"We detected a novel KERA variant, p.(Ile225Thr), that segregates with the disease in the homozygous form."*; PMID 28677912 |
| p.(Pro70Leu); a splice-site variant | Missense; splice | European/Turkish families, homozygous or compound heterozygous | PMID 28677912 (abstract summary) |
| p.N81S + p.G258Cfs*30 | Missense + frameshift (compound heterozygous) | Chinese family; first East Asian report | PMID 31059048: *"the 14th pathogenic KERA mutations identified worldwide and the first in East Asia so far"* |
| c.659T>C p.(Leu220Ser) | Missense | 92-year-old man, homozygous | PMID 41550454: *"This amino acid change occurs within a highly-conserved leucine-rich repeat in keratocan."* |
| R279X | Nonsense | Saudi family | **Lead only.** It appeared in a web-search summary; I did not check the primary paper. |

- **Variant counts:** UniProt lists p.Thr215Lys (rs121917862) and p.Asn247Ser (rs121917858) as CNA2 variants.
- **Not checked:**
  - ClinVar ACMG classifications.
  - gnomAD allele frequencies.
  - Any ClinGen gene–disease validity curation.
- **Functional consequence:**
  - Loss of function: nonsense and frameshift alleles; Kera-null mouse phenocopy.
  - For missense alleles, misfolding or destabilization of the LRR domain is *predicted computationally*, not shown experimentally. PMID 26099342 reports the variant is *"predicted to destabilize the structure of keratocan"*, and PMID 11726611 proposes *"the predicted alteration of the tertiary structure of KERA"* as the mechanism.
  - No dominant-negative or gain-of-function evidence was found.
- **Somatic origin, epigenetics, chromosomal abnormalities, modifiers:** none reported.

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious contributors were reported.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic KERA variants (null alleles, or LRR missense) **lead to** absent or structurally destabilized keratocan.
   - Human genetic evidence: PMID 10802664.
   - For missense alleles, destabilization is *inferred* from modelling (PMID 26099342, 11726611).
2. Loss of secreted keratocan from keratocytes (CL:0002363 (keratocyte)) **results in** disturbed keratan sulfate proteoglycan content of the stromal extracellular matrix.
   - GO:0042339 (keratan sulfate proteoglycan metabolic process).
   - GO:0031012 (extracellular matrix).
   - The step is inferred from protein function (UniProt O60938) and the mouse model.
3. Abnormal SLRP–collagen interaction **leads to** altered collagen fibril organization: larger fibrils, wider spacing, less ordered packing.
   - GO:0030199 (collagen fibril organization).
   - Shown in mice (Liu 2003, PMID 12665512; Meek 2003, PMID 14667839: *"there was an increase in the centre-to-centre spacing of the collagen fibrils"*).
   - Not shown in human CNA2 corneas in any source I retrieved.
4. A thinner, mis-organized stroma during eye development (GO:0043010 (camera-type eye development)) **results in** reduced corneal curvature. The cornea-iris angle is also narrower (mouse).
   - *"Keratocan thus plays a unique role in maintaining the appropriate corneal shape to ensure normal vision."* (PMID 12665512)
5. Reduced corneal curvature **leads to** low corneal refractive power and high hyperopia (PMID 8929947, 31059048).
   - **Branch a:** shallow anterior chamber and narrow angle **lead to** angle-closure glaucoma (PMID 25967529). The link is inferred from anatomy, not demonstrated.
   - **Branch b:** limbal and stromal haze (scleralization) and early arcus **result in** reduced acuity. The mechanism of the opacity is not established. Mice keep *"normal corneal transparency at the age of 12 months"* (PMID 12665512), so humans and mice differ here.
   - **Branch c:** rarely, ectasia or hydrops (PMID 17050286). No mechanism has been established.

- **Not applicable or no data:** immune, metabolic, epigenetic, omics, single-cell and CRISPR data are absent for CNA2.
- **Cell types:** CL:0002363 (keratocyte).
- **Cellular components:** GO:0031012 (extracellular matrix). GO:0005796 (Golgi lumen) applies to keratan sulfate addition; that is inferred, not verified for KERA.
- **Molecular function:** GO:0005201 (extracellular matrix structural constituent) is suggested; it was not checked against GOA.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0000964 (cornea), specifically UBERON:0001777 (substantia propria of cornea), and UBERON:0006761 (corneo-scleral junction), i.e. the limbus.
- **Secondary:** UBERON:0001766 (anterior chamber of eyeball); UBERON:0001769 (iris), affected occasionally; UBERON:0000970 (eye), as microphthalmia in one pedigree.
- **Body system:** eye only. No extraocular features were reported.
- **Laterality:** bilateral. This is implied by the congenital genetic etiology and the case descriptions. Ectasia was unilateral in one patient (PMID 17050286).

## 8. Temporal Development

- **Onset:** congenital, so it is present at birth.
- **Course:**
  - The corneal shape is stable, so the disease is chronic and lifelong.
  - Complications can appear in adulthood: angle-closure glaucoma at age 41 (PMID 25967529) and cataract in old age (PMID 41550454).
  - One 16-year-old developed ectasia and hydrops (PMID 17050286).
- **Critical period (my inference, not sourced):** early childhood. Correcting refractive error then prevents amblyopia, and baseline glaucoma screening can begin.
- **No natural-history cohort was found.**

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, with homozygous or compound heterozygous variants (PMID 10802664, 31059048).
  - Heterozygous carrier parents were unaffected (PMID 15370545 abstract summary).
  - Penetrance appears complete in biallelic individuals. This is inferred from family reports; no formal estimate exists.
  - The Saudi series reports a uniform phenotype across alleles: *"All 12 individuals had classic phenotypic features of recessive cornea plana"* (PMID 17011957).
  - Anticipation and mosaicism have not been reported.
- **Founder effects:**
  - Finland: Asn247Ser.
    - The locus was mapped by linkage disequilibrium using *"32 independent families"* (PMID 8825624).
    - Haplotype analysis found *"shared extended haplotypes between affected individuals from Finland and the United Kingdom"* (PMID 17679937).
  - Saudi Arabia: two alleles, each with *"a separate distinct common founder effect"* (PMID 17011957).
  - The condition is reported as *"more commonly found in Finnish, Saudi, and Czech families"* (PMID 37602180).
- **Prevalence, incidence, carrier frequency:** none retrieved. Orphanet could not be reached, and the Finnish genetics abstracts give no numbers.
- **Sex ratio:** no sex bias was reported. As an autosomal condition, none is expected.

## 10. Diagnostics

- **Clinical diagnosis:** slit-lamp examination plus keratometry or corneal topography.
  - The CNA2 range is roughly 23–40 D, inferred from the 29.9 ± 5.2 D distribution (PMID 8929947).
  - For CNA1, *"average corneal dioptric power less than 39 D"* (PMID 17558846).
- **Supporting tests:** refraction; axial length (short in PMID 15370545); anterior chamber depth and gonioscopy; intraocular pressure.
- **Genetic testing:**
  - **Single-gene testing:** KERA sequencing of all exons. The founder variant can be targeted in Finnish or Saudi probands.
  - **Exome sequencing:** used successfully in the Chinese family (PMID 31059048).
  - **CMA, karyotyping and repeat testing** are not indicated. This is my inference: no structural variants have been reported.
  - Molecular testing confirmed the diagnosis in an atypical ectasia case (PMID 17050286).
  - GTR panels were not checked.
- **Differential diagnosis:**
  - CNA1: dominant inheritance, milder, no KERA variant (PMID 8723718, 17558846).
  - Sclerocornea.
  - Microcornea.
  - Isolated microphthalmia.
  - Anterior segment dysgenesis (FOXC1/PITX2 were excluded in CNA1, PMID 17558846).
- **Screening:** no newborn or population screening exists. Cascade carrier testing is possible in founder populations.

## 11. Outcome / Prognosis

- **Survival:** life expectancy is unaffected. This is my inference; no mortality data exist.
- **Morbidity** comes from:
  - high hyperopia and astigmatism;
  - limbal or stromal haze;
  - risk of angle-closure glaucoma (PMID 25967529);
  - rare ectasia or hydrops (PMID 17050286).
- **Prognostic factors:** no data. Phenotype did not vary meaningfully by allele in the Saudi series (PMID 17011957).
- **QoL instruments:** none studied.

## 12. Treatment

There is no disease-modifying therapy and no clinical trial. A ClinicalTrials.gov search was not performed, but none is expected.

- **Refractive correction:** NCIT:C87148 (Glasses); NCIT:C50031 (Contact Lens).
  - *"They were managed by the correction of refractive errors through spectacles and detailed counseling"* (PMID 37602180).
- **Glaucoma management** (medical or surgical) when angle closure develops (PMID 25967529). The NCIT term NCIT:C220170 (Surgical Construction of Filtration Bleb) applies only if a trabeculectomy-type procedure is used. No NCIT iridotomy term was found.
- **Cataract surgery with toric intraocular lenses (IOLs)** is feasible, but biometry is difficult (PMID 41550454). No NCIT "cataract extraction" term was found.
- **Keratoplasty** for dense opacity: NCIT:C210959 (Corneal Transplantation). No CNA2-specific outcome data were retrieved.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Gene, cell and RNA therapy; pharmacogenomics:** none.

## 13. Prevention

- **Primary prevention:** carrier testing and genetic counseling in consanguineous or founder-population families. Prenatal or preimplantation testing is technically possible once both alleles are known. That is my inference; no CNA2-specific guideline was found.
- **Secondary prevention:** early childhood refraction to prevent amblyopia (inference).
- **Tertiary prevention:** lifelong glaucoma surveillance, given the shallow chambers and angle closure (PMID 15370545, 25967529). This is reasonable practice, not a guideline recommendation.
- **Vaccines and environmental measures:** not applicable.

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring KERA-related cornea plana in animals was found. OMIA was not searched, so this is a gap, not a negative finding.
- **Orthologs:** a mouse *Kera* ortholog exists (PMID 12665512). Its NCBI Gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

**Kera knockout mouse** (NCBITaxon:10090 (Mus musculus)); Liu et al., J Biol Chem 2003, PMID 12665512.
- **Phenotype:**
  - No keratocan protein in the cornea.
  - Thinner stroma.
  - Narrower cornea-iris angle.
  - Larger collagen fibril diameters and less organized packing.
- **X-ray scattering** showed increased interfibrillar spacing (Meek et al., Matrix Biol 2003, PMID 14667839).
- **How well it recapitulates human disease:**
  - It captures altered corneal shape and anterior-segment angle narrowing.
  - It does not reproduce stromal haze: *"Mice lacking keratocan have normal corneal transparency at the age of 12 months."*
  - Human refraction and curvature in diopters are not directly comparable.
- **Other models:** no zebrafish, iPSC or organoid models of CNA2 were found. The 2024–2025 iPSC-to-keratocyte differentiation papers (e.g., PMID 39613390, 40437144) are platforms, not disease models.
- **Not checked:** MGI and IMPC allele records.

---

### Key citations (primary literature unless noted)
- PMID 10802664: Pellegata et al., Nat Genet 2000. Gene discovery.
- PMID 7601455, 8825624, 8723718, 8929947: Tahvanainen et al., 1995–1996. Mapping and phenotype.
- PMID 11726611: Lehmann et al., IOVS 2001.
- PMID 15370545, 17011957, 17050286, 16234475: Khan et al., 2004–2006. Saudi series.
- PMID 17679937: Liskova et al., Mol Vis 2007.
- PMID 17558846: Aldave et al., Ophthalmic Genet 2007. CNA1 is not KERA.
- PMID 26099342: Roos et al., BMC Med Genet 2015.
- PMID 25967529: Kumari et al., J Glaucoma 2016.
- PMID 28677912: Dudakova et al., Acta Ophthalmol 2018.
- PMID 31059048: Huang et al., Mol Med Rep 2019.
- PMID 37602180: Khan TA et al., Oman J Ophthalmol 2023. Case series and review.
- PMID 41550454: Abdalla Elsayed & MacLaren, AJO Case Rep 2026.
- Model organism: PMID 12665512 (Liu 2003); PMID 14667839 (Meek 2003).
- Structured databases: MONDO (OLS4), HGNC REST, UniProt O60938.

### Web sources consulted
- [Case report BMC Med Genet (PMC4630934)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4630934/)
- [Huang 2019 (PMC6522816)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6522816)
- [KEGG H01029](https://www.kegg.jp/entry/H01029)
- [Arizona Hereditary Ocular Diseases: Cornea Plana](https://disorders.eyes.arizona.edu/disorders/cornea-plana)
- [EyeWiki Cornea Plana](https://eyewiki.aao.org/Cornea_Plana)
- [Recessive cornea plana in Saudi Arabia (mirror)](https://api-pubmed-ncbi.laibokeji.com/17011957)
- [Oxford ORA record](https://ora.ox.ac.uk/objects/uuid:4f3d1331-ec23-4ccb-812d-7c79a7df01db)
- [NORD cornea plana](https://rarediseases.org/mondo-disease/cornea-plana/)
- [PhenoDis congenital cornea plana](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5815)
- [Liu 2003 (Springer-related listing)](https://link.springer.com/article/10.1023/A:1025396316169)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 21 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 7 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:14667839` (2 mentions)
- `EXT_ID:8723718` (2 mentions)
- `EXT_ID:8929947` (2 mentions)
- `EXT_ID:8825624` (2 mentions)
- `EXT_ID:37602180` (2 mentions)
- `OMIM:217300` (1 mention)
- `Orphanet:53691` (1 mention)

40 of 48 terms resolved to a current term; the rest could not be looked up either way.
