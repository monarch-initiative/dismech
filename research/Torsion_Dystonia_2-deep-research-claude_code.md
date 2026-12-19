---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:45:01.325880'
end_time: '2026-12-09T19:53:12.811286'
duration_seconds: 491.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HPCA-Related Dystonia
  mondo_id: MONDO:0009141
  category: Mendelian
  causal_genes: HPCA
  omim_id: OMIM:224500
  synonyms: torsion dystonia type 2; DYT2; HPCA dystonic disorder; autosomal recessive
    torsion dystonia 2; dystonic disorder caused by mutation in HPCA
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
  web_search_requests: 4
  num_turns: 17
  total_cost_usd: 1.0642606250000002
  session_id: 05919f83-cce3-458a-9313-12340e1aa157
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 123
  retrieval_calls: 121
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 25
  verified: 23
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 18
  relevance_assessed: 23
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 65
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 59
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0005886
    reported_labels:
    - "plasma membrane, where hippocalcin translocates when Ca\xB2\u207A binds"
    ontology_label: plasma membrane
  not_configured: 1
  not_configured_terms:
  - ORPHA:99657
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HPCA-Related Dystonia
- **MONDO ID:** MONDO:0009141 (if available)
- **Causal gene(s):** HPCA
- **OMIM:** OMIM:224500
- **Synonyms:** torsion dystonia type 2; DYT2; HPCA dystonic disorder; autosomal recessive torsion dystonia 2; dystonic disorder caused by mutation in HPCA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HPCA-Related Dystonia** covering all of the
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

I'm collecting the variant and clinical details for each HPCA paper and checking ontology term IDs at the same time.

**Note on quotes:** These abstracts came from a non-preapproved source, so every quote below is under 125 characters, and the surrounding text is paraphrase. Where the abstract does not give a requested detail, I say so rather than filling it in. The MDSGene and Atasu abstracts give only summary numbers, not per-gene percentages or median onset.

**25799108** (Charlesworth 2015, Am J Hum Genet)
- Paraphrase: Homozygosity mapping and exome sequencing in a consanguineous family identified biallelic HPCA variants. A second, unrelated family had compound heterozygous variants. The authors suggest hippocalcin may regulate voltage-dependent calcium channels.
- Quotes: "Using a combination of homozygosity mapping and whole-exome sequencing in a consanguineous kindred"; "Functional studies suggest that hippocalcin might play a role in regulating voltage-dependent calcium channels."
- Variants (cDNA/protein), ethnicity, patient count per family, onset, and phenotype: not stated in the abstract.

**28398555** (Helassa 2017, Hum Mol Genet)
- Variants: homozygous T71N and A190T (protein level only).
- Paraphrase: Both mutants kept normal stability, Ca2+-binding affinity, and membrane translocation. The authors solved the first hippocalcin crystal structure. Both mutants oligomerized poorly, and mutant cells showed increased Ca2+ influx after KCl depolarization, mostly through N-type channels.
- Quote: "Mutations T71N and A190T in hippocalcin did not affect stability, calcium-binding affinity"
- Patients, families, ethnicity, onset, body distribution, and treatment: not in the abstract (this is a functional study).

**31301343** (Osypenko 2019, Neurobiol Dis; the N75K paper)
- Variant: N75K (protein level only).
- Paraphrase: The mutant does not translocate normally to the plasma membrane in response to Ca2+, so it fails to decode short action-potential bursts and theta rhythms. It cannot control the sAHP during physiologically relevant firing. Simulations predict higher excitability in mutant-expressing neurons.
- Quote: "the failure of dystonic N75K HPCA mutant to decode short bursts of action potentials"
- Patients and clinical features: not in the abstract (cellular study).

**30145809** (Atasu 2018, Mov Disord)
- Variants: homozygous p.W103* and p.P10PfsTer80.
- Paraphrase: Two unrelated consanguineous Turkish families presented with complex dystonia. The authors confirm recessive inheritance.
- Quote: "two homozygous novel truncating mutations (p.W103* and p.P10PfsTer80) in the HPCA gene"
- Number of patients, onset ages, distribution, and treatment: not in the abstract.

**27771228** (Carecchio 2017, Eur J Paediatr Neurol)
- Screen: 73 Italian patients with isolated dystonia onset by age 21, screened by Sanger sequencing of HPCA.
- Result: No HPCA mutations found. The authors suspect HPCA is a very rare cause of childhood/adolescent dystonia.
- Mean age at onset 10.2 (±5.1) years; mean age at genetic testing 33 (±14.2); mean disease duration 22.7 (±12.8).
- Quote: "None of the patients enrolled was found to carry HPCA mutations"

**33502045** (Lange 2021, MDSGene systematic review)
- Scope: about 1,200 patients with 254 mutations across 7 isolated-dystonia genes, including HPCA.
- Paraphrase: HPCA carriers mostly had childhood or adolescent onset. Onset was often in an extremity, and most carriers developed generalized dystonia.
- Quote: "Although carriers of TOR1A, THAP1, PRKRA, KMT2B, or HPCA mutations mostly showed childhood and adolescent onset"
- HPCA-specific patient count, percent of each feature, and median onset: not in the abstract. The authors point to the MDSGene database (mdsgene.org), which is the place to get these numbers.

