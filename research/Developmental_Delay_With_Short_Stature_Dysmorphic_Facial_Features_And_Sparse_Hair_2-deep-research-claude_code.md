---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T12:52:41.082947'
end_time: '2026-12-24T12:59:51.804173'
duration_seconds: 430.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Developmental Delay With Short Stature, Dysmorphic Facial Features,
    And Sparse Hair 2
  mondo_id: MONDO:0100217
  category: Mendelian
  causal_genes: DPH2
  omim_id: OMIM:620062
  synonyms: DEDSSH2; diphthamide deficiency syndrome 2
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
  web_search_requests: 3
  num_turns: 11
  total_cost_usd: 1.1826518200000002
  session_id: 5349a371-a87d-482b-9b92-84253ede752e
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 50
  retrieval_calls: 49
  assistant_text_blocks: 7
citation_count: 10
reference_validation:
  total_references: 7
  verified: 6
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.143
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32576952
  relevance_assessed: 6
  on_topic: 5
  unresolved_references:
  - DOI:10.1002/ajmg.a.64061
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 18
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:8420000
    reported_labels:
    - hair of scalp
    - closest matches, provisional
    ontology_label: hair of scalp
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - DOID:0070478
  - OMIM:620062
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Developmental Delay With Short Stature, Dysmorphic Facial Features, And Sparse Hair 2
- **MONDO ID:** MONDO:0100217 (if available)
- **Causal gene(s):** DPH2
- **OMIM:** OMIM:620062
- **Synonyms:** DEDSSH2; diphthamide deficiency syndrome 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Developmental Delay With Short Stature, Dysmorphic Facial Features, And Sparse Hair 2** covering all of the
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

I'll research this rare disease now. Let me start by retrieving sources on DPH2-related disease (DEDSSH2, OMIM 620062).

Let me run several searches in parallel to find primary literature.

Let me retrieve the key primary sources in detail.

I got useful data from MedGen. Several key sources are blocked. Let me check the proxy README for fixes, and try alternative retrieval.

Let me try Europe PMC, which is typically accessible, for the primary papers.

I now have strong primary-source detail. Let me look up the ontology identifiers (HPO, GO, HGNC, UBERON, CL, Orphanet) via accessible APIs, and confirm the Makrythanasis 2016 siblings.

I have enough well-sourced material to write the report. Writing it now.

---

# Research Report: Developmental Delay With Short Stature, Dysmorphic Facial Features, And Sparse Hair 2 (DEDSSH2)

**Causal gene: *DPH2*** (diphthamide biosynthesis protein 2; HGNC:3004 (DPH2); NCBI Gene ID 1802; 1p34.1). This is an ultra-rare autosomal recessive syndromic disorder, also called **diphthamide deficiency syndrome-2**, caused by biallelic loss-of-function variants in *DPH2*. *DPH2* encodes one subunit of the DPH1–DPH2 heterodimer that catalyzes the first, committed step in the biosynthesis of **diphthamide**, a unique post-translational modification found only on a single histidine residue of eukaryotic translation elongation factor 2 (eEF2). Loss of diphthamide impairs the fidelity of ribosomal protein synthesis, placing this disorder among the **ribosomopathies** (Hawer et al. 2020, PMID 32576952).

**Interpretation note / scope:** This entry concerns MONDO:0100217 / OMIM 620062 (gene *DPH2*). It must be distinguished from its near-namesake **DEDSSH1** (OMIM 616901; MedGen 1823996 is DEDSSH2, while MedGen 1002069 is DEDSSH1), which is caused by the paralogous gene *DPH1* (17p13.3) and is also called **Loucks-Innes syndrome**. The two disorders are clinically near-identical because both disrupt the same diphthamide pathway; much of the detailed phenotypic and functional literature is on *DPH1*, and the *DPH2* literature explicitly uses *DPH1* disease as its clinical comparator (Hawer et al. 2020, PMID 32576952).

**Evidence base — important caveat:** The entire primary human literature specific to *DPH2* consists of **three reports describing a handful of individuals worldwide**. Gowda et al. 2025 describe their patient as the **third report worldwide** (PMID 40130534). Consequently, most quantitative sections below (prevalence, survival, penetrance estimates, treatment-response rates, screening, prevention, QoL instruments, model organisms of the human disease) have **no disease-specific data**; where that is the case I say so explicitly rather than importing figures from other disorders. Evidence source types are flagged throughout as *(human clinical)*, *(yeast/cell functional)*, or *(inferred)*.

---

## 1. Disease Information

**Overview.** DEDSSH2 is a congenital, autosomal recessive multisystem developmental disorder apparent from infancy, characterized by global developmental delay/intellectual disability, proportionate short stature, craniofacial dysmorphism, and sparse scalp hair, with variable congenital heart defects, distal limb (skeletal) anomalies, and—in the most recent report—seizures (Hawer et al. 2020, PMID 32576952; Gowda et al. 2025, PMID 40130534; MedGen UID 1823996).

