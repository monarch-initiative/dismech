---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T05:13:05.206390'
end_time: '2026-12-06T05:16:12.239230'
duration_seconds: 187.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Radiodermatitis
  mondo_id: MONDO:0043771
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: dermatitis radiation; radiation dermatitis; radiation-induced dermatitis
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
  num_turns: 25
  total_cost_usd: 1.0824273
  session_id: 0ae5aca9-5ded-402a-8c75-8dde061feba6
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 21
  assistant_text_blocks: 2
citation_count: 37
reference_validation:
  total_references: 38
  verified: 38
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 3
  quotes_unsupported: 9
  unsupported_quote_references:
  - PMID:30613164
  - PMC:PMC6306060
  - PMID:28503074
  - PMID:30270415
  - PMC:PMC1867194
  - PMID:28003769
  quotes_not_checkable: 2
  relevance_assessed: 38
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0043771
    reported_labels:
    - MONDO
    ontology_label: radiodermatitis
  - term_id: GO:0005634
    reported_labels:
    - Subcellular:** Nucleus/chromatin, where DNA double-strand breaks occur
    ontology_label: nucleus
  labels_variant: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Radiodermatitis
- **MONDO ID:** MONDO:0043771 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** dermatitis radiation; radiation dermatitis; radiation-induced dermatitis
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Radiodermatitis** covering all of the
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

Still gathering sources from searches; next I'm looking up risk factors, key trials, grading scales, genetics/GWAS, and animal models.

I have enough sources now and am writing the report.

# Radiodermatitis (MONDO:0043771): Disease Characteristics Report

**How this report was scoped:** MONDO:0043771 is taken to mean radiation-induced skin injury of every kind. That covers acute and chronic radiodermatitis from therapeutic radiotherapy (RT), and also skin injury from fluoroscopically guided procedures. **No causal gene is recorded, and the disease has none.** It is an environmental and iatrogenic injury caused by ionizing radiation, and germline genetic factors only modify how severe it gets.

**Search limitations:** I could only use web search; direct PubMed/E-utilities queries were not permitted. PMIDs are given only where a retrieved record showed them. Other studies are cited by journal, year and URL, and some quotes come from search snippets, not full abstracts. Ontology IDs marked "suggested" were not looked up in the ontology browsers during this session, so check them before importing.

---

## 1. Disease Information

