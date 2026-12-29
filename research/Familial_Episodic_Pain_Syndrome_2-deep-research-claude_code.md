---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T05:14:17.192088'
end_time: '2026-12-06T05:17:18.324465'
duration_seconds: 181.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Episodic Pain Syndrome 2
  mondo_id: MONDO:0014246
  category: Mendelian
  causal_genes: SCN10A
  omim_id: OMIM:615551
  synonyms: episodic pain syndrome, familial, type 2; SCN10A familial episodic pain
    syndrome; familial episodic pain syndrome caused by mutation in SCN10A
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
  web_search_requests: 20
  num_turns: 27
  total_cost_usd: 0.9772162149999998
  session_id: 97d664f6-84bd-4b2d-986e-043b469243c7
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 26
  assistant_text_blocks: 3
citation_count: 9
reference_validation:
  total_references: 16
  verified: 11
  not_found: 0
  unverifiable: 5
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:17568746
  relevance_assessed: 11
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 27
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0033497
    reported_labels:
    - verify
    ontology_label: Tip variant segmental glomerulosclerosis
  obsolete_terms:
  - term_id: HP:0002459
    ontology_label: obsolete Dysautonomia
    replaced_by: HP:0012332
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Episodic Pain Syndrome 2
- **MONDO ID:** MONDO:0014246 (if available)
- **Causal gene(s):** SCN10A
- **OMIM:** OMIM:615551
- **Synonyms:** episodic pain syndrome, familial, type 2; SCN10A familial episodic pain syndrome; familial episodic pain syndrome caused by mutation in SCN10A
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Episodic Pain Syndrome 2** covering all of the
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


## Output

Bash is unavailable; switching to web search.

Still gathering sources (UK Biobank penetrance data, a few PMIDs); I'll write the report next.

# Familial Episodic Pain Syndrome 2 (FEPS2; MONDO:0014246; OMIM #615551): Research Report

**Scope and limits.** This report covers the disease identified by MONDO:0014246 and OMIM #615551. That disease is familial episodic pain syndrome 2, caused by heterozygous gain-of-function variants in **SCN10A**. SCN10A encodes the voltage-gated sodium channel α-subunit Na_V1.8 and sits at 3p22.2. Two diseases with similar names are excluded: FEPS1 (TRPA1) and FEPS3 (SCN11A, MONDO:0014247).

Several limits apply:
- The research tools could open search-engine summaries of pages but not the full texts. Fetches of PMC and the OMIM mirror were refused by the proxy.
- So the quotes below come from abstracts or records as summarized in search results. They are not verified word-for-word against the original papers and should be checked before entry in the knowledge base.
- A PMID is given only where one came up in the search results. Otherwise the DOI or PMC ID is given.
- The disease rests on very little evidence: one key family and a few related cases of SCN10A-linked small-fiber neuropathy (SFN). Many template sections therefore have no disease-specific data, and those sections say so.

---

## 1. Disease information

**Overview.** FEPS2 is "an autosomal dominant neurologic disorder characterized by adult-onset of paroxysmal pain mainly affecting the distal lower extremities" (OMIM summary, as given by Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/panels/288/gene/SCN10A/; and by MedGen/MONDO: https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0014246/).

MONDO defines it as "any familial episodic pain syndrome in which the cause of the disease is a mutation in the SCN10A gene" (https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0014246/).

The defining report is Faber et al. 2012, PNAS 109(47):19444–9, **PMID 23115331**, PMC3511073. It describes a father and son carrying the heterozygous SCN10A missense variant **p.Leu554Pro (L554P)**. According to OMIM's SCN10A entry, these findings "indicated that gain-of-function mutations in SCN10A can cause an episodic pain disorder" (OMIM *604427, summarized at https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/604427).

**Identifiers**