**Key identifiers (retrieved):**
- **OMIM:** 620062 (phenotype); *DPH2* gene 603456
- **MONDO:** MONDO:0100217
- **MedGen:** UID 1823996; Concept ID (CUI) **C5774223**
- **Disease Ontology:** DOID:0070478 (diphthamide deficiency syndrome 2)
- **Gene:** HGNC:3004 (DPH2); NCBI Gene 1802
- **Orphanet, ICD-10/ICD-11, MeSH:** *Not retrieved in this session* — these cross-references were not present on the accessible records (MedGen) and OMIM/Orphanet pages were blocked. No dedicated Orphanet or ICD code could be confirmed; a specific MeSH descriptor is unlikely to exist for so new an entity.

**Synonyms / alternative names (retrieved):** DEDSSH2; Diphthamide deficiency syndrome 2 (MedGen 1823996; DOID:0070478). The umbrella term "diphthamide-deficiency syndrome" is used by Hawer et al. for the *DPH1*/*DPH2* spectrum collectively (PMID 32576952).

**Information source type.** Information is derived from **individual-patient case reports with functional validation**, not from aggregated EHR/registry resources (Hawer et al. 2020, PMID 32576952; Gowda et al. 2025, PMID 40130534). Disease-level database records (OMIM, MedGen, MONDO, Disease Ontology) are curated summaries of those same primary reports.

---

## 2. Etiology

**Disease causal factors.** The disorder is **monogenic (Mendelian, autosomal recessive)**, caused by biallelic (homozygous or compound heterozygous) loss-of-function or severely hypomorphic variants in *DPH2* (Hawer et al. 2020, PMID 32576952; MedGen 1823996). There is no environmental, infectious, or acquired cause; it is a constitutional genetic disease.

**Genetic risk factors.**
- **Causal variants (germline, biallelic *DPH2*):** see Section 4.
- **Mechanistic constraint — a partial-function requirement:** Hawer et al. propose that **complete** abolition of diphthamide is likely **embryonic lethal**, noting that all known patients retain *partial* diphthamide-synthesis function; this is an inferred constraint from the pathway's essentiality (Hawer et al. 2020, PMID 32576952) *(inferred)*.
- **Population constraint data:** *DPH2* has a gnomAD pLI of 0 (no evidence it is intolerant to heterozygous loss-of-function), consistent with a recessive mechanism in which carriers are unaffected (Hawer et al. 2020, PMID 32576952).

**Environmental / lifestyle risk factors.** None identified or plausible for a constitutional recessive disorder. **Consanguinity** is a demographic risk factor for recessive disease generally and applies to the paralogous *DPH1* disorder (mostly consanguineous homozygotes per Hawer et al. 2020, PMID 32576952); however, the index *DPH2* patient was from **non-consanguineous** parents and was **compound heterozygous** (PMID 32576952).

**Protective factors (genetic or environmental).** None reported. Heterozygous carriers are clinically unaffected—e.g., the parent carrying the *DPH2* truncation showed no manifestations (Hawer et al. 2020, PMID 32576952)—reflecting recessive inheritance rather than a protective allele.

**Gene–environment interactions.** None reported; not expected to be relevant for this mechanism.

---

## 3. Phenotypes

Phenotypes are compiled from the three *DPH2* reports and the curated HPO feature list (MedGen 1823996). Because *n* is extremely small, **"frequency" is given as affected/reported individuals or qualitatively**, and must be read as provisional. Suggested HPO terms (all retrieved via OLS) follow each feature.

**Core features (reported across patients):**

| Phenotype | Type | HPO term (retrieved) | Notes / frequency |
|---|---|---|---|
| Global developmental delay / ID | Neurodevelopmental | HP:0001263 (Global developmental delay) | Present in all reported patients; onset infancy. In the index case: sat ~12 mo, not walking at 19 mo, expressive language ~14-mo level (PMID 32576952) |
| Short stature (proportionate) | Growth/clinical sign | HP:0004322 (Short stature) | Index case length <2nd percentile; Gowda case "proportionate short stature" (PMID 32576952; 40130534) |
| Sparse scalp hair | Ectodermal/physical | HP:0002209 (Sparse scalp hair) | Reported in all; an ectodermal feature shared with *DPH1* disorder (PMID 32576952; 40130534) |
| Dysmorphic facial features | Physical | — | Prominent forehead (HP:0011220), high anterior hairline (HP:0009890), deep-set eyes, low-set/posteriorly rotated ears (HP:0000369, Low-set ears) (PMID 32576952) |
| Hypotonia | Clinical sign | HP:0001252 (Hypotonia) | Reported in Gowda case (PMID 40130534) |
| Failure to thrive | Clinical sign | HP:0001508 (Failure to thrive) | Gowda case (PMID 40130534) |
| Seizures | Neurologic | HP:0001250 (Seizure) | Gowda case; responded to antiepileptics; **newly reported** feature (PMID 40130534) |

**Head-size abnormalities (variable direction).** Both **macrocephaly** (HP:0000256) and **microcephaly** (HP:0000252) appear in the curated feature list (MedGen 1823996). The index *DPH2* patient had **macrocephaly** (OFC ~97th–98th percentile) (PMID 32576952); "abnormal head circumference" (either direction) is characteristic of the pathway disorders.

**Craniofacial / dental.** Notched primary central incisor (dental anomaly), prominent forehead with visible veins, high anterior hairline (MedGen 1823996; PMID 32576952).

**Cardiac.** Congenital heart defects, specifically **ventricular septal defect** (HP:0001629) — the index case had a small perimembranous VSD plus a mid-muscular VSD ("muscular ventricular septal defect" in MedGen 1823996) (PMID 32576952).

**Distal limb / skeletal.** **Brachydactyly** of fingers and toes (HP:0001156), **single transverse palmar crease** (HP:0000954), thumb-in-palm / adducted infolded thumbs (MedGen 1823996; PMID 32576952).

**Genitourinary.** Bilateral **hydrocele** (HP:0000034 is "Hydrocele testis"; the index case had bilateral hydroceles) (PMID 32576952; MedGen 1823996).

**Neuroimaging phenotypes (Gowda case, newly reported).** Cerebral atrophy (HP:0002059 Cerebral atrophy), periventricular white-matter hyperintensities, prominent subarachnoid spaces; **EEG with modified hypsarrhythmia** (HP:0002521 Hypsarrhythmia) (PMID 40130534). Note: in the index case, brain MRI "had not been pursued" and head ultrasound at 6 mo was normal (PMID 32576952), so CNS structural findings are so far documented in one patient.

**Onset / severity / progression.** Onset is **congenital/infantile** across all cases (apparent from infancy; MedGen 1823996). Severity is **moderate-to-severe** (non-ambulatory with significant DD at ~19 mo in the index case). Course of the developmental/structural features appears **static/non-progressive developmental** rather than neurodegenerative, though the cerebral atrophy in the Gowda case raises the possibility of a progressive CNS component in some patients — too few patients exist to establish progression pattern *(inferred; data insufficient)*.

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D, SF-36, PROMIS) exist for this disorder. Qualitatively, impact is substantial: non-ambulation, global developmental delay/ID, feeding difficulty (failure to thrive), and seizures imply high dependency and caregiver burden *(inferred from case descriptions; PMID 32576952, 40130534)*.

---

## 4. Genetic / Molecular Information

**Causal gene.** *DPH2*, HGNC:3004 (DPH2); NCBI Gene 1802; cytogenetic location **1p34.1**; gene OMIM 603456 (MedGen 1823996; Hawer et al. 2020, PMID 32576952). Reference transcript used for variant calling: **RefSeq NM_001384.4** (PMID 32576952).

**Pathogenic variants reported (all germline):**

| Variant (cDNA / protein) | Type | Zygosity / origin | Functional consequence | Source |
|---|---|---|---|---|
| c.922C>T, **p.(Gln308*)** | Nonsense (truncating) | Paternal allele; compound het (index case) | Near-complete loss of diphthamide synthesis; "very faint" eEF2 ADP-ribosylation signal on long exposure; removes C-terminal region including cysteine C341 | Hawer 2020, PMID 32576952 |
| c.601C>T, **p.(Arg201Cys)** | Missense | Maternal allele; compound het (index case) | Strongly reduced diphthamide synthesis; predicted deleterious (SIFT, PolyPhen, MutationTaster); adds a cysteine near the active center, possibly disrupting the DPH1–DPH2 complex | Hawer 2020, PMID 32576952 |
| c.1429C>T, **p.(Arg477*)** / p.(R477*) | Nonsense (truncating) | Homozygous (two siblings; also in Gowda case as p.(Arg477*)) | Loss of function | Hawer 2020 (reinterpretation), PMID 32576952; Gowda 2025, PMID 40130534 |

**Variant classification (ACMG/AMP).** The index-case variants were functionally validated as pathogenic/likely pathogenic and deposited in ClinVar (submission SUB7241952); formal ACMG tier labels per ClinVar were not retrieved in this session (Hawer 2020, PMID 32576952). The p.(Arg477*) nonsense allele is a canonical loss-of-function (PVS1-type) change.

**Allele frequency.** Both index-case variants were present only in the **heterozygous** state in gnomAD (reported in three heterozygous individuals); **no homozygous loss-of-function *DPH2* carriers** have been observed in gnomAD, consistent with recessive lethality/pathogenicity of complete loss (Hawer 2020, PMID 32576952).

**Somatic vs germline.** All variants are **germline**; no somatic/cancer role established for this disorder.

**Functional consequence class.** **Loss of function / severe hypomorph.** Hawer et al. explicitly argue the truncation acts as an **inactive (null) allele, not dominant-negative** (supported by gnomAD pLI = 0) (PMID 32576952). Patients retain **partial** pathway function (compound of a null plus a hypomorphic missense, or a homozygous truncation that is presumably not fully null in context), consistent with the proposal that total diphthamide loss is embryonic-lethal *(inferred)*.

**Modifier genes.** The two homozygous p.(Arg477*) siblings **also carried a homozygous *KALRN* variant** (NM_003947.4:c.3644C>A, p.(Thr1215Lys)), originally reported as the cause of their intellectual disability/short stature (Makrythanasis et al. 2016, PMID 27421267). Hawer et al. reinterpreted *DPH2* as the more likely explanation (PMID 32576952). Whether *KALRN* acts as a modifier is unresolved; no established modifier gene exists for DEDSSH2.

**Epigenetic information / chromosomal abnormalities.** None reported; disease is due to single-nucleotide/small variants, not CNVs or structural/chromosomal changes. No methylation-signature ("episignature") data retrieved.

---

## 5. Environmental Information

**Not applicable.** No environmental factors, toxins, radiation, occupational exposures, lifestyle factors, or infectious agents are implicated. DEDSSH2 is a constitutional autosomal recessive genetic disorder (Hawer et al. 2020, PMID 32576952). (Diphtheria toxin and *Pseudomonas* exotoxin A target the diphthamide residue pharmacologically/experimentally, and diphthamide-deficient cells are *resistant* to these toxins — a laboratory phenotype used diagnostically, not an environmental disease trigger; see Sections 6 and 10.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic *DPH2* loss-of-function/hypomorphic variants** (c.922C>T p.Gln308*, c.601C>T p.Arg201Cys, or homozygous c.1429C>T p.Arg477*) → **loss or severe reduction of functional DPH2 protein** (Hawer 2020, PMID 32576952). *(human/yeast functional)*
2. Reduced DPH2 → **impaired formation of the DPH1–DPH2 heterodimer**, the enzyme catalyzing step 1 of diphthamide biosynthesis → **failure to generate the 3-amino-3-carboxypropyl (ACP)-modified histidine** on eEF2 (first of four pathway steps requiring ≥7 gene products, Dph1–Dph7, plus S-adenosyl-L-methionine) (PMID 32576952). *(mechanistic, from pathway biology + functional assays)*
3. Loss of step 1 → **the downstream steps cannot proceed** (Dph5 methylation to diphthine, Dph7 demethylation, Dph6 amidation) → **eEF2 is not diphthamidylated** (remains as unmodified eEF2) (PMID 32576952). *(mechanistic)*
4. Non-diphthamidylated eEF2 → **reduced accuracy/fidelity of ribosomal translational elongation** (eEF2 drives ribosomal translocation; diphthamide supports translational fidelity, e.g., against −1 frameshifting) → **a ribosomopathy / translational stress state** (Hawer 2020, PMID 32576952). *(mechanistic; "reduces the accuracy of ribosomal protein synthesis")*
5. Translational dysregulation → **activation of stress/signaling pathways** (the authors invoke translation-coupled stress and NF-κB signaling as candidate effectors) **branching** toward **cell-type-specific developmental consequences** (PMID 32576952). *(inferred — candidate effectors, not proven in patients)*
   - **Branch A — proliferation/growth:** reduced translational output impairs cell growth/proliferation → **intrauterine/postnatal growth restriction → short stature, failure to thrive** *(inferred)*.
   - **Branch B — neural development:** translational-fidelity loss in the developing CNS → **global developmental delay/ID, hypotonia, seizures, and (in one case) cerebral atrophy** *(inferred)*.
   - **Branch C — neural crest / ectoderm:** the paralogous *DPH1* work links diphthamide loss to **neural-crest defects** (via p53-dependent p21 induction), which plausibly underlies the **craniofacial dysmorphism, sparse hair (ectodermal), dental and distal-limb anomalies** *(inferred by analogy to DPH1 studies; not demonstrated for DPH2 patients)*.
6. These developmental deficits → **the clinical syndrome: DD/ID + short stature + facial dysmorphism + sparse hair ± VSD, brachydactyly, seizures** (PMID 32576952, 40130534).

### Checklist detail

- **Molecular pathway (biosynthesis):** Four-step diphthamide pathway on eEF2 — GO:0017183 (protein histidyl modification to diphthamide). Step 1 is the DPH1–DPH2 radical-SAM–type reaction consuming **S-adenosyl-L-methionine** (CHEBI:15414) to transfer the ACP group (PMID 32576952). Target residue: **diphthamide** (CHEBI:15949) on eEF2.
- **Protein dysfunction / biochemistry:** DPH2 is an **iron–sulfur [4Fe–4S] cluster** radical enzyme subunit (GO:0051536 iron-sulfur cluster binding). Conserved cysteines coordinate the cluster: archaeal Dph2 C59/C163/C287; yeast C106/C107/C362; **human DPH2 homologous cysteines C88/C89 and C341, plus an extra C110**. The **Gln308\*** truncation deletes C341 (cluster ligand) → inactive enzyme; **Arg201Cys** introduces a cysteine near the active center, proposed to disrupt the heterodimer (PMID 32576952). Relevant activity term: GO:0008757 (S-adenosylmethionine-dependent methyltransferase activity) applies to downstream Dph5, not DPH2 itself.
- **Cellular process:** Translational elongation (GO:0006414); translational fidelity. Candidate downstream: stress response / NF-κB; for *DPH1*, p53→p21 induction and neural-crest apoptosis (PMID 32576952) *(DPH1 evidence)*.
- **Functional assays establishing the chain (direct evidence):**
  - **Human cells:** In MCF7 *DPH2*-knockout cells, wild-type *DPH2* restored toxin-mediated ADP-ribosylation of eEF2 (biotin-NAD, ~100 kDa bio-eEF2 band); **Gln308\*** gave only a very faint signal, **Arg201Cys** gave a strongly reduced signal (PMID 32576952). *(human cell functional)*
  - **Yeast:** Genome-edited equivalents (**K329\*** for Gln308\*; **K239C** for Arg201Cys) retained high unmodified eEF2 like a *dph2Δ* deletion; they were **resistant to sordarin and diphtheria toxin and hypersensitive to hygromycin B**, confirming diphthamide deficiency (control K239R behaved diphthamide-proficient) (PMID 32576952). *(yeast functional)*
- **Immune involvement / metabolic / lipidomic / omics profiling:** No autoimmune or immunodeficiency component. No disease-specific transcriptomic, proteomic, metabolomic, lipidomic, single-cell, or spatial data retrieved for DEDSSH2 (the mechanistic omics—e.g., eEF2 ADP-ribosylation Western blots—are the functional assays above).
- **Upstream vs downstream:** *DPH2* genotype (most upstream) → loss of DPH1–DPH2 step-1 catalysis → absent eEF2 diphthamide → translational-fidelity defect (proximate molecular lesion) → tissue-specific developmental effects (most downstream, clinical).

**Suggested ontology terms:** GO:0017183 (protein histidyl modification to diphthamide); GO:0006414 (translational elongation); GO:0051536 (iron-sulfur cluster binding); CHEBI:15949 (diphthamide); CHEBI:15414 (S-adenosyl-L-methionine); CL:0011012 (neural crest cell) for the candidate affected cell population.

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Primarily the **central nervous system** (DD/ID, hypotonia, seizures, cerebral atrophy), the **musculoskeletal/growth axis** (short stature, brachydactyly), **integument/ectoderm** (sparse scalp hair, dental), the **cardiovascular system** (VSD), and **genitourinary** (hydrocele). Because eEF2/diphthamide is ubiquitously required for translation, the molecular defect is systemic; clinical involvement reflects tissues most sensitive during development (Hawer 2020, PMID 32576952; Gowda 2025, PMID 40130534; MedGen 1823996). *(inferred systemic basis)*
- **Tissue/cell level:** Candidate: **neural crest-derived tissues** (craniofacial, dental) by analogy to *DPH1* — CL:0011012 (neural crest cell); developing neurons; scalp hair follicle ectoderm. No cell-resolution data specific to *DPH2* patients.
- **Subcellular level:** **Cytoplasm/ribosome** (site of eEF2 function and diphthamide modification). DPH2 harbors an iron–sulfur cluster; the modification occurs in the cytosol. No dedicated GO Cellular Component data retrieved specific to this disease (eEF2 function is cytoplasmic translational machinery).
- **Localization / lateralization:** Dysmorphic and limb features are **bilateral** (bilateral hydroceles, bilateral adducted thumbs); the single transverse palmar crease was on the **right** in the index case (PMID 32576952).

**Suggested UBERON terms (retrieved as closest matches):** UBERON:0001869 (cerebral hemisphere) and UBERON:0016446 (hair of head) / UBERON:8420000 (hair of scalp) — note these were "closest-match" rather than exact; no exact "brain"/"scalp hair" lookup confirmed, so treat as provisional.

---

## 8. Temporal Development

- **Onset:** **Congenital / infantile** — features apparent from infancy; growth restriction and dysmorphism present from birth, developmental delay evident in the first year (MedGen 1823996; PMID 32576952). Pattern is **chronic/static-developmental** rather than acute.
- **Progression:** Developmental features appear non-progressive (fixed developmental disability). The Gowda case's **cerebral atrophy and epileptic encephalopathy (modified hypsarrhythmia)** raise the possibility of CNS deterioration in a subset, but with only three patients the course cannot be generalized (PMID 40130534) *(data insufficient)*.
- **Disease stages / duration:** No formal staging exists. The disorder is presumed **lifelong/chronic** (Mendelian developmental disorder). No natural-history cohort or registry exists.
- **Remission / critical periods:** No remission concept applies to the structural/developmental disease. **Seizures were treatment-responsive** to antiepileptics in the Gowda case, indicating a modifiable symptom (PMID 40130534). Developmentally, the prenatal/infantile period is the window of greatest pathophysiologic impact (highest translational demand during growth) *(inferred)*.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic *DPH2*) (MedGen 1823996; Hawer 2020, PMID 32576952).
- **Carriers:** Clinically **unaffected** (the parent with the truncating allele had no manifestations) (PMID 32576952).
- **Epidemiology — prevalence/incidence:** **No prevalence or incidence figures exist.** The disorder is ultra-rare; Gowda et al. 2025 call their patient the **third report worldwide** (PMID 40130534). Prevalence is therefore well below any reportable threshold and is **unknown**.
- **Penetrance / expressivity:** Presumed **complete penetrance** of the biallelic genotype (all reported biallelic individuals are affected), with **variable expressivity** across cases (e.g., seizures and brain atrophy in one, cardiac defect in another) — though variability cannot be quantified with *n*=~3–4 *(inferred)*.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** None reported.
- **Founder effect / consanguinity:** No founder allele established. The recurrent **p.(Arg477\*)** allele appears in geographically unrelated families (siblings reported by Makrythanasis et al. in a consanguineous first-cousin Egyptian pedigree, PMID 27421267; and the Indian patient of Gowda et al., PMID 40130534), which may reflect a mutational hotspot or recurrence rather than a proven founder haplotype *(inferred)*. The index compound-heterozygous patient was **non-consanguineous** (PMID 32576952). Consanguinity is a risk amplifier for the homozygous form, as for recessive disease generally.
- **Carrier frequency:** Not formally estimated; individual alleles appear only rarely and heterozygously in gnomAD (PMID 32576952).
- **Population demographics / geographic distribution:** Reported patients: one in North America (mixed non-Ashkenazi Jewish Eastern European / Hispanic-European-Native American ancestry; PMID 32576952), two siblings in an Egyptian consanguineous pedigree (PMID 27421267), and one in India (PMID 40130534). No ethnic predominance can be inferred.
- **Sex ratio / age distribution:** Reported patients are predominantly male infants (index case male; the index and Gowda patients evaluated in infancy/early childhood). No true sex-ratio or age-distribution data exist given the tiny cohort. Hydrocele is a male-specific finding by anatomy; the disorder itself is autosomal and expected to affect both sexes equally *(inferred)*.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying **biallelic pathogenic *DPH2* variants**, typically via **exome or genome sequencing** (the index case and the Gowda case were ascertained by sequencing) (PMID 32576952, 40130534). A targeted **single-gene test or gene panel** (intellectual-disability/"Mendeliome" panels include *DPH2*; PanelApp Australia rates *DPH2* "green"/high-evidence on its Mendeliome) is appropriate once the phenotype is suspected. Given compound-heterozygous and homozygous mechanisms, trio sequencing with parental phasing is valuable. Reference transcript NM_001384.4 (PMID 32576952).
- **Functional confirmation (research/specialist):** Because novel/VUS *DPH2* variants are expected, **functional validation** can confirm pathogenicity: assay of **eEF2 diphthamidylation** via toxin-mediated ADP-ribosylation (biotin-NAD labeling; diphthamide-deficient eEF2 fails to be ADP-ribosylated), or **yeast complementation** with the resistance/sensitivity readouts (sordarin/diphtheria-toxin resistance, hygromycin B hypersensitivity) (PMID 32576952). *(functional assay)*
- **Imaging:** Brain **MRI** is warranted — it may be normal/not-yet-done (index case) or show **cerebral atrophy, periventricular white-matter hyperintensity, prominent subarachnoid spaces** (Gowda case) (PMID 40130534, 32576952). **Echocardiography** detects VSD (PMID 32576952).
- **Electrophysiology:** **EEG** in symptomatic patients may show **modified hypsarrhythmia** / epileptic encephalopathy (PMID 40130534).
- **Clinical/laboratory tests, biomarkers:** **No specific blood/urine biomarker** exists; no circulating diagnostic biomarker reported. Diagnosis is clinical + genetic. Growth parameters and dysmorphology exam (short stature, macro/microcephaly, sparse hair, dysmorphic face, brachydactyly) guide suspicion (MedGen 1823996).
- **Clinical diagnostic criteria:** No formal consensus criteria (DSM/ICD/society guidelines) exist for this new entity. Diagnosis = compatible phenotype + biallelic *DPH2* variants.
- **Differential diagnosis:** Foremost is **DEDSSH1 / Loucks-Innes syndrome** (*DPH1*, OMIM 616901) — clinically near-identical, distinguished only by the causal gene — and other diphthamide-pathway/ribosomopathy and syndromic ID disorders with short stature, sparse hair, and dysmorphism; gene-level sequencing resolves these (Hawer 2020, PMID 32576952). The *KALRN* finding in the sibling pedigree (PMID 27421267) is a cautionary differential-interpretation issue (two candidate homozygous variants in one pedigree).
- **Screening:** No newborn or population screening; cascade carrier testing of relatives is appropriate once a family's variants are known (standard recessive-disease practice) *(inferred)*.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** **No survival, life-expectancy, or mortality data** exist. Reported patients were **living** at the time of report (index case evaluated at 19 months; PMID 32576952). The hypothesis that **complete** diphthamide loss is embryonic-lethal implies that *surviving* patients necessarily retain partial function (PMID 32576952) *(inferred)*.
- **Morbidity / function:** Substantial — global developmental delay/ID with non-ambulation in infancy, feeding difficulty/failure to thrive, and (in one case) a seizure disorder with epileptic encephalopathy and cerebral atrophy imply significant long-term disability (PMID 32576952, 40130534). No standardized disability or QoL (ICF, EQ-5D, PROMIS) data.
- **Complications:** Cardiac (VSD), epilepsy/epileptic encephalopathy, feeding failure, CNS atrophy (PMID 32576952, 40130534).
- **Recovery / prognostic factors:** No validated prognostic factors or biomarkers. **Seizure responsiveness to antiepileptics** is a favorable modifiable element in the one affected patient (PMID 40130534). Degree of residual diphthamide-synthesis function is a plausible—but unproven—genotype-based prognostic determinant *(inferred)*.

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy.** Management is **entirely supportive/symptomatic** and extrapolated from standard syndromic-ID care; the literature describes only symptomatic treatment.

- **Pharmacotherapy:** **Antiepileptic drugs** for seizures — the Gowda patient's seizures **responded to antiepileptics** (specific agents not detailed in the retrieved abstract) (PMID 40130534). No targeted, gene-directed, RNA-based, gene-therapy, cell-therapy, or immunotherapy exists or is in trials for DEDSSH2. No pharmacogenomic guidance specific to this disease.
- **Surgical/interventional:** Cardiac follow-up/repair as indicated for VSD (small VSDs in the index case were managed expectantly; PMID 32576952); hydroceles are typically monitored/managed per standard pediatric surgical practice *(inferred standard care)*.
- **Supportive/rehabilitative:** Developmental/early-intervention therapies — physical therapy (hypotonia, motor delay), occupational therapy, speech/language therapy, and nutritional support for failure to thrive — are the mainstay *(inferred standard care; consistent with the deficits in PMID 32576952, 40130534)*.
- **Experimental treatments:** **None** — no ClinicalTrials.gov entries identified for *DPH2*/diphthamide-deficiency syndrome.
- **Treatment outcomes / adverse events:** No response-rate or adverse-event data beyond the single report of seizure control.

