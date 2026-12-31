---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T15:58:44.890910'
end_time: '2026-12-29T16:04:23.890690'
duration_seconds: 339.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SOPH Syndrome
  mondo_id: MONDO:0013889
  category: Mendelian
  causal_genes: NBAS
  omim_id: OMIM:614800
  synonyms: "short stature with optic atrophy and Pelger-Hu\xEBt anomaly syndrome;\
    \ short stature, optic nerve atrophy, and Pelger-Huet anomaly"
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
  web_search_requests: 12
  num_turns: 22
  total_cost_usd: 1.294483575
  session_id: 731d43b0-b681-48f7-b088-65720d962e45
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 110
  retrieval_calls: 108
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 9
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:26541327
  - PMID:33042920
  relevance_assessed: 25
  on_topic: 20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 38
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:7955
    reported_labels:
    - Zebrafish
    - "Zebrafish *nbas* knockout and patient\u2011specific missense lines"
    ontology_label: Danio rerio
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:614800
  - ORPHA:391677
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SOPH Syndrome
- **MONDO ID:** MONDO:0013889 (if available)
- **Causal gene(s):** NBAS
- **OMIM:** OMIM:614800
- **Synonyms:** short stature with optic atrophy and Pelger-Huët anomaly syndrome; short stature, optic nerve atrophy, and Pelger-Huet anomaly
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SOPH Syndrome** covering all of the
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

I'm gathering the main SOPH/NBAS papers, including the 2023 Yakut cohort, mechanism studies and model organisms. Next I'll write the report.

# SOPH syndrome (MONDO:0013889), caused by biallelic NBAS variants: research report

**Scope:** This report covers SOPH syndrome (short stature, optic atrophy and Pelger‑Huët anomaly; OMIM:614800; MONDO:0013889). It is caused by biallelic pathogenic variants in **NBAS** (HGNC:15625, *NBAS subunit of NRZ tethering complex*), which sits on chromosome 2p24.3. NBAS is also the gene behind infantile liver failure syndrome 2 (MONDO:0014659). The two diseases form one spectrum, and the report brings in that literature when it explains SOPH.

**How the sources were read:**
- PubMed pages returned a cookie wall, so abstracts were read through the Europe PMC REST API.
- Some abstracts could only be reported in paraphrase. Quotes below are short exact fragments.
- The full text of Maksimova 2010 (PMC2921285) was read only in part, about the first half.

---

## 1. Disease information

