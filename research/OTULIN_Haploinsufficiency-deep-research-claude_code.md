---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T17:34:31.134679'
end_time: '2026-12-16T17:39:59.588678'
duration_seconds: 328.45
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: OTULIN Haploinsufficiency
  mondo_id: MONDO:0031030
  category: Mendelian
  causal_genes: OTULIN
  omim_id: OMIM:619986
  synonyms: IMD107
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
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 1.22117194
  session_id: 5b39f8dc-3326-437e-98d1-7defe9404382
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 93
  retrieval_calls: 91
  assistant_text_blocks: 6
citation_count: 22
reference_validation:
  total_references: 16
  verified: 15
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.062
  quotes_checked: 18
  quotes_valid: 15
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:35587511
  - PMID:41293556
  relevance_assessed: 15
  on_topic: 12
  unresolved_references:
  - DOI:10.1007/s10875-023-01630-4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 69
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 52
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0014912
    reported_labels:
    - autosomal recessive
    - Biallelic ORAS
    ontology_label: autoinflammation, panniculitis, and dermatosis syndrome, autosomal
      recessive
  - term_id: MONDO:0700338
    reported_labels:
    - autosomal dominant
    ontology_label: autoinflammation, panniculitis, and dermatosis syndrome, autosomal
      dominant
  labels_variant: 6
  not_configured: 2
  not_configured_terms:
  - OMIM:619986
  - DOID:0061076
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** OTULIN Haploinsufficiency
- **MONDO ID:** MONDO:0031030 (if available)
- **Causal gene(s):** OTULIN
- **OMIM:** OMIM:619986
- **Synonyms:** IMD107
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **OTULIN Haploinsufficiency** covering all of the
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

Two key papers are confirmed so far: Spaan 2022 (PMID 35587511) and van der Linden 2025 (PMID 41293556). Next I'm checking the case reports, the gene's function, mouse models and ontology terms.

I've started two background lookups, one for ontology IDs and one for PubMed abstracts. While they run, I'm checking the rest of the Spaan 2022 paper.

**Summary:** I could not read the article page for PMID 38129331 or the three articles 23708998, 27523608, and 35587511 directly. Those pages returned a browser-check interstitial (HTTP 203, "Enable cookies"), so I have no full abstracts. The OTULIN search page did load, and I got the title, year, and journal details for its first 10 results from it. Retrying those URLs would hit the same interstitial, so I did not retry. The "otulin heterozygous mice" search also returned the interstitial.