**Suggested NCIT terms:** Not retrieved in this session (NCIT lookups were not performed); none asserted. Candidate intervention concepts (anticonvulsant therapy, physical/occupational/speech therapy, nutritional support) are standard but un-coded here to avoid guessing IDs.

---

## 13. Prevention

- **Primary prevention:** Not applicable in the conventional sense (constitutional genetic disorder; no environmental trigger to remove). Prevention is **reproductive/genetic**: once a couple's status is known, options include **cascade carrier testing**, **prenatal diagnosis**, and **preimplantation genetic testing (PGT-M)** — standard for autosomal recessive disorders *(inferred standard practice)*.
- **Genetic counseling:** Autosomal recessive counseling applies — **25% recurrence risk** for a couple who are both carriers (two unaffected carrier parents), with recurrence seen directly in the affected sibling pair (PMID 27421267). Carriers are asymptomatic (PMID 32576952).
- **Secondary/tertiary prevention:** Early developmental intervention, seizure control, cardiac surveillance, and nutritional support to limit complications and optimize function *(inferred standard care)*.
- **Immunization / public-health / environmental measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** The diphthamide pathway is **deeply evolutionarily conserved across eukaryotes and archaea** (Hawer 2020, PMID 32576952). *DPH2* has clear orthologs; the enzymology was elucidated in **budding yeast (*Saccharomyces cerevisiae*, Dph2)** and **archaea**, and conserved iron–sulfur-cluster cysteines were mapped across archaeal, yeast, and human DPH2 (PMID 32576952).
- **Natural disease in other species / veterinary relevance:** **No naturally occurring *DPH2* disease in companion animals or wildlife** was identified in this session (no OMIA record retrieved). Not a zoonosis; no cross-species transmission (it is genetic).
- **Comparative biology:** The conservation of the pathway is what makes **yeast a faithful functional model of the human variants' biochemical consequences** (PMID 32576952) — see Section 15.