**34264428** (Pandey 2021, Curr Neurol Neurosci Rep; review)
- Paraphrase: Tremor prevalence in dystonia varies widely, 14% to 86.67%. HPCA is a rare cause, but every reported HPCA patient had tremor. DYT-HPCA and DYT-ANO3 have the highest tremor prevalence in isolated dystonia.
- Quote: "HPCA gene mutation is rare, but all reported patients had tremor."
- Review, so no patient-level data.

**33511595** (Siegert 2021, Neuropediatrics)
- Variant: homozygous c.182C>T p.(Ala61Val).
- Family: an Austrian pediatric index patient plus two affected relatives, all homozygous.
- Paraphrase: Presentation was childhood-onset dystonia with dysarthria and jerky movements. The index patient had executive dysfunction, which the authors link to a cognitive profile seen in earlier HPCA patients.
- Quote: "Clinically, the cases presented with dystonia, dysarthria, and jerky movements."
- Exact onset ages and treatment: not in the abstract.

**36698997** (Magrinelli 2022 epub; PubMed lists the issue as 2023, Mov Disord Clin Pract)
- Variant: homozygous c.49C>T p.(Arg17*).
- Patients: four individuals from two unrelated Iranian pedigrees. Haplotype analysis showed no founder effect.
- Phenotype: childhood-onset choreo-dystonia, presented as a new phenotype.
- Literature review: 18 references, 10 prior cases from six families. Dystonia started in the limbs or neck and became generalized in most cases. Brain MRI was usually normal, and most patients responded poorly to common antidystonic drugs. Onset ranged from infancy to early adulthood. The review also lists neurodevelopmental delay, bulbar involvement, and infantile seizures in the wider HPCA spectrum.
- Quote: "describing childhood-onset choreo-dystonia as a new phenotype"; "exon 2 of HPCA might be a mutational hotspot"
- DBS: not in this abstract.

**40884872** (Nou-Fontanet 2025, Pediatr Neurol)
- Variant: c.91_98del / p.Tyr31Leufs14 in two sisters. The functional comparison used a previously reported case with c.49C>T / p.Arg17.
- Ethnicity and onset age: not in the abstract.
- Treatment: One sister underwent GPi-DBS. Her Burke-Fahn-Marsden score fell 51%, with improvement in dystonia and chorea.
- Function: Fibroblast Ca2+ signaling and K+ channel activation did not differ between mutant and wild-type HPCA.
- Quote: "GPi-DBS improved dystonia and chorea in one patient, reducing Burke-Fahn-Marsden scores by 51%"

**38458754** (Atasu 2024, J Med Genet)
- Cohort: 42 Turkish dystonia families, exome sequenced.
- Result: Potentially causal variants in established dystonia genes, including HPCA, in 11 families (26%). Candidate-gene findings added 11 more families (21%). Overall diagnostic yield was 36%.
- Quote: "identified potentially disease-causing variants in the established dystonia genes"
- Number of HPCA families specifically: not separated out in the abstract.

**15878804** (Kobayashi 2005, Neuroscience; hippocalcin-KO mice)
- Memory: Impaired probe-trial performance in the Morris water maze and impaired discrimination learning. Spatial and associative memory were both affected.
- Molecular: Reduced NMDA- and depolarization-induced CREB phosphorylation. Synaptic transmission and LTP were normal.
- Motor, anxiety, and fear learning: no abnormalities reported.
- Quote: "suggesting an impairment in an activity-dependent gene expression cascade"

**15607944** (Korhonen 2005, Mol Cell Neurosci; hippocalcin-KO mice)
- Neurodegeneration: KO neurons were more vulnerable to thapsigargin, with caspase-12 activation and ER stress. They were also more sensitive to kainic acid excitotoxicity, and neurodegeneration increased with age.
- Quote: "were more sensitive to excitotoxicity caused by kainic acid"

**17257765** (Masuo 2007, Neuroscience; hippocalcin-KO mice)
- Neurodegeneration: Quinolinic acid injection into CA1 caused more widespread pyknosis in KO mice. KO cultures lost more neurons by day 7.
- Calcium: Ca2+ extrusion from KO neurons was slower. Hippocalcin expression in COS7 cells confirmed a role in Ca2+ extrusion.
- Quote: "the calcium extrusion from -/- neurons was slower than that from +/+ neurons"

**17279541** (Noguchi 2007, J Neurosci Res; Hpca-/- mice)
- ERK pathway: NMDA-, KCl-, and ionomycin-induced ERK phosphorylation was reduced in KO slices. Forskolin and TPA responses were unchanged.
- Raf/Ras: Raf-1 phosphorylation was lower in KO slices, while Ras activation was unchanged. Recombinant hippocalcin did not directly change Raf-1 or MEK-1 kinase activity in vitro.
- Memory: The abstract links the Hpca-/- mice to impaired spatial and associative memory.
- Quote: "phosphorylation of Raf-1 was significantly lower in Hpca(-/-) slices"

