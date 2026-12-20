---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-19T21:38:12.831911'
end_time: '2026-12-19T21:40:52.167304'
duration_seconds: 159.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Hypertryptophanemia
  mondo_id: MONDO:0010907
  category: Mendelian
  causal_genes: TDO2
  omim_id: OMIM:600627
  synonyms: hypertryptophanemia; tryptophan 2,3-dioxygenase deficiency; TDO2 deficiency;
    TDO2-related hypertryptophanemia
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
  web_search_requests: 11
  num_turns: 20
  total_cost_usd: 0.7748780149999999
  session_id: 3e0c645b-65fd-45d7-9414-93a54a67454f
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 18
  assistant_text_blocks: 3
citation_count: 19
reference_validation:
  total_references: 6
  verified: 6
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:6883719
  relevance_assessed: 6
  on_topic: 3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 13
  verified: 7
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 6
  labels_variant: 1
  obsolete_terms:
  - term_id: GO:0019441
    ontology_label: obsolete L-tryptophan catabolic process to L-kynurenine
    replaced_by: GO:0006569
  not_configured: 4
  not_configured_terms:
  - OMIM:600627
  - ORPHA:2224
  - DOID:0111703
  - MGI:1928486
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Hypertryptophanemia
- **MONDO ID:** MONDO:0010907 (if available)
- **Causal gene(s):** TDO2
- **OMIM:** OMIM:600627
- **Synonyms:** hypertryptophanemia; tryptophan 2,3-dioxygenase deficiency; TDO2 deficiency; TDO2-related hypertryptophanemia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Hypertryptophanemia** covering all of the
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

Let me write a script file instead.

Still researching: I've retrieved the key human case paper and the mouse model. Next I'll check ontology IDs, then write the report.