**Overview**
- MeSH defines radiodermatitis as "a cutaneous inflammatory reaction occurring as a result of exposure to ionizing radiation" ([MeSH D011855](https://meshb.nlm.nih.gov/record/ui?ui=D011855)).
- It is the most common side effect of radiotherapy. "Approximately 95% of patients receiving radiotherapy (RT) will ultimately develop radiation-induced dermatitis (RID) during or after the course of treatment" (Iacovelli et al., PMID 32587626, [PMC7295106](https://pmc.ncbi.nlm.nih.gov/articles/PMC7295106)).
- It is split into acute and chronic forms. "Chronic effects take months to years to develop after exposure to ionizing radiation" (Wei et al., *Cancer Manag Res* 2019, PMID 30613164, [PMC6306060](https://pmc.ncbi.nlm.nih.gov/articles/PMC6306060/)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0043771 | provided |
| MeSH | **D011855** "Radiodermatitis". The D011880 seen in some sources is not this term. | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D011855) |
| ICD-10 | L58 (L58.0 acute; L58.1 chronic; L58.9 unspecified) | [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/l58) |
| ICD-11 | EL60 "Acute radiodermatitis following radiotherapy". I did not retrieve the chronic code. | [findacode](https://www.findacode.com/icd-11/code-464336101.html) |
| OMIM / Orphanet | Not applicable; no Mendelian entry | — |
| CTCAE v5 term | "Dermatitis radiation" | [PMC6223003 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6223003/table/Tab2) |

**Synonyms:** radiation dermatitis; dermatitis radiation; radiation-induced dermatitis (RID); radiation-induced skin reaction (RISR); radiation-induced skin injury (RISI); acute radiation dermatitis (ARD); chronic radiation dermatitis; fluoroscopy-induced radiation skin injury.

**Type of evidence:** The information is aggregated at disease level, from reviews, RCTs, cohort studies and guidelines. Individual case data (EHR-type) appears mainly in reports of fluoroscopy injuries.

---

## 2. Etiology

### Causal factors
The cause is ionizing radiation reaching the skin. Most cases come from external-beam radiotherapy, especially for breast, head and neck, anal/vulvar and skin cancers. Some come from high-dose fluoroscopically guided interventions.
- Kole et al. state that "radiation dermatitis develops in a deterministic, dose-dependent manner with predictable timing" (PMID 28503074).
- Early transient erythema has a threshold of about 2 Gy. The threshold for hair loss is about 3 Gy ([DTIC report](https://apps.dtic.mil/sti/pdfs/ADA534607.pdf); [NCI/SIR fluoroscopy guidance](https://www.cancer.gov/about-cancer/causes-prevention/risk/radiation/interventional-fluoroscopy.pdf)).
- Chronic radiation-induced skin injury after fluoroscopy usually follows a cumulative peak skin dose of about 10 Gy or more ([PMC5489635](https://pmc.ncbi.nlm.nih.gov/articles/PMC5489635)). Incidence after fluoroscopic interventions is reported in PMID 31029387.

### Risk factors

**Treatment-related**
- Conventional fractionation, compared with hypofractionation. In a randomized trial of 287 women, physician-reported acute dermatitis was 36% with hypofractionation versus 69% with conventional fractionation (P<.001). Grade ≥2 acute toxicity was 47% versus 78% (Shaitelman et al., *JAMA Oncol* 2015, [PMC4635441](https://pmc.ncbi.nlm.nih.gov/articles/PMC4635441)).
- A tumour-bed boost.
- Bolus, chest-wall/post-mastectomy treatment, and dose inhomogeneity or hot spots.
- Concurrent systemic therapy, including tamoxifen use, which appears in the REQUITE erythema model ([PMC7664984](https://pmc.ncbi.nlm.nih.gov/articles/PMC7664984)).

**Patient-related**
- **BMI ≥25 kg/m².** A meta-analysis reported a risk ratio of 1.11 for acute radiation dermatitis ([PMC8060663](https://pmc.ncbi.nlm.nih.gov/articles/PMC8060663)).
- **Large breast volume.** It predicts moist desquamation (p<0.01 in univariate analysis, [PMC6223003](https://pmc.ncbi.nlm.nih.gov/articles/PMC6223003/table/Tab3)). Robijns et al. found "large breast volume as a risk factor for moist desquamation" (PMID 30270415).
- **Smoking.** The evidence is inconsistent. Smoking was significant in one multivariable analysis (p=0.034) but not for moist desquamation (p=0.48) ([PMC4799959](https://pmc.ncbi.nlm.nih.gov/articles/PMC4799959)).
- **Nasal *Staphylococcus aureus* colonization.** It predicted higher-grade dermatitis, which led to the decolonization trial ([JAMA Oncol 2023](https://jamanetwork.com/journals/jamaoncology/article-abstract/2804692)).

**Genetic risk factors (modifiers, not causes)**
- **XRCC1 −77T>C.** In 286 breast patients it was associated with grade ≥2 acute skin toxicity. The authors called the result exploratory (PMID 22248507).
- **ATM, GSTP1, SOD2, TGFB1, XPD (ERCC2), XRCC1** were tested for severe erythema after breast-conserving RT (PMID 22537351; [PMC3439287](https://pmc.ncbi.nlm.nih.gov/articles/PMC3439287)).
- **TGFB1 C-509T** has been linked to fibrosis in some cohorts ([PMC2360097](https://pmc.ncbi.nlm.nih.gov/articles/PMC2360097)) but not in others ([RACE data](https://eprints.soton.ac.uk/365577/1/RACE%2520R%2526O%25202010.pdf)).
- **ATM rs1801516** has been reported for late skin reactions ([PMC8540941](https://pmc.ncbi.nlm.nih.gov/articles/PMC8540941)).
- Replication is poor overall. A targeted-sequencing study (2021) concluded that no variant is firmly established as a risk factor ([PMC8540941](https://pmc.ncbi.nlm.nih.gov/articles/PMC8540941)).

**GWAS and polygenic models**
- A REQUITE GWAS of late breast toxicity in 1,640 patients did not replicate previously reported SNPs at the prespecified threshold ([PMC9486558](https://pmc.ncbi.nlm.nih.gov/articles/PMC9486558)).
- SNP-only models predicted poorly: AUC 0.49 for acute toxicity and c-index 0.54 for late toxicity ([Frontiers Oncol 2020](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2020.575909/full)).
- A University of Leicester thesis describes a PTPN3 (chromosome 9) signal for desquamation and ulceration, but it has not been peer-reviewed ([thesis](https://figshare.le.ac.uk/articles/thesis/Understanding_the_genetic_basis_of_radiotherapy_toxicity/29655950/1)).

### Protective factors
- **Hypofractionation** (PMC4635441).
- **Prophylactic interventions** endorsed by MASCC (Section 13).
- **No protective germline variants** have been established.

### Gene–environment interaction
Inherited variation in DNA-repair, oxidative-stress and TGF-β pathway genes (XRCC1, ATM, SOD2, GSTP1, TGFB1) is thought to change the tissue response for a given radiation dose. Clinical variables (BMI, breast size, fractionation) explain more of the variance than SNPs do (REQUITE, PMC7664984). This interaction is not curated in CTD.

---

## 3. Phenotypes

The grading below follows CTCAE v5 and RTOG ([PMC6223003](https://pmc.ncbi.nlm.nih.gov/articles/PMC6223003/table/Tab2)).

| Phenotype | Suggested HPO term | Onset / course | Frequency / notes |
|---|---|---|---|
| Erythema (faint to brisk) | HP:0010783 Erythema | Starts 2–3 weeks into RT; peaks around the end of RT up to 1–2 weeks after | Most patients; about 95% have some reaction (PMID 32587626) |
| Dry desquamation | HP:0040189 Scaling skin (suggested) | Mid to late RT | Grade 1 |
| Moist desquamation | HP:0200042 Skin ulcer / blistering terms (suggested) | Late RT; in skin folds first (grade 2), then confluent (grade 3) | Varies by site and risk factors |
| Edema of the treated skin | HP:0000969 Edema | Grades 2–3 | — |
| Hyperpigmentation | HP:0000953 Hyperpigmentation of the skin | Acute to subacute | Lower with hypofractionation (PMC4635441) |
| Pruritus | HP:0000989 Pruritus | During RT | Lower with mometasone (N06C4) |
| Pain, burning, stinging | HP:0012531 Pain | During RT | Significant rise in breast RT ([PMC4502437](https://pmc.ncbi.nlm.nih.gov/articles/PMC4502437)) |
| Epilation / alopecia | HP:0001596 Alopecia | Above about 3 Gy | RTOG grade 1 |
| Reduced sweating | HP:0000966 Hypohidrosis | — | RTOG grade 1 |
| Ulceration, necrosis, bleeding | HP:0200042 Skin ulcer | Grade 4, rare | Life-threatening category in CTCAE |
| Chronic: telangiectasia, atrophy, fibrosis, dyspigmentation | HP:0100585 Telangiectasia of the skin; HP:0100679 Lack of skin elasticity; skin fibrosis (suggested) | Months to years | No precise incidence data (Spałek, PMID 28003769) |

**Effect on quality of life**
- On Skindex-16, women receiving breast RT report itching, burning, pain, embarrassment, depression and less social interaction. In one pilot study, 108 of 111 patients (97.3%) reported symptoms ([PMC6463233](https://pmc.ncbi.nlm.nih.gov/articles/PMC6463233)).
- DLQI and Skindex-16 are the most commonly used tools ([scoping review 2025, PMC12587760](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12587760/)).

---

## 4. Genetic / Molecular Information
- **Causal genes:** None. This is not a Mendelian disease; it has no OMIM or ClinVar pathogenic variants.
- **Modifier or susceptibility genes (candidate-level evidence):**
  - XRCC1 (HGNC:12828), ATM (HGNC:795), TGFB1 (HGNC:11766), SOD2 (HGNC:11180), GSTP1 (HGNC:4638), ERCC2 (HGNC:3434).
  - All are germline common SNPs and all lack consistent replication (PMIDs 22248507, 22537351; PMC8540941). The HGNC IDs were not looked up in this session.
- **Somatic variants:** Not applicable.
- **Epigenetics:** I retrieved no human radiodermatitis-specific methylation data.
- **Chromosomal abnormalities:** Not applicable.

---

## 5. Environmental Information
- **Exposure:** Ionizing radiation (photons, electrons, protons) from therapeutic RT or interventional fluoroscopy. Accidental or nuclear exposure produces the cutaneous radiation syndrome.
- **Lifestyle:** Obesity (BMI) and smoking, with weaker evidence for smoking (PMC8060663; PMC4799959).
- **Infectious agents:** *Staphylococcus aureus* (NCBITaxon:1280). Colonization is associated with higher-grade dermatitis, and decolonization was protective in an RCT (NCT03883828; [JAMA Oncol 2023](https://jamanetwork.com/journals/jamaoncology/article-abstract/2804692)).

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. **Ionizing radiation deposits energy in the epidermis and dermis.** It damages DNA directly and through radiolysis of water, which leads to reactive oxygen species. "Inflammation and oxidative stress … interact and promote each other during RISRs" (Wei et al., PMID 30613164).
2. **DNA double-strand breaks and oxidative damage** activate DNA-damage responses (ATM/p53). In proliferating basal keratinocytes and hair-follicle stem cells this leads to mitotic death, apoptosis or senescence. Fewer follicular epithelial stem cells were seen 14–30 days after irradiation, alongside accelerated senescence (mouse; PMID 28340212).
3. **Fewer basal cells repopulate the epidermis**, while normal surface shedding continues. This leads to dry desquamation, then moist desquamation when the basal layer fails (inferred from histology and kinetics in reviews; PMID 16384753).
4. **Damaged keratinocytes and senescent cells release inflammatory signals** including IL-1, IL-6 and the CCL20 chemokine. In mice this led to IL-17/IL-22 induction and recruitment of CCR6⁺ immune cells. Ablating IL-6 or IL-1R, or deleting CCR6, reduced injury, and topical JAK inhibitors and cyclosporine lessened it (Paldor et al., *EMBO Mol Med* 2022, [PMC9358397](https://pmc.ncbi.nlm.nih.gov/articles/PMC9358397)). IL-1 or IL-1R knockout mice "developed less inflammation and less severe pathological changes" (Janko et al., PMID 22856653).
5. **Vasodilation and increased vascular permeability** lead to erythema and edema. Leukocyte infiltration leads to pain and pruritus.
   - **Branch:** Barrier breakdown and *S. aureus* colonization lead to worse inflammation and infection (clinical association; NCT03883828).
6. **Ongoing TGF-β1/Smad3 signalling** in keratinocytes and fibroblasts (TGF-β1 mRNA raised from 6 hours up to 9 months in mouse skin) leads to fibroblast-to-myofibroblast activation and collagen deposition. This results in chronic fibrosis. Smad3-null mice "are protected against cutaneous injury induced by ionizing radiation" (Flanders et al., *Am J Pathol* 2002, [PMC1867194](https://pmc.ncbi.nlm.nih.gov/articles/PMC1867194)). They also showed better healing of wounds made in irradiated skin (PMID 14633599). In SKH-1 mice, epidermal TGF-β1 stays raised after dermatitis resolves ([Sci Rep 2024](https://doaj.org/article/60fa46210bd04a829af4e25c508b4ca1)).
7. **Microvascular injury and a cytokine imbalance lasting months to years** lead to chronic radiation dermatitis: atrophy, telangiectasia, fibrosis, and late ulceration or necrosis. Spałek describes this as an "imbalance of proinflammatory and profibrotic cytokines, which starts after irradiation and lasts for months or even many years" (PMID 28003769).

**Order of events:** DNA damage and ROS come first. Cell death and senescence follow, then inflammation and cytokine release. Barrier loss and inflammation come next, and TGF-β-driven fibrosis is the last, chronic stage.

**Suggested GO terms:**
- GO:0010332 response to gamma radiation
- GO:0006974 DNA damage response
- GO:0006915 apoptotic process
- GO:0090398 cellular senescence
- GO:0006954 inflammatory response
- GO:0007179 TGF-β receptor signaling pathway
- GO:0032963 collagen metabolic process
- GO:0042060 wound healing
- GO:0006979 response to oxidative stress

**Suggested CL terms:**
- CL:0002187 basal cell of epidermis
- CL:0000312 keratinocyte
- CL:0002559 hair follicle cell / hair follicle stem cell
- CL:0000057 fibroblast
- CL:0000186 myofibroblast
- CL:0000775 neutrophil
- CL:0000235 macrophage
- CL:0000115 endothelial cell
- CL:0000148 melanocyte

**Omics:** Mouse scRNA-seq showed IL-6 and senescence signalling concentrated in hair follicles, basal keratinocytes and dermal fibroblasts (PMC9358397). I retrieved no human proteomic, metabolomic or spatial datasets.

---

## 7. Anatomical Structures Affected
- **Organ:**
  - Primary: skin (UBERON:0002097) within the radiation field. Breast skin, head and neck, perineum and inframammary/axillary folds are common sites.
  - Secondary: subcutaneous tissue (fibrosis).
- **Tissue:** Epidermis (UBERON:0001003), dermis (UBERON:0002067), hair follicle (UBERON:0002073), sweat gland (UBERON:0001820) and dermal microvasculature.
- **Subcellular:** Nucleus/chromatin, where DNA double-strand breaks occur (GO:0005634); mitochondria, a source of ROS (GO:0005739); extracellular matrix (GO:0031012).
- **Lateralization:** Limited to the treatment field and usually one side, for example the treated breast. Skin folds are more affected (grade 2 desquamation is "mostly confined to skin folds and creases").

---

## 8. Temporal Development
- **Onset:** Mostly adults and older adults, matching the cancer RT population. Acute reactions start about 2–3 weeks into RT and peak around the end of RT. Fluoroscopy erythema can appear within hours to weeks ([PMC4447868](https://pmc.ncbi.nlm.nih.gov/articles/PMC4447868)).
- **Stages:** Grade 1 (erythema or dry desquamation), grade 2 (moist desquamation in folds), grade 3 (confluent moist desquamation), grade 4 (ulceration or necrosis), then the chronic phase.
- **Course:** Acute radiodermatitis is usually self-limited and resolves over weeks after RT ends. The chronic form develops over months to years and is persistent and progressive (PMID 28003769).
- **Radiation recall:** A related phenomenon in which dermatitis reappears in a previously irradiated field after certain systemic drugs. It was not researched further here.
- **Critical window:** Prophylaxis should start on day 1 of RT, as the MASCC interventions do.

---

## 9. Inheritance and Population
- **Inheritance:** None. This is an acquired, environmental condition. Germline modifiers are polygenic and of small effect.
- **Frequency:**
  - About 95% of RT patients develop some dermatitis (PMID 32587626). "Nearly all women who receive RT for breast cancer experience some degree" (PMID 28503074).
  - Chronic radiodermatitis: "there is no precise data on the incidence" (PMID 28003769).
- **Demographics:** Rates follow use of RT. Breast cancer patients, and therefore women, are the best-studied group. I retrieved no population-level incidence per 100,000 or variant geography.

---

## 10. Diagnostics
- **Diagnosis is clinical:** a history of radiation exposure plus field-confined skin changes, graded with CTCAE v5 or RTOG/EORTC.
  - CTCAE grade 3 is "moist desquamation in areas other than skin folds and creases; bleeding induced by minor trauma."
  - CTCAE grade 4 is "skin necrosis or ulceration of full thickness dermis."
  - RTOG is more common in Europe and CTCAE in the US (PMC6223003).
- **Patient-reported tools:** RISRAS, Skindex-16, DLQI, STAT (PMID 30270415; PMC12587760).
- **Objective measurements:** Colorimetry and spectrophotometry of erythema, and tissue compliance meters for fibrosis (PMID 30270415).
- **Dosimetry:** For fluoroscopy, follow up any patient with a peak skin dose of 2 Gy or more, or 3 Gy or more cumulatively (NCI/SIR).
- **Biopsy:** Seldom needed. It is used to exclude recurrence or secondary malignancy in chronic ulcers. Histology shows dermal fibrosis, atypical fibroblasts and telangiectatic vessels (PMID 16384753).
- **Genetic testing:** No clinical role. SNP panels are not predictive (REQUITE).
- **Differential diagnosis:**
  - Allergic or irritant contact dermatitis from topical agents
  - Cellulitis or infection
  - Radiation recall
  - Morphea or post-irradiation morphea
  - Tumour recurrence or cutaneous metastasis
  - For fluoroscopy injuries: fixed drug eruption or contact dermatitis (these injuries are "almost always unanticipated"; Balter, *Radiology* 2010).
- **Screening:** Not applicable. Risk stratification uses BMI, breast size, fractionation, boost, tamoxifen and smoking (REQUITE model, PMC7664984).

---

## 11. Outcome / Prognosis
- **Mortality:** Negligible. CTCAE grade 5 (death) is extremely rare.
- **Morbidity:** Pain, pruritus, a worse body image, and occasionally interruptions to RT. Chronic fibrosis, telangiectasia and late ulceration can be permanent.
- **Recovery:** Acute reactions usually heal within weeks. Chronic changes are mostly permanent, although fibrosis can partly regress with pentoxifylline plus tocopherol (Section 12).
- **Prognostic factors:** Fractionation, boost, BMI, breast volume, field and dose. No validated biomarkers exist.

---

## 12. Treatment

### Pharmacological and topical
- **Topical corticosteroids:**
  - Mometasone furoate 0.1% (NCIT: Mometasone Furoate; CHEBI:47564, suggested). In the N06C4 RCT the primary endpoint was negative (mean maximum grade 1.2 vs 1.3, p=.18), but CTCAE toxicity, mainly pruritus, was lower (p=.04) ([PubMed 20800381](https://www.ncbi.nlm.nih.gov/pubmed/20800381); NCT00438659).
  - Other RCTs found benefit, for example a Memorial Sloan-Kettering trial in post-mastectomy patients (P=.036) ([PMC2995007](https://pmc.ncbi.nlm.nih.gov/articles/PMC2995007)).
  - Betamethasone is also used.
- **Wound dressings** for moist desquamation: hydrocolloid and silver dressings, depending on grade (PMID 30613164).
- **Late fibrosis:** Pentoxifylline 400 mg twice daily plus tocopherol (vitamin E) for 6 months or longer. A small phase III factorial RCT by Delanian et al. (2003) showed regression of superficial fibrosis (CHEBI:7986 pentoxifylline; CHEBI:18145 α-tocopherol, suggested) (NCT00583700; NCT02898376).
- **Pharmacogenomics:** None relevant.

### Advanced and experimental
- Topical JAK inhibitors and cyclosporine reduced injury in mice (PMC9358397).
- IL-1 blockade was proposed from mouse data (PMID 22856653).
- Registered trials include NCT04166799 (Mepitel film), NCT03924011 (photobiomodulation), NCT07399990 (superoxide dismutase, head and neck), NCT05340673 (comparison of topical agents) and NCT07918989 (post-mastectomy skin care).

### Surgical
For chronic non-healing ulcers or necrosis, debridement, flaps or grafts are used. I retrieved no specific trials.

### Treatment pathway (based on MASCC 2023)
1. Prophylaxis from the start of RT (Section 13).
2. For grades 1–2: topical steroid and moisturisers.
3. For moist desquamation: dressings and treatment of infection.
4. For chronic fibrosis: pentoxifylline plus tocopherol and physiotherapy.

**Suggested NCIT terms:** Topical Corticosteroid; Photobiomodulation Therapy; Wound Dressing; Hypofractionated Radiation Therapy; Pentoxifylline; Vitamin E.

---

## 13. Prevention
- **Primary prevention (treatment planning):**
  - Hypofractionation (PMC4635441).
  - IMRT or dose-homogeneity techniques (Allali & Kirova, PMID 34885037).
  - For fluoroscopy: dose tracking and an action level of 2 Gy.
- **MASCC/ISOO 2023 Delphi guideline** (PMID 36990615; *Lancet Oncol* 24:e172–e185). Six interventions reached ≥75% consensus for prevention:
  - Photobiomodulation therapy (breast)
  - Mepitel film (breast)
  - Hydrofilm
  - Mometasone
  - Betamethasone
  - Olive oil
  - The accompanying systematic review covered 235 studies ([PMC10166790](https://pmc.ncbi.nlm.nih.gov/articles/PMC10166790)).
- **Photobiomodulation:** The TRANSDERMIS RCT (n=120) found it "an effective tool to prevent the development of grade 2 acute RD or higher" (*Lasers Surg Med* 2018). A companion paper reported less moist desquamation (PMID 30270415).
- **Mepitel film:** A phase III RCT (Behroozian et al., *J Clin Oncol* 2023, NCT04166799) "significantly reduces RD" ([PMC10965655](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10965655/)). An intra-patient RCT of 78 patients by Herst et al. reported complete prevention of moist desquamation.
- **Bacterial decolonization:** Intranasal mupirocin plus chlorhexidine body wash was "effective for ARD prophylaxis, specifically for patients with breast cancer" (Kost et al., *JAMA Oncol* 2023; NCT03883828).
- **Behavioural:** Gentle washing, avoiding friction, and weight management.
- **Genetic counselling or screening:** Not applicable. Ataxia-telangiectasia and similar radiosensitivity syndromes are relevant to RT planning but were not researched in this session.

---

## 14. Other Species / Natural Disease
- **Species:** Dogs (NCBITaxon:9615) and cats (NCBITaxon:9685) receiving veterinary radiotherapy develop acute radiation dermatitis with dry or moist desquamation. It peaks 1–2 weeks after RT ends and is "self-limiting with simple supportive care" ([Can Vet J review, PMC1555679](https://pmc.ncbi.nlm.nih.gov/articles/PMC1555679); [Penn Vet](https://www.vet.upenn.edu/wp-content/uploads/2024/12/management-of-radiation-side-effects.pdf)).
- **Evidence and practice in animals:**
  - There is "little evidence-based medicine to guide treatment."
  - Prophylactic antibiotics did not reduce dermatitis and increased multidrug-resistant infections.
  - Stopping licking and scratching is the most important part of care.
  - Dogs with subclinical radiodermatitis develop widespread somatosensory sensitization ([PubMed 28801009](https://www.pubmed.gov/28801009/)).
- **Pigs:** High-dose skin irradiation produces subcutaneous fibrosis that regressed with pentoxifylline plus tocopherol.
- **Breeds:** No breed predisposition found. Not in OMIA.
- **Zoonotic potential:** None.

---

## 15. Model Organisms
- **Induced mouse models:**
  - Local skin irradiation of C57BL/6 mice, usually a single dose to the flank or leg.
  - The SKH-1 hairless mouse "mimics human radiation dermatitis": TGF-β1 and COX-2 peak with the dermatitis and TGF-β1 stays raised in the epidermis ([Sci Rep 2024](https://doaj.org/article/60fa46210bd04a829af4e25c508b4ca1); [UMN](https://experts.umn.edu/en/publications/radiation-dermatitis-in-the-hairless-mouse-model-mimics-human-rad/)).
- **Genetic models (knockouts with less injury):**
  - Smad3⁻/⁻ (Flanders et al. 2002; PMID 14633599)
  - Il1/Il1r1⁻/⁻ (PMID 22856653)
  - Il6⁻/⁻ and Ccr6⁻/⁻ (PMC9358397)
- **Multi-organ injury models** show accelerated skin senescence (PMID 28340212).
- **Other models:** Pigs for fibrosis, and primary keratinocyte and fibroblast cultures. Smad3 knockout did not change the radiosurvival of cultured cells, so the protection comes from tissue response rather than intrinsic radioresistance.
- **Limitations:**
  - Mice usually get large single doses, unlike fractionated clinical RT.
  - Hair-cycle effects differ from human skin.
  - Rodent skin heals by contraction.
  - Chronic human fibrosis is only partly reproduced.
- **Resources:** The knockout strains are available through MGI and IMSR (not queried).

---

## Key citations

| PMID / ID | Use |
|---|---|
| 32587626 | 95% incidence; topical agents |
| 30613164 | Mechanism review |
| 28003769 | Chronic radiodermatitis cytokine imbalance |
| 28503074 | Breast radiation dermatitis review |
| 16384753 | Clinical and pathophysiology review |
| 34885037 | Fractionation and techniques |
| 36990615 | MASCC 2023 guideline |
| 30270415 | Photobiomodulation RCT |
| 22248507, 22537351 | Genetic association studies |
| 22856653, 14633599, 28340212 | Mouse mechanism studies |
| 31029387 | Fluoroscopy-induced chronic radiodermatitis |
| PMC9358397 | scRNA-seq (EMBO Mol Med 2022) |
| PMC4635441 | Hypofractionation RCT |
| NCT03883828, NCT00438659, NCT04166799, NCT00583700, NCT02898376 | Clinical trials |

**Gaps:**
- I did not retrieve PMIDs for the 2002 Smad3 paper, Shaitelman 2015, Behroozian 2023, Kost 2023, Paldor 2022 or TRANSDERMIS 2018. They are cited by journal, year and URL.
- The ontology IDs are suggestions and were not checked.
- No population-level incidence per 100,000 was found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 9 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 38 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30613164` *(abstract only)*: "Chronic effects take months to years to develop after exposure to ionizing radiation"
  - closest text in source: "Inflammation and oxidative stress (OS) have been shown to be generally associated with radiation-induced skin reactions (RISRs)"
- `PMC:PMC6306060` *(abstract only)*: "Chronic effects take months to years to develop after exposure to ionizing radiation"
  - closest text in source: "Inflammation and oxidative stress (OS) have been shown to be generally associated with radiation-induced skin reactions (RISRs)"
- `PMID:28503074` *(abstract only)*: "radiation dermatitis develops in a deterministic, dose-dependent manner with predictable timing"
  - closest text in source: "Here, we summarize the available literature regarding radiation dermatitis causes, the presentation and timing of symptoms, methods for dermatitis assessment and prevention, and review evidence-based management strategies."
- `PMID:30270415` *(abstract only)*: "large breast volume as a risk factor for moist desquamation"
  - closest text in source: "Additionally, a large breast volume is an important risk factor for the development of moist desquamation."
- `PMID:30613164` *(abstract only)*: "Inflammation and oxidative stress … interact and promote each other during RISRs"
  - closest text in source: "Inflammatory response and OS interact and promote each other during RISRs"
- `PMC:PMC1867194` *(abstract only)*: "are protected against cutaneous injury induced by ionizing radiation"
  - closest text in source: "To determine if loss of Smad3 decreases radiation-induced injury, skin of Smad3+/+ [wild-type (WT)] and -/- [knockout (KO)] mice was exposed to a single dose of 30 to 50 Gy of gamma-irradiation"
- `PMID:28003769` *(abstract only)*: "imbalance of proinflammatory and profibrotic cytokines, which starts after irradiation and lasts for months or even many years"
  - closest text in source: "Chronic radiation dermatitis is mostly caused by the imbalance of proinflammatory and profibrotic cytokines"
- `PMID:28503074` *(abstract only)*: "Nearly all women who receive RT for breast cancer experience some degree"
  - closest text in source: "Nearly all women who receive radiotherapy (RT) for breast cancer experience some degree of radiation dermatitis"
- `PMID:28003769` *(abstract only)*: "there is no precise data on the incidence"
  - closest text in source: "There is a lack of precise data about its incidence; however, several risk factors may predispose to the development of this condition"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC10965655`: "significantly reduces RD"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC1555679`: "self-limiting with simple supportive care"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 6 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0043771` (3 mentions) - the report calls it "MONDO"; MONDO calls it **radiodermatitis**
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** Nucleus/chromatin, where DNA double-strand breaks occur"; GO calls it **nucleus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:1280` (1 mention) - the report calls it "Staphylococcus aureus", "Infectious agents:** *Staphylococcus aureus"; NCBITaxon calls it **Staphylococcus aureus**
- `UBERON:0002097` (1 mention) - the report calls it "Primary: skin"; UBERON calls it **skin of body**, and lists "entire skin" among its other names
- `UBERON:0001003` (1 mention) - the report calls it "Tissue:** Epidermis"; UBERON calls it **skin epidermis**
- `NCBITaxon:9615` (1 mention) - the report calls it "Species:** Dogs"; NCBITaxon calls it **Canis lupus familiaris**, and lists "dogs" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:1280` - called "Staphylococcus aureus", "Infectious agents:** *Staphylococcus aureus"