**1. PMID 38129331** (fetched from https://pubmed.ncbi.nlm.nih.gov/38129331/ and blocked; details below come from the search listing at https://pubmed.ncbi.nlm.nih.gov/?term=OTULIN+haploinsufficiency)
- Title: "OTULIN Haploinsufficiency-Related Fasciitis and Skin Necrosis Treated by TNF Inhibition."
- Authors (from listing): Arts RJW, van der Linden TJ, van der Made CI, Hendriks MMC, van der Heijden WA, de Mast Q, Schuurs-Hoeijmakers JHM, Simons A, Spaan AN, Mulders-Manders CM, van de Veerdonk FL.
- Journal: J Clin Immunol. 2023 Dec 22;44(1):10. Year: 2023.
- Abstract: not read in full. The listing snippet says the paper describes "an adult female with severe fasciitis and skin necrosis who carried a private, predicted deleterious missense mutation" in OTULIN in heterozygosity.
- OTULIN variant: the specific variant is not shown in the snippet, so I cannot report it.

**2. Search "OTULIN haploinsufficiency"** (https://pubmed.ncbi.nlm.nih.gov/?term=OTULIN+haploinsufficiency)
The page reports 18 results across 2 pages. Only page 1 (10 results) was read; page 2 was not fetched.
1. OTULIN haploinsufficiency predisposes to environmentally directed inflammation. PMID 38827742, 2024, Front Immunol.
2. Human OTULIN haploinsufficiency impairs cell-intrinsic immunity to staphylococcal alpha-toxin. PMID 35587511, 2022, Science.
3. Novel genotypes, phenotypes, and triggers in humans with OTULIN haploinsufficiency. PMID 41293556, 2025, J Hum Immun.
4. OTULIN Haploinsufficiency Causes Hyperinflammatory Responses to Infectious and Non-Infectious Triggers. PMID 38578307, 2024, J Clin Immunol.
5. OTULIN Haploinsufficiency-Related Fasciitis and Skin Necrosis Treated by TNF Inhibition. PMID 38129331, 2023, J Clin Immunol.
6. OTULIN deficiency: focus on innate immune system impairment. PMID 38774872, 2024, Front Immunol.
7. Failure to Close: An Unexpected Surgical Complication Reveals OTULIN Haploinsufficiency. PMID 40084498, 2025, ACR Open Rheumatol.
8. OTULIN-related conditions: Report of a new case and review of the literature using GenIA. PMID 38914362, 2024, Clin Immunol.
9. Cutaneous Tubercular Abscess in an Infant with OTULIN Haploinsufficiency. PMID 40711650, 2025, Indian J Pediatr.
10. OTULIN-related conditions: Report of a new case and review of the literature using GenIA. PMID 38712244, 2024, Res Sq (preprint, updated as PMID 38914362).

**3. Search "otulin heterozygous mice"** (https://pubmed.ncbi.nlm.nih.gov/?term=otulin+heterozygous+mice)
Blocked by the browser-check interstitial. No titles or PMIDs.

**4. Individual articles**
- **PMID 23708998:** blocked. No title or abstract.
- **PMID 27523608:** blocked. No title or abstract.
- **PMID 35587511:** title from the search listing is "Human OTULIN haploinsufficiency impairs cell-intrinsic immunity to staphylococcal alpha-toxin" (Spaan AN et al., Science 2022 Jun 17;376(6599):eabm6380). The listing snippet reads: "We describe patients with haploinsufficiency for the linear deubiquitinase OTULIN, encoded by a gene on chromosome 5p." This is a snippet, not the full abstract.

Sources read: https://pubmed.ncbi.nlm.nih.gov/?term=OTULIN+haploinsufficiency (the only page with content). Blocked, not retried: https://pubmed.ncbi.nlm.nih.gov/38129331/, https://pubmed.ncbi.nlm.nih.gov/?term=otulin+heterozygous+mice, https://pubmed.ncbi.nlm.nih.gov/23708998/, https://pubmed.ncbi.nlm.nih.gov/27523608/, https://pubmed.ncbi.nlm.nih.gov/35587511/.

All 60 queries and the HGNC lookup returned results. Every ID below appears in the OLS4 or HGNC responses. Each OLS4 query was run with `exact=false&rows=3`, and the top hit is shown. Where the top hit is not an exact label match, I say so.

**HP (ontology=hp)**

| Query | obo_id | Label |
|---|---|---|
| Skin necrosis | HP:0033126 | Cutaneous necrosis (exact synonym "Skin necrosis") |
| Recurrent Staphylococcus aureus infections | HP:0002726 | Recurrent Staphylococcus aureus infection |
| Pneumonia | HP:0002090 | Pneumonia |
| Lung abscess | HP:0025044 | Lung abscess |
| Cellulitis | HP:0100658 | Cellulitis |
| Pyoderma gangrenosum | HP:0025452 | Pyoderma gangrenosum |
| Necrotizing fasciitis | HP:5210243 | Unusual fascia infection (no exact label match; HP:0100758 Gangrene also returned) |
| Sepsis | HP:0100806 | Sepsis |
| Septic shock | NOT FOUND | No exact label in top 3. Top hit HP:0032257 "Severe Histoplasma capsulatum infection"; HP:5210140 "Bacterial sepsis" also returned |
| Abscess | HP:0025615 | Abscess |
| Osteomyelitis | HP:0002754 | Osteomyelitis |
| Incomplete penetrance | HP:0003829 | Typified by incomplete penetrance (exact synonym "Incomplete penetrance") |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| Variable expressivity | HP:0003828 | Variable expressivity |
| Skin ulcer | HP:0200042 | Skin ulcer |
| Fever | HP:0001945 | Fever |

**GO (ontology=go)**

| Query | obo_id | Label |
|---|---|---|
| protein linear deubiquitination | GO:1990108 | protein linear deubiquitination |
| linear polyubiquitin binding | GO:1990450 | linear polyubiquitin binding |
| negative regulation of canonical NF-kappaB signal transduction | GO:0043124 | negative regulation of canonical NF-kappaB signal transduction |
| caveola | GO:0005901 | caveola |
| LUBAC complex | GO:0071797 | LUBAC complex |
| cytosol | GO:0005829 | cytosol |
| plasma membrane | GO:0005886 | plasma membrane |
| defense response to Gram-positive bacterium | GO:0050830 | defense response to Gram-positive bacterium |
| response to toxic substance | GO:0009636 | response to toxic substance |

**CL (ontology=cl)**

| Query | obo_id | Label |
|---|---|---|
| fibroblast of dermis | CL:0002551 | fibroblast of dermis |
| keratinocyte | CL:0000312 | keratinocyte |
| type I pneumocyte | CL:0002062 | pulmonary alveolar type 1 cell (synonym "type I pneumocyte") |
| pulmonary alveolar type 1 cell | CL:0002062 | pulmonary alveolar type 1 cell |
| endothelial cell | CL:0000115 | endothelial cell |
| neutrophil | CL:0000775 | neutrophil |
| leukocyte | CL:0000738 | leukocyte |
| lung fibroblast | CL:2000093 | bronchus fibroblast of lung (no exact match; CL:0002553 "fibroblast of lung" is also in top 3) |

**UBERON (ontology=uberon)**

| Query | obo_id | Label |
|---|---|---|
| skin of body | UBERON:0002097 | skin of body |
| lung | UBERON:0002048 | lung |
| dermis | UBERON:0002067 | dermis |
| subcutaneous tissue | UBERON:0015783 | smooth muscle layer in fatty layer of subcutaneous tissue (no exact match; UBERON:0002190 "subcutaneous adipose tissue" is also in top 3) |
| fascia | UBERON:0008982 | fascia |
| alveolus of lung | UBERON:0002299 | alveolus of lung |

**NCBITaxon (ontology=ncbitaxon)**

| Query | obo_id | Label |
|---|---|---|
| Staphylococcus aureus | NCBITaxon:1280 | Staphylococcus aureus |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Pseudomonas aeruginosa | NCBITaxon:287 | Pseudomonas aeruginosa |
| Clostridium perfringens | NCBITaxon:1502 | Clostridium perfringens |
| Danio rerio | NCBITaxon:7955 | Danio rerio |

**CHEBI (ontology=chebi)**

| Query | obo_id | Label |
|---|---|---|
| methyl-beta-cyclodextrin | CHEBI:133151 | methyl beta-cyclodextrin |
| infliximab | CHEBI:749571 | infliximab |
| adalimumab | CHEBI:749494 | adalimumab |
| anakinra | CHEBI:231683 | Anakinra |
| baricitinib | CHEBI:95341 | baricitinib |

**NCIT (ontology=ncit)**

| Query | obo_id | Label |
|---|---|---|
| Antibiotic Therapy | NCIT:C15620 | Antibiotic Therapy |
| Debridement | NCIT:C51682 | Debridement |
| Tumor Necrosis Factor Inhibitor | NOT FOUND | No inhibitor class in top 3. Top hit NCIT:C18289 "Tumor Necrosis Factor Ligand Superfamily Member 15" |
| Intravenous Immunoglobulin | NCIT:C121331 | Intravenous Immunoglobulin Therapy |
| Infliximab | NCIT:C1789 | Infliximab |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |
| Monoclonal Antibody | NCIT:C20401 | Monoclonal Antibody |
| Corticosteroid | NCIT:C2322 | Corticosteroid |

**MONDO (ontology=mondo)**

| Query | obo_id | Label |
|---|---|---|
| MONDO:0031030 (also "immunodeficiency 107") | MONDO:0031030 | immunodeficiency 107, susceptibility to invasive staphylococcus aureus infection |
| autoinflammation, panniculitis, and dermatosis syndrome | MONDO:0975955 | autoinflammation, panniculitis, and dermatosis syndrome |

The same query also returned MONDO:0014912 (autosomal recessive) and MONDO:0700338 (autosomal dominant). MONDO:0014912 lists "otulin deficiency" and "ORAS" as synonyms.

**HGNC (rest.genenames.org/fetch/symbol/OTULIN)**

- HGNC ID: HGNC:25118
- Symbol: OTULIN
- Name: OTU deubiquitinase with linear linkage specificity
- Location: 5p15.2
- Entrez ID: 90268
- Aliases: prev_symbol FAM105B ("family with sequence similarity 105, member B"); alias_name "gumby" (lowercase in the record) and "ubiquitin thioesterase otulin"; alias_symbol FLJ34884
- The response was XML (text/xml), not JSON. WebFetch does not let me set the Accept header.

**URLs read**
- All OLS4 queries used the pattern https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<ont>&exact=false&rows=3, with the query URL-encoded.
- https://rest.genenames.org/fetch/symbol/OTULIN

No fetch failed, and no page was cut off.

I re-read the main text of the paper verbatim, covering the Results, Discussion, and Methods. Everything below is verbatim from the PMC author manuscript unless marked otherwise. Each quote is under 125 characters, per the rules for this non-preapproved source. The Supplementary Tables could not be read (details at the end).

Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9233084/ (author manuscript, NIHMS1809523; Science 2022;376(6599):eabm6380). Read at offsets 0, 39942, and 79884. The last part (about 119,826 onward) is reference list and supplementary links only.

## 1. Number of patients/kindreds and variants

- Methods, cohort: "We sequenced the exomes of the N=105 index cases." (Results section "Genome-wide enrichment in rare OTULIN variants")
- Results: "three probands carrying heterozygous variants of OTULIN" with "one missense (p.D246V), one nonsense (p.E95X), and one frameshift (p.D268TfsX5) variant."
- Results: "We identified three additional kindreds with very rare heterozygous missense variants of OTULIN (p.N341D, p.P254S, and p.R263Q)."
- Results: "In total, we identified six very rare variants in seven patients from six kindreds."
- Discussion: "we also identified a pediatric homozygous carrier of a moderately hypomorphic OTULIN variant" (not a heterozygous case).
- **Inconsistency:** Methods, enrichment analysis: "Four carriers, three of whom carried heterozygous variants, were identified amongst the cases." Methods, cytometry: "four patients with heterozygous mutations of _OTULIN_ and two 5p- patients." The Results count of seven patients is not reconciled with these Methods counts.
- **HGVS cDNA (c.) notation:** none in the main text or Methods. Only protein-level p. notation appears. The variant tables are in the Supplementary Material and are not readable from the main text.

## 2. Deaths

- No deaths among OTULIN carriers are reported in the main text. The only mention of death is about 5p- syndrome: "pneumonia is amongst the commonest causes of death in these individuals."
- The disease is described as "potentially fatal" only for the recessive ORAS condition: "a potentially fatal early-onset autoinflammatory condition."

## 3. Age at first episode, sex

- Results: "In most patients, the first episode of disease occurred during adolescence."
- Discussion: "Most of the patients with OTULIN haploinsufficiency experienced their first episode of disease during adolescence."
- No individual ages or sex are given in the main text. The Supplementary Material may contain them.

## 4. Clinical features and penetrance

- Results: "the skin and/or lungs consistently affected in all cases." The Discussion adds: "the skin and/or lungs are the affected organs in all patients."
- Discussion: "Necrosis was a clinical hallmark of disease in the probands." Some patients had no documented S. aureus infection.
- Penetrance estimate (Discussion, opening lines): "We estimate the clinical penetrance of AD OTULIN deficiency at about 30%."
- Relatives: "One third of the heterozygous relatives (three of the nine for whom data were available) expressed a related but milder phenotype, the other six carriers being apparently healthy."
- Parents of ORAS probands: "One third of the parents (three of the 10) did, indeed, express the phenotype."
- Results summary: "with variable expressivity and incomplete penetrance."

## 5. The 5p- (cri-du-chat) findings

- Results: "We recruited six 5p- syndrome patients with a breakpoint centromeric to OTULIN."
- Results: "one third of these OTULIN haploinsufficient 5p- syndrome patients (two of six) presented an age-dependent phenocopy of the disorder."
- Results: "Both these individuals carried two copies of OTULIN and did not display the phenotype studied here." These two are from a kindred with a telomeric breakpoint.
- Results: "We detected no accumulation of caveolin-1-containing complexes in PDFs from the 5p- syndrome patient carrying two copies of the OTULIN gene."
- Results: "Normal susceptibility to α-toxin was observed in PDFs from a 5p- syndrome patient carrying two copies of the OTULIN gene, confirming the OTULIN-dependence of the phenotype."
- Prevalence: "The prevalence of 5p- syndrome is ~1 in 50,000 live births."
- Discussion: "This estimate of clinical penetrance mirrors our findings for individuals with 5p- syndrome."

## 6. Otulin+/- mouse findings

- The main text reports no Otulin-haploinsufficient mouse data. Methods: "The generation and use of Otulin-haploinsufficient mice is described in the SM."
- The only mouse result in the main text is in the α-toxin section: "Murine PDFs, unlike their human counterparts, were resistant to α-toxin-elicited cell death regardless of Otulin genotype." (The genotype part is included at the end of this sentence.)
- Discussion: "Mice are naturally resistant to S. aureus infection."

## 7. Anti-α-toxin antibody findings

- "Plasma α-toxin-neutralizing capacity in asymptomatic carriers was similar to that of healthy controls."
- The text says patient capacity was lower, "significantly lower in patients," with the parenthetical "one fifth that in healthy controls" (the PDF contains an OCR typo, "õne").
- "The lower neutralizing capacity in the patients was specific for α-toxin, because the plasma of the patients neutralized SLO and pneumolysin normally."
- "anti-α-toxin IgG levels were significantly lower than those in healthy controls, whereas IgA and IgM levels were unaffected." (A "whereas" clause with the same meaning follows.)
- "The anti-α-toxin IgG levels in asymptomatic carriers were like those of healthy controls."
- Section heading: "α-toxin-neutralizing antibodies rescue OTULIN haploinsufficiency." The stated conclusion: "naturally elicited α-toxin-neutralizing antibodies can rescue OTULIN haploinsufficiency in vivo, thereby contributing to incomplete penetrance." This rests on correlation in patient and carrier plasma. The paper describes no direct antibody-rescue experiment.

## 8. Therapeutic suggestion

- Discussion: "In the presence or absence of documented S. aureus infections, OTULIN-haploinsufficient patients with severe necrosis may benefit from combined antibiotic and steroid therapy, together with α-toxin-neutralizing monoclonal antibodies."
- No patient was reported as treated, and no treatment outcomes are given. This is a suggestion, not a tested treatment.

## 9. Other mechanism points confirmed verbatim (short)

- Caveolin-1: "The OTULIN-dependent accumulation of caveolin-1 complexes modified with K63-Ub but not M1-Ub chains indicates crosstalk..."
- Cell type: "Consistent with the low levels of caveolin-1 in hematopoietic cells from the patients, these cells displayed no OTULIN-dependent susceptibility to α-toxin."
- Rescue: "The susceptibility of an OTULIN-deficient PDF cell line was partially rescued by knocking out CAV1 but not CAV2."
- ADAM10 inhibitor: "activation levels in patients were decreased only slightly, to those in untreated controls."
- Cyclodextrin: "Prior treatment with cyclodextrin, a chemical product disrupting caveolin-1-enriched membrane microdomains, protected PDFs from the patients against α-toxin-induced cytotoxicity." (Verbatim in the Results.)

## Unresolved items

- **Supplementary Tables (S1 to S4) and Supplementary Material:** these hold the variant list, the ages and sex, and the mouse details. Table S1 is at https://pmc.ncbi.nlm.nih.gov/articles/instance/9233084/bin/NIHMS1809523-supplement-Supplementary_Table_1.pdf. The fetch returned an HTTP 200 reCAPTCHA interstitial instead of the PDF. The fetch was not retried, because that is a permanent block for this URL. The Supplementary Material PDF is linked from the page, and its contents are unknown to me.
- Earlier, I quoted a few sentences from the model-extracted summary that I could not verify then. The two sentences from the first summary (about 30% penetrance and the therapy suggestion) and the Methods counts are now confirmed verbatim above. The "ORAS parents" line in my first report is confirmed as parents of ORAS probands.

# OTULIN haploinsufficiency (IMD107; OMIM 619986; MONDO:0031030): research report

**How I scoped this:** This report covers the autosomal dominant disease caused by **heterozygous loss-of-function variants in *OTULIN*** (HGNC:25118 (OTULIN)). It does not cover the autosomal recessive OTULIN-related autoinflammatory syndrome (ORAS, also called otulipenia; MONDO:0014912). ORAS appears only as a related condition and in the differential diagnosis. Statements marked "not verified" or "not retrieved" are gaps in what I could retrieve during this session. They are not findings.

**How the evidence was gathered:**
- **Retrieved directly:**
  - the full text of Spaan et al. 2022 (PMID 35587511; PMC9233084);
  - most of van der Linden et al. 2025 (PMID 41293556; PMC12643120);
  - ontology IDs from the EBI OLS4 API and HGNC REST.
- **Abstract or search snippet only:**
  - Arts et al. 2023 (PMID 38129331);
  - Staels et al. 2024 (PMID 38827742);
  - Kim et al. 2025 (PMID 40084498).
- **Blocked:** PubMed abstract pages for the individual articles were blocked by a bot check, so some PMIDs come from the PubMed search listing.

---

## 1. Disease information

**Overview.** IMD107 is an inborn error of immunity caused by heterozygous variants in ***OTULIN*** on chromosome 5p15.2. *OTULIN* encodes the linear (M1-linked) deubiquitinase OTULIN. People with the disease have episodes of life-threatening necrosis of the skin and/or lungs. These are usually triggered by *Staphylococcus aureus*, NCBITaxon:1280 (Staphylococcus aureus).

The founding paper says:
- "We describe patients with haploinsufficiency for the linear deubiquitinase OTULIN, encoded by a gene on chromosome 5p." ([Spaan et al., Science 2022, PMID 35587511](https://pmc.ncbi.nlm.nih.gov/articles/PMC9233084/))
- "Patients present episodes of life-threatening necrosis, typically triggered by S. aureus infection." (PMID 35587511)

**Identifiers**

| System | ID |
|---|---|
| MONDO | MONDO:0031030 (immunodeficiency 107, susceptibility to invasive staphylococcus aureus infection), retrieved from OLS4 |
| OMIM | 619986 ([MGI disease page](https://www.informatics.jax.org/disease/OMIM:619986)) |
| Disease Ontology | DOID:0061076 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0061076)) |
| MedGen | C5774192 / 1823965 ([MedGen](https://view.ncbi.nlm.nih.gov/medgen/1823965)) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved. I found no disease-specific code; it probably falls under generic inborn-error-of-immunity codes, but that is not verified. |

**Synonyms:** IMD107; immunodeficiency 107, susceptibility to invasive *Staphylococcus aureus* infection; OTULIN haploinsufficiency (OHI); autosomal dominant (AD) OTULIN deficiency.

**Related MONDO entries (different diseases, not this one):**
- MONDO:0014912, autosomal recessive autoinflammation, panniculitis, and dermatosis syndrome (ORAS)
- MONDO:0700338, the autosomal dominant form of that syndrome
- MONDO:0975955, the grouping term

**Source of the information.** Everything here comes from published patient case series and case reports, which are individual-patient data. Disease-level resources (OMIM, MedGen, PanelApp) aggregate those publications. I found no EHR-based or registry data.

---

## 2. Etiology

**Primary cause.** Inherited heterozygous loss-of-function (LOF) or hypomorphic variants in *OTULIN*, or deletions that include it (5p−), reduce OTULIN to about half the normal amount. This was shown in patient fibroblasts.
- "OTULIN mRNA and protein were approximately half of control" in patient fibroblasts. HOIP levels were normal. ([van der Linden et al., J Hum Immun 2025, PMID 41293556](https://pmc.ncbi.nlm.nih.gov/articles/PMC12643120/))
- Spaan et al. found no negative dominance (PMID 35587511).

**Triggers.** Necrosis follows an infection or an injury. The triggers reported so far are:
- **Infections:**
  - *S. aureus* (the classic trigger)
  - *Pseudomonas aeruginosa*, NCBITaxon:287 (Pseudomonas aeruginosa), in 3 of 6 patients in the 2025 series
  - *Clostridium perfringens*, NCBITaxon:1502 (Clostridium perfringens), in 2 of 6
  - Enterobacteriaceae in 2 of 6
  - *S. epidermidis*
  - The 2025 abstract: "Disease is triggered by infectious agents, typically *Staphylococcus aureus*, as well as unknown etiologies." (PMID 41293556)
- **Non-infectious triggers (2025 series):** minor trauma, surgery (including varicocelectomy) and vaccination (PMID 41293556).
- **Surgery:** a 2025 case had wound dehiscence that progressed to ulcerative and necrotic wounds after surgery ([Kim et al., ACR Open Rheumatol 2025, PMID 40084498](https://lib.hutech.edu.vn/chi-tiet?id=712082)).

**Genetic risk factors**
- **Causal variants.** These are rare heterozygous OTULIN variants of several types: missense, nonsense, frameshift, splice-altering, and whole-gene deletion as part of 5p− (see section 4).
- **5p− (cri-du-chat) syndrome.** Patients whose deletion breakpoint lies centromeric to *OTULIN* carry only one copy of the gene. "one third of these OTULIN haploinsufficient 5p- syndrome patients (two of six) presented an age-dependent phenocopy of the disorder" (PMID 35587511).
- **Modifier genes.** None have been identified.

**Protective factors**
- **Naturally acquired antibodies against α-toxin.**
  - "Naturally elicited antibodies against α-toxin contribute to incomplete clinical penetrance." (PMID 35587511)
  - Patients' plasma neutralized α-toxin at about one fifth of the level seen in healthy controls. Anti-α-toxin IgG was specifically lower, while IgA and IgM were not. Asymptomatic carriers had neutralization and IgG levels similar to controls.
  - The evidence is correlational. The paper reports no direct antibody-rescue experiment.
- **Genetic protective factors.** None identified.

**Gene–environment interaction.** The disease needs both the genotype and an exposure. Reduced OTULIN dosage, together with exposure to α-toxin from *S. aureus* or with tissue trauma, leads to necrosis. Without α-toxin-neutralizing immunity, the effect is larger. The Otulin+/− mouse also shows inflammation that depends on an environmental stimulus (LPS) ([Staels et al., Front Immunol 2024, PMID 38827742](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11140568/)). CTD contains no curated interactions specific to this disease (not retrieved).

---

## 3. Phenotypes

Frequencies come from 7 patients in 6 kindreds (Spaan 2022) plus 6 probands (van der Linden 2025).

| Phenotype | HPO term | Frequency / characteristics | Source |
|---|---|---|---|
| Skin necrosis | HP:0033126 (Cutaneous necrosis) | Hallmark. "the skin and/or lungs consistently affected in all cases." Episodic, life-threatening. | PMID 35587511; 41293556 |
| Necrotizing pneumonia / pneumonia | HP:0002090 (Pneumonia) | 4 of 6 in the 2025 series | PMID 41293556 |
| Lung abscess | HP:0025044 (Lung abscess) | Part of the necrotizing course of pneumonia, in a subset of the 4 | PMID 41293556 |
| Cellulitis (necrotizing) and abscesses | HP:0100658 (Cellulitis); HP:0025615 (Abscess) | 4 of 6 | PMID 41293556 |
| Pyoderma gangrenosum–like neutrophilic dermatosis | HP:0025452 (Pyoderma gangrenosum) | 2 of 6 | PMID 41293556 |
| Necrotizing fasciitis / Fournier gangrene | HP:5210243 (Unusual fascia infection) is the nearest HPO term; there is no exact "necrotizing fasciitis" label | Case reports: 1 patient in 2025 (with septic shock); adult female in Arts 2023 | PMID 41293556; 38129331 |
| Sepsis / septic shock | HP:0100806 (Sepsis) | Reported (C.II.3) | PMID 41293556 |
| *S. aureus* infection | HP:0002726 (Recurrent Staphylococcus aureus infection) | Typical trigger in the 2022 cohort; 1 of 6 in 2025 | PMID 35587511; 41293556 |
| Osteomyelitis | HP:0002754 (Osteomyelitis) | Mentioned for some 2025 patients; not verified verbatim | PMID 41293556 |
| Wound dehiscence / poor healing after surgery | HP:0200042 (Skin ulcer) for the ulcerative stage | Case report | PMID 40084498 |
| Fever | HP:0001945 (Fever) | During episodes, as in the postoperative case | PMID 40084498 |

**Mode of inheritance:** HP:0000006 (Autosomal dominant inheritance), with HP:0003829 (Typified by incomplete penetrance) and HP:0003828 (Variable expressivity).

**Laboratory findings**
- Blood leukocyte subsets are normal (PMID 35587511).
- Immunoglobulins are generally normal. One patient had transient IgG2 deficiency (PMID 41293556).
- Anti-α-toxin IgG is low in affected patients (PMID 35587511).

**Onset and course**
- 2022 cohort: "In most patients, the first episode of disease occurred during adolescence." (PMID 35587511)
- 2025 cohort: onset ranged from 2 months to 28 years (2 mo, 0.5 y, 1.5 y, 4 y, 15 y, 28 y; PMID 41293556).
- The course is episodic and severity varies.

**Quality of life.** No EQ-5D, SF-36 or disease-specific quality-of-life data have been published. Patients needed ICU admission and repeated surgical debridement (PMID 41293556), which implies a high morbidity burden. That is an inference, not a measured outcome.

---

## 4. Genetic and molecular information

**Gene**
- *OTULIN*, HGNC:25118 (OTULIN): "OTU deubiquitinase with linear linkage specificity"
- Location 5p15.2; Entrez Gene 90268
- Previous symbol FAM105B; aliases "gumby" and FLJ34884 (HGNC REST)
- OMIM gene entry: not retrieved

**Reported variants.** All are germline and heterozygous.

| Variant (protein) | Type | Source |
|---|---|---|
| p.E95X | nonsense | Spaan 2022 |
| p.D246V | missense | Spaan 2022 |
| p.D268TfsX5 | frameshift | Spaan 2022 |
| p.N341D, p.P254S, p.R263Q | missense | Spaan 2022 |
| c.719C>T / p.A240V | missense | van der Linden 2025 |
| p.E314X | nonsense | van der Linden 2025 |
| p.K247RfsX25 | frameshift | van der Linden 2025 |
| p.S351VfsX55 | frameshift | van der Linden 2025 |
| p.W148X | nonsense | van der Linden 2025 |
| c.788G>A (p.R263Q). SpliceAI predicts a new splice acceptor giving p.W199_R263del. | missense / splice | van der Linden 2025 |
| c.787C>T / p.Arg263Trp | missense (same residue as p.R263Q) | Kim 2025, PMID 40084498 |
| 5p− deletions with breakpoint centromeric to *OTULIN* | structural (whole-gene deletion) | Spaan 2022 |

**Functional consequence.** Loss of function (haploinsufficiency). In TNF-stimulated HEK293T NF-κB reporter assays, every tested allele was "severely hypomorphic or amorphic" and none was dominant-negative (PMID 41293556).

There is a distinct dominant-negative form of OTULIN disease that causes an autoinflammatory phenotype instead ([JEM 2024, "Dominant negative OTULIN related autoinflammatory syndrome"](https://rupress.org/jem/article/221/6/e20222171/276701/Dominant-negative-OTULIN-related-autoinflammatory)). The 2025 authors warn: "functional assessment and detection of endogenous expression of mutant alleles remain essential in case dominant-negative OTULIN deficiency is suspected."

**Variant interpretation guidance (2025).** "the assessment of MAFs, REVEL or AlphaMissense scores, and domains affected can assist in the interpretation of OTULIN variants in the absence of experimental validation." The suggested thresholds are MAF <1×10⁻⁵, REVEL >0.27 and AlphaMissense >0.23 (PMID 41293556).

**Allele frequencies.** The causal variants are "very rare" (PMID 35587511). I did not retrieve gnomAD frequencies for individual variants or for gene-level LOF constraint.

**ClinVar classifications.** Not retrieved. Gene-level curation:
- Genomics England PanelApp rates *OTULIN* Green for this phenotype ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/OTULIN/)).
- GenCC lists the MONDO:0031030 association, submitted by Ambry ([genebe](https://genebe.net/gene/hg38/OTULIN)).

**Other molecular categories**
- **Somatic variants:** not applicable; the disease is germline.
- **Modifier genes:** none known.
- **Epigenetics:** no data.
- **Chromosomal abnormality:** 5p− (cri-du-chat) deletions that include *OTULIN*. "The prevalence of 5p- syndrome is ~1 in 50,000 live births." (PMID 35587511)

---

## 5. Environmental information

**Infectious agents**
- *S. aureus* and its pore-forming toxin α-toxin (Hla) are the main triggers.
- *P. aeruginosa*, *C. perfringens*, *Klebsiella*, *Enterobacter*, *E. coli* and *S. epidermidis* have also been isolated during episodes (PMID 41293556).
- Some patients had no pathogen identified. MedGen notes that this suggests other triggers ([MedGen](https://view.ncbi.nlm.nih.gov/medgen/1823965)).

**Other environmental factors.** Mechanical or iatrogenic trauma, surgery and vaccination (PMID 41293556).

**Lifestyle, toxins, radiation.** No data.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Initiating lesion.** A germline heterozygous *OTULIN* LOF variant or 5p− deletion **results in** about 50% OTULIN mRNA and protein (shown in patient fibroblasts; PMID 41293556).
2. Reduced OTULIN **leads to** less removal of linear (M1) ubiquitin. "OTULIN haploinsufficiency causes an accumulation of linear ubiquitin in dermal fibroblasts" (PMID 35587511). GO:1990108 (protein linear deubiquitination) is impaired.
   - **Branch A, TNF/NF-κB signaling:** TNF-receptor NF-κB signaling **remains intact** in patient dermal fibroblasts, and leukocyte subsets are normal (PMID 35587511). This separates haploinsufficiency from biallelic ORAS, which is driven by TNF/NF-κB.
3. Accumulated M1-Ub recruits more CYLD (binding is OTULIN-dose-dependent), which **leads to** a change in K63-ubiquitination crosstalk. The authors describe "The OTULIN-dependent accumulation of caveolin-1 complexes modified with K63-Ub but not M1-Ub chains indicates crosstalk…" The CYLD step is supported by co-overexpression rescue but is partly inferred.
4. This **results in** accumulation of high-molecular-weight caveolin-1 (CAV1) complexes in dermal fibroblasts but not in leukocytes, which have low caveolin-1. The relevant compartments are GO:0005901 (caveola) and GO:0005886 (plasma membrane).
5. More caveolin-1 **leads to** the α-toxin receptor ADAM10 being retained and enriched at the cell surface, and to greater α-toxin binding (PMID 35587511).
6. On exposure to *S. aureus* α-toxin, the larger number of toxin pores **results in** death of non-leukocytic cells (fibroblast cytotoxicity is demonstrated in vitro; keratinocytes and lung epithelium are inferred). "OTULIN-dependent caveolin-1 accumulation in dermal fibroblasts, but not leukocytes, makes cells more vulnerable to the S. aureus toxin α-toxin." (PMID 35587511)
7. Tissue cell death **leads to** clinical necrosis of the skin, subcutis or fascia and of the lungs (necrotizing cellulitis or fasciitis, necrotizing pneumonia).
   - **Branch B, modification by antibodies:** low anti-α-toxin IgG **leads to** expression of disease, while normal levels are associated with remaining asymptomatic (correlational; PMID 35587511).
   - **Branch C, inflammatory amplification (partly inferred):** necrosis after trauma or non-staphylococcal triggers, and a clinical response to TNF inhibitors, suggest a downstream hyperinflammatory component.
     - Human evidence is clinical only (Arts 2023, PMID 38129331; Kim 2025, PMID 40084498).
     - In mice, Otulin+/− animals given LPS show a hyperinflammatory response driven by CD64+ monocytes and macrophages. "In contrast to humans, the observed inflammation was mainly driven by the hematopoietic compartment" (PMID 38827742).

### Supporting detail

**Rescue and specificity experiments (in vitro, patient primary dermal fibroblasts; PMID 35587511)**
- Knocking out CAV1 (but not CAV2) partially rescued α-toxin susceptibility.
- Cyclodextrin, which disrupts caveolin-1-rich microdomains, protected patient cells.
- An ADAM10 inhibitor gave variable protection.
- Streptolysin O and aerolysin did not reproduce the phenotype, so it is specific to α-toxin.
- Relevant chemical: CHEBI:133151 (methyl beta-cyclodextrin). The paper says "cyclodextrin"; I did not verify the exact chemical form.

**Gene Ontology terms**
- GO:1990108 (protein linear deubiquitination)
- GO:1990450 (linear polyubiquitin binding)
- GO:0043124 (negative regulation of canonical NF-kappaB signal transduction), which is the normal OTULIN function; it is preserved in haploinsufficiency
- GO:0071797 (LUBAC complex), the partner complex OTULIN counter-regulates
- GO:0050830 (defense response to Gram-positive bacterium)
- GO:0009636 (response to toxic substance)
- GO:0005829 (cytosol)

**Cell types**
- CL:0002551 (fibroblast of dermis): demonstrated
- CL:0000312 (keratinocyte): not demonstrated
- CL:0002062 (pulmonary alveolar type 1 cell): inferred from lung involvement; not tested
- CL:0000738 (leukocyte): not susceptible in humans
- CL:0000775 (neutrophil): neutrophilic dermatosis is seen clinically

**Omics.** No transcriptomic, proteomic, metabolomic or single-cell datasets specific to this disease were found.

---

## 7. Anatomical structures

**Primary sites**
- UBERON:0002097 (skin of body)
- UBERON:0002067 (dermis)
- UBERON:0008982 (fascia)
- UBERON:0002048 (lung)
- UBERON:0002299 (alveolus of lung)

**Secondary involvement.** Bone (osteomyelitis), gut (ileitis) and kidney (pyelonephritis) were reported in the 2025 series. These come from an unverified summary of the paper's tail. Systemic involvement occurs through sepsis.

**Cell level.** Dermal fibroblasts are the demonstrated cell type. Hematopoietic cells are spared in humans.

**Subcellular level.** Caveolae and the plasma membrane (GO:0005901, GO:0005886) and the cytosol, where linear ubiquitin signaling occurs.

**Laterality.** Lesions are focal and occur at the site of trauma or infection. No consistent laterality has been reported.

---

## 8. Temporal development

- **Onset:** from infancy (2 months) to adulthood (28 years). Adolescence is most common in the 2022 cohort. The 2022 paper also describes the 5p− phenocopy as "age-dependent."
- **Pattern:** onset of each episode is acute, following a trigger.
- **Course:** lifelong susceptibility with discrete, life-threatening necrotic episodes. No staging system exists.
- **Remission:** episodes resolve with treatment (antibiotics, debridement, immunomodulation). No spontaneous remission has been described.
- **Critical periods:** the time around surgery, trauma and vaccination, based on the trigger data in PMID 41293556.

---

## 9. Inheritance and population

**Inheritance and penetrance**
- **Inheritance:** autosomal dominant.
- **Penetrance:** incomplete, about 30%.
  - "We estimate the clinical penetrance of AD OTULIN deficiency at about 30%." (PMID 35587511)
  - In 2022, 3 of 9 heterozygous relatives had a milder related phenotype and 6 were healthy.
  - In 2022, 3 of 10 heterozygous parents of ORAS probands were affected.
  - In 2025, 9 heterozygous relatives were apparently healthy and 2 had milder disease.
- **Expressivity:** variable (PMID 41293556).
- **Anticipation and germline mosaicism:** not reported.
- **Founder effects:** none; most variants are private.
- **Consanguinity:** not relevant to dominant disease. It is relevant to biallelic ORAS, whose heterozygous parents can be affected.

**Epidemiology**
- Prevalence and incidence are unknown.
- "So far, OTULIN haploinsufficiency has been experimentally proven in 13 patients from nine kindreds and has been suggested in four other patients" (PMID 41293556, before adding its own 6 probands).
- Further single-patient reports:
  - adult female (PMID 38129331)
  - postoperative case (PMID 40084498)
  - a 2024 Clin Immunol case with a GenIA literature review (PMID 38914362)
  - an infant with a cutaneous tubercular abscess (Indian J Pediatr 2025, PMID 40711650)
- **Sex ratio:** 3 female and 3 male in 2025. The data are too sparse for a ratio.
- **Geography:** patients are from multiple countries; no clustering has been reported.

---

## 10. Diagnostics

**Genetic testing**
- **Approach:** exome sequencing or an inborn-error-of-immunity gene panel. *OTULIN* is on PanelApp panels (UK PanelApp; Australian "Phagocyte Defects" panel ([PanelApp Aus](https://panelapp-aus.org/panels/233/gene/OTULIN/))). The original discovery used WES (NCIT:C101295 (Whole Exome Sequencing)) of 105 index patients (PMID 35587511).
- **Chromosomal microarray, karyotype or FISH:** relevant for 5p− deletions. Mapping the breakpoint relative to *OTULIN* matters, because patients with a telomeric breakpoint keep two copies and were unaffected (PMID 35587511).

**Functional tests (research use)**
- OTULIN mRNA and protein levels in fibroblasts (expected to be about half of normal)
- M1-Ub accumulation
- high-molecular-weight CAV1 complexes in patient fibroblasts
- α-toxin cytotoxicity (EC50) in primary dermal fibroblasts
- NF-κB reporter assays for the variant (PMID 41293556; 35587511)

**Biomarkers.** Low anti-α-toxin IgG or plasma α-toxin-neutralizing capacity (research only).

**Pathology and culture**
- Necrotizing soft-tissue inflammation
- neutrophilic dermatosis resembling pyoderma gangrenosum
- cultures often polymicrobial or negative

**Clinical criteria.** No standardized criteria exist.

**Differential diagnosis**
- Biallelic ORAS (MONDO:0014912): neonatal-onset fever, panniculitis, diarrhea and arthritis, driven by TNF/NF-κB ([MedlinePlus](https://medlineplus.gov/genetics/condition/otulipenia))
- Dominant-negative OTULIN disease (JEM 2024)
- Chronic granulomatous disease and other phagocyte defects
- Hyper-IgE (STAT3) syndrome
- Primary pyoderma gangrenosum
- Necrotizing fasciitis in an immunocompetent host

The 2022 cohort was selected because these patients lacked known phagocyte defects (PMID 35587511).

**Screening.** No newborn screening. Cascade testing of relatives is possible.

---

## 11. Outcome and prognosis

**Mortality**
- In the 2025 series: "All six probands reported here are currently alive, in contrast to the demise of two patients reported earlier." (PMID 41293556)
- The 2022 main text does not detail any deaths.
- There are no survival statistics.

**Morbidity.** ICU admissions, septic shock, repeated surgical debridement, and Fournier gangrene after varicocelectomy (PMID 41293556).

**Prognostic factors (hypothesized)**
- Low α-toxin-neutralizing antibody levels, which correlate with disease expression
- Exposure to triggers

**Quality-of-life data:** none.

---

## 12. Treatment

**Antibiotics alone are often insufficient.**
- "At admission, all patients were treated with broad-spectrum antibiotics covering most gram-positive pathogens, with modest or absent clinical response." (PMID 41293556)
- Term: NCIT:C15620 (Antibiotic Therapy).

**Surgery.** NCIT:C51682 (Debridement), often repeated.

**Immunomodulation**
- **Approach:** "OTULIN haploinsufficient patients benefit from immunomodulatory therapies in conjunction with antibiotics." "To date, most consistent results using biological therapeutics have been obtained with TNF inhibitors." (PMID 41293556)
- **Corticosteroids:** NCIT:C2322 (Corticosteroid).
- **Infliximab:** NCIT:C1789 (Infliximab); CHEBI:749571 (infliximab). One patient failed anakinra and then responded to infliximab (PMID 41293556). Infliximab with glucocorticoids led to wound healing after surgery (PMID 40084498).
- **TNF inhibition in Arts 2023:** good clinical response after antibiotics and debridement had failed (PMID 38129331).
- **Adalimumab:** CHEBI:749494 (adalimumab).
- **Anakinra:** CHEBI:231683 (Anakinra); ineffective in one patient.
- **Baricitinib:** CHEBI:95341 (baricitinib); one patient is on maintenance.
- **IVIG:** NCIT:C121331 (Intravenous Immunoglobulin Therapy), used in two patients.
- **TNF-inhibitor class term:** OLS search found none.

**Suggested but untested.** "OTULIN-haploinsufficient patients with severe necrosis may benefit from combined antibiotic and steroid therapy, together with α-toxin-neutralizing monoclonal antibodies." (PMID 35587511). Term: NCIT:C20401 (Monoclonal Antibody).

**Not applicable or not reported**
- Gene therapy, cell therapy, RNA therapies
- HSCT: no rationale, because the defect is non-hematopoietic
- Pharmacogenomics
- Clinical trials: none found

**Outcomes.** Response rates are anecdotal; there are no trials.

---

## 13. Prevention

- **Primary prevention:** none possible for the genotype. Genetic counseling (NCIT:C15240 (Genetic Counseling)) covers the 50% transmission risk and roughly 30% penetrance.
- **Tertiary prevention (inferred from the trigger data, not formal guidance):**
  - Caution and close monitoring around elective surgery, trauma and possibly vaccination
  - Early aggressive combined antimicrobial and immunomodulatory treatment
  - α-toxin vaccines and antibodies are a theoretical option, given the protective role of anti-α-toxin IgG
- **Formal guidance:** I found no prevention guidelines.

---

## 14. Other species

- **Natural disease in animals:** none found; I did not retrieve OMIA.
- **Comparative biology:**
  - Mice: "Murine PDFs, unlike their human counterparts, were resistant to α-toxin-elicited cell death regardless of Otulin genotype," and "Mice are naturally resistant to S. aureus infection." (PMID 35587511)
  - The mouse ortholog is *Otulin* (NCBITaxon:10090 (Mus musculus)). I did not retrieve its Gene ID.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

**Otulin+/− mouse**
- Generated by Spaan et al. (details are in the supplement, which I did not read). It does not reproduce α-toxin susceptibility in fibroblasts.
- Staels et al. 2024 (PMID 38827742) gave LPS (500 ng/kg i.p.). The mice developed a hyperinflammatory signature driven by CD64+ monocytes and macrophages, and their bone-marrow-derived macrophages produced more cytokines.
- **Limitation:** in mice the inflammation is driven by hematopoietic cells, unlike the non-hematopoietic defect in humans.

**Complete Otulin-deficient mice** (catalytically inactive C129A, or knockout)
- These die in mid-gestation, as reported for the gumby work by Rivkin et al., Cell 2013 ([MedlinePlus citation list](https://medlineplus.gov/genetics/condition/otulipenia)).
- OTULIN-deficient mice reproduce ORAS (Damgaard et al., Cell 2016, PMID 27523608 per MedlinePlus).
- These are models of the recessive disease, not of haploinsufficiency. I did not verify their abstracts.

**Cellular models**
- Patient primary dermal fibroblasts
- CAV1 or CAV2 knockout fibroblast lines
- HEK293T reporter assays (PMID 35587511; 41293556)

**Other organisms.** No zebrafish, fly or worm models were found.

---

### Key references

| PMID | Citation | Link |
|---|---|---|
| 35587511 | Spaan AN et al. Science 2022;376:eabm6380 | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9233084/) |
| 41293556 | van der Linden TJ et al. J Hum Immun 2025;1(4):e20250018 | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12643120/) |
| 38129331 | Arts RJW et al. J Clin Immunol 2023;44:10 | [Springer](https://link.springer.com/article/10.1007/s10875-023-01630-4) |
| 38827742 | Staels F et al. Front Immunol 2024 | [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11140568/) |
| 40084498 | Kim et al. ACR Open Rheumatol 2025 | [library record](https://lib.hutech.edu.vn/chi-tiet?id=712082) |

**Listed but not read:**
- PMID 38578307, J Clin Immunol 2024, "OTULIN Haploinsufficiency Causes Hyperinflammatory Responses to Infectious and Non-Infectious Triggers"
- PMID 38774872, Front Immunol 2024 review
- PMID 38914362, Clin Immunol 2024 case and GenIA review
- PMID 40711650, Indian J Pediatr 2025

**Gene and phenotype resources:** [MedGen](https://view.ncbi.nlm.nih.gov/medgen/1823965); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/OTULIN/); [Disease Ontology](https://disease-ontology.org/term/DOID:0061076).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 15 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s10875-023-01630-4` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:35587511`: "Patients present episodes of life-threatening necrosis, typically triggered by S. aureus infection."
  - closest text in source: "Patients suffer from episodes of life-threatening necrosis, typically triggered by S"
- `PMID:35587511`: "OTULIN-dependent caveolin-1 accumulation in dermal fibroblasts, but not leukocytes, makes cells more vulnerable to the S. aureus toxin α-toxin."
  - closest text in source: "The OTULIN-dependent accumulation of caveolin-1 in dermal fibroblasts, but not leukocytes, facilitates the cytotoxic damage inflicted by the staphylococcal virulence factor α-toxin"
- `PMID:41293556`: "So far, OTULIN haploinsufficiency has been experimentally proven in 13 patients from nine kindreds and has been suggested in four other patients"
  - closest text in source: "So far, OTULIN haploinsufficiency has been experimentally proven in 13 patients from nine kindreds ( 20 , 26 ) and has been suggested in four other patients ( 21 , 22 , 23 , 24 )"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 69 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 60 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014912` (5 mentions) - the report calls it "autosomal recessive", "Biallelic ORAS"; MONDO calls it **autoinflammation, panniculitis, and dermatosis syndrome, autosomal recessive**
- `MONDO:0700338` (2 mentions) - the report calls it "autosomal dominant"; MONDO calls it **autoinflammation, panniculitis, and dermatosis syndrome, autosomal dominant**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0033126` (2 mentions) - the report calls it "Skin necrosis", "Cutaneous necrosis"; HP calls it **Cutaneous necrosis**, and lists "Skin necrosis" among its other names
- `HP:5210243` (2 mentions) - the report calls it "Necrotizing fasciitis", "Unusual fascia infection"; HP calls it **Unusual fascia infection**, and lists "Unusual necrotizing fasciitis" among its other names
- `HP:0003829` (2 mentions) - the report calls it "Incomplete penetrance", "Typified by incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `CL:0002062` (3 mentions) - the report calls it "type I pneumocyte", "pulmonary alveolar type 1 cell"; CL calls it **pulmonary alveolar type 1 cell**, and lists "type I pneumocyte" among its other names
- `CL:2000093` (1 mention) - the report calls it "lung fibroblast"; CL calls it **bronchus fibroblast of lung**
- `UBERON:0015783` (1 mention) - the report calls it "subcutaneous tissue"; UBERON calls it **smooth muscle layer in fatty layer of subcutaneous tissue**, and lists "muscle layer in fatty layer of subcutaneous tissue" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0033126` - called "Skin necrosis", "Cutaneous necrosis"
- `HP:0002726` - called "Recurrent Staphylococcus aureus infections", "Recurrent Staphylococcus aureus infection"
- `HP:5210243` - called "Necrotizing fasciitis", "Unusual fascia infection"
- `HP:0003829` - called "Incomplete penetrance", "Typified by incomplete penetrance"
- `CL:0002062` - called "type I pneumocyte", "pulmonary alveolar type 1 cell"
- `CHEBI:133151` - called "methyl-beta-cyclodextrin", "methyl beta-cyclodextrin"
- `CHEBI:231683` - called "anakinra", "Anakinra"
- `NCIT:C121331` - called "Intravenous Immunoglobulin", "Intravenous Immunoglobulin Therapy"
- `MONDO:0014912` - called "autosomal recessive", "Biallelic ORAS"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619986` (2 mentions)
- `DOID:0061076` (4 mentions)