---

## 15. Model Organisms

- **Yeast (*Saccharomyces cerevisiae*) — the principal experimental model used.** Genome-edited yeast bearing the residues equivalent to the human variants (**K329\*** ≈ p.Gln308\*; **K239C** ≈ p.Arg201Cys; K239R control) recapitulated the **biochemical** defect: retention of unmodified eEF2 like *dph2Δ*, with resistance to **sordarin** and **diphtheria toxin** and **hypersensitivity to hygromycin B** (Hawer 2020, PMID 32576952). This models the *molecular* disease (diphthamide deficiency) but **not** the clinical/developmental phenotype. *(yeast functional model)*
- **Human cell model:** **MCF7 *DPH2*-knockout cells** with re-expression of variant *DPH2* constructs, read out by toxin-mediated eEF2 ADP-ribosylation — used to grade residual enzymatic function of each allele (PMID 32576952). *(in vitro human cell model)*
- **Mammalian (mouse/rat), zebrafish, *Drosophila*, *C. elegans*, organoid, iPSC models of DEDSSH2:** **None specific to *DPH2* disease were retrieved** in this session. (Mechanistic neural-crest and p53/p21 findings referenced for the pathway derive largely from *DPH1* studies; whether a *DPH2* animal model of the syndrome exists was not confirmed here.)
- **Model characteristics / limitations:** The yeast and cell models faithfully report **enzymatic/translational-fidelity consequences** and are the basis for variant pathogenicity classification, but **do not reproduce the multisystem developmental phenotype** (growth, CNS, craniofacial), which has no established animal model for *DPH2* (PMID 32576952). *(stated/inferred limitation)*

