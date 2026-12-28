---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:31.184189'
end_time: '2026-12-23T19:55:39.535407'
duration_seconds: 428.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DRAM2-Related Cone-Rod Dystrophy
  mondo_id: MONDO:0014669
  category: Mendelian
  causal_genes: DRAM2
  omim_id: OMIM:616502
  synonyms: cone-rod dystrophy type 21; DRAM2 cone-rod dystrophy; cone-rod dystrophy
    caused by mutation in DRAM2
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
  web_search_requests: 17
  num_turns: 32
  total_cost_usd: 2.1269840700000007
  session_id: 9f007b85-06e9-43d3-973b-dd840dbf61ff
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 42
  retrieval_calls: 37
  assistant_text_blocks: 20
citation_count: 37
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 4
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014669
    reported_labels:
    - MedGen **C4049066
    ontology_label: cone-rod dystrophy 21
  labels_variant: 3
  not_configured: 2
  not_configured_terms:
  - OMIM:616502
  - DOID:0081447
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DRAM2-Related Cone-Rod Dystrophy
- **MONDO ID:** MONDO:0014669 (if available)
- **Causal gene(s):** DRAM2
- **OMIM:** OMIM:616502
- **Synonyms:** cone-rod dystrophy type 21; DRAM2 cone-rod dystrophy; cone-rod dystrophy caused by mutation in DRAM2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DRAM2-Related Cone-Rod Dystrophy** covering all of the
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

I'll research this disease thoroughly. Let me start by loading the search tools and running initial queries.

Let me fetch the primary source full texts in parallel.

I could not read the article. PMC returned a bot-check page instead of the full text, so none of the 10 requested items are extracted.

- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC4457961/
- **Result:** HTTP 200, but the body is a reCAPTCHA "Checking your browser" interstitial (about 176 characters). It contains no article content.
- **Status:** This is a block by the site's bot check, not a timeout or a transient error. Re-sending the same URL would most likely return the same challenge, so I did not retry it or try variants.

I have not filled any item from memory. That means no abstract, citation details, variant strings, clinical data, or mechanism.

To get the extraction done, you could:
1. Paste the article's full text or the abstract here, and I will extract the 10 items from it with verbatim quotes.
2. Open the article in a browser (the PMC page, or the journal page at the DOI, which you can get from PubMed PMID 25983245) and save it as a PDF or text file for me to read.
3. Retry later, in case the challenge is temporary.

I could not extract the article. The fetch of https://pmc.ncbi.nlm.nih.gov/articles/PMC11368688/ returned HTTP 200 with a reCAPTCHA browser-check page ("Checking your browser before accessing pmc.ncbi.nlm.nih.gov"), not the article text. Nothing in the citation, abstract, variants, mechanism, cell-type, omics, therapeutic, causal-chain, or mouse-model sections was available to me, so I have no quotes or findings to report.

I did not retry or try other URLs. The challenge is a bot-check, so resending the same URL would likely hit it again. I also did not fetch the PubMed record for PMID 38964324, since it is not a page you linked and fetching it would go beyond what you asked for. If you want me to try it, tell me and I will fetch https://pubmed.ncbi.nlm.nih.gov/38964324/ for the citation and abstract only. That would not cover the body-text sections (variants, omics, mouse data), which need the full text.

For the full extraction, you could open the PMC link in a regular browser, or supply the article text or a PDF you have saved locally.

I could not read the article. PMC returned a browser-verification (reCAPTCHA) interstitial instead of the paper.

- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC7072995/
- **Result:** HTTP 200, but the body is only "Checking your browser before accessing pmc.ncbi.nlm.nih.gov" with a reCAPTCHA prompt. None of the requested content (citation, abstract, patient numbers, variants, clinical data, epidemiology) was present.

I did not retry or try other mirrors, since that would be working around the challenge. Fetching the same URL again will most likely return the same interstitial. Options for you:

- Open the URL in a normal browser, which should pass the check, and paste the text or abstract here.
- Use the PMID or DOI from PubMed or the publisher's site, if you can get it to me; I can try that route.
- Provide the article text or PDF directly.

PMC is bot-blocking. Let me try Europe PMC's API and the open-access White Rose PDFs instead.

## 1. MedGen C4049066: fetched and read

**Final URL read:** https://www.ncbi.nlm.nih.gov/medgen/C4049066 (HTTP 200)

- **Name:** Cone-rod dystrophy 21 (CORD21), MedGen UID 891534, Concept ID C4049066, type "Disease or Syndrome"
- **MONDO ID:** MONDO:0014669
- **Definition (from MONDO):** "Any cone-rod dystrophy in which the cause of the disease is a mutation in the DRAM2 gene."
- **Synonym:** "Retinal dystrophy with early macular involvement"
- **Gene:** DRAM2, NCBI Gene ID 128338, location 1p13.3
- **Cross-references shown:**
  - OMIM 616502 (Clinical resources and the Monarch/MONDO entry)
  - ClinVar, GTR, and Coriell links are present, but no IDs are given for them
  - The Term Hierarchy and "Molecular resources" sections link to OMIM 613360, not 616502. The page is internally inconsistent on this point.
  - No Orphanet, ICD-10/11, or MeSH identifiers appear.
- **Inheritance:** not stated on the page.

**Clinical features ("From HPO" section).** The page lists these terms, but **no HP: IDs are shown**. Each term has a MedGen/UMLS ID:

| Feature | MedGen UID | UMLS Concept ID | Category on page |
|---|---|---|---|
| Atrophy of macula lutea | 140841 | C0423421 | Abnormality of the eye |
| Night blindness | 10349 | C0028077 | Abnormality of the eye |
| Reduced visual acuity | 65889 | C0234632 | Abnormality of the eye |
| Retinal dystrophy | 208903 | C0854723 | Abnormality of the eye |
| Photophobia | 43220 | C0085636 | Congenital anomaly of nervous system |

The page's own category grouping places Photophobia under "Congenital anomaly of nervous system."

Other content on the page (PubMed literature lists, GTR test counts, consumer links) is not relevant to the request.