**Interpretation:** This report covers MONDO:0010907 / OMIM:600627, familial hypertryptophanemia. Its causal gene is **TDO2**, which encodes tryptophan 2,3-dioxygenase (HGNC:11708, NCBI Gene 6999, at 4q32.1). That ID set is cross-referenced to Orphanet ORPHA:2224 ([search summary of OMIM cross-references](https://www.kegg.jp/entry/H02545); [MedGen 419177](https://ncbi.nlm.nih.gov/medgen/419177)).

**Limits on the sources:**
- My shell and E-utilities access was blocked. Several database pages (OMIM, MedGen, KEGG, Orphanet, PubMed) were refused by the proxy or blocked by a browser check.
- So the evidence base is mainly the full text of Ferreira et al. 2017 (PMID 28285122, read via PMC), search-engine summaries of aggregator pages, and the open-access mouse paper.
- The PubMed abstract page could not be fetched. Direct quotes come from the PMC copy of the paper and are kept short.
- Any statement I could not retrieve is flagged as not retrieved.

---

# Familial hypertryptophanemia (TDO2 deficiency)

## 1. Disease information

**Overview.** This is a rare inborn error of tryptophan catabolism. Plasma tryptophan stays high for life, and blood serotonin is often high as well.
- Ferreira et al. (2017) reported "the first human case of hypertryptophanemia confirmed to be due to TDO deficiency." The patient was a compound heterozygote for two TDO2 variants ([Ferreira et al., Mol Genet Metab 2017;120(4):317–324, PMID 28285122, DOI 10.1016/j.ymgme.2017.02.009, PMC5421356](https://pmc.ncbi.nlm.nih.gov/articles/PMC5421356)).
- The authors concluded that "the biochemical phenotype of hypertryptophanemia and hyperserotoninemia … does not appear to have significant clinical consequences" (PMID 28285122).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0010907 (familial hypertryptophanemia) |
| OMIM | 600627 (HYPTRP; listed as "[?Hypertryptophanemia]" in [LOVD](https://databases.lovd.nl/shared/diseases/06609)) |
| Orphanet | ORPHA:2224 |
| MedGen | 419177 |
| KEGG Disease | H02545 |
| Disease Ontology | DOID:0111703 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0111703)) |
| HPO (core lab feature) | HP:0500134 (Hypertryptophanemia), defined as "An increased amount of tryptophan in the blood" |
| ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific code was confirmed. |

**Synonyms:** hypertryptophanemia; familial hypertryptophanemia; tryptophan 2,3-dioxygenase deficiency; TDO deficiency; TDO2-related hypertryptophanemia. An older descriptive name is "hypertryptophanemia, tryptophanuria and indoleketonuria" (Snedden et al. 1983, PMID 6883719).

**Data source type:** The evidence comes from individual case and family reports and from newborn-screening series. No registry or EHR cohort exists.

## 2. Etiology

**Cause**
- The cause is biallelic loss of function of TDO2, which encodes the mainly hepatic, heme-dependent enzyme that catalyzes the first and rate-limiting step of the kynurenine pathway ([GeneCards](https://www.genecards.org/card/TDO2); [NCBI Gene 6999](https://ncbi.nlm.nih.gov/gene/6999)).
- Molecular proof exists for **one** individual (PMID 28285122).
- Earlier families were never genotyped, so it is unknown whether they had TDO2 deficiency:
  - Snedden 1982 (NEJM letter, 307:1405)
  - Snedden 1983, PMID 6883719
  - Martin 1995, PMID 7628119
  - Tada 1963 and Wong 1976, cited in PMC5421356; PMIDs not retrieved

**Genetic risk factors:** Pathogenic TDO2 alleles c.491dup (p.Ile165Aspfs\*12) and c.324G>C (p.Met108Ile) (PMID 28285122). No susceptibility loci or modifier genes have been reported.

**Environmental and dietary factors**
- Tryptophan intake from dietary protein sets the substrate load.
- In the index patient, an oral tryptophan load (50 mg/kg) raised plasma tryptophan from 295 to 544 µmol/L and serum serotonin from 1.6 to 2.1 µmol/L. The infant became somnolent during the test (PMC5421356).

**Protective factors:** None are known. Dietary protein restriction lowers plasma tryptophan only partly (see §12).

**Gene–environment interaction:** The phenotype depends on diet, because the substrate load comes from food. Protein restriction lowered plasma tryptophan but did not normalize serotonin (PMC5421356). No CTD or GxE database data were retrieved.

## 3. Phenotypes

| Phenotype | Type | Evidence and frequency | Suggested HPO |
|---|---|---|---|
| Elevated plasma tryptophan | Lab | In the index case: 479 µmol/L at day 21 (normal 11–64); mean 239 µmol/L to age 26 (range 161–385; normal <51). Present in all reported cases. Snedden/Martin siblings: 406.9–476.7 µmol/L. | HP:0500134 (Hypertryptophanemia) |
| Hyperserotoninemia (blood) | Lab | Index case: mean 2.024 µmol/L at age 26 (normal 0.17–1.174). It "always remained elevated" on diet (1.4–2.7 µmol/L). | No HP ID retrieved |
| Tryptophanuria / indoleketonuria | Lab | Snedden/Martin siblings. In the index case, "No unusual urinary indole metabolites were found" at screening. | No HP ID retrieved |
| Urinary 5-HIAA high-normal | Lab | Index case: 37 µmol/day | No HP ID retrieved |
| Intellectual disability, mood swings, exaggerated affect, "hypersexual behavior" | Behavioral | Two siblings, Martin 1995 (PMID 7628119): "Mild and moderate mental retardation with exaggerated affective responses, periodic mood swings and apparent hypersexual behavior." Not confirmed as TDO2-related. One sibling had possible congenital rubella, which confounds this. | No HP ID retrieved |
| Growth delay, ataxia, pellagra-like photosensitive rash | Signs | Tada et al. case only (9-year-old girl, consanguineous parents, fasting Trp 91 µmol/L). Not genotyped. | No HP ID retrieved |
| Somnolence after a tryptophan load | Sign | Index case at 3 months | No HP ID retrieved |
| Recurrent first-trimester miscarriage | Reproductive | Index case: 2 losses. The authors say a single case cannot establish a link. | No HP ID retrieved |

**Index-case findings that argue against a clinical phenotype:**
- Normal growth and development.
- No depressive symptoms (CES-D), good sleep quality (PSQI), and no psychiatric problems on the PDSQ.
- The authors "were unable to find any significant behavioral, physical or pathological effects" (PMC5421356).

**Onset and course:**
- The biochemical phenotype is present from the neonatal period and is lifelong and stable.
- The NIH/GARD record lists onset from birth to childhood ([GARD](https://rarediseases.info.nih.gov/assets/singles/2871.json)).

**Quality of life:** No QoL instrument data exist. In the one genotyped adult, standardized questionnaires were normal.

## 4. Genetic and molecular information

**Gene:** TDO2, HGNC:11708; NCBI Gene 6999; UniProt P48775; chromosome 4q32.1.
- The protein is a heme-dependent dioxygenase that converts L-tryptophan to N-formyl-L-kynurenine.
- Expression is liver-biased (NCBI liver RPKM 202.8) ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/6999)).

**Pathogenic variants** (germline, compound heterozygous; PMID 28285122 / PMC5421356):

| Variant | Class | Frequency | Functional effect |
|---|---|---|---|
| c.491dup, p.Ile165Aspfs\*12 (paternal) | Frameshift | ExAC 1/121,218 chromosomes | No soluble protein in *E. coli*. No activity in HeLa cells, while mRNA was similar to wild type, which points to a translation or stability defect. Loss of function. |
| c.324G>C, p.Met108Ile (maternal) | Missense at a residue conserved in mammals | Absent from ExAC | Tetrameric and active: kcat 0.66 vs 0.54 s⁻¹; Km 236 vs 132 µM. Much weaker L-Trp binding at the regulatory exo site (KD 11 vs 0.11 µM) and at the active site (220 vs 30 µM). "Markedly increased susceptibility for degradation." Partial loss of function. |

- ClinVar classification and gnomAD frequencies were not retrieved. A ClinVar Miner page for MONDO:0010907 exists ([link](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/10907/submitter/3)), but its contents were not read.
- Modifier genes, epigenetic changes and chromosomal abnormalities: none reported.

## 5. Environmental information

There are no toxins or infectious agents in the cause. Dietary protein and tryptophan intake are the only lifestyle factors that act on the biochemical phenotype (PMC5421356).

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic TDO2 loss-of-function variants **lead to** absent protein (frameshift allele) or an unstable, poorly binding enzyme (Met108Ile) in hepatocytes. This was shown in vitro (PMID 28285122).
2. Loss of hepatic TDO activity **results in** failure of the first, rate-limiting step of tryptophan oxidation to N-formylkynurenine through the kynurenine pathway. This is inferred from the enzyme's function and the variant data.
3. Reduced hepatic clearance **leads to** persistent hypertryptophanemia. This was shown in humans and in Tdo2⁻/⁻ mice, where plasma Trp was about 9.3-fold higher ([Kanai et al., Mol Brain 2009;2:8, PMC2673217](https://pmc.ncbi.nlm.nih.gov/articles/PMC2673217)).
4. The extra tryptophan is diverted into other pathways. The chain branches here:
   - **4a.** More substrate for the serotonin pathway **results in** hyperserotoninemia (shown in humans) and higher brain Trp, 5-HT and 5-HIAA in the hippocampus and midbrain (shown in mice).
   - **4b.** Renal overflow **results in** tryptophanuria and, in some families, indole ketone excretion (Snedden 1983, PMID 6883719). The link to TDO2 is inferred.
   - **4c.** Paradoxically, plasma kynurenine was about 2-fold higher in knockout mice, probably through extrahepatic IDO activity. This is a mouse finding, and the mechanism was not proven.
5. Clinical consequences in humans are minimal or none in the genotyped case. In mice, raised brain serotonin goes with reduced anxiety and more adult hippocampal neurogenesis. Whether that happens in humans is unknown (inferred).
   - The neuropsychiatric and pellagra-like features in older, ungenotyped reports remain unexplained. If they are real, the pellagra-like rash could reflect reduced NAD synthesis from tryptophan, but this is speculative.

**Ontology suggestions**
- GO molecular function: GO:0004833 (tryptophan 2,3-dioxygenase activity)
- GO process: "tryptophan catabolic process to kynurenine." GO:0019441 is used by some resources, but one source marks it obsolete. Check QuickGO before using it.
- Cell type: CL:0000182 (hepatocyte)
- Chemicals: CHEBI:16828 (L-tryptophan); CHEBI:28790 (serotonin)
- Subcellular site: cytosol. Not verified from UniProt; no GO CC ID retrieved.

**Molecular profiling:** No transcriptomic, proteomic, single-cell or other omics data exist for patients. Plasma amino acids and serotonin are the only profiles available.

## 7. Anatomical structures

- **Primary organ:** UBERON:0002107 (liver), where the enzyme is lost.
- **Cell type:** CL:0000182 (hepatocyte).
- **Secondary effects:** blood (hyperserotoninemia, presumably platelet-stored serotonin; not directly assessed) and kidney (tryptophanuria).
- **Brain:** possible involvement, shown in mice only.
- No structural pathology has been reported. Lateralization does not apply.

## 8. Temporal development

- **Onset:** congenital or neonatal. In the index case it was detected on newborn screening at day 3 (blood spot 129 µmol/L).
- **Course:** a chronic, lifelong, stable biochemical state from birth to at least age 28. It does not progress and does not remit spontaneously (PMC5421356).
- **Critical periods:** the authors raised pregnancy as a possible window of concern because of two miscarriages, but did not establish it.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, according to OMIM, Orphanet, LOVD and GARD summaries.
  - In the index family, the parents were unrelated, carried one variant each, and had normal Trp (father 30 µmol/L, mother 23 µmol/L).
  - Martin 1995 found abnormal urinary metabolites in the mother and a half-sibling. They suggested "an autosomal recessive gene with minor expression in some heterozygotes" (PMID 7628119).
  - The Tada case had consanguineous parents.
- **Prevalence:** Orphanet-derived listing gives "No data available" ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2341)). Screening data:
  - Manchester neonatal screen: Trp >49 µmol/L in **12/1,196,113** infants (about 1 per 100,000), judged benign.
  - Quebec urine screen: tryptophanuria in 56/2,469,929 infants, never as an isolated finding (cited in PMC5421356).
- **Penetrance and expressivity:** the biochemical trait appears fully penetrant. Clinical penetrance is uncertain and possibly nil.
- **Anticipation, mosaicism, founder effects, carrier frequency:** none reported, and no data.
- **Populations:** cases come from Canada (Alberta; the Snedden/Martin family), Japan (Tada) and others. The sex ratio cannot be estimated from so few cases (a female index case; affected siblings of both sexes).

## 10. Diagnostics

**Biochemical tests**
- Plasma amino acids by quantitative methods show isolated, persistent high tryptophan.
- Whole-blood or serum serotonin is high.
- Urinary indoles and 5-HIAA are usually normal or high-normal.
- An oral tryptophan load test was done in infancy (PMC5421356).

**Newborn screening:** the index case was found by thin-layer chromatography of blood spots.

**Genetic testing:** TDO2 sequencing by single-gene test, exome or panel. Expression studies of the variants supported pathogenicity. No specific GTR panels were retrieved. CMA, karyotype, mtDNA and repeat testing do not apply.

**Differential diagnosis**
- Tryptophanuria with dwarfism (Tada-type; [MalaCards](https://malacards.org/card/tryptophanuria_with_dwarfism)).
- Hartnup disorder: tryptophanuria with *low* plasma Trp. This is a general fact; it was not retrieved here.
- Dietary or supplement-related elevation.
- Hyperserotoninemia from other causes, such as carcinoid. Not retrieved.

**Diagnostic criteria:** no formal criteria exist.

## 11. Outcome and prognosis

- The genotyped adult had normal survival, growth and development and no psychiatric morbidity at age 26–28. The authors conclude the condition is likely benign (PMID 28285122).
- Mortality, life expectancy and QoL data do not exist.
- The older ungenotyped siblings had intellectual disability (PMID 7628119), so it is unclear whether some genotypes or confounders carry morbidity.

## 12. Treatment

- No disease-specific pharmacotherapy, gene therapy or clinical trial was found.
- **Dietary protein restriction** (no NCIT ID retrieved) was used in infancy (mean Trp 126 µmol/L) and again from age 28. Plasma Trp "normalized only occasionally," and serotonin stayed high (PMC5421356).
- **Nicotinamide** is reported to have helped the rash in Wong's (ungenotyped) case.
- Given the benign phenotype, monitoring without treatment appears reasonable. This is my inference, not a published guideline.

## 13. Prevention

- No primary prevention applies.
- Newborn amino-acid screening can detect the condition, but it is not a target disorder and screening series judge it benign.
- Genetic counseling should follow autosomal recessive principles: 25% recurrence risk for carrier parents.

## 14. Other species

No naturally occurring disease was found; OMIA was not searched successfully. TDO is conserved, including Drosophila *vermilion*, whose loss causes eye-pigment (ommochrome) loss ([HAMAP MF_03020](https://hamap.expasy.org/rule/MF_03020)). There is no zoonotic relevance.

## 15. Model organisms

**Tdo2⁻/⁻ mouse** (mouse Tdo2, [MGI:1928486](https://www.informatics.jax.org/marker/gograph/MGI:1928486)), described by Kanai et al., Mol Brain 2009;2:8 ([PMC2673217](https://pmc.ncbi.nlm.nih.gov/articles/PMC2673217); PMID not retrieved).

What the model shows:
- Plasma Trp **9.3-fold** higher than wild type; kynurenine 2-fold higher; kynurenic acid unchanged.
- Higher Trp, 5-HT and 5-HIAA in hippocampus and midbrain.
- Reduced anxiety in the elevated plus maze and open field tests.
- More adult neurogenesis (BrdU co-labeling).
- IDO-knockout mice did not have raised plasma Trp, which shows the effect is specific to TDO.
- According to the summary of Ferreira et al., knockout mice show no fertility effect.

How well it matches human disease:
- It reproduces the biochemistry (hypertryptophanemia and higher serotonin) well.
- Its behavioral findings have not been tested in humans.
- Limitation: it is a full knockout, unlike the human hypomorphic Met108Ile allele.

**In vitro models:** recombinant expression in *E. coli* and HeLa cells was used to characterize the human variants (PMID 28285122).

---

## Evidence summary (key citations)
- Ferreira P, Shin I, Sosova I, et al. *Hypertryptophanemia due to tryptophan 2,3-dioxygenase deficiency.* Mol Genet Metab 2017;120(4):317–324. **PMID 28285122**. Human clinical case plus in vitro functional data. https://pmc.ncbi.nlm.nih.gov/articles/PMC5421356
- Martin JR, Mellor CS, Fraser FC. *Familial hypertryptophanemia in two siblings.* Clin Genet 1995;47(4):180–183. **PMID 7628119**. Human; not genotyped.
- Snedden W, Mellor CS, Martin JR. *Familial hypertryptophanemia, tryptophanuria and indoleketonuria.* Clin Chim Acta 1983;131(3):247–256. **PMID 6883719**. Human; not genotyped.
- Snedden W et al. NEJM 1982;307(22):1405 (letter; PMID not retrieved).
- Kanai M et al. *Tryptophan 2,3-dioxygenase is a key modulator of physiological neurogenesis and anxiety-related behavior in mice.* Mol Brain 2009;2:8. Mouse model. https://pmc.ncbi.nlm.nih.gov/articles/PMC2673217
- Database and aggregator pages: [MedGen 419177](https://ncbi.nlm.nih.gov/medgen/419177), [KEGG H02545](https://www.kegg.jp/entry/H02545), [LOVD](https://databases.lovd.nl/shared/diseases/06609), [GARD](https://rarediseases.info.nih.gov/assets/singles/2871.json), [Phenodis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2341), [NCBI Gene 6999](https://ncbi.nlm.nih.gov/gene/6999), [GeneCards TDO2](https://www.genecards.org/card/TDO2), [ChEBI 16828](https://www.ebi.ac.uk/chebi/CHEBI:16828), [ChEBI 28790](https://www.ebi.ac.uk/chebi/CHEBI:28790), [UBERON:0002107](https://identifiers.org/uberon/UBERON:0002107), [CL:0000182](https://data.4dnucleome.org/ontology-terms/CL:0000182/), [GO:0004833](https://zfin.org/GO:0004833)

**Gaps:**
- Not retrieved: ICD and MeSH codes, ClinVar and gnomAD records, PMIDs for Tada 1963, Wong 1976 and Kanai 2009, and later mechanistic papers on TDO variants.
- No evidence exists for QoL, epidemiology beyond screening, treatment trials, or animal disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 6 |
| On topic | 3 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:6883719` *(abstract only)*: "hypertryptophanemia, tryptophanuria and indoleketonuria"
  - Text part not found as substring: 'hypertryptophanemia, tryptophanuria and indoleketonuria' (note: only abstract available for PMID:6883719, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 13 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 7 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0019441` (obsolete L-tryptophan catabolic process to L-kynurenine) (1 mention) - replaced by `GO:0006569`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0004833` (4 mentions) - the report calls it "tryptophan 2,3-dioxygenase activity"; GO calls it **L-tryptophan 2,3-dioxygenase activity**, and lists "tryptophan 2,3-dioxygenase activity" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:600627` (1 mention)
- `ORPHA:2224` (2 mentions), reported as "Orphanet"
- `DOID:0111703` (3 mentions)
- `MGI:1928486` (3 mentions)

7 of 13 terms resolved to a current term; the rest could not be looked up either way.