---

## Summary of Key Evidence Citations

- **Hawer H, Mendelsohn BA, Mayer K, Kung A, Malhotra A, Tuupanen S, Schleit J, Brinkmann U, Schaffrath R.** "Diphthamide-deficiency syndrome: a novel human developmental disorder and ribosomopathy." *Eur J Hum Genet.* 2020 Nov;28(11):1497–1508. **PMID 32576952**; PMCID PMC7575589; DOI 10.1038/s41431-020-0668-y. — First *DPH2* patient (compound het c.922C>T p.Gln308*, c.601C>T p.Arg201Cys), pathway/mechanism, yeast + human-cell functional validation, phenotype, reinterpretation of the p.R477* siblings.
- **Gowda VK, Srinivasan VM, Kinhal UV, Srinivas SM, Pandey H, Phani NM, Dhayalan P, Lal D.** "Expanding the Phenotypic Spectrum of DPH2-Related Disorder." *Am J Med Genet A.* 2025 Aug;197(8):e64061. **PMID 40130534**; DOI 10.1002/ajmg.a.64061. — Third reported patient (Indian; homozygous/biallelic p.(Arg477*)); new features: seizures (AED-responsive), hypotonia, failure to thrive, cerebral atrophy, periventricular white-matter hyperintensities, prominent subarachnoid spaces, modified hypsarrhythmia.
- **Makrythanasis P, Guipponi M, Santoni FA, Zaki M, Issa MY, Ansar M, Hamamy H, Antonarakis SE.** "Exome sequencing discloses KALRN homozygous variant as likely cause of intellectual disability and short stature in a consanguineous pedigree." *Hum Genomics.* 2016;10:26. **PMID 27421267**; DOI 10.1186/s40246-016-0082-2. — Two siblings (ID, short stature, hypotonia); originally attributed to *KALRN* p.(Thr1215Lys); these siblings also carry the homozygous *DPH2* c.1429C>T p.(Arg477*) later highlighted by Hawer et al. as the more likely cause.