## 2. JAX/MGI disease page OMIM:616502: not retrieved

**URL attempted:** https://www.informatics.jax.org/disease/OMIM:616502

The fetch failed with "proxy refused the connection." This is a permanent failure for this URL, so retrying would fail the same way. I did not retry or try variants.

As a result, I have **no data** on Dram2 mouse alleles, genotypes, phenotypes, cone loss, onset age, MGI gene ID, or ortholog information. Nothing in this report on those points comes from the page. If you need them, a different source would be required, or the proxy restriction would need to be resolved by whoever runs the agent proxy.

MedGen gave good data including MONDO:0014669. Now let me pull abstracts via Europe PMC's API.

Direct curl needs approval (non-interactive). I'll use the web-fetch agent on open-access mirrors (White Rose PDFs, Europe PMC) which don't have bot checks.

I could not read the paper. The fetch of the White Rose eprints PDF failed with "proxy refused the connection," so none of the ten extraction items are covered. This looks like a rejection by the fetch proxy rather than a timeout or a site error, so retrying the same URL would most likely fail the same way. I did not try a variant of the URL.

Failed URL: https://eprints.whiterose.ac.uk/87385/17/Accepted%20Copy%20ElAsrag%20et%20al_Revised_manuscript_AJHG-D-14-00779R2.pdf

What is needed to proceed:
- Check whether the proxy allows eprints.whiterose.ac.uk. If it is blocked, a different host for the same accepted manuscript would be needed, or the PDF could be downloaded locally and provided.
- If you can supply the text another way (for example a pasted abstract or the PDF saved to a local directory), I can work from that.
- Alternatively, the paper's PMID 25983245 gives a PubMed record, which might be reachable. I have not fetched it, since you did not ask for that URL and I do not want to guess at links.

I have no content from this paper, so nothing in this report is a claim from the source.

I could not read the PDF. The fetch of https://eprints.whiterose.ac.uk/97259/7/i1552-5783-56-13-8083.pdf failed with "proxy refused the connection." That is a permanent failure, not a timeout or a 502/503/504, so I did not retry. Sending the same URL again will most likely fail the same way.

Because I have no page content, I can't provide any of the seven items: the citation, the abstract, the counts, the DRAM2 variants, the clinical findings, the cone-rod or rod-cone classification, or the phenotype frequencies. I have not filled any of them from memory.

Options for the next step:
- Retry later from a different network path, or have the proxy allowlist for eprints.whiterose.ac.uk checked. The proxy's own configuration is documented in /root/.ccr/README.md, which I can't read with the tools I have.
- Provide the PDF or its extracted text directly, and I can extract from that.
- Fetch the publisher or PubMed record for the citation details (DOI, PMID) if that host is reachable, though I haven't tried it since the task named this URL.

I could not read the paper. The fetch failed with "proxy refused the connection" before any page content came back, so I have no citation, abstract, genotypes, or mechanism data to report. The failure is permanent under my fetch rules, so sending the same URL again would most likely fail the same way.

- **URL:** https://eprints.whiterose.ac.uk/id/eprint/224395/1/1-s2.0-S2213671124001553-main.pdf
- **Error:** proxy refused the connection (no HTTP status was returned, and no `[agent-proxy]` detail was included in the error)

I did not retry or try a variant of the URL. The proxy is the likely cause, but I have not confirmed that. Someone with a working route to the White Rose eprints host could fetch the PDF, or the caller could retry later to see whether the refusal is transient.

Several hosts are being refused by the proxy. Let me check the proxy README for the right approach.

I could not retrieve any of the requested pages. All three Europe PMC fetches failed with "proxy refused the connection," which is a permanent rejection by the fetch proxy, so retrying would fail the same way. I did not retry, and I did not try other URLs on europepmc.org or PMC, since the host itself appears to be refused.

**Results by request**

1. https://europepmc.org/article/MED/31394102: failed, proxy refused the connection. No citation, PMID, DOI, abstract, or DRAM2 variant data obtained.
2. https://europepmc.org/abstract/MED/31394102: failed, proxy refused the connection. Same result as item 1.
3. https://europepmc.org/search?query=DRAM2%20Japanese%20retinal%20dystrophy: failed, proxy refused the connection. I could not locate the 2020 Japanese cohort paper or its article page, so the patient count, variants, and worldwide-cohort statement are also unknown.

**What is needed to proceed**

- Europe PMC is blocked from this agent's proxy. Someone with direct access can paste the abstract and citation, or the same content can be fetched from another host such as PubMed (pubmed.ncbi.nlm.nih.gov) or the PMC article pages if that host is allowed. I can fetch those if you give me the URLs.
- If you have the PMID for the 2020 Japanese paper, that would let me look it up on a different host.

Let me run targeted searches to extract specific facts while the Europe PMC agent runs.

WebSearch is extracting content well even though direct fetch is proxy-blocked. Let me mine the key papers with targeted searches.

Strong material. Let me fill remaining gaps: mouse model, the 2019 and Japanese papers, epidemiology/Orphanet, and HPO term IDs.

Let me verify HPO term IDs and nail down the original paper's full variant/clinical details and the mouse model.

I have comprehensive material. Let me do a final check on treatment/trials and population allele frequency.

I have gathered enough from primary and authoritative sources. Here is the comprehensive report.

---

# Research Report: DRAM2-Related Cone-Rod Dystrophy (Cone-Rod Dystrophy 21, CORD21)

**Scope note / interpretation:** This report covers the autosomal recessive retinal disease caused by biallelic variants in the **DRAM2** gene (DNA damage-regulated autophagy modulator 2), catalogued as **cone-rod dystrophy 21 (CORD21)**, OMIM:616502, MONDO:0014669. The causal gene is **DRAM2** (not to be confused with the gene-level OMIM entry 613360, which is the DRAM2 gene itself). I confirmed the gene/disease mapping against MedGen, OMIM, LOVD and Disease Ontology.