| System | ID |
|---|---|
| MONDO | MONDO:0014246 (parent: familial episodic pain syndrome, MONDO:0018319) |
| OMIM | #615551 (phenotypic series PS615040; gene *604427) |
| MedGen / UMLS | 816223 / C3809893 |
| GARD | 0018440 |
| KEGG Disease | H01391 (familial episodic pain syndrome, shared with FEPS1 and FEPS3) (https://www.kegg.jp/entry/H01391) |
| LOVD | Disease #04002 (https://databases.lovd.nl/shared/diseases/04002) |
| Orphanet | Not confirmed. A code for FEPS2 was not found; FEPS1 is ORPHA:391389 per MedGen |
| ICD-10 / ICD-11 / MeSH | No specific code found. The nearest fits are ICD-10 G62.8/G90.x-type neuropathy or pain codes (a suggestion, not retrieved) |

Sources for the cross-references: the MONDO node and MedGen (above).

**Synonyms.** FEPS2; episodic pain syndrome, familial, 2; SCN10A familial episodic pain syndrome.

**Source type.** The evidence comes from individual families and patients in published case reports and cohorts, plus aggregated resources (OMIM, MONDO, KEGG, PanelApp). There are no EHR-scale data.

**Evidence base.** OMIM records **two families** (last curated December 2013). PanelApp notes that "three cases have been reported but only two are unrelated" (PanelApp link above).

---

## 2. Etiology

**Cause.**
- Heterozygous germline gain-of-function missense variants in SCN10A make nociceptors hyperexcitable (Faber 2012, PMID 23115331).
- In Faber's screen of "104 patients with idiopathic painful predominantly small-fiber neuropathy, all negative for mutations in SCN9A," nine patients carried seven SCN10A variants.
- Two of three variants tested, L554P (c.1661T>C) and A1304T (c.3910G>A), "enhanced the channel's response to depolarization and produced hyperexcitability in DRG neurons."
- The authors conclude that "mutations of Nav1.8 contribute to painful peripheral neuropathy."

**Genetic risk factors (the related SCN10A-SFN spectrum)**
- **I1706V:** hyperpolarized activation in a patient with painful idiopathic SFN (Huang et al. 2013, J Neurosci 33:14087–97, PMID 23986244).
- **G1662S:** "impairs fast-inactivation, depolarising the midpoint (V1/2) by ~7 mV" in two patients with SFN (Han et al. 2014, JNNP 85:499–505, doi:10.1136/jnnp-2013-306095).
- **Yield in pure SFN:** among 1,139 patients, (potentially) pathogenic SCN10A variants were found in **3.7% (42/1139)**, compared with 5.1% for SCN9A and 2.9% for SCN11A (Eijkenboom et al. 2019, JNNP 90:342–352, doi:10.1136/jnnp-2018-319042).

**Environmental and other risk factors.**
- No environmental risk factors specific to FEPS2 were found.
- Cold has a mechanistic link: Na_V1.8 is "essential for pain at low temperatures" (Zimmermann et al. 2007, Nature 447:856–9, PMID 17568746). Whether cold actually triggers attacks in FEPS2 patients was not shown in what could be retrieved.
- In the index family, the son also had well-controlled type 1 diabetes. This is a possible confounding or additive contributor to neuropathy (secondary summary of Faber 2012).

**Protective factors.**
- None found for FEPS2.
- Population data suggest that carrying a reported gain-of-function variant often does not produce disease. In UK Biobank exomes, **4 of 5** literature-reported Na_V1.8 gain-of-function variants were present, with **1,104 carriers**. Variants present in the population had lower predicted pathogenicity scores, and the study reported no pain phenotype (https://www.ukbiobank.ac.uk/publications/nav1-7-1-8-and-1-9-mutations-linked-to-painful-channelopathies-have-no-pain-phenotype-in-uk-biobank/).
- This implies incomplete penetrance and possibly unidentified modifiers.

**Gene–environment interaction.**
- Not documented for FEPS2.
- An analogous concept comes from a 2026 Neurology: Genetics report. It framed SCN10A I206M as a susceptibility factor that combines with nerve injury in postaxotomy ocular pain (PMC13004580).

---

## 3. Phenotypes

The phenotype data come almost entirely from the L554P father–son pair (Faber 2012, as summarized in secondary sources and OMIM).

| Phenotype | Type | Details | Suggested HPO |
|---|---|---|---|
| Episodic/paroxysmal pain in the distal lower limbs | Symptom | Adult onset; episodic. Present in the defining families | HP:0012532 Chronic pain (or HP:0033837 Episodic pain, if available); HP:0010832 Abnormality of pain sensation; HP:0030834 Foot pain? (verify) |
| Burning pain in the feet | Symptom | Father, onset age 57 | HP:0010832; "burning feet" (verify the HPO term) |
| Paroxysmal itch in the feet | Symptom | Father, "intense paroxysmal itch" | HP:0000989 Pruritus |
| Allodynia | Sign | Son, onset age 39 | HP:0012533 Allodynia |
| Hyperalgesia | Sign | Son | HP:0012535 Hyperalgesia? (verify) |
| Reduced intraepidermal nerve fiber density (IENFD) | Pathology | Father reduced; son had complete epidermal denervation (per a secondary summary of Faber 2012). **Conflict:** the OMIM summary reportedly states normal IENFD | HP:0033497 (verify) / "Decreased intraepidermal nerve fiber density" |
| Normal nerve conduction studies | Electrophysiology | Father (large-fiber function spared) | — |
| Autonomic dysfunction | Sign | A feature of idiopathic SFN generally (Huang 2013, PMID 23986244); not specifically documented in FEPS2 | HP:0002459 Dysautonomia |

- **Frequency:** with fewer than five patients described, no percentages can be given.
- **Quality of life:** no EQ-5D, SF-36, or similar data exist for FEPS2.

---

## 4. Genetic and molecular information

**Gene.**
- SCN10A, HGNC:10582 (verify), OMIM *604427, at 3p22.2.
- Protein: Na_V1.8, a tetrodotoxin-resistant (TTX-R) channel expressed in peripheral sensory neurons. MedlinePlus: "found in nerve cells called nociceptors that transmit pain signals" (https://medlineplus.gov/genetics/gene/scn10a).

**Pathogenic and related variants**

| Variant | Phenotype | Function | Ref |
|---|---|---|---|
| c.1661T>C p.L554P | FEPS2 (father–son) / painful SFN | Gain of function: enhanced response to depolarization; DRG hyperexcitability | PMID 23115331 |
| c.3910G>A p.A1304T | Painful SFN | Gain of function | PMID 23115331 |
| p.I1706V (DIV S6) | Painful idiopathic SFN | Hyperpolarized activation; larger ramp currents; lower current threshold; higher firing | PMID 23986244 |
| c.4984G>A p.G1662S | SFN (2–3 patients) | Impaired fast inactivation (+~7 mV); enhanced TTX-R resurgent currents; DRG hyperexcitability | doi:10.1136/jnnp-2013-306095; Chidiac 2021 PMC8671994 |
| p.M650K | Erythromelalgia (one patient) | Hyperpolarized fast inactivation; broader action potential; reduced firing. A mixed or atypical effect | Kist 2016, PLoS One e0161789, PMC5012686 |
| p.V1287I | Temperature dysregulation of hands and feet | Mixed gain and loss of function | Pflügers Arch 2023, doi:10.1007/s00424-023-02856-2 |

- **Variant classes:** all are missense.
- **Origin:** germline.
- **Mechanism:** gain of function.
- **ClinVar/ACMG classification:** not retrieved. L554P was not checked in ClinVar.
- **Allele frequencies:** not retrieved for individual variants. Several of the Na_V1.8 gain-of-function variants are present in UK Biobank (1,104 carriers across 4 variants; see above).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

**Other SCN10A phenotypes (pleiotropy)**
- SCN10A variants have been proposed in Brugada syndrome (Hu et al. 2014, JACC 64:66–79; Europace 2016, PMID 25842276).
- Common variants at the SCN5A/SCN10A locus are associated with PR and QRS intervals.
- A cardiac intronic enhancer drives an "SCN10A-short" transcript (PMID 33910361).
- No cardiac phenotype has been reported in FEPS2.

---

## 5. Environmental information

- **Toxins, lifestyle factors, infectious agents:** none documented for FEPS2. The condition is not infectious.
- **Temperature (experimental, mouse):**
  - Na_V1.8 lets nociceptors keep firing in the cold, because cooling enhances slow inactivation of TTX-sensitive channels while Na_V1.8 is unaffected.
  - "Nav1.8-null mice show negligible responses to noxious cold and to mechanical stimulation at low temperatures" (PMID 17568746).

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous germline missense variant in SCN10A (for example L554P) **leads to** a Na_V1.8 α-subunit with altered gating (shown in vitro; PMID 23115331).
2. Altered gating **results in** gain of function. Depending on the variant, this means one or more of:
   - (a) a stronger response to depolarization or hyperpolarized activation (L554P, I1706V);
   - (b) impaired fast inactivation and larger resurgent currents (G1662S).
   (Shown by voltage clamp; PMIDs 23115331, 23986244; Han 2014.)
3. Extra TTX-R sodium current in small-diameter DRG nociceptors **leads to** a lower current threshold and more firing in response to stimuli (shown by current clamp in rodent DRG neurons).
4. Nociceptor hyperexcitability **results in** ectopic or exaggerated nociceptive signalling to the dorsal horn. This step is inferred, not directly shown in patients.
5. In some carriers, hyperexcitability may be associated with distal degeneration of small fibers (reduced IENFD in the index family). Whether excess sodium influx causes axonal degeneration is **inferred**; the mechanism was not shown for Na_V1.8. The data also conflict: the Chidiac 2021 knock-in mouse had normal IENFD (PMC8671994).
6. **Clinical outcome:** paroxysmal, length-dependent burning pain, itch, allodynia, and hyperalgesia in the distal lower limbs.
   - **Branch:** some variants (M650K, V1287I) give mixed or partial loss-of-function profiles and atypical phenotypes, such as erythromelalgia or temperature dysregulation.
7. **Penetrance branch:** many carriers in the population have no pain (UK Biobank). Additional factors, still unidentified, are probably needed. This is inferred.

**Detail**
- **Protein structure:** cryo-EM structures of human Na_V1.8 have been solved at 2.7–3.2 Å (PDB 7WE4, 7WEL, 7WFR, 7WFW; Huang et al. 2022 PNAS, PMC9335304).
  - The interface between voltage-sensing domain I (VSDI) and the pore domain sets the channel's characteristic high-voltage activation.
  - Thr397 and Gly1406 allosterically set selectivity for A-803467.
- **Physiological role:** in SNS (Na_V1.8)-null mice, "all slow TTX-resistant currents are encoded by the sns gene" (Akopian 1999, Nat Neurosci 2:541–8, PMID 10448219).
- **Not documented:** metabolic, immune, epigenetic, and omics data.

**Suggested GO terms**
- GO:0005248 voltage-gated sodium channel activity
- GO:0035725 sodium ion transmembrane transport
- GO:0019233 sensory perception of pain
- GO:0050965 detection of temperature stimulus involved in sensory perception of pain
- GO:0086010 membrane depolarization during action potential
- GO:0001518 voltage-gated sodium channel complex (cellular component)

**Suggested CL terms**
- CL:0000198 pain receptor cell (nociceptor)
- CL:1001451 sensory neuron of dorsal root ganglion
- C-fiber neurons (verify the CL term)

---

## 7. Anatomical structures

- **Organ and system:** the peripheral nervous system (somatosensory, small afferent fibers). Skin is affected through epidermal nerve endings.
- **Suggested UBERON terms:**
  - UBERON:0000044 dorsal root ganglion
  - UBERON:0001021 nerve
  - UBERON:0001003 skin epidermis
  - UBERON:0002398? (verify); UBERON:0002387 pes (foot)
  - UBERON:0000978 leg
- **Cells:** small-diameter DRG nociceptors (C-fibers). Na_V1.8 sits at superficial nociceptive endings (PMID 17568746).
- **Subcellular:** plasma membrane and axonal membrane of peripheral terminals and axons (GO:0005886, GO:0030424).
- **Lateralization:** bilateral and distal (length-dependent), as inferred from the "distal lower extremities" description.

---

## 8. Temporal development

- **Onset:** adult. In the index family, the father's onset was at 57 years and the son's at 39 years (OMIM and Faber summaries).
- **Course:** episodic or paroxysmal pain, possibly against a background of chronic small-fiber neuropathy.
- **Duration:** likely lifelong.
- **Not available:** formal staging, natural history, remission data, and critical periods.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (OMIM, MONDO). Father-to-son transmission confirms it is not X-linked.
- **Penetrance:** likely incomplete, based on UK Biobank carrier data for Na_V1.8 gain-of-function variants.
- **Expressivity:** variable within the family (itch and burning pain in the father; allodynia, hyperalgesia, and complete denervation in the son).
- **Not reported:** anticipation, mosaicism, founder effects, and a role for consanguinity.
- **Prevalence:** unknown; the disease is ultra-rare, with 2 families on record (OMIM/PanelApp). The geography and ancestry of the families were not retrieved. Sex ratio cannot be estimated.
- **SFN context:** SCN10A variants are found in about 3.7% of patients with pure SFN (Eijkenboom 2019). MedlinePlus gives "approximately 5 percent of cases of small fiber neuropathy."

---

## 10. Diagnostics

- **Clinical assessment:** clinical history and neurological examination.
- **Quantitative sensory testing (QST):** a standard workup for SFN.
- **Skin biopsy with IENFD (PGP9.5 immunostaining):** may be reduced (Faber 2012).
- **Nerve conduction studies:** expected to be normal, since small-fiber disease spares large fibers.
- **Microneurography:** a research tool. For example, it showed increased activity-dependent slowing in mechano-insensitive C-fibers (CMi) in the M650K patient (Kist 2016).
- **Genetic testing:**
  - SCN10A is on the Genomics England "Pain syndromes" panel (PanelApp 288).
  - The recommended approach is panel or exome sequencing that includes SCN9A, SCN10A, SCN11A, and TRPA1.
  - Eijkenboom 2019 concludes that screening these genes "should be considered in patients with pure SFN, independently of clinical features or underlying conditions."
  - Interpreting a variant needs functional evidence (patch clamp in DRG neurons), because many carriers in the population are unaffected.
  - Chromosomal microarray, karyotyping, repeat-expansion testing, and mitochondrial testing are not relevant.
- **Differential diagnosis:**
  - FEPS1 (TRPA1): infantile onset, upper-body pain.
  - FEPS3 (SCN11A).
  - SCN9A disorders: inherited erythromelalgia, paroxysmal extreme pain disorder, SFN.
  - Acquired SFN: diabetes, which was present in the son of the index family; others such as amyloid are standard considerations (not retrieved).
- **Screening:** no newborn or population screening. Cascade testing of relatives is possible.

---

## 11. Outcome and prognosis

- **Mortality:** no data showing an effect on mortality or life expectancy.
- **Morbidity:** chronic or episodic neuropathic pain.
- **Not available:** quality-of-life studies, prognostic factors, and biomarkers.

---

## 12. Treatment

No FEPS2-specific trials were found. Management is inferred from the treatment of neuropathic pain and SFN; specific drugs used in the index family were not retrieved.

- **Selective Na_V1.8 inhibition (mechanism-matched):**
  - **Suzetrigine (VX-548, Journavx)** was approved by the FDA on 30 January 2025 for "moderate to severe acute pain in adults." It is a selective Na_V1.8 blocker (https://www.fda.gov/news-events/press-announcements/fda-approves-novel-non-opioid-treatment-moderate-severe-acute-pain).
  - It is contraindicated with strong CYP3A inhibitors, and headache was the most common adverse effect.
  - A phase 2 trial in sciatica showed it was no better than placebo at 12 weeks (news summaries, e.g. https://www.ajmc.com/view/suzetrigine-the-first-non-opiate-pain-therapy-is-fda-approved).
  - It has not been tested in FEPS2. Using it there is a rational hypothesis for genotype-guided treatment, not established practice.
- **Tool compound:** A-803467 is a selective Na_V1.8 blocker used in research (PMC9335304).
- **Not reported for FEPS2:** gene, RNA, or cell therapy; surgery; and NCT registrations.
- **Suggested NCIT terms:** "Sodium Channel Blocker"; "Analgesic Agent"; "Pain Management"; "Genetic Counseling" (codes to be verified).

---

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling:** each child of a heterozygous carrier has a 50% risk of inheriting the variant. Penetrance is uncertain, so predictive testing should be framed with care.
- **Tertiary prevention:** avoiding pain triggers.
  - Cold is a plausible trigger based on mouse data (PMID 17568746). This is **not** documented in patients.
  - Glycemic control where diabetes coexists (inferred).
- **Vaccines and public-health measures:** not applicable.

---

## 14. Other species

- **Naturally occurring disease:** no SCN10A disease was found in animals (OMIA was not checked directly).
- **Orthologs (IDs to be verified):**
  - Mouse *Scn10a* (NCBI Taxon 10090)
  - Rat *Scn10a* (NCBI Taxon 10116; Na_V1.8 was first cloned there as SNS/PN3)
- **Conservation:** the human G1662S position is conserved as mouse G1663S (Chidiac 2021).
- **Zoonotic potential:** none.

---

## 15. Model organisms

| Model | Phenotype | Ref |
|---|---|---|
| *Scn10a* (SNS)-null mouse | Viable and fertile; loss of slow TTX-R current; nociceptive deficits; "SNS is involved in pain pathways" | Akopian 1999, PMID 10448219 |
| Na_V1.8-null mouse | Negligible responses to noxious cold and to cold mechanical stimuli | Zimmermann 2007, PMID 17568746 |
| *Scn10a* G1663S knock-in mouse (models human G1662S) | Normal DRG *Scn10a* expression and IENFD; increased von Frey mechanical sensitivity; sex-dependent heat and cool sensitivity (homozygous females more sensitive to acetone); "moderate but consistent increased sensitivity" | Chidiac et al. 2021, Front Pharmacol, doi:10.3389/fphar.2021.780132, PMC8671994 |
| Rodent DRG neurons transfected with mutant Na_V1.8 (L554P, A1304T, I1706V, G1662S, M650K) | Current-clamp hyperexcitability (or reduced firing for M650K) | PMIDs 23115331, 23986244; Han 2014; Kist 2016 |
| ND7/23 neuroblastoma cells | Heterologous gating studies | Kist 2016 |

- **Limitations:** no L554P knock-in mouse has been reported in the retrieved sources. The G1663S mouse reproduces hypersensitivity but not fiber loss. Human iPSC-derived sensory neurons carrying FEPS2 variants were not found.
- **Resources:** MGI (*Scn10a*), IMSR.

---

## Key references

- Faber CG et al. 2012. PNAS 109:19444–9. PMID 23115331.
- Huang J et al. 2013. J Neurosci 33:14087–97. PMID 23986244.
- Han C et al. 2014. JNNP 85:499–505. doi:10.1136/jnnp-2013-306095.
- Kist AM et al. 2016. PLoS One 11:e0161789. PMC5012686.
- Eijkenboom I et al. 2019. JNNP 90:342–52. doi:10.1136/jnnp-2018-319042.
- Chidiac C et al. 2021. Front Pharmacol. PMC8671994.
- Huang X et al. 2022. PNAS (Na_V1.8 cryo-EM). PMC9335304.
- Akopian AN et al. 1999. Nat Neurosci. PMID 10448219.
- Zimmermann K et al. 2007. Nature. PMID 17568746.
- 2023 review of SCN10A disease variants (most are gain-of-function, a few reduce excitability). PMID 37695396.
- UK Biobank Na_V gain-of-function carrier analysis: https://www.ukbiobank.ac.uk/publications/nav1-7-1-8-and-1-9-mutations-linked-to-painful-channelopathies-have-no-pain-phenotype-in-uk-biobank/
- FDA suzetrigine approval, 30 January 2025: https://www.fda.gov/news-events/press-announcements/fda-approves-novel-non-opioid-treatment-moderate-severe-acute-pain

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 5 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 11 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17568746` *(abstract only)*: "essential for pain at low temperatures"
  - closest text in source: "Evolutionary pressure to enforce protective behaviour requires that damage-sensing neurons (nociceptors) continue to function at low temperatures"
- `PMID:17568746` *(abstract only)*: "Nav1.8-null mice show negligible responses to noxious cold and to mechanical stimulation at low temperatures"
  - closest text in source: "Consistent with this concept is the observation that Na(v)1.8-null mutant mice show negligible responses to noxious cold and mechanical stimulation at low temperatures"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0033497` (1 mention) - the report calls it "verify"; HP calls it **Tip variant segmental glomerulosclerosis**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002459` (obsolete Dysautonomia) (1 mention) - replaced by `HP:0012332`

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.