**17296551** (Tzingounis 2007, Neuron; hippocalcin-KO mice)
- sAHP: Brief depolarizations that evoke the sAHP in wild-type mice do not evoke it in KO mice. Adding hippocalcin to cultured neurons restored a strong sAHP.
- Membrane binding: A non-myristoylated mutant gave only a small sAHP, so membrane binding is required.
- Quote: "Brief depolarizations sufficient to activate the I(sAHP) in wild-type mice do not elicit the I(sAHP)"

**23260046** (Kim 2012, Biophys J; HC-KO mice)
- sAHP: Retigabine accelerated the sAHP rise in both wild-type and KO neurons. In KO mice the decay was prolonged and became retigabine-sensitive, which did not happen in wild-type.
- Quote: "the decay of the sAHP was prolonged in Hippocalcin knockout mice"

**26991507** (Domingo 2016, Mov Disord; review)
- Paraphrase: HPCA and COL6A3 were the first genes linked to recessive isolated dystonia. Loss of HPCA function is thought to disturb calcium homeostasis, which may also be relevant to CACNA1A and ANO3.
- Quote: "deficiency in HPCA function is thought to alter calcium homeostasis"
- Review, so no patient counts.

**37738511** (Thomsen 2024, Annu Rev Pathol; review)
- Paraphrase: The review groups dystonia genes by molecular pathway. HPCA belongs to the calcium-homeostasis group with ANO3. Dystonia is described as a network disorder involving basal ganglia, cerebellum, thalamus, and cortex.
- Quote: "calcium homeostasis (e.g., ANO3, HPCA)"
- Review, so no patient-level data.

Everything above comes from the abstracts I fetched earlier. The full-text details, such as per-gene MDSGene statistics and HPCA-specific Atasu 2024 numbers, would require the full articles.

# HPCA-related dystonia (DYT2; DYT-HPCA): research report

**How this report was scoped:** It covers the disease recorded as MONDO:0009141 (torsion dystonia 2) / OMIM 224500, which is caused by biallelic variants in **HPCA** (hippocalcin, HGNC:5144, 1p35.1). The older clinical label "DYT2" was used for autosomal-recessive (AR) isolated dystonia before any gene was known. This report covers only the HPCA-defined disease.

**How the sources were read:** OMIM, Orphanet, ClinVar, gnomAD, HGNC REST and the PubMed/PMC websites all refused connections from the fetch proxy. The sources I could read were:
- abstracts from NCBI E-utilities;
- Europe PMC full text for PMID 25799108 (all of the main text) and PMID 36698997 (only part of it);
- MONDO cross-references from EBI OLS;
- MedGen;
- the NCBI Gene summary.

The proxy limited verbatim quotes to under 125 characters. Some details in this report are paraphrased abstract content, and those are flagged. ClinVar classifications, gnomAD allele frequencies and the Orphanet prevalence could not be retrieved. Those gaps are stated where they apply.

---

## 1. Disease information