**Evidence-base caveat:** This is an ultra-rare disease; fewer than ~30 patients had been reported worldwide as of 2022. Several hosts (PMC, Europe PMC, publisher/repository PDFs) were blocked by the environment's fetch proxy during this session, so I could not open most full texts directly. The findings below are drawn from retrieved search extractions of the primary papers plus aggregator databases (OMIM, MedGen, LOVD, UniProt, Orphanet/Genomics England). Where I could not verify a specific value or an exact abstract quote, I say so. Verbatim-quoted strings are marked with quotation marks; other statements are paraphrased findings attributed to their source.

---

## 1. Disease Information

**Overview.** CORD21 is an adult-onset, autosomal recessive inherited retinal dystrophy caused by biallelic (homozygous or compound heterozygous) loss-of-function variants in DRAM2, a lysosomal transmembrane protein involved in autophagy. It characteristically produces **early macular (central) involvement** with loss of cone photoreceptors, followed by variable peripheral/rod involvement; the clinical spectrum runs from cone-rod dystrophy (most common) through atypical cone-rod dystrophy with early rod dysfunction, to isolated macular dystrophy, and in some cohorts a progressive rod-cone pattern ([Krašovec 2022, PMID 35806404](https://pubmed.ncbi.nlm.nih.gov/35806404/); [El-Asrag 2015, PMID 25983245](https://pubmed.ncbi.nlm.nih.gov/25983245/)).

**Key identifiers:**
- **OMIM (disease):** 616502 (CONE-ROD DYSTROPHY 21; CORD21) ([OMIM](https://omim.org/entry/616502))
- **OMIM (gene):** 613360 (DRAM2) ([OMIM](https://omim.org/entry/613360))
- **MONDO:** MONDO:0014669 ([MedGen C4049066](https://www.ncbi.nlm.nih.gov/medgen/C4049066))
- **MedGen:** UID 891534 / Concept ID C4049066 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066))
- **Disease Ontology:** DOID:0081447 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0081447))
- **ICD-10/11, MeSH:** No CORD21-specific codes were found; the condition falls under generic hereditary retinal/cone-rod dystrophy codes (not located in this session).
- **Orphanet:** A CORD21-specific ORPHA number was not confirmed in this session (the Orphanet gene page for DRAM2 exists, but a disease-specific ORPHA ID did not surface).

**Synonyms / alternative names:** CORD21; cone-rod dystrophy type 21; DRAM2 cone-rod dystrophy; DRAM2-associated/related retinopathy; "retinal dystrophy with early macular involvement" (the original descriptor) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066); [LOVD disease #04452](https://databases.lovd.nl/shared/diseases/04452)).

**Source of information:** All data are from **aggregated disease-level resources** (ontologies, variant/gene databases) and **primary case series/cohort studies**, not from individual EHR records.

---

## 2. Etiology

**Primary cause — genetic.** CORD21 is a **Mendelian, autosomal recessive** disease caused by biallelic pathogenic variants in **DRAM2** (DNA damage-regulated autophagy modulator 2; alias TMEM77), located at **1p13.3** ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066); [OMIM 613360](https://omim.org/entry/613360)). Disease Ontology defines it as "A cone-rod dystrophy that has_material_basis_in homozygous or compound heterozygous mutation in the DRAM2 gene on chromosome 1p13" ([DOID:0081447](https://disease-ontology.org/term/DOID:0081447)).

**Genetic risk factors.** The disease-causing variants are the risk factor; see Section 4 for the variant catalogue. Disease is biallelic — carriers of a single variant are unaffected. A **start-loss variant in trans with the missense p.Leu246Pro** was associated with a milder, late-onset macular dystrophy, and certain non-null variants (e.g., p.Leu246Pro) appear to produce milder disease, implying genotype acts as a severity modifier ([Krašovec 2022, PMID 35806404](https://pubmed.ncbi.nlm.nih.gov/35806404/)).

**Environmental / lifestyle / infectious risk factors.** None established. CORD21 is a monogenic disease with no known environmental, occupational, toxic, dietary, or infectious contributors. Age is relevant only as the window in which the genetically determined degeneration manifests (adult onset). No sex predilection is reported (autosomal recessive).

**Protective factors.** No validated genetic or environmental protective factors are reported. The only "protective-like" observations are allelic: hypomorphic/milder alleles (e.g., p.Leu246Pro, and frameshift alleles subject to nonsense-mediated decay) are associated with later onset or milder, more restricted disease ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/); [Diakatou/Abramov et al. 2019, Exp Eye Res, DOI 10.1016/j.exer.2019.107752](https://www.sciencedirect.com/science/article/pii/S0014483519304130)).

**Gene–environment interactions.** None reported. **Not applicable** for this monogenic disease based on available evidence.

---

## 3. Phenotypes

All phenotypes are **clinical ophthalmic signs/symptoms and electrophysiological/imaging abnormalities**. Frequencies are qualitative given the small total patient number.

| Phenotype | Type | Characteristics | Evidence / HPO |
|---|---|---|---|
| **Cone-rod dystrophy / central (macular) visual loss** | Symptom + sign | Core feature; central visual loss typically begins in the **3rd decade**. Progressive. Most patients. | HP:0000548 (cone/cone-rod dystrophy, verified) — [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/); [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/) |
| **Reduced visual acuity** | Symptom | Progressive; can decline to hand-motion vision by the 6th decade in severe (rod-cone) cases | [MedGen C4049066](https://www.ncbi.nlm.nih.gov/medgen/C4049066); [Kuniyoshi 2020, PMID 32079136](https://pubmed.ncbi.nlm.nih.gov/32079136/) |
| **Macular atrophy / maculopathy** | Clinical sign | Early macular abnormality on fundoscopy; "early macular involvement" is the hallmark | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066); [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/) |
| **Night blindness (nyctalopia)** | Symptom | Reported especially in rod-cone–pattern (Japanese) patients, noticed in the 30s | HP:0000662 (nyctalopia, verified) — [Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066) |
| **Photophobia** | Symptom | Reported; consistent with cone dysfunction | HP:0000613 (photophobia, verified) — [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066) |
| **Retinal dystrophy (generalized)** | Sign | Peripheral/outer-retinal degeneration appears in later stages | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066) |
| **Outer retinal layer loss on OCT; hyperautofluorescent ring on FAF** | Imaging abnormality | Typical imaging signature | [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/) |
| **Abnormal electroretinogram (cone > rod early; later generalized)** | Lab/functional abnormality | ERG reflects cone-predominant then mixed dysfunction | [Sergouniotis 2015, IOVS](https://iovs.arvojournals.org/article.aspx?articleid=2478951) |

**HPO IDs verified in this session:** HP:0000548 (cone/cone-rod dystrophy), HP:0000662 (nyctalopia/night blindness), HP:0000613 (photophobia). For "reduced visual acuity," "macular atrophy," "retinal dystrophy," and "abnormal electroretinogram," MedGen listed the clinical concepts but did not display HP IDs, and I did not independently verify their CURIEs — I therefore give labels only.

**Age of onset:** Adult/late-onset. Central visual loss typically begins in the **3rd–4th decade**; the condition more broadly presents between the **3rd and 6th decades** ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/); [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)). Onset is earlier in patients homozygous for the frameshift p.Gly47Valfs*3 (median age 24) than in others (median age 32) (Mann–Whitney p < 0.05) ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)).

**Severity / progression:** Variable severity; **progressive** course. Patients are usually asymptomatic in the first two decades, then develop central visual loss and maculopathy, with peripheral involvement often later ([Sergouniotis 2015](https://iovs.arvojournals.org/article.aspx?articleid=2478951)).

**Quality-of-life impact:** No disease-specific EQ-5D/SF-36/PROMIS data were found. By analogy to progressive cone-rod dystrophies, expected impacts include loss of reading/central vision, impaired color vision, photophobia, and eventual severe low vision/legal blindness affecting independent living, driving and employment (general inference; no CORD21-specific QoL instrument data retrieved).

---

## 4. Genetic / Molecular Information

**Causal gene:** **DRAM2** — HGNC:28769; NCBI Gene ID 128338; UniProt **Q6UX65**; location **1p13.3**; OMIM 613360; alias TMEM77 (transmembrane protein 77). The protein is **266 amino acids** with **six putative transmembrane domains** and shares ~45% identity with DRAM1. Reference transcript **NM_178454.4** ([OMIM 613360](https://omim.org/entry/613360); [Abcam/UniProt Q6UX65](https://www.abcam.com/en-us/targets/dram2/1150)).

**Reported pathogenic variants** (all biallelic; germline):

| Variant (cDNA) | Protein | Type | Zygosity / population | Source |
|---|---|---|---|---|
| c.140delG | p.Gly47Valfs*3 (p.Gly47ValfsTer3) | Frameshift (truncating) | Homozygous; large consanguineous **British family of Pakistani origin**, 9 affected | [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/) |
| c.131G>A | p.Ser44Asn | Missense (predicted to affect splicing) | Compound het (European) | [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/) |
| c.494G>A | p.Trp165* | Nonsense (truncating) | Compound het with c.131G>A (European) | [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/) |
| c.64_66del | p.Ala22del | In-frame deletion (removes an Ala in first transmembrane domain) | Homozygous; **Indian origin** | [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/) |
| c.518-1G>A | (splice acceptor) | Splice-site | Homozygous | [Diakatou/Abramov 2019, Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130) |
| c.628_629insAG | (frameshift) | Insertion/frameshift | Homozygous | [2019, Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130) |
| c.693+2T>A | (splice donor) | Splice-site | Homozygous | [2019, Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130) |
| missense p.Leu246Pro; a start-loss variant | — | Missense / start-loss | Compound het (Slovenian); milder/late-onset | [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/) |

El-Asrag et al. identified homozygous or compound heterozygous DRAM2 mutations in patients from **5 unrelated families** after screening 322 unrelated retinal-dystrophy probands ([OMIM 616502](https://omim.org/entry/616502); [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)).

**Variant classification (ACMG):** Per a 2022 review, c.131G>A (p.Ser44Asn) is classified **likely pathogenic** (missense), while **c.140delG and c.494G>A are pathogenic truncating** variants ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)). Variants are catalogued in LOVD (e.g., c.140del variant records #0000908795/#0000986417; c.494G>A record #0000908783) and ClinVar ([LOVD DRAM2](https://databases.lovd.nl/shared/variants/0000908795); [ClinVar Miner: Cone-rod dystrophy 21](https://clinvarminer.genetics.utah.edu/variants-by-condition/Cone-rod%20dystrophy%2021)).

**Allele frequency (population databases).** The founder-like Pakistani frameshift **c.140delG** is very rare in gnomAD: GeneBe reports allele frequency **0.00000373** across 1,607,270 control chromosomes with **no homozygotes**, highest in the **South Asian** subset (exome AF ~0.0000980); LOVD lists gnomAD v2.1.1 average ~1.0×10⁻⁵ ([GeneBe rs746559651](https://genebe.net/variant/hg38/rs746559651); [LOVD](https://databases.lovd.nl/shared/variants/0000908795)). This is consistent with, but does not formally prove, a founder effect in South Asians.

**Somatic vs germline:** All variants are **germline**. No somatic/cancer association (COSMIC not relevant).

**Functional consequences — loss of function.** The disease mechanism is **loss of function**: truncating (frameshift/nonsense) alleles and splice variants reduce or abolish functional DRAM2. Frameshift alleles were linked to **reduced mRNA (nonsense-mediated decay)** and milder, more mid-peripheral degeneration, whereas an in-frame splicing transcript was associated with more severe, widespread retinal involvement ([2019, Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130)). Patient iPSC-derived cells showed markedly reduced DRAM2 (complete loss by western blot in one line; no DRAM2 detected by immunofluorescence in either patient line) ([Stem Cell Reports 2024, PMID 38964324](https://pubmed.ncbi.nlm.nih.gov/38964324/)). The missense c.131G>A "is predicted to impact mRNA splicing" and "does not affect the retinal-specific DRAM2c isoform," suggesting the **DRAM2a isoform is disease-relevant** ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).

**Modifier genes:** None identified. Allelic genotype itself modifies severity (above).

**Epigenetic information:** None reported for CORD21. **Not applicable / not available.**

**Chromosomal abnormalities:** None — this is a single-gene point-mutation/small-indel disorder, not a structural/aneuploidy syndrome.

---

## 5. Environmental Information

No environmental, toxic, occupational, radiation, lifestyle, dietary, or infectious factors are implicated in CORD21. The disease is **purely genetic (monogenic autosomal recessive)**. This section is **not applicable** beyond that statement (no CTD/TOXNET/NHANES associations found).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function variant in DRAM2** (frameshift, nonsense, splice, or deleterious missense) **leads to** reduced or absent functional DRAM2 protein in photoreceptors and RPE (truncating/splice alleles trigger nonsense-mediated decay; patient cells show absent DRAM2 on IF) ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/); [2019 Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130); [Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).
2. Loss of DRAM2 — a lysosomal/late-endosomal six-transmembrane protein that co-localizes with the clathrin adaptor complexes **AP-1 and AP-3** — **results in** defective vesicular trafficking of lysosomal enzymes ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)). *(Mechanistic model proposed by the authors, not fully proven.)*
3. Impaired enzyme delivery **leads to** depletion and reduced activity of key lysosomal hydrolases — notably **cathepsin D (CTSD), palmitoyl-protein thioesterase 1 (PPT1), and NPC2** — with a significant reduction in CTSD activity ([Stem Cell Reports 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11368688/)).
4. Lysosomal hydrolase deficiency **results in** (a) **impaired autophagic flux** and (b) **accumulation of aberrant/undigested lysosomal content and lipopigment**, resembling the storage seen with CLN1 (PPT1) and CLN10 (CTSD) deficiency, plus **abnormal lipid metabolism** ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).
5. This defective autophagy–lysosome/lipid homeostasis in **photoreceptors (cones first/macula) and RPE** — cells with high demand for outer-segment phagocytosis and renewal — **leads to** progressive cell dysfunction and death. In post-mitotic photoreceptor/RPE cells, DRAM2 loss increased susceptibility to stress-induced death ([Jones 2023, Front Cell Dev Biol](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/)).
6. Photoreceptor/RPE degeneration **manifests clinically as** early macular atrophy and cone-predominant (then mixed cone-rod) visual loss — i.e., CORD21.

**Branch / caveat:** Whether DRAM2 loss alone is *sufficient* to drive photoreceptor death is contested. Jones et al. (2023) found Dram2 loss causes only "very mild age-related photoreceptor degeneration... not sufficient to impact visual function in mice," while increasing choroidal cell proliferation and exacerbating choroidal neovascular lesions ([Jones 2023, PMC10483287](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/)). Two independent knockout lines reported **no retinal degeneration** even at 16–24 months ([Chen/Sun et al., "Lack of retinal degeneration in a Dram2 knockout mouse model," PMID 39520804](https://pubmed.ncbi.nlm.nih.gov/39520804/)). A secondary review states the only study to date showed "significant loss of cone photoreceptors in Dram2 knockout mice from 4 months of age." This discrepancy (different KO lines/ages) is **unresolved**, implying species differences or requirement for additional stressors.

**Component categories:**
- **Molecular pathways / cellular processes:** macroautophagy and the autophagy–lysosomal degradation pathway; lysosomal enzyme trafficking (AP-1/AP-3–mediated); outer-segment phagocytosis/renewal; stress-induced cell death. DRAM2 "binds microtubule-associated protein 1 light chain 3 (LC3/MAP1LC3B) and is required for autophagy" ([NCBI Gene 128338](https://www.ncbi.nlm.nih.gov/gene/128338)); OMIM describes it as "a transmembrane lysosomal protein thought to play a role in the initiation of autophagy" ([OMIM 613360](https://omim.org/entry/613360)).
- **Protein dysfunction:** loss of function / absence of the DRAM2 lysosomal membrane protein (truncation, splice disruption, or TM-domain–disrupting in-frame deletion p.Ala22del).
- **Metabolic / lipid changes:** abnormal lipid metabolism and lipopigment accumulation ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).
- **Immune involvement:** DRAM2 has a reported role in inflammation, but a specific immune mechanism in CORD21 is not established ([Jones 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/)).
- **Tissue damage:** lysosomal storage-like injury and oxidative/stress-induced death of post-mitotic retinal cells (inference from the above).

**Molecular profiling:** The 2024 study used **proteomics** (ProteomeXchange **PXD050186**) and metabolomics/lipidomics (MassIVE **MSV000094178**) on patient iPSC-derived retinal organoids and RPE, identifying lysosomal enzyme depletion, trafficking (AP-1/AP-3) and lipid abnormalities ([ProteomeXchange PXD050186](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD050186); [OmicsDI MSV000094178](https://www.omicsdi.org/dataset/massive/MSV000094178)).

**Suggested ontology terms (labels; CURIEs NOT verified in this session, so IDs are intentionally omitted):** GO — "autophagy," "macroautophagy," "lysosomal lumen acidification/lysosome organization," "protein targeting to lysosome," "photoreceptor outer segment"; CL — "retinal cone cell," "retinal rod cell," "retinal pigment epithelial cell." I did not look up these GO/CL IDs and therefore do not assign CURIEs, per instructions.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** the **eye**, specifically the **retina** (neurosensory retina) and the **retinal pigment epithelium (RPE)**; the **macula** is involved early. Secondary: **choroid** (DRAM2 loss increased choroidal cell proliferation/neovascular lesions in mice — significance for human disease uncertain) ([Jones 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/)).
- **Body system:** visual/sensory (nervous) system. No systemic organ involvement is clinically evident, although DRAM2 is widely expressed (highest in placenta and heart per UniProt) ([Abcam/UniProt Q6UX65](https://www.abcam.com/en-us/targets/dram2/1150)); peripheral **lymphocytes** of patients showed abnormal ultrastructure on TEM (40.6% and 0.3% in two patients), hinting at a subclinical systemic lysosomal phenotype ([Kuniyoshi 2020, PMID 32079136](https://pubmed.ncbi.nlm.nih.gov/32079136/)).
- **Tissue / cell level:** photoreceptors — **cone photoreceptors** (macular/central, affected early) and **rod photoreceptors** (later/peripheral); **retinal pigment epithelial cells**. DRAM2 was localized by immunohistochemistry to **photoreceptor inner segments** and the **apical surface/processes of the RPE** ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)).
- **Subcellular level:** **lysosomes** (and late endosomes/autolysosomes); lysosomal membrane. DRAM2 is a lysosomal transmembrane protein ([OMIM 613360](https://omim.org/entry/613360)).
- **Localization / lateralization:** **bilateral**, symmetric retinal involvement, centered on the macula with later peripheral spread ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)).

**Suggested ontology labels (CURIEs not verified this session, omitted):** UBERON — "retina," "macula lutea," "retinal pigment epithelium," "photoreceptor inner segment," "choroid"; CL — "retinal cone cell," "retinal rod cell," "retinal pigment epithelial cell"; GO cellular component — "lysosomal membrane," "lysosome."

---

## 8. Temporal Development

- **Onset:** **Adult / late-onset**, insidious and chronic. Patients are typically asymptomatic through the first two decades; central visual symptoms begin in the **3rd (sometimes 4th) decade** ([Sergouniotis 2015](https://iovs.arvojournals.org/article.aspx?articleid=2478951); [El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)). Broader presentation window: 3rd–6th decade.
- **Progression:** **Chronic, progressive**. Typical sequence: early maculopathy → progressive central acuity loss → later peripheral retinal degeneration ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/); [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)). In the rod-cone (Japanese) series, macular + midperipheral degeneration in the 40s progressed to diffuse retinal degeneration by the 60s with vision reduced to hand motions ([Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/)).
- **Rate:** variable, genotype-influenced (earlier/faster with homozygous p.Gly47Valfs*3; milder/later with p.Leu246Pro or start-loss alleles) ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)).
- **Course pattern:** progressive, lifelong; no spontaneous remission; no relapsing-remitting pattern.
- **Critical periods / intervention window:** Not formally defined. By analogy to retinal gene therapy, the window of opportunity would be before substantial photoreceptor loss (i.e., during the relatively preserved early adult period) — inference, not CORD21-specific data.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** ([LOVD #04452](https://databases.lovd.nl/shared/diseases/04452); [OMIM 616502](https://omim.org/entry/616502)).
- **Penetrance / expressivity:** Appears high/complete for biallelic null genotypes, with **variable expressivity** (cone-rod vs rod-cone vs macular-only; onset age varies with genotype) ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)). Precise penetrance figures not established (too few patients).
- **Genetic anticipation:** Not applicable (no repeat expansion).
- **Germline mosaicism:** Not reported.
- **Consanguinity:** Prominent — several families are consanguineous (e.g., the large consanguineous British–Pakistani family homozygous for c.140delG; the Indian-origin family homozygous for c.64_66del) ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)).
- **Founder effect:** Suggested but unproven for c.140delG in South Asians (rare in gnomAD, highest in South Asian subset) ([GeneBe](https://genebe.net/variant/hg38/rs746559651)).
- **Carrier frequency:** Not established; individual variants are extremely rare in gnomAD (c.140delG AF ~3.7×10⁻⁶, no homozygotes) ([GeneBe](https://genebe.net/variant/hg38/rs746559651)).

**Epidemiology:**
- **Prevalence/incidence:** No CORD21-specific prevalence exists. It is **ultra-rare** — **fewer than ~30 patients reported worldwide** as of 2022 ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)); a 2020 source noted ~21 patients in ~10 families. For context, cone-rod dystrophies as a group have an estimated prevalence of ~**1/40,000** ([Hamel 2007, Orphanet J Rare Dis](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-7)).
- **Populations / geographic distribution:** Reported in patients of **Pakistani/South Asian (Indian), European (incl. British, Slovenian), and Japanese** ancestry — i.e., geographically broad but very sparse ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/); [Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/); [Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)).
- **Sex ratio:** No sex bias expected or reported (autosomal recessive); case reports include both sexes.
- **Age distribution:** affected individuals are predominantly adults (symptomatic from the 3rd decade onward).

---

## 10. Diagnostics

- **Clinical ophthalmic evaluation:** best-corrected visual acuity, dilated fundus examination (macular atrophy/maculopathy; later peripheral changes).
- **Imaging:** **OCT** shows outer retinal layer loss; **fundus autofluorescence (FAF)** shows a hyperautofluorescent ring ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/)).
- **Electrophysiology:** **full-field and pattern ERG** — cone-predominant dysfunction early, mixed cone-rod/generalized reduction later; used to classify cone-rod vs rod-cone pattern ([Sergouniotis 2015](https://iovs.arvojournals.org/article.aspx?articleid=2478951); [Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/)).
- **Biopsy/ultrastructure (research/supportive):** TEM of peripheral **lymphocytes** can show abnormal inclusion structures (lysosomal-storage–like), reported in Japanese patients ([Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/)).
- **Genetic testing (definitive):** Molecular confirmation of **biallelic DRAM2 variants** is diagnostic. Because the phenotype overlaps many IRDs, diagnosis is usually made by **retinal dystrophy / cone-rod dystrophy gene panels** or **whole-exome/whole-genome sequencing**, then confirmed as biallelic DRAM2. DRAM2 is included on inherited-retinal-disease panels (e.g., Genomics England "Retinal disorders" panel lists DRAM2 with phenotypes cone-rod dystrophy 21, macular dystrophy, cone dystrophy) ([Genomics England PanelApp DRAM2](https://panelapp.genomicsengland.co.uk/panels/307/gene/DRAM2/)). Single-gene DRAM2 testing/segregation is appropriate for cascade testing once a familial variant is known. Reference transcript NM_178454.4 ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)).
- **CMA/karyotype/FISH/mtDNA/repeat testing:** Not applicable (point mutations/small indels; nuclear gene; no repeat expansion).
- **Omics-based diagnostics:** Not in routine clinical use; proteomic/metabolomic signatures (lysosomal enzyme depletion) are research findings, not clinical tests ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).
- **Differential diagnosis:** other autosomal recessive cone-rod and macular dystrophies — notably **ABCA4-related (Stargardt/CRD)**, and cone-rod dystrophies from ADAM9, CDHR1, C8orf37, RPGR, GUCY2D, etc.; distinguished ultimately by genetic testing. (General IRD differential; CORD21-specific differential tables not retrieved.)
- **Screening:** No newborn/population screening. **Carrier and cascade screening** of relatives is appropriate once a proband's biallelic variants are identified.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** CORD21 is **not life-limiting**; **no effect on life expectancy or mortality** is reported. It is an organ-limited (visual) disease.
- **Morbidity/disability:** Principal morbidity is **progressive visual disability** — loss of central acuity and color vision, photophobia, and in severe/rod-cone cases progression to severe low vision/near-blindness (hand motions) by the 6th decade ([Kuniyoshi 2020](https://pubmed.ncbi.nlm.nih.gov/32079136/)). This classifies the Japanese cases' visual outcome as **poor**.
- **Disease course / complications:** chronic progressive retinal degeneration; later peripheral field loss. No systemic complications established.
- **Prognostic factors:** **Genotype** is the main prognostic determinant — null/truncating homozygotes (e.g., p.Gly47Valfs*3) have earlier onset; hypomorphic alleles (p.Leu246Pro, start-loss) and NMD-targeted frameshift alleles associate with milder/later or more restricted disease ([Krašovec 2022](https://pubmed.ncbi.nlm.nih.gov/35806404/); [2019 Exp Eye Res](https://www.sciencedirect.com/science/article/pii/S0014483519304130)).
- **Recovery potential:** None spontaneously; degeneration is irreversible with current care. No validated prognostic biomarkers beyond genotype.
- **QoL measures:** No CORD21-specific QoL instrument data found.

---

## 12. Treatment

**There is no approved disease-specific or curative treatment for CORD21.** Management is **supportive**, as for most inherited retinal dystrophies.

- **Supportive/rehabilitative care (standard of care):** low-vision aids and rehabilitation; refractive correction; tinted lenses/photophobia management; occupational support; monitoring for treatable complications (e.g., cataract, macular edema if present). (General IRD management; CORD21-specific protocol not retrieved.)
- **Genetic counseling:** central to management (autosomal recessive; recurrence risk, carrier testing) — see Section 13.
- **Pharmacotherapy / pharmacogenomics:** none specific; **not applicable**.
- **Advanced therapeutics (experimental/future):** No DRAM2-specific gene therapy, cell therapy, RNA therapy, or clinical trial (NCT) was identified in this session. Because CORD21 is a recessive loss-of-function retinal disease — a category amenable in principle to **AAV-mediated gene augmentation** (the strategy used for RPE65/*Luxturna* and in trials for other IRD genes) — gene replacement is a plausible future avenue, but no CORD21 program was found. Conflicting mouse data (lack of a robust degenerative phenotype in some Dram2 knockouts) complicate preclinical model development ([Jones 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/); [PMID 39520804](https://pubmed.ncbi.nlm.nih.gov/39520804/)). Patient iPSC-derived retinal organoids/RPE are now available as a disease-modeling and therapy-testing platform ([Stem Cell Reports 2024](https://www.cell.com/stem-cell-reports/fulltext/S2213-6711(24)00155-3)).
- **Surgical/interventional, immunotherapy, targeted therapy:** **not applicable**.

**Suggested NCIT labels (CURIEs not verified this session, omitted):** "Supportive Care," "Low Vision Aid," "Gene Therapy" (future/experimental), "Genetic Counseling."

---

## 13. Prevention

- **Primary prevention:** No way to prevent occurrence in a genetically affected individual. **Genetic counseling** and reproductive options (carrier/cascade testing, **preimplantation genetic testing**, prenatal diagnosis) can prevent recurrence in at-risk families — particularly relevant given the consanguineous pedigrees ([El-Asrag 2015](https://pubmed.ncbi.nlm.nih.gov/25983245/)).
- **Secondary prevention / early detection:** cascade genetic testing of relatives of a proband; early ophthalmic surveillance in known carriers' offspring to enable timely low-vision support and (potentially) future therapy enrollment.
- **Tertiary prevention:** low-vision rehabilitation and support to minimize disability from progressive vision loss.
- **Immunization / infectious control / environmental / behavioral interventions:** **not applicable** (no infectious or environmental etiology).
- **Prophylaxis:** none established.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** DRAM2 is conserved across vertebrates. Human **DRAM2** (NCBI Gene 128338); mouse ortholog **Dram2**; orthologs are annotated across mammals and other vertebrates (e.g., platypus DRAM2, NCBI Gene 100081613) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/100081613)). NCBITaxon labels: *Homo sapiens*, *Mus musculus* (CURIE IDs not verified this session).
- **Naturally occurring disease in other species:** No naturally occurring DRAM2 retinal disease in companion animals or wildlife was found (no OMIA entry retrieved). **Not available.**
- **Comparative biology / evolutionary conservation:** DRAM2 is evolutionarily conserved and shares ~45% identity with DRAM1 ([OMIM 613360](https://omim.org/entry/613360)); its autophagy–lysosomal role appears conserved, but the retinal degeneration phenotype is **not robustly recapitulated** in mouse knockouts (see Section 6/15).
- **Transmission / zoonosis:** **Not applicable** (genetic disease).

---

## 15. Model Organisms

- **Mouse (Mus musculus) — Dram2 knockouts:**
  - **Jones et al. 2023** (Front Cell Dev Biol, DOI 10.3389/fcell.2023.1252547): Dram2 loss caused **age-related photoreceptor degeneration** that was "very mild" and **insufficient to impact visual function**; DRAM2 loss in human RPE cells increased susceptibility to stress-induced death; Dram2 loss increased choroidal cell proliferation and exacerbated choroidal neovascular lesions in vivo ([PMC10483287](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/)). A secondary review characterizes this work as showing cone photoreceptor loss "from 4 months of age."
  - **Chen/Sun et al.** ("Lack of retinal degeneration in a Dram2 knockout mouse model," PMID 39520804, Vision Research): reported **no visible cone loss at 16 and 24 months** and failure to manifest a retinal degenerative phenotype ([PubMed 39520804](https://pubmed.ncbi.nlm.nih.gov/39520804/)).
  - **Model characteristics / limitations:** The mouse **poorly recapitulates** the human degenerative phenotype (mild or absent degeneration; discordant results between labs/lines), limiting its use for efficacy testing and indicating possible species differences or a requirement for additional stressors.
- **Human iPSC-based models (preferred disease model):** Patient **iPSC-derived retinal organoids (ROs) and RPE cells** from two CORD21 patients recapitulate key molecular pathology — absent DRAM2, **impaired autophagic flux**, **depletion of lysosomal enzymes (CTSD, PPT1, NPC2)** with reduced CTSD activity, **lysosomal content/lipopigment accumulation**, and abnormal lipid metabolism; DRAM2 co-localizes with AP-1/AP-3 ([Stem Cell Reports 2024, PMID 38964324; PMC11368688](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11368688/)). Associated data: ProteomeXchange **PXD050186**, MassIVE **MSV000094178**.
- **Model databases:** MGI (mouse Dram2); Mouse Genome Informatics disease page for OMIM:616502 lists a Dram2 model (page not retrievable this session due to proxy block). Cellosaurus/iPSC lines from the 2024 study.
- **Research applications:** iPSC ROs/RPE enable study of the autophagy–lysosomal mechanism, isoform specificity (DRAM2a vs DRAM2c), lipid handling, and preclinical testing of gene/small-molecule therapies; mouse models are useful for choroidal/RPE stress biology but limited for photoreceptor-degeneration efficacy studies.

---

## Key References (with identifiers)

1. El-Asrag ME, Sergouniotis PI, et al. **Biallelic Mutations in the Autophagy Regulator DRAM2 Cause Retinal Dystrophy with Early Macular Involvement.** *Am J Hum Genet.* 2015;96(6):948–954. **PMID 25983245.** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/25983245/))
2. Sergouniotis PI, et al. **Disease Expression in Autosomal Recessive Retinal Dystrophy Associated With Mutations in the DRAM2 Gene.** *Invest Ophthalmol Vis Sci.* 2015. ([ARVO Journals](https://iovs.arvojournals.org/article.aspx?articleid=2478951))
3. (2019) **Characterization of the cone-rod dystrophy retinal phenotype caused by novel homozygous DRAM2 mutations.** *Exp Eye Res.* DOI 10.1016/j.exer.2019.107752. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0014483519304130))
4. Kuniyoshi K, et al. **Clinical Course and Electron Microscopic Findings in Lymphocytes of Patients with DRAM2-Associated Retinopathy.** *Int J Mol Sci.* 2020;21(4):1331. **PMID 32079136.** ([PMC7072995](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7072995/))
5. Krašovec T, et al. **The Clinical Spectrum and Disease Course of DRAM2 Retinopathy.** *Int J Mol Sci.* 2022;23(13):7398. **PMID 35806404.** ([PMC9266529](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9266529/))
6. Jones M, et al. **Integration of human stem cell-derived in vitro systems and mouse preclinical models identifies complex pathophysiologic mechanisms in retinal dystrophy.** *Front Cell Dev Biol.* 2023. DOI 10.3389/fcell.2023.1252547. ([PMC10483287](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10483287/))
7. (2024) **Retinal cells derived from patients with DRAM2-dependent CORD21 dystrophy exhibit key lysosomal enzyme deficiency and lysosomal content accumulation.** *Stem Cell Reports.* 19(8). **PMID 38964324.** ([PMC11368688](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11368688/))
8. **"Lack of retinal degeneration in a Dram2 knockout mouse model."** *Vision Research.* **PMID 39520804.** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/39520804/))
9. OMIM **616502** (CORD21) and **613360** (DRAM2). ([OMIM 616502](https://omim.org/entry/616502); [OMIM 613360](https://omim.org/entry/613360))
10. MedGen **C4049066** (MONDO:0014669). ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C4049066))

---

### Summary of gaps / items not available this session
- No CORD21-specific **ICD/MeSH/Orphanet ORPHA** code or prevalence figure located.
- Exact **ERG/OCT quantitative values** and verbatim abstract text from full papers could not be retrieved (PMC/Europe PMC/publisher PDFs were proxy-blocked); I relied on database aggregators and search extractions.
- **No GO/CL/UBERON/CHEBI/NCIT CURIEs** are asserted because I did not look them up in this session (per instructions, I give labels only). HPO IDs provided are limited to the three I verified (HP:0000548, HP:0000662, HP:0000613).
- **Mouse model phenotype is contradictory** across labs — reported as both mild degeneration and no degeneration — and remains unresolved.
- **No approved therapy or registered clinical trial** specific to DRAM2/CORD21 was found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014669` (5 mentions) - the report calls it "MedGen **C4049066"; MONDO calls it **cone-rod dystrophy 21**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000548` (3 mentions) - the report calls it "cone/cone-rod dystrophy, verified", "cone/cone-rod dystrophy"; HP calls it **Cone-rod dystrophy**, and lists "Cone/cone-rod dystrophy" among its other names
- `HP:0000662` (3 mentions) - the report calls it "nyctalopia, verified", "nyctalopia/night blindness"; HP calls it **Nyctalopia**
- `HP:0000613` (3 mentions) - the report calls it "photophobia, verified", "photophobia"; HP calls it **Photophobia**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000548` - called "cone/cone-rod dystrophy, verified", "cone/cone-rod dystrophy"
- `HP:0000662` - called "nyctalopia, verified", "nyctalopia/night blindness"
- `HP:0000613` - called "photophobia, verified", "photophobia"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616502` (5 mentions), reported as "not retrieved"
- `DOID:0081447` (5 mentions)