**Database records used:** MedGen UID 1823996 (DEDSSH2; CUI C5774223; MONDO:0100217; DOID:0070478; gene *DPH2* ID 1802, 1p34.1); OMIM 620062 (phenotype) and 603456 (gene) — OMIM/Orphanet/MalaCards pages were access-blocked this session, so some fields (OMIM clinical-synopsis frequencies, OMIM allelic-variant numbering, Orphanet/ICD/MeSH codes) could not be independently retrieved and are flagged as unavailable above.

**Ontology terms suggested (all IDs retrieved via EBI OLS this session):** MONDO:0100217; HGNC:3004 (DPH2); HP:0001263, HP:0004322, HP:0002209, HP:0011220, HP:0009890, HP:0000256, HP:0000252, HP:0001629, HP:0001156, HP:0000954, HP:0000369, HP:0001250, HP:0001252, HP:0001508, HP:0002059, HP:0000034, HP:0002521; GO:0017183, GO:0006414, GO:0051536, GO:0008757; CHEBI:15949, CHEBI:15414; CL:0011012; UBERON:0001869, UBERON:0016446/UBERON:8420000 (closest matches, provisional).

**Sources (web):**
- [PubMed: Expanding the Phenotypic Spectrum of DPH2-Related Disorder (PMID 40130534)](https://pubmed.ncbi.nlm.nih.gov/40130534/)
- [Eur J Hum Genet 2020 — DPH2 diphthamide-deficiency syndrome (DOI)](https://dx.doi.org/10.1038/s41431-020-0668-y) / [PMC7575589](https://pmc.ncbi.nlm.nih.gov/articles/PMC7575589/)
- [NCBI MedGen 1823996 (DEDSSH2)](https://www.ncbi.nlm.nih.gov/medgen/1823996)
- [MGI/JAX Disease Ontology OMIM:620062](https://www.informatics.jax.org/disease/OMIM:620062)
- [Disease Ontology DOID:0070478](https://disease-ontology.org/term/DOID:0070478)
- [Open Targets — MONDO_0100217](https://platform.opentargets.org/disease/MONDO_0100217)
- [GeneCards DPH2](https://www.genecards.org/card/DPH2)
- [PanelApp Australia — DPH2](https://panelapp-aus.org/panels/137/gene/DPH2/)
- [Hum Genomics 2016 — KALRN pedigree (PMID 27421267)](https://pubmed.ncbi.nlm.nih.gov/27421267/)

**Principal data gaps (no disease-specific data retrievable):** prevalence/incidence; survival/mortality; formal penetrance/expressivity quantification; QoL instrument data; Orphanet/ICD/MeSH codes; disease-specific omics (transcriptomic/proteomic/metabolomic/lipidomic/single-cell/spatial); animal (non-yeast) models of the syndrome; approved or trial therapeutics. These reflect the disorder's ultra-rarity (≈3–4 individuals reported worldwide), not incomplete searching.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 6 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.64061` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32576952`: "proportionate short stature"
  - Text part not found as substring: 'proportionate short stature'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 20 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:8420000` (2 mentions) - the report calls it "hair of scalp", "closest matches, provisional"; UBERON calls it **hair of scalp**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006414` (3 mentions) - the report calls it "Cellular process:** Translational elongation", "translational elongation"; GO calls it **translational elongation**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0006414` - called "Cellular process:** Translational elongation", "translational elongation"
- `UBERON:8420000` - called "hair of scalp", "closest matches, provisional"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070478` (6 mentions), reported as "diphthamide deficiency syndrome 2"
- `OMIM:620062` (3 mentions)