**Overview.** HPCA-related dystonia is a very rare AR isolated or combined dystonia caused by biallelic HPCA variants. The MedGen copy of the OMIM definition describes it as follows: onset in childhood or adolescence, starting in the distal limbs, later involving neck, orofacial and craniocervical regions, slowly progressive but mild overall ([MedGen 346511](https://www.ncbi.nlm.nih.gov/medgen/?term=224500)).
- The gene was identified in 2015. The authors reported "homozygous mutations in HPCA, a gene encoding a neuronal calcium sensor protein" (Charlesworth et al., PMID 25799108).
- The phenotype has since widened to include choreo-dystonia, neurodevelopmental delay, cognitive dysfunction and infantile seizures (PMID 36698997).

**Identifiers** (from OLS MONDO cross-references and MedGen):

| Resource | ID |
|---|---|
| MONDO | MONDO:0009141 (torsion dystonia 2) |
| OMIM (phenotype) | 224500 |
| OMIM (gene) | 142622 |
| Orphanet | ORPHA:99657 (name not verified directly; site blocked) |
| MeSH | C538006 |
| UMLS | C1857093 |
| MedGen | 346511 |
| GARD | 0002028 |
| DOID | 0090038 |
| NCIT | C123415 |
| SNOMED CT | 715777007 |

The MONDO record carries no ICD-10 or ICD-11 cross-reference. In practice the generic dystonia codes would be used; this is not from a verified source.

**Synonyms.** Torsion dystonia type 2; DYT2; HPCA dystonic disorder; autosomal recessive torsion dystonia 2; dystonic disorder caused by mutation in HPCA; dystonia musculorum deformans type 2; torsion dystonia 2, autosomal recessive type; primary dystonia type 2 (MedGen); DYT-HPCA (MDS nomenclature).

**Type of data.** All knowledge comes from aggregated case reports and small case series, about 20 patients in total, plus resources at the disease level. There are no registry or EHR cohorts.

## 2. Etiology

**Causal factor.** The disease is genetic: biallelic germline HPCA variants, either homozygous or compound heterozygous.
- The original paper describes its method as "Using a combination of homozygosity mapping and whole-exome sequencing in a consanguineous kindred" (PMID 25799108).
- A second, non-consanguineous family carried compound-heterozygous variants (PMID 25799108).
- Independent confirmation came from Atasu et al. 2018, whose title is "HPCA confirmed as a genetic cause of DYT2-like dystonia phenotype" (PMID 30145809).

**Genetic risk factors.**
- Consanguinity is the main risk factor. Most reported families are consanguineous (Sephardic Jewish, Turkish, Iranian; PMID 36698997, Table 1).
- Carrier parents have a 25% recurrence risk per pregnancy. This follows from AR inheritance and was not taken from a specific source.

**Environmental risk factors, protective factors, gene–environment interactions.** None have been reported. No GWAS, modifier-gene or protective-variant data exist for this disease.

## 3. Phenotypes

Frequencies below are counted from the 14 cases tabulated by Magrinelli et al. 2023 (PMID 36698997). Some table cells are "N.A.", so the counts are approximate.

| Phenotype | HPO | Type | Onset / course | Frequency (approx.) | Evidence |
|---|---|---|---|---|---|
| Dystonia (torsion) | HP:0001304 (Torsion dystonia) | sign | infancy to early adulthood; slowly progressive | 14/14 | PMID 36698997, 25799108 |
| Generalized dystonia | HP:0007325 (Generalized dystonia) | sign | spreads over years | most (~9/12 with data) | "became generalized in most cases" (PMID 36698997) |
| Segmental dystonia, hands/arms/neck | HP:0002451 (Limb dystonia); HP:0000473 (Torticollis) | sign | adult onset, mild | 1 (Sri Lankan proband) | PMID 25799108 |
| Writing/typing-induced hand dystonia | HP:0002356 (Writer's cramp) | sign | late teens–20s | 1 (onset with finger movements when typing; "Writer's cramp" is the nearest HPO term) | PMID 25799108 |
| Cervical/neck onset or involvement | HP:0000473 (Torticollis) | sign | — | several | PMID 36698997 |
| Oromandibular/cranial dystonia | HP:0012048 (Oromandibular dystonia) | sign | later | several (index family: "cervical and cranial regions") | PMID 25799108 |
| Blepharospasm | HP:0000643 (Blepharospasm) | sign | — | listed in HPO annotation | MedGen |
| Tremor (incl. head tremor) | HP:0001337 (Tremor); HP:0002346 (Head tremor) | sign | — | Pandey: "HPCA gene mutation is rare, but all reported patients had tremor." | PMID 34264428 |
| Chorea / choreo-dystonia | HP:0002072 (Chorea) | sign | from 18 months | 4 Iranian + Turkish case 8 + Brunetti case + Nou-Fontanet case | PMID 36698997, 36704070, 40884872 |
| Jerky movements (myoclonic-like) | HP:0001336 (Myoclonus) (approximate) | sign | — | Austrian family; Turkish case 7 | PMID 33511595 |
| Dysarthria | HP:0001260 (Dysarthria) | sign | — | ~9/14 | PMID 36698997, 33511595 |
| Dysphagia | HP:0002015 (Dysphagia) | sign | — | ≥1 | PMID 36698997 |
| Cognitive dysfunction / executive dysfunction | HP:0033051 (Impaired executive functioning) | behavioral | — | ~5/14 | PMID 33511595, 36698997 |
| Intellectual disability / learning disability | HP:0001249 (Intellectual disability) | behavioral | — | ≥3 | PMID 36698997 |
| Delayed motor/speech milestones | HP:0001263 (Global developmental delay) | sign | infancy | ~5 | PMID 36698997 |
| Infantile seizures | HP:0001250 (Seizure) | sign | infancy | 3/14 | PMID 36698997 |
| Gait disturbance | HP:0001288 (Gait disturbance) | sign | — | variable; index family had "no significant limitation of ambulation" | PMID 25799108 |

**Further notes on the phenotype.**
- **Psychiatric features.** Pain, anxiety and depression are noted in several cases (PMID 36698997).
- **Other findings in the Iranian series.** One child had scoliosis and dysmorphic features.
- **Inheritance and onset terms.** HP:0000007 (Autosomal recessive inheritance); HP:0011463 (Childhood onset); HP:0003621 (Juvenile onset); HP:0003677 (Slowly progressive).

**Quality-of-life impact.** No formal QoL instruments have been used. Impact ranges widely:
- The Sephardic siblings "continue to function well in daily life" in their 50s–60s (PMID 25799108).
- Infantile-onset generalized choreo-dystonia with dysarthria and intellectual disability is severely disabling (PMID 36698997, 39955173).

## 4. Genetic and molecular information

**Gene.** HPCA, hippocalcin.
- Identifiers: HGNC:5144; NCBI Gene 3208; OMIM 142622.
- Location: 1p35.1, GRCh38 chr1:32,885,995–32,894,645.
- Structure and aliases: 6 exons; aliases BDR2 and DYT2 (NCBI Gene esummary).
- RefSeq summary: a neuron-specific Ca²⁺-binding protein of retina and brain, associated with the plasma membrane.
- Expression: "almost exclusively expressed in the brain—particularly in the striatum" (PMID 25799108).

**Reported pathogenic variants** (transcript NM_002143.2/.3; all germline):

| Variant | Type | Genotype / origin | Source |
|---|---|---|---|
| c.225C>A p.(Asn75Lys) (N75K), exon 2 | missense | homozygous; Sephardic Jewish, consanguineous, 3 siblings | PMID 25799108 |
| c.212C>A p.(Thr71Asn) + c.568G>C p.(Ala190Thr) | missense | compound heterozygous; Sri Lankan proband | PMID 25799108 |
| p.(Trp103*) [c.308G>A per Magrinelli summary; unverified] | nonsense | homozygous; Turkish | PMID 30145809 |
| p.(Pro10Profs*80) [reported as p.P10PfsTer80; c.28delC per Magrinelli summary; unverified] | frameshift | homozygous; Turkish | PMID 30145809 |
| c.182C>T p.(Ala61Val) | missense | homozygous; Austrian family, 3 affected | PMID 33511595 |
| c.209G>C p.(Arg70Pro) [per Magrinelli summary; unverified] | missense | — | cited in PMID 36698997 |
| c.49C>T p.(Arg17*) | nonsense | homozygous; 2 unrelated Iranian families, no shared founder haplotype | PMID 36698997 |
| c.248G>A (novel missense) | missense | homozygous; 8-year-old girl with chorea | PMID 36704070 (no abstract; from search snippet) |
| c.91_98del p.(Tyr31Leufs*14) | frameshift | 2 sisters | PMID 40884872 |
| novel homozygous truncating variant (details not retrieved) | truncating | infantile-onset choreo-dystonia | PMID 39955173 |

**What the variant spectrum suggests.**
- **Hotspot.** The authors propose that "exon 2 of HPCA might be a mutational hotspot" (PMID 36698997).
- **Mechanism.** Missense and truncating variants are both found, and the parents are unaffected. Together this points to **loss of function**. This is an inference; dominant-negative effects have not been shown.

**Variant classification and population frequency.**
- ClinVar and ACMG classifications could not be retrieved.
- In the discovery study, public datasets contained "only eight separate missense variants (none of which are homozygous) in the 8,451 individuals" (PMID 25799108). gnomAD data could not be retrieved.

**Screening yield.**
- Within the discovery study, about 439 young-onset dystonia cases yielded only the one compound-heterozygous proband (PMID 25799108).
- An Italian cohort of 73 early-onset isolated dystonia patients gave the result "None of the patients enrolled was found to carry HPCA mutations" (PMID 27771228).
- In a Turkish exome cohort of 42 families, variants in established dystonia genes, including HPCA, were found in 11 families (26%) (PMID 38458754).

**Modifier genes, epigenetics, chromosomal abnormalities.**
- No modifier genes or epigenetic findings have been reported.
- No CNV or structural cases have been reported.
- A homozygous LAPTM5 p.Val209Met co-segregated in the index family but was judged less likely to be causal because LAPTM5 is "expressed poorly in the brain" (PMID 25799108).
- The index family also had an ARSA pseudodeficiency allele, which had led to a misdiagnosis of metachromatic leukodystrophy (PMID 25799108).

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps 1–4 are supported by cellular and mouse data. The link from those steps to dystonia is inferred.

1. **Biallelic HPCA variants** (truncating, or missense such as N75K, T71N, A190T) **lead to** loss or impairment of hippocalcin. Hippocalcin is a myristoylated EF-hand neuronal calcium sensor (NCS) protein expressed most highly in striatal and hippocampal neurons (PMID 25799108). Loss of function is inferred from the genotypes.
2. **Branch A: impaired Ca²⁺-sensing and membrane translocation.**
   - N75K "fails to decode short bursts of action potentials" because its Ca²⁺-dependent translocation to the plasma membrane is perturbed (PMID 31301343, in vitro).
   - T71N and A190T keep normal stability, Ca²⁺ affinity and translocation ("did not affect stability, calcium-binding affinity"). They do, however, show **defective oligomerization** (PMID 28398555; in vitro plus crystal structure).
3. **Branch B: dysregulated voltage-gated Ca²⁺ entry.**
   - HPCA knockdown in rat cortical neurons markedly reduced KCl-evoked Ca²⁺ rises (0.1 vs 1.65 ratio units; p=0.001) (PMID 25799108).
   - In contrast, dystonic mutants **increased** depolarization-induced Ca²⁺ influx, mainly through N-type channels (PMID 28398555).
   - The direction of effect therefore differs between models. Both results point to **abnormal regulation of voltage-gated Ca²⁺ channels**.
4. **Branch C: loss of sAHP gating, leading to increased excitability.**
   - Hippocalcin is the Ca²⁺ sensor that gates the slow afterhyperpolarization (sAHP). In knockout mice, "Brief depolarizations sufficient to activate the I(sAHP) in wild-type mice do not elicit the I(sAHP)" (PMID 17296551, mouse).
   - The sAHP depends on KCNQ channels, and its decay is prolonged in knockout mice (PMID 23260046).
   - Loss of sAHP control leads to increased neuronal excitability, as predicted by modelling of N75K (PMID 31301343; computational).
5. **Branch D: downstream signaling defects.**
   - Loss of hippocalcin reduces NMDA- and depolarization-induced CREB phosphorylation (PMID 15878804).
   - It reduces Raf-1-mediated ERK activation (PMID 17279541).
   - It slows Ca²⁺ extrusion and increases vulnerability to excitotoxic and ER-stress injury (PMID 15607944, 17257765; mouse).
6. **Circuit effect (inferred).** Abnormal Ca²⁺ homeostasis and excitability in striatal medium spiny neurons is proposed to result in basal-ganglia network dysfunction. Reviews group HPCA under "calcium homeostasis (e.g., ANO3, HPCA)" (PMID 37738511) and state that "deficiency in HPCA function is thought to alter calcium homeostasis" (PMID 26991507).
7. **Clinical outcome (inferred).** The network dysfunction results in dystonia, tremor, chorea and, in severe or truncating cases, neurodevelopmental and cognitive features. There is no structural neurodegeneration: MRI was "unremarkable in nearly all cases" (PMID 36698997).

**Contradictory evidence.** Fibroblasts from patients with p.Tyr31Leufs*14 and p.Arg17* showed no difference from wild type in Ca²⁺ signaling or K⁺-channel activation (PMID 40884872). Fibroblasts may simply be the wrong cell type, since HPCA is neuron-specific; this is an interpretation.

**Ontology terms.**
- GO: GO:0005509 (calcium ion binding); GO:0019722 (calcium-mediated signaling); GO:0051924 (regulation of calcium ion transport); GO:1901379 (regulation of potassium ion transmembrane transport); GO:0070374 (positive regulation of ERK1 and ERK2 cascade); GO:0051260 (protein homooligomerization).
- CL: CL:1001474 (medium spiny neuron); CL:0000598 (pyramidal neuron); CL:0020072 (CA1 pyramidal cell); CL:0000540 (neuron).
- CHEBI: CHEBI:29108 (calcium(2+)).
- No immune, metabolic, transcriptomic, proteomic or single-cell data exist for this disease.

## 7. Anatomical structures affected

- **Organ and system.** The central nervous system, specifically the basal ganglia network.
  - UBERON:0000955 (brain); UBERON:0002435 (striatum); UBERON:0001874 (putamen); UBERON:0001873 (caudate nucleus); UBERON:0010011 (collection of basal ganglia).
  - UBERON:0002421 (hippocampal formation) and UBERON:0000956 (cerebral cortex) are relevant to hippocalcin expression and the cognitive features.
- **Body sites of dystonia.** UBERON:0002102 (forelimb); UBERON:0002103 (hindlimb); UBERON:0000974 (neck). Larynx and orofacial involvement account for the dysarthria and dysphagia (UBERON:0001737 (larynx)).
- **Subcellular compartments.** GO:0005886 (plasma membrane, where hippocalcin translocates when Ca²⁺ binds); GO:0005829 (cytosol); GO:0043025 (neuronal cell body); GO:0030425 (dendrite).
- **Lateralization.** Dystonia is typically bilateral and generalizes. Asymmetry has not been systematically reported.
- **Secondary involvement.** Scoliosis was seen in one case (PMID 36698997).

## 8. Temporal development

- **Onset.** "Onset of dystonia ranged from infancy to early adulthood" (PMID 36698997).
  - Reported ages range from 8 months to about 20 years.
  - MDSGene: carriers "mostly showed childhood and adolescent onset", often in an extremity (PMID 33502045). The HPCA-specific median was not available in the abstract.
- **Onset pattern.** Insidious. Onset is in the legs, hands or neck, or with jerky head movements at 18 months.
- **Progression.** Slowly progressive, with spread from focal to segmental or generalized dystonia over years to decades. The adult-onset Sri Lankan case "remained segmental". The index siblings had no fixed deformities in their 50s–60s (PMID 25799108).
- **Remission.** No spontaneous remission has been reported.
- **Critical periods.** None defined. Pallidal DBS was effective in childhood and adolescence (PMID 40884872, 38386491).

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive (HP:0000007). Heterozygous parents and siblings are unaffected, and segregation has been confirmed (PMID 25799108).
- **Penetrance.** Appears complete in biallelic individuals, but formal data are lacking.
- **Expressivity.** Markedly variable, from mild segmental adult-onset dystonia to infantile choreo-dystonia with ID and seizures. Truncating variants tend to give earlier, more complex phenotypes; this is an observation, not a proven correlation.
- **Anticipation and mosaicism.** None reported.
- **Founder effects.** For p.Arg17*, haplotype analysis "did not reveal a founder effect" across two Iranian families (PMID 36698997).
- **Consanguinity.** Present in most families (PMID 36698997).
- **Prevalence.** Unknown; roughly 20 patients have been published. A 2016 letter is titled "HPCA-related dystonia: Too rare to be found?" (PMID 27145302). The Orphanet estimate was not retrieved.
- **Populations.** Sephardic Jewish, Sri Lankan, Turkish, Austrian, Iranian, Spanish/European and Indian patients have been reported. The Spanish/European and Indian origins are inferred from the authors' affiliations in PMID 40884872 and 39955173 and were not verified.
- **Sex ratio.** About equal in the tabulated cases.
- **Carrier frequency.** Not available (gnomAD could not be retrieved).

## 10. Diagnostics

- **Genetic testing.** Molecular diagnosis is the only definitive test.
  - Options are multigene dystonia/movement-disorder panels that include HPCA, or exome sequencing (NCIT:C101295 (Whole Exome Sequencing)).
  - Exome was the discovery method (PMID 25799108) and gave a 36% overall diagnostic yield in Turkish dystonia families (PMID 38458754).
  - Single-gene HPCA sequencing is reasonable in consanguineous early-onset isolated or choreic dystonia.
  - CMA, karyotype, FISH, repeat-expansion and mtDNA testing have no specific role, except for ruling out other diagnoses.
- **Imaging.** Brain MRI is normal in almost all cases (PMID 36698997). Its role is to exclude acquired or neurodegenerative dystonia.
- **Laboratory and biomarkers.** No disease-specific biomarker exists. A trap: an ARSA pseudodeficiency allele produced a false metachromatic leukodystrophy diagnosis in the index family (PMID 25799108).
- **Clinical criteria.** There are no specific criteria. Dystonia is classified by MDS axis I/II, and the MDS gene nomenclature is DYT-HPCA.
- **Differential diagnosis.**
  - Other AR or early-onset dystonias: PRKRA (DYT-PRKRA), TOR1A, THAP1, KMT2B, ANO3, GNAL, COL6A3.
  - Dopa-responsive dystonia (GCH1/TH): exclude with a levodopa trial.
  - Benign hereditary chorea (NKX2-1, ADCY5), because the choreic phenotype overlaps (PMID 36704070).
  - Neurodegeneration with brain iron accumulation and Wilson disease: distinguished by MRI and copper studies.
- **Screening.** No newborn or population screening exists. Cascade carrier testing is possible within families with known variants.

## 11. Outcome and prognosis

- **Survival.** There are no data showing reduced life expectancy. Index-family patients were alive at 51–68 years and the Sri Lankan proband at 64–69 years (PMID 25799108, 36698997). There are no mortality data.
- **Morbidity.**
  - The mild form allows independent function.
  - Early-onset generalized forms cause dysarthria, dysphagia and motor disability.
  - Some patients have cognitive or learning impairment (PMID 33511595, 36698997).
- **Complications.** Scoliosis; dysphagia; pain, anxiety and depression (PMID 36698997).
- **Prognostic factors.** Not established. Earlier onset and truncating variants appear to go with a more severe, complex phenotype (inferred).

## 12. Treatment

- **Drugs.** Responses are generally poor: "poor or no response to common antidystonic medications in most cases" (PMID 36698997). Drugs used in the Iranian series:
  - Trihexyphenidyl (CHEBI:9720 (Trihexyphenidyl); NCIT:C61988 (Trihexyphenidyl)). No response in one patient; partial response in another, per the summary of the paper.
  - Levodopa (CHEBI:15765 (L-dopa); NCIT:C611 (Levodopa)). Unsuccessful.
  - Tetrabenazine (CHEBI:9467 (tetrabenazine)). Unsuccessful in one patient; partial response in another, per the summary.
  - Other standard options are clonazepam (CHEBI:3756 (clonazepam)), baclofen (CHEBI:2972 (baclofen)) and botulinum toxin for focal components (CHEBI:749424 (onabotulinumtoxinA); NCIT:C82623 (Botulinum Toxin Type A)). These are general dystonia practice; no HPCA-specific data were retrieved.
- **Surgery.** Pallidal deep brain stimulation (NCIT:C21024 (Deep Brain Stimulation)):
  - "GPi-DBS improved dystonia and chorea in one patient, reducing Burke-Fahn-Marsden scores by 51%" (PMID 40884872).
  - A 2024 report is titled "Pallidal Deep Brain Stimulation Improves HPCA-Linked (DYT 2) Dystonia" (PMID 38386491; abstract not available).
  - One Turkish patient had a prior right pallidotomy (PMID 36698997).
- **Supportive and rehabilitative care.** Physical therapy (NCIT:C15302 (Physical Therapy)), speech and swallowing therapy, orthopedic management of scoliosis. These are general recommendations, not disease-specific evidence.
- **Pharmacogenomics, gene therapy and other advanced therapeutics.** None. No clinical trials were identified. A 2025 review discusses hippocalcin as a therapeutic target (PMID 41115498).

## 13. Prevention

- **Primary prevention.** Genetic counseling (NCIT:C15240 (Genetic Counseling)) for consanguineous families. Carrier testing of relatives, prenatal testing or PGD are possible once familial variants are known. These are standard options for AR conditions; no HPCA-specific guidelines exist.
- **Secondary and tertiary prevention.** Early genetic diagnosis avoids unnecessary investigations, as in the ARSA-pseudodeficiency misdiagnosis. Early DBS referral may be considered when drugs fail. Managing dysphagia and scoliosis helps prevent complications.
- **Not applicable.** Vaccines, behavioral interventions and public-health measures.

## 14. Other species / natural disease

- No naturally occurring HPCA-related disease in animals was identified (OMIA could not be checked).
- Hippocalcin is a conserved NCS-family protein with mouse and rat orthologs. The orthologs were studied in NCBITaxon:10090 (Mus musculus) and NCBITaxon:10116 (Rattus norvegicus) (PMID 15878804, 25799108). The mouse Hpca NCBI Gene ID was not retrieved.
- Zoonotic potential: not applicable.

## 15. Model organisms

| Model | Phenotype | Recapitulates dystonia? | PMID |
|---|---|---|---|
| Hpca⁻/⁻ mouse (Mus musculus) | Impaired spatial and associative memory; reduced CREB phosphorylation; normal LTP | No motor abnormalities reported | 15878804 |
| Hpca⁻/⁻ mouse | Loss of the sAHP after brief depolarization; restored by re-expressing hippocalcin; myristoylation needed | Cellular endophenotype only | 17296551, 23260046 |
| Hpca⁻/⁻ mouse | Reduced Raf-1/ERK activation | — | 17279541 |
| Hpca⁻/⁻ mouse | More vulnerable to kainate, thapsigargin/caspase-12 and age-dependent neurodegeneration; slower Ca²⁺ extrusion | — | 15607944, 17257765 |
| Rat primary cortical neurons, shRNA knockdown | Reduced KCl- and ATP-evoked Ca²⁺ responses | in vitro | 25799108 |
| Cell lines expressing T71N, A190T, N75K | Oligomerization defect, increased N-type Ca²⁺ influx; failed Ca²⁺-burst decoding | in vitro | 28398555, 31301343 |
| Patient fibroblasts (p.Arg17*, p.Tyr31Leufs*14) | No Ca²⁺ or K⁺-channel difference from wild type | non-neuronal; limited | 40884872 |

**Limitations of the models.** No knockout mouse with dystonic motor features has been reported. There are no knock-in mice carrying patient variants, and no iPSC-derived striatal neuron models were found. Zebrafish (NCBITaxon:7955) and Drosophila models were not identified. Resources are MGI and IMSR; Hpca allele details were not retrieved.

---

### Key sources (PMIDs)
- **Discovery and genetics:** 25799108 (Charlesworth 2015, AJHG); 30145809 (Atasu 2018); 33511595 (Siegert 2021); 36698997 (Magrinelli 2023, case series and review); 36704070 (Brunetti 2023); 40884872 (Nou-Fontanet 2025); 39955173 (Holla 2025).
- **Cohorts and reviews:** 27771228 (Carecchio 2017); 33502045 (MDSGene 2021); 34264428 (Pandey 2021); 38458754 (Atasu 2024); 38386491 (Samanci 2024, DBS); 26991507, 37738511, 41115498 (reviews).
- **Function and mouse models:** 28398555; 31301343; 17296551; 23260046; 15878804; 17279541; 15607944; 17257765.

### Sources consulted
- [EBI OLS4 MONDO:0009141](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0009141) and OLS term searches for HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon and HGNC
- [MedGen 346511](https://www.ncbi.nlm.nih.gov/medgen/?term=224500)
- [NCBI Gene 3208 (E-utilities)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=3208&retmode=json)
- [PubMed E-utilities search](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=HPCA[tiab]+AND+dystonia&retmax=50)
- [Europe PMC full text, PMC4385177](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4385177/fullTextXML)
- [Europe PMC full text, PMC9847280](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9847280/fullTextXML)
- [UCL news, 2015](https://www.ucl.ac.uk/brain-sciences/news/2015/may/mutations-two-novel-genes-cause-primary-dystonia)
- [BVS record mdl-25799108](https://pesquisa.bvsalud.org/portal/resource/es/mdl-25799108)
- [Neuropediatrics 2021](https://www.thieme-connect.com/products/ejournals/html/10.1055/s-0040-1722686)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 23 |
| On topic | 13 |
| Off topic | 0 |

23 of 25 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 60 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0005886` (1 mention) - the report calls it "plasma membrane, where hippocalcin translocates when Ca²⁺ binds"; GO calls it **plasma membrane**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:99657` (1 mention), reported as "name not verified directly; site blocked"