**Overview.** SOPH syndrome was first described in 2010 in the Yakut (Sakha) population of north‑eastern Siberia (Maksimova et al., *J Med Genet* 2010;47:538–548, PMID 20577004, DOI 10.1136/jmg.2009.074815, https://pmc.ncbi.nlm.nih.gov/articles/PMC2921285/).
- The authors described it as having "autosomal recessive inheritance, severe postnatal growth retardation, facial dysmorphism with senile face." They named it "short stature with optic atrophy and Pelger‑Huët anomaly (SOPH) syndrome."
- Staufner et al. (2020) placed SOPH within NBAS‑associated disease as the **C‑terminal** subgroup. The other two subgroups are β‑propeller (combined phenotype) and Sec39 (ILFS2) (*Genet Med* 2020;22:610–621, PMID 31761904, DOI 10.1038/s41436-019-0698-4).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013889 (short stature-optic atrophy-Pelger-Huët anomaly syndrome), confirmed in OLS |
| OMIM | 614800 |
| Orphanet | ORPHA:391677, from Orphanet mirror data at https://iegext02.helmholtz-munich.de/phenodis/disease/show/11955 and https://www.malacards.org/card/short_stature_optic_nerve_atrophy_and_pelger_huet_anomaly |
| GARD | 0010945 (https://rarediseases.info.nih.gov/assets/singles/10945.json) |
| MedGen/UMLS | C3541319 (https://https.ncbi.nlm.nih.gov/gtr/conditions/C3541319) |
| ICD‑10 / ICD‑11 / MeSH | Not retrieved. No disease‑specific code was found. |

**Synonyms:** SOPH syndrome; short stature with optic atrophy and Pelger‑Huët anomaly; short stature, optic nerve atrophy, and Pelger‑Huët anomaly; short stature-optic atrophy-Pelger-Huët anomaly syndrome; NBAS deficiency, C‑terminal subgroup (PMID 31761904).

**Type of evidence:** Aggregated case series and cohorts.
- Maksimova 2010: 34 patients.
- Maksimova/Clin Genet 2023: 93 Yakut patients, 111 C‑terminal patients in total (PMID 36843433).
- Staufner 2020: 110 NBAS patients.
- Smaller case reports.
- No EHR‑derived data were found.

---

## 2. Etiology

**Causal factor (genetic, monogenic, autosomal recessive).** Biallelic NBAS variants cause the disease.
- In the Yakut founder population, "33 of 34 patients were identified with SOPH syndrome and had a 5741G/A nucleotide substitution (resulting in the amino acid substitution R1914H)" in the homozygous state. "None of the 203 normal Yakuts individuals had this substitution in the homozygous state" (PMID 20577004).
- Outside Yakutia, patients carry missense variants or in‑frame deletions in the C‑terminal region, often compound heterozygous (PMID 31761904).
- Khoreva et al. 2020 reported Russian patients compound heterozygous for p.Arg1914His. The other allele was a 120 kb deletion of exons 35–47 in one sibling pair, and c.1628_1629insA (p.Ser544fs) in a third patient (*Front Pediatr* 2020;8:577, PMID 33042920, https://pmc.ncbi.nlm.nih.gov/articles/PMC7522312/).

**Genetic risk factors**
- **Founder allele:** The Yakut carrier frequency of G5741→A is "13 per 1000 healthy Yakuts." The mutation's age is estimated at 804 ± 140 years (Maksimova et al., *Russ J Genet* 2016;52(10):1086–1093, DOI 10.1134/S1022795416090106, https://journals.rcsi.science/1022-7954/article/view/187942).
- **Consanguinity or endogamy:** Founder effects in isolated populations raise the risk (PMID 20577004).
- **Modifier genes:** None identified.

**Environmental risk factors (modifiers of the course, not causes):**
- Febrile infection triggers acute liver crises across NBAS deficiency: "Liver crises are triggered by febrile infections" (Staufner et al., *J Inherit Metab Dis* 2016;39:3–16, PMID 26541327).
- C‑terminal (SOPH) genotypes appear less prone to severe liver failure. This rests only on a DisGeNET evidence snippet (https://www.disgenet.org/browser/0/1/5/C3541319/snpid__rs369698072-source__ALL/), so treat it as tentative.

**Protective factors:** None known, genetic or environmental. Fever control and anabolic support reduce the severity of crises (PMID 26541327). That is a mitigating factor, not a protective one.

**Gene–environment interaction:** NBAS deficiency is temperature‑sensitive. "Thermal susceptibility of the syntaxin 18 complex is the basis of fever dependency of ALF episodes" (PMID 26541327).
- In patient fibroblasts, a raised temperature (40 °C) "induces ER stress in fibroblasts from individuals with NBAS variants." It also increases ROS and apoptosis (*Liver Int* 2026;46(8):e70762, PMID 42358045, DOI 10.1111/liv.70762).
- These studies used ILFS2 fibroblasts. Whether SOPH (C‑terminal) cells behave the same way is not established.

---

## 3. Phenotypes

The frequencies below come from Maksimova 2010, Table 1 (n = 34 Yakut homozygotes for p.Arg1914His, PMID 20577004), unless another source is given.

| Phenotype | HPO term | Frequency / characteristics |
|---|---|---|
| Postnatal growth failure, short stature | HP:0008897 (Postnatal growth retardation); HP:0004322 (Short stature) | 34/34 (100%). Birth length was normal in 20/34. Height SDS after age 1 was about −4.0, worse in females (p<0.001). Short stature with optic atrophy is "the leading phenotyping trait for C‑terminal NBAS patients" (PMID 36843433). |
| Bilateral optic nerve atrophy | HP:0000648 (Optic atrophy) | 34/34 (100%). Visual loss began at 4.3 ± 1.4 y. Visual acuity was 0.23 ± 0.21 (n=25) and **non‑progressive**. There was no field defect and no nystagmus. |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Common. Severity is moderate to severe. |
| Colour vision defect | HP:0000551 (Color vision defect) | Patients had "great difficulty" with Ishihara plates. 1 of 11 tested had a tritan error. Cone ERG responses were reduced. |
| Pelger‑Huët anomaly (hypolobulated neutrophils) | HP:0011447 (Hyposegmentation of neutrophil nuclei) | All 22 patients examined. Mean lobe index was 1.52 ± 0.35 in patients, 3.03 ± 0.35 in heterozygous carriers and 3.75 in controls. This is a laboratory abnormality that causes no symptoms. |
| Senile or progeroid face | HP:0005328 (Progeroid facial appearance) | Long senile face in 33/34 (97%). |
| Proptosis | HP:0000520 (Proptosis) | Bilateral exophthalmos in 31/34 (91%). |
| Loose, senile skin | HP:0000973 (Cutis laxa); HP:0001582 (Redundant skin) | 34/34 (100%). Reduced tissue turgor in 34/34. |
| Micromelia, small hands and feet | HP:0002983 (Micromelia); HP:0001156 (Brachydactyly) | Both 34/34 (100%). |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | Small‑joint hypermobility in 30/34 (88%). |
| Hypotonia | HP:0001252 (Hypotonia) | 28/34 (82%). |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | 14/34 (41%). Also reported as typical in the 93‑patient Yakut cohort (PMID 36843433). |
| Underweight | HP:0004325 (Decreased body weight) | Below the 5th centile in Yakut patients (PMID 36843433). |
| Osteoporosis, fractures | HP:0000939 (Osteoporosis); HP:0002757 (Recurrent fractures) | Osteoporosis in 2 of 5 patients with spinal X‑ray (PMID 20577004). Multiple fractures in all 3 Russian compound heterozygotes, and a DEXA z‑score of −3.8 in one (PMID 33042920). |
| Strabismus; myopia | HP:0000486 (Strabismus); HP:0000545 (Myopia) | 9/34 (26%); 12/34 (35%). |
| Cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | 3 of 24 patients who had MRI. |
| Intellect | — | Normal in 33/34 Yakut patients. Non‑Yakut compound heterozygotes had mild to severe developmental delay (PMID 33042920). |
| Hypogammaglobulinemia | HP:0004313 (Decreased circulating immunoglobulin concentration) | Not reported in Yakut homozygotes in the portion of the paper read. Present in all 3 Russian compound heterozygotes, along with reduced NK cells (HP:0040089, Abnormal total natural killer cell count) and near‑absent B cells (PMID 33042920). |
| Recurrent infections | HP:0002719 (Recurrent infections) | Seen in multisystem NBAS cases (PMID 26286438, PMID 33042920). |
| Fever‑associated liver dysfunction | HP:0006554 (Acute hepatic failure); HP:0002910 (Elevated circulating hepatic transaminase concentration) | Variable in the C‑terminal subgroup. Of 3 compound‑heterozygous patients, 1 had recurrent acute liver failure and 2 had acute liver episodes during fever (PMID 33042920). |
| Other | — | High‑pitched voice 32/34. Uterine hypoplasia 4/34. Insulin‑dependent diabetes 2/34. Thyroid hypoplasia 3/34. Growth hormone stimulation tests were normal in all 13 patients tested (PMID 20577004). |

**Quality of life:** No EQ‑5D, SF‑36 or similar data were found.
- The main functional burdens are low vision from childhood (reading difficulty, colour‑vision impairment), marked short stature, and fracture risk.
- In compound heterozygotes, immunodeficiency and liver crises add to the burden.

---

## 4. Genetic and molecular information

- **Gene:** NBAS (HGNC:15625), on 2p24.3. The older name is NAG (neuroblastoma‑amplified gene). It encodes "a protein of 2371 amino acids" (Aoki et al., *Mol Biol Cell* 2009;20:2639–2649, PMID 19369418).
- **Domain mapping (PMID 31761904):** Variants fall into three regions with distinct phenotypes:
  - N‑terminal β‑propeller (combined phenotype);
  - central Sec39 domain (ILFS2);
  - C‑terminal region (SOPH).
- **Key variant:** NM_015909.4: c.5741G>A, p.Arg1914His (rs369698072; UniProt VAR_068957, https://web.expasy.org/variant_pages/VAR_068957.html). It is in exon 45.
  - ClinVar Variation 37042 is reported as Pathogenic by multiple submitters with no conflicts. This comes from an aggregator (https://genebe.net/variant/hg38/2-15238670-C-T) and was not checked against ClinVar directly.
  - The gnomAD allele frequency is about 1.07×10⁻⁵ with no homozygotes (same aggregator).
  - A different allele at the same codon, c.5741G>T (p.Arg1914Leu), is a VUS and should not be confused with this one.
- **Other variants in the Yakut study (PMID 20577004):** Q44E, V949L and C1009S, plus two silent changes. These were polymorphisms or variants found during gene screening. One patient (817) lacked the homozygous R1914H and was possibly compound heterozygous.
- **Variant classes across the C‑terminal spectrum:** Missense variants and in‑frame deletions define the subgroup (PMID 31761904). The second allele is often a null allele, such as a frameshift or a multi‑exon deletion (PMID 33042920).
- **Germline vs somatic:** Germline. NBAS amplification in neuroblastoma, the origin of the gene's name, is a separate somatic phenomenon unrelated to SOPH.
- **Functional consequence:** Loss of function or hypomorphism.
  - In ILFS2 fibroblasts, both NBAS and its partner p31 (USE1) were reduced (Haack et al., *Am J Hum Genet* 2015;97:163–169, PMID 26073778, https://pmc.ncbi.nlm.nih.gov/articles/PMC4572578).
  - For R1914H specifically, immunostaining in one patient showed NBAS still expressed in retinal ganglion cells, epidermis and leucocytes (PMID 20577004). The protein is present, so the defect is likely functional rather than loss of expression. This is inferred.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** None reported. Large intragenic deletions such as the 120 kb deletion of exons 35–47 act as null alleles (PMID 33042920).

---

## 5. Environmental information

- **Fever or raised body temperature** is the only established environmental modifier. It precipitates liver crises in NBAS deficiency (PMID 26541327, PMID 26073778). Its role in classic Yakut SOPH appears smaller (see section 2).
- **Toxins, lifestyle and infectious agents:** None are causal. Any infection that causes fever acts as a nonspecific trigger.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Initiating lesion:** Biallelic NBAS variants, such as homozygous p.Arg1914His in the C‑terminal region, **lead to** loss or alteration of NBAS function (PMID 20577004, PMID 31761904).
2. Altered NBAS **impairs** its role as the peripheral subunit that bridges p31/USE1 and ZW10–RINT1 within the **syntaxin 18 SNARE complex / NRZ tethering complex**. "NAG was released from syntaxin 18 but remained in a p31‑ZW10‑RINT‑1 subcomplex" (PMID 19369418, in vitro).
3. **Branch A, trafficking:** Loss of NBAS **results in** defective **retrograde Golgi→ER transport** of COPI vesicles. NBAS depletion caused redistribution of Golgi recycling proteins and a glycosylation defect (PMID 19369418). Patient fibroblasts showed disturbed ER–Golgi vesicle tethering (PMID 26541327). NBAS deficiency is described as "the first disease linked to a primary defect of retrograde transport" (PMID 26541327, human cells).
   - 3a. Under fever, the complex is thermolabile. This **leads to** ER stress, ROS and apoptosis (PMID 42358045, ILFS2 fibroblasts), which **result in** hepatocyte injury and acute liver failure. The step from fibroblast to hepatocyte is inferred, and the step is shown mainly for Sec39/β‑propeller variants.
   - 3b. A chronic trafficking and secretory defect in connective‑tissue and bone cells **leads to** reduced collagen expression in fibroblasts (Balasubramanian et al., *Bone* 2017;94:65–74, PMID 27789416). This plausibly **contributes to** osteoporosis, fractures, loose skin and short stature. The link to short stature is inferred.
4. **Branch B, mRNA surveillance:** NBAS also recruits UPF1 to the ER membrane and runs an ER‑localized **nonsense‑mediated decay** pathway. This function is independent of trafficking (Longman et al., *Genes Dev* 2020;34:1075–1088, PMID 32616520). Loss of this function may deregulate ER‑translated stress‑response transcripts. Its contribution to SOPH is **unproven**.
5. **Tissue‑specific outcomes, mostly inferred:**
   - NBAS is expressed in retinal ganglion cells (PMID 20577004). Dysfunction there plausibly **results in** optic atrophy with stable, childhood‑onset vision loss and cone dysfunction.
   - Altered nuclear‑envelope or nuclear shaping in granulocytes **results in** Pelger‑Huët hypolobulation. The mechanism is unknown. LBR (lamin B receptor) staining was examined in Maksimova 2010.
   - Defects in lymphocyte development or function **result in** hypogammaglobulinemia and low B and NK cells in some C‑terminal compound heterozygotes (PMID 33042920). The mechanism is unknown.

**Upstream vs downstream:** NBAS loss of function is upstream. The trafficking defect (well supported) and the NMD defect (hypothetical) are intermediate. ER stress and oxidative stress are downstream and conditional on fever. Organ phenotypes are terminal.

**Suggested GO terms**
- GO:0006890 (retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum)
- GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay)
- Cellular components: GO:0070939 (Dsl1/NZR complex), GO:0031201 (SNARE complex), GO:0005789 (endoplasmic reticulum membrane), GO:0005794 (Golgi apparatus), GO:0005829 (cytosol)

**Suggested CL terms:** CL:0000740 (retinal ganglion cell), CL:0000775 (neutrophil), CL:0000182 (hepatocyte), CL:0000057 (fibroblast), CL:0000062 (osteoblast), CL:0000623 (natural killer cell), CL:0000236 (B cell).

**Molecular profiling:** No SOPH‑specific transcriptomic, proteomic, metabolomic or single‑cell datasets were found. Related trafficking disorders show autophagy defects that spermidine reversed (PMID 39838718; only the title was retrieved, and its SOPH relevance is unverified).

---

## 7. Anatomical structures affected

- **Primary:** UBERON:0000941 (cranial nerve II), i.e. the optic nerve; UBERON:0000966 (retina); UBERON:0001434 (skeletal system); UBERON:0002097 (skin of body); and blood or myeloid cells, with UBERON:0002371 (bone marrow) as their origin.
- **Secondary or variable:** UBERON:0002107 (liver); the immune system.
- **Subcellular:** ER membrane, Golgi apparatus, SNARE and NRZ complexes, cytosol (GO terms above).
- **Lateralization:** Optic atrophy and exophthalmos are **bilateral**. Facial asymmetry was seen in 24/34 (PMID 20577004).

---

## 8. Temporal development

- **Onset:** Growth failure is postnatal. Birth length is often normal, and failure becomes evident in infancy. Visual loss is noticed in early childhood at about 4.3 years (PMID 20577004). Liver crises in NBAS disease begin in infancy and "become less frequent with age" (PMID 26541327).
- **Progression:** Visual acuity is described as non‑progressive. Short stature is lifelong. Skeletal fragility can develop over time, with osteoporosis seen in adulthood (PMID 20577004).
- **Course:** Chronic and lifelong. Liver involvement, where present, is episodic and triggered by fever.
- **Critical periods:** Infancy and early childhood, when fever‑triggered crises are most frequent and most dangerous (PMID 26541327). There are no disease staging systems.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) (PMID 20577004; Orphanet).
- **Penetrance and expressivity:** Penetrance appears complete in R1914H homozygotes. Expressivity varies across genotypes, and compound heterozygotes are more often multisystem (PMID 33042920, PMID 31761904). Heterozygous carriers show partial neutrophil hypolobulation (lobe index 3.03 vs 3.75), a subclinical carrier sign (PMID 20577004).
- **Anticipation and germline mosaicism:** Not reported.
- **Founder effect:** A Yakut founder haplotype was found, with a shared haplotype at M1491/D2S312/M1542/M1599 in 26 patients (PMID 20577004). The mutation is about 804 ± 140 years old (DOI 10.1134/S1022795416090106).
- **Carrier frequency:** 1.3% (13/1000) in Yakuts (DOI 10.1134/S1022795416090106). The gnomAD allele frequency is about 1×10⁻⁵ worldwide (aggregator).
- **Prevalence:** Orphanet mirror data give "No data available". MalaCards gives <1/1,000,000 worldwide. A Yakut‑specific prevalence was mentioned only in an unverified summary and is not given here. At least 93 Yakut patients are documented (PMID 36843433), and 111 C‑terminal patients in total.
- **Sex ratio:** 22 females and 12 males in the 2010 cohort. Short stature was more severe in females (PMID 20577004).
- **Geography:** Concentrated in the Sakha (Yakutia) Republic, Russia. Sporadic C‑terminal cases occur worldwide (PMID 36843433, PMID 31761904).

---

## 10. Diagnostics

- **Laboratory:**
  - A peripheral blood smear shows Pelger‑Huët neutrophils, an inexpensive pointer to the diagnosis. A 2026 case report noted one patient without this finding (https://scholars.duke.edu/publication/1696545; abstract‑level only).
  - Liver transaminases should be measured during fever.
  - Immunology: immunoglobulins and lymphocyte subsets, including B and NK cells. "Referral to an immunologist should be made in order to screen for immunodeficiency" (PMID 33042920).
  - Growth hormone and thyroid testing are typically normal (PMID 20577004).
- **Ophthalmology:** Fundoscopy for optic atrophy, visual acuity, colour vision testing, and ERG (reduced cone responses).
- **Imaging:** Skeletal survey or bone age (delayed), DEXA for osteoporosis, spine imaging, and brain MRI (occasional cerebellar atrophy). Cervical spine imaging matters in multisystem NBAS because of C1–C2 instability (Segarra et al., *Am J Med Genet A* 2015;167A:2902–2912, PMID 26286438).
- **Genetic testing:**
  - Targeted testing for c.5741G>A in Yakut patients.
  - Otherwise, exome or genome sequencing, or panels covering liver failure, skeletal dysplasia, osteogenesis imperfecta and immunodeficiency genes. NBAS variants were found by exome sequencing in the ILFS2 and osteogenesis imperfecta series (PMID 26073778, PMID 27789416).
  - CNV analysis or MLPA is needed to detect intragenic deletions (PMID 33042920).
  - Karyotype, FISH, mtDNA and repeat‑expansion testing are not relevant.
- **Facial gestalt:** DeepGestalt analysis was applied in the 110‑patient study (PMID 31761904).
- **Differential diagnosis:**
  - RINT1 deficiency: recurrent acute liver failure with skeletal abnormalities, from another NRZ subunit (PMID 31204009, title‑level).
  - SCYL1 deficiency (CALFAN; PMID 41063534, title‑level).
  - Hereditary Pelger‑Huët anomaly caused by LBR.
  - Progeroid syndromes and other causes of syndromic optic atrophy.
  - Atypical osteogenesis imperfecta.
- **Screening:** There is no newborn screening. Carrier screening for R1914H in Yakuts is feasible given the 1.3% carrier frequency, but no program was found.

---

## 11. Outcome and prognosis

- **Survival:** No life‑table data. Yakut patients reach adulthood; a 21‑year‑old with osteoporosis is described (PMID 20577004). In NBAS deficiency overall, liver crises "can be fatal" (PMID 26541327). No SOPH‑specific mortality rate was retrieved.
- **Morbidity:** Low vision, severe short stature (about −4 SDS), fragility fractures, and, in some patients, immunodeficiency with recurrent infections and liver crises.
- **Prognostic factors:** The variant's location in NBAS predicts the phenotype: the subgroups "differ significantly regarding main clinical features" (PMID 31761904). Genotype–phenotype correlation is "strong… in individuals sharing the same genotype" (*Mol Genet Metab* 2024, retrieved only as a search snippet; no PMID retrieved).

---

## 12. Treatment

There is no disease‑modifying therapy. "There is no standardized treatment for NBAS‑deficient patients" (PMID 33042920).

| Intervention | Evidence | NCIT / CHEBI |
|---|---|---|
| Prompt antipyretics plus anabolic support (glucose, parenteral lipids) during fever, which "ameliorate" liver crises | PMID 26541327, case series (NBAS overall) | CHEBI:46195 (paracetamol); CHEBI:17234 (glucose). No exact NCIT antipyretic term was found. |
| N‑acetylcysteine during crises | In vitro, NAC reduced ROS and apoptosis. A retrospective series of 16 patients showed a "trend" to milder hepatic crises (PMID 42358045). Experimental. | NCIT:C200 (Acetylcysteine); CHEBI:22198 (acetylcysteine) |
| IVIG for hypogammaglobulinemia (0.4–0.6 g/kg/month), with co‑trimoxazole prophylaxis | PMID 33042920 (3 patients) | NCIT:C121331 (Intravenous Immunoglobulin Therapy) |
| Bisphosphonates (pamidronate 1 mg/kg every 4 months) for osteoporosis or fractures | PMID 33042920; PMID 27789416 | No exact NCIT term ("Bisphosphonate Therapy", NCIT:C198585, is the closest) |
| Liver transplantation for refractory liver failure | No SOPH‑specific outcome data were retrieved | NCIT:C15271 (Liver Transplantation) |
| Low‑vision support and orthopaedic or cervical spine care | PMID 26286438 (cervical instability) | — |

- **Growth hormone:** Patients have normal GH secretion (PMID 20577004). No trial data on GH treatment were retrieved.
- **Gene, cell and RNA therapies; clinical trials; pharmacogenomics:** None found.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling (NCIT:C15240, Genetic Counseling). Carrier testing in Yakut families and communities. Prenatal or preimplantation testing for known familial variants. These are standard options for autosomal recessive conditions; no SOPH‑specific guideline was found.
- **Secondary prevention:** Early recognition through a blood smear and fundoscopy, then molecular confirmation.
- **Tertiary prevention:**
  - A fever emergency plan with early antipyretics and glucose (PMID 26541327).
  - Immunological screening, with IVIG if needed (PMID 33042920).
  - Bone density monitoring.
  - Cervical spine assessment (PMID 26286438).
- **Vaccination:** No specific guidance was retrieved. Preventing infections plausibly reduces fever triggers, but this is inferred.

---

## 14. Other species and natural disease

- No naturally occurring NBAS disease in animals was found. OMIA was not queried successfully, so this is unconfirmed.
- NBAS is evolutionarily conserved:
  - Yeast has Dsl3p/Sec39p (PMID 19369418).
  - *C. elegans* (NCBITaxon:6239) has smgl‑1, an NMD factor essential for viability.
  - Zebrafish (NCBITaxon:7955) has nbas (PMID 32616520 and references therein).
- Zoonotic transmission does not apply.

---

## 15. Model organisms

| Model | Findings | Source |
|---|---|---|
| Zebrafish *nbas* knockout and patient‑specific missense lines (NCBITaxon:7955) | Knockout larvae showed "delayed operculum development, reduced bone ossification" and Meckel's cartilage defects. Missense larvae were milder. Compound heterozygotes had opposing phenotypes (accelerated operculum development). Conclusion: "different nbas variants differentially affect skeletal development." This models skeletal and osteogenesis imperfecta features. Eye and neutrophil features were not reported in the abstract. | *Bone* 2026, 118129, PMID 42869115 |
| Zebrafish morphants and *C. elegans* RNAi | Nbas is required for NMD of transcripts with premature stop codons | Longman lab, cited in PMID 32616520 |
| Patient fibroblasts (human, in vitro) | Reduced NBAS and p31; heat sensitivity; ER stress, ROS and apoptosis at 40 °C; reduced collagen | PMID 26073778, PMID 26541327, PMID 42358045, PMID 27789416 |
| iPSC lines | DHMCi004‑A from an ILFS2 patient (PMID 30772683); another ILFS2 compound‑heterozygous line (PMID 42872358). None from SOPH patients was found. | Europe PMC titles |
| Mouse (NCBITaxon:10090) | No Nbas knockout model was found in the searches. MGI and IMPC were not checked directly. | — |

**Limitations:** No model reproduces optic atrophy or the Pelger‑Huët anomaly. The models mostly carry ILFS2 or osteogenesis imperfecta‑type variants rather than p.Arg1914His.

---

## Key references

- Maksimova N et al. 2010. *J Med Genet* 47:538–548. PMID 20577004. https://pmc.ncbi.nlm.nih.gov/articles/PMC2921285/
- Maksimova N et al. 2016. *Russ J Genet* 52:1086–1093. DOI 10.1134/S1022795416090106. https://journals.rcsi.science/1022-7954/article/view/187942
- Origins of SOPH syndrome: 93 Yakut patients. 2023. *Clin Genet* 103:625–635. PMID 36843433. DOI 10.1111/cge.14319
- Staufner C et al. 2020. *Genet Med* 22:610–621. PMID 31761904.
- Staufner C et al. 2016. *J Inherit Metab Dis* 39:3–16. PMID 26541327.
- Haack TB et al. 2015. *Am J Hum Genet* 97:163–169. PMID 26073778. https://pmc.ncbi.nlm.nih.gov/articles/PMC4572578
- Segarra NG et al. 2015. *Am J Med Genet A* 167A:2902–2912. PMID 26286438.
- Balasubramanian M et al. 2017. *Bone* 94:65–74. PMID 27789416.
- Khoreva A et al. 2020. *Front Pediatr* 8:577. PMID 33042920. https://pmc.ncbi.nlm.nih.gov/articles/PMC7522312/
- Aoki T et al. 2009. *Mol Biol Cell* 20:2639–2649. PMID 19369418.
- Longman D et al. 2020. *Genes Dev* 34:1075–1088. PMID 32616520.
- Fever‑induced liver failure and NAC. 2026. *Liver Int* 46:e70762. PMID 42358045.
- Zebrafish NBAS osteogenesis imperfecta models. 2026. *Bone* 118129. PMID 42869115.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 25 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26541327` *(abstract only)*: "the first disease linked to a primary defect of retrograde transport"
  - closest text in source: "NBAS deficiency is the first disease related to a primary defect of retrograde transport"
- `PMID:33042920` *(abstract only)*: "There is no standardized treatment for NBAS‑deficient patients"
  - closest text in source: "Results: We report three Russian patients with compound heterozygous mutations of the NBAS gene who had combined immunodeficiency characterized by hypogammaglobulinemia, low T-cells, and near-absent B-cells, along with liver disease, skeletal dysplasia, optic-nerve atrophy, and dysmorphic features"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 40 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:7955` (2 mentions) - the report calls it "Zebrafish", "Zebrafish *nbas* knockout and patient‑specific missense lines"; NCBITaxon calls it **Danio rerio**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:6239` (1 mention) - the report calls it "C. elegans"; NCBITaxon calls it **Caenorhabditis elegans**, and lists "Rhabditis elegans" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:7955` - called "Zebrafish", "Zebrafish *nbas* knockout and patient‑specific missense lines"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614800` (1 mention)
- `ORPHA:391677` (1 mention)